# Calibrated Probability Scoring Model

# Step 1: Import Libraries

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split

print("Libraries imported successfully!")

# Step 2: Load Dataset

data = load_breast_cancer()

X = pd.DataFrame(data.data, columns=data.feature_names)
y = pd.Series(data.target)

print("\nDataset Loaded Successfully!")

# Step 3: Display Dataset Information

print("\nDataset Shape:", X.shape)

print("\nFirst Five Rows:")
print(X.head())

print("\nTarget Distribution:")
print(y.value_counts())

print("\nFeature Names:")
print(X.columns.tolist())

# Step 4: Split Dataset

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("\nTraining Data:", X_train.shape)
print("Testing Data:", X_test.shape)

print("\nDataset Preparation Completed!")

# Step 5: Import Classification Models

from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import accuracy_score, roc_auc_score

# Step 6: Create Logistic Regression Model

logistic_model = make_pipeline(
    StandardScaler(),
    LogisticRegression(max_iter=10000)
)

# Step 7: Create Random Forest Model

random_model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

# Step 8: Train Both Models

logistic_model.fit(X_train, y_train)
random_model.fit(X_train, y_train)

print("\nBoth Models Trained Successfully!")

# Step 9: Predict Probabilities

logistic_prob = logistic_model.predict_proba(X_test)[:, 1]

random_prob = random_model.predict_proba(X_test)[:, 1]

# Step 10: Evaluate Models

print("\nLogistic Regression Results:")
print("Accuracy:", accuracy_score(
    y_test, logistic_model.predict(X_test)
))
print("ROC AUC:", roc_auc_score(y_test, logistic_prob))

print("\nRandom Forest Results:")
print("Accuracy:", accuracy_score(
    y_test, random_model.predict(X_test)
))
print("ROC AUC:", roc_auc_score(y_test, random_prob))

print("\nProbability Predictions:")
print("Logistic:", logistic_prob[:5])
print("Random Forest:", random_prob[:5])

# Step 11: Probability Calibration

from sklearn.calibration import CalibratedClassifierCV

# Calibrate Logistic Regression using Platt Scaling

platt_model = CalibratedClassifierCV(
    estimator=logistic_model,
    method='sigmoid',
    cv=5
)

platt_model.fit(X_train, y_train)

# Calibrate Random Forest using Isotonic Regression

isotonic_model = CalibratedClassifierCV(
    estimator=random_model,
    method='isotonic',
    cv=5
)

isotonic_model.fit(X_train, y_train)

# Step 12: Generate Calibrated Probabilities

platt_prob = platt_model.predict_proba(X_test)[:, 1]

isotonic_prob = isotonic_model.predict_proba(X_test)[:, 1]

print("\nCalibration Completed Successfully!")

print("\nOriginal Logistic Probabilities:")
print(logistic_prob[:5])

print("\nPlatt Calibrated Probabilities:")
print(platt_prob[:5])

print("\nOriginal Random Forest Probabilities:")
print(random_prob[:5])

print("\nIsotonic Calibrated Probabilities:")
print(isotonic_prob[:5])

# Step 13: Calculate Expected Calibration Error

def calculate_ece(y_true, y_prob, n_bins=10):

    y_true = np.array(y_true)
    y_prob = np.array(y_prob)

    bin_edges = np.linspace(0, 1, n_bins + 1)

    ece = 0

    for i in range(n_bins):

        bin_mask = (
            (y_prob >= bin_edges[i]) &
            (y_prob < bin_edges[i + 1])
        )

        if i == n_bins - 1:
            bin_mask |= (y_prob == 1)

        if np.sum(bin_mask) > 0:

            accuracy = np.mean(y_true[bin_mask])
            confidence = np.mean(y_prob[bin_mask])

            ece += (
                np.sum(bin_mask) / len(y_true)
            ) * abs(accuracy - confidence)

    return ece


# Step 14: Compare ECE Scores

print("\nExpected Calibration Error (ECE)")

print("Logistic Regression:",
      calculate_ece(y_test, logistic_prob))

print("Platt Scaling:",
      calculate_ece(y_test, platt_prob))

print("Random Forest:",
      calculate_ece(y_test, random_prob))

print("Isotonic Regression:",
      calculate_ece(y_test, isotonic_prob))

# Step 15: Reliability Diagram

import os
from sklearn.calibration import calibration_curve

os.makedirs("plots", exist_ok=True)

plt.figure(figsize=(10, 7))

models = {
    "Logistic Regression": logistic_prob,
    "Platt Scaling": platt_prob,
    "Random Forest": random_prob,
    "Isotonic Regression": isotonic_prob
}

# Perfect Calibration Line

plt.plot(
    [0, 1], [0, 1],
    linestyle="--",
    color="black",
    label="Perfect Calibration"
)

