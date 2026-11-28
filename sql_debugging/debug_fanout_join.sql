
-- Step 1: Sample orders
WITH orders AS (
    SELECT 101 AS order_id, 1 AS customer_id, 1000 AS amount
    UNION ALL
    SELECT 102, 2, 2000
    UNION ALL
    SELECT 103, 3, 1500
),

-- Step 2: Customer data containing a duplicate
customers AS (
    SELECT 1 AS customer_id, 'A' AS customer_name
    UNION ALL
    SELECT 1, 'A'
    UNION ALL
    SELECT 2, 'B'
    UNION ALL
    SELECT 3, 'C'
),


-- Step 3: Remove identical duplicate customer records
clean_customers AS (
    SELECT DISTINCT
        customer_id,
        customer_name
    FROM customers
),

-- Step 4: Join orders with cleaned customers
joined_data AS (
    SELECT
        o.order_id,
        o.customer_id,
        o.amount,
        c.customer_name
    FROM orders o
    LEFT JOIN clean_customers c
        ON o.customer_id = c.customer_id
)

-- Step 5: Verify row counts
SELECT
    (SELECT COUNT(*) FROM orders) AS original_rows,
    (SELECT COUNT(*) FROM customers) AS customer_rows,
    (SELECT COUNT(*) FROM clean_customers) AS cleaned_customer_rows,
    (SELECT COUNT(*) FROM joined_data) AS joined_rows;
