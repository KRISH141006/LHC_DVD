# 'order_details_id', 'order_id', 'pizza_id', 'quantity', 'order_date','order_time', 'unit_price', 'total_price', 'pizza_size','pizza_category', 'pizza_ingredients', 'pizza_name'

# importing data
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
data = pd.read_excel(r"D:\E_drive\d_drive\sem_4\DVD\LHC\Questions\1_PYTHON\1_PYTHON\PYTHON TASK 1\Pizza Sales.xlsx")


# Question 1

# basic info
print('Basic Information about data')
print(data.info())
print(data.describe(),"\n\n")

# missing values
print('checking if null values are there or not')
print(data.isnull().sum())

# convert date & time
data['order_date'] = pd.to_datetime(data['order_date'])
data['order_time'] = pd.to_datetime(data['order_time'], format='%H:%M:%S').dt.time

# revenue check
print('total_revenue : ',data['total_price'].sum())

# on which date how many orders are there
print('on which date how many orders are there')
orders_by_date = data.groupby('order_date')['order_id'].count()
print(orders_by_date,'\n\n')

# pizza category popularity
print('pizza category popularity')
category_sales = data.groupby('pizza_category')['quantity'].sum()
print(category_sales,'\n\n')

# pizza size popularity
print('pizza size popularity')
size_sales = data.groupby('pizza_size')['quantity'].sum()
print(size_sales,'\n\n')

# revenue by category
print('revenue by category')
revenue_category = data.groupby('pizza_category')['total_price'].sum()
print(revenue_category)


# Quesion 2

# convert types
data['order_date'] = pd.to_datetime(data['order_date'])
data['order_time'] = pd.to_datetime(data['order_time'], format='%H:%M:%S')

# new features
data['hour'] = data['order_time'].dt.hour
data['day'] = data['order_date'].dt.day_name()

# revenue
data['revenue'] = data['quantity'] * data['unit_price']

# time slots
def get_slot(h):
    if h < 12:
        return 'Morning'
    elif h < 16:
        return 'Afternoon'
    elif h < 20:
        return 'Evening'
    else:
        return 'Night'

data['time_slot'] = data['hour'].apply(get_slot)

print(data.info())

# Question 3

# a - line chart
sales_trend = data.groupby('order_date')['revenue'].sum()

plt.plot(sales_trend)
plt.title("Sales Trend Over Time")
plt.xlabel("Date")
plt.ylabel("Revenue")
plt.show()

# b - bar chart
category_rev = data.groupby('pizza_category')['revenue'].sum()

category_rev.plot(kind='bar')
plt.title("Revenue by Category")
plt.xlabel("Category")
plt.ylabel("Revenue")
plt.show()

# c - pie chart 
size_dist = data.groupby('pizza_size')['quantity'].sum()

size_dist.plot(kind='pie', autopct='%1.1f%%')
plt.title("Pizza Size Distribution")
plt.ylabel("")
plt.show()

# d - scatter plot
plt.scatter(data['quantity'], data['revenue'])
plt.xlabel("Quantity")
plt.ylabel("Revenue")
plt.title("Quantity vs Revenue")
plt.show()

# e - bar chart
hourly = data.groupby('hour')['order_id'].count()

hourly.plot(kind='bar')
plt.title("Orders by Hour")
plt.xlabel("Hour")
plt.ylabel("Orders")
plt.show()

# f - heatmap
pivot = data.pivot_table(values='order_id', index='day', columns='hour', aggfunc='count')

sns.heatmap(pivot, cmap='coolwarm')
plt.title("Day vs Hour Heatmap")
plt.show()


# Question 4

fig, axes = plt.subplots(3, 2, figsize=(15, 12))

axes[0,0].plot(sales_trend)
axes[0,0].set_title("Sales Trend")

category_rev.plot(kind='bar', ax=axes[0,1])
axes[0,1].set_title("Category Revenue")

size_dist.plot(kind='pie', ax=axes[1,0])

axes[1,1].scatter(data['quantity'], data['revenue'])

hourly.plot(kind='bar', ax=axes[2,0])

sns.heatmap(pivot, ax=axes[2,1])

plt.tight_layout()
plt.show()


