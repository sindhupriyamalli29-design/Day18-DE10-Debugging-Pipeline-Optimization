with distinct_order_dates as (
    select distinct order_date
    from bench_sales
)

select
    order_date as date_key,
    extract(year from order_date) as year,
    extract(month from order_date) as month,
    extract(day from order_date) as day,
    extract(quarter from order_date) as quarter,
    strftime(order_date, '%A') as day_name
from distinct_order_dates;
