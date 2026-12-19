# ML with Python - Learning Journey

A practical 30-day learning journey based on *Introduction to Machine Learning with Python: A Guide for Data Scientists* by Andreas C. Müller and Sarah Guido.

This repository documents my learning through Python experiments, practical exercises, notes, and small machine-learning projects. The goal is to understand the concepts, explore the tools, and apply what I learn through implementation rather than simply reproduce the textbook.

## Learning Objectives

- Understand the fundamentals of machine learning and its applications.
- Learn how to identify machine-learning tasks and understand the data required to solve them.
- Practise Python libraries used in data science and machine learning.
- Understand datasets, samples, features, and target labels.
- Learn how to inspect, convert, and prepare data for machine-learning tasks.
- Understand training data, test data, and model evaluation.
- Build classification models using scikit-learn.
- Maintain practical notes and code examples throughout the learning journey.

## Technologies and Libraries

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| NumPy | Numerical computing and array operations |
| SciPy | Scientific and technical computing |
| pandas | Data manipulation and analysis |
| Matplotlib | Data visualisation |
| IPython | Interactive Python environment |
| Jupyter Notebook | Interactive coding and experimentation |
| scikit-learn | Machine-learning algorithms and utilities |

## Repository Structure

```text
.
├── .github/
├── .gitignore
├── README.md
├── requirements.txt
├── test_ml_packages.py
├── my_first_plot.png
│
├── data-conversion/
│   └── main.py
│
├── First-Model/
│   └── k-Nearest-Neighbors-model/
│       ├── architecture/
│       │   └── KNN Iris Classification Infographic.png
│       ├── Evaluating-model/
│       │   └── evaluate.py
│       └── train-model/
│           └── main.py
│
├── libraries/
│   ├── 1-numpy/
│   ├── 2-scipy/
│   ├── 3-numpy & scipy/
│   ├── 4-space-representation/
│   ├── 5-matplotlib/
│   ├── 6-pandas/
│   └── 7-scikit-learn/
│       └── main.py
│
├── notebooks/
│
├── notes/
│   ├── day-01-introduction-to-machine-learning.md
│   ├── day-02-task-data-and-python-ecosystem.md
│   ├── day-03-jupyter-and-library-practice.md
│   ├── day-04-pandas-and-python-environment.md
│   ├── day-05-exploring-the-iris-dataset.md
│   ├── day-06-training-and-test-data.md
│   ├── day-07-first-things-first-look-at-your-data.md
│   ├── day-08-building-your-first-model-knn.md
│   └── chapter-01-summary-and-outlook.md
│
└── Projects/
    └── FirstProject-Iris-Species-Detection/
        └── main.py
```

The structure represents the organisation of the learning exercises and projects. Update the tree whenever files or folders are renamed, added, or removed.

## Environment Setup

This project uses a Python virtual environment to keep dependencies isolated from other Python installations.

### Windows PowerShell

Activate the existing virtual environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install the required packages:

```powershell
python -m pip install -r requirements.txt
python -m pip check
```

Verify the active Python interpreter:

```powershell
python -c "import sys; print(sys.executable)"
python --version
```

Run the package verification script:

```powershell
python test_ml_packages.py
```

### Creating a New Virtual Environment

If a virtual environment does not already exist:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Always activate `.venv` before installing or using the project's dependencies. Packages installed in a different Python environment are not automatically available inside this virtual environment.

## Learning Documentation

The `notes/` directory contains separate Markdown files documenting the concepts, explanations, practical exercises, observations, and questions from the learning journey.

The documentation includes:

- Machine-learning fundamentals and problem understanding.
- Python libraries and the data science ecosystem.
- Data handling and exploration with pandas.
- Understanding samples, features, and target labels.
- Training and test data preparation.
- Building and evaluating a K-Nearest Neighbors classifier.
- A consolidated summary and outlook for Chapter 1.

The numbered daily notes follow the book's learning sequence. They serve as individual study records, while the README provides an overview of the overall project.

## Practical Work: Iris Classification

The Iris dataset is used as an introductory example to understand the supervised machine-learning workflow.

The project explores the following stages:

### 1. Dataset Exploration

Load the Iris dataset using scikit-learn and inspect its description, feature names, species names, measurement values, and target labels.

### 2. Data Conversion and Inspection

Practise arranging the dataset into a readable and structured format for easier inspection and understanding.

Related exercise:

`data-conversion/main.py`

### 3. Training and Test Data Preparation

Use `train_test_split()` from `sklearn.model_selection` to divide the feature data and corresponding labels into training and test sets.

The default split reserves approximately:

- 75% of the samples for training.
- 25% of the samples for testing.

For the 150-sample Iris dataset, this produces 112 training samples and 38 test samples, each containing four features.

Related exercise:

`libraries/7-scikit-learn/main.py`

### 4. Building a Classification Model

Use the K-Nearest Neighbors algorithm through `KNeighborsClassifier()`.

The initial experiment uses:

```python
knn = KNeighborsClassifier(n_neighbors=1)
```

The model learns from the training data using `fit()`.

Related exercise:

`First-Model/k-Nearest-Neighbors-model/train-model/main.py`

### 5. Making Predictions

Use `predict()` to classify a new flower based on its four measurements.

The predicted numerical label can be converted into a readable species name using the dataset's `target_names`.

### 6. Evaluating Model Performance

Evaluate the classifier using the held-out test data.

Two approaches are demonstrated:

```python
y_pred = knn.predict(X_test)
```

Compare the predicted labels with the actual labels:

```python
np.mean(y_pred == y_test)
```

Alternatively, use:

```python
knn.score(X_test, y_test)
```

Both approaches calculate the classification accuracy on the supplied test data.

Related exercise:

`First-Model/k-Nearest-Neighbors-model/Evaluating-model/evaluate.py`

The current KNN experiment uses one nearest neighbor as an introductory example. Its performance is not evidence that this setting is optimal for every classification problem.

## Chapter 1 - Key Takeaways

Chapter 1 introduces the foundations of a machine-learning workflow, from understanding a problem and its data to training a model and evaluating its predictions.

The Iris classification exercise brings together the main concepts:

- Understanding the machine-learning task.
- Inspecting datasets and identifying features and target labels.
- Preparing and splitting data.
- Training a classification model.
- Making predictions using new data.
- Evaluating model performance.

A more detailed summary and future learning direction are documented in:

`notes/chapter-01-summary-and-outlook.md`

## Project Guidelines

- Keep `.venv/` out of version control. It is a local Python environment and should be excluded through `.gitignore`.
- Never commit passwords, API keys, access tokens, or sensitive `.env` files.
- Do not upload scanned textbook pages or redistribute copyrighted book content.
- Write learning notes in your own words and cite the book as the source.
- Commit useful code examples, diagrams, and generated visualisations created during the learning process.
- Keep code, study notes, and larger practical projects organised in their respective directories.

## Reference

Müller, Andreas C., and Sarah Guido. *Introduction to Machine Learning with Python: A Guide for Data Scientists*. O'Reilly Media.