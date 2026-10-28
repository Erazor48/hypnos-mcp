# Evidence

One section per building block: what it shows, the files, the command that reproduces it.

Setup of every run below: `qwen3.5:4b-q4_K_M` through Ollama 0.35.1, context 8,192 tokens (16,384 for the
full-context check), thinking off, on a laptop (Ryzen AI 9 365, 30 GB RAM, no discrete GPU), 2026-10-28.

Blocks claimed: **2, 3, 5, 8, 9**. Block 1 is shown too, as a sixth.

---

## 5 — Memory across sessions, and what it costs in tokens

**What it shows.** One day is told to the assistant, the night consolidates it, and the next day every
question is asked by a **new process**: nothing is left in RAM, only the memory folder carries the day.
The three questions are answered right; the same model without memory does not know.

| Next day, new process | Answer | Memory read |
|---|---|---|
| What is the name of my cat? | Rex | 4 cards |
| Where does my sister live now? (through MCP) | She lives in Lyon. | 3 cards |
| When did I adopt my cat? ("yesterday", said on 3 November) | You adopted your cat on 2 November 2026. | 3 cards |
| Same model, no memory: What is the name of my cat? | Not provided yet. | none |

**What it costs.**

| | Tokens | Time |
|---|---|---|
| One night (demo day, 3 turns) | 156 output tokens | 8 s |
| One night (LoCoMo, median of 8 days of about 18 turns) | 242 output tokens | 12 s |
| Memory read by one recall (LoCoMo, median) | ~246 tokens | |
| Whole prompt per question, Hypnos (LoCoMo, median, both model calls) | 1,215 | 4.1 s |
| Whole prompt per question, model alone | 65 | 0.5 s |
| Whole prompt per question, the 8 days pasted in instead | 6,173 | 18 s cold, 3 s once Ollama has cached the history |

Hypnos reads at most 5 cards whatever the length of the history, so its prompt does not grow with the
number of days; pasting the history does (6,173 tokens after 8 days here). Most of Hypnos's 1,215 tokens
are the system prompt and tool description, sent with both model calls.

**Files.** [memory.py](src/hypnos/memory.py) (the folder: `buffer.json`, `cards.json`, `rejected.json`,
`nights.json`), [scripts/demo.sh](scripts/demo.sh), output in [evidence/demo_output.txt](evidence/demo_output.txt),
the memory it left in [evidence/demo_memory/](evidence/demo_memory/), traces `evidence/trace_*.json`.
Automated: `test_memory_survives_a_restart` writes and sleeps in one Python process and recalls in another.

**Reproduce.** `./scripts/demo.sh` (about 1 minute) · `uv run pytest tests/test_memory.py`

---

## 3 — Rules enforced by code, and tests that try to break them

