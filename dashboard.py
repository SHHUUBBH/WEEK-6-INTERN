"""
Week 6: Data Visualization Mastery with Seaborn
Project: Interactive Sales Dashboard

This script creates a static and interactive sales dashboard
using Seaborn, Matplotlib, and Plotly.
"""

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import plotly.express as px


# -------------------------------
# Configuration & Styling
# -------------------------------

def set_visual_style() -> None:
    """Set global visualization style."""
    sns.set_theme(style="whitegrid", palette="deep")
    plt.rcParams["figure.figsize"] = (8, 5)


# -------------------------------
# Data Loading
# -------------------------------

def load_sales_data(file_path: str) -> pd.DataFrame:
    """
    Load and preprocess sales data.

    Args:
        file_path (str): Path to sales CSV file.

    Returns:
        pd.DataFrame: Cleaned sales DataFrame.
    """
    df = pd.read_csv(file_path)
    df["Date"] = pd.to_datetime(df["Date"])
    return df


# -------------------------------
# Static Dashboard (Seaborn)
# -------------------------------

def create_static_dashboard(df: pd.DataFrame) -> None:
    """
    Create a static dashboard using Seaborn and Matplotlib.

    Args:
        df (pd.DataFrame): Sales dataset.
    """
    fig, axes = plt.subplots(2, 2, figsize=(12, 8))

    sns.boxplot(data=df, x="Region", y="Total_Sales", ax=axes[0, 0], hue="Region")
    axes[0, 0].set_title("Sales Distribution by Region")

    sns.violinplot(data=df, x="Product", y="Total_Sales", ax=axes[0, 1], hue="Product")
    axes[0, 1].set_title("Sales Distribution by Product")

    sns.histplot(df["Total_Sales"], kde=True, ax=axes[1, 0], color="red")
    axes[1, 0].set_title("Order Value Distribution")

    sns.barplot(data=df, x="Region", y="Total_Sales", ax=axes[1, 1], hue="Region")
    axes[1, 1].set_title("Total Sales by Region")

    fig.suptitle("Sales Dashboard Overview", fontsize=16)
    plt.tight_layout()
    plt.show()


# -------------------------------
# Interactive Dashboard (Plotly)
# -------------------------------

def create_interactive_dashboard(df: pd.DataFrame) -> None:
    """
    Create an interactive sales trend dashboard using Plotly.

    Args:
        df (pd.DataFrame): Sales dataset.
    """
    fig = px.line(
        df,
        x="Date",
        y="Total_Sales",
        color="Region",
        title="Interactive Sales Trend by Region",
        markers=True
    )

    fig.update_layout(
        xaxis_title="Date",
        yaxis_title="Total Sales",
        template="plotly_white"
    )

    fig.show()


# -------------------------------
# Main Execution
# -------------------------------

def main() -> None:
    """Main function to run the dashboard."""
    set_visual_style()
    sales_df = load_sales_data("data/sales_data.csv")

    create_static_dashboard(sales_df)
    create_interactive_dashboard(sales_df)


if __name__ == "__main__":
    main()
