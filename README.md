# Project 05: Student Performance Prediction Web App

## Overview
This project demonstrates how to deploy a trained machine-learning classifier in an interactive Streamlit application. Users enter attendance, daily study hours, assignment completion and previous examination score. The app displays a predicted class and estimated probability.

**Important:** The included training process creates synthetic demonstration data. This is a learning prototype, not a validated student assessment system. Do not use it to make real academic decisions.

## Features
- Random Forest classification model
- Model persistence with Joblib
- Cached model loading using `st.cache_resource`
- Streamlit sliders for interactive inputs
- Prediction and probability display
- Friendly missing-model and input error messages

## Folder structure
```text
Project_05_Student_Performance_Predictor/
├── app.py
├── train_model.py
├── requirements.txt
├── README.md
├── PROJECT_REPORT.md
└── .gitignore
```
`model.joblib` is created after training and should be included in the GitHub repository for the simplest Streamlit Cloud deployment.

## Run locally
1. Install Python 3.10 or newer.
2. Open a terminal in this folder.
3. Create and activate a virtual environment (recommended).
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Train and save the model:
   ```bash
   python train_model.py
   ```
6. Start the app:
   ```bash
   streamlit run app.py
   ```
7. Open the local URL shown in the terminal (usually `http://localhost:8501`).

## Deploy on Streamlit Community Cloud
1. Push this folder to a GitHub repository.
2. Open Streamlit Community Cloud and sign in.
3. Choose **New app**, select the repository and branch.
4. Set the main file path to `app.py`.
5. Deploy and test the public URL on a phone.

## Model features and order
The app and training script use exactly this feature order:
1. `attendance`
2. `study_hours`
3. `assignment_completion`
4. `previous_score`

Keep this order identical if you replace the model or dataset.

## Files to submit
- Public deployed Streamlit app URL
- GitHub repository URL
- Screenshot showing a prediction
- Project report / notes

## Troubleshooting
- `model.joblib` missing: run `python train_model.py`.
- Package errors: use Python 3.10+ and reinstall `requirements.txt`.
- Deployment import errors: check the Streamlit Cloud logs and pin compatible package versions.
- Never upload private student records or credentials.
