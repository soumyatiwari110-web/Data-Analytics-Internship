# 📊 ApexPlanet Data Analytics Internship — Task 1

## Foundational Setup & Exploratory Data Analysis (EDA)

### 📌 Project Overview
This project is Task 1 of my Data Analytics Internship at ApexPlanet Software Pvt. Ltd. It involves setting up a professional data analytics environment, cleaning a real-world retail dataset, and performing exploratory data analysis (EDA) to uncover business insights.

### 🎯 Objective
Set up environment, clean data, and perform exploratory analysis on the Superstore Sales Dataset to answer key business questions around sales, profit, and customer behavior.

### 🛠️ Tech Stack
Python, Pandas, NumPy, Matplotlib, Seaborn, Plotly, Jupyter Notebook, SQLAlchemy, Git, GitHub

### 📁 Dataset
Superstore Sales Dataset (Kaggle) — 9,994 retail orders with sales, profit, customer, and product details.

### 🔍 Key Business Insights
- Sales grew about 56% from 2015 to 2017.
- Sales peak in November due to holiday shopping.
- Furniture category has high sales but very low profit; Tables and Bookcases are operating at a loss.
- Discounts above 40% are strongly linked to losses.
- West region leads in both sales and profit.
- Consumer segment makes up 51.9% of all orders.

### 👤 Author
Soumya Tiwari — Data Analytics Intern @ ApexPlanet Software Pvt. Ltd.


---

## 📊 Task 2 — SQL for Data Extraction

### 📌 Objective
Master SQL queries for data extraction and analysis by integrating SQL with Python for automated business insights.

### 🛠️ What Was Done
- Set up a **SQLite database** and loaded the cleaned Superstore dataset into it
- Practiced SQL fundamentals: `SELECT`, `WHERE`, `ORDER BY`, `LIMIT`, `GROUP BY`, `HAVING`, `JOIN`
- Explored advanced SQL: **Subqueries**, **CTEs (WITH clause)**, **Window Functions (RANK)**, and **Views**
- Integrated Python with SQLite using **SQLAlchemy** and ran queries directly in Jupyter using `pandas.read_sql()`
- Answered **10 business questions** using SQL queries

### 🔍 Sample Business Questions Answered
- What are the top 5 products by sales?
- Which region has the highest profit margin?
- Which sub-categories are operating at a loss?
- Who are the repeat customers (more than 5 orders)?
- What is the year-over-year sales growth?

### 📁 Deliverables
- `notebooks/04_SQL.ipynb` — Python + SQL integration notebook
- `scripts/queries.sql` — All SQL queries used in this task
- `data/processed/superstore.db` — SQLite database

### 🛠️ Tech Stack Added
SQLite, SQLAlchemy



---

## 📈 Task 3 — Data Visualization & Dashboarding

### 📌 Objective
Build an interactive executive dashboard to visualize key business metrics from the Superstore Sales dataset.

### 🛠️ What Was Done
- Connected the cleaned dataset to **Power BI Desktop**
- Built an executive dashboard with:
  - 4 KPI Cards: Total Sales, Total Orders, Total Profit, Total Customers
  - Sales Trend line chart (Year-Month wise)
  - Category breakdown (donut chart)
  - Geographic map showing state-wise sales
  - Top 10 Products by Sales (bar chart)
  - Interactive filter panel (Region, Category, Date Range slicer)

### 📁 Deliverables
- `dashboards/Superstore_Dashboard.pbix` — Power BI dashboard file
- `images/dashboard_screenshot.png` — Dashboard preview screenshot

### 🛠️ Tech Stack Added
Power BI Desktop

> Note: Dashboard was built and saved as a `.pbix` file. Publishing to Power BI Service requires a work/school email account, which wasn't available; the dashboard file and screenshot are provided instead for full visibility.



# Task 4: Advanced Analytics & Statistical Modeling

## 📌 Objective
Apply statistical analysis and basic predictive modeling techniques on the Superstore Sales dataset to derive deeper, data-driven business insights.

## 📂 Notebook
`notebooks/05_Advanced_Analytics.ipynb`

