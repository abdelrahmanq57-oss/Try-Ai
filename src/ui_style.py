"""Shared CSS styling and UI helpers for a creative animated Streamlit theme."""
from __future__ import annotations

import streamlit as st

CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
}

/* ---------- Animations ---------- */
@keyframes auroraMove {
    0%   { background-position: 0% 0%, 100% 0%, 50% 100%, 0 0; }
    50%  { background-position: 100% 60%, 0% 40%, 20% 0%, 0 0; }
    100% { background-position: 0% 0%, 100% 0%, 50% 100%, 0 0; }
}
@keyframes heroFlow {
    0%   { background-position: 0% 50%; }
    50%  { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}
@keyframes sweep {
    0%   { left: -60%; }
    55%  { left: 130%; }
    100% { left: 130%; }
}
@keyframes rise {
    from { opacity: 0; transform: translateY(16px); }
    to   { opacity: 1; transform: translateY(0); }
}
@keyframes dotPulse {
    0%   { box-shadow: 0 0 0 0 rgba(34, 211, 238, 0.7); }
    70%  { box-shadow: 0 0 0 10px rgba(34, 211, 238, 0); }
    100% { box-shadow: 0 0 0 0 rgba(34, 211, 238, 0); }
}
@keyframes alertPulse {
    0%   { box-shadow: 0 0 0 0 rgba(239, 68, 68, 0.45); }
    70%  { box-shadow: 0 0 0 14px rgba(239, 68, 68, 0); }
    100% { box-shadow: 0 0 0 0 rgba(239, 68, 68, 0); }
}

/* ---------- Page background (animated aurora) ---------- */
.stApp {
    background-color: #070B1A;
    background-image:
        radial-gradient(40rem 28rem at 15% 10%, rgba(34, 211, 238, 0.16), transparent 65%),
        radial-gradient(38rem 26rem at 85% 5%, rgba(139, 92, 246, 0.20), transparent 65%),
        radial-gradient(36rem 26rem at 50% 100%, rgba(236, 72, 153, 0.13), transparent 65%),
        linear-gradient(#070B1A, #070B1A);
    background-size: 200% 200%, 200% 200%, 200% 200%, 100% 100%;
    background-attachment: fixed;
    animation: auroraMove 28s ease-in-out infinite;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1220px;
}

::selection { background: rgba(34, 211, 238, 0.35); color: #FFFFFF; }
::-webkit-scrollbar { width: 10px; height: 10px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb { background: rgba(148, 163, 184, 0.28); border-radius: 999px; }
::-webkit-scrollbar-thumb:hover { background: rgba(34, 211, 238, 0.55); }

hr { border-color: rgba(148, 163, 184, 0.16) !important; }

/* ---------- Sidebar ---------- */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, rgba(15, 23, 42, 0.92), rgba(7, 11, 26, 0.97));
    border-right: 1px solid rgba(148, 163, 184, 0.12);
    backdrop-filter: blur(12px);
}

/* ---------- Hero banner ---------- */
.hero-banner {
    position: relative;
    overflow: hidden;
    background: linear-gradient(120deg, #0B1030, #1E1B4B, #0E7490, #6D28D9, #0B1030);
    background-size: 300% 300%;
    animation: heroFlow 16s ease infinite, rise 0.7s ease both;
    border: 1px solid rgba(255, 255, 255, 0.14);
    border-radius: 22px;
    padding: 2rem 2.3rem;
    margin-bottom: 1.7rem;
    box-shadow: 0 28px 60px -22px rgba(34, 211, 238, 0.38), inset 0 1px 0 rgba(255, 255, 255, 0.14);
}
.hero-banner::after {
    content: "";
    position: absolute;
    top: 0;
    left: -60%;
    width: 40%;
    height: 100%;
    background: linear-gradient(100deg, transparent, rgba(255, 255, 255, 0.13), transparent);
    transform: skewX(-20deg);
    animation: sweep 7s ease-in-out infinite;
    pointer-events: none;
}
.hero-badge {
    display: inline-flex;
    align-items: center;
    gap: 0.5rem;
    background: rgba(255, 255, 255, 0.10);
    color: #CFFAFE;
    border: 1px solid rgba(255, 255, 255, 0.24);
    border-radius: 999px;
    padding: 0.28rem 0.9rem;
    font-size: 0.74rem;
    font-weight: 700;
    letter-spacing: 0.07em;
    text-transform: uppercase;
    margin-bottom: 0.7rem;
    backdrop-filter: blur(6px);
}
.hero-badge::before {
    content: "";
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: #22D3EE;
    animation: dotPulse 2s infinite;
}
.hero-banner h1,
.hero-title {
    font-size: 2.2rem;
    font-weight: 800;
    color: #FFFFFF !important;
    margin: 0;
    padding: 0 !important;
    line-height: 1.2;
    text-shadow: 0 0 34px rgba(34, 211, 238, 0.55);
}
.hero-banner .hero-subtitle,
.hero-subtitle {
    color: #DBEAFE !important;
    font-size: 1rem;
    margin-top: 0.55rem;
    margin-bottom: 0;
}

/* ---------- Metric cards (glass + lift + glow) ---------- */
div[data-testid="stMetric"] {
    position: relative;
    overflow: hidden;
    background: rgba(15, 23, 42, 0.62);
    border: 1px solid rgba(148, 163, 184, 0.18);
    border-radius: 16px;
    padding: 1.1rem 1.25rem;
    backdrop-filter: blur(10px);
    box-shadow: 0 8px 26px rgba(0, 0, 0, 0.28);
    animation: rise 0.6s ease both;
    transition: transform 0.22s ease, border-color 0.22s ease, box-shadow 0.22s ease;
}
div[data-testid="stMetric"]::before {
    content: "";
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 3px;
    background: linear-gradient(90deg, #22D3EE, #6366F1, #A855F7);
    transform: scaleX(0.25);
    transform-origin: left;
    transition: transform 0.35s ease;
}
div[data-testid="stMetric"]:hover {
    transform: translateY(-5px);
    border-color: rgba(34, 211, 238, 0.55);
    box-shadow: 0 18px 36px rgba(34, 211, 238, 0.14), 0 8px 26px rgba(0, 0, 0, 0.35);
}
div[data-testid="stMetric"]:hover::before { transform: scaleX(1); }
div[data-testid="stMetricLabel"] { color: #94A3B8; font-weight: 600; font-size: 0.84rem; }
div[data-testid="stMetricValue"] { color: #F8FAFC; font-weight: 800; }

div[data-testid="stColumn"]:nth-of-type(2) div[data-testid="stMetric"] { animation-delay: 0.08s; }
div[data-testid="stColumn"]:nth-of-type(3) div[data-testid="stMetric"] { animation-delay: 0.16s; }
div[data-testid="stColumn"]:nth-of-type(4) div[data-testid="stMetric"] { animation-delay: 0.24s; }
div[data-testid="stColumn"]:nth-of-type(5) div[data-testid="stMetric"] { animation-delay: 0.32s; }

div[data-testid="stMetricValue"] { font-size: 1.9rem; }
div[data-testid="stMetricValue"] > div {
    white-space: normal !important;
    overflow: visible !important;
    text-overflow: clip !important;
}

/* ---------- Form ---------- */
div[data-testid="stForm"] {
    background: rgba(15, 23, 42, 0.55);
    border: 1px solid rgba(148, 163, 184, 0.2);
    border-radius: 20px;
    padding: 1.5rem 1.6rem;
    backdrop-filter: blur(12px);
    box-shadow: 0 14px 40px rgba(0, 0, 0, 0.3);
    animation: rise 0.7s ease both;
}

/* Inputs glow on focus */
[data-baseweb="input"] > div,
[data-baseweb="select"] > div,
[data-baseweb="textarea"] {
    border-radius: 11px !important;
    transition: box-shadow 0.2s ease, border-color 0.2s ease;
}
[data-baseweb="input"]:focus-within > div,
[data-baseweb="select"]:focus-within > div {
    border-color: #22D3EE !important;
    box-shadow: 0 0 0 3px rgba(34, 211, 238, 0.22);
}

/* ---------- Buttons (animated gradient) ---------- */
.stButton > button,
div[data-testid="stFormSubmitButton"] > button {
    background: linear-gradient(135deg, #06B6D4, #6366F1, #A855F7);
    background-size: 220% 220%;
    background-position: 0% 50%;
    color: #FFFFFF;
    border: 0;
    border-radius: 12px;
    font-weight: 700;
    letter-spacing: 0.02em;
    box-shadow: 0 10px 26px -8px rgba(99, 102, 241, 0.65);
    transition: transform 0.2s ease, box-shadow 0.2s ease, background-position 0.5s ease;
}
.stButton > button:hover,
div[data-testid="stFormSubmitButton"] > button:hover {
    background-position: 100% 50%;
    transform: translateY(-2px);
    box-shadow: 0 16px 34px -8px rgba(34, 211, 238, 0.6);
    color: #FFFFFF;
}
.stButton > button:active,
div[data-testid="stFormSubmitButton"] > button:active { transform: translateY(0); }

/* ---------- Risk / Co-Pilot cards ---------- */
.risk-card {
    border-radius: 18px;
    padding: 1.25rem 1.45rem;
    margin-bottom: 1rem;
    background: rgba(15, 23, 42, 0.68);
    border: 1px solid rgba(148, 163, 184, 0.22);
    backdrop-filter: blur(10px);
    box-shadow: 0 12px 32px rgba(0, 0, 0, 0.3);
    animation: rise 0.6s ease both;
    transition: transform 0.2s ease;
}
.risk-card:hover { transform: translateY(-3px); }
.risk-low { border-left: 5px solid #22C55E; box-shadow: 0 12px 32px rgba(34, 197, 94, 0.12); }
.risk-moderate { border-left: 5px solid #F59E0B; box-shadow: 0 12px 32px rgba(245, 158, 11, 0.12); }
.risk-high { border-left: 5px solid #EF4444; animation: rise 0.6s ease both, alertPulse 2.4s infinite 0.8s; }

/* ---------- Section headers ---------- */
.section-header {
    font-size: 1.25rem;
    font-weight: 800;
    color: #F8FAFC;
    margin: 0.6rem 0 0.8rem;
    display: flex;
    align-items: center;
    gap: 0.5rem;
}
.section-header::after {
    content: "";
    flex: 1;
    height: 1px;
    background: linear-gradient(90deg, rgba(34, 211, 238, 0.5), transparent);
}

.risk-card code {
    background: rgba(34, 211, 238, 0.12);
    color: #67E8F9;
    padding: 0.1rem 0.45rem;
    border-radius: 6px;
}


/* ---------- Respect reduced-motion users ---------- */
@media (prefers-reduced-motion: reduce) {
    *, *::before, *::after { animation: none !important; transition: none !important; }
}
</style>
"""


def apply_custom_theme() -> None:
    """Inject consistent animated dark styling across Streamlit pages."""
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)


def render_hero(badge: str, title: str, subtitle: str) -> None:
    """Render an animated hero header banner."""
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

    """Apply consistent transparent dark-theme layout to Plotly figures."""
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Plus Jakarta Sans, sans-serif", color="#E2E8F0", size=13),
        colorway=["#22D3EE", "#8B5CF6", "#F472B6", "#34D399", "#FBBF24", "#60A5FA"],
        margin=dict(l=20, r=20, t=56, b=24),
        title_font=dict(size=17, color="#F8FAFC"),
        hoverlabel=dict(
            bgcolor="#0F172A",
            bordercolor="#22D3EE",
            font=dict(color="#F8FAFC", size=13),
        ),
        legend=dict(bgcolor="rgba(0,0,0,0)", font=dict(color="#CBD5E1")),
        bargap=0.35,
        transition=dict(duration=500, easing="cubic-in-out"),
    )
    axis_style = dict(
        gridcolor="rgba(148,163,184,0.10)",
        zeroline=False,
        linecolor="rgba(148,163,184,0.25)",
        tickfont=dict(color="#94A3B8"),
    )
    fig.update_xaxes(**axis_style)
    fig.update_yaxes(**axis_style)

    # Bars: no outline, white labels
    fig.update_traces(
        marker_line_width=0,
        textfont=dict(color="#F8FAFC", size=13),
        selector=dict(type="bar"),
    )
    # Donut / pie: dark gaps between slices
    fig.update_traces(
        marker_line_color="#070B1A",
        marker_line_width=3,
        selector=dict(type="pie"),
    )
    # Rounded bar corners (needs Plotly >= 5.19, safely skipped otherwise)
    try:
        fig.update_layout(barcornerradius=8)
    except Exception:
        pass
    return fig
