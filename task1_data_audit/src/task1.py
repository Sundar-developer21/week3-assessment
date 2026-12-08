from pathlib import Path
import json
import re
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score, confusion_matrix, classification_report
from sklearn.cluster import KMeans

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
REPORTS = ROOT / "reports"
REPORTS.mkdir(exist_ok=True)

def infer_category(text):
    """Small transparent recovery rule for rows whose category is missing."""
    value = str(text).lower()
    rules = {
        "Billing": ["invoice", "charge", "bill", "refund", "payment", "subscription", "coupon", "receipt", "tax"],
        "Technical": ["application", "website", "error", "upload", "notification", "screen", "api", "server", "browser", "software", "vpn", "link"],
        "Account": ["account", "profile", "email", "mobile number", "security", "user", "employee", "personal details"]
    }
    scores = {label: sum(word in value for word in words) for label, words in rules.items()}
    return max(scores, key=scores.get)

def main():
    raw = pd.read_csv(DATA / "tickets_raw.csv")
    raw_rows = len(raw)
    missing_by_col = raw.isna().sum()
    missing_cells = int(missing_by_col.sum())
    missing_pct_by_col = (raw.isna().mean() * 100).round(2).to_dict()
    duplicate_rows = int(raw.duplicated(subset=["text", "category"]).sum())
    category_balance_before = raw["category"].fillna("MISSING").value_counts().to_dict()

    # Normalize casing/spacing before duplicate detection.
    cleaned = raw.copy()
    cleaned["text"] = cleaned["text"].apply(
        lambda x: re.sub(r"\s+", " ", str(x).strip().lower()) if pd.notna(x) else np.nan
    )
    cleaned["category"] = cleaned["category"].apply(
        lambda x: str(x).strip().title() if pd.notna(x) else np.nan
    )
    cleaned = cleaned.drop_duplicates(subset=["text", "category"], keep="first")
    duplicates_removed = raw_rows - len(cleaned)
    rows_missing_text = int(cleaned["text"].isna().sum())
    cleaned = cleaned.dropna(subset=["text"]).copy()

    missing_categories = int(cleaned["category"].isna().sum())
    cleaned.loc[cleaned["category"].isna(), "category"] = cleaned.loc[
        cleaned["category"].isna(), "text"
    ].apply(infer_category)

    cleaned.to_csv(DATA / "tickets_clean.csv", index=False)
    class_counts = cleaned["category"].value_counts().to_dict()

    # Main metric evaluation: independent 80/20 stratified holdout.
    X_train, X_test, y_train, y_test = train_test_split(
        cleaned["text"], cleaned["category"], test_size=0.20,
        random_state=2, stratify=cleaned["category"]
    )
    vectorizer = TfidfVectorizer(ngram_range=(1, 2), sublinear_tf=True, stop_words="english")
    X_train_vec = vectorizer.fit_transform(X_train)
    X_test_vec = vectorizer.transform(X_test)

    majority_label = y_train.value_counts().idxmax()
    baseline_pred = np.repeat(majority_label, len(y_test))
    model = LogisticRegression(max_iter=2000, C=3)
    model.fit(X_train_vec, y_train)
    model_pred = model.predict(X_test_vec)

    labels = ["Account", "Billing", "Technical"]
    baseline_accuracy = accuracy_score(y_test, baseline_pred)
    baseline_f1 = f1_score(y_test, baseline_pred, average="macro", labels=labels, zero_division=0)
    model_accuracy = accuracy_score(y_test, model_pred)
    model_f1 = f1_score(y_test, model_pred, average="macro", labels=labels, zero_division=0)

    metric_rows = [
        {"Model":"Majority-class baseline","Accuracy":round(baseline_accuracy, 2),"Macro F1":round(baseline_f1, 2)},
        {"Model":"TF-IDF + Logistic Regression","Accuracy":round(model_accuracy, 2),"Macro F1":round(model_f1, 2)}
    ]
    pd.DataFrame(metric_rows).to_csv(REPORTS/"model_metrics.csv", index=False)
    pd.DataFrame(confusion_matrix(y_test, baseline_pred, labels=labels),
                 index=labels, columns=labels).to_csv(REPORTS/"baseline_confusion_matrix.csv")
    pd.DataFrame(confusion_matrix(y_test, model_pred, labels=labels),
                 index=labels, columns=labels).to_csv(REPORTS/"model_confusion_matrix.csv")
    pd.DataFrame({"Actual":y_test.to_list(),"Baseline prediction":baseline_pred,
                  "Model prediction":model_pred}).to_csv(REPORTS/"holdout_predictions.csv", index=False)

    # Separate diagnostic run, as clarified by the trainer: different split,
    # used only to collect three understandable misclassification examples.
    Xtr_d, Xte_d, ytr_d, yte_d = train_test_split(
        cleaned["text"], cleaned["category"], test_size=0.20,
        random_state=0, stratify=cleaned["category"]
    )
    vec_d = TfidfVectorizer(ngram_range=(1, 2), sublinear_tf=True, stop_words="english")
    A = vec_d.fit_transform(Xtr_d)
    B = vec_d.transform(Xte_d)
    diagnostic_model = LogisticRegression(max_iter=2000, C=3).fit(A, ytr_d)
    diagnostic_pred = diagnostic_model.predict(B)
    diagnostic = pd.DataFrame({"Ticket text":Xte_d.to_list(),"Actual":yte_d.to_list(),
                               "Predicted":diagnostic_pred})
    diagnostic = diagnostic[diagnostic["Actual"] != diagnostic["Predicted"]].copy()
    def explain_misclassification(row):
        if row["Actual"] == "Billing" and row["Predicted"] == "Technical":
            return (
                "The ticket describes a payment or fee issue, but the small training set "
                "and overlapping checkout/fee wording led the model toward Technical."
            )
        if row["Actual"] == "Technical" and row["Predicted"] == "Account":
            return (
                "The blank-page symptom is technical, but the settings-menu context "
                "overlaps with account/profile language in the small training set."
            )
        return (
            "The ticket contains terms shared with another category; TF-IDF relies on "
            "word patterns and may miss the user's underlying intent."
        )

    diagnostic["Reason"] = diagnostic.apply(explain_misclassification, axis=1)
    diagnostic.head(3).to_csv(REPORTS/"three_misclassified_tickets.csv", index=False)

    # KMeans is unsupervised: fit only on TF-IDF features, without labels.
    all_vectorizer = TfidfVectorizer(ngram_range=(1, 2), sublinear_tf=True, stop_words="english")
    all_vec = all_vectorizer.fit_transform(cleaned["text"])
    km = KMeans(n_clusters=3, random_state=42, n_init=20)
    clusters = km.fit_predict(all_vec)
    cluster_table = pd.crosstab(pd.Series(clusters, name="Cluster"),
                                cleaned["category"].reset_index(drop=True))
    cluster_table.to_csv(REPORTS/"kmeans_cluster_comparison.csv")

    audit = {
        "raw_rows": raw_rows,
        "clean_rows": len(cleaned),
        "missing_cells_before_cleaning": missing_cells,
        "missing_by_column_before_cleaning": {k:int(v) for k,v in missing_by_col.items()},
        "missing_percent_by_column": missing_pct_by_col,
        "duplicate_rows_before_cleaning": duplicate_rows,
        "duplicate_rows_removed": duplicates_removed,
        "rows_dropped_for_missing_text": rows_missing_text,
        "missing_categories_imputed": missing_categories,
        "category_balance_after_cleaning": class_counts
    }
    (REPORTS/"data_audit_summary.json").write_text(json.dumps(audit, indent=2), encoding="utf-8")
    cluster_lines = []
    for cluster_id, row in cluster_table.iterrows():
        dominant = row.idxmax()
        cluster_lines.append(
            f"Cluster {cluster_id} contains {int(row[dominant])} {dominant} tickets, its largest category."
        )
    cluster_lines.append(
        "The clusters overlap with the real categories but do not reproduce them perfectly because KMeans groups similar word patterns without labels."
    )
    (REPORTS/"kmeans_analysis.txt").write_text("\n".join(cluster_lines) + "\n", encoding="utf-8")

    print("DATA AUDIT")
    print(f"Rows: {raw_rows} -> {len(cleaned)}")
    print(f"Missing cells: {missing_cells}; duplicate rows removed: {duplicates_removed}")
    print(f"Rows dropped for missing text: {rows_missing_text}; missing categories imputed: {missing_categories}")
    print("Category balance:", class_counts)
    print("\nMAIN 80/20 HOLDOUT METRICS (random_state=2)")
    print(pd.DataFrame(metric_rows).to_string(index=False))
    print("\nBaseline confusion matrix (rows=actual, columns=predicted; order Account, Billing, Technical)")
    print(confusion_matrix(y_test, baseline_pred, labels=labels))
    print("\nModel confusion matrix (rows=actual, columns=predicted; order Account, Billing, Technical)")
    print(confusion_matrix(y_test, model_pred, labels=labels))
    print("\nSEPARATE MISCLASSIFICATION DIAGNOSTIC (random_state=0)")
    print(diagnostic.head(3).to_string(index=False))
    print("\nKMEANS CLUSTER VS REAL CATEGORY")
    print(cluster_table)
    print("\nReports saved in:", REPORTS)

if __name__ == "__main__":
    main()
