"""Neural Features Similarity Score (NFSS) from reported component values."""

from __future__ import annotations

import math


def dynamic_alpha(entropy: float, ssim_ms: float, perceptual_distance: float, hc: float) -> float:
    """Compute Eq. (18) from the paper.

    alpha = 1 / (1 + exp(-H + (SSIM_MS - D_P)) * exp(-H_C))
    """
    exponent = -float(entropy) + (float(ssim_ms) - float(perceptual_distance)) - float(hc)
    exponent = max(-700.0, min(700.0, exponent))
    return float(1.0 / (1.0 + math.exp(exponent)))


def nfss_from_components(
    ssim_ms: float,
    perceptual_distance: float,
    histogram_similarity: float,
    entropy: float,
) -> float:
    """Compute NFSS using Eqs. (18)--(19) exactly as printed.

    The publication names D_P a perceptual *distance* but adds it positively in Eq. (19).
    This function preserves that printed definition rather than silently converting it to
    similarity. See docs/reproducibility.md.
    """
    alpha = dynamic_alpha(entropy, ssim_ms, perceptual_distance, histogram_similarity)
    return float(
        alpha * float(ssim_ms)
        + (1.0 - alpha) * float(perceptual_distance)
        + 0.1 * float(histogram_similarity)
    )


def grayscale_entropy(probabilities: list[float], epsilon: float = 1e-12) -> float:
    """Compute Eq. (17) from a normalized grayscale histogram."""
    total = sum(float(x) for x in probabilities)
    if total <= 0:
        raise ValueError("Histogram must contain positive mass")
    probs = [max(0.0, float(x)) / total for x in probabilities]
    return float(-sum(p * math.log2(p + epsilon) for p in probs if p > 0))
