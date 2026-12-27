import torch

from src.positional import LearnedPositionalEmbedding, sinusoidal_encoding


def test_sinusoidal_shape_and_first_position():
    encoding = sinusoidal_encoding(10, 8)
    assert encoding.shape == (10, 8)
    torch.testing.assert_close(encoding[0, 0::2], torch.zeros(4))  # sin(0)
    torch.testing.assert_close(encoding[0, 1::2], torch.ones(4))  # cos(0)


def test_learned_embedding_is_trainable_and_keeps_shape():
    layer = LearnedPositionalEmbedding(max_length=10, d_model=8)
    assert layer(torch.zeros(2, 6, 8)).shape == (2, 6, 8)
    assert any(p.requires_grad for p in layer.parameters())
