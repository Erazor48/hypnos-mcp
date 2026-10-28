"""The MCP server, reached by a real MCP client (in-process), and the harness running on top of it."""

import asyncio

import pytest
from conftest import FakeWriter, ScriptedLLM, say, tool_call
from mcp import Client

from hypnos import server
from hypnos.agent import McpTools, answer
from hypnos.memory import Memory, today


@pytest.fixture
def served(tmp_path, monkeypatch):
    monkeypatch.setattr(server, "memory", Memory(tmp_path / "memory"))
    monkeypatch.setattr(server, "writer", FakeWriter({today(): [{"q": "What instrument does Ethan play?", "a": "the clarinet"}]}))
    return server.mcp


def test_tools_listed(served):
    async def go():
        async with Client(served) as client:
            return sorted(t.name for t in (await client.list_tools()).tools)
    assert asyncio.run(go()) == ["memory_stats", "recall", "remember", "sleep"]


def test_remember_sleep_recall_over_mcp(served):
    async def go():
        async with Client(served) as client:
            await client.call_tool("remember", {"text": "I play the clarinet.", "speaker": "Ethan"})
            night = (await client.call_tool("sleep", {})).content[0].text
            found = (await client.call_tool("recall", {"query": "Ethan instrument"})).content[0].text
            return night, found
    night, found = asyncio.run(go())
    assert "1 cards kept, 0 rejected" in night
    assert "What instrument does Ethan play? -> the clarinet" in found


def test_the_harness_only_exposes_recall_to_the_model(served):
    async def go():
        async with Client(served) as client:
            await client.call_tool("remember", {"text": "I play the clarinet.", "speaker": "Ethan"})
            await client.call_tool("sleep", {})
            tools = await McpTools.connect(client)
            llm = ScriptedLLM(tool_call("Ethan instrument"), say("The clarinet."))
            out = await answer("What instrument do I play?", llm, tools)
            refused = await tools.call("sleep", {})
            return tools, llm, out, refused
    tools, llm, out, refused = asyncio.run(go())
    assert [s["function"]["name"] for s in tools.schemas] == ["recall"]
    assert [t["function"]["name"] for t in llm.calls[0]["tools"]] == ["recall"]
    assert "the clarinet" in out.trace[1]["result"]
    assert "not available" in refused
