# SET-5 | Q2: Multi-Layer Feed Forward Neural Network (MLFFNN)

import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import accuracy_score
data = load_iris()
x = data.data
y = data.target
x_train, x_test, y_train, y_test = train_test_split(
    x, y, test_size=0.2, random_state=1
)
model = MLPClassifier(hidden_layer_sizes=(10, 5), max_iter=1000, random_state=1)
model.fit(x_train, y_train)
pred = model.predict(x_test)
print("Accuracy:", accuracy_score(y_test, pred))
sample = [[5.1, 3.5, 1.4, 0.2]]
print("Predicted class:", data.target_names[model.predict(sample)[0]])
# Plot training error
plt.plot(model.loss_curve_)
plt.xlabel("Iterations")
plt.ylabel("Loss")
plt.title("MLFFNN Training Error")
plt.grid(True)
plt.show()
# Draw the network structure
plt.figure()
plt.axis("off")
layers_x = [0.15, 0.5, 0.85]
layer_names = ["4 Input\nfeatures", "10 Hidden\nneurons", "3 Output\nclasses"]
for xx, name in zip(layers_x, layer_names):
    plt.scatter([xx], [0.5], s=1800)
    plt.text(xx, 0.5, name, ha="center", va="center")
plt.plot([0.23, 0.42], [0.5, 0.5])
plt.plot([0.58, 0.77], [0.5, 0.5])
plt.title("MLFFNN Structure")
plt.show()
