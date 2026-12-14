# ML with Python — Learning Journey

A practical learning log for a 30-day introduction to machine learning with Python, based on *Introduction to Machine Learning with Python: A Guide for Data Scientists* by Andreas C. Müller and Sarah Guido.

This repository contains my own explanations, small experiments, library practice, and notes as I work through the book. The goal is to understand the concepts and practise them—not to reproduce the textbook.

## Learning goals

- Understand the basic machine-learning workflow.
- Learn how Python libraries support data handling, numerical computing, visualisation, and machine learning.
- Practise with NumPy, SciPy, pandas, Matplotlib, IPython/Jupyter, and scikit-learn.
- Build a small classification model and learn how to evaluate it.
- Keep a day-by-day record of concepts, code experiments, questions, and lessons learned.

## Repository structure

```text
.
├── .gitignore
├── README.md
├── requirements.txt
├── test_ml_packages.py           # Existing local package test script
├── my_first_plot.png             # Existing generated plot (if you choose to track it)
├── libraries/
│   ├── README.md
│   ├── 1-numpy/
│   ├── 2-scipy/
│   │   └── program2.py
│   ├── 3-numpy & scipy/
│   │   └── program3.py
│   ├── 4-space-representation/
│   │   └── program4.py
│   └── 5-matplotlib/
│       └── program-5-sine.py
├── notebooks/
│   └── README.md
└── notes/
    ├── README.md
    ├── day-01-introduction-to-machine-learning.md
    ├── day-02-task-data-and-python-ecosystem.md
    └── day-03-jupyter-and-library-practice.md
```

The `libraries/` filenames above reflect the visible project structure on 14 December 2026. Keep your actual Python files there; this starter bundle does not replace or recreate code that was not shared.

## Environment setup (Windows PowerShell)

If the project already has a `.venv` folder, activate that environment rather than creating another one:

```powershell
.\.venv\Scripts\Activate.ps1
```

Then install the packages into the active virtual environment:

```powershell
python -m pip install -r requirements.txt
python -m pip check
```

Check that the interpreter is the one inside the virtual environment:

```powershell
python -c "import sys; print(sys.executable)"
```

Run the package test script already in the project root:

```powershell
python test_ml_packages.py
```

The earlier `ModuleNotFoundError: No module named 'numpy'` occurred while `.venv` was active. Packages installed into a different user-level Python environment are not automatically available inside `.venv`. Installing from `requirements.txt` with `.venv` active addresses that environment mismatch.

If you have not created a virtual environment yet, use:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Daily notes

Keep one Markdown file per study day in `notes/`. A useful structure is:

1. Date and reading scope.
2. Concepts in your own words.
3. Important examples or applications.
4. What you practised in code.
5. Errors or questions encountered.
6. Main takeaway and next step.

Start with the notes already included for Days 1–3. Update them when you discover a correction or gain a clearer understanding.

## GitHub repository suggestion

**Suggested repository name:** `ml-with-python-learning-journey`

**Suggested description:** `A hands-on 30-day journey learning Python libraries, data handling, and machine learning fundamentals.`

The local folder can remain named `30-days-ml-oreilly-book`; the GitHub repository can use the suggested name.

Before the first push, review what Git is about to track:

```powershell
git status
```

If this folder is not already a Git repository, initialise it:

```powershell
git init
```

Then stage and review the files:

```powershell
git add .
git status
```

Commit the initial work:

```powershell
git commit -m "Add ML learning notes and Day 1-3 practice"
git branch -M main
```

Create an empty repository on GitHub named `ml-with-python-learning-journey` (do not initialise it with a second README if you already have this local README). Then connect and push, replacing `<YOUR-GITHUB-USERNAME>` with your actual username:

```powershell
git remote add origin https://github.com/<YOUR-GITHUB-USERNAME>/ml-with-python-learning-journey.git
git push -u origin main
```

If `git status` already works and `git remote -v` shows an existing remote, do not initialise again or add a duplicate remote. Check the existing configuration first.

For later study sessions:

```powershell
git add .
git commit -m "Add Day 4 pandas and scikit-learn notes"
git push
```

## What not to upload

- Do **not** commit `.venv/`; it contains a local environment and is excluded by `.gitignore`.
- Do not commit passwords, API keys, access tokens, or `.env` files.
- Do not upload scanned textbook pages or redistribute the book. Keep your notes in your own words and cite the book as the source of your learning.
- Generated plots such as `my_first_plot.png` can be committed when they are useful examples and are your own output.

## Progress

- [x] Day 1 — Introduction to Machine Learning (12 December 2026)
- [x] Day 2 — Understanding Your Task and Data; Python and ML libraries (13 December 2026)
- [x] Day 3 — Jupyter Notebook and Python library practice (14 December 2026)
- [ ] Day 4 — pandas, scikit-learn, and the book's conventions

The checkboxes describe the progress reported in the study log. Update them as the project continues.
