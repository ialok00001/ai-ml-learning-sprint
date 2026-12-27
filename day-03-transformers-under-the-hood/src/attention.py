"""Attention from scratch.

Shape letters: B batch, H heads, T sequence length, D model dim, K = D / H.
Mask convention: boolean, True = this position MAY be attended to.
"""

from torch import nn


def causal_mask(length, device=None):
    """Return a (T, T) boolean mask where position i sees only positions <= i."""
    raise NotImplementedError("causal_mask")


def scaled_dot_product_attention(query, key, value, mask=None):
    """Return (output, weights).

    query, key, value: (..., T, K)
    mask:              broadcastable to (..., T, T)
    output:            (..., T, K)
    weights:           (..., T, T), each row sums to 1
    """
    # TODO 1: scores = Q K^T / sqrt(K). Why divide by sqrt(K)?
    # TODO 2: apply the mask before the softmax. Why not after?
    # TODO 3: softmax over the last dimension, then weight the values
    raise NotImplementedError("scaled_dot_product_attention")


class MultiHeadAttention(nn.Module):
    """Split D into H heads, attend in parallel, then recombine."""

    def __init__(self, d_model, n_heads):
        super().__init__()
        if d_model % n_heads != 0:
            raise ValueError("d_model must be divisible by n_heads")
        self.d_model = d_model
        self.n_heads = n_heads
        # TODO: create the Q, K, V and output projections
        raise NotImplementedError("MultiHeadAttention.__init__")

    def forward(self, x, mask=None):
        """x: (B, T, D) -> output (B, T, D), weights (B, H, T, T)."""
        raise NotImplementedError("MultiHeadAttention.forward")


class DecoderBlock(nn.Module):
    """Attention + feed-forward, each with a residual connection and LayerNorm."""

    def __init__(self, d_model, n_heads, d_ff):
        super().__init__()
        raise NotImplementedError("DecoderBlock.__init__")

    def forward(self, x, mask=None):
        """x: (B, T, D) -> (B, T, D)."""
        raise NotImplementedError("DecoderBlock.forward")
