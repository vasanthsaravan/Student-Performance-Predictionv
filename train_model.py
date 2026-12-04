"""
Train the Student Performance Risk Prediction model.
The generated data is synthetic and is intended for learning/demo purposes.
"""
from pathlib import Path
import joblib
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer

ROOT = Path(__file__).resolve().parent
MODEL_PATH = ROOT / "model.joblib"
FEATURES = [
    "attendance",
    "study_hours",
    "assignment_completion",
    "previous_score",
]

def create_demo_dataset(n_samples=2500, random_state=42):
    rng = np.random.default_rng(random_state)
    attendance = rng.uniform(40, 100, n_samples)
    study_hours = rng.uniform(0, 8, n_samples)
    assignment_completion = rng.uniform(0, 100, n_samples)
    previous_score = rng.uniform(20, 100, n_samples)

    # A transparent educational rule with a little noise.
    score = (
        0.28 * attendance
        + 3.0 * study_hours
        + 0.20 * assignment_completion
        + 0.35 * previous_score
        + rng.normal(0, 7, n_samples)
    )
    # 1 = likely to pass, 0 = may need additional support
    target = (score >= 65).astype(int)

    return pd.DataFrame({
        "attendance": attendance,
        "study_hours": study_hours,
        "assignment_completion": assignment_completion,
        "previous_score": previous_score,
        "likely_to_pass": target,
    })

def main():
    data = create_demo_dataset()
    X = data[FEATURES]
    y = data["likely_to_pass"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    model = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("classifier", RandomForestClassifier(
            n_estimators=200, random_state=42, class_weight="balanced"
        )),
    ])
    model.fit(X_train, y_train)

    predictions = model.predict(X_test)
    accuracy = accuracy_score(y_test, predictions)
    joblib.dump(model, MODEL_PATH)

    print(f"Model saved to: {MODEL_PATH}")
    print(f"Test accuracy: {accuracy:.3f}")
    print(classification_report(y_test, predictions, zero_division=0))

if __name__ == "__main__":
    main()
