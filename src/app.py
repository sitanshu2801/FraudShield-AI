
import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

st.set_page_config(
    page_title="FraudShield AI",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

BASE_DIR = Path(__file__).resolve().parent.parent
model = joblib.load(BASE_DIR / "models" / "paysim_fraud_model.pkl")

st.markdown("""
<style>

.stApp {
    background:
        radial-gradient(ellipse at 10% 0%, #172554 0%, transparent 40%),
        radial-gradient(ellipse at 90% 10%, #312e81 0%, transparent 35%),
        #080d1b;
    color: #f1f5f9;
}

.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #101a32, #0b1020);
    border-right: 1px solid #26365a;
}

[data-testid="stSidebar"] * {
    color: #e2e8f0;
}

h1, h2, h3, p, label {
    color: #f1f5f9 !important;
}

.hero {
    background: linear-gradient(115deg, #101c3c, #251b57, #073b50);
    border: 1px solid #36517b;
    border-radius: 22px;
    padding: 30px;
    margin-bottom: 25px;
    position: relative;
    overflow: hidden;
    box-shadow: 0 10px 40px rgba(37, 99, 235, 0.12);
}

.hero h1 {
    font-size: 40px;
    font-weight: 800;
    margin: 0;
    color: #ffffff !important;
}

.hero p {
    color: #b9c9e8 !important;
    margin-top: 8px;
}

.hero-tag {
    display: inline-block;
    background: #123b4b;
    color: #67e8f9;
    border: 1px solid #0e7490;
    padding: 6px 13px;
    border-radius: 20px;
    font-size: 12px;
    margin-bottom: 14px;
}

.stat-card {
    background: linear-gradient(145deg, #152443, #10182d);
    border: 1px solid #293e68;
    border-radius: 16px;
    padding: 20px;
    min-height: 120px;
    box-shadow: 0 5px 20px rgba(0,0,0,0.15);
}

.stat-label {
    color: #9fb2d1;
    font-size: 13px;
    margin-bottom: 10px;
}

.stat-value {
    color: #67e8f9;
    font-size: 27px;
    font-weight: 800;
}

.stat-description {
    color: #94a3b8;
    font-size: 11px;
    margin-top: 5px;
}

.section-card {
    background: linear-gradient(145deg, #14213c, #10182c);
    border: 1px solid #2b3e63;
    border-radius: 17px;
    padding: 20px;
    margin-top: 15px;
    margin-bottom: 15px;
}

.section-title {
    color: #67e8f9 !important;
    font-size: 20px;
    font-weight: 750;
    margin-bottom: 8px;
}

.stNumberInput input {
    background-color: #0c1529;
    color: white;
    border: 1px solid #34476c;
    border-radius: 10px;
}

.stSelectbox div[data-baseweb="select"] > div {
    background-color: #0c1529;
    color: white;
    border-radius: 10px;
    border: 1px solid #34476c;
}

.stForm {
    background: rgba(17, 29, 52, 0.75);
    border: 1px solid #293e68;
    border-radius: 18px;
    padding: 22px;
}

.stFormSubmitButton button {
    background: linear-gradient(90deg, #0891b2, #4f46e5, #9333ea);
    color: white;
    border: none;
    border-radius: 11px;
    height: 48px;
    font-size: 16px;
    font-weight: 800;
    width: 100%;
}

.stFormSubmitButton button:hover {
    color: white;
    border: 1px solid #67e8f9;
    box-shadow: 0 0 18px rgba(34, 211, 238, 0.35);
}

.result-fraud {
    background: linear-gradient(110deg, #521b32, #36152f);
    border: 1px solid #fb7185;
    border-radius: 18px;
    padding: 25px;
    text-align: center;
    box-shadow: 0 0 25px rgba(244, 63, 94, 0.12);
}

.result-safe {
    background: linear-gradient(110deg, #064e45, #102d3b);
    border: 1px solid #34d399;
    border-radius: 18px;
    padding: 25px;
    text-align: center;
    box-shadow: 0 0 25px rgba(16, 185, 129, 0.12);
}

.result-fraud h2, .result-safe h2 {
    color: white !important;
    font-size: 27px;
}

.result-fraud p, .result-safe p {
    color: #dbeafe !important;
}

.info-card {
    background: #111d35;
    border: 1px solid #293e68;
    border-radius: 14px;
    padding: 17px;
    margin-top: 12px;
}

.footer {
    text-align: center;
    color: #7185a8;
    border-top: 1px solid #253653;
    padding-top: 22px;
    margin-top: 40px;
    font-size: 12px;
}

div[data-testid="stMetric"] {
    background: #111d35;
    border: 1px solid #293e68;
    padding: 15px;
    border-radius: 14px;
}

div[data-testid="stMetricLabel"] {
    color: #a5b4cf;
}

div[data-testid="stMetricValue"] {
    color: #67e8f9;
}

</style>
""", unsafe_allow_html=True)


# SIDEBAR

with st.sidebar:
    st.markdown("# 🛡️ FraudShield")
    st.markdown("### AI Security Center")
    st.divider()

    st.markdown("🟢 **MODEL STATUS: ACTIVE**")
    st.caption("Random Forest Classification Engine")

    st.divider()

    st.markdown("### 🧠 Model Information")
    st.write("• Algorithm: Random Forest")
    st.write("• Decision Trees: 30")
    st.write("• Input Features: 11")
    st.write("• Dataset: PaySim")

    st.divider()

    st.markdown("### 🔐 Security Monitor")
    st.success("Prediction engine loaded")

    st.caption("Educational fraud detection system")


# MAIN HEADER

st.markdown("""
<div class="hero">
    <div class="hero-tag">⚡ AI-POWERED SECURITY PLATFORM</div>
    <h1>🛡️ FraudShield AI</h1>
    <p>Intelligent Financial Fraud Detection & Transaction Intelligence</p>
    <p>Detect suspicious transaction patterns using Machine Learning.</p>
</div>
""", unsafe_allow_html=True)


# DASHBOARD STATISTICS

st.markdown("## 📡 Intelligence Overview")

c1, c2, c3 = st.columns(3)

with c1:
    st.markdown("""
    <div class="stat-card">
        <div class="stat-label">🧠 AI ALGORITHM</div>
        <div class="stat-value">Random Forest</div>
        <div class="stat-description">Ensemble learning model</div>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown("""
    <div class="stat-card">
        <div class="stat-label">🌲 DECISION TREES</div>
        <div class="stat-value">30</div>
        <div class="stat-description">Combined voting system</div>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown("""
    <div class="stat-card">
        <div class="stat-label">📊 MODEL ACCURACY</div>
        <div class="stat-value">99.97%</div>
        <div class="stat-description">Your recorded test result</div>
    </div>
    """, unsafe_allow_html=True)


# TRANSACTION INPUT

st.markdown("## 🔍 Transaction Intelligence")
st.write("Enter transaction details to analyse suspicious activity.")

with st.form("fraud_form"):

    st.markdown("""
    <div class="section-card">
        <div class="section-title">⚡ Transaction Information</div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        step = st.number_input(
            "🕒 Transaction Time Step",
            min_value=1,
            value=100
        )

    with col2:
        transaction_type = st.selectbox(
            "💳 Transaction Type",
            ["CASH_OUT", "TRANSFER", "CASH_IN", "DEBIT", "PAYMENT"]
        )

    amount = st.number_input(
        "💰 Transaction Amount",
        min_value=0.0,
        value=1000.0
    )

    st.markdown("""
    <div class="section-card">
        <div class="section-title">👤 Sender Account Details</div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        oldbalanceOrg = st.number_input(
            "Sender Balance Before",
            min_value=0.0,
            value=5000.0
        )

    with col2:
        newbalanceOrig = st.number_input(
            "Sender Balance After",
            min_value=0.0,
            value=4000.0
        )

    st.markdown("""
    <div class="section-card">
        <div class="section-title">🏦 Receiver Account Details</div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        oldbalanceDest = st.number_input(
            "Receiver Balance Before",
            min_value=0.0,
            value=2000.0
        )

    with col2:
        newbalanceDest = st.number_input(
            "Receiver Balance After",
            min_value=0.0,
            value=3000.0
        )

    st.write("")

    submitted = st.form_submit_button(
        "⚡ ANALYSE TRANSACTION"
    )


# PREDICTION

if submitted:

    transaction = pd.DataFrame([{
        "step": step,
        "amount": amount,
        "oldbalanceOrg": oldbalanceOrg,
        "newbalanceOrig": newbalanceOrig,
        "oldbalanceDest": oldbalanceDest,
        "newbalanceDest": newbalanceDest,
        "type_CASH_IN": int(transaction_type == "CASH_IN"),
        "type_CASH_OUT": int(transaction_type == "CASH_OUT"),
        "type_DEBIT": int(transaction_type == "DEBIT"),
        "type_PAYMENT": int(transaction_type == "PAYMENT"),
        "type_TRANSFER": int(transaction_type == "TRANSFER")
    }])

    prediction = model.predict(transaction)[0]
    probabilities = model.predict_proba(transaction)[0]

    fraud_index = list(model.classes_).index(1)
    legitimate_index = list(model.classes_).index(0)

    fraud_probability = probabilities[fraud_index]
    legitimate_probability = probabilities[legitimate_index]

    st.divider()
    st.markdown("## 📊 Threat Analysis Report")

    if prediction == 1:
        st.markdown("""
        <div class="result-fraud">
            <h2>🚨 POTENTIAL FRAUD DETECTED</h2>
            <p>The AI model has classified this transaction as potentially fraudulent.</p>
        </div>
        """, unsafe_allow_html=True)

    else:
        st.markdown("""
        <div class="result-safe">
            <h2>🟢 TRANSACTION CLASSIFIED AS LEGITIMATE</h2>
            <p>The AI model has classified this transaction as legitimate.</p>
        </div>
        """, unsafe_allow_html=True)

    st.write("")

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "🟢 Legitimate Probability",
            f"{legitimate_probability * 100:.2f}%"
        )
        st.progress(float(legitimate_probability))

    with col2:
        st.metric(
            "🔴 Fraud Probability",
            f"{fraud_probability * 100:.2f}%"
        )
        st.progress(float(fraud_probability))

    st.markdown("""
    <div class="info-card">
        <b>🔎 Analysis Information</b>
        <p>Transaction type: """ + transaction_type + """</p>
        <p>Transaction amount: """ + f"{amount:,.2f}" + """</p>
        <p>Prediction engine: Random Forest</p>
    </div>
    """, unsafe_allow_html=True)

    st.caption("Model probabilities are estimates, not guarantees of actual fraud.")


# FEATURE IMPORTANCE

st.divider()
st.markdown("## 🧬 AI Model Intelligence")
st.write("Explore which transaction features the trained model relies on most.")

if hasattr(model, "feature_importances_"):

    importance = pd.Series(
        model.feature_importances_,
        index=model.feature_names_in_
    ).sort_values(ascending=False)

    importance_df = importance.reset_index()
    importance_df.columns = ["Feature", "Importance"]

    st.bar_chart(
        importance_df.set_index("Feature"),
        horizontal=True
    )


# FOOTER

st.markdown("""
<div class="footer">
    🛡️ FRAUDSHIELD AI
    <br><br>
    Built with Python • Streamlit • Scikit-learn • Random Forest
    <br>
    Educational Machine Learning Project
</div>
""", unsafe_allow_html=True)
