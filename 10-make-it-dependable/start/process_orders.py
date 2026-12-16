# process_orders.py
# Nightly order job. It works, it has run for two years, and nobody wants to touch it.
# INTENTIONALLY SLOPPY: this is the starting point for the exercise. See the README.
import csv, sqlite3, os, json
from datetime import datetime

DB = "sales.db"

def run(f="data/orders.csv"):
    c = sqlite3.connect(DB)
    c.execute("CREATE TABLE IF NOT EXISTS sales (order_id TEXT, customer TEXT, sku TEXT, qty INTEGER, total REAL)")
    rows = list(csv.DictReader(open(f)))
    n = 0
    t2 = 0
    for r in rows:
        try:
            q = int(r["qty"])
            p = float(r["price"])
            t = q * p
            # discounts
            if r["code"] == "WELCOME10":
                t = t * 0.90
            elif r["code"] == "VIP":
                t = t * 0.80
            elif r["code"] == "BLACKFRIDAY":
                t = t * 0.70
            t = round(t * 1.07, 2)
            c.execute("INSERT INTO sales VALUES ('" + r["order_id"] + "', '" + r["customer"] + "', '" + r["sku"] + "', " + str(q) + ", " + str(t) + ")")
            n = n + 1
            t2 = t2 + t
        except:
            pass
    c.commit()
    # report
    print("Sales report " + datetime.now().strftime("%Y-%m-%d"))
    custs = c.execute("SELECT DISTINCT customer FROM sales ORDER BY customer").fetchall()
    for x in custs:
        s = c.execute("SELECT SUM(total) FROM sales WHERE customer = '" + x[0] + "'").fetchone()
        print("  " + x[0] + ": " + "%.2f" % s[0])
    print("Orders processed: " + str(n))
    print("Total: " + "%.2f" % t2)


if __name__ == "__main__":
    run()
