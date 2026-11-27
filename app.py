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

st.markdown("""
<style>

/* Main Background */
.stApp {
    background: linear-gradient(135deg, #071629, #102B46);
    color: #EAF7FF;
}

/* Main Content */
.block-container {
    padding-top: 2rem;
}

/* Headings */
h1, h2, h3 {
    color: #35E0D0 !important;
    font-weight: 700;
}

/* Paragraphs */
p, label {
    color: #D6EAF5 !important;
}

/* Metric Cards */
[data-testid="stMetric"] {
    background: linear-gradient(135deg, #123653, #164B62);
    padding: 22px;
    border-radius: 15px;
    border: 1px solid #20CFC2;
    box-shadow: 0 4px 15px rgba(0,0,0,0.3);
}

/* Metric Values */
[data-testid="stMetricValue"] {
    color: #35E0D0 !important;
    font-weight: bold;
}

/* Progress Bar */
.stProgress > div > div > div {
    background-color: #20DCCB;
}

/* Info Boxes */
.stAlert {
    background-color: #123653;
    border-radius: 12px;
}

/* Buttons */
.stButton > button {
    background: #13B8AE;
    color: white;
    border-radius: 10px;
    border: none;
    font-weight: bold;
}

.stButton > button:hover {
    background: #087F83;
    color: white;
}

/* Divider */
hr {
    border-color: #20CFC2;
}

</style>
""", unsafe_allow_html=True)
