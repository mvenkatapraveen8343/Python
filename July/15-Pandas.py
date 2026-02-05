#A.Series (1D Data) - A Series is a one-dimensional labeled array.

import pandas as pd

#Example: Product Prices

product_prices = pd.Series([2999, 15999, 52999, 4999, 1999],
index=["Wireless Earbuds", "Smartphone", "Laptop", "Smartwatch", "Bluetooth Speaker"])
print(product_prices)

#B.DataFrame (2D Data) - A DataFrame is a two-dimensional table with labeled rows and columns.

#Example: Product Details

data = {"Product": ["Wireless Earbuds", "Smartphone", "Laptop","Smartwatch", "Bluetooth Speaker"],
        "Brand": ["SoundMax", "TechNova", "ByteCore", "TimeTrack","EchoBoom"],
        "Price": [2999, 15999, 52999, 4999, 1999],
        "Stock": [50, 30, 20, 40, 60]
        }
df = pd.DataFrame(data)
print(df)

#3.Data Selection & Filtering - Selecting Columns

print(df["Product"]) # Single column
print(df[["Product", "Price"]]) # Multiple columns

#Filtering Rows

filtered_df = df[df["Price"] > 10000]
print(filtered_df)

#Using .loc[] and .iloc[]

print(df.loc[1, "Product"]) # Select by label
print(df.iloc[1, 2]) # Select by position

#4.Data Cleaning & Transformation - Handling Missing Values

df.dropna() # Remove missing values
df.fillna(0) # Fill missing values with 0
#df.interpolate() # Fill missing values using interpolation

#Changing Data Types

df["Price"] = df["Price"].astype(float)

#Renaming Columns

df.rename(columns={"Product": "Product Name"}, inplace=True)

#Dropping Columns

df.drop(columns=["Stock"], inplace=True)

#5.Aggregation & Grouping - Using .groupby()

grouped = df.groupby("Brand")["Price"].mean()
print(grouped)

#Using .agg() for Multiple Aggregations

df.groupby("Brand").agg({"Price": ["mean", "max", "min"]})

#6.Sorting & Ranking

df.sort_values(by="Price", ascending=False)
df["Rank"] = df["Price"].rank(ascending=False)

#7.Merging & Joining DataFrames - Concatenation

df_combined = pd.concat([df1, df2], axis=0) # Row-wise
df_combined = pd.concat([df1, df2], axis=1) # Column-wise

#Merging

df_merged = pd.merge(df1, df2, on="Product", how="inner") #Inner, Left, Right, Outer

#8.Pivot Tables & Cross Tabulation - Pivot Table

df.pivot_table(values="Price", index="Brand", columns="Stock",aggfunc="mean")

#Cross Tabulation

pd.crosstab(df["Brand"], df["Stock"])

#9. Working with Time Series

df["Purchase Date"] = pd.to_datetime(df["Purchase Date"])
df.set_index("Purchase Date", inplace=True)
df.resample("M").mean() # Resample data monthly

#10. Visualization with Pandas

df["Price"].plot(kind="bar", color="blue", title="Product Prices")
df.plot(x="Product", y="Price", kind="scatter", title="Product Price Distribution")
