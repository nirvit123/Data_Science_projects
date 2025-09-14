# Solar Projects Clustering & Mapping

## Project Overview
This project analyzes a statewide solar projects dataset to identify high-potential areas for solar energy development. The analysis includes data cleaning, exploratory data analysis (EDA), feature engineering, clustering, and geospatial visualization using Python.

The final deliverable is an **interactive map** showing city clusters based on solar metrics, helping stakeholders identify zones of high solar energy production, high ROI, or growth potential.

---

## Dataset
- The dataset contains solar project data provided by [Your Company/Organization].
- Features include:
  - `Project ID`, `City/Town`, `County`, `Utility`
  - `PV System Size (kWac/dc)`, `Estimated Annual PV Energy Production (kWh)`
  - `Interconnection Date`, `Data Through Date`, and more.
- Note: Due to privacy, the dataset is **not included** in this repository.

---

## Key Steps

### 1. Data Extraction & Cleaning
- Extracted data from a ZIP file.
- Converted date columns to `datetime`.
- Standardized string columns and filled missing values.
- Dropped irrelevant columns like `Division`, `Substation`, and `Energy Storage System Size (kWac)`.

### 2. Exploratory Data Analysis (EDA)
- Top cities, counties, and utilities by number of projects.
- Yearly solar energy production trends.
- Top developers by number of projects.
- Visualization using `matplotlib` and `seaborn`.

### 3. Feature Engineering
- Aggregated data by city:
  - `Total Energy Production`
  - `Average PV System Size`
  - `Number of Projects`
- Applied **log transformation** for skewed features.

### 4. Clustering
- Used **KMeans clustering** to segment cities based on solar metrics.
- Determined optimal number of clusters using **Elbow Method**.
- Evaluated clusters using **Silhouette Score**.

### 5. Geospatial Mapping
- Geocoded top cities using `geopy`.
- Visualized clusters on an **interactive Folium map** with color-coded zones:
  - **Red:** Low Potential Zone
  - **Orange:** High ROI Zone
  - **Green:** Emerging Growth Zone
  - **Blue:** High-Capacity, Low Utilization

---

## Insights
- Certain cities like Brooklyn, Staten Island, and Bronx are **high energy production zones**.
- Developers and utilities show varying contributions to energy output.
- Clustering reveals regions with **high potential, high ROI, or under-utilization**, useful for strategic planning.

---