"""
=============================================================================
Project Name   : Sales Data Analysis
Week           : Week 3 - Introduction to Data Analysis - Working with Real Data
Internship     : Developers Arena Python Internship
Description    : Loads the sales CSV dataset using pandas, explores its
                 structure, checks and cleans duplicates/missing values,
                 computes key sales metrics, and generates a formatted report.
=============================================================================
"""

from pathlib import Path
import sys
import pandas as pd


# Define file paths relative to this script's directory so the script runs
# reliably regardless of the current working directory.
BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "sales_data.csv"
REPORT_FILE = BASE_DIR / "analysis_report.md"


def load_data(file_path: Path) -> pd.DataFrame:
    """
    Day 1: Setup & Load Data
    Reads the sales CSV dataset into a pandas DataFrame and previews the top rows.
    """
    print("=" * 70)
    print("STEP 1 (DAY 1): LOADING SALES DATASET")
    print("=" * 70)

    if not file_path.exists():
        raise FileNotFoundError(f"Dataset not found at: {file_path}")

    # Load CSV file into a pandas DataFrame (Excel-like tabular structure)
    df = pd.read_csv(file_path)
    print(f"Successfully loaded dataset from: {file_path.name}")
    print("\nFirst 5 rows of the raw dataset:")
    print(df.head().to_string(index=False))
    print()
    return df


def explore_data(df: pd.DataFrame) -> dict:
    """
    Day 2: Explore Data
    Inspects dataset dimensions, column names, data types, missing values,
    duplicate records, and basic summary statistics.
    """
    print("=" * 70)
    print("STEP 2 (DAY 2): EXPLORING DATASET STRUCTURE & QUALITY")
    print("=" * 70)

    rows, cols = df.shape
    missing_by_col = df.isna().sum()
    total_missing = int(missing_by_col.sum())
    duplicate_count = int(df.duplicated().sum())

    print(f"Dataset Shape      : {rows} rows x {cols} columns")
    print(f"Column Names       : {', '.join(df.columns)}")

    print("\nColumn Data Types:")
    for col, dtype in df.dtypes.items():
        print(f"  - {col:<14}: {dtype}")

    print("\nMissing Values Per Column:")
    for col, count in missing_by_col.items():
        print(f"  - {col:<14}: {count}")

    print(f"\nTotal Missing Cells: {total_missing}")
    print(f"Duplicate Rows     : {duplicate_count}")

    print("\nSummary Statistics (Numerical Columns):")
    print(df.describe().round(2).to_string())
    print()

    return {
        "raw_rows": rows,
        "raw_cols": cols,
        "raw_missing": total_missing,
        "duplicate_count": duplicate_count,
    }


