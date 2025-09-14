# Used Car Price Prediction

## Project Overview
This project predicts the resale price of used cars using machine learning. It leverages XGBoost and feature engineering to build a robust regression model.

---

## Dataset
The dataset was provided by my on-job training company (not shared publicly). It includes features like:

- `Company`, `Model`, `Variant`
- `FuelType`, `Colour`, `BodyStyle`, `TransmissionType`
- `Kilometer`, `ModelYear`, `CngKit`, `Owner`, `Warranty`
- `DealerState`, `DealerName`, `City`
- `QualityScore`, `Price` (target variable)

---

## Exploratory Data Analysis (EDA)
**Goals:**
- Spot trends (e.g., price vs. kilometers)
- Test hypotheses (e.g., automatic cars cost more)
- Validate data for outliers and inconsistencies
- Identify important features for modeling

| Hypothesis No. | Hypothesis Statement |
| -------------- | ------------------ |
| H1 | Newer cars (`ModelYear`) have higher prices |
| H2 | Cars with automatic transmission cost more |
| H3 | CNG-fitted cars impact price depending on model |
| H4 | More kilometers → lower price |
| H5 | `QualityScore` correlates positively with price |
| H6 | Some brands (`Company`) consistently have higher prices |
| H7 | Fuel type significantly affects resale price |
| H8 | Dealer's state influences car price |
| H9 | Higher mileage per year → lower price |
| H10 | Luxury brands maintain higher prices even with age or usage |

---

## Model Building

**Steps:**
1. Feature Engineering: Extracted `CarAge`, `MileagePerYear`, and cleaned numeric/categorical features
2. One-hot encoding for categorical variables
3. Data scaling for numeric features
4. Train/test split (80/20)
5. Model selection: XGBoost Regressor
6. Hyperparameter tuning using **Optuna**
7. Predictions and evaluation

**Feature correlations with Price (sorted):**
ModelYear 0.429
CarAge -0.429
QualityScore 0.160
Warranty 0.121
MileagePerYear -0.115
Kilometer -0.114
Owner -0.110
CngKit -0.085