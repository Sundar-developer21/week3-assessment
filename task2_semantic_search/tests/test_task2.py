import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from task2 import cosine_similarity, keyword_search, load_faqs

def test_cosine_identical_vectors():
    assert abs(cosine_similarity([1, 2], [1, 2]) - 1.0) < 1e-9

def test_cosine_orthogonal_vectors():
    assert abs(cosine_similarity([1, 0], [0, 1])) < 1e-9

def test_zero_vector():
    assert cosine_similarity([0, 0], [1, 2]) == 0.0

def test_keyword_search_login_returns_no_false_match():
    faqs = load_faqs()
    assert keyword_search("I cannot log in", faqs=faqs) == []

def test_faq_count():
    assert len(load_faqs()) == 12
