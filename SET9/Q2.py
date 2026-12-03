# SET-9 | Q2: Perceptron – OR Logic Gate

import matplotlib.pyplot as plt
data = [([0, 0], 0), ([0, 1], 1), ([1, 0], 1), ([1, 1], 1)]
w1, w2, b = 0, 0, 0
for epoch in range(10):
    for x, target in data:
        total = x[0] * w1 + x[1] * w2 + b
        out = 1 if total > 0 else 0
        error = target - out
        w1 += error * x[0]
        w2 += error * x[1]
        b += error
print("OR Gate")
for x, target in data:
    out = 1 if x[0]*w1 + x[1]*w2 + b > 0 else 0
    print(x, "=", out)
# Draw OR gate output graph
plt.figure()
plt.scatter([0, 0, 1, 1], [0, 1, 0, 1],
            c=[0, 1, 1, 1], cmap="coolwarm", s=180)
plt.xlabel("Input x1")
plt.ylabel("Input x2")
plt.title("OR Gate Output")
plt.grid(True)
plt.show()
# Draw perceptron network
plt.figure()
plt.axis("off")
plt.scatter([0.2, 0.2, 0.8], [0.7, 0.3, 0.5], s=900)
plt.text(0.2, 0.7, "x1", ha="center", va="center")
plt.text(0.2, 0.3, "x2", ha="center", va="center")
plt.text(0.8, 0.5, "OR", ha="center", va="center")
plt.plot([0.28, 0.72], [0.68, 0.53])
plt.plot([0.28, 0.72], [0.32, 0.47])
plt.title("Perceptron Network")
plt.show()
