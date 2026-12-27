import pytest
import torch
import torch.nn.functional as F

from src.attention import (
    MultiHeadAttention,
    causal_mask,
    scaled_dot_product_attention,
)


@pytest.fixture
def qkv():
    torch.manual_seed(0)
    return tuple(torch.randn(2, 5, 8) for _ in range(3))


def test_output_and_weight_shapes(qkv):
    output, weights = scaled_dot_product_attention(*qkv)
    assert output.shape == (2, 5, 8)
    assert weights.shape == (2, 5, 5)


def test_weights_sum_to_one(qkv):
    _, weights = scaled_dot_product_attention(*qkv)
    torch.testing.assert_close(weights.sum(-1), torch.ones(2, 5))


def test_matches_pytorch(qkv):
    output, _ = scaled_dot_product_attention(*qkv)
    torch.testing.assert_close(output, F.scaled_dot_product_attention(*qkv))


def test_causal_mask_values():
    expected = torch.tensor([[1, 0, 0], [1, 1, 0], [1, 1, 1]], dtype=torch.bool)
    assert torch.equal(causal_mask(3), expected)


def test_causal_mask_blocks_the_future(qkv):
    _, weights = scaled_dot_product_attention(*qkv, mask=causal_mask(5))
    future = torch.triu(torch.ones(5, 5, dtype=torch.bool), diagonal=1)
    assert torch.all(weights[:, future] == 0)


def test_multi_head_shapes():
    output, weights = MultiHeadAttention(d_model=16, n_heads=4)(torch.randn(2, 5, 16))
    assert output.shape == (2, 5, 16)
    assert weights.shape == (2, 4, 5, 5)


def test_heads_must_divide_model_dimension():
    with pytest.raises(ValueError):
        MultiHeadAttention(d_model=10, n_heads=3)
