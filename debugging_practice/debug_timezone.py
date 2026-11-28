
import pandas as pd

# Example order timestamp from an Indian source
orders = pd.DataFrame({
    "order_id": [101, 102],
    "order_time": [
        "2026-11-28 10:00:00",
        "2026-11-28 15:30:00"
    ]
})



def transform_timestamps(df):
    result = df.copy()

    # Convert source timestamps to datetime
    result["order_time"] = pd.to_datetime(
        result["order_time"]
    )

    # Source timestamps are in Indian Standard Time
    result["order_time"] = (
        result["order_time"]
        .dt.tz_localize("Asia/Kolkata")
        .dt.tz_convert("UTC")
    )

    return result



if __name__ == "__main__":
    transformed = transform_timestamps(orders)

    print("Original timestamps:")
    print(orders)

    print("\nTransformed timestamps:")
    print(transformed)

    print("\nTimezone:")
    print(transformed["order_time"].dt.tz)
