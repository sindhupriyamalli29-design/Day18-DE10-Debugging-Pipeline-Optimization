
from pathlib import Path
import duckdb

sql_file = Path(__file__).with_name("debug_fanout_join.sql")

query = sql_file.read_text(encoding="utf-8")

connection = duckdb.connect(":memory:")

result = connection.execute(query).df()

print("\nSQL Debugging - Row Count Verification")
print(result.to_string(index=False))

connection.close()
