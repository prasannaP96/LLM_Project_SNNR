@tool
def sales_summary(csv_path: str):
    """Generate sales summary from dataset"""

    df = pd.read_csv(csv_path)

    total_sales = df["sales"].sum()
    avg_sales = df["sales"].mean()

    return {
        "total_sales": float(total_sales),
        "average_sales": float(avg_sales),
        "total_orders": len(df)
    }


@tool
def top_customers(csv_path: str):
    """Find top customers based on purchase amount"""

    df = pd.read_csv(csv_path)

    result = (
        df.groupby("customer")["sales"]
        .sum()
        .sort_values(ascending=False)
        .head(5)
    )

    return result.to_dict()


@tool
def monthly_revenue(csv_path: str):
    """Calculate monthly revenue"""

    df = pd.read_csv(csv_path)

    df["date"] = pd.to_datetime(df["date"])

    revenue = df.groupby(df["date"].dt.month)["sales"].sum()

    return revenue.to_dict()


@tool
def detect_churn(customers_csv: str):
    """Detect inactive customers"""

    df = pd.read_csv(customers_csv)

    churned = df[df["last_purchase_days"] > 90]

    return {
        "churn_count": len(churned),
        "customers": churned["customer"].tolist()[:10]
    }

@tool
def product_performance(csv_path: str):
    """Analyze product performance"""

    df = pd.read_csv(csv_path)

    result = df.groupby("product")["sales"].sum().sort_values(ascending=False)

    return result.head(10).to_dict()

@tool
def expense_summary(csv_path: str):
    """Summarize company expenses"""

    df = pd.read_csv(csv_path)

    total = df["amount"].sum()

    by_category = df.groupby("category")["amount"].sum()

    return {
        "total_expense": float(total),
        "by_category": by_category.to_dict()
    }

@tool
def low_inventory(products_csv: str):
    """Detect low inventory items"""

    df = pd.read_csv(products_csv)

    low = df[df["stock"] < 10]

    return low["product"].tolist()

@tool
def profit_margin(revenue: float, cost: float):
    """Calculate profit margin"""

    margin = ((revenue - cost) / revenue) * 100

    return f"Profit margin: {round(margin,2)}%"

@tool
def market_trend(data_csv: str):
    """Analyze market trend"""

    df = pd.read_csv(data_csv)

    trend = df["sales"].pct_change().mean()

    if trend > 0:
        return "Market trend is growing"
    else:
        return "Market trend is declining"
    

@tool
def generate_report(summary: str):
    """Generate business report"""

    return f"""
Business Report Summary

Key Insight:
{summary}

Recommendation:
Increase investment in high-performing products.
"""

TOOLS = [
    sales_summary,
    top_customers,
    monthly_revenue,
    detect_churn,
    product_performance,
    expense_summary,
    low_inventory,
    profit_margin,
    market_trend,
    generate_report
]

