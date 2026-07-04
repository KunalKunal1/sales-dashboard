# Sales Performance Dashboard

An end-to-end data analytics project: synthetic retail sales data → SQL analysis →
interactive Python dashboard. Built to demonstrate SQL, Python/Pandas, and BI
dashboard skills for data analyst roles.

## Business question
*Which regions, product categories, and discount strategies are driving — or
draining — profit, and where should the business act?*

## Key insight
Heavy discounting (30%+) consistently turns orders unprofitable: average profit
per order drops from **+$88 (0–10% discount)** to **-$146 (30%+ discount)**.
Furniture sub-categories (Chairs, Bookcases, Tables) are the biggest profit
drains despite solid sales volume — a strong candidate for pricing/discount
policy review.

## Tech stack
- **Python / Pandas** — data generation & cleaning
- **SQL (SQLite)** — business-question queries (`sql_analysis.py`)
- **Streamlit** — interactive dashboard (filters, KPIs, charts)
- **Power BI** — optional: same dataset can be loaded into Power BI Desktop

## Project structure
```
sales-dashboard/
├── generate_data.py     # generates the synthetic dataset
├── sql_analysis.py      # SQL queries answering business questions
├── app.py                # Streamlit interactive dashboard
├── requirements.txt
└── data/
    └── superstore_sales.csv
```

## 1. Run locally
```bash
pip install -r requirements.txt
python generate_data.py      # creates data/superstore_sales.csv
python sql_analysis.py       # prints SQL-based insights to console
streamlit run app.py         # launches the interactive dashboard
```

## 2. Push to GitHub
```bash
git init
git add .
git commit -m "Sales performance dashboard"
git branch -M main
git remote add origin https://github.com/<your-username>/sales-dashboard.git
git push -u origin main
```

## 3. Get a live, clickable link (Streamlit Community Cloud — free)
1. Go to https://share.streamlit.io and sign in with GitHub.
2. Click **"New app"** → select this repo → main file `app.py`.
3. Click **Deploy**.

You'll get a public URL like:
```
https://<your-username>-sales-dashboard.streamlit.app
```
Add this link to your resume, LinkedIn, and the top of this README.

## 4. (Optional) Power BI version
Since Power BI Desktop requires Windows and can't run in this environment,
build the Power BI version yourself using the same data:
1. Open Power BI Desktop → **Get Data** → **Text/CSV** → select `data/superstore_sales.csv`.
2. Build visuals matching the dashboard: Sales & Profit by Region (bar),
   Monthly Sales Trend (line), Profit by Sub-Category (bar), Discount vs
   Profit (bar/scatter).
3. In Power BI Service, use **File → Publish → Publish to web** to get a
   shareable public link (only do this with non-sensitive/synthetic data,
   as it is publicly viewable by anyone with the link).
4. Add that link + a dashboard screenshot to this README.

## Resume bullet
"Built an end-to-end sales analytics project (SQL, Python, Streamlit/Power BI)
analyzing 6,000+ transactions; identified discount thresholds causing negative
margins, informing pricing strategy recommendations."
