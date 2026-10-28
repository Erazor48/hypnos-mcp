"""Fakes that stand in for the model, so the tests know the answer and run without Ollama."""

import pytest

from hypnos.llm import Reply


class FakeWriter:
    """Writes the cards it was given, whatever the conversation."""

    def __init__(self, cards_by_day: dict[str, list[dict]]):
        self.cards_by_day, self.seen = cards_by_day, []

    def write(self, conversation: str, day: str):
        self.seen.append((day, conversation))
        return self.cards_by_day.get(day, []), {"calls": 1, "prompt_tokens": 100, "output_tokens": 50, "seconds": 0.1}


class ScriptedLLM:
    """Returns the scripted assistant messages in order and records what it was sent."""

    def __init__(self, *messages: dict):
        self.messages, self.calls = list(messages), []

    def chat(self, messages, tools=None):
        self.calls.append({"messages": [dict(m) for m in messages], "tools": tools})
        return Reply(self.messages.pop(0), prompt_tokens=10 * len(messages), output_tokens=5, seconds=0.01)


def tool_call(query: str) -> dict:
    return {"role": "assistant", "content": "", "tool_calls": [{"function": {"name": "recall", "arguments": {"query": query}}}]}


def say(text: str) -> dict:
    return {"role": "assistant", "content": text}


@pytest.fixture
def memory(tmp_path):
    from hypnos.memory import Memory

    return Memory(tmp_path / "memory")
