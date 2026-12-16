"""
Step 4 - Make it safe to rerun
==============================
Each of these tests was written first and failed against the original script.

Run: pytest -v
"""

from datetime import date
from pathlib import Path

import pytest

import process_orders

HEADER = "order_id,customer,sku,qty,price,code\n"


@pytest.fixture
def orders_file(tmp_path, monkeypatch):
    """Return a function that writes a small orders file and returns its name."""
    monkeypatch.chdir(tmp_path)

    def write(*rows):
        Path("orders.csv").write_text(HEADER + "\n".join(rows) + "\n", encoding="utf-8")
        return "orders.csv"

    return write


def test_running_twice_does_not_double_the_sales(orders_file, capsys):
    f = orders_file("1,Alice,MOUSE,1,100.00,")
    process_orders.run(f)
    process_orders.run(f)
    last_report = capsys.readouterr().out.split("Sales report")[-1]
    assert "Alice: 107.00" in last_report


def test_name_with_an_apostrophe_is_saved(orders_file, capsys):
    process_orders.run(orders_file("1,O'Brien,DESK,1,300.00,"))
    assert "O'Brien: 321.00" in capsys.readouterr().out


def test_bad_row_is_reported_and_the_rest_are_saved(orders_file, capsys):
    process_orders.run(orders_file("1,Bob,MOUSE,two,25.00,", "2,Alice,MOUSE,1,100.00,"))
    out = capsys.readouterr().out
    assert "WARNING: Order 1 skipped" in out
    assert "Alice: 107.00" in out


def test_input_cannot_change_the_sql(orders_file, capsys):
    # Chapter 6: against the original script, this customer sets their own price.
    attack = "\"Eve', 'DESK', 1, 0.01) --\""
    process_orders.run(orders_file(f"1,{attack},DESK,1,300.00,"))
    assert "DESK', 1, 0.01) --: 321.00" in capsys.readouterr().out


def test_report_date_can_be_set(orders_file, capsys):
    process_orders.run(orders_file("1,Alice,MOUSE,1,100.00,"), today=date(2026, 1, 31))
    assert "Sales report 2026-01-31" in capsys.readouterr().out


@pytest.mark.parametrize(
    ("code", "expected"),
    [("", 107.00), ("WELCOME10", 96.30), ("VIP", 85.60), ("BLACKFRIDAY", 74.90), ("NOPE", 107.00)],
)
def test_price_order(code, expected):
    # Step 3 made this possible: no file, no database, no captured output.
    assert process_orders.price_order(1, 100.00, code) == expected
