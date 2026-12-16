"""
Step 1 - Protect it
===================
These tests record what the script does TODAY, including anything that looks wrong.
Do not fix the script yet. Run it, look at the result, and write that result down
as the expected value.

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


# An example to copy from.
def test_order_without_a_code_pays_price_plus_tax(workspace):
    process_orders.run()
    assert saved_totals(workspace)["1001"] == 53.50


def test_each_discount_code(workspace):
    pytest.skip("TODO: check one order for each of WELCOME10, VIP and BLACKFRIDAY")


def test_code_in_lower_case(workspace):
    pytest.skip("TODO: order 1008 uses 'vip'. What does the customer pay today?")


def test_how_many_orders_are_saved(workspace):
    pytest.skip("TODO: the file has 10 orders. How many reach the database? Which are missing?")


def test_report_total(workspace, capsys):
    pytest.skip("TODO: use capsys.readouterr().out to check the 'Total:' line")
