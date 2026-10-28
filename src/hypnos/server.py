"""Hypnos as an MCP server (stdio): any harness gets the memory, hypnos ask --mcp as well as Pi or Claude Code.

    HYPNOS_MEMORY=/path/to/memory uv run hypnos-server

The memory folder comes from HYPNOS_MEMORY (default: ./memory, relative to where the server starts).
"""

import os
import sys

from mcp.server.mcpserver import MCPServer

from hypnos.cards import CardWriter
from hypnos.memory import Memory, format_cards, today

memory = Memory(os.environ.get("HYPNOS_MEMORY", "memory"))
writer = CardWriter()

mcp = MCPServer(
    "hypnos",
    instructions="Long-term memory for a small local model. remember stores what the user says today; sleep turns "
                 "the day into checked memory cards; recall searches the cards.",
)


def log(line: str) -> None:
    # stdout carries the MCP messages; stderr reaches the terminal of whoever started the server.
    print(f"[hypnos-server pid {os.getpid()}] {line}", file=sys.stderr, flush=True)


@mcp.tool()
def recall(query: str, k: int = 5) -> str:
    """Search the long-term memory of past conversations. Returns the most relevant memory cards."""
    cards = memory.recall(query, k)
    log(f"recall({query!r}, k={k}) -> {len(cards)} cards from the folder {memory.folder.name}/")
    return format_cards(cards)


@mcp.tool()
def remember(text: str, speaker: str = "User") -> str:
    """Store something said today. It becomes a memory card at the next sleep."""
    memory.remember(speaker, text, today())
    return f"Stored for tonight ({len(memory.buffer)} turns waiting)."


@mcp.tool()
def sleep() -> str:
    """Consolidate the day: write memory cards from the stored turns, keep only the cards the conversation supports."""
    reports = memory.sleep(writer)
    if not reports:
        return "Nothing to consolidate."
    return "\n".join(f"{r['day']}: {r['kept']} cards kept, {r['rejected']} rejected ({r['seconds']:.0f} s)" for r in reports)


@mcp.tool()
def memory_stats() -> str:
    """How much the memory holds."""
    return (f"{len(memory.cards)} memory cards, {len(memory.rejected)} rejected cards, "
            f"{len(memory.buffer)} turns waiting for the night.")


def main() -> None:
    mcp.run()


if __name__ == "__main__":
    main()
