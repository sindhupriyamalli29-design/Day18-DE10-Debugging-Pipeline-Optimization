
SELECT *
FROM {{ ref('fact_sales') }}
WHERE sales_amount < 0
   OR discount_amount < 0
   OR discount_amount > sales_amount
   OR net_sales <> sales_amount - discount_amount
   OR sales_amount IS NULL
   OR discount_amount IS NULL
   OR net_sales IS NULL
