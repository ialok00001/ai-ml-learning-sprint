"""Configurable MLP for the Day 2 ablations."""

from torch import nn

# TODO: extend these if you add more conditions.
ACTIVATIONS = {"relu": nn.ReLU, "gelu": nn.GELU, "tanh": nn.Tanh}


def initialise_weights(model, scheme):
    """Initialise every nn.Linear in place.

    scheme: "default" | "xavier" | "kaiming"
    Hint: torch.nn.init. Which scheme was derived for which activation?
    """
    raise NotImplementedError("initialise_weights")


def build_mlp(activation="relu", init="default", norm=None, hidden=(256, 128)):
    """Return an MLP mapping (N, 1, 28, 28) -> (N, 10) logits.

    norm: None | "batch" | "layer"
    Decide, and note in the report, whether norm goes before or after activation.
    """
    raise NotImplementedError("build_mlp")
