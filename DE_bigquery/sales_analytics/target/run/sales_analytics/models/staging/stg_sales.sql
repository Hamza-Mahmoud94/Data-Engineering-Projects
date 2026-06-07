

  create or replace view `analytics-427222`.`analytics`.`stg_sales`
  OPTIONS()
  as 

SELECT 
    order_id,
    product_name,
    amount,
    country,
    order_date,
    
    CASE 
        WHEN DATE(order_date) >= DATE_SUB(CURRENT_DATE(), INTERVAL 1 MONTH) THEN 'recent'

        ELSE 'historic'
    END AS partition_group

FROM `analytics-427222.analytics.raw_sales;`;

