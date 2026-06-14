"""Tiny single-neuron network for AND logic."""

import math


def sigmoid(x):
    return 1 / (1 + math.exp(-x))


def sigmoid_derivative(output):
    return output * (1 - output)


def train_and_gate(epochs=5000, lr=0.5):
    data = [
        ((0, 0), 0),
        ((0, 1), 0),
        ((1, 0), 0),
        ((1, 1), 1),
    ]
    w1, w2, bias = 0.1, -0.2, 0.0

    for _ in range(epochs):
        for (x1, x2), y in data:
            output = sigmoid(w1 * x1 + w2 * x2 + bias)
            error = y - output
            grad = error * sigmoid_derivative(output)
            w1 += lr * grad * x1
            w2 += lr * grad * x2
            bias += lr * grad
    return w1, w2, bias


def predict(x1, x2, weights):
    w1, w2, bias = weights
    return sigmoid(w1 * x1 + w2 * x2 + bias)


if __name__ == "__main__":
    weights = train_and_gate()
    print("weights:", tuple(round(value, 3) for value in weights))
    for x1 in [0, 1]:
        for x2 in [0, 1]:
            print((x1, x2), round(predict(x1, x2, weights), 3))
