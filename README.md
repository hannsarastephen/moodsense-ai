# 💬 AI Sentiment Analyzer (MoodSense AI)

A standalone Flask app that analyzes the sentiment of a message (Positive /
Negative / Neutral) using a trained TF-IDF + Logistic Regression classifier,
with a full history dashboard.

## Features

- Real 3-class ML model (TF-IDF + Logistic Regression)
- Emoji + confidence bar shown for each result (😊 😞 😐)
- Live character counter + clear button
- Dark mode toggle (persisted across visits)
- History page with:
  - Stats cards (total analyzed, positive/negative/neutral counts)
  - Positive/Negative/Neutral pie chart
  - Search/filter by message text
  - Delete individual entries
  - Export full history as CSV

## Setup

```bash
pip install -r requirements.txt
python train_model.py   # trains and saves models/sentiment_model.pkl
python app.py
```

Open `http://127.0.0.1:5000`.

## Project Structure

```
SentimentAnalyzer/
├── app.py                    # Flask routes
├── db.py                     # SQLite helpers + stats queries
├── ml.py                     # Loads model, exposes predict_sentiment()
├── train_model.py            # Trains and saves the model
├── data/sentiment_dataset.csv
├── models/sentiment_model.pkl  # Trained model (generated)
├── templates/
├── static/
└── requirements.txt
```

## Note on accuracy

The bundled dataset (`data/sentiment_dataset.csv`) is small (~75 rows) so
the project is self-contained and trains instantly. For stronger real-world
accuracy on a wider range of phrasing, replace it with a larger labeled
dataset in the same `label,message` CSV format and rerun `train_model.py`.
