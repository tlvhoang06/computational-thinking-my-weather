from __future__ import annotations

import streamlit as st


def inject_css() -> None:
    st.markdown(
        """
        <style>
        .stApp {
            background:
                radial-gradient(circle at top left, rgba(14,165,233,.18), transparent 34rem),
                linear-gradient(180deg, #f7fbff 0%, #eef7fb 48%, #f8fafc 100%);
        }
        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #083344 0%, #0f172a 100%);
        }
        [data-testid="stSidebar"] * {
            color: #eef9ff;
        }
        [data-testid="stSidebar"] input,
        [data-testid="stSidebar"] input[type="text"],
        [data-testid="stSidebar"] input[type="password"],
        [data-testid="stSidebar"] textarea {
            color: #0f172a !important;
            background-color: #ffffff !important;
        }
        [data-testid="stSidebar"] [data-baseweb="select"],
        [data-testid="stSidebar"] [data-baseweb="select"] * {
            color: #0f172a !important;
            -webkit-text-fill-color: #0f172a !important;
        }
        [data-testid="stSidebar"] [data-baseweb="select"] > div,
        [data-testid="stSidebar"] [data-baseweb="select"] [data-baseweb="select-value"] {
            background-color: #ffffff !important;
            color: #0f172a !important;
            -webkit-text-fill-color: #0f172a !important;
        }
        [data-testid="stSidebar"] [data-baseweb="select"] div[role="button"],
        [data-testid="stSidebar"] [data-baseweb="select"] div[role="combobox"],
        [data-testid="stSidebar"] [data-baseweb="select"] [role="listbox"] {
            color: #0f172a !important;
            background-color: #ffffff !important;
            -webkit-text-fill-color: #0f172a !important;
        }
        [data-baseweb="popover"] [role="listbox"],
        [data-baseweb="popover"] [role="option"],
        [data-baseweb="popover"] [role="option"] * {
            color: #0f172a !important;
            background-color: #ffffff !important;
            -webkit-text-fill-color: #0f172a !important;
        }
        [data-testid="stSidebar"] [data-baseweb="select"] svg {
            color: #0f172a !important;
            fill: #0f172a !important;
        }
        [data-testid="stSidebar"] [data-testid="stWidgetLabel"] svg,
        [data-testid="stSidebar"] label svg,
        [data-testid="stSidebar"] [data-testid="stTooltipHoverTarget"],
        [data-testid="stSidebar"] [data-testid="stTooltipHoverTarget"] * {
            color: #e0f2fe !important;
            stroke: #e0f2fe !important;
            -webkit-text-fill-color: #e0f2fe !important;
        }
        [data-testid="stSidebar"] [data-testid="stWidgetLabel"] svg,
        [data-testid="stSidebar"] label svg {
            fill: none !important;
            stroke-width: 1.8px !important;
        }
        [data-testid="stSidebar"] [data-testid="stWidgetLabel"] svg *,
        [data-testid="stSidebar"] label svg * {
            fill: none !important;
            stroke: #e0f2fe !important;
        }
        [data-testid="stSidebar"] [data-testid="stTabs"] button,
        [data-testid="stSidebar"] [data-testid="stTabs"] button *,
        [data-testid="stSidebar"] [data-testid="stTabs"] [role="tab"],
        [data-testid="stSidebar"] [data-testid="stTabs"] [role="tab"] * {
            color: #e0f2fe !important;
            -webkit-text-fill-color: #e0f2fe !important;
            background-color: transparent !important;
        }
        [data-testid="stSidebar"] [data-testid="stTabs"] [aria-selected="true"],
        [data-testid="stSidebar"] [data-testid="stTabs"] [aria-selected="true"] * {
            color: #ffffff !important;
            -webkit-text-fill-color: #ffffff !important;
        }
        [data-testid="stMetric"] {
            background: rgba(255,255,255,.88);
            border: 1px solid rgba(14,116,144,.12);
            border-radius: 8px;
            padding: 16px 18px;
            box-shadow: 0 12px 30px rgba(15,23,42,.07);
        }
        [data-testid="stMetric"] [data-testid="stMetricValue"],
        [data-testid="stMetric"] [data-testid="stMetricValue"] * {
            font-size: clamp(1.55rem, 2.3vw, 2.4rem) !important;
            line-height: 1.08 !important;
            white-space: nowrap !important;
            overflow: visible !important;
            text-overflow: clip !important;
            max-width: none !important;
        }
        [data-testid="stMetric"] [data-testid="stMetricDelta"],
        [data-testid="stMetric"] [data-testid="stMetricDelta"] * {
            white-space: nowrap !important;
            overflow: visible !important;
            text-overflow: clip !important;
            max-width: none !important;
        }
        .hero {
            padding: 28px 30px;
            border-radius: 8px;
            background:
                linear-gradient(120deg, rgba(8,47,73,.94), rgba(14,116,144,.82)),
                url("https://images.unsplash.com/photo-1500530855697-b586d89ba3ee?auto=format&fit=crop&w=1600&q=80");
            background-size: cover;
            background-position: center;
            color: white;
            box-shadow: 0 16px 42px rgba(15,23,42,.16);
            margin-bottom: 18px;
        }
        .hero h1 {
            font-size: clamp(2rem, 4vw, 3.5rem);
            margin: 0 0 6px;
            letter-spacing: 0;
        }
        .hero p {
            max-width: 760px;
            margin: 0;
            color: #e0f2fe;
            font-size: 1.02rem;
        }
        .section-title {
            font-size: 1.25rem;
            font-weight: 760;
            color: #0f172a;
            margin: 22px 0 10px;
        }
        .aqi-good { color: #15803d; font-weight: 800; }
        .aqi-fair { color: #ca8a04; font-weight: 800; }
        .aqi-bad { color: #dc2626; font-weight: 800; }
        </style>
        """,
        unsafe_allow_html=True,
    )


def hero() -> None:
    st.markdown(
        """
        <div class="hero">
            <h1>MyWeather</h1>
            <p>Track live weather, weather maps, air quality, and a 5-day forecast
            in a polished Streamlit dashboard.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def section(title: str) -> None:
    st.markdown(f'<div class="section-title">{title}</div>', unsafe_allow_html=True)
