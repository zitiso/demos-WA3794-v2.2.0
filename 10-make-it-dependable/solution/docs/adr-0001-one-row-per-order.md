# ADR 0001: One row per order

**Status:** Accepted

## Context

The job runs every night. When nobody is sure that it ran, someone runs it again by
hand. Each run added every order again, so a second run doubled the sales figures for
each customer.

## Decision

`order_id` is the primary key of the `sales` table. The job inserts an order if it is
new and updates it if it is already there (an upsert). All the orders in a run are
saved in one transaction.

## Consequences

- Running the job twice gives the same result as running it once.
- If a run fails while saving, none of its orders are saved, so it can simply be run
  again.
- A corrected order in the file replaces the old values. We do not keep a history.
- A `sales.db` from the old version has no primary key and may contain duplicates. It
  needs to be cleaned and migrated before this version can use it.

## Alternative considered

**Delete the table and reload it on each run.** Simpler, but it would lose every order
that is not in the current file.
