"""Visualization helpers for Streamlit charts."""

from __future__ import annotations

from io import BytesIO
import os
from pathlib import Path

_MPL_CACHE = Path("/tmp/matplotlib-cache")
_FONT_CACHE = Path("/tmp/font-cache")
_MPL_CACHE.mkdir(parents=True, exist_ok=True)
_FONT_CACHE.mkdir(parents=True, exist_ok=True)
os.environ.setdefault("MPLCONFIGDIR", str(_MPL_CACHE))
os.environ.setdefault("XDG_CACHE_HOME", str(_FONT_CACHE))

import pandas as pd
import plotly.graph_objects as go
import streamlit as st


def render_important_words_chart(important_words: list[tuple[str, float]]) -> None:
    if not important_words:
        st.info("No influential words were found after preprocessing.")
        return

    data = pd.DataFrame(important_words, columns=["Word", "Influence"])
    data["Magnitude"] = data["Influence"].abs()
    data = data.sort_values("Magnitude", ascending=True)
    colors = ["#d92d20" if value >= 0 else "#0f9f6e" for value in data["Influence"]]

    fig = go.Figure(
        go.Bar(
            x=data["Magnitude"],
            y=data["Word"],
            orientation="h",
            marker_color=colors,
            hovertemplate="<b>%{y}</b><br>Influence: %{x:.3f}<extra></extra>",
        )
    )
    fig.update_layout(
        height=360,
        margin=dict(l=10, r=10, t=10, b=10),
        paper_bgcolor="white",
        plot_bgcolor="white",
        font=dict(color="#162033", size=13),
        xaxis=dict(
            title="Influence score",
            gridcolor="#e4e8f0",
            zeroline=False,
            color="#475467",
        ),
        yaxis=dict(title="", color="#162033"),
    )
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})


def build_wordcloud_image(processed_text: str, fallback_text: str = "") -> BytesIO | None:
    source_text = processed_text.strip() or fallback_text.strip()
    if not source_text:
        return None

    try:
        from wordcloud import WordCloud
    except ImportError:
        return None

    wordcloud = WordCloud(
        width=1000,
        height=440,
        background_color="white",
        colormap="Dark2",
        max_words=80,
        prefer_horizontal=0.92,
        collocations=False,
    ).generate(source_text)

    image = wordcloud.to_image()
    buffer = BytesIO()
    image.save(buffer, format="PNG")
    buffer.seek(0)
    return buffer
