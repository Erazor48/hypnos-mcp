"""Day, night, restart: what the memory keeps, what it refuses, and what survives a new process."""

import json
import subprocess
import sys
from pathlib import Path

from conftest import FakeWriter

from hypnos.memory import ASSISTANT, Memory, format_cards

DAY1, DAY2 = "3 November 2026", "4 November 2026"


def test_night_keeps_grounded_cards_and_empties_the_buffer(memory):
    memory.remember("Ethan", "I play the clarinet in a jazz band.", DAY1)
    writer = FakeWriter({DAY1: [{"q": "What instrument does Ethan play?", "a": "the clarinet"},
                                {"q": "Where does Ethan play?", "a": "at the Olympia"}]})
    [report] = memory.sleep(writer)
    assert report == {"day": DAY1, "turns": 1, "written": 2, "kept": 1, "rejected": 1,
                      "calls": 1, "prompt_tokens": 100, "output_tokens": 50, "seconds": 0.1}
    assert [c["a"] for c in memory.cards] == ["the clarinet"]
    assert memory.cards[0]["said"] == "Ethan: I play the clarinet in a jazz band."
    assert memory.rejected[0]["missing"] == ["olympia"]
    assert memory.buffer == []


def test_the_assistant_cannot_ground_a_card(memory):
    memory.remember("Ethan", "I play the clarinet.", DAY1)
    memory.remember(ASSISTANT, "Nice! Maybe you play the violin too?", DAY1)
    writer = FakeWriter({DAY1: [{"q": "What instrument does Ethan play?", "a": "the violin"}]})
    memory.sleep(writer)
    assert memory.cards == []
    assert "Assistant: Nice!" in writer.seen[0][1]  # the writer reads the whole day, the rule only the people


def test_each_day_is_its_own_night(memory):
    memory.remember("Ethan", "My sister Lea lives in Lyon.", DAY1)
    memory.remember("Ethan", "I adopted a cat named Rex.", DAY2)
    writer = FakeWriter({DAY1: [{"q": "Where does Ethan's sister Lea live?", "a": "Lyon"}],
                         DAY2: [{"q": "What is the name of Ethan's cat?", "a": "Rex"}]})
    reports = memory.sleep(writer)
    assert [r["day"] for r in reports] == [DAY1, DAY2]
    assert [(c["day"], c["a"]) for c in memory.cards] == [(DAY1, "Lyon"), (DAY2, "Rex")]
    assert memory.sleep(writer) == []  # nothing left to consolidate


def test_the_writer_reads_dates_resolved_by_code(memory):
    memory.remember("Ethan", "Yesterday I adopted a cat named Rex.", DAY1)
    writer = FakeWriter({DAY1: [{"q": "When did Ethan adopt Rex?", "a": "2 November 2026"},
                                {"q": "When did Ethan adopt Rex?", "a": "4 November 2026"}]})
    memory.sleep(writer)
    assert "Yesterday [= 2 November 2026] I adopted" in writer.seen[0][1]
    assert [c["a"] for c in memory.cards] == ["2 November 2026"]
    assert memory.rejected[0]["missing"] == ["4"]


def test_recall_finds_a_card_through_its_sentence(memory):
    """The card says Rex, the question says cat: the sentence kept with the card holds both."""
    memory.remember("Ethan", "Yesterday I adopted a grey cat named Rex.", DAY1)
    memory.sleep(FakeWriter({DAY1: [{"q": "What is the name of Rex?", "a": "Rex"},
                                    {"q": "What colour is Rex?", "a": "grey"}]}))
    assert memory.recall("cat name", k=1)[0]["a"] == "Rex"


def test_recall_ranks_the_matching_card_first(memory):
    for text in ("My sister Lea lives in Lyon.", "I play the clarinet.", "I adopted a cat named Rex."):
        memory.remember("Ethan", text, DAY1)
    memory.sleep(FakeWriter({DAY1: [{"q": "Where does Ethan's sister Lea live?", "a": "Lyon"},
                                    {"q": "What instrument does Ethan play?", "a": "the clarinet"},
                                    {"q": "What is the name of Ethan's cat?", "a": "Rex"}]}))
    assert memory.recall("Ethan instrument", k=1)[0]["a"] == "the clarinet"
    assert [c["a"] for c in memory.recall("cat", k=5)] == ["Rex"]
    assert memory.recall("weather in Tokyo") == []


def test_memory_survives_a_restart(tmp_path):
    """Day and night in one Python process, the question in another: only the files carry the memory."""
    folder = tmp_path / "memory"
    day = (
        "from hypnos.memory import Memory\n"
        "from conftest import FakeWriter\n"
        f"m = Memory({str(folder)!r})\n"
        f"m.remember('Ethan', 'I play the clarinet.', {DAY1!r})\n"
        f"m.sleep(FakeWriter({{{DAY1!r}: [{{'q': 'What instrument does Ethan play?', 'a': 'the clarinet'}}]}}))\n"
    )
    question = (
        "import json\nfrom hypnos.memory import Memory\n"
        f"print(json.dumps(Memory({str(folder)!r}).recall('What instrument does Ethan play?')))\n"
    )
    tests = Path(__file__).parent
    subprocess.run([sys.executable, "-c", day], check=True, cwd=tests)
    out = subprocess.run([sys.executable, "-c", question], check=True, capture_output=True, text=True, cwd=tests)
    assert json.loads(out.stdout)[0]["a"] == "the clarinet"


def test_format_cards_is_what_the_model_reads():
    cards = [{"q": "What instrument does Ethan play?", "a": "the clarinet", "day": DAY1, "said": "Ethan: I play the clarinet."}]
    assert format_cards(cards).splitlines()[1] == \
        f'- [{DAY1}] What instrument does Ethan play? -> the clarinet   (said: "Ethan: I play the clarinet.")'
    assert format_cards([]) == "No memory card matches this query."


def test_forget_empties_everything(memory):
    memory.remember("Ethan", "I play the clarinet.", DAY1)
    memory.forget()
    assert Memory(memory.folder).buffer == []
