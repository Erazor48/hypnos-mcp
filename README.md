# Hypnos — night-time memory for a small local language model

A 4-billion-parameter model on a laptop forgets everything between two conversations. Pasting the whole history
back into the prompt costs more tokens every day, and asking the model to keep notes is no better: it invents
some of them. Hypnos gives Qwen3.5-4B a long-term memory it cannot corrupt, and measures what that memory is
worth.

- **Day.** Everything said goes into a short-term buffer, on disk.
- **Night** (`hypnos sleep`). Code resolves the relative dates ("yesterday [= 2 November 2026]"), then the model
  turns each day of conversation into question-answer memory cards. A rule written in code, not in the prompt,
  throws away every card whose answer was never said, and each kept card keeps the sentence that proves it.
- **Recall.** When asked something, the model calls the `recall` tool, which ranks the cards and their sentences
  with BM25 and returns the best five. The tool is a plain Python function in the harness, or the same function served by
  an MCP server, so any harness (Pi, Claude Code) can use the memory.
- **Measure.** On LoCoMo, a public benchmark of long conversations with known answers, the model with Hypnos
  against the same model alone, three runs each, with bootstrap intervals.

Course: Coding for AI & Data Science (aivancity, PGE3, 2026-2027), final project. What each building block
shows, and the command that reproduces it: [EVIDENCE.md](EVIDENCE.md).

## How it works

```
 DAY  (hypnos chat / say)                         NIGHT  (hypnos sleep)
 ───────────────────────                          ─────────────────────
 user ──► harness ──► Qwen3.5-4B ──► answer        buffer.json, one day at a time
            │  ▲         │ recall(query)               │
            │  └─ cards ─┘  (Python or MCP)            ▼
            │                                      code resolves relative dates (dates.py)
            │                                          │
            │                                          ▼
            │                                      Qwen3.5-4B writes Q/A cards (greedy, 2,048-token cap)
            ▼                                          │
       buffer.json  ─────────────────────────────►     ▼
                                                   grounding rule (code): every word and number of
                                                   the answer must have been said by the people
                                                       │                │
                                          cards.json + sentence   rejected.json + missing words
```

Two rules are enforced by code:

1. **No false memory** ([rules.py](src/hypnos/rules.py)): a card is stored only if every content word and number
   of its answer appears in what the people said that day, dates resolved by code included. The assistant's own
   words do not count. The model's own date arithmetic is not trusted: a date it computed and the code did not
   is refused.
2. **No answer without memory** ([agent.py](src/hypnos/agent.py)): if the model answers without calling `recall`,
   its answer is dropped, the harness calls `recall` itself and the model answers again.

## Run it

Needs [uv](https://docs.astral.sh/uv/) and [Ollama](https://ollama.com). Linux or macOS. The model takes about 3 GB on disk and
5 GB of RAM.

```bash
git clone https://github.com/Erazor48/hypnos-mcp && cd hypnos-mcp
uv sync
ollama pull qwen3.5:4b-q4_K_M
uv run pytest                      # tests with known answers, no model needed (a few seconds)
./scripts/demo.sh                  # day, night, questions the next day from new processes (~1 min)
```

The model runs through Ollama's API at `http://127.0.0.1:11434` with a context of 8,192 tokens, set in every
request (Ollama would otherwise use 4,096). `HYPNOS_MODEL`, `OLLAMA_URL` and `HYPNOS_NUM_CTX` override these.

### By hand

```bash
uv run hypnos --user Sam chat                         # talk, /quit to stop
uv run hypnos sleep                                   # the night: cards kept, cards rejected and why
uv run hypnos ask "What is the name of my cat?"       # a new process: only the memory folder remembers
uv run hypnos ask --mcp "Where does my sister live?"  # the same, the memory reached through the MCP server
uv run hypnos ask --no-memory "What is the name of my cat?"   # the model alone
uv run hypnos cards                                   # what the memory holds
uv run hypnos forget                                  # empty it
```

`--date "4 November 2026"` sets the day (the demo uses it to play two days in two minutes), `--memory DIR` or
`HYPNOS_MEMORY` the memory folder (default `./memory`), `--trace FILE` writes the full trace of a question.

### The benchmark

```bash
uv run hypnos-bench run --conv 0 --sessions 8 --runs 3        # ~25 min: 8 nights, then 66 questions x 2 x 3
uv run hypnos-bench fullcontext --conv 0 --sessions 8 --n 6   # the whole history in the prompt instead
uv run hypnos-bench report --conv 0 --sessions 8              # tables -> runs/conv0_s8/report.md
```

LoCoMo is downloaded into `data/` on first use. The committed results are in [runs/conv0_s8/](runs/conv0_s8/);
`report` rebuilds every table from them without the model. The first version (before dates were resolved by
code and cards kept their sentence) is kept in [runs/archive/](runs/archive/) for comparison.

### With another harness (MCP)

```json
{"mcpServers": {"hypnos": {"command": "uv", "args": ["run", "--directory", "/path/to/hypnos-mcp", "hypnos-server"],
                           "env": {"HYPNOS_MEMORY": "/path/to/hypnos-mcp/memory"}}}}
```

The server offers `remember`, `sleep`, `recall` and `memory_stats`. Our own harness shows the model only
`recall`: storing and consolidating are the harness's job, not the model's.

## Code

| File | Role |
|---|---|
| [llm.py](src/hypnos/llm.py) | Qwen3.5-4B through Ollama: one function, `chat` |
| [memory.py](src/hypnos/memory.py) | the memory folder: buffer, cards, rejected cards, night log; `remember`, `sleep`, `recall` |
| [dates.py](src/hypnos/dates.py) | relative dates resolved by code before the night |
| [cards.py](src/hypnos/cards.py) | the night writer: prompt, JSON parsing, retry |
| [rules.py](src/hypnos/rules.py) | the grounding rule |
| [bm25.py](src/hypnos/bm25.py) | BM25 ranking, written by hand |
| [agent.py](src/hypnos/agent.py) | the harness loop, the `recall` tool (local or MCP), the no-answer-without-memory rule |
| [server.py](src/hypnos/server.py) | the MCP server |
| [cli.py](src/hypnos/cli.py) | `hypnos` commands |
| [locomo.py](src/hypnos/locomo.py), [bench.py](src/hypnos/bench.py), [stats.py](src/hypnos/stats.py) | the benchmark, its F1, its intervals |

## Where it comes from

This project builds on my research project [Hypnos](https://github.com/Erazor48/hypnos), which asks how much of
a conversation's memory a small model can keep in its weights (LoRA trained at night). That work found that the
quality of the cards matters and the LoRA adds nothing measurable at a small prompt budget. This repository is a
new, smaller implementation written for the course: no LoRA, no torch, the required model, and everything a
user needs to run and check it. Taken from the research code, and marked in the files: the card prompt and
parser (`cards.py`) and the LoCoMo loader and F1 (`locomo.py`). How AI tools were used: [ai_log/](ai_log/).

## Data

[LoCoMo](https://github.com/snap-research/locomo) (Maharana et al., 2024, CC BY-NC 4.0): ten long conversations
between two people, with questions and answers. Not redistributed: downloaded on first use. The committed
results quote its questions and answers. No personal data: the demo user, Sam, is made up.
