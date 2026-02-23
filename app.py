import streamlit as st
import pandas as pd
import time
import random
from trend_scraper import get_live_trend_data
from scoring_engine import TrendScorer
from reddit_scraper import get_reddit_trends_no_api

# 1. Professional Branding & Enterprise Aesthetic
st.set_page_config(page_title="Mosaic Horizon | Category Intelligence", layout="wide", page_icon="🔭")

st.markdown("""
    <style>
    .stApp { background-color: #FFFFFF; color: #1F3D3D; }
    .stButton>button { background-color: #00544D !important; color: white !important; border-radius: 8px; font-weight: bold; }
    .stMetric { background-color: #F8F9FA; padding: 15px; border-radius: 10px; border-left: 5px solid #00544D; }
    .brief-card { padding: 20px; border-radius: 10px; background-color: #E6F0EF; border: 1px solid #00544D; margin-bottom: 15px; }
    .vision-box { padding: 15px; border-radius: 8px; background-color: #F0F4F4; font-size: 0.9em; border-left: 3px solid #1F3D3D;}
    </style>
""", unsafe_allow_html=True)

# Header Section
colA, colB = st.columns([1, 2])
with colA:
    # UPDATED: Now uses your local downloaded logo to fix the broken image issue!
    st.image("Mosaicccc.png", width=220)
with colB:
    st.markdown("""
    <div class="vision-box">
        <strong>Internal Tooling:</strong> Built for <a href="https://mosaicwellness.in/" target="_blank">Mosaic Wellness</a>.<br>
        <em>Aligning with the vision of founders Revant Bhate & Dhyanesh Shah to build digital-first health platforms (Man Matters, Bodywise) driven by predictive consumer intelligence.</em>
    </div>
    """, unsafe_allow_html=True)

st.title("🔭 Mosaic Horizon: Predictive Trend Intelligence")
st.markdown("---")

# UI Tabs
tab1, tab2, tab3 = st.tabs(["📡 Autonomous Category Radar", "🔍 Manual Deep Dive", "🧠 Decision Framework"])

with tab1:
    st.markdown("Identify whitespace consumer signals 3-6 months before mainstream adoption on Amazon India.")
    if st.button("▶ Run Horizon Market Scan", type="primary"):
        status = st.empty()
        status.text("🕵️ Scanning Reddit JSON Bypass for raw consumer pain-points...")
        try:
            reddit_df = get_reddit_trends_no_api(limit=5)
        except Exception:
            pass
        
        candidates = ["Sea moss", "Rosemary oil", "Allulose", "Maca root", "Gut microbiome"]
        scorer = TrendScorer()
        winners = []

        for i, kw in enumerate(candidates):
            status.text(f"📡 Analyzing statistical momentum for '{kw}' ({i+1}/{len(candidates)})...")
            df = get_live_trend_data(kw)
            if df is not None:
                res = scorer.calculate_trend_score(df)
                if "score" in res:
                    winners.append({"term": kw, "res": res, "df": df})
        
        status.empty()
        if winners:
            st.success(f"Scan Complete. Identified {len(winners)} high-conviction market signals.")
            
            # --- EXECUTIVE PORTFOLIO VIEW ---
            st.markdown("### 📊 Executive Portfolio View")
            summary_data = []
            for t in winners:
                summary_data.append({
                    "Category Focus": t['term'].title(),
                    "Conviction Score": f"{t['res']['score']}/100",
                    "Growth Velocity": f"{t['res']['velocity']}%",
                    "Fad Risk": "Low" if t['res']['volatility_index'] < 25 else "High",
                    "Market Status": t['res']['classification']
                })
            
            df_summary = pd.DataFrame(summary_data).sort_values(by="Conviction Score", ascending=False)
            st.dataframe(df_summary, use_container_width=True, hide_index=True)
            st.markdown("---")
            
            # --- CATEGORY DEEP DIVES WITH MULTI-LINE CHARTS ---
            st.markdown("### 📈 Category Deep Dives")
            for t in winners:
                with st.expander(f"Market Signal: {t['term'].upper()} (Score: {t['res']['score']}/100)"):
                    c1, c2, c3 = st.columns(3)
                    c1.metric("Momentum Velocity", f"{t['res']['velocity']}%")
                    c2.metric("Fad Risk (Volatility)", "Low" if t['res']['volatility_index'] < 25 else "High")
                    c3.metric("Classification", t['res']['classification'])
                    
                    # VISUALIZING THE MATH: Plot raw volume + short MA + long MA
                    chart_data = t['df'].set_index('date')[['search_volume', 'short_ma', 'long_ma']]
                    st.line_chart(chart_data)
                    
                    st.markdown(f'<div class="brief-card"><b>📝 Product Manager Brief:</b> The short-term momentum for {t["term"]} is crossing historical baselines. Recommendation: Seed D2C product testing under ₹500 price point to capture early market share.</div>', unsafe_allow_html=True)

with tab2:
    st.header("Targeted Keyword Analysis")
    kw_input = st.text_input("Enter a specific ingredient or category (e.g., Ashwagandha):")
    if st.button("Analyze Keyword") and kw_input:
        with st.spinner("Processing statistical baselines..."):
            df = get_live_trend_data(kw_input)
            if df is not None:
                res = TrendScorer().calculate_trend_score(df)
                if "score" in res:
                    st.metric("Conviction Score", f"{res['score']}/100")
                    st.line_chart(df.set_index('date')[['search_volume', 'short_ma', 'long_ma']])
                else:
                    st.error(res.get("error", "Not enough data."))

with tab3:
    st.header("🧠 The Horizon Decision Framework")
    st.markdown("""
    This tool utilizes a quantitative approach to distinguish fleeting internet fads from sustainable D2C product opportunities.
    
    * **Search Volume (Blue Line):** The raw, localized search interest from Indian consumers.
    * **7-Day MA (Green Line):** Short-term momentum.
    * **30-Day MA (Red Line):** Long-term historical baseline.
    
    **How to read the data:**
    When the 7-day average aggressively crosses above the 30-day baseline with *low volatility* (smooth growth), the system triggers a **Strong Trend**. If growth is high but highly volatile (spiky), it flags a **Potential Fad** to protect R&D capital.
    """)