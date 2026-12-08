# Week 3 - Task 1: Data Audit and Model Evaluation

## Setup (Windows PowerShell)
```powershell
py -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
py src/task1.py
```

## What the script does
- Audits 46 raw tickets, including duplicates, missing values and inconsistent casing.
- Cleans the data and writes `data/tickets_clean.csv`.
- Evaluates a majority-class baseline and TF-IDF + Logistic Regression using an 80/20 stratified holdout.
- Runs a separate diagnostic split to list three misclassified examples, as clarified by the trainer.
- Runs KMeans without category labels and compares clusters with the real categories.

## Important
The main accuracy/F1 metrics come only from the fixed 80/20 holdout (`random_state=2`).
The three error examples come from a separate diagnostic run (`random_state=0`); do not mix those results with the main holdout metrics.
