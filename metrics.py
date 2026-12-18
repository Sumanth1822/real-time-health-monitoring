def calculate_summary(df):
    return {
        "readings": len(df),
        "patients": df["patient_id"].nunique(),
        "flagged": int(df["is_anomaly"].sum()),
        "avg_hr": float(df["heart_rate"].mean()),
    }
