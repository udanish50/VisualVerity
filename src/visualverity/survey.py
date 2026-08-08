"""Survey scoring and reliability helpers."""

from __future__ import annotations

from collections.abc import Mapping, Sequence

import pandas as pd

from .questionnaire import VALIDATED_CONSTRUCTS


def cronbach_alpha(frame: pd.DataFrame) -> float:
    """Compute Cronbach's alpha for numeric questionnaire items.

    Rows with any missing values across the selected items are removed. At least two
    items and two complete responses are required.
    """
    data = frame.apply(pd.to_numeric, errors="coerce").dropna(axis=0, how="any")
    if data.shape[0] < 2 or data.shape[1] < 2:
        raise ValueError("Cronbach's alpha requires >=2 complete rows and >=2 items")
    item_variances = data.var(axis=0, ddof=1).sum()
    total_variance = data.sum(axis=1).var(ddof=1)
    if total_variance == 0:
        raise ValueError("Total-score variance is zero; alpha is undefined")
    k = data.shape[1]
    return float((k / (k - 1)) * (1 - item_variances / total_variance))


def reverse_likert(series: pd.Series, minimum: float = 1.0, maximum: float = 5.0) -> pd.Series:
    """Reverse a Likert-coded item while preserving missing values."""
    values = pd.to_numeric(series, errors="coerce")
    return minimum + maximum - values


def construct_scores(
    frame: pd.DataFrame,
    constructs: Mapping[str, Sequence[str]] | None = None,
    *,
    reverse_items: Sequence[str] = (),
    minimum: float = 1.0,
    maximum: float = 5.0,
) -> pd.DataFrame:
    """Return row-wise mean scores for questionnaire constructs."""
    constructs = constructs or VALIDATED_CONSTRUCTS
    work = frame.copy()
    for item in reverse_items:
        if item in work:
            work[item] = reverse_likert(work[item], minimum, maximum)

    result: dict[str, pd.Series] = {}
    for name, items in constructs.items():
        missing = [item for item in items if item not in work]
        if missing:
            raise KeyError(f"Missing columns for {name}: {missing}")
        numeric = work[list(items)].apply(pd.to_numeric, errors="coerce")
        result[name] = numeric.mean(axis=1, skipna=False)
    return pd.DataFrame(result, index=frame.index)


def summarize_constructs(scores: pd.DataFrame) -> pd.DataFrame:
    """Produce count, mean, SD, median, min and max for construct scores."""
    rows = []
    for column in scores.columns:
        s = pd.to_numeric(scores[column], errors="coerce").dropna()
        rows.append(
            {
                "construct": column,
                "n": int(s.size),
                "mean": float(s.mean()),
                "sd": float(s.std(ddof=1)) if s.size > 1 else float("nan"),
                "median": float(s.median()),
                "min": float(s.min()),
                "max": float(s.max()),
            }
        )
    return pd.DataFrame(rows)
