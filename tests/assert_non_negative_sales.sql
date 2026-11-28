
-- Return rows where sales amounts are invalid.
-- A passing dbt test should return zero rows.

SELECT
    sales_key,
    sales_amount
FROM {{ ref('fact_sales') }}
WHERE sales_amount < 0
