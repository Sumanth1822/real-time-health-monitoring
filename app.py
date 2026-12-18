import streamlit as st
import pandas as pd
from src.pipeline import load_data, prepare_data, detect_anomalies, save_readings
from src.metrics import calculate_summary

st.set_page_config(page_title="HealthPulse | Monitoring", page_icon="🩺", layout="wide")

st.title("🩺 HealthPulse")
st.caption("Real-Time Health Monitoring & Predictive Analytics — educational prototype using synthetic data")

with st.sidebar:
    st.header("Controls")
    uploaded = st.file_uploader("Upload patient readings (CSV)", type=["csv"])
    st.info("Demo data contains synthetic records only. Do not upload identifiable patient information.")
    if st.button("Add simulated latest readings", use_container_width=True):
        current = load_data()
        latest_time = pd.to_datetime(current["timestamp"]).max()
        new_rows = pd.DataFrame([{
            "patient_id": f"P{n:03d}",
            "timestamp": (latest_time + pd.Timedelta(minutes=5)).isoformat(),
            "heart_rate": int(v[0]),
            "spo2": int(v[1]),
            "temperature": float(v[2]),
            "systolic_bp": int(v[3]),
            "diastolic_bp": int(v[4]),
        } for n, v in enumerate([(112, 92, 38.1, 148, 94), (76, 98, 36.8, 119, 78)], start=1)])
        save_readings(new_rows)
        st.success("Two synthetic readings added. Refreshing the dashboard...")
        st.rerun()

try:
    raw = pd.read_csv(uploaded) if uploaded is not None else load_data()
    df = prepare_data(raw)
    df = detect_anomalies(df)
except Exception as exc:
    st.error(f"Could not load the data: {exc}")
    st.stop()

summary = calculate_summary(df)
c1, c2, c3, c4 = st.columns(4)
c1.metric("Readings", f"{summary['readings']:,}")
c2.metric("Patients", f"{summary['patients']:,}")
c3.metric("Flagged readings", f"{summary['flagged']:,}")
c4.metric("Average heart rate", f"{summary['avg_hr']:.1f} bpm")

st.divider()
left, right = st.columns([1.4, 1])
with left:
    st.subheader("Vital signs over time")
    patient_options = ["All patients"] + sorted(df["patient_id"].astype(str).unique().tolist())
    selected = st.selectbox("Filter by patient", patient_options)
    view = df if selected == "All patients" else df[df["patient_id"].astype(str) == selected]
    chart_df = view.set_index("timestamp")[["heart_rate", "spo2", "temperature"]].sort_index()
    st.line_chart(chart_df, height=300)
with right:
    st.subheader("Readings by patient")
    patient_counts = df.groupby("patient_id").size().rename("readings")
    st.bar_chart(patient_counts)
    st.caption("Charts show uploaded or synthetic sample readings.")

st.subheader("Potentially unusual readings")
alerts = df[df["is_anomaly"]].sort_values("timestamp", ascending=False)
if alerts.empty:
    st.success("No unusual readings were flagged in the current dataset.")
else:
    st.warning(f"{len(alerts)} reading(s) were flagged for review.")
    st.dataframe(alerts[["patient_id", "timestamp", "heart_rate", "spo2", "temperature",
                         "systolic_bp", "diastolic_bp", "anomaly_reason"]],
                 use_container_width=True, hide_index=True)

with st.expander("View all processed readings"):
    st.dataframe(df.sort_values("timestamp", ascending=False), use_container_width=True, hide_index=True)

st.download_button(
    "Download processed readings",
    data=df.to_csv(index=False).encode("utf-8"),
    file_name="processed_health_readings.csv",
    mime="text/csv",
)
st.caption("Important: This prototype is not a medical device and does not diagnose, predict, or recommend treatment. Flags are illustrative and require clinical review.")
