select
    return_id,
    order_id,
    return_date,
    return_quantity,
    return_amount
from {{ ref('stg_retail_returns') }}
where return_quantity <= 0
   or return_amount < 0
