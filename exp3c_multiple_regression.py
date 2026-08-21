# CS4503: Data Analytics and Visualization
# Experiment 3C: Statistical Analysis Using Diabetes Datasets
#                 — Multiple Regression Analysis
#
# NOTE on datasets: see data/README.md for exactly where these two CSVs
# come from and how they relate to each other.

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

# Load the Datasets
uci_diabetes = pd.read_csv("data/uci_diabetes.csv")
pima_diabetes = pd.read_csv("data/pima_diabetes.csv")

# Select Relevant Features and Target Variable
features = ["Glucose", "BloodPressure", "Age"]
target = "BMI"


def multiple_regression_analysis(df, dataset_name):
    # Extract Features and Target Variable
    X = df[features]
    y = df[target]

    # Split Data into Training and Testing Sets
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # Initialize and Train the Model
    model = LinearRegression()
    model.fit(X_train, y_train)

    # Predict and Evaluate the Model
    y_pred = model.predict(X_test)
    r2 = r2_score(y_test, y_pred)

    # Print R² Score and coefficients
    print(f"\n{dataset_name} - Multiple Regression R² Score: {r2:.4f}")
    print(f"{dataset_name} - Coefficients:")
    for feat, coef in zip(features, model.coef_):
        print(f"    {feat}: {coef:.4f}")
    print(f"{dataset_name} - Intercept: {model.intercept_:.4f}")

    return r2


# Perform Multiple Regression on Both Datasets
r2_uci = multiple_regression_analysis(uci_diabetes, "UCI-style Diabetes Dataset")
r2_pima = multiple_regression_analysis(pima_diabetes, "Pima Indians Diabetes Dataset")

print("\nSummary:")
print(f"UCI-style dataset R²: {r2_uci:.4f}")
print(f"Pima dataset R²:      {r2_pima:.4f}")
