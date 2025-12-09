import streamlit as st
import numpy as np
import joblib

st.set_page_config(page_title="Salary Prediction", page_icon="💰", layout="centered")

# ---------- Load model (from linearmodel.pkl) ----------
@st.cache_resource
def load_model():
    model = joblib.load("linearmodel.pkl")   # same file you created in the notebook
    return model

model = load_model()

# ---------- UI ----------
st.title("💰 Salary Prediction App")
st.write("Predict an employee's annual salary based on their years of experience and job rate.")

st.markdown("### 📥 Enter employee details")

years = st.number_input(
    "Years",
    min_value=0.0,
    max_value=50.0,
    value=1.0,
    step=0.5,
    help="Same 'Years' column you used in the notebook",
)

job_rate = st.number_input(
    "Job Rate",
    min_value=0.0,
    max_value=5.0,
    value=5.0,
    step=0.5,
    help="Same 'Job Rate' column you used in the notebook",
)

if st.button("💸 Predict Annual Salary"):
    # Order of features MUST match: ['Years', 'Job Rate']
    X_new = np.array([[years, job_rate]])

    try:
        pred_salary = model.predict(X_new)[0]
        st.success(f"🤑 Predicted Annual Salary: **{pred_salary:,.2f}**")
    except Exception as e:
        st.error("❌ Error while predicting. Check that the model and inputs line up.")
        st.exception(e)
