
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

Logistic Regression: 0.0320
Platt Scaling: 0.0779
Random Forest: 0.0375
Isotonic Regression: 0.0351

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
