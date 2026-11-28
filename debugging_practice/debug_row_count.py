
import pandas as pd

orders = pd.DataFrame({
    "order_id": [101, 102, 103],
    "customer_id": [1, 2, 3],
    "amount": [1000, 2000, 1500]
})

customers = pd.DataFrame({
    "customer_id": [1, 1, 2, 3],
    "customer_name": ["A", "A", "B", "C"]
})



def transform_orders(orders_df, customers_df):
    # Remove duplicate customer records
    clean_customers = customers_df.drop_duplicates(
        subset=["customer_id"]
    )

    # Join orders with cleaned customer data
    result = orders_df.merge(
        clean_customers,
        on="customer_id",
        how="left",
        validate="many_to_one"
    )

    print("Original rows:", len(orders_df))
    print("Transformed rows:", len(result))

    return result




if __name__ == "__main__":
    final_df = transform_orders(orders, customers)
    print(final_df)
