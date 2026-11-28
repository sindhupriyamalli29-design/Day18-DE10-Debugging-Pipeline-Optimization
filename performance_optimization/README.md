# Day 18 DuckDB query benchmark

After execution approval, run `python performance_optimization/run_benchmark.py` from the Day 18 `retail_dbt` directory using Python 3.9 or later with the existing DuckDB package.

The runner uses separate in-memory connections for the edge cases and timed workload. It loads 1,000,000 synthetic sales and 10,000 synthetic products once for the timed workload. Each query pair uses the same tables. The original SQL mirrors the app category query and dbt date model with synthetic relation names and a typed sales date.

The runner compares the output schemas and runs `EXCEPT ALL` in each direction before profiling. It checks that the category query excludes an unmatched product and preserves an all-null amount group. It also checks that duplicate null dates produce one all-null dimension row.

Each variant receives one warm-up and seven measured runs with alternating order. The comparison uses the median of DuckDB's displayed `Total Time` values. A positive difference means the candidate median was lower. Display precision can hide small differences, and the synthetic workload cannot establish production performance.

Each run creates a timestamped directory under `results/` with the exact benchmark SQL, validation metadata, a plan for each warm-up and measured run, raw timings, and a comparison table. Capture the validation output, the four query plans with their relevant operators and total times, and the final comparison table for training evidence.
