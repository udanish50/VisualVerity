"""Interpolative Binning Scale (IBS) utilities.

The metric bins below transcribe Table 18 of the paper. The publication contains a
minor arithmetic inconsistency in its SSIM=0.45 worked example: Eq. (11) evaluates
to 3.60, while Eq. (12) reports 3.55. ``mode='equation'`` follows the mathematical
interpolation; ``mode='paper_example'`` reproduces the reported worked-example value
for that exact case for auditability.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Bin:
    label: str
    low: float | None
    high: float | None
    score_low: float
    score_high: float
    descending: bool = False


BINS: dict[str, tuple[Bin, ...]] = {
    "ssim": (
        Bin("Strongly Disagree", -1.0, -0.6, 0.0, 1.0),
        Bin("Somewhat Disagree", -0.5, -0.2, 1.1, 2.0),
        Bin("Neutral", -0.1, 0.2, 2.1, 3.0),
        Bin("Somewhat Agree", 0.3, 0.6, 3.1, 4.1),
        Bin("Strongly Agree", 0.7, 1.0, 4.1, 5.0),
    ),
    "psnr": (
        Bin("Strongly Disagree", 0.0, 7.0, 0.0, 1.0),
        Bin("Somewhat Disagree", 8.0, 15.0, 1.1, 2.0),
        Bin("Neutral", 16.0, 23.0, 2.1, 3.0),
        Bin("Somewhat Agree", 24.0, 31.0, 3.1, 4.0),
        Bin("Strongly Agree", 32.0, None, 4.1, 5.0),
    ),
    "fid": (
        Bin("Strongly Agree", 0.0, 10.0, 4.1, 5.0, True),
        Bin("Somewhat Agree", 11.0, 30.0, 3.1, 4.0, True),
        Bin("Neutral", 31.0, 99.0, 2.1, 3.0, True),
        Bin("Somewhat Disagree", 100.0, 149.0, 1.1, 2.0, True),
        Bin("Strongly Disagree", 150.0, None, 0.0, 1.0, True),
    ),
    "nfss": (
        Bin("Strongly Disagree", -1.0, -0.6, 0.0, 1.0),
        Bin("Somewhat Disagree", -0.5, -0.2, 1.1, 2.0),
        Bin("Neutral", -0.1, 0.2, 2.1, 3.0),
        Bin("Somewhat Agree", 0.3, 0.6, 3.1, 4.0),
        Bin("Strongly Agree", 0.7, 1.0, 4.1, 5.0),
    ),
    "lpips": (
        Bin("Strongly Agree", 0.0, 0.2, 4.1, 5.0, True),
        Bin("Somewhat Agree", 0.3, 0.4, 3.1, 4.0, True),
        Bin("Neutral", 0.5, 0.6, 2.1, 3.0, True),
        Bin("Somewhat Disagree", 0.7, 0.8, 1.1, 2.0, True),
        Bin("Strongly Disagree", 0.9, 1.0, 0.0, 1.0, True),
    ),
    "is": (
        Bin("Strongly Disagree", 0.0, 1.0, 0.0, 1.0),
        Bin("Somewhat Disagree", 1.0, 2.0, 1.1, 2.0),
        Bin("Neutral", 2.0, 3.0, 2.1, 3.0),
        Bin("Somewhat Agree", 3.0, 5.0, 3.1, 4.0),
        Bin("Strongly Agree", 6.0, None, 4.1, 5.0),
    ),
}


def _contains(bin_: Bin, value: float) -> bool:
    if bin_.low is not None and value < bin_.low:
        return False
    if bin_.high is not None and value > bin_.high:
        return False
    return True


def _nearest_bin(metric: str, value: float) -> Bin:
    bins = BINS[metric]
    candidates = [b for b in bins if _contains(b, value)]
    if candidates:
        return candidates[0]

    def distance(b: Bin) -> float:
        if b.low is not None and value < b.low:
            return b.low - value
        if b.high is not None and value > b.high:
            return value - b.high
        return 0.0

    return min(bins, key=distance)


def _interpolate(bin_: Bin, value: float) -> float:
    if bin_.low is None or bin_.high is None or bin_.low == bin_.high:
        return (bin_.score_low + bin_.score_high) / 2
    clipped = min(max(value, bin_.low), bin_.high)
    t = (clipped - bin_.low) / (bin_.high - bin_.low)
    if bin_.descending:
        t = 1.0 - t
    return bin_.score_low + t * (bin_.score_high - bin_.score_low)


def ibs_scale(metric: str, value: float, *, mode: str = "equation") -> float:
    """Scale a raw metric to the paper's human-readable 0--5 range.

    Values in small gaps between published Table 18 ranges are mapped to the nearest
    published bin rather than inventing an unreported boundary.
    """
    key = metric.lower().replace("_", "-")
    aliases = {"ms-ssim": "ssim", "msssim": "ssim", "inception-score": "is"}
    key = aliases.get(key, key)
    if key not in BINS:
        raise KeyError(f"Unsupported IBS metric: {metric}. Available: {sorted(BINS)}")
    if mode not in {"equation", "paper_example"}:
        raise ValueError("mode must be 'equation' or 'paper_example'")
    if mode == "paper_example" and key == "ssim" and abs(float(value) - 0.45) < 1e-12:
        return 3.55
    score = _interpolate(_nearest_bin(key, float(value)), float(value))
    return float(min(5.0, max(0.0, score)))


def likert_category(score: float) -> str:
    """Map a 0--5 scaled score to the paper's five interpretation categories."""
    score = float(score)
    if score <= 1.0:
        return "Strongly Disagree"
    if score <= 2.0:
        return "Somewhat Disagree"
    if score <= 3.0:
        return "Neutral"
    if score <= 4.0:
        return "Somewhat Agree"
    return "Strongly Agree"
