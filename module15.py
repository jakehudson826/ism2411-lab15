#Reflections
#1. Yes, one can successfully tell which region is the most profitable, how sales fluctuate by month, and order distributions.
#2. The most profitable region is the West, with the highest AOV of $503.33. The South has the most orders (1,466), but its AOV is lower than the West.
#3 The hardest part was setting up the initial code for each of the graphs.



import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
# Excercise 1
df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])

print(df.groupby("region")["revenue"].sum().reset_index())

df["month"] = df["order_date"].dt.month

print(df.info())

by_region = df.groupby("region").agg({"revenue": "sum", "order_id": "count"}).reset_index()

by_region["aov"] = by_region["revenue"] / by_region["order_id"]

print(by_region.sort_values("aov", ascending=False))


by_region = (df.groupby("region")["revenue"].sum().reset_index()
                .sort_values("revenue", ascending=False))

print(by_region)

plt.figure(figsize=(10, 5))

plt.bar(by_region['region'], by_region['revenue'],
        color= "#6ea739")
plt.title("Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png",dpi=150)
plt.show()

# ── Q2: How does revenue trend by month? ──────────────────────
df['month'] = df['order_date'].dt.month
monthly = df.groupby("month")["revenue"].sum().reset_index()

plt.figure(figsize=(10,5))
plt.plot(x="month", y="revenue", data=monthly, marker="o", linewidth=2, color="#60a5fa")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month"); plt.ylabel("Revenue ($)")
plt.xticks(range(1,13))
plt.tight_layout()
plt.savefig("charts/q2_monthly.png", dpi=150)
plt.show()

# ── Q3: What does the order size distribution look like? ──────


plt.figure(figsize=(8,5))
sns.histplot(df["revenue"], bins=30, kde=True, color="#34d399")
plt.title("Order Size Distribution")
plt.xlabel("Revenue ($)"); plt.ylabel("Count")
plt.tight_layout()
plt.savefig("charts/q3_distribution.png", dpi=150)
plt.show()

print(f"Median order: ${df['revenue'].median():,.2f}")
print(f"Mean order:   ${df['revenue'].mean():,.2f}")



# Q4: Find what items are the most profitable and which are the least profitable.
plt.figure(figsize=(9,5))
sns.barplot(x=df["product_category"], y=df["revenue"], color="#d33441")
plt.title("Revenue by Product Category")
plt.xlabel("Product Category"); plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q4_items.png", dpi=150)
plt.show()

print(f"Median order: ${df['revenue'].median():,.2f}")
print(f"Mean order:   ${df['revenue'].mean():,.2f}")

regional_summary = (
    df.groupby("region")
    .agg(total_revenue=("revenue", "sum"), order_count=("order_id", "count"))
    .reset_index()
)
regional_summary["aov"] = regional_summary["total_revenue"] / regional_summary["order_count"]
print(regional_summary)
# South has the most orders (1,466); West has the highest AOV ($503.33).