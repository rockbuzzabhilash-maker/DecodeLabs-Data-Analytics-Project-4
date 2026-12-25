"""Rebuild Project 4 visualizations from data/cleaned_orders.csv."""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(ROOT / "data" / "cleaned_orders.csv")
df["Order_Date"] = pd.to_datetime(df["Order_Date"], errors="coerce")
df["Revenue"] = df["Quantity"] * df["Unit_Price"]
out = ROOT / "outputs"
(out / "charts").mkdir(parents=True, exist_ok=True)

product = df.groupby("Product", as_index=False).agg(
    Revenue=("Revenue", "sum"), Units=("Quantity", "sum"), Orders=("Order_ID", "count")
).sort_values("Revenue", ascending=False)
monthly = df.assign(Month=df["Order_Date"].dt.to_period("M").astype(str)).groupby(
    "Month", as_index=False
).agg(Revenue=("Revenue", "sum"), Orders=("Order_ID", "count")).sort_values("Month")
status = df.groupby("Status", as_index=False).agg(
    Orders=("Order_ID", "count"), Revenue=("Revenue", "sum")
).sort_values("Orders", ascending=False)
city = df.groupby("City", as_index=False).agg(
    Revenue=("Revenue", "sum"), Orders=("Order_ID", "count")
).sort_values("Revenue", ascending=False)

for name, table in [("product_performance", product), ("monthly_performance", monthly),
                    ("order_status", status), ("city_performance", city)]:
    table.to_csv(out / f"{name}.csv", index=False)

def save_bar(data, category, value, title, filename, horizontal=True):
    plt.figure(figsize=(10, 5.5))
    if horizontal:
        p = data.sort_values(value)
        plt.barh(p[category], p[value])
        plt.xlabel(value.replace("_", " ").title())
    else:
        plt.bar(data[category], data[value])
        plt.ylabel(value.replace("_", " ").title())
    plt.title(title)
    plt.grid(axis="x" if horizontal else "y", alpha=.2)
    plt.tight_layout()
    plt.savefig(out / "charts" / filename, dpi=180)
    plt.close()

save_bar(product, "Product", "Revenue", "Revenue by Product", "revenue_by_product.png")
plt.figure(figsize=(10, 5.5))
plt.plot(monthly["Month"], monthly["Revenue"], marker="o", linewidth=2)
plt.title("Monthly Revenue Trend")
plt.xlabel("Month"); plt.ylabel("Revenue (calculated units)")
plt.xticks(rotation=45, ha="right"); plt.grid(alpha=.2); plt.tight_layout()
plt.savefig(out / "charts" / "monthly_revenue_trend.png", dpi=180); plt.close()
save_bar(status, "Status", "Orders", "Orders by Fulfilment Status", "orders_by_status.png")
save_bar(city.head(10), "City", "Revenue", "Revenue by City Label (Top 10)", "revenue_by_city_label.png")
print("Project 4 outputs rebuilt successfully.")
