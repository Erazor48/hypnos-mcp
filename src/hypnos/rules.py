"""Rule enforced by code: a memory card is stored only if what was said supports its answer.

The night writer is the same small model as the assistant, and it invents: it copies examples from its
prompt, fills gaps with plausible details, answers "Not specified". The prompt asks it not to. This check
is what actually keeps a false memory out of the store, whatever the model writes.

A card passes when every content word and every number of its answer appears in the source (what the
people said that day, not the assistant) or in the date of that day. The source has its relative dates
already resolved by code (dates.py: "Yesterday [= 7 May 2023] I went..."), so a date the writer computed
itself and got wrong is refused like any invented number. Two exceptions remain: calendar words (months,
weekdays, "week", "last"...) are always allowed, and in an answer that is a date, so are the years the
source points to without saying them ("I've known them for 4 years", said in 2023, allows 2019). A bare
"yes" or "no" carries its claim in the question, so then the question is checked instead.

What it cannot catch: a wrong fact made of words that were all said (Rex is the sister, Lea the cat), and
a date the code could not resolve ("a while back") but the writer guessed right: that card is refused.
"""

import re

from hypnos.text import numbers, words

MONTHS = ["january", "february", "march", "april", "may", "june", "july", "august", "september", "october",
          "november", "december"]
WEEKDAYS = ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]
CALENDAR_WORDS = set(words(" ".join(MONTHS + WEEKDAYS) + " week weekend month year day last next before after"
                           " early late mid around ago since"))
NUMBER_WORDS = {"a": 1, "an": 1, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7,
                "eight": 8, "nine": 9, "ten": 10, "eleven": 11, "twelve": 12, "fifteen": 15, "twenty": 20}
YEARS_SAID = re.compile(rf"\b(\d+|{'|'.join(NUMBER_WORDS)})\s+years?\b")


def is_date(answer: str) -> bool:
    lower = answer.lower()
    return any(m in lower for m in MONTHS) or re.search(r"\b(19|20)\d\d\b", answer) is not None


def is_yes_no(answer: str) -> bool:
    return re.fullmatch(r"\W*(yes|no)\W*", answer.lower()) is not None


def pointed_years(source: str, day: str) -> set[str]:
    """Years a duration in the source points to: "4 years" said in 2023 allows 2019 and 2027."""
    year = int(re.search(r"\d{4}", day)[0])
    counts = {int(n) if n.isdigit() else NUMBER_WORDS[n] for n in YEARS_SAID.findall(source.lower())}
    return {str(year + sign * k) for k in counts for sign in (-1, 1)}


def unsupported(card: dict, source: str, day: str) -> list[str]:
    """Words (stemmed) and numbers of the card's claim that neither the source nor the day contains."""
    claim = card["q"] if is_yes_no(card["a"]) else card["a"]
    known_words = set(words(source)) | set(words(day)) | CALENDAR_WORDS
    known_numbers = numbers(source) | numbers(day)
    if is_date(claim):
        known_numbers |= pointed_years(source, day)
    missing = [w for w in dict.fromkeys(words(claim)) if w not in known_words]
    return missing + sorted(numbers(claim) - known_numbers)


def grounded(card: dict, source: str, day: str) -> bool:
    return not unsupported(card, source, day)
