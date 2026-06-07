{{ config(materialized='view') }}

SELECT 
    order_id,
    product_name,
    amount,
    country,
    order_date,
    {{ dynamic_partition('order_date', 'MONTH') }}
FROM `analytics-427222.analytics.raw_sales;`