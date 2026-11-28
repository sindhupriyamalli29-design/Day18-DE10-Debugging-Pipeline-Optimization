

SELECT
    dbt_scd_id AS customer_key,
    customer_id,

    CASE
        WHEN customer_name IS NULL THEN NULL
        ELSE '***MASKED***'
    END AS customer_name,

    city,
    dbt_valid_from AS valid_from,
    dbt_valid_to AS valid_to,

    CASE
        WHEN dbt_valid_to IS NULL THEN TRUE
        ELSE FALSE
    END AS is_current

FROM {{ ref('customer_snapshot') }}
