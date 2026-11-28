
WITH distinct_order_dates AS (
    SELECT DISTINCT order_date
    FROM {{ ref('stg_retail_orders') }}
)

SELECT
    order_date AS date_key,
    EXTRACT(YEAR FROM order_date) AS year,
    EXTRACT(MONTH FROM order_date) AS month,
    EXTRACT(DAY FROM order_date) AS day,
    EXTRACT(QUARTER FROM order_date) AS quarter,
    STRFTIME(order_date, '%A') AS day_name
FROM distinct_order_dates
