import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

print("LOGISTICS DATA ANALYSIS")

# Folders
os.makedirs("graphs", exist_ok=True)
os.makedirs("report", exist_ok=True)

# Load all datasets
files = {
    "customers": "olist_customers_dataset.csv",
    "geolocation": "olist_geolocation_dataset.csv",
    "items": "olist_order_items_dataset.csv",
    "payments": "olist_order_payments_dataset.csv",
    "reviews": "olist_order_reviews_dataset.csv",
    "orders": "olist_orders_dataset.csv",
    "products": "olist_products_dataset.csv",
    "sellers": "olist_sellers_dataset.csv",
    "translation": "product_category_name_translation.csv"
}

data = {
    name: pd.read_csv("dataset/" + file)
    for name, file in files.items()
}

customers = data["customers"]
items = data["items"]
orders = data["orders"]
products = data["products"]
translation = data["translation"]

print("\n========== DATASET INFORMATION ==========")

for name, df in data.items():
    print(f"\n{name.upper()}: {df.shape}")
    print("Missing:", df.isnull().sum().sum())
    print("Duplicates:", df.duplicated().sum())

# Convert dates
dates = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

orders[dates] = orders[dates].apply(pd.to_datetime, errors="coerce")

# Missing values and duplicates
orders.isnull().sum().to_csv("report/missing_values.csv")
orders.describe(include="all").to_csv("report/statistical_summary.csv")

orders["order_status"].value_counts().to_csv(
    "report/order_status.csv"
)

orders.groupby("order_status")[dates[1:4]].apply(
    lambda x: x.isnull().sum()
).to_csv("report/missing_by_status.csv")

# Delivery analysis
delivered = orders[
    orders["order_status"] == "delivered"
].copy()

delivered["delivery_time_days"] = (
    delivered["order_delivered_customer_date"]
    - delivered["order_purchase_timestamp"]
).dt.total_seconds() / 86400

delivered["delivery_delay_days"] = (
    delivered["order_delivered_customer_date"]
    - delivered["order_estimated_delivery_date"]
).dt.total_seconds() / 86400

delivered = delivered.dropna(
    subset=["delivery_time_days", "delivery_delay_days"]
)

delivered["delivery_performance"] = np.where(
    delivered["delivery_delay_days"] <= 0, "Early", "Late"
)

print("\n========== DELIVERY ANALYSIS ==========")
print(delivered[[
    "delivery_time_days", "delivery_delay_days"
]].describe())

print("\nDelivery Performance:")
print(delivered["delivery_performance"].value_counts())

#! Approval time
approval = (
    orders["order_approved_at"] -
    orders["order_purchase_timestamp"]
).dt.total_seconds() / 86400

print("\nAverage Approval Time:", approval.mean())

#! Shipping and product price analysis
order_cost = items.groupby("order_id").agg(
    total_freight=("freight_value", "sum"),
    total_product_price=("price", "sum"),
    total_items=("order_item_id", "count")
).reset_index()

print("\n========== SHIPPING ANALYSIS ==========")
print(order_cost[[
    "total_freight", "total_product_price"
]].describe())

#! Product category analysis
category = (
    items.merge(products[["product_id", "product_category_name"]],
                on="product_id")
    .merge(translation, on="product_category_name", how="left")
)

category_summary = category.groupby(
    "product_category_name_english"
).agg(
    total_orders=("order_id", "nunique"),
    total_products=("product_id", "count"),
    average_price=("price", "mean"),
    average_freight=("freight_value", "mean")
).reset_index()

top_categories = category_summary.nlargest(10, "total_orders")

print("\n========== TOP PRODUCT CATEGORIES ==========")
print(top_categories)

top_categories.to_csv(
    "report/product_categories.csv", index=False
)

# Regional analysis
regional = orders.merge(
    customers[["customer_id", "customer_state"]],
    on="customer_id"
)

regional = regional["customer_state"].value_counts().reset_index()
regional.columns = ["customer_state", "total_orders"]

print("\n========== REGIONAL ANALYSIS ==========")
print(regional)

regional.to_csv("report/regional_analysis.csv", index=False)

