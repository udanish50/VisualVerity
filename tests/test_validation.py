import pandas as pd

from visualverity.validation import bartlett_sphericity, kmo


def test_validation_statistics_finite():
    frame = pd.DataFrame(
        {
            "a": [1, 2, 3, 4, 5, 4],
            "b": [1, 2, 2, 4, 5, 4],
            "c": [2, 2, 3, 4, 4, 5],
        }
    )
    statistic, p = bartlett_sphericity(frame)
    assert statistic >= 0
    assert 0 <= p <= 1
    assert 0 <= kmo(frame) <= 1
