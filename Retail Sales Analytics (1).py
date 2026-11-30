#!/usr/bin/env python
# coding: utf-8

# In[16]:


import pandas as pd

df = pd.read_csv(r"C:\Users\aniru\Desktop\Project\Retail-Sales-Analytics\train.csv\train.csv")

df.info()


# In[17]:


import pandas as pd

df = pd.read_csv(r"C:\Users\aniru\Desktop\Project\Retail-Sales-Analytics\train.csv\train.csv")
df.head()


# In[8]:


# Project Title:- Retail Sales Analytics

#Project Overview
import pandas as pd
import matplotlib.pyplot as plt

#Dataset Overview
df = pd.read_csv(r"C:\Users\aniru\Desktop\Project\Retail-Sales-Analytics\train.csv\train.csv")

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


# In[7]:


print(yearly_sales)


# In[21]:


## Project Conclusion — Retail Sales Analytics

This project explores retail sales data using Python, Pandas and Matplotlib to identify revenue trends, product performance and customer purchasing patterns.

The analysis highlights the following findings:

- Technology is the highest-revenue product category.
- Phones are the strongest-performing subcategory by revenue.
- November records the highest combined monthly revenue, while February records the lowest.
- 2018 has the highest annual revenue in the dataset.
- Shipping duration analysis provides additional insight into operational performance.

The project demonstrates practical skills in data cleaning, exploratory data analysis, aggregation, KPI calculation and data visualisation.

**Business value:** These insights can help businesses understand sales performance, identify high-performing products and investigate seasonal revenue patterns.


# In[ ]:


## Project Overview

This project explores retail sales data using Python to identify sales trends, customer purchasing patterns, and product performance.

The analysis uses Pandas for data manipulation and Matplotlib for data visualisation. It focuses on understanding revenue distribution across product categories, identifying top-performing products, and analysing monthly and yearly sales trends.

**Tools and Technologies:**
- Python
- Jupyter Notebook
- Pandas
- Matplotlib


# In[ ]:


## Dataset Overview

The dataset contains 9,800 retail sales records and 18 columns, covering order details, customer information, product categories, geographical information, and sales values.

Key fields include:
- Order ID and Order Date
- Customer ID and Customer Name
- Category and Sub-Category
- Product Name
- Region, State, and City
- Sales


# In[ ]:


## Data Cleaning and Preparation

The dataset was inspected and prepared before analysis.

The following steps were performed:

- Inspected dataset dimensions, column names, and data types.
- Checked for missing values.
- Checked for duplicate records.
- Converted Order Date and Ship Date into datetime format.
- Created a Shipping Days column to analyse delivery duration.
- Used Pandas for data cleaning and preparation.

The original dataset was retained for reference, while the cleaned dataset (`df_clean`) was used for analysis.


# In[ ]:


## Key Performance Indicators (KPIs)

The following business metrics were calculated:

- **Total Revenue:** Sum of all sales values.
- **Total Orders:** Number of unique order IDs.
- **Total Customers:** Number of unique customer IDs.
- **Average Order Value (AOV):** Total revenue divided by the number of unique orders.
- **Average Shipping Days:** Average time between order date and ship date.

These KPIs provide an overview of overall sales performance and customer activity.


# In[ ]:


## Category and Product Analysis

Sales performance was analysed across product categories and sub-categories.

The analysis compares total revenue, average sales, and transaction counts to identify important product segments.

The results show that Technology generated the highest revenue among the main product categories, while Phones was the leading sub-category by revenue.


# In[ ]:


## Monthly and Yearly Sales Trends

Sales data was grouped by month and year to identify changes in revenue over time.

A monthly revenue analysis was used to identify seasonal patterns, while yearly revenue comparisons helped evaluate annual performance.

Year-over-year revenue growth was also calculated using Pandas to measure changes between consecutive years.


# In[ ]:


## Top 10 Products

The top 10 products were identified by calculating total revenue for each product.

A horizontal bar chart was created to compare their sales performance and highlight the products contributing the most revenue.


# In[ ]:


## Key Business Insights

The exploratory analysis revealed several findings:

1. **Category Performance:** Technology generated the highest revenue among the product categories.
2. **Sub-category Performance:** Phones was the highest-revenue sub-category.
3. **Monthly Trends:** November recorded the highest monthly revenue, while February recorded the lowest.
4. **Yearly Performance:** 2018 had the highest annual revenue, while 2016 had the lowest.
5. **Product Performance:** The top 10 products analysis highlighted the products contributing most to overall revenue.
6. **Outlier Analysis:** Some Phone sales had unusually high values. These were identified for further investigation rather than automatically removed, as they may represent legitimate large purchases.


# In[ ]:


## Conclusion

This project demonstrates how Python can be used to analyse retail sales data and extract meaningful business insights.

Using Pandas and Matplotlib, the analysis covered data preparation, KPI calculation, product performance, and monthly and yearly sales trends.

The findings can help businesses better understand revenue patterns, identify high-performing products, and support data-driven decision-making.

**Future Improvements:**
- Build an interactive dashboard using Power BI.
- Perform deeper customer segmentation.
- Develop sales forecasting models using machine learning.


# In[ ]:





# In[ ]:





# In[ ]:




