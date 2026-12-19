# ML with Python - Learning Journey

A practical 30-day learning log based on *Introduction to Machine Learning with Python: A Guide for Data Scientists* by Andreas C. Müller and Sarah Guido.

This repository records my own explanations, Python experiments, notes, and small projects as I work through the book. The focus is on understanding the workflow and practising the tools, not reproducing the textbook.

## Learning goals

- Understand the basic machine-learning workflow, from defining a task to evaluating a model.
- Learn how Python libraries support numerical computing, data handling, visualisation, and machine learning.
- Practise with NumPy, SciPy, pandas, Matplotlib, IPython/Jupyter, and scikit-learn.
- Explore a dataset, prepare training and test data, build a classifier, and evaluate its predictions.
- Maintain a record of concepts, code experiments, questions, errors, and lessons learned.

## Repository structure

```text
.
├── .github/
├── .gitignore
├── README.md
├── requirements.txt
├── test_ml_packages.py
├── my_first_plot.png
├── data-conversion/
│   └── <data conversion and inspection practice>
├── First-Model/
│   ├── main.py
│   └── evaluate.py
├── libraries/
│   ├── 1-numpy/
│   ├── 2-scipy/
│   ├── 3-numpy & scipy/
│   ├── 4-space-representation/
│   ├── 5-matplotlib/
│   ├── 6-pandas/
│   └── 7-scikit-learn/
│       └── main.py
├── notebooks/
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
└── Projects/
    └── FirstProject-Iris-Species-Detection/
        └── main.py
```

The `data-conversion/` and `First-Model/` folders reflect the new folders shown in the working tree. Confirm the exact filenames and nesting in VS Code and adjust this tree if your files are stored in different subfolders.

## Environment setup

The project uses a Python virtual environment so that its dependencies are kept separate from other Python installations.

### Windows PowerShell

Activate the existing environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install the dependencies into that active environment:

```powershell
python -m pip install -r requirements.txt
python -m pip check
```

Confirm which Python interpreter is active:

```powershell
python -c "import sys; print(sys.executable)"
python --version
```

Run the package check script:

```powershell
python test_ml_packages.py
```

If the virtual environment has not been created yet:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Install packages only after activating `.venv`. Installing a package into a different Python installation does not automatically make it available inside this environment.

## Daily learning notes

Each study day has its own Markdown file in `notes/`. Each note records:

1. The date and reading pages or section.
2. The concepts studied, explained in my own words.
3. The code I practised and what each part does.
4. What I observed from the output.
5. Questions, mistakes, or concepts to revisit.
6. The next step in the learning journey.

The day number follows the learning sequence in the book, not the number of calendar days elapsed. A missed study day does not need a replacement number; continue with the next lesson when study resumes.

## Progress

- [x] Day 1 - Introduction to Machine Learning (12 December 2026)
- [x] Day 2 - Understanding Your Task and Data; Python and the ML ecosystem (13 December 2026)
- [x] Day 3 - Jupyter Notebook and Python library practice (14 December 2026)
- [x] Day 4 - pandas, scikit-learn, and Python environment checks (completed 16 December 2026)
- [x] Day 5 - Exploring the Iris dataset: samples, features, and targets (completed 16 December 2026)
- [x] Day 6 - Measuring success: preparing training and test data (completed 17 December 2026)
- [x] Day 7 - First things first: looking at and preparing data for inspection (completed 18 December 2026)
- [x] Day 8 - Building the first model with k-nearest neighbors and evaluating predictions (completed 19 December 2026)

## Current project: Iris classification

The Iris exercise now demonstrates the main stages of a basic supervised-learning workflow:

1. **Explore the dataset:** Inspect the description, species names, feature names, sample measurements, and target labels.
2. **Prepare and inspect data:** Convert or arrange the measurements in a readable form for inspection. The `data-conversion/` folder holds the related practice.
3. **Split the dataset:** Use `train_test_split()` to divide features and labels into training and test portions. The current default split produces 112 training samples and 38 test samples, each with four features.
4. **Create and fit a model:** Use `KNeighborsClassifier(n_neighbors=1)` and fit it with `X_train` and `y_train`.
5. **Predict:** Use `predict()` to classify a new flower from its four measurements.
6. **Evaluate:** Predict the held-out test samples and compare the predictions with `y_test`. For a classifier, `knn.score(X_test, y_test)` returns the mean accuracy.

The `First-Model/main.py` example demonstrates creating the KNN model and predicting a new flower. `First-Model/evaluate.py` adds predictions for the test set and calculates the test accuracy. Check the actual paths in the working tree and adjust the names above if needed.

## Chapter 1 checkpoint

Chapter 1 introduced the full shape of a basic machine-learning task: understand the problem and data, inspect and prepare the dataset, separate training and test data, fit a model, predict, and evaluate. The Iris example connects these steps in one practical classification exercise.

A summary and outlook are recorded in `notes/chapter-01-summary-and-outlook.md`.

## What should not be committed

- Do not commit `.venv/`; it is a local environment and should be excluded in `.gitignore`.
- Do not commit passwords, API keys, access tokens, or `.env` files.
- Do not upload scanned textbook pages or redistribute the book. Keep notes in my own words and cite the book as the learning source.
- Generated plots may be committed when they are useful outputs created by the project.

## Reference

Müller, Andreas C., and Sarah Guido. *Introduction to Machine Learning with Python: A Guide for Data Scientists*. O'Reilly Media.
