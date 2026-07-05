"""
helper.py
Purpose: General utility/helper functions used across the project.
"""

import pandas as pd


def get_top_n(df, group_col, value_col, n=10, ascending=False):
    """
    Returns the top N rows after grouping and summing a value column.

    Parameters:
        df (pd.DataFrame): Dataset to analyze.
        group_col (str): Column to group by (e.g., 'Customer Name', 'Product Name').
        value_col (str): Column to sum (e.g., 'Sales', 'Profit').
        n (int): Number of top rows to return. Default is 10.
        ascending (bool): Sort order. Default False (highest first).

    Returns:
        pd.DataFrame: Top N grouped results.
    """
    result = (
        df.groupby(group_col)[value_col]
        .sum()
        .sort_values(ascending=ascending)
        .head(n)
        .reset_index()
    )
    return result


def calculate_kpis(df):
    """
    Calculates key business KPIs from the dataset.

    Parameters:
        df (pd.DataFrame): Cleaned dataset with 'Sales', 'Profit', 'Order ID' columns.

    Returns:
        dict: Dictionary containing Total Sales, Total Profit,
              Profit Margin %, and Average Order Value.
    """
    total_sales = df['Sales'].sum()
    total_profit = df['Profit'].sum()
    profit_margin = (total_profit / total_sales) * 100
    avg_order_value = df.groupby('Order ID')['Sales'].sum().mean()

    kpis = {
        'Total Sales': round(total_sales, 2),
        'Total Profit': round(total_profit, 2),
        'Profit Margin %': round(profit_margin, 2),
        'Average Order Value': round(avg_order_value, 2)
    }
    return kpis