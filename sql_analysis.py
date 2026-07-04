"""
sql_analysis.py
Loads the sales CSV into SQLite and runs SQL queries to answer
core business questions — demonstrates SQL skills on top of the dataset.
"""

import sqlite3
import pandas as pd

df = pd.read_csv("data/superstore_sales.csv", parse_dates=["Order Date", "Ship Date"])

conn = sqlite3.connect(":memory:")
df.to_sql("sales", conn, index=False, if_exists="replace")


def run(title, query):
    print(f"\n=== {title} ===")
    result = pd.read_sql(query, conn)
    print(result.to_string(index=False))
    return result


# 1. Revenue and profit by region
run(
    "Revenue & Profit by Region",
    """
    SELECT Region,
           ROUND(SUM(Sales), 2) AS Total_Sales,
           ROUND(SUM(Profit), 2) AS Total_Profit,
           ROUND(SUM(Profit) * 100.0 / SUM(Sales), 2) AS Profit_Margin_Pct
    FROM sales
    GROUP BY Region
    ORDER BY Total_Sales DESC;
    """,
)

# 2. Top 5 sub-categories by profit
run(
    "Top 5 Sub-Categories by Profit",
    """
    SELECT "Sub-Category",
           ROUND(SUM(Sales), 2) AS Total_Sales,
           ROUND(SUM(Profit), 2) AS Total_Profit
    FROM sales
    GROUP BY "Sub-Category"
    ORDER BY Total_Profit DESC
    LIMIT 5;
    """,
)

# 3. Sub-categories LOSING money (key insight for stakeholders)
run(
    "Sub-Categories Losing Money",
    """
    SELECT "Sub-Category",
           ROUND(SUM(Sales), 2) AS Total_Sales,
           ROUND(SUM(Profit), 2) AS Total_Profit,
           ROUND(AVG(Discount), 2) AS Avg_Discount
    FROM sales
    GROUP BY "Sub-Category"
    HAVING Total_Profit < 0
    ORDER BY Total_Profit ASC;
    """,
)

# 4. Monthly sales trend
run(
    "Monthly Sales Trend (last 12 months in data)",
    """
    SELECT strftime('%Y-%m', "Order Date") AS Month,
           ROUND(SUM(Sales), 2) AS Total_Sales
    FROM sales
    GROUP BY Month
    ORDER BY Month DESC
    LIMIT 12;
    """,
)

# 5. Discount vs profit correlation (bucketed)
run(
    "Profit Margin by Discount Bracket",
    """
    SELECT
        CASE
            WHEN Discount < 0.1 THEN '0-10%'
            WHEN Discount < 0.2 THEN '10-20%'
            WHEN Discount < 0.3 THEN '20-30%'
            ELSE '30%+'
        END AS Discount_Bracket,
        ROUND(AVG(Profit), 2) AS Avg_Profit,
        COUNT(*) AS Orders
    FROM sales
    GROUP BY Discount_Bracket
    ORDER BY Discount_Bracket;
    """,
)

print("\nDone. These queries map directly to the KPIs shown in the dashboard.")
