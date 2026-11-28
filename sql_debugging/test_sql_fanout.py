
from pathlib import Path
import duckdb


def test_sql_fanout_join():
    sql_file = Path(__file__).with_name(
        "debug_fanout_join.sql"
    )

    query = sql_file.read_text(encoding="utf-8")

    with duckdb.connect(":memory:") as con:
        result = con.execute(query).fetchone()

    original_rows, customer_rows, cleaned_rows, joined_rows = result

    # Verify original sample data
    assert original_rows == 3
    assert customer_rows == 4

    # Verify duplicate customer removal
    assert cleaned_rows == 3

    # Verify join does not increase order count
    assert joined_rows == original_rows
