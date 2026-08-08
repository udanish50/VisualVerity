import math

from visualverity.nfss import dynamic_alpha, grayscale_entropy, nfss_from_components


def test_alpha_bounded():
    a = dynamic_alpha(4.0, 0.8, 0.2, 0.7)
    assert 0.0 < a < 1.0


def test_nfss_finite():
    assert math.isfinite(nfss_from_components(0.8, 0.2, 0.7, 4.0))


def test_entropy():
    h = grayscale_entropy([0.5, 0.5])
    assert 0.99 < h < 1.01
