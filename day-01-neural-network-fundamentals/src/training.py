import torch

# Create training and testing functions
def train(dataloader, model, loss_fn, optimizer, device):
    loss_sum = 0
    denom = 0

    model.train()
    for batch, (X, y) in enumerate(dataloader):
        X, y = X.to(device), y.to(device)

        # Compute prediction error
        pred = model(X)
        loss = loss_fn(pred, y)

        # Backpropagation
        loss.backward()
        optimizer.step()
        optimizer.zero_grad()


        loss_sum += loss.item() * len(y)
        denom += len(y)

    return loss_sum/denom


def test(dataloader, model, loss_fn, device):
    size = len(dataloader.dataset)
    num_batches = len(dataloader)
    model.eval()
    loss_sum, denom = 0, 0
    with torch.no_grad():
        for X, y in dataloader:
            X, y = X.to(device), y.to(device)
            pred = model(X)
            loss_sum += loss_fn(pred, y).item() * len(y)
            denom += len(y)

    return loss_sum/denom


def accuracy(dataloader, model, device):
    correct = 0
    total = 0

    model.eval()

    with torch.no_grad():
        for X, y in dataloader:
            X, y = X.to(device), y.to(device)

            pred = model(X)
            predicted = pred.argmax(dim=1)

            correct += (predicted == y).sum().item()
            total += len(y)

    return correct / total