"""The memory, kept in a folder of JSON files so that it survives a restart.

    buffer.json    what was said today and not yet consolidated (the short-term memory)
    cards.json     the memory cards kept by the nights (the long-term memory)
    rejected.json  the cards the grounding rule refused, with the words it could not find
    nights.json    one line per night: cards written, kept, rejected, tokens, seconds

Day: every turn goes to the buffer. Night (sleep): for each day in the buffer, the code resolves the
relative dates, the writer turns the conversation into cards, the rule keeps the grounded ones, each kept
card keeps the sentence that grounds it, and the day leaves the buffer. Recall: BM25 over the cards and
their sentences.
"""

import json
from datetime import date
from pathlib import Path

from hypnos import bm25, dates
from hypnos.rules import unsupported
from hypnos.text import words

ASSISTANT = "Assistant"


def today() -> str:
    d = date.today()
    return f"{d.day} {d:%B %Y}"


class Memory:
    def __init__(self, folder: Path | str):
        self.folder = Path(folder)

    def _load(self, name: str) -> list[dict]:
        path = self.folder / name
        return json.loads(path.read_text()) if path.exists() else []

    def _save(self, name: str, items: list[dict]) -> None:
        self.folder.mkdir(parents=True, exist_ok=True)
        tmp = self.folder / f"{name}.tmp"
        tmp.write_text(json.dumps(items, indent=1, ensure_ascii=False))
        tmp.replace(self.folder / name)  # a crash mid-write leaves the old file, never half a file

    @property
    def buffer(self) -> list[dict]:
        return self._load("buffer.json")

    @property
    def cards(self) -> list[dict]:
        return self._load("cards.json")

    @property
    def rejected(self) -> list[dict]:
        return self._load("rejected.json")

    @property
    def nights(self) -> list[dict]:
        return self._load("nights.json")

    def remember(self, speaker: str, text: str, day: str) -> None:
        self._save("buffer.json", self.buffer + [{"day": day, "speaker": speaker, "text": text}])

    def sleep(self, writer) -> list[dict]:
        """Consolidate every day of the buffer, oldest first, and return one report per night."""
        reports = []
        while self.buffer:
            day = self.buffer[0]["day"]
            turns = [t for t in self.buffer if t["day"] == day]
            lines = [f"{t['speaker']}: {dates.resolve(t['text'], day)}" for t in turns]
            # The assistant's own words are not evidence: only what the people said can ground a card.
            said = [line for line, t in zip(lines, turns) if t["speaker"] != ASSISTANT]
            source = "\n".join(said)
            written, cost = writer.write("\n".join(lines), day)
            kept, refused = [], []
            for card in written:
                if missing := unsupported(card, source, day):
                    refused.append({**card, "day": day, "missing": missing})
                else:
                    kept.append({**card, "day": day, "said": evidence(card, said)})
            # Cards first, buffer second: a crash in between replays the day, it never loses it.
            self._save("cards.json", self.cards + kept)
            self._save("rejected.json", self.rejected + refused)
            self._save("buffer.json", [t for t in self.buffer if t["day"] != day])
            report = {"day": day, "turns": len(turns), "written": len(written), "kept": len(kept),
                      "rejected": len(refused), **cost}
            self._save("nights.json", self.nights + [report])
            reports.append(report)
        return reports

    def recall(self, query: str, k: int = 5) -> list[dict]:
        cards = self.cards
        docs = [words(f"{c['q']} {c['a']} {c['said']} {c['day']}") for c in cards]
        return [cards[i] for i in bm25.top_k(words(query), docs, k)]

    def forget(self) -> None:
        for name in ("buffer.json", "cards.json", "rejected.json", "nights.json"):
            (self.folder / name).unlink(missing_ok=True)


def evidence(card: dict, said: list[str]) -> str:
    """The line of the day that shares the most words with the card, the answer's words counting double."""
    answer, question = set(words(card["a"])), set(words(card["q"]))
    return max(said, key=lambda line: 2 * len(answer & set(words(line))) + len(question & set(words(line))), default="")


def format_cards(cards: list[dict]) -> str:
    """What the model reads when it calls recall."""
    if not cards:
        return "No memory card matches this query."
    lines = [f"- [{c['day']}] {c['q']} -> {c['a']}   (said: \"{c['said'][:200]}\")" for c in cards]
    return (f"{len(cards)} memory cards, most relevant first, each with the date of the conversation and what was "
            f"said:\n" + "\n".join(lines))
