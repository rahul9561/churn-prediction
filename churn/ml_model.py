import joblib
import numpy as np
import os
from django.conf import settings

# Always use BASE_DIR from settings
BASE_DIR = settings.BASE_DIR

MODEL_PATH = os.path.join(BASE_DIR, "ml", "models", "churn_model.pkl")
SCALER_PATH = os.path.join(BASE_DIR, "ml", "models", "scaler.pkl")

model = joblib.load(MODEL_PATH)
scaler = joblib.load(SCALER_PATH)

def predict_churn(features: dict):
    values = np.array(list(features.values())).reshape(1, -1)
    values_scaled = scaler.transform(values)
    prediction = model.predict(values_scaled)[0]
    probability = model.predict_proba(values_scaled)[0][1]
    return {"churn": int(prediction), "probability": float(probability)}
