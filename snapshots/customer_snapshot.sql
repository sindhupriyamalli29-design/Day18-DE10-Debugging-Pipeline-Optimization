
{% snapshot customer_snapshot %}

{{
    config(
        target_schema='main',
        unique_key='customer_id',
        strategy='check',
        check_cols=['customer_name', 'city'],
        invalidate_hard_deletes=True
    )
}}

SELECT
    customer_id,
    customer_name,
    city
FROM {{ source('retail_raw', 'customer_master') }}

{% endsnapshot %}
