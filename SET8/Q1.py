# SET-8 | Q1: Locally Weighted Regression

import numpy as np
import matplotlib.pyplot as plt
# Sample data: study hours and marks
x = np.array([1, 2, 3, 4, 5, 6], dtype=float)
y = np.array([35, 40, 50, 55, 65, 70], dtype=float)
def predict(query):
    weights = np.exp(-((x - query) ** 2) / (2 * 1.0 ** 2))
    X = np.column_stack((np.ones(len(x)), x))
    W = np.diag(weights)
    b = np.linalg.pinv(X.T @ W @ X) @ X.T @ W @ y
    return b[0] + b[1] * query
value = float(input("Enter study hours: "))
print("Predicted marks:", round(predict(value), 2))
# Draw the regression curve
points = np.linspace(min(x), max(x), 100)
values = [predict(p) for p in points]
plt.scatter(x, y, label="Training data")
plt.plot(points, values, label="LWR prediction")
plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.title("Locally Weighted Regression")
plt.legend()
plt.grid(True)
plt.show()
