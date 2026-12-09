# Customer Shopping Behavior Analysis

An end-to-end data analytics project exploring customer purchasing patterns and the factors associated with spending, discounts, shipping choices, product ratings, and subscription behavior.

## Project workflow

1. **Data preparation (Python):** use the Jupyter notebook to inspect and prepare the customer shopping dataset.
2. **Business analysis (SQL):** answer business questions using aggregations, filtering, common table expressions, conditional logic, and window functions.
3. **Visualization (Power BI):** explore the prepared results in an interactive customer behavior dashboard.
4. **Communication:** present the findings in a PDF analysis report and a slide presentation.

## Business questions explored

- How does revenue compare across customer genders and age groups?
- Do subscribed customers spend more than non-subscribers?
- Which products receive the highest average review ratings?
- How do average purchase amounts compare by shipping type?
- Which products have the highest discount-use rates?
- How can customers be grouped into new, returning, and loyal segments?
- What are the most purchased products within each category?
- Are repeat buyers more likely to subscribe?

## Repository contents

| File | Purpose |
|---|---|
| `Customer_Shopping_Behavior_Analysis.ipynb` | Python analysis notebook |
| `customer_behavior_sql_queries.sql` | SQL business analysis queries |
| `customer_behavior_dashboard.pbix` | Power BI dashboard |
| `customer_shopping_behavior.csv` | Dataset used in the analysis |
| `Customer Shopping Behavior Analysis.pdf` | Analysis report |
| `Business Problem  Document.pdf` | Business problem brief |
| `Customer-Shopping-Behavior-Analysis.pptx` | Presentation of the project |

## Tools

SQL, Python, Jupyter Notebook, Power BI.

## Getting started

- Install pandas and open the notebook in Jupyter Notebook or JupyterLab. All cells run with the source CSV and an in-memory SQLite check.
- Run the SQL statements in a PostgreSQL-compatible SQL environment (the queries use PostgreSQL-style casting).
- Open the `.pbix` file in Power BI Desktop to explore the dashboard.
- Refer to the PDF report and presentation for the communicated analysis.


## Power BI Desktop screenshot

![Original Customer Behavior Dashboard open in Power BI Desktop](previews/customer-shopping-powerbi.png)

This screenshot shows the original report as saved, with subscription, category, and age-group visuals.

## Dataset-derived preview

![Overview of customer counts, purchase amounts and subscriptions from the source CSV](previews/customer-shopping-overview.png)

The preview is calculated directly from the checked-in dataset. Open the [interactive Power BI report](customer_behavior_dashboard.pbix) in Power BI Desktop for its original visuals and filters.

Run `python build_preview_data.py`, followed by `powershell -File render_preview.ps1`, to recreate the static preview on Windows.

## Verify the PostgreSQL analysis

Install pandas for Python. Run `npm install` and `npm run analysis` from the repository root. The runner prepares the checked-in CSV, executes the ten queries in isolated PostgreSQL and checks customer and purchase totals. Set `PYTHON_EXECUTABLE` to use a specific Python installation. See [verified SQL results](verified-query-results.json).
