"""Measured comparison on LoCoMo: the model with Hypnos against the same model alone.

    uv run hypnos-bench run --conv 0 --sessions 8 --runs 3      nights (once), then every question, 3 runs
    uv run hypnos-bench fullcontext --conv 0 --sessions 8 --n 6  cost of pasting the whole history instead
    uv run hypnos-bench report --conv 0 --sessions 8              tables, intervals, failures -> report.md

The questions are those whose evidence lies in the first N sessions (categories 1-4). The cards are written
once, greedily; each run replays every question with another sampling seed (temperature 0.7), so the spread
between runs is the spread of the answering model. Results go to runs/conv<C>_s<N>/ and every run resumes
where it stopped.
"""

import argparse
import asyncio
import json
import statistics
from collections import defaultdict
from pathlib import Path

from hypnos import locomo
from hypnos.agent import ALONE_SYSTEM, LocalTools, answer, answer_alone
from hypnos.cards import CardWriter
from hypnos.llm import Ollama
from hypnos.memory import Memory
from hypnos.stats import mean_sd, paired_difference

CONDITIONS = ("alone", "hypnos")


def folder(conv: int, sessions: int) -> Path:
    return Path("runs") / f"conv{conv}_s{sessions}"


def read_jsonl(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text().splitlines()] if path.exists() else []


def nights(conv: locomo.Conversation, sessions: int, memory: Memory) -> None:
    if not memory.nights and not memory.buffer:
        for s in conv.sessions[:sessions]:
            for speaker, text in s.turns:
                memory.remember(speaker, text, s.date)
    for r in memory.sleep(CardWriter()):
        print(f"night after {r['day']}: {r['written']} written, {r['kept']} kept, {r['rejected']} rejected, "
              f"{r['seconds']:.0f} s", flush=True)


def run(args) -> None:
    conv = locomo.load(args.conv)
    out = folder(args.conv, args.sessions)
    memory = Memory(out / "memory")
    nights(conv, args.sessions, memory)
    questions = [q for q in conv.questions if q.answerable_after(args.sessions)]
    answers = out / "answers.jsonl"
    done = {(r["run"], r["condition"], r["qid"]) for r in read_jsonl(answers)}
    today = conv.sessions[args.sessions - 1].date
    for seed in range(args.runs):
        llm = Ollama(seed=seed)
        for q in questions:
            for condition in CONDITIONS:
                if (seed, condition, q.id) in done:
                    continue
                if condition == "alone":
                    result = answer_alone(q.question, llm)
                else:
                    result = asyncio.run(answer(q.question, llm, LocalTools(memory), today=today))
                f1 = locomo.question_f1(q, result.text)
                record = {"run": seed, "condition": condition, "qid": q.id, "category": q.category,
                          "question": q.question, "truth": q.answer, "answer": result.text, "f1": f1,
                          "prompt_tokens": result.prompt_tokens, "output_tokens": result.output_tokens,
                          "seconds": round(result.seconds, 2), "tool_calls": result.tool_calls,
                          "forced_recall": result.forced_recall, "trace": result.trace}
                with answers.open("a") as f:
                    f.write(json.dumps(record, ensure_ascii=False) + "\n")
                print(f"run {seed} q{q.id:<4}{condition:<7} F1 {f1:.2f}  {result.text[:60]!r}", flush=True)


