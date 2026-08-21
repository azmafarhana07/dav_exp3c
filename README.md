# Experiment 3C — Statistical Analysis Using Diabetes Datasets: Multiple Regression Analysis

**Course:** CS4503 — Data Analytics and Visualization
**Category:** Statistical Analysis Using Diabetes Datasets

## Aim
To perform multiple regression analysis on two diabetes-related datasets to
predict BMI based on multiple independent variables (Glucose, Blood
Pressure, and Age).

## Requirements
- Python 3.13.2 (any recent Python 3.x will work)
- Jupyter Notebook 7.3.2

## Dataset
See `data/README.md` for full provenance details. In short:
- `data/pima_diabetes.csv` — the real, public Pima Indians Diabetes Dataset (768 rows)
- `data/uci_diabetes.csv` — a bootstrap-resampled comparison dataset (200 rows) derived from the same real Pima data

> ⚠️ Note: this repo is upfront that `uci_diabetes.csv` is **not** the actual
> UCI diabetes-progression dataset (which has a different structure
> entirely) — it's a resample of Pima data used purely so the "compare two
> datasets" structure of this experiment works with real data. See
> `data/README.md` for the full explanation.

## What This Covers
- Loading two datasets for comparison
- Selecting features (`Glucose`, `BloodPressure`, `Age`) and a target (`BMI`)
- Splitting each dataset into training (80%) and testing (20%) sets
- Fitting a `LinearRegression` model with multiple predictors on each dataset
- Evaluating each model with R² score
- Comparing regression coefficients and performance across the two datasets

## Project Structure
```
exp3c-multiple-regression/
├── README.md
├── requirements.txt
├── exp3c_multiple_regression.py
└── data/
    ├── pima_diabetes.csv
    ├── uci_diabetes.csv
    └── README.md
```

## How to Run

1. Create and activate a virtual environment (optional but recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate      # Windows: venv\Scripts\activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the script from the repo root (it reads both CSVs using relative paths):
   ```bash
   python exp3c_multiple_regression.py
   ```

   Or open it in Jupyter Notebook — just make sure the notebook's working
   directory is the repo root.

## Expected Output (sample)
```
UCI-style Diabetes Dataset - Multiple Regression R² Score: 0.1184
UCI-style Diabetes Dataset - Coefficients:
    Glucose: 0.0391
    BloodPressure: 0.0336
    Age: -0.0251
UCI-style Diabetes Dataset - Intercept: 26.0751

Pima Indians Diabetes Dataset - Multiple Regression R² Score: 0.1677
Pima Indians Diabetes Dataset - Coefficients:
    Glucose: 0.0472
    BloodPressure: 0.1023
    Age: -0.0721
Pima Indians Diabetes Dataset - Intercept: 21.5451

Summary:
UCI-style dataset R²: 0.1184
Pima dataset R²:      0.1677
```
(Exact values are deterministic given the fixed `random_state=42`, so you
should see these same numbers when you run it.)

## Result
Multiple Regression analysis predicts BMI using Glucose, Blood Pressure, and
Age. The modest R² scores on both datasets indicate that these three
features alone explain only a limited portion of BMI's variability — which
is expected, since BMI depends on many other factors not captured here.
Differences in R² between the two datasets reflect natural variation from
sampling, since both are drawn from the same underlying real population.
