# SET-6 | Q2: K-Nearest Neighbors – Iris dataset

import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score
data = load_iris()
x_train, x_test, y_train, y_test = train_test_split(
    data.data, data.target, test_size=0.2, random_state=1
)
model = KNeighborsClassifier(n_neighbors=3)
model.fit(x_train, y_train)
pred = model.predict(x_test)
print("Accuracy:", accuracy_score(y_test, pred))
sample = [[5.1, 3.5, 1.4, 0.2]]
print("Predicted flower:", data.target_names[model.predict(sample)[0]])
# Visualize test data using petal length and petal width
plt.figure()
plt.scatter(x_test[:, 2], x_test[:, 3], c=pred, cmap="viridis", s=70)
plt.xlabel("Petal Length")
plt.ylabel("Petal Width")
plt.title("KNN Iris Classification")
plt.grid(True)
plt.show()
