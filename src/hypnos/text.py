"""Word-level helpers shared by the grounding rule and the retriever."""

import re
from functools import cache

from nltk.stem import PorterStemmer

STEMMER = PorterStemmer()

STOPWORDS = {
    "the", "and", "but", "for", "with", "from", "into", "onto", "about", "this", "that", "these", "those",
    "some", "any", "all", "each", "every", "other", "another", "such", "not", "yes", "very", "just", "also",
    "too", "then", "than", "there", "here", "its", "out", "off", "over", "under", "again", "more", "most",
    "much", "many", "own", "same", "only", "both", "few", "she", "her", "hers", "him", "his", "they", "them",
    "their", "theirs", "you", "your", "yours", "our", "ours", "mine", "myself", "yourself", "herself",
    "himself", "themselves", "are", "was", "were", "been", "being", "have", "has", "had", "having", "does",
    "did", "doing", "will", "would", "shall", "should", "can", "could", "may", "might", "must", "what",
    "which", "who", "whom", "whose", "when", "where", "why", "how", "get", "got", "really", "thing", "things",
}


@cache
def stem(word: str) -> str:
    return STEMMER.stem(word)


def words(text: str) -> list[str]:
    """Stemmed lower-case words of three letters or more, stopwords removed, in order."""
    return [stem(w) for w in re.findall(r"[a-z]+", text.lower()) if len(w) >= 3 and w not in STOPWORDS]


def numbers(text: str) -> set[str]:
    return set(re.findall(r"\d+", text))
