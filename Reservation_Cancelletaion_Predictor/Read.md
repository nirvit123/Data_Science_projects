# Hotel Booking Cancellation Prediction

## Project Overview
This project predicts whether a hotel booking will be **canceled** or **not canceled** using machine learning models. The dataset contains information about hotel reservations including guest details, booking dates, and room preferences.

---

## Dataset
- Source: Provided by on-job training company (private dataset, cannot be shared publicly)
- Features include:
  - `no_of_adults`, `no_of_children`, `no_of_weekend_nights`, `no_of_week_nights`
  - `market_segment_type`, `repeated_guest`, `lead_time`, `avg_price_per_room`
  - Other booking-related details
- Target variable: `booking_status` (`Canceled` or `Not_Canceled`)

---

## Data Preprocessing
- Checked for **missing values** and **duplicate rows**.
- Dropped irrelevant columns like `Booking_ID`.
- Converted categorical variables to numerical using **Label Encoding**.
- Standardized numerical columns using **StandardScaler**.
- Split data into **training (80%)** and **testing (20%)** sets.

---

## Exploratory Data Analysis (EDA)
- Visualized distribution of:
  - Number of adults, children, weekend nights, week nights
  - Lead time by booking status
  - Market segment types and repeated guests
- Correlation heatmap to analyze feature relationships with booking status.

---

## Machine Learning Models
Implemented and evaluated the following models:

1. **Logistic Regression**
   - Accuracy: 0.81
2. **Decision Tree Classifier**
   - Accuracy: 0.87
3. **Random Forest Classifier**
   - Accuracy: 0.90
4. **Tuned Random Forest (GridSearchCV)**
   - Best Parameters: `{'max_depth': None, 'min_samples_leaf': 1, 'min_samples_split': 2, 'n_estimators': 100}`
   - Accuracy: 0.91

**Evaluation Metrics**:
- Accuracy Score
- Confusion Matrix
- Classification Report (Precision, Recall, F1-score)

---

## Key Libraries
- `pandas`, `numpy` – Data manipulation and numerical operations
- `matplotlib`, `seaborn` – Data visualization
- `scikit-learn` – Preprocessing, model training, evaluation

---