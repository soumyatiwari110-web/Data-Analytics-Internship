"""
clean_data.py
Purpose: Reusable functions for cleaning the Superstore dataset
         (data type fixes, feature engineering, outlier detection).
"""

import pandas as pd


def fix_data_types(df):
    """
    Converts Order Date and Ship Date columns to proper datetime format.

    Parameters:
        df (pd.DataFrame): Raw dataset.

    Returns:
        pd.DataFrame: Dataset with corrected date columns.
    """
    df['Order Date'] = pd.to_datetime(df['Order Date'])
    df['Ship Date'] = pd.to_datetime(df['Ship Date'])
    return df


def add_features(df):
    """
    Adds new engineered features: Order Year, Order Month, Shipping Days.

    Parameters:
        df (pd.DataFrame): Dataset with datetime columns already fixed.

    Returns:
        pd.DataFrame: Dataset with new feature columns added.
    """
    df['Order Year'] = df['Order Date'].dt.year
    df['Order Month'] = df['Order Date'].dt.month_name()
    df['Shipping Days'] = (df['Ship Date'] - df['Order Date']).dt.days
    return df


def detect_outliers_iqr(df, column):
    """
    Detects outliers in a numerical column using the IQR method.

    Parameters:
        df (pd.DataFrame): Dataset to check.
        column (str): Column name to check for outliers.

    Returns:
        pd.DataFrame: Subset of rows considered outliers.
        float: Lower bound.
        float: Upper bound.
    """
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)
    IQR = Q3 - Q1
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR

    outliers = df[(df[column] < lower_bound) | (df[column] > upper_bound)]
    return outliers, lower_bound, upper_bound


def clean_dataset(df):
    """
    Runs the full cleaning pipeline: fix data types + add engineered features.

    Parameters:
        df (pd.DataFrame): Raw dataset.

    Returns:
        pd.DataFrame: Fully cleaned dataset.
    """
    df = fix_data_types(df)
    df = add_features(df)
    return df