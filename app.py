import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import time
import streamlit.components.v1 as components

# --- 1. PAGE CONFIG & DARK THEME ---
st.set_page_config(page_title="Fraud Sensing System", layout="wide")

# Custom CSS for Light Color Labels and Clean UI
st.markdown("""
    <style>
    .stApp { background-color: #0F172A; } 
    
    /* LIGHT COLOR LABELS (White) */
    label, .stMarkdown p { 
        color: #F8FAFC !important; 
        font-weight: 700 !important;
    }

    /* SPECIFIC LIGHT COLOR FOR PORTAL & RESULT NAMES */
    h3, .stSubheader {
        color: #38BDF8 !important; /* Cyber Blue Light Color */
        font-size: 1.5rem !important;
    }

    .header-box { 
        background: linear-gradient(135deg, #38BDF8 0%, #1D4ED8 100%); 
        padding: 20px; 
        border-radius: 15px; 
        text-align: center; 
        color: white; 
        margin-bottom: 25px;
    }

    .custom-card { 
        background-color: #1E293B; 
        padding: 25px; 
        border-radius: 15px; 
        border: 1px solid #334155;
        margin-bottom: 20px;
    }

    /* Hide empty streamlit containers */
    div[data-testid="stVerticalBlock"] > div:empty {
        display: none !important;
    }
    
    .block-container { padding-top: 1.5rem; }
    </style>
    """, unsafe_allow_html=True)

# --- 2. HEADER ---
st.markdown('<div class="header-box"><h1>🛡️ Fraud Sensing & Alert System</h1></div>', unsafe_allow_html=True)

if 'process_complete' not in st.session_state:
    st.session_state.process_complete = False

# --- 3. LAYOUT ---
col_left, col_right = st.columns([1, 1.2])

with col_left:
    st.markdown('<div class="custom-card">', unsafe_allow_html=True)
    st.subheader("🌐 Transaction Portal") # Light Blue Color Label
    
    txn_amount = st.number_input("Transaction Amount (INR)", value=120000)
    
    # Tap duration (Ippo Slider-aa irukku, neenga number-aa maathanum na st.number_input use pannalam)
    tap_duration = st.slider("Tap Duration (ms)", min_value=1, max_value=500, value=3)
    
    c1, c2 = st.columns(2)
    with c1:
        retry = st.number_input("Retry Count", min_value=0, value=0)
    with c2:
        token = st.selectbox("Tokenized?", options=["1 (Yes)", "0 (No)"])
    
    # Logic Calculation
    base_score = 0.1
    if tap_duration < 50: base_score += 0.45
    if retry > 2: base_score += 0.30
    if txn_amount > 100000: base_score += 0.15
    intelligence_score = min(base_score, 0.99)
    is_fraud = intelligence_score > 0.50

    st.write("")
    if st.button("SENSE RISK & PROCESS", use_container_width=True, type="primary"):
        st.session_state.process_complete = True
        # FIRST: Trigger the pop-up if fraud
        if is_fraud:
             components.html("""<script>alert("🚨 CRITICAL BANK ALERT: An Unauthorized high-risk transaction was sensed and prevented!");</script>""", height=0)
             # Wait for a tiny bit so the alert registers before the rerun
             time.sleep(0.1) 
        
        # SECOND: Only then rerun to show results
        # Note: In most cases, alert blocks the rerun until you click 'OK'
        st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)

with col_right:
    if st.session_state.process_complete:
        # Result Card
        st.markdown('<div class="custom-card">', unsafe_allow_html=True)
        st.subheader("🔍 Analysis Result") # Light Blue Color Label
        if is_fraud:
            st.markdown("<h2 style='color:#FB7185; margin:0;'>CRITICAL: BLOCKED</h2>", unsafe_allow_html=True)
        else:
            st.markdown("<h2 style='color:#34D399; margin:0;'>SECURE: AUTHORIZED</h2>", unsafe_allow_html=True)
        
        st.markdown(f'<div style="background-color:#38BDF8; color:#0F172A; padding:5px 15px; border-radius:10px; display:inline-block; margin-top:10px; font-weight:bold;">Score: {intelligence_score:.2f}</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

        # Gauge Chart Card
        st.markdown('<div class="custom-card">', unsafe_allow_html=True)
        st.write("📊 **Risk Visualization**")
        fig = go.Figure(go.Indicator(
            mode = "gauge+number",
            value = intelligence_score * 100,
            gauge = {
                'axis': {'range': [None, 100], 'tickcolor': "white"},
                'bar': {'color': "#FB7185" if is_fraud else "#34D399"},
                'steps': [{'range': [0, 40], 'color': '#064E3B'}, {'range': [40, 70], 'color': '#78350F'}, {'range': [70, 100], 'color': '#4C0519'}]
            }
        ))
        fig.update_layout(height=280, margin=dict(l=20, r=20, t=30, b=20), paper_bgcolor="rgba(0,0,0,0)", font={'color': "white"})
        st.plotly_chart(fig, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
    else:
        st.markdown("<p style='color:#475569; text-align:center; padding-top:50px;'>Ready for Sensing...</p>", unsafe_allow_html=True)