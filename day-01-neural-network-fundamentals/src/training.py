"""Data loading, training and evaluation used by the Day 1 notebook."""

import torch
from torch.utils.data import BatchSampler, DataLoader, RandomSampler, SequentialSampler, TensorDataset


def make_loader(images, labels, batch_size, device, shuffle=False):
    """Batches of (N, 1, 28, 28) images in [0, 1] and their labels.

    images: uint8 tensor (N, 28, 28), labels: integer tensor (N,)
    The whole set is kept on the device, which is about 3x faster here than
    converting images one by one.
    """
    data = TensorDataset(images.unsqueeze(1).float().div(255).to(device), labels.to(device))
    sampler = RandomSampler(data) if shuffle else SequentialSampler(data)
    batches = BatchSampler(sampler, batch_size, drop_last=False)
    return DataLoader(data, sampler=batches, batch_size=None)


def train(dataloader, model, loss_fn, optimizer, device):
    """Train for one epoch: update the weights once per batch."""
    model.train()
    for X, y in dataloader:
        X, y = X.to(device), y.to(device)
        loss = loss_fn(model(X), y)  # forward pass
        loss.backward()  # gradients
        optimizer.step()  # update the weights
        optimizer.zero_grad()  # clear the gradients for the next batch


def evaluate(dataloader, model, loss_fn, device):
    """Return (mean loss, accuracy) without changing the model."""
    model.eval()
    loss_sum, correct, total = 0.0, 0, 0
    with torch.no_grad():
        for X, y in dataloader:
            X, y = X.to(device), y.to(device)
            logits = model(X)
            loss_sum += loss_fn(logits, y) * len(y)
            correct += (logits.argmax(dim=1) == y).sum()
            total += len(y)
    return float(loss_sum) / total, int(correct) / total


def predict(dataloader, model, device):
    """Return (predictions, labels) on the CPU, in dataloader order."""
    model.eval()
    predictions, labels = [], []
    with torch.no_grad():
        for X, y in dataloader:
            predictions.append(model(X.to(device)).argmax(dim=1).cpu())
            labels.append(y.cpu())
    return torch.cat(predictions), torch.cat(labels)
