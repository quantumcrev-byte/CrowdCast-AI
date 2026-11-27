import streamlit as st

st.set_page_config(
    page_title="CrowdCast AI",
    page_icon="👥",
    layout="wide"
)

st.title("CrowdCast AI")
st.subheader("AI-Powered Smart Crowd Intelligence")

st.write("Predict • Prevent • Protect")

st.header("Crowd Monitoring Dashboard")

col1, col2, col3 = st.columns(3)

col1.metric("Total People", "1240")
col2.metric("Busiest Zone", "Gate B")
col3.metric("Status", "WATCH")

st.header("Zone Wise Density")

st.progress(45, text="Gate A - 45%")
st.progress(88, text="Gate B - 88%")
st.progress(68, text="Food Court - 68%")
st.progress(30, text="Exit C - 30%")

st.warning("Gate B density is increasing!")

st.info("Suggested Action: Event staff should review crowd conditions and follow the site's safety plan.")
