import pandas as pd
import os
from datetime import datetime

print("Pipeline started at:", datetime.now())


def load_data(raw_path):
    """Load raw CSV data"""
    df = pd.read_csv(raw_path, encoding='latin1')
    print(f"Data loaded: {df.shape[0]} rows, {df.shape[1]} columns")
    return df


def clean_data(df):
    """Clean the raw dataset"""
    df['Order Date'] = pd.to_datetime(df['Order Date'], format='mixed')
    df['Ship Date'] = pd.to_datetime(df['Ship Date'], format='mixed')
    df['Order Year'] = df['Order Date'].dt.year
    df['Order Month'] = df['Order Date'].dt.month_name()
    df['Shipping Days'] = (df['Ship Date'] - df['Order Date']).dt.days
    df = df.drop_duplicates()
    print("Data cleaned successfully.")
    return df

def save_processed_data(df, output_path):
    """Save cleaned data"""
    df.to_csv(output_path, index=False)
    print(f"Processed data saved to: {output_path}")


def calculate_kpis(df):
    """Calculate key business KPIs"""
    kpis = {
        'Total Sales': df['Sales'].sum(),
        'Total Orders': df['Order ID'].nunique(),
        'Total Profit': df['Profit'].sum(),
        'Total Customers': df['Customer ID'].nunique(),
        'Avg Order Value': df['Sales'].sum() / df['Order ID'].nunique()
    }
    kpi_df = pd.DataFrame(list(kpis.items()), columns=['KPI', 'Value'])
    print("KPIs calculated:")
    print(kpi_df)
    return kpi_df


def export_to_excel(df, kpi_df, excel_path):
    """Export processed data and KPIs to Excel with multiple sheets"""
    with pd.ExcelWriter(excel_path, engine='openpyxl') as writer:
        df.to_excel(writer, sheet_name='Cleaned_Data', index=False)
        kpi_df.to_excel(writer, sheet_name='KPIs', index=False)
        category_summary = df.groupby('Category')[['Sales', 'Profit']].sum().reset_index()
        category_summary.to_excel(writer, sheet_name='Category_Summary', index=False)
    print(f"Excel report exported to: {excel_path}")


if __name__ == "__main__":
    RAW_PATH = "../data/raw/Sample - Superstore.csv"
    PROCESSED_PATH = "../data/processed/Superstore_Cleaned.csv"
    EXCEL_PATH = "../reports/Superstore_Report.xlsx"

    df = load_data(RAW_PATH)
    df = clean_data(df)
    save_processed_data(df, PROCESSED_PATH)
    kpi_df = calculate_kpis(df)
    export_to_excel(df, kpi_df, EXCEL_PATH)

    print("\nPipeline completed successfully at:", datetime.now())