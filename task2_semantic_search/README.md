# Week 3 Assessment – Task 2: Embeddings and Semantic Search

## PDF requirements
- Create 12 FAQ questions across HR, IT and Payroll.
- Embed them using Sentence Transformers or the trainer's embedding API.
- Implement `cosine_similarity(a, b)` yourself with NumPy.
- Implement `semantic_search(query, top_k=3)` and `keyword_search(query)`.
- Test: `I cannot log in`, `when is salary credited`, `work from home rules`.
- Show two queries where semantic search wins and explain why.
- Submit code and a comparison table: Query | Keyword result | Semantic result.

## Windows PowerShell setup
Use `py` because the training PC has used the Python Launcher:

```powershell
py -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
py -m pip install --upgrade pip
py -m pip install -r requirements.txt
py src/task2.py
```

The first successful run downloads `sentence-transformers/all-MiniLM-L6-v2`; internet is required for that first download. Later runs can use the cached model.

## Project files
- `data/faqs.csv`: 12 FAQs (HR, IT, Payroll).
- `src/task2.py`: manual NumPy cosine similarity, keyword search, embedding-based semantic search and report generation.
- `reports/`: generated after the script runs successfully.
- `tests/test_task2.py`: basic tests for cosine similarity and keyword search.

## Expected generated reports
- `keyword_search_results.csv`
- `keyword_vs_semantic_comparison.csv`
- `semantic_top3_results.json`
- `semantic_wins_explanation.json`

Important: similarity scores are generated from the actual embedding model at run time. Do not type expected scores manually or call keyword/TF-IDF matching semantic search.
