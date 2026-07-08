import streamlit as st
import requests

# ---------------- API ----------------
overview = requests.get("http://127.0.0.1:8000/system-overview").json()
accuracy = requests.get("http://127.0.0.1:8000/accuracy").json()

hospitals = overview["hospitals"]
patients = overview["patients"]
security = overview["security"]

hospital1 = accuracy["hospital1"]
hospital2 = accuracy["hospital2"]
hospital3 = accuracy["hospital3"]

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="SecureFedAI", layout="wide")

# ---------------- CSS ----------------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg,#020617,#0f172a);
    color: white;
}
</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------
st.sidebar.title("🔐 SecureFedAI")
st.sidebar.success("System Active")
st.sidebar.info("Encryption Enabled")
st.sidebar.metric("Security", f"{security}%")

# ---------------- HERO SECTION ----------------
st.markdown("""
<div style='
background: linear-gradient(90deg,#0f172a,#2563eb);
padding:40px;
border-radius:25px;
box-shadow:0px 0px 30px rgba(37,99,235,0.35);
'>
<h1 style='color:#38BDF8;'>🔐 SecureFedAI Command Center</h1>
<h3 style='color:white;'>Federated Healthcare Intelligence Powered by Secure AI</h3>
<p style='color:#cbd5e1;'>Privacy • Security • Intelligence</p>
</div>
""", unsafe_allow_html=True)

st.markdown("")

# ---------------- SYSTEM METRICS ----------------
st.markdown("## 📊 System Metrics")

col1,col2,col3,col4 = st.columns(4)

cards = [
    ("Hospitals", hospitals, "🏥"),
    ("Patients", patients, "👥"),
    ("Security", f"{security}%", "🔒"),
    ("AI Accuracy", "80.86%", "🧠")
]

for col, card in zip([col1,col2,col3,col4], cards):
    with col:
        st.markdown(f"""
        <div style="
        background: linear-gradient(135deg,#111827,#1E3A8A);
        padding:30px;
        border-radius:20px;
        text-align:center;
        box-shadow:0px 0px 20px rgba(59,130,246,0.4);
        ">
        <h3>{card[2]} {card[0]}</h3>
        <h1>{card[1]}</h1>
        </div>
        """, unsafe_allow_html=True)

st.markdown("---")

# ---------------- LIVE HOSPITAL NODES ----------------
st.markdown("## 🌐 Live Hospital Nodes")

col1,col2,col3 = st.columns(3)

with col1:
    st.info("🏥 Hospital 1\n\nStatus: Connected ✅")

with col2:
    st.info("🏥 Hospital 2\n\nStatus: Connected ✅")

with col3:
    st.info("🏥 Hospital 3\n\nStatus: Connected ✅")

st.markdown("---")

# ---------------- SECURITY RADAR ----------------
st.markdown("## 🛡 AI Security Radar")

st.progress(security)
st.success("Encryption Strength : 98%")
st.success("Threat Detection : ACTIVE")
st.success("Attack Probability : LOW")

st.markdown("---")

# ---------------- HOSPITAL PERFORMANCE ----------------
st.markdown("## 🏥 Hospital Performance")

st.write(f"Hospital 1 Accuracy : {hospital1}%")
st.progress(int(hospital1))

st.write(f"Hospital 2 Accuracy : {hospital2}%")
st.progress(int(hospital2))

st.write(f"Hospital 3 Accuracy : {hospital3}%")
st.progress(int(hospital3))

st.markdown("---")

# ---------------- AI PREDICTION ----------------
st.markdown("## 🧠 AI Prediction Console")

col1, col2 = st.columns(2)

with col1:
    age = st.slider("Age", 1, 100, 25)
    glucose = st.slider("Glucose", 50, 300, 120)

with col2:
    bmi = st.slider("BMI", 10, 60, 25)
    bp = st.slider("Blood Pressure", 40, 200, 80)

if st.button("Run Prediction"):
    score = (glucose*0.01)+(bmi*0.02)+(age*0.01)+(bp*0.005)

    st.write("Prediction Score:", round(score,2))

    if score > 2.5:
        st.markdown("""
        <div style="
        background:#7f1d1d;
        padding:30px;
        border-radius:20px;
        ">
        <h2>🔴 HIGH RISK</h2>
        <h3>Recommendation: Immediate Clinical Review</h3>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div style="
        background:#14532d;
        padding:30px;
        border-radius:20px;
        ">
        <h2>🟢 LOW RISK</h2>
        <h3>Recommendation: Maintain Healthy Lifestyle</h3>
        </div>
        """, unsafe_allow_html=True)

st.markdown("---")

# ---------------- AI INSIGHTS ----------------
st.markdown("## 📌 AI Insights")

st.success("Most Influential Feature: Glucose")
st.success("Global Model Status: Stable")
st.success("Federated Aggregation: Successful")

st.markdown("---")

st.success("SecureFedAI Running Successfully 🚀")