"""
train_model.py
---------------
Trains the sentiment classifier (TF-IDF + Logistic Regression) from
data/sentiment_dataset.csv and saves it to models/sentiment_model.pkl

Run once, or whenever you edit the dataset:
    python train_model.py
"""

import os
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
import joblib

DATA_PATH = os.path.join(os.path.dirname(__file__), "data", "sentiment_dataset.csv")
MODEL_PATH = os.path.join(os.path.dirname(__file__), "models", "sentiment_model.pkl")

os.makedirs(os.path.dirname(MODEL_PATH), exist_ok=True)

df = pd.read_csv(DATA_PATH)

X_train, X_test, y_train, y_test = train_test_split(
    df["message"], df["label"], test_size=0.2, random_state=42, stratify=df["label"]
)

pipeline = Pipeline([
    ("tfidf", TfidfVectorizer(stop_words="english", ngram_range=(1, 2))),
    ("clf", LogisticRegression(max_iter=1000)),
])

pipeline.fit(X_train, y_train)
preds = pipeline.predict(X_test)

print(f"\nTest accuracy: {accuracy_score(y_test, preds):.2%}")
print(classification_report(y_test, preds, zero_division=0))

# Refit on the full dataset before saving
pipeline.fit(df["message"], df["label"])
joblib.dump(pipeline, MODEL_PATH)
print(f"Model saved to {MODEL_PATH}")
