# WA3794 Software Development Best Practices - Demos

These are the hands-on demos for the WA3794 course. They are here for you to
run, read, change and break, so you can see the ideas from each chapter working
in real code.

## What is in this repository

Each folder holds the demos for one chapter of the course (chapters 7 and 8
share a folder, since Throughput at Scale continues Performance Considerations):

| Folder | What you will explore |
|--------|-----------------------|
| `2-software-diagramming-technical-writing-and-knowledge-sharing-demos` | Diagrams as code (PlantUML, Mermaid, C4), technical writing, docs-as-code, generated docs |
| `3-software-design-principles-and-architecture-fundamentals-demos` | SOLID, design patterns, REST API design, modular architecture |
| `4-data-engineering-and-ml-pipelines-for-analytics-demos` | ETL, idempotent pipelines, data contracts, ML lifecycle, orchestration |
| `5-testing-fundamentals-and-code-quality-tools-demos` | pytest, TDD, fixtures, property-based testing, ruff, mypy, coverage |
| `6-security-by-design-demos` | Threat modeling, input validation, JWT auth, secrets, security scanning |
| `7-8-performance-considerations-and-throughput-at-scale-demos` | Profiling, concurrency, caching, resilience patterns |
| `9-troubleshooting-strategies-for-developers-demos` | Debugging, structured logging, observability, incident response |
| `10-make-it-dependable` | Optional lab that brings the course together: protect an inherited script with tests, let tools fix the easy problems, clean what you touch, make it safe to rerun, and write down the why |

Inside each chapter the demos are numbered `demo01` to `demo05`. They build on
each other: `demo01` usually shows the naive or "what not to do" version, and
each later demo improves on it until `demo05` shows a realistic, production-style
approach. Working through them in order tells the story of the chapter.

`10-make-it-dependable` is different: it is one exercise, not a set of demos. The
`start` folder holds a nightly order job to improve, and `solution` holds one
possible result. Your instructor gives you a step-by-step lab guide for it, and
the folder's `README.md` has a shorter version of the steps with less help. It
uses ideas from chapters 2 to 9, so it works best near the end of the course.

## What you need

- **Python 3.12 or newer** (check with `python --version` or `python3 --version`)
- **pip** (comes with Python)
- A code editor. VS Code works well, and Chapter 2 suggests extensions for
  previewing diagrams.

The demos run offline on your own laptop once their packages are installed.
The install step downloads those packages, so it needs internet access. A few
optional extras (Java for PlantUML, Node.js for some documentation tools) are
only needed in Chapter 2, and its README explains them.

## How to use these demos

1. **Open a terminal in the chapter folder you want to explore** (press Tab to
   complete the long folder names):

   ```bash
   cd 5-testing-fundamentals-and-code-quality-tools-demos
   ```

2. **Create a virtual environment and install the chapter's requirements.**
   Each chapter has its own `requirements.txt` with exact, tested versions.
   Chapters 2, 4, 7, 8 and 9 use only the Python standard library, so for those
   this step installs nothing and you can skip it.

   ```bash
   python -m venv .venv
   source .venv/bin/activate        # Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```

   If `python` is not found, use `python3` instead (common on macOS and Linux).
   Once the virtual environment is active, `python` works everywhere. On Ubuntu
   or Debian, if creating the virtual environment fails with a message about
   `ensurepip`, install the venv package first:
   `sudo apt install python3-venv`.

   **Alternative: one environment for every chapter.** You can instead create a
   single environment at the repository root and install every chapter's
   requirements at once. From the repository root in Windows PowerShell:

   ```powershell
   python -m venv .venv --prompt demos
   .venv\Scripts\Activate.ps1
   pip install `
     -r 2-software-diagramming-technical-writing-and-knowledge-sharing-demos\requirements.txt `
     -r 3-software-design-principles-and-architecture-fundamentals-demos\requirements.txt `
     -r 4-data-engineering-and-ml-pipelines-for-analytics-demos\requirements.txt `
     -r 5-testing-fundamentals-and-code-quality-tools-demos\requirements.txt `
     -r 6-security-by-design-demos\requirements.txt `
     -r 7-8-performance-considerations-and-throughput-at-scale-demos\requirements.txt `
     -r 9-troubleshooting-strategies-for-developers-demos\requirements.txt `
     -r 10-make-it-dependable\requirements.txt
   ```

   If you do this, skip the per-chapter install above. Activate this one
   environment, then `cd` into any chapter folder and run its demos.

   If PowerShell says running scripts is disabled when you activate, run
   `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` first, then
   activate again. This only affects the current PowerShell window.

