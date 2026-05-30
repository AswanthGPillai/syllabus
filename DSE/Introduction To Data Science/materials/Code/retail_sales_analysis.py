from pathlib import Path

import pandas as pd


BASE_DIR = Path(__file__).resolve().parents[1]
DATASET = BASE_DIR / "Datasets" / "retail_sales.csv"


def main():
    df = pd.read_csv(DATASET)
    df["date"] = pd.to_datetime(df["date"])
    df["revenue"] = df["quantity"] * df["unit_price"]
    df["month"] = df["date"].dt.to_period("M")

    print("Retail Sales Dataset")
    print("=" * 30)
    print(f"Rows: {len(df)}")
    print(f"Total revenue: {df['revenue'].sum():.2f}")
    print()

    print("Revenue by category:")
    print(df.groupby("category")["revenue"].sum().sort_values(ascending=False).round(2))
    print()

    print("Revenue by month:")
    print(df.groupby("month")["revenue"].sum().round(2))
    print()

    print("Top products by revenue:")
    print(df.groupby("product")["revenue"].sum().sort_values(ascending=False).head(5).round(2))


if __name__ == "__main__":
    main()

