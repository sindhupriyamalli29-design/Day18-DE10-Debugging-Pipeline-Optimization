
import pandas as pd

from debug_row_count import transform_orders


def test_fanout_join_regression():
    orders = pd.DataFrame({
        "order_id": [101, 102, 103],
        "customer_id": [1, 2, 3],
        "amount": [1000, 2000, 1500]
    })

    customers = pd.DataFrame({
        "customer_id": [1, 1, 2, 3],
        "customer_name": ["A", "A", "B", "C"]
    })

    result = transform_orders(orders, customers)

    assert len(result) == len(orders)
    assert result["order_id"].is_unique
    assert result["amount"].sum() == 4500
    assert result.loc[
        result["order_id"] == 101,
        "customer_name"
    ].iloc[0] == "A"
