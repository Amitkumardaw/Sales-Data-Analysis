# Sales Data Analysis

End-to-end retail sales data analysis across **Excel**, **SQL**, **Python**, and **Power BI** to examine revenue patterns across locations, outlet types, outlet sizes, outlet ages, and MRP segments.

---

## Tools & Technologies Used
* **Excel:** Initial data inspection, basic cleanup, and modified sales dataset preparation
* **SQL:** Data querying, aggregations, and filtering across sales and outlet attributes
* **Python (`pandas`, `matplotlib`):** Data cleaning, grouping (`groupby`), age/binning calculations, correlation/cross-tab analysis, and exploratory insights
* **Power BI:** Interactive sales dashboard with custom DAX measures, KPI cards, and slicers

---

## Repository Structure & File Contents
* **Excel (`Big Sales Data modified` / `.xlsx` or `.csv`):** Contains item details (`Item Code`, `Item Weight`, `Fat Content`, `Item Visibility`, `Item Type`, `Item MRP`) and outlet/sales details (`Outlet Identifier`, `Outlet Estd Year`, `Outlet Size`, `Location Type`, `Outlet Type`, `Outlet Sales`)
* **SQL (`sales_queries.sql`):** Queries covering location-wise sales, outlet-wise performance, category summaries, and segmented sales checks
* **Python (`Python_File.py`):** Step-by-step analysis script including:
  * Outlet-level sales aggregation by `Outlet_Size` (`Total_Sales`, `Average_Sales`, `Record_Count`) sorted by `Average_Sales`
  * Outlet age (`Outlet_Age`) and age-group / size effect exploration
  * Item fat content standardization, category (`Item_Type`) performance, visibility checks, and multi-column cross-tabulations
* **Power BI (`sales_dashboard.pbix` & Dashboard Screenshots):** Interactive report with DAX measures (total/average sales, MRP metrics, counts, and High/Medium/Low MRP segments) with locked layout and slicers

---

## Key Analysis & Findings
* **Location & Outlet Performance:** Evaluated total and average sales across locations (`Tier 1`, `Tier 3`, etc.) and outlet formats (`Grocery Store`, `Supermarket Type1/2/3`, etc.) to see where volume vs. per-entry value is strongest.
* **MRP Segmentation (High, Medium, Low):** Compared how different price tiers perform across outlets and locations.
* **Outlet Size & Outlet Age:** Analyzed how store size (`Small`, `Medium`, `High`, etc.) and outlet age (based on establishment year) relate to total sales, average sales, and record counts.
* **Product & Shelf Factors:** Checked `Item_Fat_Content`, `Item_Type`, and `Item_Visibility` relationships with sales to spot high-performing categories and display/data gaps.

---

## How to Use
1. Open the **Power BI** file (or view the dashboard screenshots) for an interactive visual overview.
2. Check the **SQL** and **Python** files to follow the step-by-step data checks and aggregations.
3. Refer to the **Excel / data** files for the underlying sales columns and structure.
4. open the Python.py File for another understsnding of the key findings of the business related problem statement.
