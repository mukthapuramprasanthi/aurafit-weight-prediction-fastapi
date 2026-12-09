# aurafit-weight-prediction-fastapi
End-to-end Machine Learning web app predicting daily weight change from lifestyle &amp; nutrition metrics using Linear Regression, FastAPI REST API, and Streamlit.
⚡ AuraFit AI — Lifestyle Weight Change Predictor

An end-to-end Machine Learning web application that predicts daily body weight change (kg) based on daily nutritional intake and stress metrics. Built using Linear Regression, deployed as a decoupled FastAPI RESTful microservice on Render, and connected to an interactive Streamlit dashboard.

🌐 Live Deployment Links

• 🚀 Live Web Application (Streamlit UI): Open AuraFit AI Dashboard
• ⚙️ Live REST API & Swagger Docs (FastAPI on Render): Test Live API Endpoint
• 🔌 API Health Check: https://aurafit-weight-prediction-fastapi.onrender.com/
Note: The FastAPI backend is hosted on Render's free tier. If the service has been idle, the first request may take ~40–50 seconds to wake up the server.

🏗️ System Architecture

Show Code
Download diagram SVG

📊 Machine Learning Workflow & Performance

• Dataset: 55,000+ daily lifestyle and nutrition records.
• Data Preprocessing:
	• Imputed missing values using median (numerical) and mode (categorical).
	• Handled outliers using the Interquartile Range (IQR) clipping method.
	• Normalized input features using StandardScaler.
• Selected Features (5): Stress_Level, Calories_Consumed, Protein_g, Carbs_g, Fat_g.
• Model & Validation:
	• Algorithm: Linear Regression (scikit-learn)
	• Testing R² Score: 0.859
	• 10-Fold Cross-Validation Mean R²: 0.855
	• RMSE: 0.040 kg

🛠️ Tech Stack

• Machine Learning & Data: Python, Pandas, NumPy, Scikit-learn, Pickle
• Backend API: FastAPI, Uvicorn, Pydantic
• Frontend & Visualization: Streamlit, Plotly, Requests
• Cloud Hosting: Render (Backend), Streamlit Community Cloud (Frontend), GitHub

📂 Repository Structure

Show Code
Download diagram SVG

💻 Run Locally

1. Clone the repository:bash
git clone https://github.com/mukthapuramprasanthi/aurafit-weight-prediction-fastapi.git
cd aurafit-weight-prediction-fastapi
Use code with caution.
2. Install dependencies:bash
pip install -r requirements.txt
Use code with caution.
3. Start the FastAPI backend (Terminal 1):bash
uvicorn main:app --reload
Use code with caution.
API Docs available at: http://127.0.0.1:8000/docs
4. Start the Streamlit frontend (Terminal 2):bash
streamlit run frontend.py
Use code with caution.
