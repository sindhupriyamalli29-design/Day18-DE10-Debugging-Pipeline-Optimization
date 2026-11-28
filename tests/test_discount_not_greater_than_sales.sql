
-- Test: Discount should not exceed sales amount
-- A passing test returns zero rows.

SELECT
    sales_key,
    sales_amount,
    discount_amount
FROM {{ ref('fact_sales') }}
WHERE discount_amount > sales_amount
