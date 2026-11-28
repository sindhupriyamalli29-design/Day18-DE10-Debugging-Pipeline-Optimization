
SELECT
    order_id,
    customer_id,
    product_id,
    store_id,
    order_date,
    quantity,
    sales_amount,
    discount_amount,
    sales_amount - discount_amount AS net_sales
FROM {{ ref('stg_retail_orders') }}
WHERE order_id IS NOT NULL
  AND quantity > 0
  AND sales_amount >= 0
  AND discount_amount >= 0
  AND discount_amount <= sales_amount
