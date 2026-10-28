"""Known-answer checks of the measuring code: BM25, LoCoMo F1, bootstrap, card parsing."""

import math

import pytest

from hypnos import bm25
from hypnos.cards import distinct, parse
from hypnos.locomo import Question, f1_score, question_f1
from hypnos.stats import bootstrap_ci, mean_sd, paired_difference


def test_bm25_by_hand():
    docs = [["cat"], ["dog"]]
    # idf(cat) = ln(1 + (2 - 1 + 0.5) / (1 + 0.5)) = ln 2; tf = 1 and every length equals the average,
    # so the term weight is 1 * 2.5 / (1 + 1.5) = 1.
    assert bm25.scores(["cat"], docs) == pytest.approx([math.log(2), 0.0])
    assert bm25.top_k(["cat"], docs, 5) == [0]


def test_bm25_rare_word_beats_common_word():
    docs = [["ethan", "clarinet"], ["ethan", "cat"], ["ethan", "lyon"]]
    assert bm25.top_k(["ethan", "clarinet"], docs, 3)[0] == 0


def test_f1_known_values():
    assert f1_score("the clarinet", "Clarinet") == 1.0
    assert f1_score("7 May 2023", "8 May 2023") == pytest.approx(2 / 3)
    assert f1_score("I don't know", "clarinet") == 0.0


def test_multi_hop_f1_averages_sub_answers():
    q = Question(0, 1, "What does Melanie do?", "pottery, camping", frozenset({1}))
    assert question_f1(q, "camping") == 0.5
    assert question_f1(q, "camping, pottery") == 1.0


def test_mean_sd():
    assert mean_sd([1.0, 2.0, 3.0]) == (2.0, 1.0)
    assert mean_sd([4.0]) == (4.0, 0.0)


def test_bootstrap_of_a_constant_is_the_constant():
    assert bootstrap_ci([5.0] * 30) == (5.0, 5.0)


def test_paired_difference():
    d, low, high = paired_difference([0.0, 10.0, 20.0, 30.0], [5.0, 15.0, 25.0, 35.0])
    assert (d, low, high) == (5.0, 5.0, 5.0)
    d, low, high = paired_difference([0.0] * 40, [0.0, 1.0] * 20)
    assert d == 0.5 and 0.3 < low < 0.5 < high < 0.7


def test_parse_strict_and_salvaged():
    assert parse('Sure! [{"q": "A?", "a": "b"}]') == [{"q": "A?", "a": "b"}]
    broken = '[{"q": "A?", "a": "b"}, {"q": "C?", "a": "d"}, {"q": "E?", "a":'
    assert parse(broken) == [{"q": "A?", "a": "b"}, {"q": "C?", "a": "d"}]
    assert parse("No cards today.") == []
    assert parse('[{"q": "A?", "a": ""}]') == []


def test_distinct_ignores_case():
    assert distinct([{"q": "A?", "a": "b"}, {"q": "a?", "a": "B"}]) == [{"q": "A?", "a": "b"}]
