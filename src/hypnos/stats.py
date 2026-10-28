"""Means, spreads and bootstrap confidence intervals, in plain Python."""

import random
import statistics


def mean_sd(values: list[float]) -> tuple[float, float]:
    """Mean and sample standard deviation (0 for a single value)."""
    return statistics.fmean(values), statistics.stdev(values) if len(values) > 1 else 0.0


def bootstrap_ci(values: list[float], n_boot: int = 10_000, level: float = 0.95, seed: int = 0) -> tuple[float, float]:
    """Percentile interval of the mean: resample the values with replacement, n_boot times."""
    rng = random.Random(seed)
    n = len(values)
    means = sorted(sum(rng.choices(values, k=n)) / n for _ in range(n_boot))
    tail = (1 - level) / 2
    return means[int(tail * n_boot)], means[min(n_boot - 1, int((1 - tail) * n_boot))]


def paired_difference(a: list[float], b: list[float], **kwargs) -> tuple[float, float, float]:
    """Mean of b - a over the same items, with its bootstrap interval. Pairing removes the item's difficulty."""
    diffs = [y - x for x, y in zip(a, b, strict=True)]
    low, high = bootstrap_ci(diffs, **kwargs)
    return statistics.fmean(diffs), low, high
