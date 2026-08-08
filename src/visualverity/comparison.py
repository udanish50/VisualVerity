"""Direct human-vs-metric comparison measures used in the paper."""

from __future__ import annotations

from collections.abc import Iterable

import numpy as np


def _arrays(human: Iterable[float], metric: Iterable[float]) -> tuple[np.ndarray, np.ndarray]:
    x = np.asarray(list(human), dtype=float)
    y = np.asarray(list(metric), dtype=float)
    if x.shape != y.shape or x.size == 0:
        raise ValueError("human and metric must be non-empty and have the same shape")
    return x, y


def mad(human: Iterable[float], metric: Iterable[float]) -> float:
    """Mean Absolute Difference, Eq. (20)."""
    x, y = _arrays(human, metric)
    return float(np.mean(np.abs(x - y)))


def mape(human: Iterable[float], metric: Iterable[float]) -> float:
    """Mean Absolute Percentage Error in percent, Eq. (21)."""
    x, y = _arrays(human, metric)
    if np.any(x == 0):
        raise ValueError("MAPE is undefined when a human reference score is zero")
    return float(100.0 * np.mean(np.abs((x - y) / x)))
