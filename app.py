import csv
import io
from flask import Flask, render_template, request, jsonify, Response

import db
import ml

app = Flask(__name__)
db.init_db()


@app.route("/")
def home():
    return render_template("index.html", stats=db.get_stats())


@app.route("/predict", methods=["POST"])
def predict():
    message = request.form.get("message", "").strip()

    if not message:
        return jsonify({"error": "Message cannot be empty."}), 400

    try:
        label, confidence, emoji = ml.predict_sentiment(message)
        db.save_message(message, label, confidence)
        return jsonify({
            "message": message,
            "label": label,
            "confidence": confidence,
            "emoji": emoji,
        })
    except Exception:
        app.logger.exception("Prediction failed")
        return jsonify({"error": "Something went wrong while analyzing the message."}), 500


@app.route("/history")
def history():
    search = request.args.get("q", "").strip()
    records = db.get_all_messages(search=search if search else None)
    stats = db.get_stats()
    return render_template("history.html", records=records, stats=stats, search=search)


@app.route("/history/delete/<int:message_id>", methods=["POST"])
def delete_entry(message_id):
    db.delete_message(message_id)
    return jsonify({"deleted": message_id})


@app.route("/history/export")
def export_csv():
    records = db.get_all_messages()
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["ID", "Message", "Result", "Confidence (%)", "Checked At"])
    for r in records:
        writer.writerow([r["id"], r["message"], r["result"], r["confidence"], r["created_at"]])

    return Response(
        output.getvalue(),
        mimetype="text/csv",
        headers={"Content-Disposition": "attachment; filename=sentiment_history.csv"},
    )


if __name__ == "__main__":
    app.run(debug=True)
