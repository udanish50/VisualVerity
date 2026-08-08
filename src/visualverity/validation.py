"""Lightweight EFA-oriented validation statistics."""

from __future__ import annotations

import numpy as np
import pandas as pd
from scipy.stats import chi2


def bartlett_sphericity(frame: pd.DataFrame) -> tuple[float, float]:
    """Bartlett's test of sphericity for complete numeric questionnaire rows."""
    x = frame.apply(pd.to_numeric, errors="coerce").dropna().to_numpy(float)
    n, p = x.shape
    if n <= 1 or p <= 1:
        raise ValueError("Bartlett test needs multiple rows and variables")
    corr = np.corrcoef(x, rowvar=False)
    det = float(np.linalg.det(corr))
    if det <= 0:
        return float("inf"), 0.0
    chi_sq = -(n - 1 - (2 * p + 5) / 6) * np.log(det)
    dof = p * (p - 1) / 2
    return float(chi_sq), float(chi2.sf(chi_sq, dof))


def kmo(frame: pd.DataFrame) -> float:
    """Overall Kaiser-Meyer-Olkin sampling adequacy statistic."""
    x = frame.apply(pd.to_numeric, errors="coerce").dropna().to_numpy(float)
    if x.shape[0] < 3 or x.shape[1] < 2:
        raise ValueError("KMO needs >=3 rows and >=2 variables")
    corr = np.corrcoef(x, rowvar=False)
    inv = np.linalg.pinv(corr)
    d = np.sqrt(np.outer(np.diag(inv), np.diag(inv)))
    partial = -inv / d
    np.fill_diagonal(corr, 0.0)
    np.fill_diagonal(partial, 0.0)
    r2 = np.sum(corr**2)
    p2 = np.sum(partial**2)
    if r2 + p2 == 0:
        raise ValueError("KMO is undefined for this input")
    return float(r2 / (r2 + p2))
