from pathlib import Path
import pandas as pd
from sklearn.ensemble import IsolationForest

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "sample_health_readings.csv"
REQUIRED = ["patient_id", "timestamp", "heart_rate", "spo2", "temperature",
            "systolic_bp", "diastolic_bp"]

def load_data():
    return pd.read_csv(DATA_PATH)

def prepare_data(df):
    missing = [col for col in REQUIRED if col not in df.columns]
    if missing:
        raise ValueError("CSV is missing required columns: " + ", ".join(missing))
    result = df[REQUIRED].copy()
    result["timestamp"] = pd.to_datetime(result["timestamp"], errors="coerce")
    for col in REQUIRED[2:]:
        result[col] = pd.to_numeric(result[col], errors="coerce")
    result = result.dropna(subset=REQUIRED).drop_duplicates()
    if result.empty:
        raise ValueError("No valid readings found after cleaning.")
    result["patient_id"] = result["patient_id"].astype(str)
    return result.sort_values("timestamp")

def detect_anomalies(df):
    result = df.copy()
    features = ["heart_rate", "spo2", "temperature", "systolic_bp", "diastolic_bp"]
    # A small dataset is handled with transparent illustrative threshold rules.
    if len(result) >= 20:
        model = IsolationForest(contamination=0.08, random_state=42)
        result["is_anomaly"] = model.fit_predict(result[features]) == -1
    else:
        result["is_anomaly"] = (
            (result["heart_rate"] < 50) | (result["heart_rate"] > 110) |
            (result["spo2"] < 94) | (result["temperature"] >= 38.0) |
            (result["systolic_bp"] >= 140) | (result["diastolic_bp"] >= 90)
        )
    reasons = []
    for row in result.itertuples():
        why = []
        if row.heart_rate < 50 or row.heart_rate > 110: why.append("Heart rate outside demo range")
        if row.spo2 < 94: why.append("Low SpO₂ in demo rule")
        if row.temperature >= 38.0: why.append("Elevated temperature in demo rule")
        if row.systolic_bp >= 140 or row.diastolic_bp >= 90: why.append("Blood pressure elevated in demo rule")
        if row.is_anomaly and not why: why.append("Unusual multivariable pattern (Isolation Forest)")
        reasons.append("; ".join(why))
    result["anomaly_reason"] = reasons
    return result

def save_readings(new_rows):
    existing = load_data()
    combined = pd.concat([existing, new_rows], ignore_index=True)
    combined.to_csv(DATA_PATH, index=False)
