"""
visualization.py
Purpose: Reusable plotting functions for EDA on the Superstore dataset.
"""

import matplotlib.pyplot as plt
import seaborn as sns


def plot_yearly_sales(df):
    """
    Plots total sales trend by year.

    Parameters:
        df (pd.DataFrame): Cleaned dataset with 'Order Year' and 'Sales' columns.
    """
    yearly_sales = df.groupby('Order Year')['Sales'].sum().reset_index()

    plt.figure(figsize=(10, 6))
    plt.plot(yearly_sales['Order Year'], yearly_sales['Sales'],
              marker='o', linewidth=2.5, color='#2E86AB')
    plt.title('Yearly Sales Trend', fontsize=16, fontweight='bold')
    plt.xlabel('Year', fontsize=12)
    plt.ylabel('Total Sales ($)', fontsize=12)
    plt.xticks(yearly_sales['Order Year'])
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()


def plot_category_sales_profit(df):
    """
    Plots total Sales and Profit side-by-side for each Category.

    Parameters:
        df (pd.DataFrame): Cleaned dataset with 'Category', 'Sales', 'Profit' columns.
    """
    category_data = df.groupby('Category')[['Sales', 'Profit']].sum().reset_index()

    fig, axes = plt.subplots(1, 2, figsize=(14, 6))

    axes[0].bar(category_data['Category'], category_data['Sales'], color='#2E86AB')
    axes[0].set_title('Total Sales by Category', fontsize=14, fontweight='bold')
    axes[0].tick_params(axis='x', rotation=15)

    axes[1].bar(category_data['Category'], category_data['Profit'], color='#F18F01')
    axes[1].set_title('Total Profit by Category', fontsize=14, fontweight='bold')
    axes[1].tick_params(axis='x', rotation=15)

    plt.tight_layout()
    plt.show()


def plot_discount_vs_profit(df):
    """
    Plots a scatter plot showing the relationship between Discount and Profit.

    Parameters:
        df (pd.DataFrame): Cleaned dataset with 'Discount' and 'Profit' columns.
    """
    plt.figure(figsize=(10, 6))
    plt.scatter(df['Discount'], df['Profit'], alpha=0.4, color='#E63946', s=20)
    plt.title('Discount vs Profit Relationship', fontsize=16, fontweight='bold')
    plt.xlabel('Discount Rate', fontsize=12)
    plt.ylabel('Profit ($)', fontsize=12)
    plt.axhline(y=0, color='black', linewidth=1, linestyle='--')
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()


def plot_correlation_heatmap(df, columns):
    """
    Plots a correlation heatmap for selected numerical columns.

    Parameters:
        df (pd.DataFrame): Dataset.
        columns (list): List of numerical column names to include.
    """
    correlation_matrix = df[columns].corr()

    plt.figure(figsize=(9, 7))
    sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', fmt='.2f',
                linewidths=0.5, vmin=-1, vmax=1, center=0)
    plt.title('Correlation Heatmap of Key Metrics', fontsize=16, fontweight='bold')
    plt.tight_layout()
    plt.show()