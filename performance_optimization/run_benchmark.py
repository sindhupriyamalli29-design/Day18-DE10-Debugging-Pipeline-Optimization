import csv
import json
import re
from datetime import datetime, timezone
from decimal import Decimal
from pathlib import Path
from statistics import median

import duckdb


ROOT = Path(__file__).resolve().parent
QUERIES = ("category", "dim_date")
VARIANTS = ("original", "optimized")
MEASURED_RUNS = 7
THREADS = 1
TIME_PATTERN = re.compile(r"Total Time:\s*([0-9]+(?:\.[0-9]+)?)\s*(ms|µs|μs|us|ns|s)\b")
SECONDS_PER_UNIT = {
    "s": Decimal("1"),
    "ms": Decimal("0.001"),
    "µs": Decimal("0.000001"),
    "μs": Decimal("0.000001"),
    "us": Decimal("0.000001"),
    "ns": Decimal("0.000000001"),
}


def check_equivalence(connection, original, optimized):
    original_schema = connection.execute(f"describe {original}").fetchall()
    optimized_schema = connection.execute(f"describe {optimized}").fetchall()
    if original_schema != optimized_schema:
        raise RuntimeError(f"Output schema differs: {original_schema} vs {optimized_schema}")

    counts = connection.execute(f"""
        select
            (select count(*) from (({original}) except all ({optimized})) as original_only),
            (select count(*) from (({optimized}) except all ({original})) as optimized_only)
    """).fetchone()
    if counts != (0, 0):
        raise RuntimeError(f"EXCEPT ALL found differences (original-only, optimized-only): {counts}")
    return {
        "columns": [{"name": column[0], "type": column[1]} for column in original_schema],
        "original_only": counts[0],
        "optimized_only": counts[1],
    }


def check_edge_cases(queries):
    with duckdb.connect(":memory:") as connection:
        connection.execute("""
            create table bench_sales (
                order_id integer, product_id integer, order_date date, net_sales decimal(12, 2)
            );
            create table bench_products (product_id integer, category varchar);
            insert into bench_products values (1, 'Matched'), (2, 'Null amounts');
            insert into bench_sales values
                (1, 1, null, 10.00),
                (2, 1, null, 5.00),
                (3, 99999, date '2024-01-01', 99.00),
                (4, 2, date '2024-01-01', null);
        """)
        checks = {}
        for name, (original, optimized) in queries.items():
            checks[name] = check_equivalence(connection, original, optimized)
            rows = connection.execute(optimized).fetchall()
            if name == "category":
                expected = {("Matched", Decimal("15.00")), ("Null amounts", None)}
                if set(rows) != expected or len(rows) != len(expected):
                    raise RuntimeError(f"Unmatched product or null amount handling changed: {rows}")
            elif len(rows) != 2 or rows.count((None,) * 6) != 1:
                raise RuntimeError(f"Null date handling changed: {rows}")
        return checks


def profile(connection, query, plan_path):
    rows = connection.execute(f"explain analyze {query}").fetchall()
    plan = "\n\n".join(value for _, value in rows)
    plan_path.write_text(plan + "\n", encoding="utf-8")
    match = TIME_PATTERN.search(plan)
    if match is None:
        raise RuntimeError(f"No DuckDB Total Time found in {plan_path}")
    return Decimal(match[1]) * SECONDS_PER_UNIT[match[2]]


def main():
    filenames = {
        name: tuple(f"{name}_{variant}.sql" for variant in VARIANTS)
        for name in QUERIES
    }
    setup = (ROOT / "setup.sql").read_text(encoding="utf-8")
    queries = {
        name: tuple((ROOT / filename).read_text(encoding="utf-8").strip().removesuffix(";")
                    for filename in files)
        for name, files in filenames.items()
    }
    run_id = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S_%fZ")
    output = ROOT / "results" / run_id
    sql_dir = output / "sql"
    sql_dir.mkdir(parents=True)
    (sql_dir / "setup.sql").write_text(setup, encoding="utf-8")
    for name, files in filenames.items():
        for filename, query in zip(files, queries[name]):
            (sql_dir / filename).write_text(query + ";\n", encoding="utf-8")

    edge_checks = check_edge_cases(queries)
    plans = output / "plans"
    plans.mkdir()
    comparison = []
    with duckdb.connect(":memory:") as connection:
        connection.execute(f"set threads = {THREADS}")
        connection.execute(setup)
        version, threads = connection.execute(
            "select version(), current_setting('threads')"
        ).fetchone()
        sales, products, dates = connection.execute("""
            select
                (select count(*) from bench_sales),
                (select count(*) from bench_products),
                (select count(distinct order_date) from bench_sales)
        """).fetchone()
        if (sales, products, dates) != (1000000, 10000, 730):
            raise RuntimeError(f"Unexpected fixture counts: {(sales, products, dates)}")

        equivalence = {
            name: check_equivalence(connection, *pair)
            for name, pair in queries.items()
        }
        metadata = {
            "duckdb_version": version,
            "threads": threads,
            "sales_rows": sales,
            "product_rows": products,
            "distinct_dates": dates,
            "warmups_per_variant": 1,
            "measured_runs_per_variant": MEASURED_RUNS,
            "benchmark_equivalence": equivalence,
            "edge_case_equivalence": edge_checks,
        }
        (output / "validation.json").write_text(
            json.dumps(metadata, indent=2) + "\n", encoding="utf-8"
        )

        with (output / "measurements.csv").open("w", newline="", encoding="utf-8") as raw:
            writer = csv.writer(raw)
            writer.writerow(("query", "variant", "phase", "round", "position", "seconds", "plan"))
            for name, pair in queries.items():
                times = {variant: [] for variant in VARIANTS}
                for round_number in range(MEASURED_RUNS + 1):
                    phase = "warmup" if round_number == 0 else "measured"
                    order = (0, 1) if round_number % 2 == 0 else (1, 0)
                    for position, index in enumerate(order, start=1):
                        variant = VARIANTS[index]
                        plan = plans / f"{name}_{variant}_{phase}_{round_number}.txt"
                        seconds = profile(connection, pair[index], plan)
                        writer.writerow((name, variant, phase, round_number, position,
                                         seconds, plan.relative_to(output).as_posix()))
                        raw.flush()
                        if phase == "measured":
                            times[variant].append(seconds)

                original = median(times["original"])
                optimized = median(times["optimized"])
                delta = original - optimized
                percent = f"{delta / original * 100:.2f}%" if original else "n/a"
                observation = (
                    "Same reported median" if delta == 0
                    else "Lower candidate median" if delta > 0
                    else "Higher candidate median"
                )
                comparison.append((name, original, optimized, delta, percent, observation))

    table = [
        "| Query | Original median (s) | Optimized median (s) | Original minus optimized (s) | Difference (%) | Observations |",
        "| --- | ---: | ---: | ---: | ---: | --- |",
    ]
    table.extend("| " + " | ".join(map(str, row)) + " |" for row in comparison)
    summary = "\n".join(table)
    (output / "comparison.md").write_text(summary + "\n", encoding="utf-8")
    print(json.dumps(metadata, indent=2))
    print(summary)
    print(f"Evidence saved to {output}")


if __name__ == "__main__":
    main()
