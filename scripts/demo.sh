#!/usr/bin/env bash
# The live demo, scripted: one day, one night, then questions from new processes the next day.
# Every command is a separate process, so nothing survives in RAM: only the memory folder carries the day.
# Traces go to evidence/. Usage: ./scripts/demo.sh   (about 1 minute on a laptop CPU)
set -euo pipefail
cd "$(dirname "$0")/.."
export HYPNOS_MEMORY=evidence/demo_memory
DAY1="3 November 2026"
DAY2="4 November 2026"
mkdir -p evidence

uv run hypnos forget
echo "=== Day: $DAY1"
uv run hypnos --date "$DAY1" --user Sam say "Hi! I'm Sam. I play the clarinet in a jazz band called Blue Hour."
uv run hypnos --date "$DAY1" --user Sam say "My sister Lea just moved to Lyon for her new job as a nurse."
uv run hypnos --date "$DAY1" --user Sam say "Yesterday I adopted a grey cat named Rex." --trace evidence/trace_day.json

echo "=== Night"
uv run hypnos sleep | tee evidence/night.txt

echo "=== Next day: $DAY2 (new processes)"
uv run hypnos --date "$DAY2" ask "What is the name of my cat?" --trace evidence/trace_local.json
uv run hypnos --date "$DAY2" ask --mcp "Where does my sister live now?" --trace evidence/trace_mcp.json 2>&1 | tee evidence/mcp_call.txt
uv run hypnos --date "$DAY2" ask "When did I adopt my cat?" --trace evidence/trace_date.json
echo "=== The same model without memory"
uv run hypnos --date "$DAY2" ask --no-memory "What is the name of my cat?" --trace evidence/trace_alone.json
uv run hypnos cards
