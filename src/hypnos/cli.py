"""Command line: the day, the night, and questions after a restart.

    uv run hypnos chat                  talk; everything said goes to today's buffer (/quit to stop)
    uv run hypnos say "I play the clarinet."      one turn of the day, without the interactive prompt
    uv run hypnos sleep                 the night: write the cards, show what the rule rejected
    uv run hypnos ask "What instrument do I play?"          a question, not stored
    uv run hypnos ask --mcp "..."       the same question, the memory reached through the MCP server
    uv run hypnos ask --no-memory "..." the model alone
    uv run hypnos cards                 what the memory holds
    uv run hypnos forget                empty the memory
"""

import argparse
import asyncio
import json
import os
import sys
from pathlib import Path

from hypnos.agent import LocalTools, McpTools, answer, answer_alone
from hypnos.cards import CardWriter
from hypnos.llm import ModelUnavailable, Ollama
from hypnos.memory import ASSISTANT, Memory, today


def show(result, trace_file: str | None) -> None:
    for event in result.trace:
        if "tool" in event:
            first_line = event["result"].splitlines()[0]
            print(f"  [tool via {event['via']}] {event['tool']}({json.dumps(event['args'], ensure_ascii=False)}) -> {first_line}")
            for line in event["result"].splitlines()[1:]:
                print(f"         {line}")
        elif "rule" in event:
            print(f"  [rule] {event['rule']} (dropped: {event['dropped_answer']!r})")
    print(f"  [cost] {result.prompt_tokens} prompt tokens, {result.output_tokens} output tokens, {result.seconds:.1f} s")
    print(f"\n{ASSISTANT}: {result.text}\n")
    if trace_file:
        Path(trace_file).parent.mkdir(parents=True, exist_ok=True)
        Path(trace_file).write_text(json.dumps({"answer": result.text, "trace": result.trace,
                                                "prompt_tokens": result.prompt_tokens,
                                                "output_tokens": result.output_tokens}, indent=1, ensure_ascii=False))


async def ask(memory: Memory, question: str, day: str, mode: str, trace_file: str | None) -> str:
    llm = Ollama()
    if mode == "alone":
        result = answer_alone(question, llm)
    elif mode == "mcp":
        from mcp import Client
        from mcp.client.stdio import StdioServerParameters

        server = StdioServerParameters(command=sys.executable, args=["-m", "hypnos.server"],
                                       env={"HYPNOS_MEMORY": str(memory.folder.resolve())})
        async with Client(server) as client:
            result = await answer(question, llm, await McpTools.connect(client), today=day)
    else:
        result = await answer(question, llm, LocalTools(memory), today=day)
    show(result, trace_file)
    return result.text


def say(memory: Memory, text: str, day: str, user: str, trace_file: str | None) -> None:
    reply = asyncio.run(ask(memory, text, day, "local", trace_file))
    memory.remember(user, text, day)
    memory.remember(ASSISTANT, reply, day)


def main() -> None:
    parser = argparse.ArgumentParser(prog="hypnos", description="Night-time memory for a small local model.")
    parser.add_argument("--memory", default=os.environ.get("HYPNOS_MEMORY", "memory"), help="memory folder")
    parser.add_argument("--date", default=None, help='the day, e.g. "3 November 2026" (default: today)')
    parser.add_argument("--user", default="User", help="the user's name in the cards")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("chat")
    p_say = sub.add_parser("say")
    p_say.add_argument("text")
    p_say.add_argument("--trace", help="write the trace to this JSON file")
    sub.add_parser("sleep")
    p_ask = sub.add_parser("ask")
    p_ask.add_argument("question")
    p_ask.add_argument("--mcp", action="store_true", help="reach the memory through the MCP server")
    p_ask.add_argument("--no-memory", action="store_true", help="the model alone")
    p_ask.add_argument("--trace", help="write the trace to this JSON file")
    sub.add_parser("cards")
    sub.add_parser("forget")
    args = parser.parse_args()

    memory, day = Memory(args.memory), args.date or today()
    try:
        if args.command == "chat":
            print(f"Day of {day}. Everything you say is stored until the night. /quit to stop.")
            while (text := input("> ").strip()) != "/quit":
                if text:
                    say(memory, text, day, args.user, None)
        elif args.command == "say":
            say(memory, args.text, day, args.user, args.trace)
        elif args.command == "sleep":
            already_rejected = len(memory.rejected)
            reports = memory.sleep(CardWriter())
            for r in reports:
                print(f"Night after {r['day']}: {r['written']} cards written, {r['kept']} kept, {r['rejected']} rejected "
                      f"({r['output_tokens']} tokens, {r['seconds']:.0f} s)")
            for c in memory.rejected[already_rejected:]:
                print(f"  [rule] rejected: {c['q']} -> {c['a']}   (not said: {', '.join(c['missing'])})")
            if not reports:
                print("Nothing to consolidate.")
        elif args.command == "ask":
            mode = "alone" if args.no_memory else "mcp" if args.mcp else "local"
            asyncio.run(ask(memory, args.question, day, mode, args.trace))
        elif args.command == "cards":
            for c in memory.cards:
                print(f"[{c['day']}] {c['q']} -> {c['a']}")
            print(f"{len(memory.cards)} cards, {len(memory.rejected)} rejected, {len(memory.buffer)} turns waiting.")
        elif args.command == "forget":
            memory.forget()
            print("Memory emptied.")
    except ModelUnavailable as e:
        sys.exit(str(e))
    except (EOFError, KeyboardInterrupt):
        print()
