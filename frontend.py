import streamlit as st
import requests
import plotly.graph_objects as go
import time

# 1. Page Configuration
st.set_page_config(
    page_title="AuraFit AI — Weight Predictor",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 2. Clean, High-Contrast Colorful CSS
st.markdown("""
<style>
    @import url('https://googleapis.com');

    html, body, [class*="css"] {
        font-family: 'Poppins', sans-serif !important;
    }

    /* Vibrant Colorful Mesh Gradient Background */
    .stApp {
        background: linear-gradient(135deg, #eef2ff 0%, #e0e7ff 35%, #fae8ff 70%, #e0f2fe 100%);
        color: #1e293b;
    }

    header[data-testid="stHeader"] { background: transparent; }
    footer { visibility: hidden; }

    @keyframes slideUp {
        from { opacity: 0; transform: translateY(18px); }
        to { opacity: 1; transform: translateY(0); }
    }

    /* Banner Styling */
    .banner {
        background: linear-gradient(120deg, #4f46e5, #7c3aed, #ec4899);
        padding: 2rem 2.5rem;
        border-radius: 24px;
        color: white;
        box-shadow: 0 20px 40px rgba(79, 70, 229, 0.25);
        margin-bottom: 1.8rem;
        animation: slideUp 0.6s ease-out;
        display: flex;
        justify-content: space-between;
        align-items: center;
        flex-wrap: wrap;
        gap: 1rem;
    }
    .banner h1 {
        margin: 0;
        font-size: 2.2rem;
        font-weight: 800;
        color: #ffffff !important;
        letter-spacing: -0.5px;
    }
    .banner p {
        margin: 0.3rem 0 0 0;
        font-size: 1rem;
        color: #e0e7ff !important;
    }

    /* Status Badge */
    .status-chip {
        background: rgba(255, 255, 255, 0.2);
        backdrop-filter: blur(10px);
        padding: 8px 16px;
        border-radius: 999px;
        font-weight: 600;
        font-size: 0.88rem;
        color: #ffffff;
        border: 1px solid rgba(255,255,255,0.35);
    }

    /* Native Bordered Containers as Clean White Cards */
    div[data-testid="stVerticalBlockBorderWrapper"] {
        background: rgba(255, 255, 255, 0.88) !important;
        backdrop-filter: blur(16px);
        border-radius: 22px !important;
        border: 1px solid rgba(255, 255, 255, 0.9) !important;
        box-shadow: 0 12px 32px rgba(30, 41, 59, 0.08) !important;
        padding: 1.2rem !important;
        animation: slideUp 0.75s ease-out;
        transition: transform 0.25s ease, box-shadow 0.25s ease;
    }
    div[data-testid="stVerticalBlockBorderWrapper"]:hover {
        transform: translateY(-3px);
        box-shadow: 0 18px 40px rgba(79, 70, 229, 0.14) !important;
    }

    /* Crisp Dark Labels */
    label, div[data-testid="stWidgetLabel"] p {
        color: #1e293b !important;
        font-weight: 600 !important;
        font-size: 0.95rem !important;
    }

    /* Input Boxes */
    div[data-baseweb="input"] {
        background-color: #f8fafc !important;
        border: 1.5px solid #cbd5e1 !important;
        border-radius: 12px !important;
        transition: all 0.2s ease;
    }
    div[data-baseweb="input"]:focus-within {
        border-color: #6366f1 !important;
        box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.18) !important;
    }
    div[data-baseweb="input"] input {
        color: #0f172a !important;
        font-weight: 700 !important;
    }

    /* Colorful Gradient Predict Button */
    div.stButton > button {
        width: 100%;
        background: linear-gradient(120deg, #4f46e5, #ec4899) !important;
        color: #ffffff !important;
        font-weight: 700 !important;
        font-size: 1.05rem !important;
        padding: 0.75rem 1.5rem !important;
        border: none !important;
        border-radius: 14px !important;
        box-shadow: 0 10px 25px rgba(236, 72, 153, 0.3) !important;
        transition: all 0.3s ease !important;
    }
    div.stButton > button:hover {
        transform: translateY(-2px) scale(1.01);
        box-shadow: 0 14px 30px rgba(79, 70, 229, 0.4) !important;
    }

    /* Result Highlight Card */
    .result-banner {
        background: linear-gradient(135deg, #0ea5e9, #6366f1);
        border-radius: 18px;
        padding: 1.5rem;
        color: white;
        text-align: center;
        box-shadow: 0 12px 28px rgba(14, 165, 233, 0.28);
        animation: slideUp 0.5s ease-out;
    }
    .result-big {
        font-size: 2.7rem;
        font-weight: 800;
        margin: 0.2rem 0;
        color: #ffffff;
    }
    .sub-metric-row {
        display: flex;
        justify-content: space-around;
        margin-top: 1rem;
        padding-top: 0.9rem;
        border-top: 1px solid rgba(255,255,255,0.25);
        font-size: 0.92rem;
    }
</style>
""", unsafe_allow_html=True)

API_URL = "https://aurafit-weight-prediction-fastapi.onrender.com"

def check_api():
    try:
        res = requests.get(f"{API_URL}/", timeout=1.5)
        return res.status_code == 200
    except Exception:
        return False

api_online = check_api()
status_text = "🟢 FastAPI Connected" if api_online else "🔴 FastAPI Offline (Start Uvicorn)"

# 3. Top Gradient Hero Banner
st.markdown(f"""
<div class="banner">
    <div>
        <h1>✨ AuraFit AI — Weight Predictor</h1>
        <p>Smart Lifestyle & Nutrition Weight Change Analytics powered by FastAPI</p>
    </div>
    <div class="status-chip">{status_text}</div>
</div>
""", unsafe_allow_html=True)

# 4. Two Clean Side-by-Side Cards
left_col, right_col = st.columns([1.15, 1], gap="large")

with left_col:
    with st.container(border=True):
        st.markdown("### 🥗 Daily Lifestyle & Nutrition")
        st.caption("Adjust your daily intake and stress metrics below:")

        r1_c1, r1_c2 = st.columns(2)
        with r1_c1:
            initial_weight = st.number_input("⚖️ Initial Weight (kg)", 30.0, 250.0, 75.0, step=0.5)
        with r1_c2:
            stress = st.slider("🧠 Stress Level (1 - 10)", 1.0, 10.0, 5.0, 1.0)

        st.markdown("---")

        r2_c1, r2_c2 = st.columns(2)
        with r2_c1:
            calories = st.number_input("🔥 Calories Consumed (kcal)", 500.0, 6000.0, 2200.0, step=50.0)
            carbs = st.number_input("🌾 Carbohydrates (g)", 0.0, 800.0, 250.0, step=5.0)
        with r2_c2:
            protein = st.number_input("🥩 Protein (g)", 0.0, 500.0, 140.0, step=5.0)
            fat = st.number_input("🥑 Healthy Fats (g)", 0.0, 300.0, 70.0, step=5.0)

        st.markdown("<br>", unsafe_allow_html=True)
        predict_btn = st.button("✨ Predict Weight Change Now")

with right_col:
    with st.container(border=True):
        st.markdown("### 🎯 AI Prediction & Macro Breakdown")

        # Interactive Colorful Donut Chart for Macros
        fig = go.Figure(data=[go.Pie(
            labels=['Protein (g)', 'Carbs (g)', 'Fats (g)'],
            values=[max(protein, 1), max(carbs, 1), max(fat, 1)],
            hole=0.62,
            marker=dict(colors=['#6366f1', '#ec4899', '#10b981']),
            textinfo='label+percent',
            textfont=dict(size=12, color='#1e293b')
        )])
        fig.update_layout(
            showlegend=False,
            height=210,
            margin=dict(t=10, b=10, l=10, r=10),
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            annotations=[dict(text=f"{int(calories)}<br>kcal", x=0.5, y=0.5, font_size=16, showarrow=False, font_color="#1e293b")]
        )
        st.plotly_chart(fig, use_container_width=True, config={'displayModeBar': False})

        # Prediction Output Area
        if predict_btn:
            payload = {
                "Stress_Level": stress,
                "Calories_Consumed": calories,
                "Protein_g": protein,
                "Carbs_g": carbs,
                "Fat_g": fat
            }
            with st.spinner("Analyzing lifestyle metrics..."):
                time.sleep(0.25)
                try:
                    response = requests.post(f"{API_URL}/predict", json=payload)
                    if response.status_code == 200:
                        pred = response.json()["predicted_weight_change_kg"]
                        final_wt = initial_weight + pred

                        if pred > 0.05:
                            badge = "📈 Weight Gain Trend"
                        elif pred < -0.05:
                            badge = "📉 Weight Loss Trend"
                        else:
                            badge = "⚖️ Stable Weight Zone"

                        html_output = (
                            f'<div class="result-banner">'
                            f'<div style="font-size:0.85rem; text-transform:uppercase; letter-spacing:1.2px; opacity:0.9;">Predicted Daily Change</div>'
                            f'<div class="result-big">{pred:+.4f} kg</div>'
                            f'<div style="font-weight:600; font-size:0.95rem;">{badge}</div>'
                            f'<div class="sub-metric-row">'
                            f'<div>Start: <b>{initial_weight:.2f} kg</b></div>'
                            f'<div>Predicted: <b>{final_wt:.2f} kg</b></div>'
                            f'</div>'
                            f'</div>'
                        )
                        st.markdown(html_output, unsafe_allow_html=True)
                    else:
                        st.error(f"API Error: {response.status_code}")
                except requests.exceptions.ConnectionError:
                    st.error("⚠️ FastAPI is offline! Please run `uvicorn main:app --reload` in Terminal 1.")
        else:
            html_default = (
                f'<div class="result-banner">'
                f'<div style="font-size:0.85rem; text-transform:uppercase; letter-spacing:1.2px; opacity:0.9;">Ready for Prediction</div>'
                f'<div class="result-big">+0.0000 kg</div>'
                f'<div style="font-weight:500; font-size:0.92rem;">Click <b>Predict Weight Change Now</b> to run inference</div>'
            )
