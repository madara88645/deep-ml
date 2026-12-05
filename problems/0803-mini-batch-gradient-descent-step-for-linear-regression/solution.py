import numpy as np

def mini_batch_gd_step(X: np.ndarray, y: np.ndarray, weights: np.ndarray, bias: float, batch_indices: list, lr: float) -> np.ndarray:

    X_batch = X[batch_indices]
    y_batch = y[batch_indices]

    predictions = X_batch @ weights + bias
    errors = predictions - y_batch
    scale = 2 / len(batch_indices)

    weight_gradient = scale * (X_batch.T @ errors)
    bias_gradient = scale * errors.sum()

    new_weights = weights - lr * weight_gradient
    new_bias = bias - lr * bias_gradient

    return np.concatenate((new_weights, [new_bias]))