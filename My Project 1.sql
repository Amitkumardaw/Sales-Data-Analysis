create table sales_data (

Item_Code varchar (100),
Item_Weight	decimal (6,2),
Fat_Content	varchar (20),
Item_Visibility	decimal (10,2),
Item_Type	varchar(50),
Item_MRP	Decimal(8,0),
Outlet_Identifier	varchar (20),
Outlet_Estd_Year	int,
Outlet_Size	varchar (20),
Location_Type	varchar (20),
Outlet_Type	varchar (50),
Outlet_Sales decimal (10,2)
);


select * from sales_data;

01 -- Total unique items and unique outlets.

select count(*) as total_rows,
count(distinct item_code) as unique_items,
count(distinct outlet_identifier) as unique_outlets
from sales_data;

02 -- Find all null values.

select 
count(*) filter (where item_weight is null) as null_weight,
count(*) filter (where fat_content is null or (fat_content) = ' ') as missing_fat,
count(*) filter (where item_mrp is null) as null_mrp,
count(*) filter (where item_visibility = 0.00) as null_item_visibility
from sales_data;

03 -- Find Avg,Min,Max Mrp of all Item type.

select item_type,
count(*) as record_count,
round(avg(item_mrp),2) as avg_mrp,
round(min(item_mrp),2) as min_mrp,
round(max(item_mrp),2) as max_mrp
from sales_data
group by item_type
order by avg_mrp desc;

04 -- Find product of highest MRP product

with ranked_product as (
select * ,
dense_rank() over (partition by item_type order by item_mrp desc) as price_rank
from sales_data
)
select * from ranked_product
where price_rank <= 3;

05 -- Find types of item in every outlet.

select outlet_identifier,
count(*)as total_listing,
count (distinct item_code) as distinct_items,
round(avg(item_mrp),2) as avg_outlet_mrp
from sales_data
group by outlet_identifier
order by total_listing desc;

06 -- Find Total and average sales by outlet type

select outlet_type,
count(*)as transaction_count,
round(sum(outlet_sales),2)as total_sales,
round(avg(outlet_sales),2)as average_sales
from sales_data
group by outlet_type
order by total_sales desc;

07 -- Find total sales and Average sales with reference to location type and outlet size.

select location_type, outlet_size,
round(sum(outlet_sales),2) as Total_sales,
round(avg(outlet_sales),2) as Average_sales
from sales_data
group by location_type,outlet_size
order by location_type,Total_sales,Average_sales desc;

08 -- Find Total number of outlets and type of outlets opens in each year.

select 
    Outlet_Estd_Year,
    COUNT(DISTINCT Outlet_Identifier) as Total_Outlets,
    count(distinct case when Location_Type = 'Tier 1' then Outlet_Identifier end) as Tier_1,
    count(distinct case when Location_Type = 'Tier 2' then Outlet_Identifier end) as Tier_2,
    count(distinct case when Location_Type = 'Tier 3' then Outlet_Identifier end) as Tier_3
from sales_data
group by Outlet_Estd_Year
order by Outlet_Estd_Year;






select * from sales_data;












