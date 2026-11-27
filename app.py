import streamlit as st
import pandas as pd

from prediction import predict_crowd
from alerts import check_alert

st.set_page_config(
    page_title="CrowdCast AI",
    page_icon="👥",
    layout="wide"
)

# ---------- DESIGN ----------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #071629, #102B46, #063B42);
    color: #EAF7FF;
}

.block-container {
    padding-top: 2rem;
}

[data-testid="stSidebar"] {
    background: #101C30;
    border-right: 1px solid #20CFC2;
}

h1, h2, h3 {
    color: #35E0D0 !important;
}

p, label {
    color: #D6EAF5 !important;
}

[data-testid="stMetric"] {
    background: linear-gradient(135deg, #123653, #164B62);
    padding: 20px;
    border-radius: 15px;
    border: 1px solid #20CFC2;
}

[data-testid="stMetricValue"] {
    color: #35E0D0 !important;
    font-weight: bold;
}

.stButton > button {
    background: #13B8AE;
    color: white;
    border-radius: 10px;
    border: none;
}

.stProgress > div > div > div {
    background-color: #20DCCB;
}

hr {
    border-color: #20CFC2;
}
</style>
""", unsafe_allow_html=True)


# ---------- DATA ----------
crowd = {
    "Gate A": 45,
    "Gate B": 88,
    "Food Court": 68,
    "Exit C": 30
}

history = [40, 45, 55, 65, 75]

prediction, status = predict_crowd(history)

alerts = {
    zone: check_alert(density)
    for zone, density in crowd.items()
}

total = sum(crowd.values())
average = total / len(crowd)
busiest = max(crowd, key=crowd.get)

critical = sum(
    1 for alert in alerts.values()
    if alert["status"] == "CRITICAL"
)


# ---------- SIDEBAR ----------
st.sidebar.title("👥 CrowdCast AI")
st.sidebar.caption("SMART CROWD INTELLIGENCE")
st.sidebar.divider()

page = st.sidebar.radio(
    "MAIN MENU",
    [
        "Dashboard",
        "Zone Monitoring",
        "Analytics",
        "AI Prediction",
        "Alerts",
        "About"
    ]
)

st.sidebar.divider()
st.sidebar.success("System Online")
st.sidebar.caption("Predict • Prevent • Protect")


# ---------- HEADER ----------
st.title("👥 CrowdCast AI")
st.subheader("AI-Powered Smart Crowd Intelligence")
st.caption("SMART CROWD MANAGEMENT SYSTEM")

st.divider()


# ---------- DASHBOARD ----------
if page == "Dashboard":

    st.header("📊 Overview Dashboard")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total Zone Density", total)
    c2.metric("Busiest Zone", busiest)
    c3.metric("Critical Zones", critical)
    c4.metric("Average Density", f"{average:.1f}%")

    st.divider()

    left, right = st.columns(2)

    with left:
        st.subheader("📈 Crowd Density Trend")

        df = pd.DataFrame({
            "Density": history
        })

        st.line_chart(df)

    with right:
        st.subheader("📊 Zone-wise Analytics")

        zone_df = pd.DataFrame({
            "Zone": list(crowd.keys()),
            "Density": list(crowd.values())
        })

        st.bar_chart(
            zone_df.set_index("Zone")
        )

    st.divider()

    st.header("📍 Live Zone Monitoring")

    col1, col2 = st.columns(2)

    for i, (zone, density) in enumerate(crowd.items()):

        with [col1, col2][i % 2]:

            st.subheader(zone)
            st.metric("Crowd Density", f"{density}%")
            st.progress(density / 100)

            alert = alerts[zone]

            if alert["status"] == "CRITICAL":
                st.error(alert["message"])

            elif alert["status"] == "WATCH":
                st.warning(alert["message"])

            else:
                st.success(alert["message"])


# ---------- ZONE MONITORING ----------
elif page == "Zone Monitoring":

    st.header("📍 Zone Monitoring")

    for zone, density in crowd.items():

        st.subheader(zone)
        st.metric("Density", f"{density}%")
        st.progress(density / 100)

        alert = alerts[zone]

        if alert["status"] == "CRITICAL":
            st.error(alert["message"])
        elif alert["status"] == "WATCH":
            st.warning(alert["message"])
        else:
            st.success(alert["message"])


# ---------- ANALYTICS ----------
elif page == "Analytics":

    st.header("📊 Crowd Analytics")

    zone_df = pd.DataFrame({
        "Zone": list(crowd.keys()),
        "Density": list(crowd.values())
    })

    st.subheader("Zone Density Comparison")

    st.bar_chart(
        zone_df.set_index("Zone")
    )

    st.subheader("Crowd Trend")

    st.line_chart(
        pd.DataFrame({"Density": history})
    )

    st.write("Average Crowd Density:", f"{average:.1f}%")


# ---------- AI PREDICTION ----------
elif page == "AI Prediction":

    st.header("🤖 AI Crowd Prediction")

    st.metric(
        "Predicted Next Density",
        f"{prediction}%"
    )

    st.write("Prediction Status:", status)

    st.line_chart(
        pd.DataFrame({"Historical Density": history})
    )

    st.info(
        "AI prediction uses sample historical crowd data."
    )


# ---------- ALERTS ----------
elif page == "Alerts":

    st.header("🚨 Crowd Alert Center")

    for zone, alert in alerts.items():

        st.subheader(zone)

        if alert["status"] == "CRITICAL":
            st.error(alert["message"])

        elif alert["status"] == "WATCH":
            st.warning(alert["message"])

        else:
            st.success(alert["message"])


# ---------- ABOUT ----------
elif page == "About":

    st.header("ℹ️ About CrowdCast AI")

    st.write("""
    CrowdCast AI is an AI-powered smart crowd
    intelligence system.

    It helps event organizers to:

    - Monitor crowd density.
    - Predict crowd trends.
    - Identify busy zones.
    - Receive early crowd alerts.
    - Improve crowd management.

    Predict • Prevent • Protect
    """)

    st.success("CrowdCast AI - Smart Crowd Intelligence")


# ---------- FOOTER ----------
st.divider()

st.caption(
    "© 2026 CrowdCast AI | AI-Powered Smart Crowd Intelligence"
)
