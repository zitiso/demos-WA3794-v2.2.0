# Performance Considerations and Throughput at Scale - Demos

These demos start with slow code, show you how to measure where the time goes,
and then cover concurrency, caching and the resilience patterns that keep a
service responsive when the things it depends on are not.

| Demo | Topic | Level |
|------|-------|-------|
| demo01_naive_performance | Code with common performance problems | Naive |
| demo02_profiling | Measuring with timeit and cProfile | Intermediate |
| demo03_concurrency | asyncio, threading and multiprocessing compared | Intermediate |
| demo04_caching | Caching with TTL, LRU eviction and invalidation | Advanced |
| demo05_resilience | Retry, circuit breaker, timeout and bulkhead | Real-world |

This folder serves two chapters. All five demos belong to Chapter 7,
Performance Considerations. Two of them also cover Chapter 8.

## Chapter 8: Throughput at Scale

Chapter 8 is about handling more work at once without falling over. There are
no separate demos for it. Use these two, and look at them with throughput and
load in mind:

- **demo03_concurrency:** doing many tasks at the same time, and keeping that
  work bounded. Compare the plain `asyncio` run with the semaphore version
  (`run_async_io_with_semaphore()`), and look at the `max_workers` pool sizes.
  Unbounded concurrency can overload the thing you are calling.
- **demo05_resilience:** protecting a service when it is under load. The
  **bulkhead** caps how many calls run at once, **timeouts** stop slow calls
  from tying up workers, and **retry** with backoff and jitter avoids hammering
  a service that is already struggling.

## Setup

You need Python 3.12 or newer. Every demo uses only the standard library, so
there is nothing to install (`requirements.txt` is empty on purpose). Slow
databases and network calls are simulated with short sleeps.

Run any demo from its own folder:

```bash
cd demo01_naive_performance
python main.py
```

The timings you see depend on your computer, so they will not match your
neighbor's exactly. What matters is the difference between the slow and the fast
versions.

## Demo 01 - Naive performance

**What to look for:** five classic problems, each timed:

- the **N+1 query** pattern in `get_users_with_orders_n_plus_1()`: one query for
  the list, then one more query per item
- sorting the same data again and again in `compute_statistics_naive()`
- building a string with `+=` in a loop in `build_report_naive()`
- loading every record at once instead of a page at a time
- calling several slow services one after another instead of at the same time

**Try it:** rewrite `compute_statistics_naive()` to sort only once, or
`build_report_naive()` to use `"".join(...)`, and compare the timings.

## Demo 02 - Profiling

**What to look for:**

- **timeit** compares small pieces of code: three Fibonacci implementations,
  three ways to build a string, and searching a list versus a set.
- **cProfile** shows which functions use the most time and how often they are
  called. Look at the call count for `fibonacci_naive`.
- The before/after comparison measures the improvement instead of guessing.

**Try it:** profile one of your own functions with
`python -m cProfile -s cumulative your_script.py`, or add a new pair of
implementations to `main()` and benchmark them with `benchmark()`.

## Demo 03 - Concurrency

**What to look for:** the same work done sequentially, with threads, with
`asyncio` and with multiple processes:

- For **I/O-bound** work (waiting on the network or disk), threads and asyncio
  are much faster than running one task at a time.
- For **CPU-bound** work (calculations), threads do not help because of Python's
  GIL, while multiprocessing uses several CPU cores.
- The asyncio version uses `asyncio.TaskGroup` (Python 3.11+) for structured
  concurrency, and a semaphore to limit how many tasks run at once.

**Try it:** change `max_workers` or the number of tasks and see how the results
change. How many CPU cores does your machine have, and does that match the
multiprocessing speed-up you see?

## Demo 04 - Caching

**What to look for:** three levels of caching:

1. `functools.lru_cache` on a pure function (`cached_computation()`)
2. a hand-written `TTLCache` with expiry times, a maximum size and hit/miss
   statistics
3. the **cache-aside** pattern in `DataService`: read from the cache first, load
   from the database on a miss, and invalidate the cache entry on every write

**Try it:** set a very short TTL or a tiny `max_size` on the `TTLCache` and watch
the hit ratio fall. What would happen if `DataService` forgot to invalidate the
cache on a write?

## Demo 05 - Resilience

**What to look for:** four patterns that protect a service from a slow or failing
dependency (`ExternalService` fails on purpose):

- **Retry** with exponential backoff and jitter (`retry_with_backoff()`)
- **Circuit breaker** (`CircuitBreaker`): after repeated failures it stops
  calling the service for a while, then lets a test call through
- **Timeout** (`with_timeout()`): never wait forever
- **Bulkhead** (`Bulkhead`): limit how many calls can run at once, so one problem
  cannot use up everything

`circuit-breaker-flow.mmd` shows the circuit breaker's behavior as a sequence
diagram (paste it into <https://mermaid.live> to view it).

**Try it:** change the circuit breaker's failure threshold or recovery timeout
and follow how the state changes from CLOSED to OPEN to HALF_OPEN in the output.
