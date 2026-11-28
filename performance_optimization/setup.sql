create table bench_products as
select
    i::integer as product_id,
    'Category ' || (i % 20)::varchar as category
from range(1, 10001) as ids(i);

create table bench_sales as
select
    (i + 1)::integer as order_id,
    (i % 10000 + 1)::integer as product_id,
    date '2024-01-01' + (i % 730)::integer as order_date,
    ((i % 10000 + 1) * 0.01)::decimal(12, 2) as net_sales
from range(1000000) as ids(i);
