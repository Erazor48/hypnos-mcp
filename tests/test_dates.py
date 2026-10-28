"""Relative dates resolved by code, with dates computed by hand."""

from hypnos.dates import resolve

DAY = "3 November 2026"  # a Tuesday


def test_days():
    assert resolve("Yesterday I adopted a cat.", DAY) == "Yesterday [= 2 November 2026] I adopted a cat."
    assert resolve("the day before yesterday", DAY) == "the day before yesterday [= 1 November 2026]"
    assert resolve("See you tomorrow!", DAY) == "See you tomorrow [= 4 November 2026]!"
    assert resolve("two days ago", DAY) == "two days ago [= 1 November 2026]"


def test_last_weekday_is_strictly_before_the_day():
    assert resolve("Last Fri I went running.", DAY) == "Last Fri [= 30 October 2026] I went running."
    assert resolve("last Tuesday", DAY) == "last Tuesday [= 27 October 2026]"


def test_months_and_years():
    assert resolve("last month", DAY) == "last month [= October 2026]"
    assert resolve("next month", "15 December 2026") == "next month [= January 2027]"
    assert resolve("I painted it last year.", "8 May 2023") == "I painted it last year [= 2022]."
    assert resolve("a friend made it ten years ago", "27 June 2023") == "a friend made it ten years ago [= 2013]"


def test_weeks():
    assert resolve("last weekend", DAY) == "last weekend [= the weekend before 3 November 2026]"
    assert resolve("last week", DAY) == "last week [= the week before 3 November 2026]"


def test_nothing_else_changes():
    for text in ("Lastly, my sister lives in Lyon.", "the last monthly meeting", "I'm 4 years old"):
        assert resolve(text, DAY) == text
