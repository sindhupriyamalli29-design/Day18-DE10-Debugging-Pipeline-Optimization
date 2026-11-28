select
    return_id,
    order_id,
    return_date,
    return_quantity,
    return_amount
from {{ ref('stg_retail_returns') }}
