"""The night writer: the small model turns one day of conversation into question-answer memory cards.

PROMPT, parse() and distinct() come from the Hypnos research code (github.com/Erazor48/hypnos), where the
prompt was measured on LoCoMo. Only its first line changed: it said "between two people", and here one of
the two can be the assistant.
"""

import json

from hypnos.llm import Ollama

PROMPT = """Below is a conversation held on {date}. Write flashcards for a long-term memory: questions that someone who did not hear the conversation will ask months later, each with a short answer.

Rules:
- Every question must stand alone: use the people's names, never "he", "she", "they", "the speaker" or "the event" without saying which.
- Answers are short (a few words), and repeat the name when the answer is a person.
- Turn every relative date ("yesterday", "last weekend", "next month", "last year") into an absolute date computed from {date}. Write "7 May 2023" when the day is known, "May 2023" or "2022" when only that is known.
- One card per fact. No duplicates, no card about small talk, greetings or feelings of the moment.
- For each event, write a card asking when it happened.
- Also write cards for what the conversation lets one infer: interests, traits, plans, preferences, family, places, hobbies, things owned, and what each person would likely want or do.
- Cover every concrete detail: names, titles, places, numbers, objects, colours, activities.

Answer with a JSON list only, no other text: [{{"q": "...", "a": "..."}}, ...]

Conversation of {date}:
{conversation}"""
RETRY = "\n\nReply with the JSON list only: start with [ and end with ]. Keep every answer short."


def parse(text: str) -> list[dict]:
    """Cards of a reply: a valid JSON list, or else every {"q": ..., "a": ...} object that can be salvaged."""
    start, end = text.find("["), text.rfind("]")
    try:
        if start < 0 or end < start:
            raise ValueError
        items = json.loads(text[start:end + 1])
    except ValueError:
        items, decoder, i = [], json.JSONDecoder(), max(start, 0)
        while (i := text.find("{", i)) >= 0:
            try:
                item, i = decoder.raw_decode(text, i)
                items.append(item)
            except ValueError:
                i += 1
    return [{"q": str(c["q"]).strip(), "a": str(c["a"]).strip()}
            for c in items if isinstance(c, dict) and c.get("q") and c.get("a")]


def distinct(cards: list[dict]) -> list[dict]:
    seen, out = set(), []
    for c in cards:
        key = (c["q"].lower(), c["a"].lower())
        if key not in seen:
            seen.add(key)
            out.append(c)
    return out


class CardWriter:
    def __init__(self, llm: Ollama | None = None):
        # Greedy decoding; the 2,048-token cap stops a reply that loops (one session out of eight did in Hypnos).
        self.llm = llm or Ollama(temperature=0, num_predict=2048)

    def write(self, conversation: str, date: str) -> tuple[list[dict], dict]:
        """Cards for one day, and what writing them cost. A reply with no card is retried once, never filled in."""
        prompt = PROMPT.format(date=date, conversation=conversation)
        cost = {"calls": 0, "prompt_tokens": 0, "output_tokens": 0, "seconds": 0.0}
        cards = []
        for attempt in (prompt, prompt + RETRY):
            reply = self.llm.chat([{"role": "user", "content": attempt}])
            cost["calls"] += 1
            cost["prompt_tokens"] += reply.prompt_tokens
            cost["output_tokens"] += reply.output_tokens
            cost["seconds"] += reply.seconds
            cards = parse(reply.message.get("content") or "")
            if cards:
                break
        return distinct(cards), cost
