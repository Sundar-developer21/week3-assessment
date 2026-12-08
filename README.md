# Week 3 Assessment – ML/AI Fundamentals

This repository contains the completed work for all four Week 3 assessment tasks.

## Task 1 – Data Audit and Model Evaluation
- Audited 46 raw support tickets for missing values, duplicates and inconsistent casing.
- Cleaned the dataset to 38 rows and documented the cleaning summary.
- Compared a majority-class baseline with TF-IDF + Logistic Regression using an 80/20 holdout.
- Saved accuracy, macro F1, confusion matrices and three diagnostic misclassifications.
- Applied KMeans to TF-IDF features without using category labels, then compared clusters with the known categories.

## Task 2 – Embeddings and Semantic Search
- Created 12 FAQs across HR, IT and Payroll.
- Generated Sentence Transformers embeddings with `all-MiniLM-L6-v2`.
- Implemented cosine similarity with NumPy, plus keyword and semantic search.
- Compared the required three queries and documented two semantic-search wins.
- Included unit tests for cosine similarity, zero vectors, keyword search and FAQ count.

## Task 3 – Tokens, Cost and LLM Experiments
- Counted tokens for four text samples with `tiktoken`.
- Estimated monthly input/output usage and cost using the assessment's assumed prices.
- Compared five model responses at temperatures 0.0 and 1.0.
- Compared a normal prompt with a prompt that explicitly instructs the model to admit uncertainty.

## Task 4 – Solution Decision Framework
- Compared five business cases and selected an appropriate technical approach for each.
- Identified constraints, human review requirements and cases where AI should not be used.
- Prepared a one-page technical proposal for contract question answering and a presentation script.

## Project Structure
- `task1_data_audit/` – source data, Python script and audit/model reports.
- `task2_semantic_search/` – FAQ data, semantic-search code, tests and result reports.
- `task3_tokens_cost/` – token/cost and Gemini experiment scripts with results.
- `task4_decision_framework/` – decision framework, technical proposal and presentation script.

## Setup
Use Python 3.10+ (the project was developed and tested in a Python 3.14 environment).

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
```

Run individual tasks from the repository root:

```powershell
python .\task1_data_audit\src\task1.py
python .\task2_semantic_search\src\task2.py
python .\task3_tokens_cost\src\task3.py
python -m pytest .\task2_semantic_search\tests\ -v
```

The semantic-search task downloads the Sentence Transformers model on its first run and therefore requires internet access. The Gemini experiment scripts require a `GEMINI_API_KEY` environment variable.

## API Key Safety
Create a local `.env` file based on `.env.example` and add your own key. Never commit `.env` or share it publicly. The `.env` file is excluded by `.gitignore`.

## Notes
- Cost estimates use the prices supplied in the earlier training exercise; they are assumptions, not a live price quote.
- The Task 1 holdout contains a small number of examples. Its metrics are the assessment run's results and should not be interpreted as a robust production performance estimate.
