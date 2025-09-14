# Credit Score Classification Project

## Project Overview
This project predicts the **credit score** of customers using machine learning techniques. The goal is to classify customers into different credit score categories based on their financial and demographic information.

The project uses **Random Forest** and **XGBoost** classifiers with hyperparameter tuning using **Optuna** to achieve high accuracy. It also handles class imbalance with **SMOTE**.

---

## Dataset
- **Training Dataset:** `Credit_Training_cleaned_completed.csv`
- **Testing Dataset:** `Credit_Testing_Cleaned_Compeleted.csv`
- The datasets contain customer demographic and financial features such as:
  - Age
  - Annual Income
  - Monthly In-hand Salary
  - Monthly Balance
  - Outstanding Debt
  - Other categorical features
- **Note:** The dataset was provided by the on-job training company and cannot be shared publicly.

---

## Features Used
- **Numerical:** Age, Annual_Income, Monthly_Inhand_Salary, Monthly_Balance, Outstanding_Debt
- **Categorical:** Various customer attributes (encoded with one-hot encoding)
- **Target Variable:** `Credit_Score` (encoded using LabelEncoder)

---

## Methodology
1. **Data Preprocessing**
   - Dropped unnecessary columns: `ID`, `Customer_ID`, `Name`
   - Handled missing values (no missing values present)
   - Label encoding for target
   - One-hot encoding for categorical features
   - Feature scaling using `StandardScaler`
   
2. **Handling Class Imbalance**
   - Applied **SMOTE** to balance the classes

3. **Modeling**
   - **Random Forest Classifier**
     - Trained and evaluated
     - Achieved validation accuracy ~77%
   - **XGBoost Classifier**
     - Hyperparameter tuning using **Optuna**
     - Achieved validation accuracy ~81%

4. **Evaluation**
   - Metrics used: Accuracy, Precision, Recall, F1-score
   - Confusion matrix visualization
   - Comparison of model performance

---

## Libraries Required
- pandas
- numpy
- matplotlib
- seaborn
- scikit-learn
- xgboost
- imbalanced-learn
- optuna

---

## Results
- **Random Forest Accuracy:** 77%
- **XGBoost Accuracy (Tuned):** 80.66%
- **Observations:**
  - XGBoost performed better after hyperparameter tuning
  - Class balance improved significantly using SMOTE
  - Feature scaling helped with convergence and accuracy

---