# SET-7 | Q2: K-Means – Iris dataset

import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.cluster import KMeans
data = load_iris()
x = data.data
model = KMeans(n_clusters=3, random_state=1, n_init=10)
model.fit(x)
print("Cluster labels:")
print(model.labels_)

print("Cluster centers:")
print(model.cluster_centers_)
# Plot clusters using petal length and petal width
plt.figure()
plt.scatter(x[:, 2], x[:, 3], c=model.labels_, cmap="viridis", s=60)
plt.scatter(model.cluster_centers_[:, 2], model.cluster_centers_[:, 3],
            c="red", marker="X", s=200, label="Centers")
plt.xlabel("Petal Length")
plt.ylabel("Petal Width")
plt.title("K-Means Clustering - Iris")
plt.legend()
plt.grid(True)
plt.show()
