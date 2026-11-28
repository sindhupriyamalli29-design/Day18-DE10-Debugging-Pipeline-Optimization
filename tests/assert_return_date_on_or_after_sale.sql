select
    return_events.return_id,
    return_events.order_id,
    return_events.return_date,
    sales.date_key as sale_date
from {{ ref('fact_returns') }} as return_events
inner join {{ ref('fact_sales') }} as sales
    on return_events.order_id = sales.order_id
where sales.date_key is null
   or return_events.return_date < sales.date_key
