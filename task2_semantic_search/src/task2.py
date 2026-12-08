from pathlib import Path
import json
import re
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
FAQ_PATH = ROOT / "data" / "faqs.csv"
REPORTS = ROOT / "reports"
REPORTS.mkdir(exist_ok=True)
MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

STOP_WORDS = {
    "a", "an", "and", "are", "as", "at", "be", "can", "do", "for", "from",
    "how", "i", "in", "is", "it", "my", "of", "on", "the", "to", "what",
    "when", "where", "which", "who", "with", "should"
}


def cosine_similarity(a, b):
    """Calculate cosine similarity from scratch using NumPy."""
    a = np.asarray(a, dtype=np.float64)
    b = np.asarray(b, dtype=np.float64)
    if a.shape != b.shape:
        raise ValueError("Both vectors must have the same shape")
    denominator = np.linalg.norm(a) * np.linalg.norm(b)
    if denominator == 0:
        return 0.0
    return float(np.dot(a, b) / denominator)


def tokenize(text):
    return [
        word for word in re.findall(r"[a-z0-9]+", str(text).lower())
        if word not in STOP_WORDS
    ]


def load_faqs():
    faqs = pd.read_csv(FAQ_PATH)
    required = {"faq_id", "category", "question", "answer"}
    if not required.issubset(faqs.columns):
        raise ValueError(f"FAQ CSV must contain columns: {sorted(required)}")
    if len(faqs) != 12:
        raise ValueError(f"Expected 12 FAQs, found {len(faqs)}")
    return faqs


def keyword_search(query, top_k=3, faqs=None):
    """Return FAQ matches ranked by meaningful query-word overlap."""
    if faqs is None:
        faqs = load_faqs()
    query_words = set(tokenize(query))
    if not query_words:
        return []

    matches = []
    for _, row in faqs.iterrows():
        faq_words = set(tokenize(row["question"] + " " + row["answer"]))
        common_words = query_words.intersection(faq_words)
        score = len(common_words) / len(query_words)
        if common_words and score >= 0.5:
            matches.append({
                "faq_id": row["faq_id"],
                "category": row["category"],
                "question": row["question"],
                "answer": row["answer"],
                "score": round(float(score), 4),
                "matched_words": ", ".join(sorted(common_words)),
            })
    matches.sort(key=lambda item: (-item["score"], item["faq_id"]))
    return matches[:top_k]


def load_embedding_model():
    try:
        from sentence_transformers import SentenceTransformer
    except ImportError as exc:
        raise RuntimeError(
            "sentence-transformers is missing. Run: py -m pip install -r requirements.txt"
        ) from exc
    return SentenceTransformer(MODEL_NAME)


def semantic_search(query, top_k=3, faqs=None, model=None, faq_embeddings=None):
    """Embed the query and return top_k FAQ questions by manual cosine similarity."""
    if faqs is None:
        faqs = load_faqs()
    if model is None:
        model = load_embedding_model()
    if faq_embeddings is None:
        faq_embeddings = model.encode(
            faqs["question"].tolist(), convert_to_numpy=True
        )
    query_vector = model.encode([query], convert_to_numpy=True)[0]

    results = []
    for position, (_, row) in enumerate(faqs.iterrows()):
        score = cosine_similarity(query_vector, faq_embeddings[position])
        results.append({
            "faq_id": row["faq_id"],
            "category": row["category"],
            "question": row["question"],
            "answer": row["answer"],
            "score": round(score, 4),
        })
    results.sort(key=lambda item: (-item["score"], item["faq_id"]))
    return results[:top_k]


def main():
    faqs = load_faqs()
    queries = [
        "I cannot log in",
        "when is salary credited",
        "work from home rules",
    ]
    expected_relevant_faq = {
        "I cannot log in": "FAQ01",
        "when is salary credited": "FAQ09",
        "work from home rules": "FAQ03",
    }

    model = load_embedding_model()
    faq_embeddings = model.encode(
        faqs["question"].tolist(), convert_to_numpy=True
    )

    comparison_rows = []
    win_rows = []
    semantic_details = {}
    for query in queries:
        keyword = keyword_search(query, top_k=3, faqs=faqs)
        semantic = semantic_search(
            query, top_k=3, faqs=faqs, model=model,
            faq_embeddings=faq_embeddings
        )
        keyword_top = keyword[0]["faq_id"] if keyword else "No match"
        semantic_top = semantic[0]["faq_id"] if semantic else "No match"
        comparison_rows.append({
            "Query": query,
            "Keyword result": keyword_top,
            "Semantic result": f"{semantic_top} ({semantic[0]['score']:.4f})" if semantic else "No match",
        })
        semantic_details[query] = semantic
        correct_id = expected_relevant_faq[query]
        if semantic_top == correct_id and keyword_top != correct_id:
            win_rows.append({
                "Query": query,
                "Keyword top result": keyword_top,
                "Semantic top result": semantic_top,
                "Why semantic search wins": (
                    "The query uses different wording from the FAQ. Embeddings compare meaning, "
                    "so they can retrieve the relevant FAQ even without exact shared keywords."
                ),
            })

    comparison = pd.DataFrame(comparison_rows)
    comparison.to_csv(REPORTS / "keyword_vs_semantic_comparison.csv", index=False)
    pd.DataFrame([
        {"Query": q, "Keyword results": " | ".join(x["faq_id"] for x in keyword_search(q, faqs=faqs)) or "No match"}
        for q in queries
    ]).to_csv(REPORTS / "keyword_search_results.csv", index=False)
    (REPORTS / "semantic_top3_results.json").write_text(
        json.dumps(semantic_details, indent=2), encoding="utf-8"
    )
    (REPORTS / "semantic_wins_explanation.json").write_text(
        json.dumps(win_rows[:2], indent=2), encoding="utf-8"
    )

    print("FAQ count:", len(faqs))
    print("Categories:", faqs["category"].value_counts().to_dict())
    print("Embedding model:", MODEL_NAME)
    print("Embedding matrix shape:", tuple(faq_embeddings.shape))
    print("\nKEYWORD VS SEMANTIC COMPARISON")
    print(comparison.to_string(index=False))
    print("\nSEMANTIC SEARCH WINS (up to 2 required examples)")
    for win in win_rows[:2]:
        print(f"- {win['Query']}: keyword={win['Keyword top result']}; semantic={win['Semantic top result']}")
        print("  Reason:", win["Why semantic search wins"])
    if len(win_rows) < 2:
        print("WARNING: Fewer than two semantic wins were observed. Review the FAQ wording and model output; do not invent wins.")


if __name__ == "__main__":
    main()
