"""
ml.py - loads the trained sentiment model once and exposes predict_sentiment().
"""

import os
import joblib

MODEL_PATH = os.path.join(os.path.dirname(__file__), "models", "sentiment_model.pkl")

if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError(
        "sentiment_model.pkl not found. Run `python train_model.py` first."
    )

_model = joblib.load(MODEL_PATH)

EMOJI = {"Positive": "😊", "Negative": "😞", "Neutral": "😐"}


def predict_sentiment(message: str):
    """Returns ('Positive' | 'Negative' | 'Neutral', confidence_percent, emoji)."""
    proba = _model.predict_proba([message])[0]
    classes = _model.classes_
    best_index = proba.argmax()
    label = classes[best_index].capitalize()
    confidence = round(proba[best_index] * 100, 1)
    return label, confidence, EMOJI.get(label, "")
