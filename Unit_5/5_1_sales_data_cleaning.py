# Name: Kuljeet Choure
# Roll Number: RU-25-10712
# Unit: Unit 5
# Question Number: 5.1 - End-to-End Sales Data Cleaning & Aggregation

"""Demonstrates Pandas DataFrame cleaning (duplicate removal, median/mode
imputation), Series arithmetic and index alignment, loc/iloc filtering,
groupby aggregations, and descriptive statistics."""

import numpy as np
import pandas as pd


def build_raw_sales_dataframe() -> pd.DataFrame:
    """Build a 18-row sales DataFrame (16 unique + 2 duplicates) with intentional NaNs."""
    data = [
        {"Order_ID": "ORD101", "Date": "2026-01-05", "Region": "North", "Category": "Electronics", "Product": "Laptop", "Units_Sold": 3, "Unit_Price": 52000.0},
        {"Order_ID": "ORD102", "Date": "2026-01-07", "Region": "West", "Category": "Furniture", "Product": "Office Chair", "Units_Sold": 8, "Unit_Price": 6500.0},
        {"Order_ID": "ORD103", "Date": "2026-01-10", "Region": "South", "Category": "Electronics", "Product": "Monitor", "Units_Sold": np.nan, "Unit_Price": 14500.0},
        {"Order_ID": "ORD104", "Date": "2026-01-12", "Region": "East", "Category": "Stationery", "Product": "Printer Paper", "Units_Sold": 25, "Unit_Price": 320.0},
        {"Order_ID": "ORD105", "Date": "2026-01-15", "Region": np.nan, "Category": "Electronics", "Product": "Keyboard", "Units_Sold": 12, "Unit_Price": 1800.0},
        {"Order_ID": "ORD106", "Date": "2026-01-18", "Region": "North", "Category": "Furniture", "Product": "Study Desk", "Units_Sold": 4, "Unit_Price": np.nan},
        {"Order_ID": "ORD107", "Date": "2026-01-20", "Region": "West", "Category": "Stationery", "Product": "Marker Box", "Units_Sold": 18, "Unit_Price": 450.0},
        {"Order_ID": "ORD108", "Date": "2026-01-23", "Region": "South", "Category": np.nan, "Product": "Desk Lamp", "Units_Sold": 10, "Unit_Price": 1200.0},
        {"Order_ID": "ORD109", "Date": "2026-01-25", "Region": "North", "Category": "Electronics", "Product": "Wireless Mouse", "Units_Sold": 20, "Unit_Price": 799.0},
        {"Order_ID": "ORD110", "Date": "2026-01-28", "Region": "East", "Category": "Furniture", "Product": "Bookshelf", "Units_Sold": 5, "Unit_Price": 7200.0},
        {"Order_ID": "ORD111", "Date": "2026-02-02", "Region": "West", "Category": "Electronics", "Product": "Tablet", "Units_Sold": 6, "Unit_Price": 22000.0},
        {"Order_ID": "ORD112", "Date": "2026-02-04", "Region": "South", "Category": "Stationery", "Product": "Notebook Pack", "Units_Sold": np.nan, "Unit_Price": 280.0},
        {"Order_ID": "ORD113", "Date": "2026-02-08", "Region": "North", "Category": "Stationery", "Product": "Gel Pen Set", "Units_Sold": 30, "Unit_Price": 190.0},
        {"Order_ID": "ORD114", "Date": "2026-02-11", "Region": "East", "Category": "Electronics", "Product": "Headphones", "Units_Sold": 9, "Unit_Price": 2900.0},
        {"Order_ID": "ORD115", "Date": "2026-02-14", "Region": "South", "Category": "Furniture", "Product": "Conference Table", "Units_Sold": 2, "Unit_Price": 18500.0},
        {"Order_ID": "ORD116", "Date": "2026-02-17", "Region": "West", "Category": "Electronics", "Product": "SSD Drive", "Units_Sold": 14, "Unit_Price": np.nan},
        # 2 intentional duplicate rows
        {"Order_ID": "ORD101", "Date": "2026-01-05", "Region": "North", "Category": "Electronics", "Product": "Laptop", "Units_Sold": 3, "Unit_Price": 52000.0},
        {"Order_ID": "ORD107", "Date": "2026-01-20", "Region": "West", "Category": "Stationery", "Product": "Marker Box", "Units_Sold": 18, "Unit_Price": 450.0},
    ]
    return pd.DataFrame(data)


def main() -> None:
    """Run end-to-end Pandas data cleaning, arithmetic alignment, and aggregation."""
    raw_df = build_raw_sales_dataframe()
    print("=" * 74)
    print("         UNIT 5.1: END-TO-END SALES DATA CLEANING & AGGREGATION")
    print("=" * 74)
    print(f"Raw Shape              : {raw_df.shape}")
    print(f"Duplicate Rows Found   : {int(raw_df.duplicated().sum())}")
    print("\nMissing Values Before Cleaning:")
    print(raw_df.isna().sum())

    # 1. Remove duplicates
    df = raw_df.drop_duplicates().copy()

    # 2. Impute missing values using median (numeric) and mode (categorical)
    df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
    df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
    df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
    df["Category"] = df["Category"].fillna(df["Category"].mode()[0])

    print(f"\nCleaned Shape          : {df.shape}")
    print("Missing Values After Imputation:")
    print(df.isna().sum())

    # 3. Series arithmetic & explicit index-based data alignment
    gross_sales = df["Units_Sold"] * df["Unit_Price"]
    df["Total_Sales"] = gross_sales

    # Demonstrate index alignment with a Series indexed by Category mapped onto row index
    category_tax_rates = pd.Series(
        {"Electronics": 0.18, "Furniture": 0.12, "Stationery": 0.05},
        name="GST_Rate",
    )
    aligned_rates = df["Category"].map(category_tax_rates)
    aligned_rates.index = df.index
    df["Net_With_GST"] = (df["Total_Sales"] * (1.0 + aligned_rates)).round(2)

    # 4. Filtering via loc and iloc
    high_value_electronics = df.loc[
        (df["Category"] == "Electronics") & (df["Total_Sales"] >= 20000),
        ["Order_ID", "Region", "Product", "Units_Sold", "Unit_Price", "Total_Sales"],
    ]
    first_five_slice = df.iloc[:5, :6]

    print("\n--- Filter via .loc (Electronics with Total_Sales >= 20,000) ---")
    print(high_value_electronics.to_string(index=False))

    print("\n--- Positional Slice via .iloc[:5, :6] ---")
    print(first_five_slice.to_string(index=False))

    # 5. Grouped summaries (groupby + agg)
    region_summary = df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]).round(2)
    category_summary = df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]).round(2)

    print("\n--- Grouped Summary by Region ---")
    print(region_summary)

    print("\n--- Grouped Summary by Category ---")
    print(category_summary)

    print("\n--- Overall Descriptive Statistics (describe) ---")
    print(df[["Units_Sold", "Unit_Price", "Total_Sales", "Net_With_GST"]].describe().round(2))


if __name__ == "__main__":
    main()
