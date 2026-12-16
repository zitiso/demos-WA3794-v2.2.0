# Nightly order job

Prices each order in a CSV file, saves it to SQLite, and prints a sales report.

## Quickstart

You need Python 3.12 or newer. The job itself uses only the standard library.

```bash
python process_orders.py
```

You should see `Orders processed: 9`, `Total: 1079.60` and one warning about order
1007. Running it again gives the same result.

## What you need to know

- **Input:** `data/orders.csv`. A row with a number that is not valid is skipped and
  reported as a `WARNING`. The other rows are still saved.
- **Output:** `sales.db`, with one row for each order.
- **Running it again is safe.** An order that was already saved is updated, not added
  a second time. See [the decision record](docs/adr-0001-one-row-per-order.md).
- **Discounts and tax** are set at the top of `process_orders.py`.

## Checks

```bash
pytest
ruff check .
ruff format --check .
mypy
```

## Open question

Discount codes must be in capitals, so `vip` gets no discount. This is how the job has
always worked. The business owner should confirm whether it is intended.
