import pytest

from visualverity.comparison import mad, mape


def test_mad():
    assert mad([3.0, 4.0], [2.0, 5.0]) == pytest.approx(1.0)


def test_mape():
    assert mape([2.0, 4.0], [1.0, 4.0]) == pytest.approx(25.0)
