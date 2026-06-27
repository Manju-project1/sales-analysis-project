import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("../data/sales.csv")

print("Total Sales =", df["Sales"].sum())
print("Total Profit =", df["Profit"].sum())

top_product = df.groupby("Product")["Sales"].sum().idxmax()
print("Top Selling Product =", top_product)

best_region = df.groupby("Region")["Sales"].sum().idxmax()
print("Best Region =", best_region)

# Product Sales Chart
product_sales = df.groupby("Product")["Sales"].sum()

plt.figure(figsize=(6,4))
product_sales.plot(kind="bar")
plt.title("Sales by Product")
plt.ylabel("Revenue")
plt.savefig("../charts/sales_by_product.png")
plt.show()

# Region Sales Chart
region_sales = df.groupby("Region")["Sales"].sum()

plt.figure(figsize=(6,4))
region_sales.plot(kind="pie", autopct="%1.1f%%")
plt.title("Region Wise Sales")
plt.ylabel("")
plt.savefig("../charts/region_sales.png")
plt.show()