"""Text preprocessing helpers for the spam classifier."""

from __future__ import annotations

import re
import string

import nltk
from nltk.corpus import stopwords
from nltk.stem.porter import PorterStemmer


_STEMMER = PorterStemmer()


def _ensure_nltk_resource(resource: str, download_name: str) -> None:
    try:
        nltk.data.find(resource)
    except LookupError:
        nltk.download(download_name, quiet=True)


def ensure_nltk_data() -> None:
    """Download small NLTK resources only when they are missing."""

    _ensure_nltk_resource("tokenizers/punkt", "punkt")
    _ensure_nltk_resource("corpora/stopwords", "stopwords")


def tokenize_text(text: str) -> list[str]:
    """Return lowercase word tokens with a regex fallback for locked-down hosts."""

    text = text.lower()
    try:
        return nltk.word_tokenize(text)
    except LookupError:
        return re.findall(r"[a-z0-9]+", text)


def transform_text(text: str) -> str:
    """Match the preprocessing used while training the TF-IDF model."""

    ensure_nltk_data()
    words = [token for token in tokenize_text(text) if token.isalnum()]
    stop_words = set(stopwords.words("english"))
    filtered = [
        word for word in words if word not in stop_words and word not in string.punctuation
    ]
    stemmed = [_STEMMER.stem(word) for word in filtered]
    return " ".join(stemmed)


def plain_words(text: str) -> list[str]:
    """Words used for readable heuristics and UI badges."""

    return re.findall(r"[A-Za-z][A-Za-z0-9'-]*", text)
