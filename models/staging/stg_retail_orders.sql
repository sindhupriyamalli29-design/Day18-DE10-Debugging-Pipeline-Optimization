
SELECT
    CAST(order_id AS INTEGER) AS order_id,
    CAST(customer_id AS INTEGER) AS customer_id,
    TRIM(customer_name) AS customer_name,
    CAST(product_id AS INTEGER) AS product_id,
    TRIM(product_name) AS product_name,
    TRIM(category) AS category,
    CAST(store_id AS INTEGER) AS store_id,
    TRIM(store_name) AS store_name,
    TRIM(location) AS store_location,
    CAST(order_date AS DATE) AS order_date,
    CAST(quantity AS INTEGER) AS quantity,
    CAST(sales_amount AS DECIMAL(12,2)) AS sales_amount,
    CAST(discount_amount AS DECIMAL(12,2)) AS discount_amount
FROM {{ source('retail_raw', 'retail_orders') }}
