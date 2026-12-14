# Machine Learning with Python

A practical 30-day study of machine learning fundamentals, Python's scientific computing ecosystem, and hands-on experimentation.

## Overview

This repository documents my study of *Introduction to Machine Learning with Python: A Guide for Data Scientists* by Andreas C. Müller and Sarah Guido.

It contains practical implementations, library experiments, Jupyter notebooks, and concise technical notes developed throughout the learning process.

The emphasis is on understanding fundamental concepts, exploring their implementations, and applying them through independent experimentation.

## Learning Objectives

- Understand fundamental machine learning concepts and workflows.
- Explore numerical and scientific computing with NumPy and SciPy.
- Work with structured datasets using pandas.
- Visualise data using Matplotlib.
- Develop interactive workflows using IPython and Jupyter Notebook.
- Implement and evaluate introductory machine learning models using scikit-learn.

## Repository Structure

```text
30-days-ml-oreilly-book/
├── .github/
├── libraries/
│   ├── 1-numpy/
│   ├── 2-scipy/
│   ├── 3-numpy & scipy/
│   ├── 4-space-representation/
│   └── 5-matplotlib/
├── notebooks/
├── notes/
│   ├── day-01-introduction-to-machine-learning.md
│   ├── day-02-task-data-and-python-ecosystem.md
│   └── day-03-jupyter-and-library-practice.md
├── .gitignore
├── README.md
├── requirements.txt
├── test_ml_packages.py
└── my_first_plot.png
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Primary programming language |
| NumPy | Numerical computing |
| SciPy | Scientific computing |
| pandas | Data manipulation and analysis |
| Matplotlib | Data visualisation |
| IPython | Interactive Python execution |
| Jupyter Notebook | Interactive development and experimentation |
| scikit-learn | Machine learning |

## Environment Setup

The project uses a Python virtual environment to isolate dependencies.

**1. Clone the repository**

```powershell
git clone https://github.com/YOUR_USERNAME/30-days-ml-oreilly-book.git
cd 30-days-ml-oreilly-book
```

**2. Create and activate a virtual environment**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**3. Install dependencies**

```powershell
python -m pip install -r requirements.txt
```

**4. Verify the environment**

```powershell
python -m pip check
python test_ml_packages.py
```

## Learning Documentation

The `notes/` directory contains daily Markdown documentation covering key concepts, technical explanations, practical observations, and learning outcomes.

The `libraries/` and `notebooks/` directories contain code experiments and interactive exercises associated with the topics studied.

## Progress

| Day | Subject | Status |
|---|---|---|
| 01 | Introduction to Machine Learning | Completed |
| 02 | Understanding Tasks, Data and the Python Ecosystem | Completed |
| 03 | Jupyter Notebook and Python Library Practice | Completed |
| 04 | pandas and scikit-learn | Upcoming |

## Scope

This is an independent learning project intended to document practical progress and develop a foundational understanding of machine learning with Python.

All implementations and explanations are developed for educational purposes. The repository does not reproduce or redistribute the textbook's copyrighted content.

---

**Reference:** Müller, A. C., & Guido, S. *Introduction to Machine Learning with Python: A Guide for Data Scientists.* O'Reilly Media.
