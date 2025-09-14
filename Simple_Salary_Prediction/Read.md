# NYC Job Salary Prediction

## Project Overview
This project predicts minimum and maximum salary ranges for NYC job postings using metadata, work hours, location, and textual features (job description, skills, qualifications).

## Dataset
- `Jobs_NYC_Postings.csv`: Job metadata, salary info, work location, descriptions, skills.
- `cleaned_hours_data.csv`: Processed work hours for salary normalization.

## Features
- Normalized salary (`Normalized_Salary_From`, `Normalized_Salary_To`, `Normalized_Salary_Avg`)
- Posting month, days until deadline
- Borough mapping from work locations
- PCA-reduced BERT embeddings from:
  - `Job Description`
  - `Preferred Skills`
  - `Minimum Qual Requirements`

## Modeling
- **Algorithm:** XGBoost Regressor
- **Targets:** Minimum and maximum salary
- **Evaluation Metrics:** MAE, RMSE, R², Accuracy
- **Performance:**
  - Min Salary: MAE $3,354 | RMSE $4,945 | R² 0.9665 | Accuracy 95.20%
  - Max Salary: MAE $3,320 | RMSE $4,855 | R² 0.9857 | Accuracy 96.55%

## Exploratory Data Analysis
- Salary distributions by borough and frequency
- Top 10 work locations with highest and lowest average salaries
- Boxplots for salary distribution by borough