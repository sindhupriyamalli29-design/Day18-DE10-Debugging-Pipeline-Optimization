
SELECT
    order_id AS sales_key,
    order_id,
    customer_id,
    product_id,
    store_id,
    order_date AS date_key,
    quantity,
    sales_amount,
    discount_amount,
    net_sales
FROM {{ ref('int_retail_sales') }}
