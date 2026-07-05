"""
load_data.py
Purpose: Reusable function to load the Superstore dataset from raw data folder.
"""

import pandas as pd


def load_raw_data(filepath='../data/raw/Sample - Superstore.csv'):
    """
    Loads the raw Superstore dataset.

    Parameters:
        filepath (str): Path to the raw CSV file.

    Returns:
        pd.DataFrame: Loaded dataset.
    """
    df = pd.read_csv(filepath, encoding='latin1')
    return df


def load_cleaned_data(filepath='../data/processed/Superstore_Cleaned.csv'):
    """
    Loads the cleaned/processed Superstore dataset with datetime columns fixed.

    Parameters:
        filepath (str): Path to the cleaned CSV file.

    Returns:
        pd.DataFrame: Loaded and datetime-corrected dataset.
    """
    df = pd.read_csv(filepath)
    df['Order Date'] = pd.to_datetime(df['Order Date'])
    df['Ship Date'] = pd.to_datetime(df['Ship Date'])
    return df