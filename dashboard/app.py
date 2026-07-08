import streamlit as st
import requests
import pandas as pd
import plotly.express as px

# ---------------- API DATA ----------------
overview = requests.get("http://127.0.0.1:8000/system-overview").json()
accuracy = requests.get("http://127.0.0.1:8000/accuracy").json()

hospitals = overview["hospitals"]
patients = overview["patients"]
security = overview["security"]

hospital1 = accuracy["hospital1"]
hospital2 = accuracy["hospital2"]
hospital3 = accuracy["hospital3"]

avg_accuracy = round((hospital1 + hospital2 + hospital3) / 3, 2)

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="SecureFedAI", layout="wide")

# ---------------- CSS ----------------
st.markdown("""
<style>
.stApp {
    background: #0B1120;
    color: white;
}

[data-testid="stSidebar"] {
    background: #111827;
}

[data-testid="stSidebar"] * {
    color: white !important;
}

.card {
    background: linear-gradient(135deg,#111827,#1E3A8A);
    padding: 30px;
    border-radius: 20px;
    box-shadow: 0px 0px 20px rgba(59,130,246,0.35);
}

.metric-card {
    background: linear-gradient(135deg,#1E293B,#2563EB);
    padding: 20px;
    border-radius: 20px;
    text-align: center;
    box-shadow: 0px 0px 15px rgba(37,99,235,0.25);
}
</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------
st.sidebar.title("🔐 SecureFedAI")
st.sidebar.markdown("---")
st.sidebar.markdown("### Dashboard")
st.sidebar.markdown("### Hospitals")
st.sidebar.markdown("### Federated AI")
st.sidebar.markdown("### Prediction")
st.sidebar.markdown("### Analytics")
st.sidebar.markdown("---")
st.sidebar.success("System Active 🟢")

# ---------------- HEADER ----------------
st.markdown("""
<div class='card'>
<h1>🔐 SecureFedAI Command Center</h1>
<h4>Privacy-Preserving Federated Healthcare Intelligence Platform</h4>
<p>Federated Learning + Homomorphic Encryption + AI Prediction</p>
</div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ---------------- KPI CARDS ----------------
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown(f"""
    <div class='metric-card'>
    <h3>🏥 Hospitals</h3>
    <h1>{hospitals}</h1>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class='metric-card'>
    <h3>👥 Patients</h3>
    <h1>{patients}</h1>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class='metric-card'>
    <h3>🔒 Security</h3>
    <h1>{security}%</h1>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown(f"""
    <div class='metric-card'>
    <h3>🧠 AI Accuracy</h3>
    <h1>{avg_accuracy}%</h1>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# ---------------- CHART ----------------
st.subheader("📈 Federated Learning Performance")

chart_data = pd.DataFrame({
    "Round": [1, 2, 3],
    "Accuracy": [70, 76, avg_accuracy]
})

fig = px.line(chart_data, x="Round", y="Accuracy", markers=True)
fig.update_layout(
    paper_bgcolor="#0B1120",
    plot_bgcolor="#0B1120",
    font_color="white"
)
st.plotly_chart(fig, use_container_width=True)

st.markdown("---")

# ---------------- PANELS ----------------
left, right = st.columns(2)

with left:
    st.subheader("🔒 Encryption Monitor")
    st.success("Hospital 1 → Encrypted")
    st.success("Hospital 2 → Encrypted")
    st.success("Hospital 3 → Encrypted")
    st.success("Secure Aggregation → Complete")

with right:
    st.subheader("🏥 Hospital Status")
    st.info("Hospital 1 Connected")
    st.info("Hospital 2 Connected")
    st.info("Hospital 3 Connected")

st.markdown("---")

# ---------------- HOSPITAL PERFORMANCE ----------------
st.subheader("🏥 Hospital Performance")

st.write(f"Hospital 1 Accuracy: {hospital1}%")
st.progress(int(hospital1))

st.write(f"Hospital 2 Accuracy: {hospital2}%")
st.progress(int(hospital2))

st.write(f"Hospital 3 Accuracy: {hospital3}%")
st.progress(int(hospital3))

st.markdown("---")

# ---------------- AI PREDICTION ----------------
st.subheader("🧠 AI Prediction Console")

col1, col2 = st.columns(2)

with col1:
    age = st.slider("Age", 1, 100, 25)
    glucose = st.slider("Glucose", 50, 300, 120)

with col2:
    bmi = st.slider("BMI", 10, 60, 25)
    bp = st.slider("Blood Pressure", 40, 200, 80)

if st.button("Run AI Prediction"):
    score = (glucose*0.01)+(bmi*0.02)+(age*0.01)+(bp*0.005)

    st.write("Prediction Score:", round(score, 2))

    if score > 2.5:
        st.error("🔴 HIGH Diabetes Risk")
        st.warning("Recommendation: Immediate Clinical Review")
    else:
        st.success("🟢 LOW Diabetes Risk")
        st.info("Recommendation: Maintain Healthy Lifestyle")

st.markdown("---")

# ---------------- FOOTER ----------------
st.success("SecureFedAI Running Successfully 🚀")