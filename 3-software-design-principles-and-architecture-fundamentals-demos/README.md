# Software Design Principles and Architecture Fundamentals - Demos

These demos start with code that ignores design principles and improve it step by
step: SOLID, design patterns, a well-designed REST API and finally a modular,
layered architecture.

| Demo | Topic | Level |
|------|-------|-------|
| demo01_no_principles | What code looks like without design principles | Naive |
| demo02_solid_principles | The same program refactored with SOLID | Intermediate |
| demo03_design_patterns | Strategy, Adapter and Observer patterns | Intermediate |
| demo04_api_design | REST API with OpenAPI docs and standard error responses | Advanced |
| demo05_modular_architecture | Modular monolith with clean layers | Real-world |

## Setup

You need Python 3.12 or newer. Demos 01, 02, 03 and 05 use only the standard
library. Demo 04 needs FastAPI, so install the requirements once:

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Demo 01 - No principles

```bash
cd demo01_no_principles
python main.py
```

**What to look for:** the whole program lives in one class, `OrderSystem`. The
output ends with a list of the design principles it breaks. Find each problem in
the code: the god class, the `if/elif` chains, the duplicated email check, the
hard-coded dependencies and the export features nobody asked for.

**Try it:** add a new payment type or a new state's tax rate. Count how many
places in the class you have to change.

## Demo 02 - SOLID principles

```bash
cd demo02_solid_principles
python main.py
```

**What to look for:** the same behavior as demo01, split into small classes
(`OrderService`, `ReportGenerator`, `NewsletterService`) that depend on small
`Protocol` interfaces (`TaxStrategy`, `PaymentGateway`, `Notifier`, `Logger`).
Dependencies are passed in, in `main()`, instead of being created inside the
classes.

**Try it:** repeat the demo01 exercise. Add a new tax strategy class and register
it in `TAX_STRATEGIES`. Did you have to change any existing class?

## Demo 03 - Design patterns

```bash
cd demo03_design_patterns
python main.py
```

**What to look for:**

- **Strategy:** shipping costs (`StandardShipping`, `ExpressShipping`,
  `FreeShipping`) can be swapped at runtime.
- **Adapter:** `StripeAdapter` hides the third-party `StripeSDK` behind a clean
  `PaymentPort`.
- **Observer:** emails, audit logs and analytics react to order events without
  `OrderProcessor` knowing about them.

`patterns.puml` is a class diagram of all three patterns (open it with a PlantUML
viewer; see the Chapter 2 demos for options).

**Try it:** add an `SmsObserver` and register it. Then add an overnight shipping
strategy. Notice that `OrderProcessor` never changes.

## Demo 04 - REST API design

```bash
cd demo04_api_design
uvicorn app:app --reload
```

Then open these in your browser:

| URL | What it is |
|-----|-----------|
| <http://127.0.0.1:8000/docs> | Swagger UI: interactive docs where you can call the API |
| <http://127.0.0.1:8000/redoc> | ReDoc: the same API as readable reference docs |
| <http://127.0.0.1:8000/openapi.json> | The OpenAPI 3.1 spec that FastAPI generates from the code |

Stop the server with `Ctrl+C`.

**What to look for:**

- The API uses the right HTTP methods and status codes: `POST` returns
  `201 Created`, `DELETE` returns `204 No Content`, a missing job returns `404`.
- Every error uses one standard format, **RFC 9457 Problem Details**, with the
  media type `application/problem+json`.
- `GET /v1/jobs` uses **cursor pagination**: follow `next_cursor` to get the next
  page.
- `openapi.yaml` is a hand-written contract for the same API. Compare it with
  `/openapi.json`: they describe exactly the same endpoints and schemas.

**Try it** (in Swagger UI at `/docs`, click an endpoint, then "Try it out"):

1. List jobs with `limit` = 5, then pass the returned `next_cursor` as `cursor`
   to get page two.
2. Create a job with an empty name `""` and read the 422 Problem Details
   response.
3. `PATCH` a job with `{"priority": 9}` and then with `{"color": "red"}`. Both
   are rejected with field-level errors.
4. `GET` a job ID that does not exist and look at the 404.
5. `DELETE` the same job twice. Both calls return 204. Why is that a good design
   for `DELETE`?

If you prefer the command line:

```bash
curl -i http://127.0.0.1:8000/v1/jobs?limit=2
curl -i -X POST http://127.0.0.1:8000/v1/jobs -H "Content-Type: application/json" -d '{"name": ""}'
curl -i http://127.0.0.1:8000/v1/jobs/does-not-exist
```

The jobs are kept in memory, so restarting the server resets the data.

## Demo 05 - Modular architecture

```bash
cd demo05_modular_architecture
python main.py
```

**What to look for:** the code is organized in layers:

- **Domain:** `Order`, `Money`, `OrderStatus` and the ports (`OrderRepository`,
  `PaymentService`, `NotificationService`, `EventBus`), with no infrastructure
  code.
- **Application:** use cases such as `CreateOrderUseCase` and
  `SubmitOrderUseCase`.
- **Infrastructure:** adapters such as `InMemoryOrderRepository` and
  `ConsolePaymentService`.

Dependencies point inward, and `main()` is the composition root that wires
everything together. `architecture.puml` shows the layers as a diagram.

**Try it:** write a second repository class (for example one that saves orders
to a JSON file) and swap it in inside `main()`. Did the domain or use case code
need to change? Then try to ship an order that was never submitted and see the
state machine stop you.
