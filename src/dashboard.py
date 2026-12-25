import streamlit as st
import pandas as pd
from db import get_engine
import plotly.graph_objects as go


def load_data():
    engine = get_engine()
    result = pd.read_sql("SELECT * FROM air_quality ORDER BY time", engine)
    return result

def get_aqi_category(aqi):
    if aqi <= 50:
        return "Good"
    elif aqi <= 100:
        return "Moderate"
    elif aqi <= 150:
        return "Unhealthy for Sensitive Groups"
    elif aqi <= 200:
        return "Unhealthy"
    elif aqi <= 300:
        return "Very Unhealthy"
    else:
        return "Hazardous"

st.title("Delhi Air Quality Tracker")
now = pd.Timestamp.now()
df = load_data()

past = df[df["time"] <= now]
past = past.dropna(subset=["us_aqi"])

history = df[df["time"] <= now ]
forecast = df[df["time"] > now]
fig = go.Figure()
fig.add_trace(go.Scatter(x=history["time"], y=history["pm2_5"], mode="lines", name="Earlier"))
fig.add_trace(go.Scatter(x=forecast["time"], y=forecast["pm2_5"], mode="lines", name="Forecast", line=dict(dash="dash")))
fig.update_layout(title="PM2.5 trend", xaxis_title="Time", yaxis_title="PM2.5 (µg/m³)")

if past.empty:
    st.warning("No readings available yet.")
else:
    latest = past.iloc[-1]
    aqi = int(latest["us_aqi"])
    st.metric("Current US AQI", aqi)
    st.subheader(get_aqi_category(aqi))
    st.caption(f"Reading for {latest['time']:%d %b %Y, %I:%M %p}")

st.plotly_chart(fig, use_container_width=True)
st.write(f"{len(df)} rows loaded")
st.dataframe(df)