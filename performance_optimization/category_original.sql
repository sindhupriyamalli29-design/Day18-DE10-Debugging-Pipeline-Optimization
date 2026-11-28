select
    p.category,
    sum(f.net_sales) as total_net_sales
from bench_sales f
join bench_products p
    on f.product_id = p.product_id
group by p.category
order by total_net_sales desc;
