"""Optional image-level helpers for constructing NFSS components.

These helpers intentionally use lazy imports so the core package remains lightweight.
Install ``visualverity[analysis]`` for image-array functionality.
"""

from __future__ import annotations

from collections.abc import Callable

import numpy as np


def _as_float_image(image: np.ndarray) -> np.ndarray:
    arr = np.asarray(image, dtype=float)
    if arr.ndim not in {2, 3}:
        raise ValueError("Expected a 2-D grayscale or 3-D channel image")
    if arr.size == 0:
        raise ValueError("Image cannot be empty")
    maximum = float(np.nanmax(arr))
    if maximum > 1.0:
        arr = arr / 255.0
    return np.clip(arr, 0.0, 1.0)


def histogram_similarity(image_a: np.ndarray, image_b: np.ndarray, bins: int = 256) -> float:
    """Pearson correlation of normalized grayscale histograms (Eq. 16 form)."""
    a = _as_float_image(image_a)
    b = _as_float_image(image_b)
    if a.ndim == 3:
        a = a.mean(axis=-1)
    if b.ndim == 3:
        b = b.mean(axis=-1)
    ha, _ = np.histogram(a, bins=bins, range=(0.0, 1.0), density=False)
    hb, _ = np.histogram(b, bins=bins, range=(0.0, 1.0), density=False)
    ha = ha.astype(float)
    hb = hb.astype(float)
    ha -= ha.mean()
    hb -= hb.mean()
    denom = float(np.sqrt(np.sum(ha**2) * np.sum(hb**2)))
    if denom == 0:
        return 0.0
    return float(np.sum(ha * hb) / denom)


def image_entropy(image: np.ndarray, bins: int = 256, epsilon: float = 1e-12) -> float:
    """Grayscale Shannon entropy corresponding to Eq. (17)."""
    arr = _as_float_image(image)
    if arr.ndim == 3:
        arr = arr.mean(axis=-1)
    hist, _ = np.histogram(arr, bins=bins, range=(0.0, 1.0), density=False)
    probs = hist.astype(float)
    probs /= probs.sum()
    nonzero = probs > 0
    return float(-np.sum(probs[nonzero] * np.log2(probs[nonzero] + epsilon)))


def perceptual_distance(
    image_a: np.ndarray,
    image_b: np.ndarray,
    feature_extractor: Callable[[np.ndarray], np.ndarray],
) -> float:
    """Euclidean distance between user-supplied deep features, matching Eq. (15)."""
    fa = np.asarray(feature_extractor(_as_float_image(image_a)), dtype=float).ravel()
    fb = np.asarray(feature_extractor(_as_float_image(image_b)), dtype=float).ravel()
    if fa.shape != fb.shape:
        raise ValueError("Feature extractor returned incompatible shapes")
    return float(np.linalg.norm(fa - fb))


def mean_patch_ssim(image_a: np.ndarray, image_b: np.ndarray, patch_size: int = 64) -> float:
    """Mean patch SSIM, a practical implementation of the paper's Eq. (13) description."""
    try:
        from skimage.metrics import structural_similarity
    except ImportError as exc:
        raise ImportError("Install visualverity[analysis] to compute SSIM") from exc

    a = _as_float_image(image_a)
    b = _as_float_image(image_b)
    if a.shape != b.shape:
        raise ValueError("Images must have the same shape")
    height, width = a.shape[:2]
    values: list[float] = []
    channel_axis = -1 if a.ndim == 3 else None
    for top in range(0, height, patch_size):
        for left in range(0, width, patch_size):
            pa = a[top : top + patch_size, left : left + patch_size]
            pb = b[top : top + patch_size, left : left + patch_size]
            if min(pa.shape[0], pa.shape[1]) < 7:
                continue
            values.append(
                float(structural_similarity(pa, pb, data_range=1.0, channel_axis=channel_axis))
            )
    if not values:
        raise ValueError("Images are too small for the selected patch size")
    return float(np.mean(values))
