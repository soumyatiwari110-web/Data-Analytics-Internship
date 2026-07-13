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