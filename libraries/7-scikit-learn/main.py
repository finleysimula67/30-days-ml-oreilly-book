from sklearn.model_selection import train_test_split
from sklearn.datasets import load_iris

iris_dataset = load_iris()
X_train , X_test , y_train , y_test = train_test_split(
iris_dataset['data'], iris_dataset['target'], random_state = 0)

print("X_train Shape: {}".format(X_train.shape))
print("Y_train Shape: {}".format(y_train.shape))

print("X_test Shape: {}".format(X_test.shape))
print("Y_test Shape: {}".format(y_test.shape))
