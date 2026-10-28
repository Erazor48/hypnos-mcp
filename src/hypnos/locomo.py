"""LoCoMo (Maharana et al., 2024): long conversations between two people, with questions whose answer is known.

https://github.com/snap-research/locomo (CC BY-NC 4.0). The file is downloaded on first use, not shipped.
One session of a conversation is one day; the night comes after it.

load(), f1_score() and question_f1() come from the Hypnos research code, which re-implements the official
F1 of snap-research/locomo (task_eval/evaluation.py): Porter-stemmed token F1, comma-separated sub-answers
for multi-hop questions, first ';' part for open-domain ones. Adversarial questions (category 5, no answer
in the conversation) are left out, as Mem0 and Zep do.
"""

import json
import re
import string
import urllib.request
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

from hypnos.text import stem

URL = "https://raw.githubusercontent.com/snap-research/locomo/main/data/locomo10.json"
DATA = Path("data") / "locomo10.json"
CATEGORIES = {1: "multi-hop", 2: "temporal", 3: "open-domain", 4: "single-hop"}


@dataclass
class Session:
    date: str  # "8 May 2023"
    turns: list[tuple[str, str]]  # (speaker, text)


@dataclass
class Question:
    id: int
    category: int
    question: str
    answer: str
    sessions: frozenset[int]  # sessions holding the evidence, numbered from 1

    def answerable_after(self, n: int) -> bool:
        return bool(self.sessions) and max(self.sessions) <= n


@dataclass
class Conversation:
    sample_id: str
    sessions: list[Session]
    questions: list[Question]


def date_only(date_time: str) -> str:
    """'1:56 pm on 8 May, 2023' -> '8 May 2023'."""
    return date_time.split(" on ", 1)[-1].replace(",", "")


def load(index: int, path: Path = DATA) -> Conversation:
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        urllib.request.urlretrieve(URL, path)
    raw = json.loads(path.read_text())[index]
    conv = raw["conversation"]
    keys = sorted((k for k in conv if re.fullmatch(r"session_\d+", k)), key=lambda k: int(k.split("_")[1]))
    sessions = [Session(date_only(conv[f"{k}_date_time"]), [(t["speaker"], t["text"]) for t in conv[k]]) for k in keys]
    questions = [
        Question(i, q["category"], q["question"], str(q["answer"]),
                 frozenset(int(n) for n in re.findall(r"D(\d+):", " ".join(q["evidence"]))))
        for i, q in enumerate(raw["qa"]) if q["category"] in CATEGORIES
    ]
    return Conversation(raw["sample_id"], sessions, questions)


def normalize(s: str) -> str:
    s = s.replace(",", "").lower()
    s = "".join(ch for ch in s if ch not in set(string.punctuation))
    s = re.sub(r"\b(a|an|the|and)\b", " ", s)
    return " ".join(s.split())


def f1_score(prediction: str, truth: str) -> float:
    p = [stem(w) for w in normalize(prediction).split()]
    t = [stem(w) for w in normalize(truth).split()]
    same = sum((Counter(p) & Counter(t)).values())
    if same == 0:
        return 0.0
    precision, recall = same / len(p), same / len(t)
    return 2 * precision * recall / (precision + recall)


def question_f1(q: Question, prediction: str) -> float:
    truth = q.answer
    if q.category == 3:
        truth = truth.split(";")[0].strip()
    if q.category == 1:
        predictions = [p.strip() for p in prediction.split(",")]
        truths = [g.strip() for g in truth.split(",")]
        return sum(max(f1_score(p, g) for p in predictions) for g in truths) / len(truths)
    return f1_score(prediction, truth)
