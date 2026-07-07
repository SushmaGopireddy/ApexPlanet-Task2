import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_excel("Cleaned_ApexPlanet_DataAnalytics_Dataset.xlsx")

print(df.describe())

plt.figure(figsize=(6,4))
plt.hist(df["total_sales"], bins=10)
plt.title("Distribution of Total Sales")
plt.xlabel("Total Sales")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("histogram_total_sales.png")
plt.close()

plt.figure(figsize=(7,4))
df["category"].value_counts().plot(kind="bar")
plt.title("Orders by Product Category")
plt.xlabel("Category")
plt.ylabel("Number of Orders")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("category_bar_chart.png")
plt.close()

plt.figure(figsize=(6,4))
plt.scatter(df["quantity"], df["total_sales"])
plt.title("Quantity vs Total Sales")
plt.xlabel("Quantity")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("quantity_vs_total_sales.png")
plt.close()

corr = df[["age","quantity","unit_price","total_sales"]].corr()

plt.figure(figsize=(6,5))
plt.imshow(corr)
plt.colorbar()
plt.xticks(range(len(corr.columns)), corr.columns, rotation=45)
plt.yticks(range(len(corr.columns)), corr.columns)
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.savefig("correlation_heatmap.png")
plt.close()

print("EDA Completed Successfully.")