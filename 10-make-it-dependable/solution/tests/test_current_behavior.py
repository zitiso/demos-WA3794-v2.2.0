"""
Step 1 - Protect it (one possible answer)
=========================================
Written against the original script. Two expected values were changed on purpose in
Step 4, and each change is marked. Everything else stayed the same throughout.

Run: pytest -v
"""

import shutil
import sqlite3
from pathlib import Path

import pytest

import process_orders

PROJECT = Path(__file__).parent.parent


@pytest.fixture
def workspace(tmp_path, monkeypatch):
    """Give each test its own copy of the data and its own empty folder for sales.db."""
    shutil.copytree(PROJECT / "data", tmp_path / "data")
    monkeypatch.chdir(tmp_path)
    return tmp_path


def saved_totals(workspace):
    """Return {order_id: total} for every order in the database."""
    conn = sqlite3.connect(workspace / "sales.db")
    try:
        return dict(conn.execute("SELECT order_id, total FROM sales"))
    finally:
        conn.close()


def test_order_without_a_code_pays_price_plus_tax(workspace):
    process_orders.run()
    assert saved_totals(workspace)["1001"] == 53.50


def test_each_discount_code(workspace):
    process_orders.run()
    totals = saved_totals(workspace)
    assert totals["1002"] == 77.04  # WELCOME10
    assert totals["1003"] == 171.20  # VIP
    assert totals["1006"] == 112.35  # BLACKFRIDAY


def test_code_in_lower_case(workspace):
    # "vip" gets no discount. That may be a bug, but it is a business decision,
    # so it is recorded here and raised with the owner, not changed quietly.
    process_orders.run()
    assert saved_totals(workspace)["1008"] == 64.20


def test_how_many_orders_are_saved(workspace):
    process_orders.run()
    # Step 1: 8 saved, with 1004 and 1007 missing.
    # Step 4: 9 saved. 1004 (O'Brien) is fixed; 1007 has a quantity of "two".
    totals = saved_totals(workspace)
    assert len(totals) == 9
    assert "1007" not in totals


def test_report_total(workspace, capsys):
    process_orders.run()
    # Step 1: 758.60. Step 4: 1079.60, because O'Brien's 321.00 is now included.
    assert "Total: 1079.60" in capsys.readouterr().out
