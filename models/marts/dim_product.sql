
SELECT DISTINCT
    product_id AS product_key,
    product_id,
    product_name,
    category
FROM {{ ref('stg_retail_orders') }}
