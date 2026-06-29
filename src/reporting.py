"""PDF report generation for prediction results."""

from __future__ import annotations

from datetime import datetime
from io import BytesIO

from fpdf import FPDF


SAFETY_TIPS = [
    "Do not click suspicious links.",
    "Never download unexpected attachments.",
    "Never share passwords or OTPs.",
    "Do not enter banking details.",
    "Verify the sender's email address.",
    "Report phishing emails immediately.",
    "Delete suspicious emails if unsure.",
]


def _safe_text(value: str) -> str:
    return value.encode("latin-1", "replace").decode("latin-1")


def generate_pdf_report(
    email_text: str,
    result: dict,
    statistics: dict[str, int],
    timestamp: datetime,
) -> bytes:
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()
    pdf.set_font("Arial", "B", 16)
    pdf.cell(0, 10, "Email Spam Classification Report", ln=True)
    pdf.set_font("Arial", size=11)
    pdf.cell(0, 8, f"Timestamp: {timestamp.strftime('%Y-%m-%d %H:%M:%S')}", ln=True)
    pdf.ln(4)

    pdf.set_font("Arial", "B", 12)
    pdf.cell(0, 8, "Prediction Summary", ln=True)
    pdf.set_font("Arial", size=11)
    pdf.cell(0, 7, f"Prediction: {result['prediction']}", ln=True)
    pdf.cell(0, 7, f"Confidence: {result['confidence'] * 100:.2f}%", ln=True)
    pdf.cell(0, 7, f"Spam Probability: {result['spam_probability'] * 100:.2f}%", ln=True)
    pdf.ln(3)

    pdf.set_font("Arial", "B", 12)
    pdf.cell(0, 8, "Detected Keywords", ln=True)
    pdf.set_font("Arial", size=11)
    spam_keywords = ", ".join(word for word, _ in result["spam_keywords"]) or "None"
    safe_keywords = ", ".join(word for word, _ in result["safe_keywords"]) or "None"
    pdf.multi_cell(0, 7, _safe_text(f"Suspicious: {spam_keywords}"))
    pdf.multi_cell(0, 7, _safe_text(f"Safe: {safe_keywords}"))
    pdf.ln(3)

    if result["is_spam"]:
        pdf.set_font("Arial", "B", 12)
        pdf.cell(0, 8, "Safety Tips", ln=True)
        pdf.set_font("Arial", size=11)
        for tip in SAFETY_TIPS:
            pdf.multi_cell(0, 7, _safe_text(f"- {tip}"))
        pdf.ln(3)

    pdf.set_font("Arial", "B", 12)
    pdf.cell(0, 8, "Email Statistics", ln=True)
    pdf.set_font("Arial", size=11)
    for label, value in statistics.items():
        pdf.cell(0, 7, _safe_text(f"{label}: {value}"), ln=True)
    pdf.ln(3)

    pdf.set_font("Arial", "B", 12)
    pdf.cell(0, 8, "Input Email", ln=True)
    pdf.set_font("Arial", size=10)
    pdf.multi_cell(0, 6, _safe_text(email_text[:4000]))

    output = pdf.output(dest="S")
    if isinstance(output, str):
        return output.encode("latin-1")
    return bytes(output)
