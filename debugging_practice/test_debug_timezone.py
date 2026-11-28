
import pandas as pd

from debug_timezone import transform_timestamps


def test_timezone_conversion():
    orders = pd.DataFrame({
        "order_id": [101, 102],
        "order_time": [
            "2026-11-28 10:00:00",
            "2026-11-28 15:30:00"
        ]
    })

    result = transform_timestamps(orders)

    # Verify timezone is UTC
    assert str(result["order_time"].dt.tz) == "UTC"

    # Verify correct timestamp conversions
    assert result["order_time"].iloc[0] == pd.Timestamp(
        "2026-11-28 04:30:00",
        tz="UTC"
    )

    assert result["order_time"].iloc[1] == pd.Timestamp(
        "2026-11-28 10:00:00",
        tz="UTC"
    )

    # Verify row count remains unchanged
    assert len(result) == len(orders)
