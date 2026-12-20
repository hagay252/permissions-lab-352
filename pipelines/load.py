# Load orders.csv, compute revenue per order, and print the order count, total revenue and revenue by region.
from pathlib import Path

import pandas as pd


DATA_PATH = Path(__file__).resolve().parents[1] / "fake data" / "orders.csv"


def main():
    orders = pd.read_csv(DATA_PATH)
    orders["revenue"] = orders["quantity"] * orders["unit_price"]

    print(f"Orders: {len(orders)}")
    print(f"Total revenue: ${orders['revenue'].sum():.2f}")
    print("\nRevenue by region:")
    print(orders.groupby("region")["revenue"].sum().sort_values(ascending=False).to_string())


if __name__ == "__main__":
    main()
