from fastapi import FastAPI
from pydantic import BaseModel
import pickle
import numpy as np

# 1. Initialize FastAPI app
app = FastAPI(title="Lifestyle Weight Change Prediction API")

# 2. Load your saved model and scaler
with open("lin_model.pkl", "rb") as f:
    model = pickle.load(f)

with open("lin_scaler.pkl", "rb") as f:
    scaler = pickle.load(f)

# 3. Define input format (exact 5 features used in training)
class LifestyleInput(BaseModel):
    Stress_Level: float
    Calories_Consumed: float
    Protein_g: float
    Carbs_g: float
    Fat_g: float

# 4. Home route (GET request)
@app.get("/")
def home():
    return {"message": "Weight Change Prediction API is running!"}

# 5. Prediction route (POST request)
@app.post("/predict")
def predict_weight_change(data: LifestyleInput):
    # Convert input into a 2D numpy array in the exact column order
    features = np.array([[
        data.Stress_Level,
        data.Calories_Consumed,
        data.Protein_g,
        data.Carbs_g,
        data.Fat_g
    ]])
    
    # Scale the features using your saved StandardScaler
    scaled_features = scaler.transform(features)
    
    # Make prediction
    prediction = model.predict(scaled_features)
    
    return {
        "predicted_weight_change_kg": round(float(prediction[0]), 4)
    }
