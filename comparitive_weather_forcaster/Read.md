# Weather Classification Project

## Project Overview
This project aims to predict the type of precipitation (none, rain, or snow) based on historical weather data. The project includes data preprocessing, exploratory data analysis (EDA), feature engineering, class balancing, and model building using various machine learning algorithms.

## Dataset
- The dataset (`weatherHistory.csv`) contains weather data including temperature, humidity, wind speed, visibility, and precipitation type.
- Note: The dataset is proprietary and provided by the company, so it cannot be shared publicly.

## Libraries Used
- pandas
- numpy
- matplotlib
- seaborn
- plotly
- missingno
- scikit-learn
- imbalanced-learn (SMOTE)
- xgboost

## Steps Performed
1. **Data Loading and Exploration**
   - Checked dataset shape, missing values, and data types.
   - Visualized distributions of numerical features and precipitation types.

2. **Data Cleaning**
   - Handled missing values.
   - Converted date column to datetime and extracted month and hour.

3. **Feature Engineering**
   - Created sine and cosine components for wind bearing.
   - Scaled numerical features using `StandardScaler`.

4. **Class Balancing**
   - Applied SMOTE to balance precipitation classes.

5. **Model Building**
   - Logistic Regression
   - Random Forest Classifier
   - Support Vector Machine (SVM)
   - XGBoost Classifier

6. **Evaluation**
   - Accuracy, precision, recall, and F1-score calculated.
   - Confusion matrices visualized using `seaborn`.