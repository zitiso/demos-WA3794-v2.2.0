"""Nightly order job: price each order, save it, and print a sales report.

Run: python process_orders.py
"""

import csv
import sqlite3
from collections.abc import Iterable
from contextlib import closing
from dataclasses import dataclass
from datetime import date
from pathlib import Path

DB = "sales.db"
TAX_RATE = 0.07
DISCOUNTS = {"WELCOME10": 0.10, "VIP": 0.20, "BLACKFRIDAY": 0.30}


@dataclass(frozen=True)
class Order:
    order_id: str
    customer: str
    sku: str
    qty: int
    total: float


def price_order(qty: int, price: float, code: str) -> float:
    """Return the total for one order, with its discount and tax. Unknown codes are ignored."""
    discount = DISCOUNTS.get(code, 0.0)
    return round(qty * price * (1 - discount) * (1 + TAX_RATE), 2)


def parse_order(row: dict[str, str]) -> Order:
    """Turn one CSV row into an Order. Raises ValueError if a number is not valid."""
    qty = int(row["qty"])
    price = float(row["price"])
    return Order(
        order_id=row["order_id"],
        customer=row["customer"],
        sku=row["sku"],
        qty=qty,
        total=price_order(qty, price, row["code"]),
    )


def load_orders(path: Path) -> tuple[list[Order], list[str]]:
    """Return the valid orders, plus one message for each row that was rejected."""
    orders: list[Order] = []
    problems: list[str] = []
    with path.open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            try:
                orders.append(parse_order(row))
            except ValueError as e:
                problems.append(f"Order {row['order_id']} skipped: {e}")
    return orders, problems


def save_orders(conn: sqlite3.Connection, orders: Iterable[Order]) -> None:
    """Save all the orders or none. Saving the same order again updates it."""
    with conn:  # one transaction: commits at the end, rolls back on an error
        conn.execute(
            "CREATE TABLE IF NOT EXISTS sales "
            "(order_id TEXT PRIMARY KEY, customer TEXT, sku TEXT, qty INTEGER, total REAL)"
        )
        conn.executemany(
            "INSERT INTO sales VALUES (?, ?, ?, ?, ?) "
            "ON CONFLICT(order_id) DO UPDATE SET customer=excluded.customer, "
            "sku=excluded.sku, qty=excluded.qty, total=excluded.total",
            [(o.order_id, o.customer, o.sku, o.qty, o.total) for o in orders],
        )


def customer_totals(conn: sqlite3.Connection) -> list[tuple[str, float]]:
    """Return the total sales for each customer, in one query."""
    return conn.execute(
        "SELECT customer, SUM(total) FROM sales GROUP BY customer ORDER BY customer"
    ).fetchall()


def run(f: str = "data/orders.csv", today: date | None = None) -> None:
    """Load, save, report. Each step is a function that can be tested alone."""
    orders, problems = load_orders(Path(f))
    with closing(sqlite3.connect(DB)) as conn:
        save_orders(conn, orders)
        totals = customer_totals(conn)

    print(f"Sales report {today or date.today()}")
    for customer, total in totals:
        print(f"  {customer}: {total:.2f}")
    print(f"Orders processed: {len(orders)}")
    print(f"Total: {sum(o.total for o in orders):.2f}")
    for problem in problems:
        print(f"WARNING: {problem}")


if __name__ == "__main__":
    run()
