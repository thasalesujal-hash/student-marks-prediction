"""
Student Marks Prediction System — Flask Web Application
"""

from flask import Flask, render_template, request, jsonify
from model import predict_marks, load_model
import os
import json

app = Flask(__name__)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    try:
        hours_studied = float(request.form.get("hours_studied", 0))
        attendance = float(request.form.get("attendance", 0))
        previous_scores = float(request.form.get("previous_scores", 0))
        sleep_hours = float(request.form.get("sleep_hours", 0))
        practice_papers = int(request.form.get("practice_papers", 0))

        predicted_marks, metrics = predict_marks(
            hours_studied, attendance, previous_scores, sleep_hours, practice_papers
        )

        if predicted_marks >= 90:
            grade, feedback, color = "A+", "Outstanding!", "#00e676"
        elif predicted_marks >= 80:
            grade, feedback, color = "A", "Great performance!", "#69f0ae"
        elif predicted_marks >= 70:
            grade, feedback, color = "B+", "Good job! Keep pushing!", "#ffeb3b"
        elif predicted_marks >= 60:
            grade, feedback, color = "B", "Decent. Focus on weak areas.", "#ffc107"
        elif predicted_marks >= 50:
            grade, feedback, color = "C", "More study hours needed.", "#ff9800"
        elif predicted_marks >= 40:
            grade, feedback, color = "D", "Below average. Get extra help.", "#ff5722"
        else:
            grade, feedback, color = "F", "Critical! Improve study habits.", "#f44336"

        input_data = {
            "Hours Studied": f"{hours_studied} hrs/day",
            "Attendance": f"{attendance}%",
            "Previous Scores": f"{previous_scores}/100",
            "Sleep Hours": f"{sleep_hours} hrs/night",
            "Practice Papers": f"{practice_papers} papers"
        }

        return render_template("result.html",
            prediction=predicted_marks, grade=grade,
            feedback=feedback, color=color,
            input_data=input_data, metrics=metrics)
    except Exception as e:
        return render_template("index.html", error=str(e))


@app.route("/api/model-info")
def model_info():
    metrics_path = os.path.join(BASE_DIR, "model_metrics.json")
    if os.path.exists(metrics_path):
        with open(metrics_path, "r") as f:
            return jsonify(json.load(f))
    return jsonify({"error": "Model not trained yet"})


if __name__ == "__main__":
    if not os.path.exists(os.path.join(BASE_DIR, "trained_model.pkl")):
        print("Training model first...")
        from model import train_model
        train_model()
    print("\n[START] Starting server at http://127.0.0.1:5000\n")
    app.run(debug=True, host="127.0.0.1", port=5000)
