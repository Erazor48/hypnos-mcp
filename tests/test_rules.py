"""The grounding rule, and attempts to slip a false memory past it."""

from hypnos.dates import resolve
from hypnos.rules import grounded, unsupported

DAY = "8 May 2023"
SOURCE = ("Melanie: I went camping with my kids at the lake last weekend.\n"
          "Melanie: I've been playing the clarinet since I was 10.\n"
          "Caroline: Yesterday I went to an LGBTQ support group, it was powerful.")


def card(q, a):
    return {"q": q, "a": a}


def test_supported_answers_pass():
    assert grounded(card("What instrument does Melanie play?", "the clarinet"), SOURCE, DAY)
    assert grounded(card("Where did Melanie go camping?", "At the lake, with her kids"), SOURCE, DAY)
    assert grounded(card("Since what age has Melanie played the clarinet?", "10"), SOURCE, DAY)


def test_dates_must_be_the_ones_the_code_resolved():
    # "Yesterday", said on 8 May 2023: 7 May 2023 was never said, the code writes it next to the word.
    annotated = resolve(SOURCE, DAY)
    assert grounded(card("When did Caroline go to the LGBTQ support group?", "7 May 2023"), annotated, DAY)
    assert grounded(card("When did Melanie go camping?", "the weekend before 8 May 2023"), annotated, DAY)
    # The same date computed by the model and not written in the text, or computed wrong, is refused.
    assert unsupported(card("When did Caroline go to the group?", "7 May 2023"), SOURCE, DAY) == ["7"]
    assert unsupported(card("When did Caroline go to the group?", "9 May 2023"), annotated, DAY) == ["9"]


def test_invented_detail_is_rejected():
    assert unsupported(card("Where did Melanie go camping?", "In the mountains"), SOURCE, DAY) == ["mountain"]
    assert not grounded(card("What instrument does Melanie play?", "the violin"), SOURCE, DAY)


def test_invented_number_is_rejected():
    assert unsupported(card("Since what age has Melanie played?", "12"), SOURCE, DAY) == ["12"]
    assert not grounded(card("How many kids does Melanie have?", "3 kids"), SOURCE, DAY)


def test_date_exception_does_not_open_other_years():
    annotated = resolve(SOURCE, DAY)
    assert unsupported(card("When did Caroline go to the group?", "7 May 2019"), annotated, DAY) == ["2019"]
    assert unsupported(card("When did Caroline go to the group?", "May 2022"), annotated, DAY) == ["2022"]


def test_years_the_source_points_to_pass():
    # Seen in LoCoMo, session 3: said on 9 June 2023, the right year is 2019.
    said = "Caroline: I've known these friends for 4 years, since I moved from my home country."
    assert grounded(card("When did Caroline move from her home country?", "2019"), said, "9 June 2023")
    assert not grounded(card("When did Caroline move from her home country?", "2017"), said, "9 June 2023")
    said = resolve("Caroline: A friend made it for my 18th birthday ten years ago. I painted the lake last year.", "27 June 2023")
    assert grounded(card("When was the bowl made?", "2013"), said, "27 June 2023")
    assert grounded(card("When did Caroline paint the lake?", "2022"), said, "27 June 2023")


def test_placeholder_answers_are_rejected():
    assert not grounded(card("What is Caroline's job?", "Not specified"), SOURCE, DAY)


def test_yes_no_checks_the_question():
    assert grounded(card("Did Melanie go camping with her kids?", "Yes"), SOURCE, DAY)
    assert not grounded(card("Did Melanie go to Paris?", "Yes"), SOURCE, DAY)
