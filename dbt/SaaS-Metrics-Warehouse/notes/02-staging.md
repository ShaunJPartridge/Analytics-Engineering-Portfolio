# Step 2: Staging models

Date: 2026-12-06
Status: done once the break-it check and commit are complete

> Drafted from our session. Re-read it and rewrite anything in your own words.

## Goal
Give every downstream model clean, consistently named and typed versions of the raw tables. Staging renames and casts only. It never filters, aggregates or joins, so one row in always means one row out.

## What I did (in order)
- Wrote `stg_customers`, `stg_plans`, `stg_subscription_events` (select, cast, `ref()` to the seed)
- `dbt run` -> 3 views built
- Wrote tests in `models/schema.yml`
- `dbt deps` after adding `packages.yml` for dbt_utils
- `dbt test` -> passing
- Checked the one-event-per-customer-month assumption in DuckDB with `query.py`

## Why things were done this way
- **Views:** cheap to build, no storage, always reflect the raw data. Worth switching to tables only when something downstream gets slow or expensive.
- **Casts:** `event_date` and `signup_date` to DATE, `mrr_after` and `monthly_price` to DECIMAL(10,2). Types are enforced in one place (staging) so later models can trust them.
- **No filtering or grouping in staging:** when I accidentally added GROUP BY/HAVING to the events model, it would have changed the row count from 3,314. Staging is rename/cast only.
- **`ref()` vs a plain table name:** `ref()` is Jinja that dbt compiles into the right table name and also records the dependency, so dbt knows the build order. `query.py` sends raw SQL straight to DuckDB, so it can't use `ref()`.
- **Tests:**
  - unique + not_null on every key
  - `relationships` from events to customers and to plans (no orphan events)
  - `accepted_values` on `event_type` (new, cancel, upgrade, downgrade, reactivate)
  - not_null on `event_date` and `mrr_after`
  - dbt_utils `expression_is_true` for non-negative amounts

## SQL concepts I got stuck on
- **Clause order:** FROM, WHERE, GROUP BY, HAVING, SELECT, ORDER BY.
- **WHERE vs HAVING:** WHERE filters rows before grouping; HAVING filters groups after, using things like a count that only exist for a group.
- **Grain:** `EXTRACT(MONTH ...)` returns 1-12 and merges the same month from different years. `date_trunc('month', ...)` keeps the year. Grouping by exact `event_date` can't answer a same-month question.
- **Sum check:** remove the HAVING and the group counts must add up to the total rows (3,314), or the grouping is wrong.

## The grain check
- Question: can any customer have more than one event in the same calendar month?
- Final query:
  `select customer_id, date_trunc('month', event_date) as month, count(event_id) as event_count from stg_subscription_events group by customer_id, month having count(event_id) > 1`
- Result: 0 rows. This proves it for this seed data only. It would not catch future data, so it becomes a permanent test in step 7.
- Type note: `date_trunc` returned a timestamp, so cast the month key deliberately before joining in steps 3 and 4.

## What broke / what I got confused about
- Deprecated test arguments (`dbt1159`): dbt 2.x wants a generic test's config values nested under `arguments`, not directly under the test name.
- `tests:` key is now `data_tests:`.
- `dbt_utils is undefined`: the package wasn't installed. Fix: create `packages.yml` in the project root, then run `dbt deps`.
- DuckDB lock: only one writer at a time, so don't run `dbt` while another script holds the database file open for writing.

## Command reference (this step)
| Command | What it does | When I use it |
|---|---|---|
| `dbt run` | Builds the models | After changing model SQL |
| `dbt test` | Runs the tests | After every change, and in CI |
| `dbt deps` | Installs packages listed in `packages.yml` | After adding or changing a package |
| `ref()` | References another model, builds the dependency graph | In every model that reads another |

## Open questions
- What is `mrr_after` on a cancel event, and how will step 5 detect churn from it?
