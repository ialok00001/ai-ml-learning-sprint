"""Extract hidden representations."""


def extract_activations(model, dataloader, layer_names, device, max_examples=None):
    """Return ({layer_name: (N, features) tensor}, (N,) labels), all on CPU.

    Hint: forward hooks, model.eval(), torch.no_grad(). Remove the hooks.
    """
    raise NotImplementedError("extract_activations")