## 🔍 What This Task Covers

### 1. Statistical Analysis
- Descriptive statistics (mean, median, mode, standard deviation, skewness) for Sales and Profit
- Hypothesis testing:
  - **T-test**: Compared average Sales between Consumer and Corporate segments
  - **Chi-square test**: Checked relationship between Segment and Category
- 95% Confidence Interval for mean Sales
- Statistical findings documented with business implications

### 2. Time Series Analysis
- Converted Order Date into time series format
- Resampled data to monthly sales
- Decomposed the series into **Trend, Seasonality, and Residuals**
- Built a simple **3-month Moving Average** forecast

### 3. Customer Segmentation (Clustering)
- Aggregated data at the customer level (Sales, Profit, Orders, Quantity)
- Scaled features using **StandardScaler**
- Determined optimal number of clusters using the **Elbow Method**
- Applied **K-Means Clustering** (K = 4)
- Visualized clusters in 2D using **PCA**
- Profiled each segment with business recommendations:
  - VIP / High-Value Customers
  - Frequent Bulk Buyers
  - Regular/Steady Customers
  - Low-Engagement/At-Risk Customers

### 4. Predictive Model
- Built a **Linear Regression** model to predict Sales
- Evaluated model performance using **R², MAE, and RMSE**
- Identified the **top 3 most important features** influencing predictions

## 🛠️ Tools & Libraries
- Python, Pandas, NumPy
- Matplotlib, Seaborn
- SciPy (statistical tests)
- Statsmodels (time series decomposition)
- Scikit-learn (clustering, regression)

## 💡 Key Insights
- Sales data is highly right-skewed, meaning a small number of large orders drive the average up.
- No statistically significant difference in sales between Consumer and Corporate segments.
- Customers can be grouped into 4 meaningful segments based on purchasing behavior.
- Sales is only weakly explained by Quantity, Discount, and Category alone (R² = 0.08), suggesting other factors (e.g., product-level details, seasonality) play a larger role.

## 🔗 Related
- [Task 3: Power BI Dashboard](./dashboards/Superstore_Dashboard.pbix)


# Task 5: Final Report, Automation & Presentation

## 📌 Objective
Consolidate the entire project into a polished executive report, automate the data pipeline, and finalize the repository for submission.

## 📂 Files
- `reports/Executive_Summary_Report.docx` / `.pdf` — 2-page business summary report
- `scripts/automate_pipeline.py` — automated data pipeline script
- `reports/Superstore_Report.xlsx` — automated Excel output (Cleaned Data, KPIs, Category Summary)

## 🔍 What This Task Covers

### 1. Executive Summary Report
A 2-page business report built directly from the project's findings:
- Executive summary of the full workflow (data cleaning → SQL → dashboard → statistics → clustering → prediction)
- Power BI dashboard screenshot
- Top 5 data-driven insights (sales trend, category profitability, discounting impact, customer segments, hypothesis test results)
- Key business metrics table (Total Sales, Orders, Profit, Customers)
- 4 actionable business recommendations

### 2. Automated Data Pipeline
A single Python script (`automate_pipeline.py`) that:
- Loads the raw Superstore CSV
- Cleans the data (datetime conversion, feature engineering: Order Year, Order Month, Shipping Days; removes duplicates)
- Saves the processed dataset to `data/processed/`
- Calculates key KPIs (Total Sales, Orders, Profit, Customers, Avg Order Value)
- Exports the cleaned data, KPIs, and a category-wise summary into a multi-sheet Excel report (`Superstore_Report.xlsx`)

**Run the pipeline:**
```bash
cd scripts
python automate_pipeline.py
```

### 3. Final Submission
- Repository cleaned and finalized with a complete `requirements.txt`
- Final commit tagged as **v1.0.0**

## 🛠️ Tools & Libraries
- Python, Pandas
- OpenPyXL (Excel export)
- python-docx (report generation)

## 🔗 Related
- [Task 3: Power BI Dashboard](./dashboards/Superstore_Dashboard.pbix)
- [Task 4: Advanced Analytics Notebook](./notebooks/05_Advanced_Analytics.ipynb)