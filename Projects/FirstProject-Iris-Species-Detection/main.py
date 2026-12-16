from sklearn.datasets import load_iris

#IN - 1
iris_dataset = load_iris()
print("Keys of iris-dataset: \n{}".format(iris_dataset.keys()))

#IN - 2
print(iris_dataset['DESCR'][:193]+ "\n....")

#IN - 3
print("Target names: {}".format(iris_dataset['target_names']))

#IN - 4
print("Feature names: {}".format(iris_dataset['feature_names']))

#IN - 5
print("Types of data: {}".format(type(iris_dataset['data'])))

#IN - 6
print(("Shape of data: {}".format(iris_dataset['data'].shape)))

#IN - 7
print("First five columns of data: \n {}".format(iris_dataset['data'][:5]))

#IN - 8
print("Type of target: {}".format(type(iris_dataset['target'])))

#IN - 9
print("Shape of targe: {}".format(iris_dataset['target'].shape))

#IN - 10
print("Target: \n{}".format(iris_dataset['target']))