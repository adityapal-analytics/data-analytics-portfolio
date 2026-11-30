#!/usr/bin/env python
# coding: utf-8

# In[6]:


# Project Title:- Retail Sales Analytics

#Project Overview
import pandas as pd
import matplotlib.pyplot as plt

#Dataset Overview
df = pd.read_csv(r"C:\Users\aniru\Desktop\Project\train.csv\train.csv")

#Data Cleaning and Preparation
df.shape
df.isnull().sum()
df.duplicated().sum()
df.describe()
df["Category"].unique()
df["Order ID"].nunique()
df["City"].nunique()
df["Sales"].sum()
df["Sales"].mean()

#Category and Product Analysis
category_sales = df.groupby("Category")["Sales"].sum()
category_sales = category_sales.sort_values(ascending=False)
print(category_sales)

import matplotlib.pyplot as plt
category_sales.plot(kind="bar")
plt.title ("Sales Revenue by Product Category")
plt.xlabel ("Product Category")
plt.ylabel ("Total Sales")
plt.show()

subcategory_sales = (df.groupby("Sub-Category")["Sales"].sum().sort_values(ascending=False))
print(subcategory_sales)

import matplotlib.pyplot as plt
subcategory_sales.plot(kind="bar")
plt.title ("Sales Revenue by Sub-category")
plt.xlabel ("Sub-category")
plt.ylabel("Total Sales")
plt.show()

# OUtliers
phones = df[df["Sub-Category"] == "Phones"]
phones.head()
phones["Sales"].describe()
plt.boxplot(phones["Sales"])
plt.xlabel("Outlier Detection Phones Sales")
plt.ylabel("Total Sales")
plt.show()

Q1 = phones["Sales"].quantile(0.25)
Q3 = phones["Sales"].quantile(0.75)

IQR = Q3 - Q1

lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

outliers = phones[
    (phones["Sales"] < lower) |
    (phones["Sales"] > upper)
]

print("Lower boundary:", lower)
print("Upper boundary:", upper)
print("Number of potential outliers:", len(outliers))

outliers.sort_values(
    by="Sales",
    ascending=False
)[["Order ID", "Order Date", "City",
   "Product Name", "Sales"]].head(10)

print("Q1:", Q1)
print("Q3:", Q3)
print("IQR:", IQR)
print("Lower boundary:", lower)
print("Upper boundary:", upper)

# Monthly and Yearly Sales Trends
phones.sort_values(
    by="Sales",
    ascending=False
).head(5)[[
    "Order ID",
    "Customer Name",
    "Segment",
    "City",
    "Product Name",
    "Sales"
]]
df["Order Date"] = pd.to_datetime(df["Order Date"])
monthly_sales = (df.groupby(df["Order Date"].dt.month)["Sales"].sum())

print(monthly_sales)
monthly_sales.index = [
    "Jan", "Feb", "Mar", "Apr",
    "May", "Jun", "Jul", "Aug",
    "Sep", "Oct", "Nov", "Dec"
]

print(monthly_sales)
monthly_sales.plot(
    kind="line",
    marker="o",
    figsize=(10, 5)
)

plt.title("Monthly Sales Performance")
plt.xlabel("Month")
plt.ylabel("Total Sales ($)")
plt.grid()
plt.show()

df["Year"] = df["Order Date"].dt.year
df["Month"] = df["Order Date"].dt.month

monthly_trend = df.groupby(
    ["Year", "Month"]
)["Sales"].sum().reset_index()

print(monthly_trend.head(15))

yearly_sales = df.groupby("Year")["Sales"].sum()
yearly_sales.plot (
    kind="line",
    marker="o",
    figsize=(10, 5)
)
plt.title("Yearly Sales Trends by Year")
plt.xlabel("Year")
plt.ylabel("Sales Revenue ($)")
plt.grid()
plt.legend(title="Year")
plt.show()

yearly_sales = df.groupby("Year")["Sales"].sum()

print(yearly_sales.sort_values(ascending=False))

yearly_sales.plot(kind="bar", figsize=(8, 5))

plt.title("Annual Sales Performance")
plt.xlabel("Year")
plt.ylabel("Total Sales ($)")
plt.xticks(rotation=0)
plt.show()

#Growth Summary
yearly_growth = yearly_sales.pct_change() * 100

growth_summary = pd.DataFrame({
    "Revenue": yearly_sales,
    "Growth (%)": yearly_growth
})

print(growth_summary.round(2))

customer_growth = df.groupby("Year").agg(
    Unique_Customers=("Customer ID", "nunique"),
    Total_Orders=("Order ID", "nunique"),
    Total_Revenue=("Sales", "sum")
)

print(customer_growth)
customer_growth["Customer Growth (%)"] = (
    customer_growth["Unique_Customers"].pct_change() * 100
)

print(customer_growth.round(2))

#Summary
category_summary = df.groupby("Category")["Sales"].agg(["sum","mean","count"]).round(2).sort_values("sum",ascending=False)
print(category_summary)
yearly_revenue = df.groupby("Year")["Sales"].sum()
print(yearly_revenue)
print(growth_summary.round(2))

#KPIs and Business Insights
total_revenue = df["Sales"].sum()
total_orders = df["Order ID"].nunique()
total_customers = df["Customer ID"].nunique()
average_order_value = total_revenue / total_orders

print("Total Revenue: $", round(total_revenue, 2))
print("Total Orders:", total_orders)
print("Total Customers:", total_customers)
print("Average Revenue per Order: $", round(average_order_value, 2))
print("Yearly_Sales:", yearly_sales)


# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:




