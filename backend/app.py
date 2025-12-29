from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

import numpy as np
import pickle
import re

from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.sequence import pad_sequences

# =========================
# App initialization
# =========================
app = FastAPI()

# --- CORS (WAJIB untuk frontend browser) ---
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],        # development only
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# =========================
# Load model & tools
# =========================
model = load_model("model/mbti_lstm_model.h5")

with open("model/tokenizer.pkl", "rb") as f:
    tokenizer = pickle.load(f)

with open("model/label_encoder.pkl", "rb") as f:
    label_encoder = pickle.load(f)

MAX_LEN = 200

# =========================
# Utilities
# =========================
def clean_text(text: str) -> str:
    text = text.lower()
    text = re.sub(r'https?://\S+|www\.\S+', '', text)
    text = re.sub(r'[^a-z\s]', '', text)
    return text

# =========================
# Request schema
# =========================
class TextInput(BaseModel):
    text: str

# =========================
# Routes
# =========================
@app.get("/")
def root():
    return {"status": "MBTI Predictor API is running"}

@app.post("/predict")
def predict_mbti(input: TextInput):
    cleaned = clean_text(input.text)

    seq = tokenizer.texts_to_sequences([cleaned])
    padded = pad_sequences(seq, maxlen=MAX_LEN)

    preds = model.predict(padded)[0]

    # Top-3 predictions
    top_indices = preds.argsort()[-3:][::-1]

    results = []
    for idx in top_indices:
        results.append({
            "label": label_encoder.inverse_transform([idx])[0],
            "prob": round(float(preds[idx]), 3)
        })

    return {
        "predictions": results
    }
