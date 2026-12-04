from pathlib import Path
import joblib
import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parent
MODEL_PATH = ROOT / "model.joblib"
FEATURES = [
    "attendance",
    "study_hours",
    "assignment_completion",
    "previous_score",
]

st.set_page_config(
    page_title="Student Performance Predictor",
    page_icon="🎓",
    layout="centered",
)

@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)

st.title("🎓 Student Performance Prediction")
st.subheader("An interactive machine-learning demonstration")
st.write(
    "Enter example learning indicators and estimate whether a student is "
    "likely to pass. This app uses a model trained on synthetic demonstration data."
)

with st.sidebar:
    st.header("About this project")
    st.write("Project 05 – Streamlit / Gradio Interactive ML Web App")
    st.caption("Department: Data Science & AI")

st.markdown("### Enter student learning indicators")
attendance = st.slider("Attendance (%)", 40, 100, 80)
study_hours = st.slider("Daily study hours", 0.0, 8.0, 3.0, step=0.5)
assignment_completion = st.slider("Assignment completion (%)", 0, 100, 75)
previous_score = st.slider("Previous examination score", 0, 100, 65)

if st.button("Predict Performance", type="primary", use_container_width=True):
    try:
        if not MODEL_PATH.exists():
            st.error("The model file is missing. Run `python train_model.py` first.")
            st.stop()

        values = [attendance, study_hours, assignment_completion, previous_score]
        if any(value is None for value in values):
            st.warning("Please provide a value for every input.")
            st.stop()

        model = load_model()
        input_row = pd.DataFrame([values], columns=FEATURES)
        prediction = int(model.predict(input_row)[0])
        probabilities = model.predict_proba(input_row)[0]
        classes = list(model.classes_)
        pass_index = classes.index(1)
        pass_probability = float(probabilities[pass_index])

        st.markdown("### Prediction result")
        st.metric("Estimated likelihood of passing", f"{pass_probability:.1%}")

        if prediction == 1:
            st.success("The model predicts: Likely to Pass")
        else:
            st.warning("The model predicts: May Need Additional Support")

        st.progress(pass_probability)
        st.caption(
            "The probability is a model estimate, not a guarantee. "
            "It is based on synthetic demonstration data and must not be used "
            "for real academic decisions."
        )
    except FileNotFoundError:
        st.error("The model file could not be found. Please train the model first.")
    except (ValueError, TypeError) as error:
        st.error(f"Please check the input values. Details: {error}")
    except Exception:
        st.error("Something went wrong while making the prediction. Please try again.")

st.divider()
st.caption(
    "Educational project only. The training data is synthetic, not real student data. "
    "This app is not a substitute for teacher judgement or academic guidance."
)
