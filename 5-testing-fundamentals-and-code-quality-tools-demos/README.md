# Testing Fundamentals and Code Quality Tools - Demos

These demos go from your first pytest test to a complete quality pipeline with
linting, type checking, coverage and pre-commit hooks.

| Demo | Topic | Level |
|------|-------|-------|
| demo01_basic_testing | Simple pytest tests and assertions | Naive |
| demo02_tdd_workflow | Test-driven development: red, green, refactor | Intermediate |
| demo03_fixtures_parametrize | Fixtures, parametrized tests and markers | Intermediate |
| demo04_property_based | Property-based testing with Hypothesis | Advanced |
| demo05_quality_pipeline | ruff, mypy, coverage, pre-commit and CI | Real-world |

## Setup

You need Python 3.12 or newer. Install the tools once from this folder:

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

This installs pytest, pytest-cov, Hypothesis, ruff, mypy and pre-commit at the
versions these demos were tested with.

In these demos the code under test and its tests live in the same file (except
demo05), so everything you need to read is in one place.

## Demo 01 - Basic testing

```bash
cd demo01_basic_testing
pytest -v
```

**What to look for:** test functions start with `test_`, use plain `assert`, and
pytest finds them automatically. `test_divide_by_zero_raises` shows how to test
that an error is raised.

**Try it:** break `add()` on purpose (for example `return a - b`) and run pytest
again. Read the failure output: pytest shows you the values on both sides of the
failed `assert`.

## Demo 02 - TDD workflow

```bash
cd demo02_tdd_workflow
pytest -v
```

**What to look for:** the tests in `TestPasswordValidator` were written first,
one at a time, and `PasswordValidator` was grown just enough to make each one
pass. Read the tests in order: they tell the story of how the code was built.

**Try it:** practice the cycle yourself. Add a rule such as "must contain a
lowercase letter":

1. **Red:** write a test like `test_no_lowercase_rejected` and watch it fail.
2. **Green:** add the smallest change to `validate()` that makes it pass.
3. **Refactor:** tidy the code while all tests stay green.

## Demo 03 - Fixtures, parametrize and markers

```bash
cd demo03_fixtures_parametrize
pytest -v                     # all tests
pytest -v -m unit             # only tests marked as unit tests
pytest -v -m "not slow"       # skip the slow test
pytest -v -m integration      # only the tests that touch the file system
```

**What to look for:**

- **Fixtures** such as `empty_inventory`, `sample_products` and
  `stocked_inventory` build test data, and one fixture can use another.
  `tmp_json_file` uses pytest's built-in `tmp_path`, so tests never write into
  your project folder.
- **`@pytest.mark.parametrize`** runs one test with many inputs. Each case shows
  up as its own line in the output.
- **Markers** (`unit`, `integration`, `slow`) are declared in `pytest.ini` and
  let you choose which tests to run.

**Try it:** add another case to one of the `parametrize` lists, and write a new
test that uses the `stocked_inventory` fixture.

## Demo 04 - Property-based testing

```bash
cd demo04_property_based
pytest -v
```

Instead of writing examples by hand, you describe a **property** that should
always be true (for example "decoding an encoded string gives back the original")
and Hypothesis generates hundreds of inputs to try to break it.

**Expect one test to fail.** `test_encode_decode_roundtrip` fails because
Hypothesis finds a real bug in the run-length encoder: it cannot handle text that
contains digits. Look at the failure output. Hypothesis shrinks the failing input
down to the smallest example it can find (such as `text='0'`), which makes the
bug easy to understand.

**Try it:**

1. Explain why `encode()` breaks on digits. How would you fix it, or which inputs
   should the test exclude?
2. Write your own property, for example that `merge_sorted(a, b)` gives the same
   result as `merge_sorted(b, a)` (sort `a` and `b` first, as the existing tests
   do), or that `len(encode(text))` is never more than twice `len(text)`.

## Demo 05 - Quality pipeline

A small but realistic project, with all tool settings in `pyproject.toml`:

```bash
cd demo05_quality_pipeline

pytest                    # tests with a coverage report (settings in pyproject.toml)
ruff check .              # linting
mypy src/                 # type checking
```

**What to expect:** all 9 tests pass with 100% coverage, and mypy reports no
issues. `ruff check` reports one import-ordering issue that it can fix for you:
run `ruff check --fix .` and then look at the change with `git diff`.

**What to look for:**

- `pyproject.toml` holds the configuration for pytest, coverage, ruff and mypy
  in one place.
- `.pre-commit-config.yaml` runs the checks automatically before every commit.
- `.github/workflows/quality.yml` runs the same checks in CI on every push and
  pull request.

**Try it:**

1. Add a wrong type annotation in `src/user_service.py` (for example declare a
   function as returning `int` but return a string) and run `mypy src/`.
2. Add a new function to `src/user_service.py` without a test and run `pytest`
   again. Watch the coverage drop and the missing lines appear in the report. If
   coverage falls below 80% (`fail_under` in `pyproject.toml`), the run fails.
3. Add an unused import and run `ruff check .`.

**Pre-commit and CI:** git and GitHub only look for these files at the root of a
repository, so to try them, copy this demo into its own repository:

```bash
cp -r demo05_quality_pipeline ~/quality-demo
cd ~/quality-demo
git init && git add . && git commit -m "Initial commit"
pre-commit install            # hooks now run on every commit
pre-commit run --all-files    # or run them on demand
```

The first run downloads the hook tools, so it takes a minute. The ruff hook fixes
the import-ordering issue mentioned above and reports a failure because it
changed a file. Run `pre-commit run --all-files` again and every hook passes.

If you push that repository to GitHub, the workflow in `.github/workflows/` runs
the checks on every push.
