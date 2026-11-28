
SELECT DISTINCT
    store_id AS store_key,
    store_id,
    store_name,
    store_location
FROM {{ ref('stg_retail_orders') }}
