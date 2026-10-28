"""BM25 (Robertson and Zaragoza, 2009), written by hand: ranks memory cards against a query.

No embedding model to download, and every score can be recomputed on paper.
"""

import math
from collections import Counter


def scores(query: list[str], docs: list[list[str]], k1: float = 1.5, b: float = 0.75) -> list[float]:
    """One score per document. A query word counts more when it is rare among the documents (idf) and
    frequent in this document, with diminishing returns (k1) and a penalty for long documents (b)."""
    if not docs:
        return []
    n = len(docs)
    avg_len = sum(len(d) for d in docs) / n or 1.0
    df = Counter(w for d in docs for w in set(d))
    idf = {w: math.log(1 + (n - df[w] + 0.5) / (df[w] + 0.5)) for w in set(query)}
    out = []
    for d in docs:
        tf = Counter(d)
        norm = k1 * (1 - b + b * len(d) / avg_len)
        out.append(sum(idf[w] * tf[w] * (k1 + 1) / (tf[w] + norm) for w in query if tf[w]))
    return out


def top_k(query: list[str], docs: list[list[str]], k: int) -> list[int]:
    """Indices of the k best documents with a positive score, best first; ties keep the original order."""
    s = scores(query, docs)
    ranked = sorted((i for i in range(len(docs)) if s[i] > 0), key=lambda i: -s[i])
    return ranked[:k]
