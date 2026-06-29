"""Modern Streamlit app for explainable email spam classification."""

from __future__ import annotations

from datetime import datetime

import pandas as pd
import streamlit as st

from src.analyzer import analyze_links, detect_risk_indicators, get_email_statistics
from src.predictor import load_artifacts, predict_email
from src.reporting import SAFETY_TIPS, generate_pdf_report
from src.ui import (
    apply_custom_css,
    hero,
    render_badges,
    render_keyword_badges,
    render_probability_meter,
    render_security_warning,
    render_stat_card,
)
from src.visualization import build_wordcloud_image, render_important_words_chart


@st.cache_resource
def cached_artifacts():
    return load_artifacts()


def initialize_history() -> None:
    if "prediction_history" not in st.session_state:
        st.session_state.prediction_history = []
    if "last_analysis" not in st.session_state:
        st.session_state.last_analysis = None


def add_history(result: dict, timestamp: datetime) -> None:
    row = {
        "Time": timestamp.strftime("%H:%M:%S"),
        "Prediction": result["prediction"],
        "Confidence": f"{result['confidence'] * 100:.2f}%",
        "Spam Probability": f"{result['spam_probability'] * 100:.2f}%",
    }
    st.session_state.prediction_history.insert(0, row)
    st.session_state.prediction_history = st.session_state.prediction_history[:10]


def render_result(result: dict) -> None:
    confidence_percent = result["confidence"] * 100
    if result["is_spam"]:
        st.markdown(
            f"""
            <div class="result-box result-spam">
                <h3>🚨 Spam Email Detected</h3>
                <strong>🎯 Confidence Score: {confidence_percent:.2f}%</strong>
            </div>
            """,
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            f"""
            <div class="result-box result-safe">
                <h3>✅ Legitimate Email</h3>
                <strong>🎯 Confidence Score: {confidence_percent:.2f}%</strong>
                <p>This email appears safe based on the trained machine learning model.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )


def render_explainability(result: dict) -> None:
    title = (
        "Why was this classified as Spam?"
        if result["is_spam"]
        else "Why was this classified as Legitimate?"
    )
    with st.container(border=True):
        st.subheader(title)
        left, right = st.columns(2)
        with left:
            st.markdown("**Suspicious Keywords Detected**")
            render_keyword_badges(result["spam_keywords"], "red")
        with right:
            st.markdown("**Safe Keywords Found**")
            render_keyword_badges(result["safe_keywords"], "green")
        st.caption("Ranked with active TF-IDF features and model contribution where available.")


def render_statistics(statistics: dict[str, int]) -> None:
    labels = [
        ("📊 Total Words", "Total Words"),
        ("🔤 Character Count", "Character Count"),
        ("🔗 Number of URLs", "Number of URLs"),
        ("📧 Email Addresses Found", "Email Addresses Found"),
        ("☎ Phone Numbers Found", "Phone Numbers Found"),
        ("💲 Currency Symbols", "Currency Symbols"),
        ("🔢 Numbers", "Numbers"),
        ("❗ Special Characters", "Special Characters"),
    ]
    with st.container(border=True):
        st.subheader("Email Statistics")
        for row_start in range(0, len(labels), 4):
            columns = st.columns(4)
            for column, (display_label, key) in zip(columns, labels[row_start : row_start + 4]):
                with column:
                    render_stat_card(display_label, statistics[key])


def render_links(email_text: str) -> None:
    links = analyze_links(email_text)
    if not links:
        return

    with st.container(border=True):
        st.subheader("Detected Links")
        for link in links:
            icon = "🔴" if link.status == "Potentially Suspicious" else "🟢"
            st.markdown(f"{icon} [{link.url}]({link.url}) - **{link.status}**")
            st.caption(", ".join(link.reasons))


def render_visualizations(result: dict, email_text: str) -> None:
    with st.container(border=True):
        st.subheader("NLP Visualization")
        chart_col, cloud_col = st.columns(2)
        with chart_col:
            st.markdown("**Top 10 Important Words**")
            render_important_words_chart(result["important_words"])
        with cloud_col:
            st.markdown("**Word Cloud**")
            image = build_wordcloud_image(result["processed_text"], email_text)
            if image is None:
                st.info("Word cloud needs email text and the `wordcloud` package.")
            else:
                st.image(image, use_container_width=True)


def render_history() -> None:
    if not st.session_state.prediction_history:
        return

    with st.container(border=True):
        st.subheader("Prediction History")
        st.dataframe(
            pd.DataFrame(st.session_state.prediction_history),
            hide_index=True,
            use_container_width=True,
        )


def render_download_report(email_text: str, result: dict, statistics: dict[str, int], timestamp: datetime) -> None:
    with st.container(border=True):
        st.subheader("Download Report")
        pdf_bytes = generate_pdf_report(email_text, result, statistics, timestamp)
        st.download_button(
            "📄 Download PDF Report",
            data=pdf_bytes,
            file_name=f"email_spam_report_{timestamp.strftime('%Y%m%d_%H%M%S')}.pdf",
            mime="application/pdf",
            use_container_width=True,
            type="primary",
        )


def render_analysis(analysis: dict) -> None:
    email_text = analysis["email_text"]
    result = analysis["result"]
    statistics = analysis["statistics"]
    risks = analysis["risks"]
    timestamp = analysis["timestamp"]

    with st.container(border=True):
        st.subheader("Prediction Result")
        render_result(result)
        render_probability_meter(result["spam_probability"])

    render_explainability(result)

    with st.container(border=True):
        st.subheader("Risk Indicators")
        render_badges(risks, "amber")

    if result["is_spam"]:
        with st.container(border=True):
            render_security_warning(SAFETY_TIPS)

    render_statistics(statistics)
    render_links(email_text)
    render_visualizations(result, email_text)
    render_download_report(email_text, result, statistics, timestamp)


def main() -> None:
    st.set_page_config(page_title="Email Spam Classifier", page_icon="📧", layout="wide")
    apply_custom_css()
    initialize_history()
    hero()

    model, vectorizer = cached_artifacts()

    with st.container(border=True):
        st.subheader("Prediction Section")
        email_text = st.text_area(
            "Enter email content",
            height=220,
            placeholder="Paste the full email text here...",
            label_visibility="collapsed",
        )
        predict_button = st.button("🔍 Predict", use_container_width=True, type="primary")

    if predict_button:
        if not email_text.strip():
            st.error("Please enter an email before running the prediction.")
            return

        with st.spinner("Analyzing email content..."):
            timestamp = datetime.now()
            result = predict_email(email_text, model, vectorizer)
            statistics = get_email_statistics(email_text)
            risks = detect_risk_indicators(email_text)
            add_history(result, timestamp)

        st.session_state.last_analysis = {
            "email_text": email_text,
            "result": result,
            "statistics": statistics,
            "risks": risks,
            "timestamp": timestamp,
        }

    if st.session_state.last_analysis:
        render_analysis(st.session_state.last_analysis)

    render_history()

    st.markdown(
        '<div class="footer">Developed using Python, Streamlit, Scikit-learn, NLTK, and TF-IDF Vectorization.</div>',
        unsafe_allow_html=True,
    )


if __name__ == "__main__":
    main()
