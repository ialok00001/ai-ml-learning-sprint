"""Ways of telling a Transformer where each token is."""

from torch import nn


def sinusoidal_encoding(length, d_model):
    """Return a (T, D) tensor: sin on even dimensions, cos on odd ones."""
    raise NotImplementedError("sinusoidal_encoding")


class LearnedPositionalEmbedding(nn.Module):
    """One trainable vector per position."""

    def __init__(self, max_length, d_model):
        super().__init__()
        raise NotImplementedError("LearnedPositionalEmbedding.__init__")

    def forward(self, x):
        """x: (B, T, D) -> x + position vectors, same shape."""
        raise NotImplementedError("LearnedPositionalEmbedding.forward")


def apply_rope(x):
    """Optional: rotate (B, H, T, K) queries or keys by position (RoPE)."""
    raise NotImplementedError("apply_rope")
