# 13. Neural Network Basics

A neural network is a model made of layers.

```text
input -> hidden layers -> output
```

## Terms

| Term | Meaning |
| --- | --- |
| Weight | learned multiplier |
| Bias | learned offset |
| Activation function | function that adds nonlinearity |
| Loss | prediction error |
| Gradient Descent | update weights to reduce loss |
| Backpropagation | compute gradients backward through network |

Vietnamese notes:

| Term | Note |
| --- | --- |
| Activation function | hàm kích hoạt |
| Gradient Descent | thuật toán giảm dần theo gradient |
| Backpropagation | lan truyền ngược |

## Common Activation Functions

| Function | Use |
| --- | --- |
| Sigmoid | output between 0 and 1 |
| ReLU | simple and popular |
| Tanh | output between -1 and 1 |
| Softmax | multi-class classification |
