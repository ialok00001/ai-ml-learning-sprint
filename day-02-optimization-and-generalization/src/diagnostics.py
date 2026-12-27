"""Look inside a network while it trains."""


def gradient_norms(model):
    """Return {parameter_name: L2 norm of its gradient}.

    Call after loss.backward() and before optimizer.zero_grad().
    """
    raise NotImplementedError("gradient_norms")


def capture_activations(model, x):
    """Run x through the model and return {layer_name: activation tensor on CPU}.

    Hint: module.register_forward_hook. Remove the hooks afterwards.
    """
    raise NotImplementedError("capture_activations")


def dead_unit_fraction(activation):
    """Fraction of units that output 0 for every example in the batch."""
    raise NotImplementedError("dead_unit_fraction")
