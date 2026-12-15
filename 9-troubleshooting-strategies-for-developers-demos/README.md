# Troubleshooting Strategies for Developers - Demos

These demos go from finding bugs in a small program to running a structured
incident response for a production outage.

| Demo | Topic | Level |
|------|-------|-------|
| demo01_buggy_app | An app with deliberate bugs to find | Naive |
| demo02_structured_logging | Structured logs with correlation IDs | Intermediate |
| demo03_hypothesis_driven_debug | A systematic observe-hypothesize-test loop | Intermediate |
| demo04_observability_triage | RED and USE metrics for triage | Advanced |
| demo05_incident_response | Playbooks, timelines and blameless postmortems | Real-world |

## Setup

You need Python 3.12 or newer. Every demo uses only the standard library, so
there is nothing to install (`requirements.txt` is empty on purpose).

Run any demo from its own folder:

```bash
cd demo01_buggy_app
python main.py
```

## Demo 01 - Buggy app

The program runs to the end, but it shows five bugs, each a common category:

1. **Off-by-one** in `paginate()`
2. **Mutable default argument** in `BuggyShoppingCart`: two carts share the same
   list
3. **Silent failure** in `load_config()`: an error is swallowed and an empty
   config is returned
4. **Race condition** in `BankAccount`: two threads both pass the balance check
5. **Resource leak** in `process_request_buggy()`: connections are not returned
   when an error happens

**Try it:** before reading the explanation in the output, cover it up and try to
find the cause of each bug in the code yourself. Then fix one of them (for
example add a `threading.Lock` to `BankAccount`) and run the demo again.

## Demo 02 - Structured logging

**What to look for:** the same events logged twice: first as plain text, then as
JSON. Each JSON entry carries a **correlation ID** that ties together every log
line from one request, plus context such as the user, the duration and the
outcome. Sensitive values are masked. The log analysis section shows the payoff:
because the logs are structured, a few lines of code can filter and summarize
them.

`logging-config.json` shows how a production application would configure JSON
logging with the standard `logging` module (it uses the `python-json-logger`
package, which this demo does not need).

**Try it:** add a new field to the log entries in `OrderService`, or extend
`analyze_logs()` to answer a new question, such as the slowest request.

## Demo 03 - Hypothesis-driven debugging

**What to look for:** a debugging session done the disciplined way, one step at a
time: **observe** the symptoms, list possible causes as **hypotheses**, **test**
each one, find the **root cause**, **fix and verify**, and add a **regression
test**. Notice how each test is designed to prove or disprove one hypothesis.

**Try it:** add your own hypothesis to the list and design an experiment that
would rule it out. Then think of a bug you fixed recently: which steps did you
skip?

## Demo 04 - Observability triage

**What to look for:** two ways to read metrics during an incident:

- **RED** for services: Rate, Errors, Duration (with latency percentiles)
- **USE** for resources: Utilization, Saturation, Errors

The dashboard checks the numbers against an SLO, and the triage walkthrough uses
them to narrow a problem down to its cause, step by step.

**Try it:** `simulate_traffic()` produces 5% server errors
(`random.random() < 0.05`). Raise or lower that number and see which numbers on
the dashboard change and whether the SLOs are still met.

## Demo 05 - Incident response

**What to look for:** an incident handled from start to finish:

1. classify the severity from error rate, latency and availability
2. follow a playbook step by step
3. keep a timeline of what happened and when
4. write a **blameless postmortem** that focuses on how the system failed, not on
   who made a mistake

Two documents go with it: `playbook-high-error-rate.md` (an on-call playbook) and
`sample-postmortem.md` (a complete postmortem you can use as a template).

**Try it:** change the inputs to `classify_severity()` and see how the severity
and response change. Then read `sample-postmortem.md` and pick out its action
items: is each one specific, owned and checkable?
