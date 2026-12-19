# Import the required libraries
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
import numpy as np

# Load the Iris flower dataset
iris_dataset = load_iris()

# Store flower measurements and their correct species labels
X = iris_dataset["data"]
y = iris_dataset["target"]

# Divide the data into training data and testing data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, random_state=0
)

# Create a KNN model that uses the nearest 1 neighbour
knn = KNeighborsClassifier(n_neighbors=1)

# Train the model using the training data and their labels
knn.fit(X_train, y_train)

# Create a new flower with four measurements for prediction
X_new = np.array([[5, 2.9, 1, 0.2]])

# Display the shape of the new data (1 flower, 4 measurements)
print("X_new.shape: {}".format(X_new.shape))

# Predict the species of the new flower
prediction = knn.predict(X_new)

# Display the predicted numerical label
print("Prediction: {}".format(prediction))

# Convert the numerical label into the actual flower species name
print("Prediction target name: {}".format(
    iris_dataset["target_names"][prediction]
))

y_pred = knn.predict(X_test)
print("Test set prediction:\n{}".format(y_pred))

print("Test set score: {:.2f}".format(np.mean(y_pred == y_test)))

print("Test set score: {:.2f}".format(knn.score(X_test, y_test)))