def fullcontext(args) -> None:
    """The obvious alternative to a memory: paste every past conversation into the prompt."""
    conv = locomo.load(args.conv)
    out = folder(args.conv, args.sessions) / "fullcontext.jsonl"
    history = "\n\n".join(f"Conversation of {s.date}:\n" + "\n".join(f"{a}: {t}" for a, t in s.turns)
                          for s in conv.sessions[:args.sessions])
    questions = [q for q in conv.questions if q.answerable_after(args.sessions)]
    picked = questions[::max(1, len(questions) // args.n)][:args.n]
    done = {r["qid"] for r in read_jsonl(out)}
    llm = Ollama(num_ctx=16384, seed=0)
    for q in picked:
        if q.id in done:
            continue
        system = ALONE_SYSTEM.replace("which you do not have in front of you", "given below") + "\n\n" + history
        reply = llm.chat([{"role": "system", "content": system}, {"role": "user", "content": q.question}])
        text = (reply.message.get("content") or "").strip()
        record = {"qid": q.id, "question": q.question, "truth": q.answer, "answer": text,
                  "f1": locomo.question_f1(q, text), "prompt_tokens": reply.prompt_tokens,
                  "seconds": round(reply.seconds, 1)}
        with out.open("a") as f:
            f.write(json.dumps(record, ensure_ascii=False) + "\n")
        print(f"q{q.id}: {reply.prompt_tokens} prompt tokens, {reply.seconds:.0f} s, F1 {record['f1']:.2f}", flush=True)


def report(args) -> str:
    out = folder(args.conv, args.sessions)
    rows = read_jsonl(out / "answers.jsonl")
    memory = Memory(out / "memory")
    lines = [f"# LoCoMo conversation {args.conv}, sessions 1-{args.sessions}", ""]

    ns = memory.nights
    written, kept = sum(n["written"] for n in ns), sum(n["kept"] for n in ns)
    lines += ["## Nights", "",
              f"{len(ns)} nights: {written} cards written, {kept} kept, {written - kept} rejected by the grounding rule "
              f"({(written - kept) / max(written, 1):.0%}). Writing: median {statistics.median(n['seconds'] for n in ns):.0f} s "
              f"and {statistics.median(n['output_tokens'] for n in ns):.0f} output tokens per night." if ns else "No night yet.", ""]

    by = defaultdict(list)
    for r in rows:
        by[(r["condition"], r["run"])].append(r)
    runs = sorted({r["run"] for r in rows})
    lines += ["## F1 (x100) per run", "", "| Condition | " + " | ".join(f"run {s}" for s in runs) + " | mean ± sd over runs |",
              "|---|" + "---|" * (len(runs) + 1)]
    for c in CONDITIONS:
        per_run = [100 * statistics.fmean(r["f1"] for r in by[(c, s)]) for s in runs if by[(c, s)]]
        if per_run:
            m, sd = mean_sd(per_run)
            lines.append(f"| {c} | " + " | ".join(f"{v:.1f}" for v in per_run) + f" | **{m:.1f} ± {sd:.1f}** |")
    n_q = len({r["qid"] for r in rows})
    lines += ["", f"{n_q} questions, {len(runs)} runs per condition, sd = sample standard deviation of the run means.", ""]

    mean_f1 = {c: {} for c in CONDITIONS}
    for r in rows:
        mean_f1[r["condition"]].setdefault(r["qid"], []).append(r["f1"])
    paired = [q for q in mean_f1["hypnos"] if q in mean_f1["alone"]]
    if paired:
        a = [100 * statistics.fmean(mean_f1["alone"][q]) for q in paired]
        b = [100 * statistics.fmean(mean_f1["hypnos"][q]) for q in paired]
        d, low, high = paired_difference(a, b)
        lines += ["## Hypnos minus the model alone", "",
                  f"Paired over {len(paired)} questions (F1 averaged over the runs of each question first): "
                  f"**{d:+.1f} F1, 95 % bootstrap interval {low:+.1f} to {high:+.1f}** (10,000 resamples of the questions).", ""]
        cat = defaultdict(lambda: {"alone": [], "hypnos": []})
        for q, va, vb in zip(paired, a, b):
            category = next(r["category"] for r in rows if r["qid"] == q)
            cat[category]["alone"].append(va)
            cat[category]["hypnos"].append(vb)
        lines += ["| Category | Questions | Alone | Hypnos |", "|---|---|---|---|"]
        for k in sorted(cat):
            lines.append(f"| {locomo.CATEGORIES[k]} | {len(cat[k]['alone'])} | {statistics.fmean(cat[k]['alone']):.1f} | "
                         f"{statistics.fmean(cat[k]['hypnos']):.1f} |")
        lines.append("")

    hyp = [r for r in rows if r["condition"] == "hypnos"]
    alone = [r for r in rows if r["condition"] == "alone"]
    if hyp and alone:
        recall_tokens = [len(e["result"]) // 4 for r in hyp for e in r["trace"] if "result" in e]
        lines += ["## Cost and behaviour", "",
                  "| | Alone | Hypnos |", "|---|---|---|",
                  f"| Median prompt tokens per question (all model calls) | {statistics.median(r['prompt_tokens'] for r in alone):.0f} | "
                  f"{statistics.median(r['prompt_tokens'] for r in hyp):.0f} |",
                  f"| Median seconds per question | {statistics.median(r['seconds'] for r in alone):.1f} | "
                  f"{statistics.median(r['seconds'] for r in hyp):.1f} |",
                  f"| Recall calls per question (mean) | - | {statistics.fmean(r['tool_calls'] for r in hyp):.2f} |",
                  f"| Answers without recall, dropped by the rule | - | {sum(r['forced_recall'] for r in hyp)} of {len(hyp)} |",
                  f"| Memory read per recall (median, ~4 characters per token) | - | ~{statistics.median(recall_tokens or [0]):.0f} tokens |", ""]

    full = read_jsonl(out / "fullcontext.jsonl")
    if full:
        same = [r for r in hyp if r["qid"] in {f["qid"] for f in full}]
        lines += ["## The whole history in the prompt instead", "",
                  f"{len(full)} questions, one call each: median {statistics.median(f['prompt_tokens'] for f in full):.0f} prompt tokens, "
                  f"{statistics.median(f['seconds'] for f in full):.0f} s, F1 {100 * statistics.fmean(f['f1'] for f in full):.1f} "
                  f"(Hypnos on the same questions: {statistics.median(r['prompt_tokens'] for r in same):.0f} prompt tokens, "
                  f"F1 {100 * statistics.fmean(r['f1'] for r in same):.1f} over its runs)." if same else "", ""]

    always_wrong = [q for q in paired if max(mean_f1["hypnos"][q]) == 0]
    lines += ["## Questions Hypnos missed in every run", "", f"{len(always_wrong)} questions. First ones, with the trace of run 0:", ""]
    for q in always_wrong[:8]:
        r = next(x for x in hyp if x["qid"] == q and x["run"] == runs[0])
        queries = [e["args"].get("query") for e in r["trace"] if "tool" in e] or ["(forced) " + r["question"]]
        lines.append(f"- q{q} ({locomo.CATEGORIES[r['category']]}) {r['question']} truth: *{r['truth']}*, answer: *{r['answer']}*, "
                     f"recall queries: {queries}")
    text = "\n".join(lines) + "\n"
    (out / "report.md").write_text(text)
    return text


def main() -> None:
    parser = argparse.ArgumentParser(prog="hypnos-bench")
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("run", "fullcontext", "report"):
        p = sub.add_parser(name)
        p.add_argument("--conv", type=int, default=0)
        p.add_argument("--sessions", type=int, default=8)
        if name == "run":
            p.add_argument("--runs", type=int, default=3)
        if name == "fullcontext":
            p.add_argument("--n", type=int, default=6)
    args = parser.parse_args()
    if args.command == "run":
        run(args)
    elif args.command == "fullcontext":
        fullcontext(args)
    else:
        print(report(args))
