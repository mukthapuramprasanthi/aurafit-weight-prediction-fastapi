import streamlit as st
import pickle
import pandas as pd
import plotly.graph_objects as go

# 1. Page Configuration
st.set_page_config(
    page_title="MetaboTrack AI | Weight & Nutrition Dashboard",
    page_icon="⚖️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. Custom CSS (Fixed Label Colors, Dark Glassmorphism & Animations)
st.markdown("""
    <style>
    @import url('https://googleapis.com');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    .stApp {
        background: linear-gradient(135deg, #090d16 0%, #131c31 100%);
        color: #f8fafc;
    }

    /* Fix Input Labels Visibility (Bright White) */
    label, .stNumberInput label p, .stSlider label p {
        color: #f8fafc !important;
        font-weight: 600 !important;
        font-size: 0.95rem !important;
    }

    /* Sidebar Text Color Fix */
    section[data-testid="stSidebar"] {
        background-color: #0f172a;
        color: #f8fafc;
    }
    section[data-testid="stSidebar"] * {
        color: #f8fafc !important;
    }

    @keyframes fadeInUp {
        from { opacity: 0; transform: translateY(15px); }
        to { opacity: 1; transform: translateY(0); }
    }

    .header-box {
        background: rgba(255, 255, 255, 0.04);
        backdrop-filter: blur(12px);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 16px;
        padding: 24px;
        text-align: center;
        margin-bottom: 24px;
        animation: fadeInUp 0.5s ease-out;
    }

    .header-title {
        font-size: 2.2rem;
        font-weight: 700;
        background: linear-gradient(90deg, #38bdf8, #818cf8, #c084fc);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 6px;
    }

    .header-subtitle {
        color: #94a3b8;
        font-size: 0.95rem;
    }

    .metric-card {
        background: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 14px;
        padding: 18px;
        text-align: center;
        animation: fadeInUp 0.5s ease-out;
    }

    .metric-label {
        color: #94a3b8;
        font-size: 0.82rem;
        text-transform: uppercase;
        letter-spacing: 0.8px;
        margin-bottom: 6px;
    }

    .metric-value {
        font-size: 1.75rem;
        font-weight: 700;
        color: #f8fafc;
    }

    div.stButton > button {
        width: 100%;
        background: linear-gradient(90deg, #0284c7, #4f46e5);
        color: white !important;
        font-weight: 600;
        font-size: 1.05rem;
        padding: 0.7rem 1.2rem;
        border-radius: 12px;
        border: none;
        box-shadow: 0 4px 15px rgba(56, 189, 248, 0.25);
        transition: all 0.3s ease;
    }

    div.stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(56, 189, 248, 0.45);
    }
    </style>
""", unsafe_allow_html=True)

# 3. Cached Model & Scaler Loader
@st.cache_resource
def load_model_and_scaler():
    model = pickle.load(open("lin_model.pkl", "rb"))
    scaler = pickle.load(open("lin_scaler.pkl", "rb"))
    return model, scaler

try:
    model, scaler = load_model_and_scaler()
except FileNotFoundError:
    st.error("⚠️ Error: 'lin_model.pkl' or 'lin_scaler.pkl' not found.")
    st.stop()

# 4. Initialize Session State for Quick Presets
if "calories" not in st.session_state:
    st.session_state.calories = 2200.0
    st.session_state.protein = 130.0
    st.session_state.carbs = 250.0
    st.session_state.fat = 70.0
    st.session_state.stress = 5

# 5. Sidebar: Quick Presets
with st.sidebar:
    st.markdown("### ⚡ Quick Diet Presets")
    st.caption("Click any preset to auto-fill values:")

    if st.button("🥗 Weight Loss Diet"):
        st.session_state.calories = 1650.0
        st.session_state.protein = 150.0
        st.session_state.carbs = 140.0
        st.session_state.fat = 50.0
        st.session_state.stress = 3

    if st.button("⚖️ Maintenance Diet"):
        st.session_state.calories = 2200.0
        st.session_state.protein = 130.0
        st.session_state.carbs = 250.0
        st.session_state.fat = 70.0
        st.session_state.stress = 5

    if st.button("🍔 High-Calorie Bulk"):
        st.session_state.calories = 3100.0
        st.session_state.protein = 180.0
        st.session_state.carbs = 380.0
        st.session_state.fat = 95.0
        st.session_state.stress = 7

# 6. Main Header
st.markdown("""
    <div class="header-box">
        <div class="header-title">⚖️ MetaboTrack AI Dashboard</div>
        <div class="header-subtitle">Predictive Lifestyle & Nutritional Weight Change Analytics</div>
    </div>
""", unsafe_allow_html=True)

# 7. Two-Column Main Layout
left_col, right_col = st.columns([1.2, 1], gap="large")

with left_col:
    st.markdown("#### 📋 Daily Lifestyle & Nutrition Inputs")
    c1, c2 = st.columns(2)
    with c1:
        current_weight = st.number_input("🧍 Current Weight (kg)", 30.0, 250.0, 75.0, 0.5)
        calories = st.number_input("🔥 Calories Consumed (kcal)", 500.0, 6000.0, key="calories", step=50.0)
        protein = st.number_input("🥩 Protein (g)", 0.0, 500.0, key="protein", step=5.0)
    with c2:
        carbs = st.number_input("🍚 Carbs (g)", 0.0, 800.0, key="carbs", step=5.0)
        fat = st.number_input("🥑 Fats (g)", 0.0, 300.0, key="fat", step=2.0)
        stress = st.slider("🧠 Stress Level (1 - 10)", 1, 10, key="stress")

    predict_clicked = st.button("✨ Forecast Weight Change")

with right_col:
    st.markdown("#### 📊 Caloric Macro Breakdown")
    p_cal = protein * 4
    c_cal = carbs * 4
    f_cal = fat * 9
    total_macro_cal = p_cal + c_cal + f_cal

    fig = go.Figure(data=[go.Pie(
        labels=['Protein', 'Carbs', 'Fats'],
        values=[p_cal, c_cal, f_cal],
        hole=0.58,
        marker=dict(colors=['#38bdf8', '#818cf8', '#f472b6']),
        textinfo='percent+label',
        hoverinfo='label+value'
    )])
    fig.update_layout(
        showlegend=False,
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        margin=dict(t=10, b=10, l=10, r=10),
        height=260,
        font=dict(color='#f8fafc', size=12),
        annotations=[dict(text=f"{int(total_macro_cal)}<br>kcal", x=0.5, y=0.5, font_size=16, showarrow=False, font_color="#e2e8f0")]
    )
    st.plotly_chart(fig, use_container_width=True)

# 8. Prediction Execution & Results Dashboard
if predict_clicked:
    input_df = pd.DataFrame([{
        "Stress_Level": float(stress),
        "Calories_Consumed": float(calories),
        "Protein_g": float(protein),
        "Carbs_g": float(carbs),
        "Fat_g": float(fat)
    }])

    input_scaled = scaler.transform(input_df)
    prediction = float(model.predict(input_scaled)[0])

    st.markdown("---")
    st.markdown("### 🎯 Weight Projection & AI Insights")

    weight_7d = current_weight + (prediction * 7)
    weight_30d = current_weight + (prediction * 30)
    accent = "#fbbf24" if prediction > 0.05 else ("#34d399" if prediction < -0.05 else "#38bdf8")

    m1, m2, m3 = st.columns(3)
    with m1:
        st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">Daily Weight Change</div>
                <div class="metric-value" style="color: {accent};">{prediction:+.4f} kg</div>
            </div>
        """, unsafe_allow_html=True)
    with m2:
        st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">7-Day Projected Weight</div>
                <div class="metric-value">{weight_7d:.2f} kg</div>
            </div>
        """, unsafe_allow_html=True)
    with m3:
        st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">30-Day Projected Weight</div>
                <div class="metric-value">{weight_30d:.2f} kg</div>
            </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    if stress >= 8:
        st.warning("⚠️ **High Stress Alert:** Elevated stress increases cortisol levels, which can slow metabolism and promote water/fat retention.")
    if protein < (current_weight * 1.2):
        st.info(f"🥩 **Protein Tip:** For {current_weight} kg body weight, aiming for ~{int(current_weight * 1.4)}g protein daily helps preserve lean muscle.")
    if abs(calories - total_macro_cal) > 250:
        st.info(f"📊 **Macro Sync Note:** Your entered macros equal ~{int(total_macro_cal)} kcal, whereas total calories entered is {int(calories)} kcal.")
    if stress < 8 and protein >= (current_weight * 1.2) and abs(calories - total_macro_cal) <= 250:
        st.success("✅ **Balanced Profile:** Your stress levels and macro distribution are well aligned for steady metabolic tracking.")