def clean_data(df: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    """
    Day 3: Clean Data
    Removes duplicate rows, trims whitespace, handles missing values,
    validates Total_Sales consistency, and standardizes data types.
    """
    print("=" * 70)
    print("STEP 3 (DAY 3): CLEANING & VALIDATING DATA")
    print("=" * 70)

    # Work on a copy to preserve the original raw DataFrame
    cleaned_df = df.copy()

    # 1. Strip accidental leading/trailing whitespace from text columns
    for col in ("Product", "Customer_ID", "Region"):
        if col in cleaned_df.columns:
            cleaned_df[col] = cleaned_df[col].astype("string").str.strip()

    # 2. Remove exact duplicate rows
    before_dedup = len(cleaned_df)
    cleaned_df = cleaned_df.drop_duplicates().reset_index(drop=True)
    duplicates_removed = before_dedup - len(cleaned_df)

    # 3. Parse Date column as datetime for chronological analysis
    cleaned_df["Date"] = pd.to_datetime(cleaned_df["Date"], errors="coerce")

    # 4. Handle missing numerical values appropriately
    # Impute Quantity from Total_Sales / Price if possible, otherwise median
    qty_missing_mask = (
        cleaned_df["Quantity"].isna()
        & cleaned_df["Total_Sales"].notna()
        & cleaned_df["Price"].notna()
        & (cleaned_df["Price"] > 0)
    )
    qty_imputed = int(qty_missing_mask.sum())
    cleaned_df.loc[qty_missing_mask, "Quantity"] = (
        cleaned_df.loc[qty_missing_mask, "Total_Sales"] / cleaned_df.loc[qty_missing_mask, "Price"]
    )
    if cleaned_df["Quantity"].isna().any():
        qty_imputed += int(cleaned_df["Quantity"].isna().sum())
        cleaned_df["Quantity"] = cleaned_df["Quantity"].fillna(cleaned_df["Quantity"].median())

    # Impute Price from Total_Sales / Quantity if possible, otherwise median
    price_missing_mask = (
        cleaned_df["Price"].isna()
        & cleaned_df["Total_Sales"].notna()
        & cleaned_df["Quantity"].notna()
        & (cleaned_df["Quantity"] > 0)
    )
    price_imputed = int(price_missing_mask.sum())
    cleaned_df.loc[price_missing_mask, "Price"] = (
        cleaned_df.loc[price_missing_mask, "Total_Sales"] / cleaned_df.loc[price_missing_mask, "Quantity"]
    )
    if cleaned_df["Price"].isna().any():
        price_imputed += int(cleaned_df["Price"].isna().sum())
        cleaned_df["Price"] = cleaned_df["Price"].fillna(cleaned_df["Price"].median())

    # Impute Total_Sales using Quantity * Price where missing
    sales_missing_mask = (
        cleaned_df["Total_Sales"].isna()
        & cleaned_df["Quantity"].notna()
        & cleaned_df["Price"].notna()
    )
    sales_imputed = int(sales_missing_mask.sum())
    cleaned_df.loc[sales_missing_mask, "Total_Sales"] = (
        cleaned_df.loc[sales_missing_mask, "Quantity"] * cleaned_df.loc[sales_missing_mask, "Price"]
    )

    # 5. Fill missing categorical Region values with 'Unknown'
    region_filled = int(cleaned_df["Region"].isna().sum())
    cleaned_df["Region"] = cleaned_df["Region"].fillna("Unknown")

    # 6. Drop any rows missing essential identifiers or invalid non-positive values
    before_drop = len(cleaned_df)
    cleaned_df = cleaned_df.dropna(subset=["Date", "Product", "Customer_ID", "Quantity", "Price", "Total_Sales"])
    cleaned_df = cleaned_df[(cleaned_df["Quantity"] > 0) & (cleaned_df["Price"] > 0) & (cleaned_df["Total_Sales"] > 0)]
    rows_dropped = before_drop - len(cleaned_df)

    # 7. Standardize data types and verify Total_Sales == Quantity * Price
    cleaned_df["Quantity"] = cleaned_df["Quantity"].astype(int)
    cleaned_df["Price"] = cleaned_df["Price"].astype(float)
    cleaned_df["Total_Sales"] = cleaned_df["Total_Sales"].astype(float)

    mismatch_count = int((cleaned_df["Total_Sales"] != cleaned_df["Quantity"] * cleaned_df["Price"]).sum())

    print(f"1. Duplicates removed         : {duplicates_removed} row(s)")
    print(f"2. Quantity values imputed    : {qty_imputed}")
    print(f"3. Price values imputed       : {price_imputed}")
    print(f"4. Total_Sales values imputed : {sales_imputed}")
    print(f"5. Region values filled       : {region_filled}")
    print(f"6. Invalid/incomplete dropped : {rows_dropped}")
    print(f"7. Price*Quantity mismatches  : {mismatch_count}")
    print(f"8. Final clean row count      : {len(cleaned_df)} rows")
    print(f"9. Remaining missing cells    : {int(cleaned_df.isna().sum().sum())}")
    print()

    cleaning_summary = {
        "duplicates_removed": duplicates_removed,
        "qty_imputed": qty_imputed,
        "price_imputed": price_imputed,
        "sales_imputed": sales_imputed,
        "region_filled": region_filled,
        "rows_dropped": rows_dropped,
        "mismatch_count": mismatch_count,
        "clean_rows": len(cleaned_df),
    }
    return cleaned_df, cleaning_summary


def analyze_sales(df: pd.DataFrame) -> dict:
    """
    Day 4: Analyze Sales
    Calculates core sales metrics (total revenue, average, max, min, units sold),
    best-selling products, regional performance, and monthly revenue trends.
    """
    print("=" * 70)
    print("STEP 4 (DAY 4): ANALYZING SALES METRICS")
    print("=" * 70)

    # Overall revenue and order value metrics
    total_revenue = float(df["Total_Sales"].sum())
    average_order_value = float(df["Total_Sales"].mean())
    median_order_value = float(df["Total_Sales"].median())
    highest_order_sale = float(df["Total_Sales"].max())
    lowest_order_sale = float(df["Total_Sales"].min())

    # Volume and pricing metrics
    total_units_sold = int(df["Quantity"].sum())
    total_orders = int(len(df))
    unique_customers = int(df["Customer_ID"].nunique())
    avg_unit_price = float(df["Price"].mean())

    # Details of highest and lowest individual sales
    highest_row = df.loc[df["Total_Sales"].idxmax()]
    lowest_row = df.loc[df["Total_Sales"].idxmin()]

    # Product performance summary
    product_summary = (
        df.groupby("Product", as_index=False)
        .agg(
            Orders=("Customer_ID", "count"),
            Units_Sold=("Quantity", "sum"),
            Avg_Price=("Price", "mean"),
            Total_Revenue=("Total_Sales", "sum"),
            Avg_Order_Value=("Total_Sales", "mean"),
        )
        .sort_values(by="Total_Revenue", ascending=False)
        .reset_index(drop=True)
    )

    best_product_by_revenue = product_summary.iloc[0]
    best_product_by_units = product_summary.sort_values(by="Units_Sold", ascending=False).iloc[0]

    # Regional performance summary
    region_summary = (
        df.groupby("Region", as_index=False)
        .agg(
            Orders=("Customer_ID", "count"),
            Units_Sold=("Quantity", "sum"),
            Total_Revenue=("Total_Sales", "sum"),
            Avg_Order_Value=("Total_Sales", "mean"),
        )
        .sort_values(by="Total_Revenue", ascending=False)
        .reset_index(drop=True)
    )

    # Monthly sales trend summary
    df_with_month = df.copy()
    df_with_month["Month"] = df_with_month["Date"].dt.to_period("M").astype(str)
    monthly_summary = (
        df_with_month.groupby("Month", as_index=False)
        .agg(
            Orders=("Customer_ID", "count"),
            Units_Sold=("Quantity", "sum"),
            Total_Revenue=("Total_Sales", "sum"),
        )
        .sort_values(by="Month")
        .reset_index(drop=True)
    )

    return {
        "date_start": df["Date"].min().strftime("%Y-%m-%d"),
        "date_end": df["Date"].max().strftime("%Y-%m-%d"),
        "total_orders": total_orders,
        "unique_customers": unique_customers,
        "total_units_sold": total_units_sold,
        "total_revenue": total_revenue,
        "average_order_value": average_order_value,
        "median_order_value": median_order_value,
        "avg_unit_price": avg_unit_price,
        "highest_order_sale": highest_order_sale,
        "highest_order_customer": highest_row["Customer_ID"],
        "highest_order_product": highest_row["Product"],
        "highest_order_date": highest_row["Date"].strftime("%Y-%m-%d"),
        "lowest_order_sale": lowest_order_sale,
        "lowest_order_customer": lowest_row["Customer_ID"],
        "lowest_order_product": lowest_row["Product"],
        "lowest_order_date": lowest_row["Date"].strftime("%Y-%m-%d"),
        "best_product_rev_name": best_product_by_revenue["Product"],
        "best_product_rev_amount": float(best_product_by_revenue["Total_Revenue"]),
        "best_product_units_name": best_product_by_units["Product"],
        "best_product_units_count": int(best_product_by_units["Units_Sold"]),
        "product_summary": product_summary,
        "region_summary": region_summary,
        "monthly_summary": monthly_summary,
    }


def display_console_report(metrics: dict) -> None:
    """
    Day 5: Create Report (Console Output)
    Prints a cleanly formatted summary report with key metrics and breakdowns.
    """
    print(f"Period Analyzed          : {metrics['date_start']} to {metrics['date_end']}")
    print(f"Total Clean Orders       : {metrics['total_orders']} ({metrics['unique_customers']} unique customers)")
    print(f"Total Units Sold         : {metrics['total_units_sold']}")
    print(f"Total Revenue            : ₹{metrics['total_revenue']:,.2f}")
    print(f"Average Order Value      : ₹{metrics['average_order_value']:,.2f}")
    print(f"Median Order Value       : ₹{metrics['median_order_value']:,.2f}")
    print(
        f"Highest Single Sale      : ₹{metrics['highest_order_sale']:,.2f} "
        f"({metrics['highest_order_customer']} - {metrics['highest_order_product']} on {metrics['highest_order_date']})"
    )
    print(
        f"Lowest Single Sale       : ₹{metrics['lowest_order_sale']:,.2f} "
        f"({metrics['lowest_order_customer']} - {metrics['lowest_order_product']} on {metrics['lowest_order_date']})"
    )
    print(
        f"Best Product (Revenue)   : {metrics['best_product_rev_name']} "
        f"(₹{metrics['best_product_rev_amount']:,.2f})"
    )
    print(
        f"Best Product (Units Sold): {metrics['best_product_units_name']} "
        f"({metrics['best_product_units_count']} units)"
    )

    print("\n--- Product Performance Breakdown ---")
    prod_display = metrics["product_summary"].copy()
    prod_display["Avg_Price"] = prod_display["Avg_Price"].map(lambda x: f"₹{x:,.2f}")
    prod_display["Total_Revenue"] = prod_display["Total_Revenue"].map(lambda x: f"₹{x:,.2f}")
    prod_display["Avg_Order_Value"] = prod_display["Avg_Order_Value"].map(lambda x: f"₹{x:,.2f}")
    print(prod_display.to_string(index=False))

    print("\n--- Regional Sales Breakdown ---")
    reg_display = metrics["region_summary"].copy()
    reg_display["Total_Revenue"] = reg_display["Total_Revenue"].map(lambda x: f"₹{x:,.2f}")
    reg_display["Avg_Order_Value"] = reg_display["Avg_Order_Value"].map(lambda x: f"₹{x:,.2f}")
    print(reg_display.to_string(index=False))

    print("\n--- Monthly Sales Trend ---")
    month_display = metrics["monthly_summary"].copy()
    month_display["Total_Revenue"] = month_display["Total_Revenue"].map(lambda x: f"₹{x:,.2f}")
    print(month_display.to_string(index=False))
    print()


def generate_markdown_report(
    explore_stats: dict,
    cleaning_stats: dict,
    metrics: dict,
    output_path: Path,
) -> None:
    """
    Day 5: Create Report (Markdown File)
    Generates a clean, formatted Markdown report (analysis_report.md)
    summarizing data checks, metrics, breakdowns, and actionable insights.
    """
    top_region = metrics["region_summary"].iloc[0]
    bottom_region = metrics["region_summary"].iloc[-1]
    peak_month = metrics["monthly_summary"].sort_values(by="Total_Revenue", ascending=False).iloc[0]

    if metrics["best_product_rev_name"] == metrics["best_product_units_name"]:
        product_insight = (
            f"- **Top Product:** **{metrics['best_product_rev_name']}** led in both revenue "
            f"(**₹{metrics['best_product_rev_amount']:,.2f}**) and volume "
            f"(**{metrics['best_product_units_count']} units**)."
        )
    else:
        product_insight = (
            f"- **Top Products:** **{metrics['best_product_rev_name']}** led in revenue "
            f"(**₹{metrics['best_product_rev_amount']:,.2f}**); "
            f"**{metrics['best_product_units_name']}** led in volume "
            f"(**{metrics['best_product_units_count']} units**)."
        )

    product_rows = [
        f"| {row['Product']} | {int(row['Orders'])} | {int(row['Units_Sold'])} | "
        f"₹{row['Total_Revenue']:,.2f} | {(row['Total_Revenue'] / metrics['total_revenue']) * 100:.1f}% |"
        for _, row in metrics["product_summary"].iterrows()
    ]
    product_table = "\n".join(product_rows)

    region_rows = [
        f"| {row['Region']} | {int(row['Orders'])} | {int(row['Units_Sold'])} | "
        f"₹{row['Total_Revenue']:,.2f} | {(row['Total_Revenue'] / metrics['total_revenue']) * 100:.1f}% |"
        for _, row in metrics["region_summary"].iterrows()
    ]
    region_table = "\n".join(region_rows)

    monthly_rows = [
        f"| {row['Month']} | {int(row['Orders'])} | {int(row['Units_Sold'])} | "
        f"₹{row['Total_Revenue']:,.2f} |"
        for _, row in metrics["monthly_summary"].iterrows()
    ]
    monthly_table = "\n".join(monthly_rows)

    report_content = f"""# 📊 Sales Data Analysis Report

**Period:** {metrics['date_start']} to {metrics['date_end']} | **Dataset:** `{DATA_FILE.name}` ({cleaning_stats['clean_rows']} clean rows)

## 1. Data Summary & Cleaning
- **Dimensions:** {explore_stats['raw_rows']} rows x {explore_stats['raw_cols']} columns
- **Missing Values:** {explore_stats['raw_missing']} found ({cleaning_stats['qty_imputed']} Qty, {cleaning_stats['sales_imputed']} Total_Sales, {cleaning_stats['region_filled']} Region handled)
- **Duplicates & Mismatches:** {cleaning_stats['duplicates_removed']} duplicates removed, {cleaning_stats['mismatch_count']} calculation mismatches

## 2. Key Metrics
| Metric | Value |
| :--- | ---: |
| **Total Revenue** | **₹{metrics['total_revenue']:,.2f}** |
| **Average Order Value** | ₹{metrics['average_order_value']:,.2f} |
| **Highest Single Order** | ₹{metrics['highest_order_sale']:,.2f} (`{metrics['highest_order_customer']}` — {metrics['highest_order_product']}) |
| **Lowest Single Order** | ₹{metrics['lowest_order_sale']:,.2f} (`{metrics['lowest_order_customer']}` — {metrics['lowest_order_product']}) |
| **Total Units Sold** | {metrics['total_units_sold']} |
| **Best-Selling Product (Revenue)** | {metrics['best_product_rev_name']} (₹{metrics['best_product_rev_amount']:,.2f}) |
| **Best-Selling Product (Units)** | {metrics['best_product_units_name']} ({metrics['best_product_units_count']} units) |

## 3. Product Breakdown
| Product | Orders | Units Sold | Total Revenue | Share |
| :--- | :---: | :---: | ---: | :---: |
{product_table}

## 4. Regional & Monthly Breakdown
| Region | Orders | Units Sold | Total Revenue | Share |
| :--- | :---: | :---: | ---: | :---: |
{region_table}

| Month | Orders | Units Sold | Total Revenue |
| :--- | :---: | :---: | ---: |
{monthly_table}

## 5. Key Insights
{product_insight}
- **Top Region:** **{top_region['Region']}** led with **₹{top_region['Total_Revenue']:,.2f}**, while **{bottom_region['Region']}** trailed at **₹{bottom_region['Total_Revenue']:,.2f}**.
- **Peak Month:** **{peak_month['Month']}** recorded the highest monthly sales (**₹{peak_month['Total_Revenue']:,.2f}** across {int(peak_month['Orders'])} orders).
- **Order Spread:** Orders ranged from **₹{metrics['lowest_order_sale']:,.2f}** to **₹{metrics['highest_order_sale']:,.2f}** (mean **₹{metrics['average_order_value']:,.2f}**).
"""

    output_path.write_text(report_content, encoding="utf-8")
    print("=" * 70)
    print("STEP 5 (DAY 5): REPORT GENERATED")
    print("=" * 70)
    print(f"Saved formatted Markdown report to: {output_path.name}")


def main() -> None:
    """Runs the complete Week 3 Sales Data Analysis workflow."""
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    raw_df = load_data(DATA_FILE)
    explore_stats = explore_data(raw_df)
    clean_df, cleaning_stats = clean_data(raw_df)
    metrics = analyze_sales(clean_df)
    display_console_report(metrics)
    generate_markdown_report(explore_stats, cleaning_stats, metrics, REPORT_FILE)


if __name__ == "__main__":
    main()
