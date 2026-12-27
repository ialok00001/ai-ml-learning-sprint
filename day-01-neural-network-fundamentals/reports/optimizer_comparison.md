# Experiment: Optimizer comparison on Fashion-MNIST

Notebook: [`day01_neural_network_fundamentals.ipynb`](../notebooks/day01_neural_network_fundamentals.ipynb)

## Research question

Do SGD, SGD with momentum and Adam differ in convergence speed and generalization from the same initial weights? How much of the difference depends on the learning rate and the random seed?

## Hypothesis

_Written after the runs, from general theory, so it is not a prediction made in advance._

- Adam should converge fastest at a small shared learning rate, because it scales the step for each parameter.
- Momentum should speed up SGD, because steps in a consistent direction add up.
- Tuning the learning rate for each optimizer should shrink the gaps.

## Background

- **SGD** moves the weights against the gradient: w ← w − lr · g.
- **Momentum** adds a running sum of past gradients: v ← μv + g, then w ← w − lr · v. With a steady gradient, the effective step grows by up to 1 / (1 − μ): 2x for μ = 0.5 and 10x for μ = 0.9.
- **Adam** divides a running mean of the gradient by the square root of a running mean of its square. Its step size depends much less on the size of the gradient.

The same learning rate therefore does not mean the same step size for each optimizer.

## Experimental setup

- Dataset and source: [Fashion-MNIST](https://github.com/zalandoresearch/fashion-mnist), through `torchvision`. 28 × 28 grayscale images, 10 classes, scaled to [0, 1]
- Licence: MIT
- Split: 48,000 training, 12,000 validation, 10,000 test images. The training/validation split uses seed 42
- Model / architecture: MLP, 784 → 256 → 128 → 10 with ReLU, 235,146 parameters
- Loss / objective: cross-entropy
- Optimizer: SGD, SGD with momentum 0.5, SGD with momentum 0.9, Adam (PyTorch defaults apart from the learning rate)
- Hardware: Apple M4, PyTorch MPS backend, macOS 27.3
- Software versions: Python 3.15.3, PyTorch 2.16.0, torchvision 0.29.2, scikit-learn 1.10.0
- Random seed(s): 0, 1 and 2 for the seed comparison, 0 elsewhere
- Configuration: batch size 64, no weight decay, no learning-rate schedule, no early stopping

## Method

Only the setting being studied changes. Runs with the same seed start from the same weights and see the batches in the same order.

1. **Convergence:** all four optimizers at learning rate 1e-3 for 50 epochs, 1 seed.
2. **Seeds:** the same comparison for 20 epochs with 3 seeds.
3. **Learning rate:** 1e-4, 1e-3, 1e-2 and 1e-1 for each optimizer, 20 epochs, 1 seed.
4. **Final test:** the combination with the best validation accuracy is evaluated once on the test set.

Plain SGD is the baseline. All comparisons and choices use the validation set.

## Results

### Shared learning rate of 1e-3

Validation accuracy, mean ± standard deviation over 3 seeds:

| Condition | After 1 epoch | After 20 epochs | Epochs to reach 80% |
|---|---:|---:|---:|
| SGD | 32.5% | 74.8% ± 0.3 | Not within 20 |
| SGD, momentum 0.5 | 46.6% | 81.3% ± 0.3 | 17 |
| SGD, momentum 0.9 | 66.3% | 86.2% ± 0.1 | 4 |
| Adam | 85.0% | 89.3% ± 0.1 | 1 |

The ranking is the same for all three seeds.

![Mean and spread over three seeds](../figures/Seeds_mean_spread.png)

After 50 epochs, 1 seed:

| Condition | Training accuracy | Validation accuracy | Lowest validation loss | Final validation loss |
|---|---:|---:|---:|---:|
| SGD | 82.9% | 82.6% | 0.514 (epoch 50) | 0.514 |
| SGD, momentum 0.5 | 85.1% | 84.5% | 0.447 (epoch 50) | 0.447 |
| SGD, momentum 0.9 | 90.6% | 88.6% | 0.329 (epoch 50) | 0.329 |
| Adam | 97.6% | 89.3% | 0.312 (epoch 15) | 0.621 |

![Training and validation loss](../figures/Loss_Overall.png)

### Learning rate tuned for each optimizer

Validation accuracy after 20 epochs, 1 seed. The best value in each row is bold.

| Condition | 1e-4 | 1e-3 | 1e-2 | 1e-1 |
|---|---:|---:|---:|---:|
| SGD | 49.9% | 75.1% | 86.3% | **88.8%** |
| SGD, momentum 0.5 | 60.6% | 81.1% | 87.7% | **89.0%** |
| SGD, momentum 0.9 | 74.8% | 86.1% | **89.1%** | 87.4% |
| Adam | 88.2% | **89.2%** | 87.5% | 10.0% |

![Learning-rate sensitivity](../figures/Learning_rate_sensitivity.png)

### Final test

Adam with learning rate 1e-3 had the best validation accuracy (89.22%). Its **test accuracy is 88.70%**.

Shirt is the hardest class, with 66.3% correct. The most common mistakes are Shirt predicted as T-Shirt (153 of 1,000) and Pullover predicted as Coat (131 of 1,000).

![Confusion matrix on the test set](../figures/Confusion_Matrix.png)

## Analysis

- **Convergence speed:** at a shared learning rate, the optimizers clearly differ, and the gaps are much larger than the spread between seeds.
- **The learning rate explains most of the gap:** Adam leads plain SGD by 14.5 points at 1e-3, but by only 0.4 points when each uses its best rate. The 1e-3 comparison mainly shows that this rate is too small for SGD in 20 epochs.
- **Momentum behaves like a larger step:** more momentum moves the best learning rate down, from 0.1 to 0.01. This fits the 1 / (1 − μ) factor.
- **Overfitting:** Adam's validation loss doubles after epoch 15 while its accuracy stays near 89%. One likely reason is that the model becomes more confident in its wrong answers; this was not measured. The SGD runs at 1e-3 show no such rise, but they also fit the training data less, so this is not evidence that SGD generalizes better.
- **Too large a rate:** Adam at 0.1 ends at 10%, the level of random guessing.

## Limitations

- The learning-rate sweep uses one seed, and the tuned optimizers differ by less than half a point. That is too small to rank them.
- SGD and momentum 0.5 did best at 0.1, the largest rate tried. A higher rate might be better.
- The four learning rates are 10x apart, so the true best values may lie between them.
- Only one small model, one dataset and one batch size were tested.
- An earlier version of the notebook plotted test curves, so the test set was not perfectly unseen. No setting was chosen from it.

## Conclusion

At a shared learning rate of 1e-3, Adam converges fastest and reaches the best accuracy, for every seed tested. Once each optimizer has its own learning rate, all four reach 88.8% to 89.2% on validation, and this experiment cannot separate them. Here, choosing a suitable learning rate mattered more than choosing the optimizer.

## Next experiments

1. Repeat the tuned comparison with at least 5 seeds.
2. Extend and refine the learning-rate grid, including values above 0.1 for SGD.
3. Add early stopping or weight decay and check whether Adam's overfitting shrinks.
4. Try a small convolutional network to see whether Shirt, T-Shirt and Coat become easier to separate.
