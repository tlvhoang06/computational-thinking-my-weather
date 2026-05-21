from __future__ import annotations

import streamlit as st


def inject_css() -> None:
    st.markdown(
        """
        <style>
        .stApp {
            background:
                radial-gradient(circle at 12% 8%, rgba(56,189,248,.26), transparent 28rem),
                radial-gradient(circle at 88% 18%, rgba(45,212,191,.18), transparent 26rem),
                linear-gradient(180deg, #f4fbff 0%, #eaf7fb 48%, #f8fafc 100%);
        }
        .block-container {
            max-width: 1280px;
            padding-top: 2rem;
            padding-bottom: 3rem;
        }
        [data-testid="stSidebar"] {
            background:
                radial-gradient(circle at 20% 0%, rgba(14,165,233,.36), transparent 15rem),
                linear-gradient(180deg, #063748 0%, #0f172a 100%);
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
        [data-testid="stForm"] input,
        [data-testid="stForm"] textarea,
        [data-testid="stForm"] [data-baseweb="input"] {
            color: #0f172a !important;
            -webkit-text-fill-color: #0f172a !important;
            background-color: #ffffff !important;
            border-color: rgba(14,116,144,.36) !important;
        }
        [data-testid="stForm"] [data-baseweb="input"] {
            border: 1px solid rgba(14,116,144,.36) !important;
            border-radius: 8px !important;
            box-shadow:
                0 0 0 1px rgba(255,255,255,.78) inset,
                0 10px 22px rgba(15,23,42,.06) !important;
        }
        [data-testid="stForm"] [data-baseweb="input"]:focus-within {
            border-color: rgba(14,165,233,.74) !important;
            box-shadow:
                0 0 0 3px rgba(14,165,233,.16),
                0 10px 22px rgba(15,23,42,.08) !important;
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
        [data-testid="stButton"] button {
            border-radius: 8px !important;
            font-weight: 700 !important;
            border: 1px solid rgba(14,116,144,.24) !important;
        }
        .sidebar-status {
            margin-top: 8px;
            padding: 14px 15px;
            border-radius: 8px;
            background: rgba(255,255,255,.10);
            border: 1px solid rgba(224,242,254,.22);
            color: #e0f2fe;
            font-size: 1rem;
            font-weight: 760;
            box-shadow: inset 0 1px 0 rgba(255,255,255,.08);
        }
        .sidebar-status.signed {
            background: rgba(20,184,166,.18);
            border-color: rgba(153,246,228,.35);
        }
        .sidebar-status strong {
            display: inline-block;
            margin-top: 4px;
            color: #ffffff;
            font-size: 1.15rem;
        }
        [data-testid="stForm"] {
            background: rgba(255,255,255,.76);
            border: 1px solid rgba(14,116,144,.14);
            border-radius: 8px;
            padding: 18px;
            box-shadow: 0 14px 34px rgba(15,23,42,.06);
        }
        .location-strip {
            display: flex;
            flex-wrap: wrap;
            gap: 10px 18px;
            align-items: center;
            margin: 16px 0 24px;
            padding: 14px 16px;
            border-radius: 8px;
            background: rgba(255,255,255,.82);
            border: 1px solid rgba(14,116,144,.14);
            color: #475569;
            box-shadow:
                0 14px 34px rgba(15,23,42,.10),
                0 0 0 1px rgba(255,255,255,.42) inset;
        }
        .location-strip strong {
            color: #0f172a;
        }
        .location-strip span {
            color: #64748b;
        }
        .weather-card {
            min-height: 150px;
            background:
                linear-gradient(180deg, rgba(255,255,255,.86), rgba(248,250,252,.72));
            border: 1px solid rgba(14,116,144,.20);
            border-radius: 8px;
            padding: 18px 18px 16px;
            margin-bottom: 18px;
            box-shadow:
                0 22px 54px rgba(15,23,42,.15),
                0 0 0 1px rgba(255,255,255,.72) inset;
            overflow: hidden;
            position: relative;
            backdrop-filter: blur(12px);
            transition: transform .16s ease, box-shadow .16s ease, border-color .16s ease;
        }
        .weather-card::after {
            content: "";
            position: absolute;
            left: var(--glow-x, 68%);
            top: var(--glow-y, 64%);
            width: var(--glow-size, 110px);
            height: var(--glow-size, 110px);
            border-radius: 999px;
            background: radial-gradient(circle, var(--glow-color, rgba(14,165,233,.16)), transparent 68%);
            transform: translate(-50%, -50%);
        }
        .weather-card:hover {
            transform: translateY(-2px);
            box-shadow:
                0 28px 64px rgba(15,23,42,.18),
                0 0 0 1px rgba(255,255,255,.82) inset;
        }
        .weather-card-top {
            display: flex;
            justify-content: space-between;
            gap: 10px;
            align-items: center;
            min-height: 34px;
            color: #0f172a;
            font-weight: 760;
            font-size: .98rem;
        }
        .metric-icon-img {
            width: 50px;
            height: 50px;
            object-fit: contain;
            filter: drop-shadow(0 9px 12px rgba(14,116,144,.20));
        }
        .weather-card-value {
            color: #0f172a;
            font-size: clamp(1.65rem, 2.6vw, 2.5rem);
            line-height: 1.08;
            font-weight: 760;
            letter-spacing: 0;
            margin-top: 8px;
            white-space: nowrap;
        }
        .weather-card-caption {
            margin-top: 12px;
            color: #64748b;
            font-size: .88rem;
            white-space: normal;
            overflow-wrap: anywhere;
            max-width: 100%;
        }
        .weather-scene {
            display: grid;
            grid-template-columns: minmax(0, 1.1fr) minmax(300px, .9fr);
            gap: 24px;
            align-items: center;
            min-height: 310px;
            margin-bottom: 18px;
            padding: 30px;
            border-radius: 8px;
            overflow: hidden;
            position: relative;
            color: white;
            background:
                linear-gradient(135deg, rgba(4,47,75,.94), rgba(14,116,144,.84) 54%, rgba(56,189,248,.78)),
                url("https://images.unsplash.com/photo-1500530855697-b586d89ba3ee?auto=format&fit=crop&w=1600&q=80");
            background-size: cover;
            background-position: center;
            box-shadow: 0 26px 70px rgba(15,23,42,.22);
        }
        .weather-scene.empty-scene {
            min-height: 360px;
            margin-top: 8px;
            background:
                linear-gradient(135deg, rgba(8,47,73,.94), rgba(14,116,144,.80) 54%, rgba(125,211,252,.74)),
                radial-gradient(circle at 76% 30%, rgba(255,255,255,.28), transparent 16rem);
        }
        .weather-scene::before {
            content: "";
            position: absolute;
            inset: 0;
            background:
                radial-gradient(circle at 78% 28%, rgba(255,255,255,.26), transparent 16rem),
                linear-gradient(90deg, rgba(8,47,73,.48), transparent 68%);
            pointer-events: none;
        }
        .scene-copy,
        .scene-weather {
            position: relative;
            z-index: 1;
        }
        .scene-kicker {
            display: inline-flex;
            padding: 7px 10px;
            border-radius: 999px;
            background: rgba(255,255,255,.14);
            border: 1px solid rgba(255,255,255,.22);
            color: #dff7ff;
            font-weight: 760;
            font-size: .82rem;
            text-transform: uppercase;
            letter-spacing: .08em;
        }
        .scene-copy h1 {
            margin: 14px 0 8px;
            font-size: clamp(2.4rem, 5vw, 4.7rem);
            line-height: .95;
            letter-spacing: 0;
        }
        .scene-copy p {
            margin: 0;
            color: #e0f2fe;
            font-size: 1.08rem;
        }
        .scene-meta {
            display: flex;
            flex-wrap: wrap;
            gap: 10px;
            margin-top: 22px;
        }
        .scene-meta span {
            padding: 9px 11px;
            border-radius: 999px;
            background: rgba(255,255,255,.14);
            border: 1px solid rgba(255,255,255,.18);
            color: #f0fbff;
            font-weight: 650;
            white-space: nowrap;
        }
        .scene-weather {
            min-height: 240px;
            display: grid;
            place-items: center;
        }
        .sun-disc {
            position: absolute;
            right: 74px;
            top: 18px;
            width: 128px;
            height: 128px;
            border-radius: 50%;
            background: radial-gradient(circle, #fff7ad 0%, #fde68a 44%, rgba(253,186,116,.12) 72%);
            box-shadow: 0 0 60px rgba(253,224,71,.55);
        }
        .cloud {
            position: absolute;
            width: 230px;
            height: 72px;
            border-radius: 999px;
            background: rgba(255,255,255,.88);
            box-shadow: 0 18px 36px rgba(8,47,73,.14);
        }
        .cloud::before,
        .cloud::after,
        .cloud span {
            content: "";
            position: absolute;
            border-radius: 50%;
            background: inherit;
        }
        .cloud::before {
            width: 92px;
            height: 92px;
            left: 34px;
            bottom: 26px;
        }
        .cloud::after {
            width: 118px;
            height: 118px;
            right: 34px;
            bottom: 20px;
        }
        .cloud span {
            width: 76px;
            height: 76px;
            left: 100px;
            bottom: 34px;
        }
        .cloud-a {
            right: 36px;
            top: 94px;
        }
        .cloud-b {
            width: 160px;
            height: 52px;
            right: 188px;
            bottom: 58px;
            opacity: .62;
            transform: scale(.86);
        }
        .scene-icon {
            position: absolute;
            right: 128px;
            top: 82px;
            width: 112px;
            height: 112px;
            object-fit: contain;
            filter: drop-shadow(0 18px 22px rgba(15,23,42,.22));
            z-index: 2;
        }
        .scene-temp {
            position: absolute;
            right: 34px;
            bottom: 20px;
            font-size: clamp(3rem, 7vw, 5.8rem);
            line-height: 1;
            font-weight: 820;
            letter-spacing: 0;
            color: white;
            text-shadow: 0 18px 42px rgba(15,23,42,.28);
            z-index: 2;
        }
        .empty-guide {
            display: grid;
            grid-template-columns: repeat(3, minmax(0, 1fr));
            gap: 16px;
            margin: 18px 0 24px;
        }
        .empty-guide div,
        .save-place-bar {
            padding: 18px;
            border-radius: 8px;
            background: rgba(255,255,255,.86);
            border: 1px solid rgba(14,116,144,.18);
            box-shadow:
                0 18px 42px rgba(15,23,42,.12),
                0 0 0 1px rgba(255,255,255,.72) inset;
            backdrop-filter: blur(12px);
        }
        .empty-guide strong,
        .save-place-bar strong {
            display: block;
            color: #0f172a;
            font-size: 1rem;
            margin-bottom: 5px;
        }
        .empty-guide span,
        .save-place-bar span {
            display: block;
            color: #64748b;
            font-size: .92rem;
        }
        .save-place-bar {
            display: flex;
            align-items: center;
            min-height: 74px;
            margin: 0 0 18px;
            background:
                linear-gradient(135deg, rgba(255,255,255,.92), rgba(224,242,254,.82));
            border-color: rgba(14,165,233,.30);
        }
        .aqi-strip {
            display: inline-flex;
            align-items: center;
            gap: 6px;
            padding: 10px 12px;
            margin: 0 0 16px;
            border-radius: 8px;
            background: rgba(255,255,255,.72);
            border: 1px solid rgba(14,116,144,.12);
        }
        .favorite-chip {
            display: flex;
            justify-content: space-between;
            gap: 12px;
            padding: 12px 14px;
            margin: 8px 0;
            border-radius: 8px;
            color: #0f172a;
            background: rgba(255,255,255,.78);
            border: 1px solid rgba(14,116,144,.12);
        }
        .favorite-chip span {
            color: #64748b;
            font-size: .88rem;
        }
        .profile-hero {
            padding: 30px;
            border-radius: 8px;
            background:
                linear-gradient(120deg, rgba(15,23,42,.94), rgba(14,116,144,.82)),
                url("https://images.unsplash.com/photo-1500530855697-b586d89ba3ee?auto=format&fit=crop&w=1600&q=80");
            background-size: cover;
            background-position: center;
            color: white;
            box-shadow: 0 16px 42px rgba(15,23,42,.16);
            margin-bottom: 18px;
        }
        .profile-hero h1 {
            margin: 0 0 6px;
            font-size: clamp(2rem, 4vw, 3.2rem);
            letter-spacing: 0;
        }
        .profile-hero p {
            margin: 0;
            color: #dff7ff;
        }
        .account-pill {
            display: inline-flex;
            padding: 12px 14px;
            border-radius: 8px;
            background: rgba(255,255,255,.76);
            border: 1px solid rgba(14,116,144,.14);
            color: #334155;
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
            font-size: 1.35rem;
            font-weight: 760;
            color: #0f172a;
            margin: 26px 0 12px;
        }
        .aqi-good { color: #15803d; font-weight: 800; }
        .aqi-fair { color: #ca8a04; font-weight: 800; }
        .aqi-bad { color: #dc2626; font-weight: 800; }
        @media (max-width: 900px) {
            .weather-scene {
                grid-template-columns: 1fr;
                padding: 24px;
            }
            .empty-guide {
                grid-template-columns: 1fr;
            }
            .scene-weather {
                min-height: 210px;
            }
            .cloud-b {
                right: 148px;
            }
        }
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
    st.html(f'<div class="section-title">{title}</div>')
