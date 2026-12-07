# I believe someone that has never seen the data could understand the trends from these charts. Each chart has a clear title and labeled axes. The only thing they could use is numberical values above the bars.
# The South region generated the highest total revenue at $605,454.95, while the east generated the lowest at $308,161.67. December generated the highest monthly revenue at $199,684.11, which was 26.48% above the monthly average. The mean order size was $409.32, compared to a median of $144.99, indicating some large orders.
# The most dificult part of the lab was knowing when to use each aspect of the chart when, and knowning how to aggregate data correctly. 


import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# AI Disclosure - Ai was used to help break down what was needed and explain the code to me for a better understanding.
df = pd.read_csv("data/cleaned_sales.csv", parse_dates=["order_date"]) # add in parser
# Exercise 1 - Which region generates the most revenue?
by_region = (df.groupby("region")["revenue"].sum().reset_index()).sort_values("revenue", ascending=False) # groupby region and sum revenue and sort by revenue
plt.figure(figsize=(10, 5))
plt.bar(by_region["region"], by_region["revenue"], color="blue")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.show()
# The South region generated the most revenue at $605,454.95.
# Exercise 2 - Which month generates the most revenue?
print(df.head()) # top 5 rows
print(df.groupby("region")["revenue"].sum().reset_index()) # groupby region and sum

df["month"] = df["order_date"].dt.month
print(df["month"]) # print the month column


monthly = df.groupby("month")["revenue"].sum().reset_index()
plt.figure(figsize=(10, 5))
plt.plot(monthly["month"], monthly["revenue"], marker="o", linewidth=2, color="blue")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.xticks(monthly["month"])
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png")
plt.show()
print(monthly)
# December had the highest monthly revenue at $199,684.11, which was 26.48% above the average monthly revenue.
average = monthly["revenue"].mean()
peak = monthly["revenue"].max()
percent_above = ((peak - average) / average) * 100

print("Percentage above average:", percent_above)

# Exercise 3 - How are order values distributed?
plt.figure(figsize=(10, 5))
sns.histplot(df["revenue"], bins=20, color="blue", edgecolor="black")
plt.title("Order Size Distribution")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.show()
# The distribution is right-skewed, this means that the median should be used to represent an order as an unusually large order can skew the mean.
mean = df["revenue"].mean()
median = df["revenue"].median()

print("Mean order size:", mean)
print("Median order size:", median)

# Exercise 4 - Which region sells the most paper?
paper = df[df["product_category"] == "Paper"]

paper_by_region = paper.groupby("region")["quantity_sold"].sum().reset_index()

paper_by_region = paper_by_region.sort_values("quantity_sold", ascending=False)

print(paper_by_region)

# The South sells the most paper, so managers can easily compare the quantity of paper sold across all of the regions and prioritize paper inventory here.

plt.figure(figsize=(10, 5))
plt.bar(paper_by_region["region"], paper_by_region["quantity_sold"], color="green")
plt.title("Paper Sales by Region")
plt.xlabel("Region")
plt.ylabel("Quantity of Paper Sold")
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.show()
# This shows that the South sells the most paper, meaning that the company should focus their paper products on the south.

# Exercise 5
# The Seaborn histogram has lighter bars because it is slightly transparent. The information is the same.

# Exercise 6 - Which region has the most orders and which has the highest aov?
by_region = df.groupby("region").agg({"revenue": "sum", "order_id": "count"}).reset_index() # groupby region and aggregate revenue and order_id
by_region["aov"] = by_region["revenue"] / by_region["order_id"] # calculate average order value
print(by_region.sort_values("aov", ascending=False)) # sort by aov

# The South has the highest orders with 1,465, and the North had the highest average order value at $454.00.