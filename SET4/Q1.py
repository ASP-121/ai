# SET-4 | Q1: Decision Tree Classifier – salary CSV

# CSV file: salary.csv
# Required columns: Experience, SalaryClass
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.tree import DecisionTreeClassifier, plot_tree
data = pd.read_csv("salary.csv")
x = data[["Experience"]]
y = data["SalaryClass"]
model = DecisionTreeClassifier(random_state=0)
model.fit(x, y)
value = float(input("Enter experience in years: "))
result = model.predict([[value]])
print("Predicted salary class:", result[0])
# Draw the decision tree
plt.figure(figsize=(10, 6))
plot_tree(model, feature_names=["Experience"],
          class_names=[str(v) for v in model.classes_],
          filled=True, rounded=True)
plt.title("Salary Decision Tree")
plt.show()
# Draw the salary dataset
plt.figure()
colors = pd.factorize(y)[0]
plt.scatter(data["Experience"], colors, c=colors, cmap="viridis", s=80)
plt.xlabel("Experience")
plt.ylabel("Salary Class (encoded)")
plt.title("Salary Dataset")
plt.grid(True)
plt.show()
