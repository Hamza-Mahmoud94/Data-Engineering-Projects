SELECT 
    country, 
    product_name, 
    COUNT(order_id) as total_orders, 
    sum(amount) as total_revenue,
    {{ dynamic_partition('order_date', 'MONTH') }}
FROM {{ ref('stg_sales') }}
GROUP BY 1, 2, 5