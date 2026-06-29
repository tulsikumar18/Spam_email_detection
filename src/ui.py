"""Streamlit UI styling and rendering helpers."""

from __future__ import annotations

import html

import streamlit as st


def apply_custom_css() -> None:
    st.markdown(
        """
        <style>
            :root {
                --bg: #f6f8fb;
                --card: #ffffff;
                --ink: #162033;
                --muted: #65728a;
                --line: #e4e8f0;
                --green: #0f9f6e;
                --red: #d92d20;
                --orange: #f79009;
                --blue: #2563eb;
            }
            .stApp {
                background: var(--bg);
                color: var(--ink);
            }
            .main .block-container {
                max-width: 1120px;
                padding-top: 2rem;
                padding-bottom: 2rem;
            }
            h1, h2, h3, h4, p, label, span {
                color: var(--ink);
                letter-spacing: 0;
            }
            .hero {
                text-align: center;
                padding: 1.1rem 1rem 1.6rem;
                margin-bottom: 1rem;
            }
            .hero h1 {
                font-size: clamp(2rem, 5vw, 3rem);
                margin-bottom: .4rem;
            }
            .hero p {
                color: var(--muted);
                font-size: 1.05rem;
                margin: 0 auto;
                max-width: 720px;
            }
            [data-testid="stVerticalBlockBorderWrapper"] {
                background: var(--card);
                border: 1px solid var(--line);
                border-radius: 8px;
                box-shadow: 0 10px 28px rgba(15, 23, 42, .06);
            }
            .result-box {
                border-radius: 8px;
                padding: 1rem 1.1rem;
                margin: .6rem 0 1rem;
                border: 1px solid;
            }
            .result-safe {
                background: #ecfdf3;
                color: #05603a;
                border-color: #abefc6;
            }
            .result-safe h3,
            .result-safe p,
            .result-safe strong {
                color: #05603a;
            }
            .result-spam {
                background: #fef3f2;
                color: #b42318;
                border-color: #fecdca;
            }
            .result-spam h3,
            .result-spam strong {
                color: #b42318;
            }
            .security-warning {
                background: #fff7ed;
                border: 1px solid #fed7aa;
                border-left: 6px solid #f97316;
                border-radius: 8px;
                padding: 1rem 1.2rem;
                color: #7c2d12;
            }
            .security-warning h3,
            .security-warning li {
                color: #7c2d12;
            }
            .security-warning ul {
                margin-bottom: 0;
                padding-left: 1.2rem;
            }
            .meter-shell {
                width: 100%;
                height: 16px;
                background: #e8edf5;
                border-radius: 999px;
                overflow: hidden;
                border: 1px solid #d8deea;
            }
            .meter-fill {
                height: 100%;
                border-radius: 999px;
            }
            .badge-row {
                display: flex;
                flex-wrap: wrap;
                gap: .5rem;
                margin-top: .45rem;
            }
            .badge {
                border-radius: 999px;
                padding: .35rem .6rem;
                font-size: .88rem;
                border: 1px solid;
                background: #fff;
            }
            .badge-red {
                color: #b42318;
                border-color: #fecdca;
                background: #fef3f2;
            }
            .badge-green {
                color: #05603a;
                border-color: #abefc6;
                background: #ecfdf3;
            }
            .badge-amber {
                color: #93370d;
                border-color: #fedf89;
                background: #fffaeb;
            }
            .stat {
                background: #f8fafc;
                border: 1px solid var(--line);
                border-radius: 8px;
                padding: .8rem;
                min-height: 92px;
            }
            .stat span {
                color: var(--muted);
                font-size: .85rem;
            }
            .stat strong {
                display: block;
                font-size: 1.45rem;
                margin-top: .2rem;
            }
            .footer {
                text-align: center;
                color: var(--muted);
                padding: 1.5rem 0 .4rem;
                font-size: .92rem;
            }
            .stButton > button,
            .stDownloadButton > button {
                border-radius: 8px;
                border: 1px solid #1d4ed8;
                background: var(--blue);
                color: white;
                font-weight: 700;
                min-height: 44px;
                box-shadow: 0 8px 18px rgba(37, 99, 235, .22);
            }
            .stButton > button:hover,
            .stDownloadButton > button:hover {
                background: #1d4ed8;
                border-color: #1e40af;
                color: #ffffff;
                box-shadow: 0 10px 22px rgba(37, 99, 235, .28);
            }
            .stButton > button:focus,
            .stDownloadButton > button:focus,
            .stButton > button:active,
            .stDownloadButton > button:active {
                background: #1e40af;
                border-color: #1e3a8a;
                color: #ffffff;
            }
            .stTextArea textarea {
                border-radius: 8px;
                border-color: #d8deea;
                background: #ffffff;
                color: var(--ink);
            }
            [data-testid="stDataFrame"] {
                border: 1px solid var(--line);
                border-radius: 8px;
                overflow: hidden;
            }
            [data-testid="stMetricValue"] {
                font-size: 1.4rem;
            }
        </style>
        """,
        unsafe_allow_html=True,
    )


def hero() -> None:
    st.markdown(
        """
        <div class="hero">
            <h1>📧 Email Spam Classifier</h1>
            <p>Analyze email content with a trained machine learning model, transparent keyword signals, risk indicators, and security guidance.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_probability_meter(probability: float) -> None:
    percent = probability * 100
    if percent > 70:
        color = "#d92d20"
    elif percent >= 40:
        color = "#f79009"
    else:
        color = "#0f9f6e"

    st.markdown(
        f"""
        <strong>Spam Probability</strong>
        <div style="display:flex; justify-content:space-between; color:#65728a; font-size:.85rem; margin:.25rem 0;">
            <span>0%</span><span>{percent:.1f}%</span><span>100%</span>
        </div>
        <div class="meter-shell">
            <div class="meter-fill" style="width:{percent:.1f}%; background:{color};"></div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_badges(items: list[str], color: str = "amber") -> None:
    if not items:
        st.caption("No indicators detected.")
        return
    badges = "".join(
        f'<span class="badge badge-{color}">⚠ {html.escape(item)}</span>' for item in items
    )
    st.markdown(f'<div class="badge-row">{badges}</div>', unsafe_allow_html=True)


def render_keyword_badges(items: list[tuple[str, float]], color: str) -> None:
    if not items:
        st.caption("No matching keywords found in this email.")
        return
    badges = "".join(
        f'<span class="badge badge-{color}">{html.escape(word)}</span>' for word, _ in items
    )
    st.markdown(f'<div class="badge-row">{badges}</div>', unsafe_allow_html=True)


def render_stat_card(label: str, value: int) -> None:
    st.markdown(
        f"""
        <div class="stat">
            <span>{html.escape(label)}</span>
            <strong>{value}</strong>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_security_warning(tips: list[str]) -> None:
    items = "".join(f"<li>{html.escape(tip)}</li>" for tip in tips)
    st.markdown(
        f"""
        <div class="security-warning">
            <h3>⚠️ Cyber Security Warning</h3>
            <ul>{items}</ul>
        </div>
        """,
        unsafe_allow_html=True,
    )
