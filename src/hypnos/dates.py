"""Relative dates resolved by code before the night writer reads the day.

The 4B computes dates badly: "yesterday", said on 3 November 2026, came out as 4 November 2026. So the
arithmetic is done here and written next to the words ("Yesterday [= 2 November 2026] I adopted a cat"):
the writer only has to copy, and the grounding rule can demand that every date of a card was in the text.
"""

import re
from datetime import date, datetime, timedelta

WEEKDAYS = ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]
COUNTS = {"a": 1, "an": 1, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7,
          "eight": 8, "nine": 9, "ten": 10}
COUNT = rf"(\d+|{'|'.join(COUNTS)})"
WEEKDAY = "|".join(WEEKDAYS + ["mon", "tue", "tues", "wed", "thu", "thur", "thurs", "fri", "sat", "sun"])


def parse_day(day: str) -> date:
    return datetime.strptime(day, "%d %B %Y").date()


def fmt(d: date) -> str:
    return f"{d.day} {d:%B %Y}"


def month_name(d: date, shift: int) -> str:
    index = d.year * 12 + d.month - 1 + shift
    return f"{date(index // 12, index % 12 + 1, 1):%B %Y}"


def _count(word: str) -> int:
    return int(word) if word.isdigit() else COUNTS[word]


def _last_weekday(d: date, name: str) -> date:
    target = next(i for i, w in enumerate(WEEKDAYS) if w.startswith(name[:3]))
    return d - timedelta(days=(d.weekday() - target - 1) % 7 + 1)


def resolve(text: str, day: str) -> str:
    """Write the absolute date in brackets after each relative date the code can compute."""
    d = parse_day(day)
    rules = [
        (r"the day before yesterday", lambda m: fmt(d - timedelta(days=2))),
        (r"yesterday", lambda m: fmt(d - timedelta(days=1))),
        (r"tomorrow", lambda m: fmt(d + timedelta(days=1))),
        (rf"{COUNT} days? ago", lambda m: fmt(d - timedelta(days=_count(m[1].lower())))),
        (rf"{COUNT} weeks? ago", lambda m: "the week of " + fmt(d - timedelta(weeks=_count(m[1].lower())))),
        (rf"{COUNT} years? ago", lambda m: str(d.year - _count(m[1].lower()))),
        (rf"last ({WEEKDAY})", lambda m: fmt(_last_weekday(d, m[1].lower()))),
        (r"last weekend", lambda m: "the weekend before " + fmt(d)),
        (r"last week", lambda m: "the week before " + fmt(d)),
        (r"last month", lambda m: month_name(d, -1)),
        (r"next month", lambda m: month_name(d, 1)),
        (r"last year", lambda m: str(d.year - 1)),
        (r"next year", lambda m: str(d.year + 1)),
    ]
    pattern = re.compile(r"\b(?:" + "|".join(p for p, _ in rules) + r")\b", re.IGNORECASE)

    def annotate(match: re.Match) -> str:
        m, value = next((m, value) for p, value in rules if (m := re.fullmatch(p, match[0], re.IGNORECASE)))
        return f"{match[0]} [= {value(m)}]"

    return pattern.sub(annotate, text)
