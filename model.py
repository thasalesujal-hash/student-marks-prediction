"""
Student Marks Prediction Model
Trains a Linear Regression model on student performance data.
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error
import joblib
import os
import json

# Base directory (same folder as this script)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

FEATURE_NAMES = [
    "Hours_Studied",
    "Attendance",
    "Previous_Scores",
    "Sleep_Hours",
    "Practice_Papers"
]

def train_model():
    """Train the prediction model and save it."""
    # Load dataset
    data_path = os.path.join(BASE_DIR, "student_data.csv")
    if not os.path.exists(data_path):
        print("[ERROR] Dataset not found! Run generate_dataset.py first.")
        return None

    df = pd.read_csv(data_path)
    print(f"[INFO] Loaded dataset with {len(df)} records")

    # Split features and target
    X = df[FEATURE_NAMES]
    y = df["Performance_Index"]

    # Train-test split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    print(f"   Train set: {len(X_train)} | Test set: {len(X_test)}")

    # Scale features
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    # Train model
    model = LinearRegression()
    model.fit(X_train_scaled, y_train)
    print("[OK] Model trained successfully!")

    # Evaluate
    y_pred = model.predict(X_test_scaled)
    r2 = r2_score(y_test, y_pred)
    mae = mean_absolute_error(y_test, y_pred)
    rmse = np.sqrt(mean_squared_error(y_test, y_pred))

    print(f"\n[EVAL] Model Evaluation:")
    print(f"   R2 Score:            {r2:.4f}")
    print(f"   Mean Absolute Error: {mae:.4f}")
    print(f"   Root Mean Sq Error:  {rmse:.4f}")

    # Feature importance (coefficients)
    importance = dict(zip(FEATURE_NAMES, model.coef_.tolist()))
    print(f"\n[FEAT] Feature Coefficients:")
    for feat, coef in sorted(importance.items(), key=lambda x: abs(x[1]), reverse=True):
        print(f"   {feat}: {coef:.4f}")

    # Save model, scaler, and metrics
    model_path = os.path.join(BASE_DIR, "trained_model.pkl")
    scaler_path = os.path.join(BASE_DIR, "scaler.pkl")
    metrics_path = os.path.join(BASE_DIR, "model_metrics.json")

    joblib.dump(model, model_path)
    joblib.dump(scaler, scaler_path)

    metrics = {
        "r2_score": round(r2, 4),
        "mae": round(mae, 4),
        "rmse": round(rmse, 4),
        "feature_importance": {k: round(v, 4) for k, v in importance.items()},
        "train_size": len(X_train),
        "test_size": len(X_test)
    }
    with open(metrics_path, "w") as f:
        json.dump(metrics, f, indent=2)

    print(f"\n[SAVE] Model saved to: {model_path}")
    print(f"[SAVE] Scaler saved to: {scaler_path}")
    print(f"[SAVE] Metrics saved to: {metrics_path}")

    return model, scaler, metrics


def load_model():
    """Load the trained model and scaler."""
    model_path = os.path.join(BASE_DIR, "trained_model.pkl")
    scaler_path = os.path.join(BASE_DIR, "scaler.pkl")
    metrics_path = os.path.join(BASE_DIR, "model_metrics.json")

    if not os.path.exists(model_path) or not os.path.exists(scaler_path):
        print("[WARN] Model not found. Training a new one...")
        return train_model()

    model = joblib.load(model_path)
    scaler = joblib.load(scaler_path)

    metrics = {}
    if os.path.exists(metrics_path):
        with open(metrics_path, "r") as f:
            metrics = json.load(f)

    return model, scaler, metrics


def predict_marks(hours_studied, attendance, previous_scores, sleep_hours, practice_papers):
    """Predict student marks given input features."""
    model, scaler, metrics = load_model()

    # Prepare input
    input_data = np.array([[
        hours_studied, attendance, previous_scores, sleep_hours, practice_papers
    ]])

    # Scale and predict
    input_scaled = scaler.transform(input_data)
    prediction = model.predict(input_scaled)[0]

    # Clip to valid range
    prediction = max(0, min(100, round(prediction, 1)))

    return prediction, metrics


if __name__ == "__main__":
    train_model()
