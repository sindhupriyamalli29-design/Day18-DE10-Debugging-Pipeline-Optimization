
import pandas as pd

orders = pd.DataFrame({
    "order_id": [101, 102, 103],
    "amount": ["1000", "2000", "1500"]
})



def transform_amounts(df):
    result = df.copy()

    # Convert sales amounts to numeric values
    result["amount"] = pd.to_numeric(
        result["amount"],
        errors="raise"
    )

    return result



if __name__ == "__main__":
    transformed = transform_amounts(orders)

    print("Original data types:")
    print(orders.dtypes)

    print("\nTransformed data types:")
    print(transformed.dtypes)

    print("\nTotal amount:")
    print(transformed["amount"].sum())