#todo Monthly order trend
orders["purchase_month"] = (
    orders["order_purchase_timestamp"].dt.to_period("M").astype(str)
)

monthly = orders.groupby("purchase_month").size().reset_index(
    name="total_orders"
)

print("\n========== MONTHLY ORDER TREND ==========")
print(monthly)

monthly.to_csv("report/monthly_trend.csv", index=False)

#todo Correlation analysis
analysis = order_cost.merge(
    delivered[["order_id", "delivery_time_days", "delivery_delay_days"]],
    on="order_id"
)

correlation = analysis.drop(columns="order_id").corr()

print("\n========== CORRELATION ==========")
print(correlation)

correlation.to_csv("report/correlation.csv")

# Graph saving function
def save_graph(name):
    plt.tight_layout()
    plt.savefig(f"graphs/{name}.png", dpi=300)
    plt.close()

sns.set_theme(style="whitegrid")

# 1. Order Status
plt.figure(figsize=(10, 5))
sns.countplot(data=orders, x="order_status",
              order=orders["order_status"].value_counts().index)
plt.title("Order Status Distribution")
plt.xticks(rotation=30)
save_graph("order_status")

# 2. Delivery Time
plt.figure(figsize=(10, 5))
sns.histplot(delivered["delivery_time_days"], bins=40, kde=True)
plt.title("Distribution of Delivery Time")
plt.xlabel("Delivery Time (Days)")
save_graph("delivery_time_histogram")

# 3. Shipping Cost
plt.figure(figsize=(10, 5))
sns.histplot(order_cost["total_freight"], bins=40, kde=True)
plt.title("Distribution of Shipping Costs")
save_graph("shipping_cost")

# 4. Delivery Performance
plt.figure(figsize=(8, 5))
sns.countplot(data=delivered, x="delivery_performance")
plt.title("Delivery Performance Analysis")
save_graph("delivery_performance")

# 5. Shipping vs Product Price
plt.figure(figsize=(9, 5))
sns.scatterplot(data=order_cost, x="total_product_price",
                y="total_freight", alpha=0.5)
plt.title("Shipping Cost vs Product Price")
save_graph("shipping_vs_price")

# 6. Regional Analysis
plt.figure(figsize=(10, 5))
sns.barplot(data=regional.head(10), x="customer_state",
            y="total_orders")
plt.title("Top 10 States by Number of Orders")
save_graph("regional_analysis")

# 7. Product Categories
plt.figure(figsize=(10, 6))
sns.barplot(data=top_categories,
            x="total_orders", y="product_category_name_english")
plt.title("Top 10 Product Categories by Orders")
plt.xlabel("Number of Orders")
save_graph("product_categories")

# 8. Monthly Trend
plt.figure(figsize=(12, 5))
sns.lineplot(data=monthly, x="purchase_month",
             y="total_orders", marker="o")
plt.title("Monthly Order Trend")
plt.xticks(rotation=45)
save_graph("monthly_order_trend")

# 9. Delivery Time Box Plot
plt.figure(figsize=(10, 5))
sns.boxplot(y=delivered["delivery_time_days"])
plt.title("Delivery Time Distribution - Box Plot")
plt.ylabel("Delivery Time (Days)")
save_graph("delivery_time_boxplot")

# 10. Correlation Heatmap
plt.figure(figsize=(10, 7))
sns.heatmap(correlation, annot=True, cmap="coolwarm",
            fmt=".2f")
plt.title("Logistics Variables Correlation Heatmap")
save_graph("correlation_heatmap")

# Final Summary
print("\n========== FINAL SUMMARY ==========")
print("Total Orders:", len(orders))
print("Delivered Orders:", len(delivered))
print("Average Delivery Time:",
      round(delivered["delivery_time_days"].mean(), 2), "days")
print("Average Delivery Delay:",
      round(delivered["delivery_delay_days"].mean(), 2), "days")
print("Average Shipping Cost:",
      round(order_cost["total_freight"].mean(), 2))
print("Product Categories:", category_summary.shape[0])
print("Customer States:", regional.shape[0])

print("\nAll graphs saved in graphs folder.")
print("All reports saved in report folder.")
print("\nANALYSIS COMPLETED SUCCESSFULLY")