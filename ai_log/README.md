# AI usage log (R3)

One note per work session, in the format of the course logbook, plus the export of the conversations in
`exports/`. For each piece of AI-written work the note says whether it was **kept as is**, **corrected by
hand** (what), or whether the **pseudo-code or prompt was rewritten** (which line, why).

| Session | Date | Tool | Note | Export |
|---|---|---|---|---|
| 1 | 2026-10-28 | Claude Code (Claude Opus 5.5) | [2026-10-28_session-01.md](2026-10-28_session-01.md) | [exports/2026-10-28_session-01.md](exports/2026-10-28_session-01.md) |

Rules followed, from section 8 of the brief: I decide what to build, what to clean and what to measure; no
API key, password or personal data in a prompt or in this repository.

**How an export is made.** Claude Code exports the raw session (about 3.5 MB of JSON). It is turned into
Markdown that keeps, verbatim, my messages and the assistant's visible replies, and one line per tool call
(its description or the file it wrote, not its output). Left out, and why:

- the tool outputs: they hold whole files of my other private projects, my notes and my machine's paths;
- the context the app injects (my global settings and contact details) and the assistant's hidden reasoning;
- the transcript of the read-only subagent that surveyed my other projects (one line says what it reported);
- personal data in the kept text: email addresses and my user name in paths; a passage comparing my other
  private projects, replaced by a marked summary in *(italics)*; two half-sentences drawn from my private
  project notes, removed.

The export of session 1 stops at my request to publish the repository; that last step is in the session note.

## Prior work: the original Hypnos research (before the course)

[prior_work/](prior_work/) holds curated excerpts of my Telegram conversations with two Hermes agents
(Kairos, Claude Sonnet 5.5; Athena, Claude Opus 5.5) about the research project this repository builds on,
from 2026-10-12 to 2026-10-16. They are kept apart because they are not work on this repository: they show
where its ideas come from (memory cards, the grounding check, LoCoMo, the hybrid of cards and retrieval).
Only the research is kept; the startup's business side, personal coaching, account and key details and
everything unrelated are cut and marked, as described at the top of the file. The code of that project was
written by a third agent (Dédale) and is not part of this repository, except the pieces named in the README.

The model inside the system (Qwen3.5-4B) is not an AI *tool* in this sense: its outputs are the measured
data, kept in `runs/`.
