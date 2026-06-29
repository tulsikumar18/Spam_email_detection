"""Email statistics, risk indicators, and link heuristics."""

from __future__ import annotations

import re
from dataclasses import dataclass
from urllib.parse import urlparse

from .preprocessing import plain_words


URL_PATTERN = re.compile(r"https?://[^\s<>()]+|www\.[^\s<>()]+", re.IGNORECASE)
EMAIL_PATTERN = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
PHONE_PATTERN = re.compile(r"(?:(?:\+?\d{1,3}[-.\s]?)?(?:\(?\d{3}\)?[-.\s]?)?\d{3}[-.\s]?\d{4,})")
MONEY_PATTERN = re.compile(r"[$₹€£]\s?\d+|\d+\s?(?:usd|inr|eur|gbp|dollars|rupees)", re.IGNORECASE)
NUMBER_PATTERN = re.compile(r"\b\d+(?:[.,]\d+)?\b")
SPECIAL_PATTERN = re.compile(r"[^A-Za-z0-9\s]")

SPAM_KEYWORDS = [
    "congratulations",
    "winner",
    "free",
    "click",
    "prize",
    "urgent",
    "claim",
    "limited offer",
    "lottery",
    "bonus",
    "cash",
    "reward",
    "guaranteed",
    "exclusive",
    "act now",
    "verify",
    "password",
    "otp",
    "bank",
]
SAFE_KEYWORDS = [
    "meeting",
    "project",
    "schedule",
    "invoice",
    "report",
    "team",
    "agenda",
    "update",
    "review",
    "attached",
    "client",
    "deadline",
]
URGENT_TERMS = {"urgent", "immediately", "asap", "limited", "expire", "deadline", "act now"}
PERSONAL_INFO_TERMS = {
    "password",
    "otp",
    "pin",
    "ssn",
    "social security",
    "bank details",
    "credit card",
    "login",
    "verify account",
}
SHORTENER_DOMAINS = {
    "bit.ly",
    "tinyurl.com",
    "t.co",
    "goo.gl",
    "ow.ly",
    "is.gd",
    "buff.ly",
    "cutt.ly",
    "rebrand.ly",
}
SUSPICIOUS_LINK_TERMS = {"login", "verify", "claim", "free", "prize", "gift", "bank", "secure", "update"}


@dataclass(frozen=True)
class LinkFinding:
    url: str
    status: str
    reasons: list[str]


def extract_urls(text: str) -> list[str]:
    urls = URL_PATTERN.findall(text)
    cleaned_urls = [url.rstrip(".,;:!?)]}") for url in urls]
    return [
        url if url.startswith(("http://", "https://")) else f"https://{url}"
        for url in cleaned_urls
    ]


def get_email_statistics(text: str) -> dict[str, int]:
    words = plain_words(text)
    urls = extract_urls(text)
    return {
        "Total Words": len(words),
        "Character Count": len(text),
        "Number of URLs": len(urls),
        "Email Addresses Found": len(EMAIL_PATTERN.findall(text)),
        "Phone Numbers Found": len(PHONE_PATTERN.findall(text)),
        "Currency Symbols": len(re.findall(r"[$₹€£]", text)),
        "Numbers": len(NUMBER_PATTERN.findall(text)),
        "Special Characters": len(SPECIAL_PATTERN.findall(text)),
    }


def detect_risk_indicators(text: str) -> list[str]:
    lower_text = text.lower()
    words = plain_words(text)
    upper_words = [word for word in words if len(word) > 2 and word.isupper()]
    risks: list[str] = []

    if extract_urls(text):
        risks.append("Contains URL")
    if PHONE_PATTERN.search(text):
        risks.append("Contains Phone Number")
    if MONEY_PATTERN.search(text):
        risks.append("Contains Money Amount")
    if upper_words and len(upper_words) >= max(2, len(words) // 5):
        risks.append("Uses ALL CAPS")
    if text.count("!") >= 3:
        risks.append("Excessive Exclamation Marks")
    if any(term in lower_text for term in URGENT_TERMS):
        risks.append("Urgent Language")
    if any(term in lower_text for term in PERSONAL_INFO_TERMS):
        risks.append("Requests Personal Information")
    return risks


def find_keyword_matches(text: str, keywords: list[str]) -> list[str]:
    lower_text = text.lower()
    matches = [keyword.title() for keyword in keywords if keyword in lower_text]
    return sorted(set(matches))


def analyze_link(url: str) -> LinkFinding:
    parsed = urlparse(url)
    domain = parsed.netloc.lower().split("@")[-1]
    path = parsed.path.lower()
    reasons: list[str] = []

    if domain in SHORTENER_DOMAINS:
        reasons.append("shortened URL")
    if re.fullmatch(r"\d{1,3}(?:\.\d{1,3}){3}", domain):
        reasons.append("IP address domain")
    if domain.count("-") >= 2 or len(domain) > 35:
        reasons.append("unusual domain")
    if any(term in domain or term in path for term in SUSPICIOUS_LINK_TERMS):
        reasons.append("suspicious keyword")
    if parsed.scheme != "https":
        reasons.append("not HTTPS")

    return LinkFinding(
        url=url,
        status="Potentially Suspicious" if reasons else "Looks Safe",
        reasons=reasons or ["no obvious risk signals"],
    )


def analyze_links(text: str) -> list[LinkFinding]:
    return [analyze_link(url) for url in extract_urls(text)]
