"""Model loading, prediction, and TF-IDF based explanations."""

from __future__ import annotations

import pickle
import warnings
from pathlib import Path

import numpy as np

from .analyzer import SAFE_KEYWORDS, SPAM_KEYWORDS, find_keyword_matches
from .preprocessing import transform_text


MODEL_PATH = Path("model.pkl")
VECTORIZER_PATH = Path("tfidf.pkl")


def load_artifacts():
    """Load the trained model and vectorizer while silencing version warnings."""

    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        with MODEL_PATH.open("rb") as model_file:
            model = pickle.load(model_file)
        with VECTORIZER_PATH.open("rb") as vectorizer_file:
            vectorizer = pickle.load(vectorizer_file)
    return model, vectorizer


def _spam_class_index(model) -> int:
    classes = list(getattr(model, "classes_", [0, 1]))
    return classes.index(1) if 1 in classes else len(classes) - 1


def _probabilities(model, vector) -> tuple[float, float]:
    spam_index = _spam_class_index(model)
    if hasattr(model, "predict_proba"):
        probabilities = model.predict_proba(vector)[0]
        spam_probability = float(probabilities[spam_index])
        legitimate_probability = float(1 - spam_probability)
        return legitimate_probability, spam_probability
    prediction = int(model.predict(vector)[0])
    return (0.15, 0.85) if prediction == 1 else (0.85, 0.15)


def predict_email(text: str, model, vectorizer) -> dict:
    processed_text = transform_text(text)
    vector = vectorizer.transform([processed_text])
    prediction = int(model.predict(vector)[0])
    legitimate_probability, spam_probability = _probabilities(model, vector)
    confidence = spam_probability if prediction == 1 else legitimate_probability
    important_words = get_important_words(vector, model, vectorizer)

    return {
        "processed_text": processed_text,
        "prediction": "Spam" if prediction == 1 else "Legitimate",
        "is_spam": prediction == 1,
        "confidence": confidence,
        "spam_probability": spam_probability,
        "legitimate_probability": legitimate_probability,
        "important_words": important_words,
        "spam_keywords": rank_keyword_matches(text, SPAM_KEYWORDS, important_words),
        "safe_keywords": rank_keyword_matches(text, SAFE_KEYWORDS, important_words),
    }


def get_important_words(vector, model, vectorizer, limit: int = 10) -> list[tuple[str, float]]:
    """Rank active TF-IDF features by approximate spam contribution."""

    feature_names = np.asarray(vectorizer.get_feature_names_out())
    active_indices = vector.nonzero()[1]
    if active_indices.size == 0:
        return []

    tfidf_values = np.asarray(vector[:, active_indices].todense()).ravel()
    if hasattr(model, "feature_log_prob_") and len(model.feature_log_prob_) >= 2:
        spam_index = _spam_class_index(model)
        ham_index = 1 - spam_index if len(model.feature_log_prob_) == 2 else 0
        weights = model.feature_log_prob_[spam_index][active_indices] - model.feature_log_prob_[ham_index][active_indices]
        scores = tfidf_values * weights
    else:
        scores = tfidf_values

    ranked = sorted(
        zip(feature_names[active_indices], scores),
        key=lambda item: abs(float(item[1])),
        reverse=True,
    )
    return [(word, float(score)) for word, score in ranked[:limit]]


def rank_keyword_matches(
    text: str, keywords: list[str], important_words: list[tuple[str, float]]
) -> list[tuple[str, float]]:
    matches = find_keyword_matches(text, keywords)
    score_lookup = {word.lower(): abs(score) for word, score in important_words}
    ranked = sorted(
        ((match, score_lookup.get(match.lower(), 0.0)) for match in matches),
        key=lambda item: item[1],
        reverse=True,
    )
    return ranked
