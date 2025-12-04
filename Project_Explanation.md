# Project Report: Cybersecurity Incident Analysis

**Project by: Franz**
**Date: October 20, 2025**

---

## Page 1: Project Overview & Data Mining Techniques

### 1. Project Objective

The primary objective of this project is to analyze a dataset of cybersecurity incidents to uncover actionable insights and build a predictive model. By examining historical data on data breaches and cyber attacks, we aim to:
1.  **Identify Trends:** Determine the most common attack vectors, the industries most frequently targeted, and the evolution of threats over time.
2.  **Quantify Impact:** Understand the financial and operational impact of different types of incidents.
3.  **Predict Financial Loss:** Develop a machine learning model to estimate the potential financial impact of a future cybersecurity incident based on its characteristics.

This analysis provides a data-driven foundation for organizations to prioritize security investments, assess risk, and improve their defensive posture.

### 2. The Dataset

The analysis is based on the "Cybersecurity Incidents and Data Breaches 2024" dataset. This dataset contains records of various security incidents, with key attributes including:
- **Organization & Industry:** The name of the affected entity and its sector (e.g., Healthcare, Finance).
- **Attack Type:** The method used by attackers (e.g., Ransomware, Phishing, Malware).
- **Date Reported:** The timestamp of when the incident was disclosed.
- **Incident Severity:** A categorical rating of the incident's severity (e.g., Low, Medium, High, Critical).
- **Financial Impact (Million USD):** The estimated financial loss in millions of dollars, which serves as our target for prediction.

### 3. Data Mining Techniques Applied

Data mining is the process of discovering patterns and valuable information from large datasets. In this project, we applied several key techniques:

#### a) Data Preprocessing and Cleaning
This is the foundational step to ensure data quality.
- **Handling Missing Values:** We identified and imputed missing data, for instance, by filling gaps in financial impact data with the median value to avoid skewing the distribution.
- **Type Conversion:** Ensured data was in the correct format for analysis, such as converting the `Date_Reported` column from a text string to a proper datetime object.
- **Feature Encoding:** Machine learning models require numerical input. We converted categorical text data (like `Attack_Type` and `Industry`) into a numerical format using **One-Hot Encoding**. This creates new binary columns for each category, allowing the model to process them without assuming an incorrect ordinal relationship.

#### b) Exploratory Data Analysis (EDA)
EDA was performed to visually explore the data and uncover initial insights.
- **Distribution Analysis:** We used **histograms** and **bar charts** to visualize the frequency of different attack types, the number of incidents per industry, and the distribution of financial impacts.
- **Correlation Analysis:** A **heatmap** was generated to visualize the correlation between different numerical features. This helped us understand which variables had the strongest relationships with each other and with the financial impact.
- **Key Insight Example:** Through EDA, we might discover that "Ransomware" attacks, while not the most frequent, consistently lead to the highest financial impact, or that the "Healthcare" industry is disproportionately targeted.

#### c) Predictive Modeling
The core of our data mining effort was to build a model to predict financial loss.
- **Model Selection:** We chose a **Random Forest Regressor**, which is an ensemble learning method known for its high accuracy and ability to handle complex, non-linear relationships.
- **Training & Testing:** The dataset was split into a **training set (80%)** and a **testing set (20%)**. The model learns patterns from the training data, and its performance is then evaluated on the unseen testing data.
- **Model Evaluation:** We used standard regression metrics to assess the model's accuracy:
    - **R-squared (R²):** Measures the proportion of the variance in the financial impact that is predictable from the input features.
    - **Mean Absolute Error (MAE):** Shows the average absolute difference between the predicted and actual financial impact.
    - **Root Mean Squared Error (RMSE):** A measure of the average magnitude of the errors, giving higher weight to larger errors.

#### d) Feature Importance
After training the model, we analyzed its internal structure to determine which factors were most influential in predicting financial impact. The Random Forest model provides a "feature importance" score for each input variable, telling us, for example, whether the `Attack_Type` is more critical than the `Industry` in determining the cost of a breach.

---

## Page 2: Data Warehousing Techniques & Conclusion

### 4. Data Warehousing Techniques Applied

While data mining focuses on finding patterns, data warehousing is about structuring data for efficient analysis and business intelligence. We simulated a data warehousing environment to demonstrate how this data could be used for robust reporting.

#### a) Dimensional Modeling (Star Schema)
We designed and implemented a **Star Schema**, a classic data warehouse modeling approach that is optimized for querying and reporting. It consists of:
- **One Fact Table (`FactIncidents`):** This central table contains the core quantitative measures (the "facts") of the business process, such as `financial_impact_musd` and `incident_severity`. It also contains foreign keys that link to the dimension tables.
- **Multiple Dimension Tables (`DimDate`, `DimIndustry`, `DimAttackType`, `DimOrg`):** These smaller tables surround the fact table and contain descriptive, categorical attributes (the "dimensions"). For example, `DimIndustry` holds the names of all industries, while `DimDate` breaks down dates into year, month, quarter, and day of the week.

This structure is highly efficient for analytical queries because it minimizes complex joins and allows for easy aggregation.

#### b) ETL (Extract, Transform, Load)
We performed a lightweight ETL process to populate our star schema:
1.  **Extract:** The data was extracted from the initial cleaned Pandas DataFrame.
2.  **Transform:** We transformed the data to fit the star schema model. This involved:
    - Creating **surrogate keys** (simple integer primary keys) for each dimension table (e.g., `industry_key`, `attack_type_key`).
    - Mapping the descriptive values in the main DataFrame to their corresponding surrogate keys.
    - Separating the measures (facts) from the descriptive attributes (dimensions).
3.  **Load:** The transformed data was loaded into tables within an in-memory analytical database engine, **DuckDB**.

#### c) OLAP (Online Analytical Processing)
With the data warehouse in place, we performed several **OLAP-style queries**. These are complex analytical queries that aggregate large amounts of data quickly.
- **Roll-up:** We aggregated data to a higher level of summarization. For example, we calculated the *total financial impact per industry* by summing up all incidents within each industry.
- **Slice:** We filtered the data to look at a specific "slice" of the data cube. For example, we analyzed the *average incident severity for 'Ransomware' attacks specifically within the 'Finance' industry*.
- **Trend Analysis:** By joining with the `DimDate` table, we were able to aggregate results by month and year to analyze trends over time, such as whether the financial impact of attacks is increasing.

### 5. Technology Stack Summary

- **Core Language:** Python
- **Data Manipulation & Analysis:** Pandas, NumPy
- **Data Visualization:** Matplotlib, Seaborn
- **Machine Learning:** Scikit-learn (for `RandomForestRegressor`, `train_test_split`)
- **In-Memory Data Warehouse:** DuckDB (for OLAP queries)

### 6. Conclusion & Key Insights

This project successfully demonstrates a complete data analysis pipeline, from raw data to predictive modeling and business intelligence.

- **From a Data Mining perspective,** we identified key risk factors and developed a model capable of estimating the financial ramifications of cyber incidents, providing a valuable tool for proactive risk management.
- **From a Data Warehousing perspective,** we showed how to structure the data into a robust star schema, enabling efficient and powerful analytical queries that can support strategic decision-making and reporting for stakeholders.

By combining these two disciplines, we have turned a simple dataset of incidents into a source of strategic intelligence.
