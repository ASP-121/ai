# SET-10 | Q2: Feed Forward Network – Backpropagation

import numpy as np
import matplotlib.pyplot as plt
# XOR input and output
x = np.array([[0,0], [0,1], [1,0], [1,1]], dtype=float)
y = np.array([[0], [1], [1], [0]], dtype=float)
np.random.seed(1)
w1 = np.random.rand(2, 2)
w2 = np.random.rand(2, 1)
b1 = np.zeros((1, 2))
b2 = np.zeros((1, 1))
rate = 0.5
errors = []
def sigmoid(z):
    return 1 / (1 + np.exp(-z))
for epoch in range(10000):
    # Forward propagation
    h = sigmoid(x @ w1 + b1)
    out = sigmoid(h @ w2 + b2)
    error = y - out
    errors.append(np.mean(error ** 2))
    # Backpropagation
    d_out = error * out * (1 - out)
    d_h = (d_out @ w2.T) * h * (1 - h)
    # Update weights and biases
    w2 += rate * (h.T @ d_out)
    b2 += rate * np.sum(d_out, axis=0, keepdims=True)
    w1 += rate * (x.T @ d_h)
    b1 += rate * np.sum(d_h, axis=0, keepdims=True)
print("Final error:", round(errors[-1], 5))
print("Predicted output:")
print(np.round(out, 2))
# Plot error reduction
plt.plot(errors)
plt.xlabel("Epoch")
plt.ylabel("Mean Squared Error")
plt.title("Backpropagation Error")
plt.grid(True)
plt.show()
