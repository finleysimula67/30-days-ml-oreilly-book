# Testing Python libraries for Machine Learning

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import sklearn
import IPython

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score


print("=== PYTHON ML ENVIRONMENT TEST ===\n")

# 1. NumPy
print("1. Testing NumPy")

numbers = np.array([10, 20, 30, 40, 50])

print("Array:", numbers)
print("Mean:", np.mean(numbers))
print("NumPy version:", np.__version__)


# 2. pandas
print("\n2. Testing pandas")

data = {
    "Name": ["Ram", "Hari", "Sita"],
    "Marks": [80, 90, 85]
}

df = pd.DataFrame(data)

print(df)
print("Pandas version:", pd.__version__)


# 3. Matplotlib
print("\n3. Testing Matplotlib")

x = [1, 2, 3, 4, 5]
y = [10, 20, 30, 40, 50]

plt.plot(x, y, marker="o")
plt.title("My First ML Environment Test")
plt.xlabel("X Values")
plt.ylabel("Y Values")
plt.savefig("my_first_plot.png")

plt.show()

print("Matplotlib version:", plt.matplotlib.__version__)
print("Graph saved successfully.")


# 4. IPython
print("\n4. Testing IPython")

print("IPython version:", IPython.__version__)


# 5. Scikit-learn
print("\n5. Testing Scikit-learn")

# Load the Iris dataset
iris = load_iris()

X = iris.data
y = iris.target

# Divide the dataset into training and testing data
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42
)

# Create a K-Nearest Neighbors model
model = KNeighborsClassifier(n_neighbors=3)

# Train the model
model.fit(X_train, y_train)

# Make predictions
predictions = model.predict(X_test)

# Calculate accuracy
accuracy = accuracy_score(y_test, predictions)

print("Scikit-learn version:", sklearn.__version__)
print("Total Iris samples:", len(X))
print("Training samples:", len(X_train))
print("Testing samples:", len(X_test))
print("Model accuracy:", accuracy * 100, "%")


print("\n=== ALL TESTS COMPLETED ===")