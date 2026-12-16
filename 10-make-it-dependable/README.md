# It Works. Now Make It Dependable. - Exercise

You inherit a nightly order job. It runs, it prints a report, and nobody wants to
touch it. Improve it in five small steps, using what you learned in this course. The
order of the steps matters: each one makes the next one safer.

| Step | What you do | Time | Course chapter |
|------|-------------|------|----------------|
| 1. Protect it | Write tests for what the code does today | 10 min | 5 |
| 2. Automate the basics | Let tools fix the formatting and the easy problems | 5 min | 5 |
| 3. Clean what you touch | Pull out functions that have one job each | 10 min | 3 |
| 4. Make it safe to rerun | Fix the failures that nobody sees | 15 min | 3, 4 |
| 5. Write down the why | A short README and one decision record | 10 min | 2 |

You can stop after any step and have something better than you started with. If you
only have 15 minutes, do Steps 1 and 2.

## Folders

- `start/` - the script to improve, its data, and a test file with one example
- `solution/` - one possible result. Yours can be different and still be right.

## Setup

You need Python 3.12 or newer. The tools are the same versions as in the Chapter 5
demos. If you already have an environment for those demos or for the whole repository,
activate it and skip the install.

**Work on a copy outside this repository**, so that you get your own git history. From
this folder, in Windows PowerShell:

```powershell
pip install -r requirements.txt
Copy-Item -Recurse start $HOME\my-cleanup
cd $HOME\my-cleanup
git init
git add .
git commit -m "Order job as I found it"
```

On macOS or Linux, use `cp -r start ~/my-cleanup` and `cd ~/my-cleanup`.

Now run the job and read the code:

```bash
python process_orders.py
```

Before you go on, write down the first three things you would fix.

## Step 1 - Protect it

Open `tests/test_current_behavior.py` and run `pytest -v`. One test passes, and four
are waiting for you.

**Do:** replace each `pytest.skip(...)` with a real test. Record what the script does
**today**, even when it looks wrong. Do not change `process_orders.py` yet.

**Look for:** the file has 10 orders. How many does the report say it processed?

**Done when:** 5 tests pass. Commit.

<details>
<summary>Hint: what the numbers should be</summary>

- 1002 (WELCOME10) is 77.04, 1003 (VIP) is 171.20, and 1006 (BLACKFRIDAY) is 112.35.
- 1008 pays the full 64.20. The code is `vip`, and the script only knows `VIP`.
- 8 orders are saved. 1004 and 1007 are missing, and the script does not say so.
- The report shows `Total: 758.60`.

</details>

## Step 2 - Automate the basics

```bash
ruff check .            # what is wrong
ruff check --fix .      # fix what can be fixed safely
ruff format .           # consistent layout
pytest                  # still 5 passed?
git diff                # see what changed
```

**Look for:** the tools fix the imports and the layout in seconds, so nobody has to
discuss them in a review again. Four problems are left, and those need a person.

**Done when:** the tests still pass and the changes are committed.

**Later:** run `pre-commit install` so that this happens on every commit. Do it after
Step 3, because the hook blocks a commit until the last four problems are solved.
`.github/workflows/quality.yml` runs the same checks on GitHub.

## Step 3 - Clean what you touch

Imagine that marketing asks for a new code, `STUDENT15`. You need to change the
pricing, so clean the pricing and leave the rest.

**Do:**

1. Move the price calculation into `price_order(qty, price, code)`.
2. Replace the `if`/`elif` chain with a `DISCOUNTS` dictionary.
3. Run `pytest` after each small change, not only at the end.
4. Add type hints to the functions and run `mypy`.
5. Solve what is left in `ruff check .`. For the bare `except:`, write
   `except Exception:` for now. Step 4 fixes it properly.

**Done when:** the same 5 tests pass, **with no change to the tests**, and `ruff` and
`mypy` report nothing. Commit. How many lines would `STUDENT15` take now?

## Step 4 - Make it safe to rerun

So far, the behavior is the same as on the first day. Now you change it on purpose, so
write a failing test before each fix.

1. **Run it twice.** Run `python process_orders.py` two times and compare the amounts
   for each customer. What should happen?
2. **Find the missing orders.** Why does order 1004 disappear? Replace
   `except Exception: pass` with something that tells you.
3. **Report bad data.** Order 1007 has the quantity `two`. The other orders should
   still be saved, and the report should say what was skipped.

**Done when:** two runs give the same report, 9 orders are saved, and the report names
the one that was skipped. Two of your Step 1 tests need new expected values. Commit, and
say in the commit message that the behavior changed and why.

<details>
<summary>Hint: duplicates</summary>

Make `order_id` the primary key and use `INSERT ... ON CONFLICT(order_id) DO UPDATE`.
Delete your old `sales.db` first: `CREATE TABLE IF NOT EXISTS` does not change a table
that is already there. In production you would need a migration.

</details>

<details>
<summary>Hint: order 1004</summary>

The customer is O'Brien. The apostrophe ends the SQL string early, so the `INSERT`
fails, and `except: pass` hides it. Use `?` parameters. There is a second query with
the same problem in the report.

</details>

## Step 5 - Write down the why

1. Write a README of at most one page: what the job does, how to run it, how to check
   it, and what to know before running it again.
2. Write one decision record: why is there one row per order? Use the headings Context,
   Decision and Consequences.

**Done when:** someone who has never seen the job could run it without asking you.

## Come back to this on Day 3

| After | Try this on the code in `start/` |
|-------|----------------------------------|
| Chapter 6, Security | Make a customer name that sets its own price. Hint: the name ends up inside an `INSERT`. Then check that your Step 4 version stops it. |
| Chapters 7-8, Performance | The report runs one query for each customer. How many is that for 5,000 customers? Make it one query. |
| Chapter 9, Troubleshooting | O'Brien's orders were lost for two years. Write three lines of a blameless postmortem. What would have caught it on the first night? |

## Now do it with your own code

Choose one script that your team relies on and is nervous about changing. Do only
Step 1 this week: three tests that record what it does today.
