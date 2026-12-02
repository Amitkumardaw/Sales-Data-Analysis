with open ("Big Sales Data Cleaned","r") as f:
    Data= f.read()
print(Data)

import pandas as pd
df= pd.read_csv("Big Sales Data Raw.csv",encoding="utf-8")
print(df.head())
print("Total rows & columns: ", df.shape)
print(df)

# Find missing and duplicate value

print(df.isnull().sum())  # 2389 null vlaues in Item_weight column
print(df.duplicated().sum()) # 0 duplicate vlaue

# Calculate Total and average sales

total_sales= df["Item_Outlet_Sales"].sum()
Average_sales= df["Item_Outlet_Sales"].mean()

print("Total sales :",round(total_sales,2))
print("Average sales :",round(Average_sales,2))

# # Total sales by each location

Location_Sales= (df.groupby("Outlet_Location_Type")["Item_Outlet_Sales"]
                .agg(["count","sum","mean"])    
                .sort_values(by="sum",ascending=False))
print(Location_Sales)

# sales performence by outlet_type

Outlet_sales= (df.groupby("Outlet_Type")["Item_Outlet_Sales"]
               .agg(["count","sum","mean"])
               .sort_values(by="sum",ascending=False))
print(Outlet_sales)

# Group MRP in three categories "High, Medium, Low"/

df["MRP_Category"]=pd.qcut(df["Item_MRP"],q=3,
                           labels=["Low_MRP", "Medium_MRP","High_MRP"])
MRP_Sales= (df.groupby("MRP_Category",observed=False)["Item_Outlet_Sales"].agg(["count","sum","mean"]))
print(MRP_Sales)

print(df.columns)

# DF Outlet age from first opening outlet to current year

df["Outlet_Age"]= 2026-df["Outlet_Establishment_Year"]
print(df["Outlet_Establishment_Year","Outlet_Age","Outlet_Size","Item_Outlet_Sales"])

# Effect of Outltet size on sales

Size_effect= df.groupby("Outlet_Size")["Item_Outlet_Sales"].agg(
     Total_Sales= "sum",
     Average_Sales= "mean",
     Record_Count= "count"
     ).sort_values(by="Average_Sales",ascending=False)
print(Size_effect)

# Item_Visibility and Item outlet sales correlation

visibility_correlation =df["Item_Visibility"].corr(df["Item_Outlet_Sales"])
print("Visibility and sales correlation :",visibility_correlation)

# Categorize visibility in three Level ["Low","Medium","High"]

df["Visibility_Level"]= pd.qcut(df["Item_Outlet_Sales"],q=3,labels=["Low","Medium","High"])

visibility_sales= df.groupby("Visibility_Level",observed=False)["Item_Outlet_Sales"].agg(
    Total_sales="sum",
    Average_sales="mean",
    Record_count= "count")

print(visibility_sales)