**Rule A — no false memory** ([rules.py](src/hypnos/rules.py), applied in `Memory.sleep`). A card is stored
only if every content word and number of its answer appears in what the *people* said that day. Relative
dates are first resolved by code ([dates.py](src/hypnos/dates.py): "Yesterday [= 2 November 2026] I adopted
a cat"), so a date the model computes itself is refused unless the code wrote it. The prompt also asks the
writer not to invent; the rule does not rely on it.

**Rule B — no answer without memory** ([agent.py](src/hypnos/agent.py)). If the model answers without calling
`recall`, the answer is dropped, the harness calls `recall` with the user's message, and the model answers
again with the cards in front of it.

**Tests that try to break them** (`uv run pytest tests/test_rules.py tests/test_memory.py tests/test_agent.py`):
an invented place, an invented number, a wrong year, a date computed by the model instead of the code, a
wrong day, "Not specified", a "yes" to an invented question, a fact only the assistant said, an answer given
without recall, a model that calls tools forever, a call to a tool that does not exist.

**On real data** (LoCoMo, 89 cards written by the 4B, [runs/conv0_s8/memory/rejected.json](runs/conv0_s8/memory/rejected.json)):

| Rejected card | Missing | Verdict |
|---|---|---|
| When was Melanie's wedding? -> 3 years before 9 June 2023 | 3 | false memory caught: she said "5 years" |
| When did Melanie get married? -> 2022 | 2022 | false memory caught (written on a day where no year was said) |
| When did Melanie go camping with her family? -> 26 June 2023 | 26 | the model turned "last week" into a precise day nobody said |
| When did Caroline and Melanie have a picnic? -> 29 June 2023 | 29 | same; this one cost a correct answer (see block 9) |
| What was the best part of Caroline's transition journey? -> Being able to be herself without fear | able | false alarm: a paraphrase |

Rule B never fired on the 198 benchmark answers: the 4B always called `recall` first. It stays, because the
tests show what happens when it does not.

**What rule A does not catch.** In the demo night the model wrote *When did Lea move to Lyon? -> 2 November
2026*: Sam never dated the move; 2 November belongs to the cat, said in another sentence of the same day.
The rule checks the whole day, so the card passed. Checking each card against its own sentence would refuse
it, but measured offline on the LoCoMo cards it would also refuse 10 of the 84 kept cards, some of them
right (Melanie's purple shoes are in another sentence than the question's words). Next iteration, to be
measured before it is adopted.

---

## 2 — Own MCP server, called by a harness

**What it shows.** [server.py](src/hypnos/server.py) serves `remember`, `sleep`, `recall` and `memory_stats`
over stdio. `hypnos ask --mcp` starts it as a separate process, lists its tools, gives the model only
`recall` (storing and consolidating belong to the harness), and routes the model's call through MCP.

The real call, [evidence/mcp_call.txt](evidence/mcp_call.txt): the first line is written by the server
process (its own pid), the next ones by the harness:

```
[hypnos-server pid 2813355] recall('sister location address where she lives', k=3) -> 3 cards from the folder demo_memory/
  [tool via MCP server hypnos, stdio] recall({"query": "sister location address where she lives", "k": 3}) -> 3 memory cards ...
Assistant: She lives in Lyon.
```

Full trace: [evidence/trace_mcp.json](evidence/trace_mcp.json). Automated: [tests/test_server.py](tests/test_server.py)
connects a real MCP client to the server, runs remember → sleep → recall, and checks that the harness shows
the model nothing but `recall`. The README gives the configuration for Pi or Claude Code.

**Reproduce.** `uv run hypnos ask --mcp "Where does my sister live now?"` after the demo (with
`HYPNOS_MEMORY=evidence/demo_memory`) · `uv run pytest tests/test_server.py`

---

## 9 — Measured comparison

**Tasks.** The 66 questions of LoCoMo conversation 0 whose evidence lies in its first 8 sessions (categories
1-4: multi-hop, temporal, open-domain, single-hop), each with a known answer, scored with the official
LoCoMo token F1. **Systems.** The same Qwen3.5-4B, alone, and with Hypnos (8 nights, then the recall tool).
**Runs.** 3 per system: sampling seeds 0, 1, 2 at temperature 0.7.

| F1 ×100 | run 0 | run 1 | run 2 | mean ± sd |
|---|---|---|---|---|
| Model alone | 7.2 | 2.4 | 5.4 | **5.0 ± 2.4** |
| Hypnos | 42.8 | 39.2 | 45.6 | **42.5 ± 3.2** |

| Category | Questions | Alone | Hypnos |
|---|---|---|---|
| temporal | 18 | 2.0 | 52.0 |
| single-hop | 34 | 6.9 | 46.1 |
| multi-hop | 10 | 3.1 | 26.4 |
| open-domain | 4 | 7.4 | 9.8 |

**First version, kept for comparison** ([runs/archive/v1_conv0_s8/](runs/archive/v1_conv0_s8/)), before dates
were resolved by code and cards kept their sentence: Hypnos 34.2 ± 2.6 (temporal 42.7, single-hop 34.9).
The model alone gave exactly the same answers in both versions (same seeds): the runs are reproducible.

**A failure explained from its trace** (q21, temporal, every run): *When did Caroline have a picnic?* —
truth *The week before 6 July 2023*, answer *I do not have information about when Caroline had a picnic.*
The trace ([runs/conv0_s8/answers.jsonl](runs/conv0_s8/answers.jsonl), run 0) shows the model called
`recall("Caroline picnic date time")` and got three cards, none about a picnic. Two causes, both found in
the files:

1. The night *did* write a picnic card, *When did Caroline and Melanie have a picnic? -> 29 June 2023*, but
   Caroline had said "last week", which the code resolved to "the week before 6 July 2023". 29 June was the
   model's guess, so rule A refused it (`rejected.json`). The rule traded this answer for safety.
2. The best card returned carries the right sentence (236 characters), but `format_cards` cuts it at 200,
   and "We even had a picnic last week!" is its last 32. The model never saw the word.

Cause 2 has a cheap fix (show the part of the sentence around the matched words); it is the next thing to
measure.

**Reproduce.** `uv run hypnos-bench run --conv 0 --sessions 8 --runs 3` (about 25 minutes, resumes if
stopped) · `uv run hypnos-bench report` (every table above, from the committed files, no model).

---

## 8 — Numbers with their uncertainty

**Intervals** ([stats.py](src/hypnos/stats.py), paired bootstrap over the 66 questions, 10,000 resamples,
F1 averaged over the 3 runs of each question first):

- Hypnos minus the model alone: **+37.5 F1, 95 % interval +29.2 to +46.0**.
- Version 2 minus version 1 (same questions, same seeds): **+8.3 F1, 95 % interval +2.8 to +14.2**: the
  improvement is established on this sample.

**What these data do not allow us to conclude.**

- That Hypnos beats *pasting the history*. On the 6 questions where both were measured, the full history
  scores 68.1 F1 against 30.7 for Hypnos. After only 8 days the history fits in 6,000 tokens and the 4B
  reads it well. Hypnos's advantage is a bounded prompt; where the history becomes too long or too slow to
  paste was not measured here. Six questions are also too few for an interval.
- Anything beyond one conversation: 1 of the 10 LoCoMo conversations, 2 people, 66 questions; the intervals
  are about ±8 points wide.
- The variance of the night: the cards were written once, greedily; the 3 runs vary only the answering seed.
  Greedy decoding in Ollama is not even bit-exact: run twice on the same 8 days, the writer produced the card
  "How old are Melanie's two younger kids? -> Younger than adults" the first time and not the second.
- Answer quality beyond words: F1 counts shared words, so "She lives in Lyon." scores below "Lyon"; and a
  third-party audit of LoCoMo reports about 6 % wrong answers in its key.
- That the gain comes from memory rather than from tools in general: the model alone is the baseline the
  brief asks for, not a strong one. A raw-retrieval baseline (no cards, BM25 over the turns) is the
  comparison that would test the cards themselves.

---

## 1 — Own tool in own loop (sixth block)

`recall` is a Python function given to the model by the loop in [agent.py](src/hypnos/agent.py). Real call
and result: [evidence/trace_local.json](evidence/trace_local.json) (*What is the name of my cat?*), and 215
calls in the benchmark traces (1.09 per question).

---

## R1 and R2 — runs from the README, tests with known answers

```bash
uv sync && ollama pull qwen3.5:4b-q4_K_M
uv run pytest            # 40 tests, no model needed: rules, dates, BM25 and F1 computed by hand, bootstrap,
                         # the harness with a scripted model, the MCP server with a real client
./scripts/demo.sh        # the model, live
```

Checked on a copy of the repository holding only the files git would commit.

## R3 — AI usage log

[ai_log/](ai_log/): one note per work session (what I decided, what the AI wrote and what I did with it) and
the exported conversations.
