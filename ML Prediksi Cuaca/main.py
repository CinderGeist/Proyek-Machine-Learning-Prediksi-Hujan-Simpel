from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import joblib
import numpy as np

app = FastAPI(title="API Prediksi Hujan")

# Boleh diakses dari browser
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load model
model = joblib.load("model_hujan.pkl")
imputer = joblib.load("imputer.pkl")

@app.get("/")
def root():
    return {"message": "API Prediksi Hujan Aktif"}

@app.post("/predict")
def predict(
    temp: float,
    dew: float,
    humidity: float,
    visibility: float,
    wind: float,
):
    data = np.array([[temp, dew, humidity, visibility, wind]])
    data = imputer.transform(data)

    proba = model.predict_proba(data)[0]
    rain_prob = proba[1] * 100

    return {
        "kemungkinan_hujan": round(rain_prob, 2),
        "prediksi": "Hujan" if rain_prob >= 50 else "Tidak Hujan"
    }
