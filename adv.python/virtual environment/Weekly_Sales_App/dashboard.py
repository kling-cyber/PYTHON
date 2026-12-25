import streamlit as st
import statistics
import pandas as pd
import plotly.express as px

# 1. Page Setup
st.set_page_config(
    page_title="3D Sales Studio",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 2. Initialize Session State
if "added_entries" not in st.session_state:
    st.session_state.added_entries = []
if "view_filter" not in st.session_state:
    st.session_state.view_filter = "All"
if "last_action_msg" not in st.session_state:
    st.session_state.last_action_msg = "🚀 Welcome! Explore your 3D sales studio, unlock badges, or add products below."
if "action_count" not in st.session_state:
    st.session_state.action_count = 0

# 3. Responsive Fluid Layout + 3D Animations + Button Effects CSS
st.markdown("""
    <style>
    @import url('https://googleapis.com');

    /* Force Crisp Light Theme Across All Devices */
    :root, .stApp, [data-testid="stAppViewContainer"] {
        color-scheme: light !important;
        --primary-color: #2563EB !important;
        --background-color: #F1F5F9 !important;
        --secondary-background-color: #FFFFFF !important;
        --text-color: #0F172A !important;
        font-family: 'Plus Jakarta Sans', sans-serif !important;
        background: linear-gradient(180deg, #E0E7FF 0%, #F8FAFC 45%, #EEF2FF 100%) !important;
        color: #0F172A !important;
        overflow-x: hidden !important;
    }

    header[data-testid="stHeader"] { background: transparent !important; }
    section[data-testid="stSidebar"] { display: none !important; }

    /* Fluid Auto-Fit Width for Mobile, Tablet & Laptop */
    .block-container {
        width: 100% !important;
        max-width: 1280px !important;
        padding-top: clamp(0.75rem, 2vw, 1.75rem) !important;
        padding-bottom: clamp(1.5rem, 3vw, 3rem) !important;
        padding-left: clamp(0.75rem, 2.5vw, 2rem) !important;
        padding-right: clamp(0.75rem, 2.5vw, 2rem) !important;
        margin: 0 auto !important;
        box-sizing: border-box !important;
    }

    /* Ensure Dark High-Contrast Text Everywhere */
    p, span, label, div, h1, h2, h3, h4,
    [data-testid="stWidgetLabel"] p,
    [data-testid="stMetricLabel"] p,
    [data-testid="stMarkdownContainer"] p {
        color: #0F172A !important;
    }

    /* =========================================
       3D PERSPECTIVE ANIMATIONS
       ========================================= */
    @keyframes flipIn3D {
        0% {
            opacity: 0;
            transform: perspective(1000px) rotateX(-16deg) translateY(24px) scale(0.97);
        }
        100% {
            opacity: 1;
            transform: perspective(1000px) rotateX(0deg) translateY(0px) scale(1);
        }
    }

    @keyframes orbitFloat3D {
        0%, 100% {
            transform: perspective(600px) translateY(0px) rotateY(-6deg) rotateX(3deg);
        }
        50% {
            transform: perspective(600px) translateY(-7px) rotateY(6deg) rotateX(-3deg);
        }
    }

    @keyframes shimmerSweep {
        0% { left: -120%; }
        100% { left: 220%; }
    }

    @keyframes activeGlowPulse {
        0%, 100% { box-shadow: 0 6px 0 #1E3A8A, 0 0 0 0 rgba(37, 99, 235, 0.5); }
        50% { box-shadow: 0 6px 0 #1E3A8A, 0 0 18px 5px rgba(37, 99, 235, 0.25); }
    }

    @keyframes ribbonPop3D {
        0% { transform: perspective(700px) rotateX(15deg) scale(0.98); opacity: 0.7; }
        100% { transform: perspective(700px) rotateX(0deg) scale(1); opacity: 1; }
    }

    /* 3D Hero Banner */
    .hero-3d {
        background: linear-gradient(135deg, #2563EB 0%, #4F46E5 50%, #7C3AED 100%);
        border-radius: 24px;
        padding: clamp(18px, 3vw, 30px);
        margin-bottom: 16px;
        border: 2px solid #1E1B4B;
        box-shadow: 0 10px 0 #1E1B4B, 0 22px 34px rgba(37, 99, 235, 0.25);
        animation: flipIn3D 0.6s cubic-bezier(0.22, 1, 0.36, 1);
        display: flex;
        justify-content: space-between;
        align-items: center;
        flex-wrap: wrap;
        gap: 14px;
        transform-style: preserve-3d;
        transition: transform 0.35s ease;
    }
    .hero-3d:hover {
        transform: perspective(1100px) rotateX(2deg) rotateY(-1deg) translateY(-3px);
    }
    .hero-3d h1 {
        margin: 0;
        font-size: clamp(22px, 3vw, 34px);
        font-weight: 800;
        color: #FFFFFF !important;
        text-shadow: 0 3px 0 #1E1B4B;
    }
    .hero-3d p {
        margin: 6px 0 0 0;
        font-size: clamp(13px, 1.5vw, 16px);
        color: #E0E7FF !important;
        font-weight: 500;
    }
    .floating-3d-badge {
        background: #FACC15;
        color: #0F172A !important;
        padding: 9px 16px;
        border-radius: 16px;
        font-weight: 800;
        font-size: clamp(12px, 1.3vw, 14px);
        border: 2px solid #1E1B4B;
        box-shadow: 0 6px 0 #1E1B4B;
        animation: orbitFloat3D 3.5s ease-in-out infinite;
    }

    /* Live Action Feedback Ribbon */
    .action-ribbon {
        background: #FFFFFF;
        border: 2px solid #2563EB;
        border-left: 8px solid #2563EB;
        border-radius: 14px;
        padding: 12px 18px;
        margin-bottom: 20px;
        font-weight: 700;
        font-size: clamp(13px, 1.4vw, 15px);
        box-shadow: 0 6px 14px rgba(37, 99, 235, 0.08);
        animation: ribbonPop3D 0.4s cubic-bezier(0.34, 1.56, 0.64, 1);
        display: flex;
        justify-content: space-between;
        align-items: center;
        flex-wrap: wrap;
        gap: 8px;
    }
    .click-counter-pill {
        background: #EFF6FF;
        color: #1D4ED8 !important;
        border: 1.5px solid #93C5FD;
        padding: 3px 12px;
        border-radius: 999px;
        font-size: 12px;
        font-weight: 800;
    }

    /* 3D KPI Metric Cards */
    div[data-testid="stMetric"] {
        background: #FFFFFF !important;
        border: 2px solid #CBD5E1 !important;
        border-bottom: 7px solid #2563EB !important;
        border-radius: 20px !important;
        padding: 16px 18px !important;
        box-shadow: 0 12px 22px rgba(15, 23, 42, 0.07) !important;
        animation: flipIn3D 0.65s cubic-bezier(0.22, 1, 0.36, 1);
        transition: transform 0.25s cubic-bezier(0.22, 1, 0.36, 1), box-shadow 0.25s ease !important;
        transform-style: preserve-3d;
    }
    div[data-testid="stMetric"]:hover {
        transform: perspective(700px) rotateX(7deg) rotateY(-5deg) translateY(-6px) !important;
        box-shadow: 0 20px 32px rgba(37, 99, 235, 0.16) !important;
    }
    div[data-testid="column"]:nth-of-type(1) div[data-testid="stMetric"] { border-bottom-color: #2563EB !important; }
    div[data-testid="column"]:nth-of-type(2) div[data-testid="stMetric"] { border-bottom-color: #10B981 !important; }
    div[data-testid="column"]:nth-of-type(3) div[data-testid="stMetric"] { border-bottom-color: #F59E0B !important; }
    div[data-testid="column"]:nth-of-type(4) div[data-testid="stMetric"] { border-bottom-color: #8B5CF6 !important; }
    div[data-testid="column"]:nth-of-type(5) div[data-testid="stMetric"] { border-bottom-color: #EC4899 !important; }

    div[data-testid="stMetricLabel"] p {
        color: #475569 !important;
        font-size: 13px !important;
        font-weight: 700 !important;
    }
    div[data-testid="stMetricValue"] div {
        color: #0F172A !important;
        font-size: clamp(22px, 2.2vw, 28px) !important;
        font-weight: 800 !important;
    }

    /* 3D Podium Trophy Cards */
    .podium-card {
        border-radius: 20px;
        padding: 18px 20px;
        border: 2px solid #1E293B;
        text-align: center;
        animation: flipIn3D 0.7s ease-out;
        transition: transform 0.25s cubic-bezier(0.34, 1.56, 0.64, 1);
    }
    .podium-card:hover {
        transform: perspective(700px) rotateX(6deg) translateY(-6px) scale(1.02);
    }
    .podium-gold {
        background: linear-gradient(180deg, #FEF9C3 0%, #FDE047 100%);
        box-shadow: 0 8px 0 #CA8A04;
    }
    .podium-silver {
        background: linear-gradient(180deg, #F8FAFC 0%, #E2E8F0 100%);
        box-shadow: 0 8px 0 #64748B;
    }
    .podium-bronze {
        background: linear-gradient(180deg, #FFEDD5 0%, #FDBA74 100%);
        box-shadow: 0 8px 0 #C2410C;
    }

    /* 3D Activity & Widget Cards */
    .card-3d {
        background: #FFFFFF;
        border: 2px solid #CBD5E1;
        border-bottom: 6px solid #94A3B8;
        border-radius: 20px;
        padding: 18px 20px;
        box-shadow: 0 10px 20px rgba(15, 23, 42, 0.05);
        margin-bottom: 12px;
        animation: flipIn3D 0.7s ease-out;
        transition: transform 0.25s ease, box-shadow 0.25s ease;
    }
    .card-3d:hover {
        transform: perspective(800px) rotateX(4deg) translateY(-4px);
        box-shadow: 0 16px 28px rgba(15, 23, 42, 0.1);
    }

    /* Achievement Badges */
    .badge-chip {
        display: inline-block;
        padding: 8px 14px;
        margin: 4px;
        border-radius: 14px;
        font-weight: 800;
        font-size: 13px;
        border: 2px solid #0F172A;
        box-shadow: 0 4px 0 #0F172A;
        transition: transform 0.2s ease;
    }
    .badge-chip:hover {
        transform: translateY(-3px) scale(1.04);
    }
    .badge-unlocked { background: #DCFCE7; color: #14532D !important; }
    .badge-locked { background: #F1F5F9; color: #94A3B8 !important; border-color: #CBD5E1; box-shadow: 0 4px 0 #CBD5E1; }

    /* =========================================
       DISTINCT INTERACTIVE BUTTON ANIMATIONS
       ========================================= */
    div.stButton > button {
        position: relative !important;
        overflow: hidden !important;
        background: linear-gradient(180deg, #3B82F6 0%, #2563EB 100%) !important;
        color: #FFFFFF !important;
        border: 2px solid #1E3A8A !important;
        border-radius: 14px !important;
        box-shadow: 0 6px 0 #1E3A8A !important;
        font-weight: 700 !important;
        font-size: 15px !important;
        padding: 10px 18px !important;
        transition: transform 0.15s cubic-bezier(0.34, 1.56, 0.64, 1), box-shadow 0.15s ease !important;
    }
    div.stButton > button[kind="primary"] {
        background: linear-gradient(180deg, #10B981 0%, #059669 100%) !important;
        border-color: #064E3B !important;
        animation: activeGlowPulse 2.2s infinite !important;
    }
    div.stButton > button p {
        color: #FFFFFF !important;
        position: relative;
        z-index: 2;
    }
    div.stButton > button::after {
        content: "";
        position: absolute;
        top: 0;
        left: -120%;
        width: 60%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(255,255,255,0.45), transparent);
        transform: skewX(-20deg);
        z-index: 1;
    }
    div.stButton > button:hover::after {
        animation: shimmerSweep 0.65s ease;
    }
    div.stButton > button:hover {
        transform: translateY(-3px) scale(1.01) !important;
        box-shadow: 0 9px 0 #1E3A8A !important;
    }
    div.stButton > button:active {
        transform: translateY(4px) scale(0.97) !important;
        box-shadow: 0 2px 0 #1E3A8A !important;
    }

    /* Download Button (Royal Purple + Glow Ring) */
    div[data-testid="stDownloadButton"] > button {
        background: linear-gradient(180deg, #8B5CF6 0%, #6D28D9 100%) !important;
        color: #FFFFFF !important;
        border: 2px solid #3B0764 !important;
        border-radius: 14px !important;
        box-shadow: 0 6px 0 #3B0764 !important;
        font-weight: 700 !important;
        padding: 10px 18px !important;
        transition: all 0.15s ease !important;
    }
    div[data-testid="stDownloadButton"] > button * { color: #FFFFFF !important; }
    div[data-testid="stDownloadButton"] > button:hover {
        transform: translateY(-3px) !important;
        box-shadow: 0 9px 0 #3B0764, 0 0 20px rgba(139, 92, 246, 0.5) !important;
    }
    div[data-testid="stDownloadButton"] > button:active {
        transform: translateY(4px) scale(0.97) !important;
        box-shadow: 0 2px 0 #3B0764 !important;
    }

    /* Light Inputs, Selectboxes & File Uploader */
    [data-testid="stFileUploader"] section {
        background-color: #FFFFFF !important;
        border: 2px dashed #2563EB !important;
        border-radius: 16px !important;
        padding: 10px !important;
    }
    [data-testid="stFileUploader"] section * { color: #0F172A !important; }
    [data-testid="stFileUploader"] button {
        background-color: #EFF6FF !important;
        color: #1D4ED8 !important;
        border: 2px solid #2563EB !important;
        border-radius: 10px !important;
        font-weight: 700 !important;
    }
    div[data-baseweb="select"] > div,
    div[data-baseweb="input"] > div,
    div[data-baseweb="base-input"] {
        background-color: #FFFFFF !important;
        border: 2px solid #CBD5E1 !important;
        border-radius: 12px !important;
        color: #0F172A !important;
    }
    input, [data-baseweb="select"] span {
        color: #0F172A !important;
        -webkit-text-fill-color: #0F172A !important;
    }
    button[data-testid="stNumberInputStepDown"],
    button[data-testid="stNumberInputStepUp"] {
        background-color: #E2E8F0 !important;
        color: #0F172A !important;
    }
    ul[role="listbox"], ul[role="listbox"] li {
        background-color: #FFFFFF !important;
        color: #0F172A !important;
    }

    /* Responsive Scrollable Table */
    .table-responsive-wrap {
        width: 100%;
        overflow-x: auto;
        -webkit-overflow-scrolling: touch;
        border-radius: 20px;
        border: 2px solid #CBD5E1;
        border-bottom: 7px solid #64748B;
        box-shadow: 0 14px 28px rgba(15, 23, 42, 0.08);
        animation: flipIn3D 0.8s ease-out;
        background: #FFFFFF;
    }
    .table-3d {
        width: 100%;
        min-width: 560px;
        border-collapse: collapse;
        background: #FFFFFF;
    }
    .table-3d th {
        background: #1E293B;
        color: #FFFFFF !important;
        font-size: 14px;
        font-weight: 700;
        text-align: left;
        padding: 14px 18px;
        white-space: nowrap;
    }
    .table-3d td {
        padding: 12px 18px;
        font-size: 15px;
        font-weight: 600;
        color: #0F172A !important;
        border-bottom: 1px solid #E2E8F0;
        transition: background-color 0.2s ease;
    }
    .table-3d tr:last-child td { border-bottom: none; }
    .table-3d tr:hover td { background-color: #EFF6FF; }

    .pill-badge {
        display: inline-block;
        padding: 4px 12px;
        border-radius: 999px;
        font-size: 13px;
        font-weight: 700;
        white-space: nowrap;
    }
    .pill-wknd { background: #EDE9FE; color: #5B21B6 !important; }
    .pill-wkdy { background: #DBEAFE; color: #1E40AF !important; }

    .meter-bg {
        background: #E2E8F0;
        border-radius: 999px;
        height: 12px;
        width: 100%;
        min-width: 110px;
        overflow: hidden;
    }
    .meter-fill {
        background: linear-gradient(90deg, #2563EB, #7C3AED);
        height: 100%;
        border-radius: 999px;
        transition: width 0.6s ease-out;
    }

    /* Mobile & Tablet Breakpoints */
    @media (max-width: 1024px) and (min-width: 769px) {
        div[data-testid="horizontal-block"] { flex-wrap: wrap !important; }
        div[data-testid="column"] { flex: 1 1 48% !important; min-width: 48% !important; }
    }
    @media (max-width: 768px) {
        div[data-testid="horizontal-block"] { flex-wrap: wrap !important; gap: 0.65rem !important; }
        div[data-testid="column"] { width: 100% !important; flex: 1 1 100% !important; min-width: 100% !important; }
        .hero-3d { text-align: center; justify-content: center; }
        div.stButton > button, div[data-testid="stDownloadButton"] > button { min-height: 46px !important; }
    }
    </style>
""", unsafe_allow_html=True)

# 4. Load Data
@st.cache_data
def load_excel(file):
    return pd.read_excel(file)

# 5. Hero Header & Live Action Ribbon
st.markdown("""
    <div class="hero-3d">
        <div>
            <h1>🚀 3D Weekly Sales Studio</h1>
            <p>Interactive analytics, trophy podiums, badges & live product tools</p>
        </div>
        <div class="floating-3d-badge">📱💻 Auto-Fit Screen</div>
    </div>
""", unsafe_allow_html=True)

st.markdown(f"""
    <div class="action-ribbon">
        <span>{st.session_state.last_action_msg}</span>
        <span class="click-counter-pill">⚡ {st.session_state.action_count} Actions</span>
    </div>
""", unsafe_allow_html=True)

# 6. Step 1: Filter Bar & Upload
st.markdown("### 1️⃣ Filter & Customize View")
f1, f2, f3, f4 = st.columns([1, 1, 1, 1.8])

with f1:
    if st.button("📅 All Days", type="primary" if st.session_state.view_filter == "All" else "secondary", use_container_width=True):
        st.session_state.view_filter = "All"
        st.session_state.action_count += 1
        st.session_state.last_action_msg = "📅 Showing **All Days** of the week!"
        st.toast("Showing All Days!", icon="📅")
        st.rerun()

with f2:
    if st.button("💼 Weekdays", type="primary" if st.session_state.view_filter == "Weekdays" else "secondary", use_container_width=True):
        st.session_state.view_filter = "Weekdays"
        st.session_state.action_count += 1
        st.session_state.last_action_msg = "💼 Filtered to **Weekdays (Mon–Fri)**!"
        st.toast("Showing Weekdays!", icon="💼")
        st.rerun()

with f3:
    if st.button("🌴 Weekends", type="primary" if st.session_state.view_filter == "Weekends" else "secondary", use_container_width=True):
        st.session_state.view_filter = "Weekends"
        st.session_state.action_count += 1
        st.session_state.last_action_msg = "🌴 Filtered to **Weekends (Sat–Sun)**!"
        st.toast("Showing Weekends!", icon="🌴")
        st.rerun()

with f4:
    uploaded = st.file_uploader("Upload Excel (`sales.xlsx`)", type=["xlsx"], label_visibility="collapsed")

source = uploaded if uploaded is not None else "sales.xlsx"
try:
    base_df = load_excel(source)
except Exception as e:
    st.error(f"Could not open `sales.xlsx`: {e}")
    st.stop()

# Ensure Product column exists
if "Product" not in base_df.columns:
    base_df["Product"] = base_df["Day"]

# Combine base data and custom added entries, merging matching (Product, Day) rows cleanly
raw_df = pd.concat([base_df, pd.DataFrame(st.session_state.added_entries)], ignore_index=True) if st.session_state.added_entries else base_df.copy()
group_keys = [c for c in ["Product", "Day", "Day Type"] if c in raw_df.columns]
df = raw_df.groupby(group_keys, sort=False, as_index=False)["Units"].sum()

if st.session_state.view_filter == "Weekdays":
    filtered_df = df[~df["Day"].isin(["Saturday", "Sunday"])]
elif st.session_state.view_filter == "Weekends":
    filtered_df = df[df["Day"].isin(["Saturday", "Sunday"])]
else:
    filtered_df = df.copy()

if filtered_df.empty:
    st.warning("No rows match this filter. Click **All Days** to reset.")
    st.stop()

# Core Metrics
total_units = int(filtered_df["Units"].sum())
max_units = int(filtered_df["Units"].max())
min_units = int(filtered_df["Units"].min())
avg_units = round(filtered_df["Units"].mean(), 2)
try:
    mode_units = statistics.mode(filtered_df["Units"])
except statistics.StatisticsError:
    mode_units = filtered_df["Units"].mode().iloc[0]

st.markdown("<br>", unsafe_allow_html=True)

# 7. Step 2: 3D KPI Summary Cards
st.markdown("### 2️⃣ Key Sales Numbers")
m1, m2, m3, m4, m5 = st.columns(5)
m1.metric("Total Units Sold", f"{total_units:,}")
m2.metric("Highest Sales", f"{max_units:,}")
m3.metric("Lowest Sales", f"{min_units:,}")
m4.metric("Daily Average", f"{avg_units}")
m5.metric("Most Common (Mode)", f"{int(mode_units):,}")

st.markdown("<br>", unsafe_allow_html=True)

# 8. Step 3: Top 3 Champions Podium & Weekday vs. Weekend Tug-of-War
st.markdown("### 3️⃣ Top Performers Podium & Weekly Battle")
top3 = filtered_df.sort_values(by="Units", ascending=False).head(3).reset_index(drop=True)
p1, p2, p3 = st.columns(3)

podium_styles = [
    ("🥇 1st Place Champion", "podium-gold"),
    ("🥈 2nd Place Runner-Up", "podium-silver"),
    ("🥉 3rd Place Star", "podium-bronze")
]

for idx, col in enumerate([p1, p2, p3]):
    if idx < len(top3):
        row = top3.iloc[idx]
        title_txt, css_cls = podium_styles[idx]
        with col:
            st.markdown(f"""
                <div class="podium-card {css_cls}">
                    <div style="font-size:14px; font-weight:800; margin-bottom:6px;">{title_txt}</div>
                    <div style="font-size:22px; font-weight:800;">{row['Product']}</div>
                    <div style="font-size:15px; font-weight:700; margin-top:4px;">{row['Day']} • <b>{int(row['Units']):,} units</b></div>
                </div>
            """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# Weekday vs Weekend Tug-of-War Bar
wknd_units = int(df[df["Day"].isin(["Saturday", "Sunday"])]["Units"].sum())
wkdy_units = int(df[~df["Day"].isin(["Saturday", "Sunday"])]["Units"].sum())
grand_total = max(wknd_units + wkdy_units, 1)
wkdy_pct = round((wkdy_units / grand_total) * 100)
wknd_pct = 100 - wkdy_pct

st.markdown(f"""
    <div class="card-3d">
        <div style="display:flex; justify-content:space-between; font-weight:800; margin-bottom:8px; flex-wrap:wrap; gap:6px;">
            <span>💼 Weekdays: {wkdy_units:,} units ({wkdy_pct}%)</span>
            <span>⚔️ Weekday vs. Weekend Share</span>
            <span>🌴 Weekends: {wknd_units:,} units ({wknd_pct}%)</span>
        </div>
        <div style="display:flex; height:18px; border-radius:999px; overflow:hidden; border:2px solid #0F172A;">
            <div style="width:{wkdy_pct}%; background:#2563EB; transition:width 0.5s ease;"></div>
            <div style="width:{wknd_pct}%; background:#8B5CF6; transition:width 0.5s ease;"></div>
        </div>
    </div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# 9. Step 4: Interactive Charts (Overflow-Free & Grouped by Product or Day)
st.markdown("### 4️⃣ Visual Sales Charts")
ctrl_c1, ctrl_c2, ctrl_c3 = st.columns(3)
with ctrl_c1:
    group_by_col = st.selectbox("📌 Group Charts By:", ["Product", "Day"])
with ctrl_c2:
    palettes = {
        "Electric Pop": ["#2563EB", "#10B981", "#F59E0B", "#8B5CF6", "#EC4899", "#06B6D4", "#F97316", "#14B8A6"],
        "Tropical Sunset": ["#F43F5E", "#FB923C", "#FACC15", "#2DD4BF", "#38BDF8", "#A855F7", "#EC4899", "#84CC16"],
        "Mint & Berry": ["#059669", "#34D399", "#6366F1", "#A855F7", "#F472B6", "#0284C7", "#F59E0B", "#E11D48"]
    }
    chosen_mood = st.selectbox("🎨 Chart Color Mood:", list(palettes.keys()))
with ctrl_c3:
    second_chart_type = st.selectbox("📊 Second Chart Style:", ["Vertical Bar Chart", "Horizontal Bar Chart", "Smooth Trend Line"])

chart_df = filtered_df.groupby(group_by_col, sort=False, as_index=False)["Units"].sum()
chart_max = int(chart_df["Units"].max()) if not chart_df.empty else 100

active_colors = palettes[chosen_mood]
chart_left, chart_right = st.columns(2)

with chart_left:
    st.markdown(f"**🍩 Sales Share by {group_by_col} (Pie Chart)**")
    fig_pie = px.pie(
        chart_df,
        names=group_by_col,
        values="Units",
        hole=0.38,
        color_discrete_sequence=active_colors
    )
    fig_pie.update_traces(
        textposition="inside",
        textinfo="percent+label",
        marker=dict(line=dict(color="#FFFFFF", width=3)),
        textfont=dict(size=14, color="#FFFFFF")
    )
    fig_pie.update_layout(
        height=400,
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font=dict(color="#0F172A", size=14),
        legend=dict(font=dict(color="#0F172A")),
        margin=dict(l=15, r=15, t=25, b=20)
    )
    st.plotly_chart(fig_pie, use_container_width=True)

with chart_right:
    st.markdown(f"**📈 {second_chart_type} (by {group_by_col})**")
    if second_chart_type == "Horizontal Bar Chart":
        fig_sec = px.bar(
            chart_df,
            x="Units",
            y=group_by_col,
            orientation="h",
            color=group_by_col,
            text_auto=True,
            color_discrete_sequence=active_colors
        )
        fig_sec.update_traces(
            marker_line_color="#1E293B",
            marker_line_width=1.5,
            textfont=dict(size=14, color="#0F172A"),
            textposition="outside",
            cliponaxis=False
        )
        fig_sec.update_layout(
            xaxis=dict(range=[0, chart_max * 1.25], gridcolor="#E2E8F0", title="Units Sold"),
            yaxis=dict(title="")
        )
    elif second_chart_type == "Smooth Trend Line":
        fig_sec = px.line(
            chart_df,
            x=group_by_col,
            y="Units",
            markers=True,
            text="Units",
            color_discrete_sequence=[active_colors[0]]
        )
        fig_sec.update_traces(
            line=dict(width=4),
            marker=dict(size=12, line=dict(width=2, color="#0F172A")),
            textposition="top center",
            cliponaxis=False
        )
        fig_sec.update_layout(
            yaxis=dict(range=[0, chart_max * 1.25], gridcolor="#E2E8F0", title="Units Sold"),
            xaxis=dict(title="")
        )
    else:
        fig_sec = px.bar(
            chart_df,
            x=group_by_col,
            y="Units",
            color=group_by_col,
            text_auto=True,
            color_discrete_sequence=active_colors
        )
        fig_sec.update_traces(
            marker_line_color="#1E293B",
            marker_line_width=1.5,
            textfont=dict(size=14, color="#0F172A"),
            textposition="outside",
            cliponaxis=False
        )
        fig_sec.update_layout(
            yaxis=dict(range=[0, chart_max * 1.25], gridcolor="#E2E8F0", title="Units Sold"),
            xaxis=dict(title="")
        )

    fig_sec.update_layout(
        height=400,
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font=dict(color="#0F172A", size=14),
        showlegend=False,
        margin=dict(l=15, r=25, t=30, b=20)
    )
    st.plotly_chart(fig_sec, use_container_width=True)

st.markdown("<br>", unsafe_allow_html=True)

# 10. Step 5: Interactive Sales Tools & Smart Add/Update Product Builder
st.markdown("### 5️⃣ Interactive Sales Tools & Product Manager")
act_col1, act_col2, act_col3 = st.columns(3)

# Tool 1: Compare Any Two Products
with act_col1:
    st.markdown("""
        <div class="card-3d">
            <h4>⚖️ Compare Any Two Products</h4>
            <p style="font-size:14px; color:#475569;">Pick two products to see the exact sales difference.</p>
        </div>
    """, unsafe_allow_html=True)
    prod_options = filtered_df["Product"].unique().tolist()
    p_first = st.selectbox("First Product:", prod_options, index=0, key="cmp_p1")
    p_second = st.selectbox("Second Product:", prod_options, index=min(1, len(prod_options) - 1), key="cmp_p2")
    u1 = int(filtered_df[filtered_df["Product"] == p_first]["Units"].sum())
    u2 = int(filtered_df[filtered_df["Product"] == p_second]["Units"].sum())
    diff = u1 - u2
    if diff > 0:
        st.success(f"**{p_first}** ({u1} units) beats **{p_second}** ({u2} units) by **+{diff} units**.")
    elif diff < 0:
        st.info(f"**{p_second}** ({u2} units) beats **{p_first}** ({u1} units) by **+{abs(diff)} units**.")
    else:
        st.write(f"**{p_first}** and **{p_second}** are tied at **{u1} units** each!")

# Tool 2: What-If Growth & Achievement Badges
with act_col2:
    st.markdown("""
        <div class="card-3d">
            <h4>🏅 Growth Simulator & Badges</h4>
            <p style="font-size:14px; color:#475569;">Slide to forecast growth and unlock milestone badges.</p>
        </div>
    """, unsafe_allow_html=True)
    growth_pct = st.slider("Expected Sales Boost (%):", min_value=0, max_value=100, value=20, step=5)
    projected_total = int(total_units * (1 + growth_pct / 100))
    st.metric(f"Projected Total (+{growth_pct}%)", f"{projected_total:,} units", delta=f"+{projected_total - total_units:,} extra units")

    badges_html = ""
    badges_html += f'<span class="badge-chip {"badge-unlocked" if projected_total >= 300 else "badge-locked"}">💯 300+ Club</span>'
    badges_html += f'<span class="badge-chip {"badge-unlocked" if projected_total >= 500 else "badge-locked"}">🚀 500+ Rocket</span>'
    badges_html += f'<span class="badge-chip {"badge-unlocked" if len(st.session_state.added_entries) > 0 else "badge-locked"}">✍️ Live Editor</span>'
    st.markdown(badges_html, unsafe_allow_html=True)

# Tool 3: Smart Add / Update Product (No Duplicate #1/#2 Rows!)
with act_col3:
    st.markdown("""
        <div class="card-3d">
            <h4>➕ Add / Update Product</h4>
            <p style="font-size:14px; color:#475569;">Pick an existing product or type a new one to update charts!</p>
        </div>
    """, unsafe_allow_html=True)

    existing_products = ["➕ Type a New Product..."] + df["Product"].unique().tolist()
    selected_choice = st.selectbox("Select or Create Product:", existing_products, key="select_prod_mode")

    if selected_choice == "➕ Type a New Product...":
        typed_name = st.text_input("New Product Name:", value="", placeholder="Type name here (e.g. Orange Juice)", key="new_prod_input")
        final_prod_name = typed_name.strip()
    else:
        final_prod_name = selected_choice

    new_item_day = st.selectbox("Day of Week:", ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"], key="new_day_input")
    new_item_units = st.number_input("Units Sold:", min_value=1, max_value=1000, value=55, key="new_units_input")

    if st.button("✨ Save to Charts", use_container_width=True, key="btn_add_entry"):
        if not final_prod_name:
            st.warning("⚠️ Please type a **Product Name** in the box above before clicking Save!")
        else:
            merged = False
            for entry in st.session_state.added_entries:
                if entry["Product"].lower() == final_prod_name.lower() and entry["Day"] == new_item_day:
                    entry["Units"] += int(new_item_units)
                    merged = True
                    break

            if not merged:
                new_record = {
                    "Product": final_prod_name,
                    "Day": new_item_day,
                    "Units": int(new_item_units)
                }
                if "Day Type" in base_df.columns:
                    new_record["Day Type"] = "Weekend" if new_item_day in ["Saturday", "Sunday"] else "Weekday"
                st.session_state.added_entries.append(new_record)

            st.session_state.view_filter = "All"
            st.session_state.action_count += 1
            st.session_state.last_action_msg = f"✅ Saved **{final_prod_name}** (+{int(new_item_units)} units on {new_item_day})!"
            st.toast(f"Saved {final_prod_name}!", icon="🎉")
            st.rerun()

st.markdown("<br>", unsafe_allow_html=True)

# 11. Step 6: Searchable, Sortable 3D Sales Table & Export
st.markdown("### 6️⃣ Complete Weekly Sales Table")
t_ctrl1, t_ctrl2 = st.columns([2, 1])
with t_ctrl1:
    search_txt = st.text_input("🔍 Search Table (by product, day, or type):", placeholder="Type to filter rows...")
with t_ctrl2:
    sort_order = st.selectbox("🔃 Sort Rows By:", ["Original Order", "Highest Units First", "Lowest Units First"])

table_df = filtered_df.copy()
if search_txt.strip():
    table_df = table_df[table_df.apply(lambda r: search_txt.lower() in str(r.values).lower(), axis=1)]

if sort_order == "Highest Units First":
    table_df = table_df.sort_values(by="Units", ascending=False)
elif sort_order == "Lowest Units First":
    table_df = table_df.sort_values(by="Units", ascending=True)

table_max = int(table_df["Units"].max()) if not table_df.empty else 1
headers = "".join([f"<th>{c}</th>" for c in table_df.columns]) + "<th>Relative Volume</th>"
body_rows = ""

for _, row in table_df.iterrows():
    tds = ""
    for col in table_df.columns:
        val = row[col]
        if str(col).lower() == "day type":
            cls = "pill-wknd" if "weekend" in str(val).lower() else "pill-wkdy"
            tds += f'<td><span class="pill-badge {cls}">{val}</span></td>'
        elif str(col).lower() == "units":
            tds += f"<td><b>{val:,}</b></td>"
        else:
            tds += f"<td>{val}</td>"

    fill_pct = int((row["Units"] / table_max) * 100) if table_max > 0 else 0
    tds += f"""
        <td style="width: 200px;">
            <div class="meter-bg">
                <div class="meter-fill" style="width: {fill_pct}%;"></div>
            </div>
        </td>
    """
    body_rows += f"<tr>{tds}</tr>"

st.markdown(f"""
    <div class="table-responsive-wrap">
        <table class="table-3d">
            <thead><tr>{headers}</tr></thead>
            <tbody>{body_rows}</tbody>
        </table>
    </div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)
dl_col, reset_col = st.columns([1.4, 4])
with dl_col:
    st.download_button(
        label="⬇️ Download CSV Report",
        data=table_df.to_csv(index=False).encode("utf-8"),
        file_name="weekly_sales_report.csv",
        mime="text/csv",
        use_container_width=True
    )
with reset_col:
    if st.session_state.added_entries:
        if st.button("🔄 Reset Added Products", key="btn_reset_entries"):
            st.session_state.added_entries = []
            st.session_state.action_count += 1
            st.session_state.last_action_msg = "🔄 Added products cleared! Restored original Excel data."
            st.toast("Restored original data!", icon="🔄")
            st.rerun()
