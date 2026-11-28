with sales_by_product as (
    select
        product_id,
        sum(net_sales) as product_net_sales
    from bench_sales
    group by product_id
)

select
    p.category,
    sum(f.product_net_sales) as total_net_sales
from sales_by_product f
join bench_products p
    on f.product_id = p.product_id
group by p.category
order by total_net_sales desc;
