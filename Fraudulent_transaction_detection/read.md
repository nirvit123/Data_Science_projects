# 💳 Fraudulent Transaction Detection using XGBoost

## 📌 Overview
This project develops a machine learning model to detect fraudulent financial transactions using the **XGBoost algorithm**.  
Fraudulent activities pose significant challenges in the financial sector, and detecting them in real-time is critical.  
The final model achieved **99.8% accuracy** with strong precision and recall scores.

⚠️ **Note**: The dataset used in this project is **proprietary** (provided by the training company) and cannot be shared.

---

## 📊 Dataset
- Proprietary dataset with transaction details such as transaction type, amount, and balances.  
- Target variable:  
  - `0` → Legitimate transaction  
  - `1` → Fraudulent transaction  

---

## ⚙️ Workflow
1. **Data Exploration** → transaction distribution, fraud vs. non-fraud visualization  
2. **Data Preprocessing** → scaling, encoding categorical variables  
3. **Feature Engineering** → creation of derived features (balances, transaction type analysis)  
4. **Model Training** → XGBoost Classifier with hyperparameter tuning (Grid Search)  
5. **Model Evaluation** → accuracy, precision, recall, F1-score, ROC-AUC  
6. **Result Analysis** → confusion matrix & classification report  

---

## 🤖 Model & Hyperparameters
- Algorithm: **XGBoost Classifier**  
- Best parameters (Grid Search CV):  
  - `colsample_bytree=0.6`  
  - `learning_rate=0.2`  
  - `max_depth=5`  
  - `n_estimators=100`  
  - `subsample=1.0`  

---

## 📈 Results
- **Cross-Validation Accuracy**: 99.84%  
- **Test Accuracy**: 99.82%  

### Confusion Matrix
[[2001 0]
[ 4 224]]

### Classification Report
| Class        | Precision | Recall | F1-Score |
|--------------|-----------|--------|----------|
| Non-Fraud (0) | 1.00      | 1.00   | 1.00     |
| Fraud (1)    | 1.00      | 0.98   | 0.99     |

- **Weighted Avg F1** = 1.00  

---