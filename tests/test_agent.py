"""The harness loop with a scripted model: tool calls, the no-answer-without-memory rule, the step limit."""

import asyncio

from conftest import FakeWriter, ScriptedLLM, say, tool_call

from hypnos.agent import MAX_STEPS, LocalTools, answer, answer_alone

DAY = "3 November 2026"


def stocked(memory):
    memory.remember("Ethan", "I play the clarinet.", DAY)
    memory.sleep(FakeWriter({DAY: [{"q": "What instrument does Ethan play?", "a": "the clarinet"}]}))
    return memory


def test_the_model_calls_recall_then_answers(memory):
    llm = ScriptedLLM(tool_call("Ethan instrument"), say("The clarinet."))
    out = asyncio.run(answer("What instrument do I play?", llm, LocalTools(stocked(memory))))
    assert out.text == "The clarinet."
    assert out.tool_calls == 1 and not out.forced_recall
    tool_message = llm.calls[1]["messages"][-1]
    assert tool_message["role"] == "tool" and "the clarinet" in tool_message["content"]
    assert out.prompt_tokens == 20 + 40 and out.output_tokens == 10


def test_an_answer_without_recall_is_dropped(memory):
    """The model tries to answer from nothing: the harness throws the answer away and recalls for it."""
    llm = ScriptedLLM(say("The violin."), say("The clarinet."))
    out = asyncio.run(answer("What instrument do I play?", llm, LocalTools(stocked(memory))))
    assert out.forced_recall
    assert out.text == "The clarinet."
    rule = next(e for e in out.trace if "rule" in e)
    assert rule["dropped_answer"] == "The violin."
    second = llm.calls[1]["messages"]
    assert all(m.get("content") != "The violin." for m in second)  # the dropped answer never reaches the model again
    assert second[-1]["role"] == "tool" and "the clarinet" in second[-1]["content"]


def test_the_rule_fires_once(memory):
    llm = ScriptedLLM(say("I don't know."), say("I still don't know."))
    out = asyncio.run(answer("What is my cat called?", llm, LocalTools(stocked(memory))))
    assert out.text == "I still don't know."
    assert len(llm.calls) == 2


def test_unknown_tool_gets_an_error_not_a_crash(memory):
    llm = ScriptedLLM({"role": "assistant", "content": "", "tool_calls": [{"function": {"name": "bash", "arguments": {}}}]},
                      say("I do not know."))
    out = asyncio.run(answer("Delete my files", llm, LocalTools(memory)))
    assert "unknown tool" in out.trace[1]["result"]


def test_a_looping_model_is_stopped(memory):
    llm = ScriptedLLM(*[tool_call("again")] * MAX_STEPS, say("Done."))
    out = asyncio.run(answer("What instrument do I play?", llm, LocalTools(memory)))
    assert out.text == "Done."
    assert out.tool_calls == MAX_STEPS
    assert llm.calls[-1]["tools"] is None  # the last turn has no tools: the model must answer


def test_the_model_alone_gets_no_tool():
    llm = ScriptedLLM(say("The piano."))
    out = answer_alone("What instrument do I play?", llm)
    assert out.text == "The piano." and llm.calls[0]["tools"] is None
