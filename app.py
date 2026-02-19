import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from statsmodels.tsa.holtwinters import ExponentialSmoothing

st.set_page_config(page_title="Library Energy Forecast")

st.title("📚 Library Energy Usage During Exams")

# Load CSV files
energy_df = pd.read_csv("energy_usage.csv")
exam_df = pd.read_csv("exam_calendar.csv")

# Generate dates
start_date = "2024-01-01"
energy_df["date"] = pd.date_range(start=start_date, periods=len(energy_df))
exam_df["date"] = pd.date_range(start=start_date, periods=len(exam_df))

# Merge datasets
df = pd.merge(energy_df, exam_df, on="date", how="left")
df["exam_weight"].fillna(1.0, inplace=True)

df["adjusted_energy"] = df["energy_kWh"] * df["exam_weight"]

st.subheader("📊 Data Preview")
st.dataframe(df)

# Forecast
model = ExponentialSmoothing(
    df["adjusted_energy"],
    trend="add",
    seasonal="add",
    seasonal_periods=3
)

fit = model.fit()
forecast = fit.forecast(3)

predicted_load = forecast.mean()
capacity = 5000
usage_percent = (predicted_load / capacity) * 100

# Gauge
fig = go.Figure(go.Indicator(
    mode="gauge+number",
    value=usage_percent,
    title={"text": "Predicted Energy Usage (%)"},
    gauge={
        "axis": {"range": [0, 100]},
        "steps": [
            {"range": [0, 60], "color": "lightgreen"},
            {"range": [60, 85], "color": "orange"},
            {"range": [85, 100], "color": "red"}
        ],
    }
))

st.plotly_chart(fig)

if usage_percent > 85:
    st.warning("⚠️ High energy demand expected!")
