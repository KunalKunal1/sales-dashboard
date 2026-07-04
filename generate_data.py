"""
generate_data.py
Generates a realistic synthetic retail sales dataset (Superstore-style)
so the project runs end-to-end with no external downloads required.
"""

import numpy as np
import pandas as pd

rng = np.random.default_rng(42)

N = 6000

regions = ["East", "West", "Central", "South"]
region_weights = [0.30, 0.28, 0.22, 0.20]

categories = {
    "Furniture": ["Chairs", "Tables", "Bookcases", "Furnishings"],
    "Office Supplies": ["Binders", "Paper", "Storage", "Art"],
    "Technology": ["Phones", "Accessories", "Machines", "Copiers"],
}

customer_segments = ["Consumer", "Corporate", "Home Office"]
ship_modes = ["Standard Class", "Second Class", "First Class", "Same Day"]

rows = []
start_date = pd.Timestamp("2023-01-01")
end_date = pd.Timestamp("2025-12-31")
date_range_days = (end_date - start_date).days

for i in range(N):
    region = rng.choice(regions, p=region_weights)
    category = rng.choice(list(categories.keys()), p=[0.25, 0.45, 0.30])
    sub_category = rng.choice(categories[category])
    segment = rng.choice(customer_segments, p=[0.51, 0.30, 0.19])
    ship_mode = rng.choice(ship_modes, p=[0.60, 0.20, 0.15, 0.05])

    order_date = start_date + pd.Timedelta(days=int(rng.integers(0, date_range_days)))
    ship_days = int(rng.integers(1, 8))
    ship_date = order_date + pd.Timedelta(days=ship_days)

    # base price by category, with noise
    base_price = {"Furniture": 250, "Office Supplies": 40, "Technology": 400}[category]
    quantity = int(rng.integers(1, 8))
    unit_price = max(5, rng.normal(base_price, base_price * 0.35))
    sales = round(unit_price * quantity, 2)

    # discount more common in Q4 (seasonal promos) and Furniture
    seasonal_boost = 0.05 if order_date.month in (11, 12) else 0.0
    discount = round(min(0.6, max(0.0, rng.beta(2, 8) + seasonal_boost)), 2)

    # margin varies by category; Furniture often thin/negative margin at high discount
    base_margin = {"Furniture": 0.12, "Office Supplies": 0.28, "Technology": 0.18}[category]
    profit_ratio = base_margin - discount * 0.9 + rng.normal(0, 0.05)
    profit = round(sales * profit_ratio, 2)

    rows.append(
        {
            "Order ID": f"ORD-{100000+i}",
            "Order Date": order_date,
            "Ship Date": ship_date,
            "Ship Mode": ship_mode,
            "Customer Segment": segment,
            "Region": region,
            "Category": category,
            "Sub-Category": sub_category,
            "Quantity": quantity,
            "Discount": discount,
            "Sales": sales,
            "Profit": profit,
        }
    )

df = pd.DataFrame(rows)
df.to_csv("data/superstore_sales.csv", index=False)
print(f"Generated {len(df)} rows -> data/superstore_sales.csv")
print(df.head())
