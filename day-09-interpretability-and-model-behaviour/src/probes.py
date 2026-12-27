"""Ask what a representation contains."""


def fit_linear_probe(train_x, train_y, test_x, test_y, seed=42):
    """Fit logistic regression on activations and return held-out accuracy."""
    raise NotImplementedError("fit_linear_probe")


def control_probe(train_x, train_y, test_x, test_y, seed=42):
    """The same probe with shuffled training labels.

    If this also scores well, the probe result says little about the model.
    """
    raise NotImplementedError("control_probe")


def linear_cka(x, y):
    """Similarity between two (N, features) representations, from 0 to 1."""
    raise NotImplementedError("linear_cka")
