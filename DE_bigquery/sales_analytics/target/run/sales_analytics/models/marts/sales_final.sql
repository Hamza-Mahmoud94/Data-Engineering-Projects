

  create or replace view `analytics-427222`.`analytics`.`sales_final`
  OPTIONS()
  as SELECT 
    country, 
    product_name, 
    COUNT(order_id) as total_orders, 
    sum(amount) as total_revenue,
    
    CASE 
        WHEN DATE(order_date) >= DATE_SUB(CURRENT_DATE(), INTERVAL 1 MONTH) THEN 'recent'

        ELSE 'historic'
    END AS partition_group

FROM `analytics-427222`.`analytics`.`stg_sales`
GROUP BY country, product_name, partition_group;

