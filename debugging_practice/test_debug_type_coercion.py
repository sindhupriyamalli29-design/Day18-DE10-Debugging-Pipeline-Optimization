
import pandas as pd
import pytest

from debug_type_coercion import transform_amounts


def test_amount_conversion():
    orders = pd.DataFrame({
        "order_id": [101, 102, 103],
        "amount": ["1000", "2000", "1500"]
    })

    result = transform_amounts(orders)

    # Verify amounts are numeric
    assert pd.api.types.is_numeric_dtype(result["amount"])

    # Verify total sales amount
    assert result["amount"].sum() == 4500

    # Verify row count remains unchanged
    assert len(result) == len(orders)


def test_invalid_amount_rejected():
    orders = pd.DataFrame({
        "order_id": [101, 102],
        "amount": ["1000", "invalid"]
    })

    # Invalid numeric values must raise an error
    with pytest.raises(ValueError):
        transform_amounts(orders)
