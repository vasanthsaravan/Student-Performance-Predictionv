# PROJECT REPORT
## Project 05 – Streamlit / Gradio Interactive ML Web App

### 1. Title
AI-Based Student Performance Prediction Web App

### 2. Aim
To develop an interactive web application that loads a trained machine-learning model and displays a student performance prediction from user-provided learning indicators.

### 3. Abstract
This project demonstrates the deployment of a classification model through Streamlit. The user enters attendance percentage, daily study hours, assignment completion percentage and previous examination score. The application sends these values to a saved Random Forest model and displays the predicted class with an estimated probability. The demonstration model is trained on generated synthetic data; therefore, its output is intended only for learning.

### 4. Software and Tools
- Python 3.10 or newer
- Streamlit
- Pandas and NumPy
- Scikit-learn
- Joblib
- VS Code or Jupyter Notebook
- GitHub
- Streamlit Community Cloud

### 5. Methodology
1. Generate a synthetic dataset containing four input features and a target class.
2. Separate the input features and target label.
3. Split the data into training and testing sets.
4. Train a Random Forest classifier.
5. Evaluate the model on the test set.
6. Save the trained pipeline as `model.joblib` using Joblib.
7. Build a Streamlit interface with sliders.
8. Load the model using `@st.cache_resource`.
9. Arrange user inputs in the same feature order used during training.
10. Display the prediction and estimated probability.
11. Deploy the app through Streamlit Community Cloud.

### 6. Input Features
| Feature | Meaning | Input range |
|---|---|---:|
| Attendance | Attendance percentage | 40–100 |
| Study hours | Daily study hours | 0–8 |
| Assignment completion | Completed assignment percentage | 0–100 |
| Previous score | Previous examination score | 0–100 |

### 7. Algorithm
1. Start.
2. Generate the demonstration dataset.
3. Split the dataset into training and testing data.
4. Train the Random Forest classifier.
5. Save the model using Joblib.
6. Start the Streamlit application.
7. Load the saved model.
8. Read the four user inputs.
9. Create a one-row DataFrame in the correct feature order.
10. Predict the class and class probabilities.
11. Display the result and probability.
12. Stop.

### 8. Result
The application accepts interactive inputs and displays the model's predicted class and estimated likelihood of passing. The model is trained on synthetic data, so the result demonstrates the software workflow only and is not a real-world academic prediction.

### 9. Conclusion
The project demonstrates the complete workflow of training a machine-learning model, saving it with Joblib, loading it in Streamlit and displaying interactive predictions. It provides practical experience in model deployment and web application development.

### 10. Future Enhancement
- Replace synthetic data with a suitable, ethically sourced and permitted dataset.
- Compare multiple classification algorithms.
- Add model evaluation charts and explainability.
- Improve accessibility and mobile layout.
- Validate the model before any real-world use.

### 11. Submission Checklist
- [ ] `app.py` is included.
- [ ] `train_model.py` is included.
- [ ] `requirements.txt` is included.
- [ ] `model.joblib` is generated and included.
- [ ] App runs locally without errors.
- [ ] GitHub repository is public or accessible to the reviewer.
- [ ] Streamlit deployment link works.
- [ ] Prediction screenshot is captured.
- [ ] Report is included.
