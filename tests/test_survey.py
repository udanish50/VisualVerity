import pandas as pd

from visualverity.questionnaire import VALIDATED_CONSTRUCTS
from visualverity.survey import construct_scores, cronbach_alpha


def test_construct_scores():
    cols = sorted({item for items in VALIDATED_CONSTRUCTS.values() for item in items})
    frame = pd.DataFrame({c: [3, 4] for c in cols})
    scores = construct_scores(frame)
    assert list(scores.columns) == ["photorealism", "image_quality", "text_image_alignment"]
    assert scores.iloc[0].tolist() == [3.0, 3.0, 3.0]


def test_cronbach_alpha_high_for_correlated_items():
    frame = pd.DataFrame({"a": [1, 2, 3, 4], "b": [1, 2, 3, 4], "c": [1, 2, 3, 4]})
    assert cronbach_alpha(frame) > 0.99