3. **Read the chapter's `README.md`.** It lists every demo, tells you how to run
   it and what to look for, and suggests things to try.

4. **Run a demo, then read its code.** Most demos print a short explanation of
   what just happened. Open the source next to the output and match them up.

5. **Experiment.** Change a value, remove a check, add a test, break something on
   purpose and see what happens. You can always get back to the original with
   `git checkout -- .` (or `git stash` to keep your changes for later).

## Explore menu

Not sure where to start? These demos are good ones to explore when you finish a
lab early or after the course. Set up the chapter as described above, then
follow its README.

| Chapter | Demo | What you'll see |
|---------|------|-----------------|
| 2 Diagramming | `demo02_c4_model` | C4 diagrams at four levels, in PlantUML and Mermaid |
| 2 Diagramming | `demo03_technical_writing` | README, ADR, runbook, incident report and BLUF examples |
| 2 Diagramming | `demo05_living_documentation` | Docs generated from code (`python generate_docs.py`) |
| 3 Design | `demo03_design_patterns` | Strategy, Adapter and Observer in one order system |
| 3 Design | `demo04_api_design` | REST API with OpenAPI, cursor pagination and problem-details errors (`uvicorn app:app --reload`, then open `/docs`) |
| 3 Design | `demo05_modular_architecture` | Modular monolith with ports, use cases and events |
| 4 Data | `demo03_data_validation` | Data contracts and schema validation |
| 4 Data | `demo04_ml_lifecycle` | Train, validate, deploy and monitor a model |
| 4 Data | `demo05_orchestrated_pipeline` | Orchestrated pipeline with lineage |
| 5 Testing | `demo03_fixtures_parametrize` | Fixtures, parametrize and markers (`pytest -v`) |
| 5 Testing | `demo04_property_based` | Property-based testing with Hypothesis |
| 5 Testing | `demo05_quality_pipeline` | Ruff, mypy, coverage and pre-commit together |
| 6 Security | `demo03_auth_jwt` | JWT with roles, short-lived tokens and revocation |
| 6 Security | `demo04_secrets_management` | Secrets from the environment, masked in logs |
| 6 Security | `demo05_secure_pipeline` | Static analysis, dependency and secret scanning |
| 7-8 Performance | `demo01_naive_performance` | Slow code on purpose (takes about a minute) |
| 7-8 Performance | `demo03_concurrency` | asyncio vs threads vs processes |
| 7-8 Performance | `demo04_caching` | Caching with TTL, invalidation and hit ratio |
| 7-8 Performance | `demo05_resilience` | Circuit breaker, retry, timeout and bulkhead |
| 9 Troubleshooting | `demo01_buggy_app` | An app with bugs for you to find |
| 9 Troubleshooting | `demo02_structured_logging` | Structured logs with correlation IDs |
| 9 Troubleshooting | `demo04_observability_triage` | Triage with RED and USE metrics |
| 9 Troubleshooting | `demo05_incident_response` | Playbook and postmortem templates to reuse |
| 10 Make it dependable | `start` | A script that "works" but loses orders and doubles sales when run twice. Make it safe to change, then compare with `solution` |

## Good to know

- Some demos are **intentionally bad** (insecure, slow or buggy). They say so at
  the top of the file and in their output. Never copy that code into real
  projects.
- A few demos are **expected to fail** a check, because the failure is the
  lesson. The chapter README tells you when that happens.
- Running the demos creates cache files (`__pycache__`, `.pytest_cache`,
  `.coverage` and so on). They are ignored by git. To remove them, run
  `git clean -fdX` from the repository root. Note that this also deletes your
  `.venv` folders, so you will need to recreate them afterwards.
