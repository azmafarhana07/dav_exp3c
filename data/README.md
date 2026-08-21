Both files here are derived from the real, public Pima Indians Diabetes
Dataset (Smith et al., 1988), sourced from:
https://raw.githubusercontent.com/jbrownlee/Datasets/master/pima-indians-diabetes.data.csv

- pima_diabetes.csv (768 rows) — the full, original dataset as published,
  with columns: Pregnancies, Glucose, BloodPressure, SkinThickness, Insulin,
  BMI, DiabetesPedigreeFunction, Age, Outcome.

- uci_diabetes.csv (200 rows) — a bootstrap resample (with replacement,
  random_state=42) of the same real Pima records, with the Pregnancies
  column dropped. This is provided as a second, independently-sampled
  comparison dataset so the experiment's "compare two diabetes datasets"
  structure works as intended.

IMPORTANT: the original CS4503 lab manual refers to a separate "UCI Diabetes
Dataset" alongside the Pima dataset. In practice, the real UCI Diabetes
dataset (used for diabetes progression regression) has a completely
different structure — 10 baseline features and a continuous disease-
progression target, not Glucose/BMI/Outcome columns. The manual's actual
sample outputs use the same column layout for both "UCI" and "Pima" data,
suggesting both were really drawn from Pima-like data in the original
manual too. To keep this repo honest and reproducible, "uci_diabetes.csv"
here is clearly a derived resample of the real Pima dataset — not the
actual UCI regression dataset — and is labelled "UCI-style" in the script's
output for that reason.
