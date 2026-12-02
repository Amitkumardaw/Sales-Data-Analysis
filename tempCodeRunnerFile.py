print(df.isnull().sum())  # 2389 null vlaues in Item_weight column
# print(df.duplicated().sum()) # 0 duplicate vlaue

# # Calculate Total and average sales

# total_sales= df["Item_Outlet_Sales"].sum()
# Average_sales= df["Item_Outlet_Sales"].mean()

# print("Total sales :",round(total_sales,2))
# print("Average sales :",round(Average_sales,2))

# # Total sales by each location

# Location_Sales= (df.groupby("Outlet_Location_Type")["Item_Outlet_Sales"]
#                 .agg(["count","sum","mean"])    
#                 .sort_values(by="sum",ascending=False))
# print(Location_Sales)

# # sales performence by outlet_type

# Outlet_sales= (df.groupby("Outlet_Type")["Item_Outlet_Sales"]
#                .agg(["count","sum","mean"])
#                .sort_values(by="sum",ascending=False))
# print(Outlet_sales)
