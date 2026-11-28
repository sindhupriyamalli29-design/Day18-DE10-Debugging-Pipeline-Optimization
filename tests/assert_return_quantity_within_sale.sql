with returns_by_order as (
    select
        order_id,
        sum(return_quantity) as returned_quantity
    from {{ ref('fact_returns') }}
    group by order_id
)

select
    returns_by_order.order_id,
    returns_by_order.returned_quantity,
    sales.quantity as sold_quantity
from returns_by_order
inner join {{ ref('fact_sales') }} as sales
    on returns_by_order.order_id = sales.order_id
where returns_by_order.returned_quantity > sales.quantity
