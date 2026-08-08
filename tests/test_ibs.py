import pytest

from visualverity.ibs import ibs_scale, likert_category


def test_paper_ssim_example_equation_is_mathematically_3_6():
    assert ibs_scale("ssim", 0.45) == pytest.approx(3.6)


def test_paper_ssim_example_legacy_reported_value():
    assert ibs_scale("ssim", 0.45, mode="paper_example") == pytest.approx(3.55)


def test_reverse_metric_fid():
    assert ibs_scale("fid", 5.0) > ibs_scale("fid", 120.0)


def test_category():
    assert likert_category(4.2) == "Strongly Agree"
