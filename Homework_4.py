
import pandas as pd

# Try importing matplotlib, but handle if missing
try:
    import matplotlib.pyplot as plt
    MATPLOTLIB_AVAILABLE = True
except ModuleNotFoundError:
    print("Warning: matplotlib not installed. Plots will be skipped.")
    MATPLOTLIB_AVAILABLE = False

# =========================
# 1. Load CSV Dataset
# =========================
try:
    df = pd.read_csv("sales.csv")
    print("First 5 rows of sales dataset:")
    print(df.head())
except FileNotFoundError:
    print("Error: 'sales.csv' not found. Make sure the file exists in the working directory.")
    df = None

if df is not None:
    # =========================
    # 2. Clean the Data
    # =========================
    print("\nMissing Values in each column:")
    print(df.isnull().sum())

    # Fill missing numeric values with mean
    numeric_cols = df.select_dtypes(include='number').columns
    df[numeric_cols] = df[numeric_cols].fillna(df[numeric_cols].mean())

    # Remove duplicate rows
    df.drop_duplicates(inplace=True)
    print("\nAfter Cleaning:")
    print(df.info())

    # =========================
    # 3. Exploratory Data Analysis
    # =========================
    print("\nSummary Statistics:")
    print(df.describe())

    if "Sales" in df.columns:
        sorted_df = df.sort_values(by="Sales", ascending=False)
        print("\nTop Sales:")
        print(sorted_df.head())

        filtered_df = df[df["Sales"] > 500]
        print("\nFiltered Data (Sales > 500):")
        print(filtered_df)
    else:
        print("\n'Sales' column not found in the dataset.")

    # =========================
    # 4. Pivot Table & Visualization
    # =========================
    if "Region" in df.columns and "Sales" in df.columns:
        pivot = pd.pivot_table(df, values="Sales", index="Region", aggfunc="sum")
        print("\nPivot Table:")
        print(pivot)

        if MATPLOTLIB_AVAILABLE:
            pivot.plot(kind="bar", legend=False)
            plt.title("Total Sales by Region")
            plt.ylabel("Sales")
            plt.xlabel("Region")
            plt.tight_layout()
            plt.show()
        else:
            print("Skipping plot since matplotlib is not installed.")
    else:
        print("\nCannot create pivot table: 'Region' or 'Sales' column missing.")

    # =========================
    # 5. Combine Two Datasets
    # =========================
    try:
        df2 = pd.read_csv("customers.csv")
        print("\nFirst 5 rows of customers dataset:")
        print(df2.head())
    except FileNotFoundError:
        print("Error: 'customers.csv' not found. Merged dataset will be skipped.")
        df2 = None

    if df2 is not None:
        if "CustomerID" in df.columns and "CustomerID" in df2.columns:
            merged = pd.merge(df, df2, on="CustomerID", how="inner")
            print("\nMerged Dataset:")
            print(merged.head())
        else:
            print("\nCannot merge datasets: 'CustomerID' column missing in one of the files.")
