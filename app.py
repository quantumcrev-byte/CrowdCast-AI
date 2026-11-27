import streamlit as st
import pandas as pd

from prediction import predict_crowd
from alerts import check_alert

st.set_page_config(
    page_title="CrowdCast AI",
    page_icon="👥",
    layout="wide"
)

st.title("👥 CrowdCast AI")
st.subheader("AI-Powered Smart Crowd Intelligence")
st.write("Predict • Prevent • Protect")

# Sample zone data
crowd = {
    "Gate A": 45,
    "Gate B": 88,
    "Food Court": 68,
    "Exit C": 30
}

st.header("Live Crowd Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Total Zone Density", "231")
col2.metric("Busiest Zone", "Gate B")
col3.metric("Critical Zones", "1")

st.divider()

st.header("Zone-wise Crowd Monitoring")

for zone, density in crowd.items():

    st.write(f"### {zone}")
    st.progress(density / 100)

    st.write(f"Density: {density}%")

    alert = check_alert(density)

    if alert["status"] == "CRITICAL":
        st.error(alert["message"])

    elif alert["status"] == "WATCH":
        st.warning(alert["message"])

    else:
        st.success(alert["message"])

st.divider()

st.header("AI Crowd Prediction")

history = [40, 45, 55, 65, 75]

prediction, status = predict_crowd(history)

st.metric(
    "Predicted Next Density",
    f"{prediction}%"
)

st.write("Prediction Status:", status)

st.info(
    "Demo uses sample data. Camera-based "
    "measurements will be connected separately."
)

st.divider()

st.header("About CrowdCast AI")

st.write(
    "CrowdCast AI helps event organizers "
    "monitor crowd density, predict crowd "
    "trends and receive early warnings."
)
