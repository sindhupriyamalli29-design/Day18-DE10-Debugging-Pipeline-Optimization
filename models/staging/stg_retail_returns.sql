with raw_returns as (
    select
        nullif(trim(return_id), '') as return_id,
        trim(order_id) as order_id,
        trim(return_date) as return_date,
        trim(return_quantity) as return_quantity,
        trim(return_amount) as return_amount
    from {{ source('retail_raw', 'retail_returns') }}
)

select
    return_id,
    case when regexp_full_match(order_id, '[0-9]+')
        then try_cast(order_id as integer)
    end as order_id,
    case when regexp_full_match(return_date, '[0-9]{4}-[0-9]{2}-[0-9]{2}')
        then try_cast(return_date as date)
    end as return_date,
    case when regexp_full_match(return_quantity, '-?[0-9]+')
        then try_cast(return_quantity as integer)
    end as return_quantity,
    case when regexp_full_match(return_amount, '-?[0-9]+([.][0-9]{1,2})?')
        then try_cast(return_amount as decimal(12, 2))
    end as return_amount
from raw_returns
