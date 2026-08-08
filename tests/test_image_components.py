import numpy as np

from visualverity.image_components import histogram_similarity, image_entropy, perceptual_distance


def test_identical_histograms_are_highly_similar():
    image = np.arange(64, dtype=float).reshape(8, 8) / 63
    assert histogram_similarity(image, image) > 0.999


def test_entropy_nonnegative():
    image = np.array([[0.0, 0.0], [1.0, 1.0]])
    assert image_entropy(image) >= 0


def test_perceptual_distance_with_user_extractor():
    a = np.zeros((4, 4))
    b = np.ones((4, 4))

    def extractor(x):
        return np.array([x.mean(), x.std()])

    assert perceptual_distance(a, b, extractor) == 1.0
