# Data Engineering and ML Pipelines for Analytics - Demos

These demos go from a naive ETL script to an orchestrated pipeline with data
lineage. Along the way you will see idempotency, data contracts and the lifecycle
of an ML model.

| Demo | Topic | Level |
|------|-------|-------|
| demo01_simple_etl | A basic ETL script with common anti-patterns | Naive |
| demo02_idempotent_pipeline | A pipeline you can safely re-run | Intermediate |
| demo03_data_validation | Data contracts and schema validation | Intermediate |
| demo04_ml_lifecycle | Train, validate, deploy and monitor a model | Advanced |
| demo05_orchestrated_pipeline | A DAG of tasks with lineage tracking | Real-world |

## Setup

You need Python 3.12 or newer. Every demo uses only the standard library (the
sample data is embedded in the code), so there is nothing to install. `requirements.txt` is empty on purpose. In real
projects you would typically reach for tools like pandas, jsonschema or
scikit-learn; these demos implement small versions of the same ideas so you can
read exactly how they work.

Run any demo from its own folder:

```bash
cd demo01_simple_etl
python main.py
```

## Demo 01 - Simple ETL (anti-patterns)

**What to look for:** `run_naive_etl()` extracts, transforms and loads in one
function, with no validation, no logging and no protection against duplicates.
The output ends with the list of problems; find each one in the code.

`sample-orders.csv` is an example of the kind of messy input real pipelines
receive. Look for the missing name, the negative quantity, the zero price and the
date in the future.

**Try it:** the demo loads into a fresh in-memory database every time, which
hides a real problem. In `run_naive_etl()`, change `sqlite3.connect(":memory:")`
to `sqlite3.connect("sales.db")` and run the script twice. The row count doubles:
that is what happens when a scheduled job is retried. Delete `sales.db` and undo
the change when you are done.

## Demo 02 - Idempotent pipeline

**What to look for:** the pipeline is split into `extract`, `transform` and
`load` stages. `compute_row_hash()` gives each record a key based on its business
data, so loading the same data twice does not create duplicates. Rejected rows
are recorded with a reason, and each run is tracked as a `PipelineRun`.

**Try it:** add a bad row to `RAW_SALES_CSV` (for example a negative quantity)
and see where it ends up. `main()` already runs the pipeline twice against the
same database; add a third `run_pipeline(db, "run-003")` call and check that the
row count still does not change.

## Demo 03 - Data validation

**What to look for:** `create_sales_contract()` defines a **data contract**: the
fields, types and rules the data must follow. `ContractValidator` checks records
against it and reports every violation. `order-data-contract.json` shows what a
contract looks like as a JSON Schema, a format other tools and teams can share.

**Try it:** add a new rule to the contract (for example a maximum quantity) and
see which records now fail. Think about which contract changes would break the
people who consume this data.

## Demo 04 - ML lifecycle

**What to look for:** the full model lifecycle in one script. `ExperimentTracker`
records each experiment's parameters and metrics, `evaluate_deployment_gates()`
decides whether a model is good enough to deploy, and `detect_drift()` compares
production data with the training data. `model-card.md` is a template for
documenting a model.

**Try it:** make the deployment gates in `evaluate_deployment_gates()` stricter
and see which models still pass. Then fill in `model-card.md` for the model that
was deployed.

## Demo 05 - Orchestrated pipeline

**What to look for:** tasks (`task_extract_sales`, `task_validate`,
`task_transform` and so on) declare what they depend on, and the `DAG` class
works out the order to run them. `LineageTracker` records where every output came
from. Two files show how this would look in a real orchestrator:

- `pipeline-dag.mmd`: the task graph as a Mermaid diagram (paste it into
  <https://mermaid.live> to view it)
- `pipeline-config.yaml`: settings such as the schedule and retries, kept outside
  the code

**Try it:** add a new task that depends on `task_transform` and wire it into the
DAG. Then make a task raise an exception and watch what happens to the tasks that
depend on it.
