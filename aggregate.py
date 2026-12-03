# 1. I think all four charts are clear because they have titles and labels that explain what the data shows. Someone looking at them should be able to understand the main findings without much explanation.

# 2.
# - Chart 1- South had the highest total revenue at $605,454.95. This was the highest of all four regions.
# - Chart 2- December (Month 12) had the highest revenue, at 26.48% above the average monthly revenue.
# - Chart 3- The mean order size was $409.32 while the median was $144.99. This shows that a few large orders raise the average, making the median more useful.

# 3. The hardest part was getting the code to work and fixing errors. I also had trouble saving the charts in the right folder.



import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Load dataset
df = pd.read_csv("data/clean_sales.csv")
df["order_date"] = pd.to_datetime(df["order_date"])
os.makedirs("charts", exist_ok=True)


# --- Exercise 1 ---

region_revenue = df.groupby("region")["revenue"].sum().reset_index()
region_revenue = region_revenue.sort_values(by="revenue", ascending=False)

plt.figure(figsize=(9, 5))

sns.barplot(
    data=region_revenue,
    x="region",
    y="revenue",
    hue="region",
    palette="Blues_d",
    legend=False
)

plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.show()

top_region = region_revenue.iloc[0]
print(f"{top_region['region']} had the highest revenue at ${top_region['revenue']:,.2f}.")


# --- Exercise 2 ---

df["month"] = df["order_date"].dt.month

monthly_revenue = (
    df.groupby("month")["revenue"]
    .sum()
    .reindex(range(1, 13), fill_value=0)
)

plt.figure(figsize=(10, 5))

plt.plot(
    monthly_revenue.index,
    monthly_revenue.values,
    marker="o",
    color="green"
)

plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.xticks(range(1, 13))
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png")
plt.show()

peak_month = monthly_revenue.idxmax()
peak_revenue = monthly_revenue.max()
average_revenue = monthly_revenue.mean()

percentage_above_average = (
    (peak_revenue - average_revenue) / average_revenue
) * 100

print(f"Month {peak_month} had the highest revenue, at {percentage_above_average:.2f}% above average.")


# --- Exercise 3 ---

plt.figure(figsize=(9, 5))

plt.hist(
    df["revenue"],
    bins=20,
    color="skyblue",
    edgecolor="black"
)

plt.title("Order Size Distribution")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.show()

mean_order = df["revenue"].mean()
median_order = df["revenue"].median()

print(f"Mean order size: ${mean_order:,.2f}")
print(f"Median order size: ${median_order:,.2f}")

skewness = df["revenue"].skew()

if skewness > 0.5:
    print("The distribution is right-skewed. A few large orders raise the mean, so the median is more useful.")
elif skewness < -0.5:
    print("The distribution is left-skewed. A few small orders lower the mean, so the median is more useful.")
else:
    print("The distribution is roughly symmetric, so the mean and median are both useful.")


# --- Exercise 4 ---

# Business question: Which region has the highest average order value?
# A bar chart makes it easy to compare the regions.

average_by_region = (
    df.groupby("region")["revenue"]
    .mean()
    .reset_index()
)

average_by_region = average_by_region.sort_values(by="revenue", ascending=False)

plt.figure(figsize=(9, 5))

plt.bar(
    average_by_region["region"],
    average_by_region["revenue"],
    color="teal"
)

plt.title("Average Order Value by Region")
plt.xlabel("Region")
plt.ylabel("Average Order Value ($)")
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.show()

best_region = average_by_region.iloc[0]
print(f"{best_region['region']} had the highest average order value at ${best_region['revenue']:,.2f}.")


# --- Exercise 5 ---

# Q1 uses Seaborn instead of Matplotlib.
# Seaborn makes it easier to add colors and style the chart.


# --- Exercise 6 ---

region_summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("revenue", "count")
).reset_index()

region_summary["average_order_value"] = (
    region_summary["total_revenue"] / region_summary["order_count"]
)

print("Revenue and Order Count by Region:")
print(region_summary)

most_orders = region_summary.loc[region_summary["order_count"].idxmax()]
highest_aov = region_summary.loc[region_summary["average_order_value"].idxmax()]

# The region with the most orders has the highest order count.
# The region with the highest average order value earns the most per order.

print(f"{most_orders['region']} had the most orders with {most_orders['order_count']} orders.")
print(f"{highest_aov['region']} had the highest average order value at ${highest_aov['average_order_value']:,.2f}.")
