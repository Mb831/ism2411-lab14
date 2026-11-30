# Reflection Questions

# 1. Filling missing values is the hardest decision for me.
# I would want to know why the values are missing before
# deciding whether to fill them or remove the rows.

# 2. My comments explain why I made each cleaning decision.
# This helps someone else understand why certain data
# was removed or changed.

# 3. I was surprised that some quantities were 9999.
# I also learned that negative revenue can represent
# customer returns instead of mistakes.

import pandas as pd

# Exercise 1
df = pd.read_csv('data/messy_sales.csv')

df.info()
print(df.isnull().sum())
# Data quality issues:
# Order ID has 31 missing values.
# Order Date has 25 missing values.
# Quantity Sold has 94 missing values.
# Unit Price is stored as text but should be a float.

# Exercise 2
df.columns = df.columns.str.lower().str.replace(' ', '_')
print(df.columns.tolist())

# Exercise 3
print("Before cleaning:", df.shape)

# Drop missing order IDs and dates because they are essential.
df = df.dropna(subset=['order_id', 'order_date'])

# Fill missing quantities with the mean to avoid losing orders.
df['quantity_sold'] = df['quantity_sold'].fillna(df['quantity_sold'].mean())

print("After cleaning:", df.shape)
print(df.isnull().sum())

# Exercise 4
df['order_date'] = pd.to_datetime(df['order_date'], errors='coerce')
print("Invalid dates:", df['order_date'].isnull().sum())

df['unit_price'] = df['unit_price'].str.replace('$', '', regex=False).str.replace(',', '', regex=False).astype(float)

df['quantity_sold'] = df['quantity_sold'].astype(int)

df['revenue'] = (df['unit_price'] * df['quantity_sold']).round(2)

print(df.dtypes)

# Exercise 5
print("Duplicates:", df.duplicated().sum())

df = df.drop_duplicates()

print("After removing duplicates:", df.shape)

# Exercise 6
print(df.describe())

# Negative revenue may represent customer returns.
# A quantity of 9999 is unusually high and is a data entry error.

# Remove placeholder quantities because they are not real orders.
df = df[df['quantity_sold'] != 9999]

print("Final shape:", df.shape)

# Exercise 7
df.to_csv('data/clean_sales.csv', index=False)

reloaded = pd.read_csv('data/clean_sales.csv')
reloaded.info()

# Parse dates because CSV files do not preserve date types.
reloaded = pd.read_csv('data/clean_sales.csv', parse_dates=['order_date'])
reloaded.info()

