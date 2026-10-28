"""The harness: the loop around the model that answers with the memory.

The model gets one tool, recall. Each step it either calls the tool or answers. The tool is either a plain
Python function in this process (LocalTools) or the same function served by hypnos.server and reached over
MCP (McpTools); the loop does not change.

Rule enforced by code: the assistant never answers without having looked in its memory. If the model
answers without calling recall, its answer is dropped, the harness calls recall itself with the user's
message, and the model answers again with the cards in front of it.
"""

import asyncio
from dataclasses import dataclass, field

from hypnos.llm import Ollama
from hypnos.memory import Memory, format_cards

SYSTEM = ("You are an assistant with a long-term memory of past conversations. You remember them only through "
          "the recall tool: call it before answering anything about people, events or the past. Memory cards "
          "carry the date of the conversation they come from and what was said. Answer with a short phrase (a few "
          "words), never a full sentence. If the cards do not hold the answer, say you do not know. When the user "
          "tells you something new, just acknowledge it in a few words: it will be remembered tonight.")
ALONE_SYSTEM = ("You answer questions about the life of people from their past conversations, which you do not "
                "have in front of you. Answer with a short phrase (a few words), never a full sentence.")
MAX_STEPS = 4

RECALL_SCHEMA = {"type": "function", "function": {
    "name": "recall",
    "description": "Search the long-term memory of past conversations. Returns the most relevant memory cards.",
    "parameters": {"type": "object", "properties": {
        "query": {"type": "string", "description": "names and keywords of what to look for"},
        "k": {"type": "integer", "description": "how many cards to return (default 5)"}},
        "required": ["query"]}}}


class LocalTools:
    """recall as a Python function of this process."""

    via = "python function, same process"

    def __init__(self, memory: Memory, k: int = 5):
        self.memory, self.k = memory, k
        self.schemas = [RECALL_SCHEMA]

    async def call(self, name: str, args: dict) -> str:
        if name != "recall":
            return f"Error: unknown tool {name!r}. The only tool is recall."
        return format_cards(self.memory.recall(str(args.get("query", "")), int(args.get("k", self.k))))


class McpTools:
    """recall as served by the Hypnos MCP server, through an open mcp.Client."""

    ALLOWED = {"recall"}  # the server also offers remember and sleep: those belong to the harness, not the model
    via = "MCP server hypnos, stdio"

    def __init__(self, client, schemas: list[dict]):
        self.client, self.schemas = client, schemas

    @classmethod
    async def connect(cls, client) -> "McpTools":
        listed = (await client.list_tools()).tools
        schemas = [{"type": "function", "function": {"name": t.name, "description": t.description or "",
                                                     "parameters": t.input_schema}}
                   for t in listed if t.name in cls.ALLOWED]
        return cls(client, schemas)

    async def call(self, name: str, args: dict) -> str:
        if name not in self.ALLOWED:
            return f"Error: tool {name!r} is not available. The only tool is recall."
        result = await self.client.call_tool(name, args)
        return "\n".join(c.text for c in result.content if hasattr(c, "text"))


@dataclass
class Answer:
    text: str
    trace: list[dict] = field(default_factory=list)
    prompt_tokens: int = 0
    output_tokens: int = 0
    seconds: float = 0.0
    tool_calls: int = 0
    forced_recall: bool = False


def _account(answer: Answer, reply, step: int) -> None:
    answer.prompt_tokens += reply.prompt_tokens
    answer.output_tokens += reply.output_tokens
    answer.seconds += reply.seconds
    answer.trace.append({"step": step, "model": reply.message.get("content") or "",
                         "tool_calls": [c["function"] for c in reply.message.get("tool_calls") or []],
                         "prompt_tokens": reply.prompt_tokens, "output_tokens": reply.output_tokens,
                         "seconds": round(reply.seconds, 2)})


async def answer(question: str, llm: Ollama, tools, system: str = SYSTEM, today: str | None = None) -> Answer:
    if today:
        system += f" Today is {today}."
    messages = [{"role": "system", "content": system}, {"role": "user", "content": question}]
    out = Answer("")
    for step in range(MAX_STEPS):
        reply = await asyncio.to_thread(llm.chat, messages, tools.schemas)
        _account(out, reply, step)
        calls = reply.message.get("tool_calls") or []
        if not calls:
            if out.tool_calls == 0 and not out.forced_recall:
                out.forced_recall = True
                result = await tools.call("recall", {"query": question})
                out.trace.append({"rule": "answered without recall: answer dropped, recall called by the harness",
                                  "dropped_answer": reply.message.get("content") or "", "result": result})
                messages += [{"role": "assistant", "content": "",
                              "tool_calls": [{"function": {"name": "recall", "arguments": {"query": question}}}]},
                             {"role": "tool", "tool_name": "recall", "content": result}]
                continue
            out.text = (reply.message.get("content") or "").strip()
            return out
        messages.append(reply.message)
        for call in calls:
            name, args = call["function"]["name"], call["function"].get("arguments") or {}
            result = await tools.call(name, args)
            out.tool_calls += 1
            out.trace.append({"tool": name, "via": tools.via, "args": args, "result": result})
            messages.append({"role": "tool", "tool_name": name, "content": result})
    # Out of steps: one last turn without tools, so the model has to answer with what it has.
    reply = await asyncio.to_thread(llm.chat, messages, None)
    _account(out, reply, MAX_STEPS)
    out.text = (reply.message.get("content") or "").strip()
    return out


def answer_alone(question: str, llm: Ollama) -> Answer:
    """The same model with no memory and no tool: the baseline."""
    out = Answer("")
    reply = llm.chat([{"role": "system", "content": ALONE_SYSTEM}, {"role": "user", "content": question}])
    _account(out, reply, 0)
    out.text = (reply.message.get("content") or "").strip()
    return out
