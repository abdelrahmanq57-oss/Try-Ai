"""Shared CSS styling and UI helpers for a polished executive Streamlit theme."""
from __future__ import annotations

import streamlit as st

CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1220px;
}

/* Executive Light Hero Banner */
.hero-banner {
    background: linear-gradient(125deg, #0F172A 0%, #1E3A8A 60%, #2563EB 100%);
    border-radius: 18px;
    padding: 1.8rem 2.1rem;
    margin-bottom: 1.6rem;
    box-shadow: 0 18px 36px -12px rgba(37, 99, 235, 0.28);
}
.hero-badge {
    display: inline-block;
    background: rgba(255, 255, 255, 0.14);
    color: #E0F2FE;
    border: 1px solid rgba(255, 255, 255, 0.25);
    border-radius: 999px;
    padding: 0.25rem 0.85rem;
    font-size: 0.74rem;
    font-weight: 700;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    margin-bottom: 0.55rem;
}
.hero-title { font-size: 2.05rem; font-weight: 800; color: #FFFFFF; margin: 0; line-height: 1.2; }
.hero-subtitle { color: #DBEAFE; font-size: 0.98rem; margin-top: 0.45rem; margin-bottom: 0; }

/* SaaS Metric Cards with Hover Lift */
div[data-testid="stMetric"] {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 14px;
    padding: 1.05rem 1.2rem;
    box-shadow: 0 4px 14px rgba(15, 23, 42, 0.04);
    transition: transform 0.18s ease, box-shadow 0.18s ease, border-color 0.18s ease;
}
div[data-testid="stMetric"]:hover {
    transform: translateY(-2px);
    border-color: #93C5FD;
    box-shadow: 0 12px 24px rgba(37, 99, 235, 0.09);
}
div[data-testid="stMetricLabel"] { color: #64748B; font-weight: 600; font-size: 0.82rem; }
div[data-testid="stMetricValue"] { color: #0F172A; font-weight: 800; }

div[data-testid="stForm"] {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 16px;
    padding: 1.5rem;
    box-shadow: 0 6px 20px rgba(15, 23, 42, 0.04);
}

.risk-card {
    border-radius: 14px;
    padding: 1.2rem 1.4rem;
    margin-bottom: 1rem;
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    box-shadow: 0 4px 14px rgba(15, 23, 42, 0.04);
}
.risk-low { border-left: 5px solid #10B981; }
.risk-moderate { border-left: 5px solid #F59E0B; }
.risk-high { border-left: 5px solid #EF4444; }

.section-header {
    font-size: 1.2rem;
    font-weight: 800;
    color: #0F172A;
    margin: 0.5rem 0 0.75rem;
    display: flex;
    align-items: center;
    gap: 0.45rem;
}
</style>
"""


def apply_custom_theme() -> None:
    """Inject consistent light SaaS styling across Streamlit pages."""
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)


def render_hero(badge: str, title: str, subtitle: str) -> None:
    """Render an executive hero header banner."""
    st.markdown(
        f"""
        <div class="hero-banner">
            <div class="hero-badge">{badge}</div>
            <h1 class="hero-title">{title}</h1>
            <p class="hero-subtitle">{subtitle}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def style_plotly(fig):
    """Apply consistent light-theme layout to Plotly figures."""
    fig.update_layout(
        template="plotly_white",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(248,250,252,0.7)",
        font=dict(color="#0F172A"),
        margin=dict(l=20, r=20, t=48, b=24),
    )
    return fig