# Plot all models

for name, probabilities in models.items():

    true_probability, predicted_probability = calibration_curve(
        y_test,
        probabilities,
        n_bins=10,
        strategy="uniform"
    )

    plt.plot(
        predicted_probability,
        true_probability,
        marker="o",
        label=name
    )

plt.xlabel("Mean Predicted Probability")
plt.ylabel("Fraction of Positives")
plt.title("Reliability Diagram - Calibration Comparison")

plt.legend()
plt.grid(True)

plt.savefig("plots/reliability_diagram.png")

plt.show()

print("\nReliability Diagram Created Successfully!")

# Step 16: Probability Comparison Visualization

plt.figure(figsize=(12, 6))

plt.hist(
    logistic_prob,
    bins=20,
    alpha=0.5,
    label="Logistic Regression",
    density=True
)

plt.hist(
    platt_prob,
    bins=20,
    alpha=0.5,
    label="Platt Scaling",
    density=True
)

plt.hist(
    random_prob,
    bins=20,
    alpha=0.5,
    label="Random Forest",
    density=True
)

plt.hist(
    isotonic_prob,
    bins=20,
    alpha=0.5,
    label="Isotonic Regression",
    density=True
)

plt.xlabel("Predicted Probability")
plt.ylabel("Density")

plt.title("Uncalibrated vs Calibrated Probability Comparison")

plt.legend()
plt.grid(alpha=0.3)

plt.savefig("plots/probability_comparison.png")

plt.show()

print("\nProbability Comparison Graph Created Successfully!")

# Step 17: Generate Final Project Report

report = f"""
CALIBRATED PROBABILITY SCORING MODEL
====================================

1. OBJECTIVE
The objective is to develop a machine learning
model that produces calibrated probability scores
instead of only hard classification labels.

2. DATASET
Dataset: Breast Cancer Wisconsin Dataset
Source: Scikit-learn
Total Samples: 569
Total Features: 30

Target:
0 = Malignant
1 = Benign

3. MODELS USED
- Logistic Regression
- Random Forest Classifier

4. CALIBRATION TECHNIQUES
- Platt Scaling (Sigmoid)
- Isotonic Regression

5. EXPECTED CALIBRATION ERROR (ECE)

Logistic Regression: {calculate_ece(y_test, logistic_prob):.4f}
Platt Scaling: {calculate_ece(y_test, platt_prob):.4f}
Random Forest: {calculate_ece(y_test, random_prob):.4f}
Isotonic Regression: {calculate_ece(y_test, isotonic_prob):.4f}

6. FINDINGS

Logistic Regression achieved the lowest ECE
on the test dataset.

Platt Scaling did not improve calibration
in this experiment.

Isotonic Regression slightly improved the
Random Forest calibration result.

Calibration methods do not always guarantee
better probability estimates.

7. REAL-WORLD APPLICATIONS

- Healthcare risk estimation
- Financial fraud detection
- Customer churn prediction
- Marketing decision-making

8. CONCLUSION

This project demonstrates how machine learning
models can generate probability scores and how
calibration techniques can improve probability
reliability.

The ECE metric and reliability diagrams help
evaluate the quality of predicted probabilities.

Note: This is an educational experiment and
not a clinical diagnostic system.
"""

with open("report.md", "w", encoding="utf-8") as file:
    file.write(report)

print("\nFinal Project Report Created Successfully!")

# Step 18: Create Requirements File

requirements = """
numpy
pandas
matplotlib
seaborn
scikit-learn
"""

with open("requirements.txt", "w") as file:
    file.write(requirements.strip())

print("Requirements File Created Successfully!")

# Step 19: Create README File

readme = """
# Calibrated Probability Scoring Model

## Project Overview
This project develops machine learning models
that generate calibrated probability scores.

## Objectives
- Generate probability predictions.
- Train two classification models.
- Apply probability calibration.
- Evaluate calibration using ECE.
- Visualize results using reliability diagrams.

## Models
1. Logistic Regression
2. Random Forest Classifier

## Calibration Techniques
1. Platt Scaling (Sigmoid)
2. Isotonic Regression

## Dataset
Breast Cancer Wisconsin Dataset
from Scikit-learn.

## Evaluation
Expected Calibration Error (ECE)
Reliability Diagram
Probability Distribution Comparison

## Technologies
- Python
- NumPy
- Pandas
- Matplotlib
- Seaborn
- Scikit-learn

## How to Run

Install dependencies:

pip install -r requirements.txt

Run the project:

python main.py

## Results
Logistic Regression achieved the lowest
ECE in this experiment.

## Author
Your Name
"""

with open("README.md", "w", encoding="utf-8") as file:
    file.write(readme.strip())

print("README File Created Successfully!")
