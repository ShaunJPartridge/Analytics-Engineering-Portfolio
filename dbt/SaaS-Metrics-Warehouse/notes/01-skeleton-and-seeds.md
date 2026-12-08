# Step 1: Project skeleton and seeds

Date: 2026-12-06
Status: done

> Drafted from our session. Re-read it and rewrite anything in your own words, since the point of notes is that you can explain it.

## Goal
Get a working dbt project on DuckDB with the synthetic SaaS data loaded as seeds, so every later step builds on a connection that is known to work and data that is known to be complete.

## What I did (in order)
- Created root `.gitignore` (target/, logs/, dbt_packages/, *.duckdb, *.duckdb.wal, __pycache__/) and committed it before anything else
- Created `dbt/SaaS-Metrics-Warehouse/`
- Put `generate_data.py` and the three seed CSVs (raw_customers, raw_plans, raw_subscription_events) in the project
- Installed dbt 2.0.13 (the Fusion engine) with the DuckDB adapter
- Wrote `dbt_project.yml` and `profiles.yml` (profiles.yml lives in the project folder)
- `dbt debug --profiles-dir .` -> all checks passed
- `dbt seed --profiles-dir .` -> 3 seeds loaded
- Verified loads with `query.py`: events view returns 3,314 rows = 3,315 CSV lines minus the header

## Why things were done this way
- **.gitignore first:** generated files (the `.duckdb` database, `target/`, `logs/`, `dbt_packages/`) would otherwise get committed once and then live in history forever. The patterns have no leading slash, so they match at any depth.
- **Script location:** `generate_data.py` writes into a `seeds` folder next to itself, so it has to sit in the project root for the CSVs to land where dbt looks.
- **profiles.yml in the project:** keeps the repo self-contained so CI and anyone who clones it can run it. A DuckDB profile holds no secrets, so committing it is low-risk. The docs recommend `~/.dbt/` for most projects mainly to keep credentials out of version control.
- **Relative DuckDB path:** `saas_metrics.duckdb` resolves relative to the folder I run dbt from. Running from another folder would create or look for a different file. So always run from the project folder.
- **Profile name vs project name:** two separate settings. `dbt_project.yml` has `profile: saas-metrics-profile`, which must match the top key in `profiles.yml` exactly. The project name uses underscores; the profile name uses hyphens and worked.
- **Types:** seeds infer types from the CSV. I decided staging is where casts are enforced (dates to DATE, money to DECIMAL(10,2)).
- **The `--profiles-dir .` flag:** in dbt 2.x (Fusion), running without it gave "Profile not found". The docs disagree on whether the current folder is searched, and my result matches the reading that Fusion doesn't. Keeping the flag on every command is also what CI will do.

## What broke / what I got confused about
- `dbt system update` failed on Windows with "Cannot create a file when that file already exists" (likely a locked exe or leftover file from a prior install). Decision: skip it and stay on 2.0.13 so I'm not changing versions mid-project. Record the version in the repo for CI later.
- "Profile 'saas-metrics-profile' not found": I ran without the flag.
- "No profiles.yml found at `.\profiles.yml`": I was in the wrong folder. `--profiles-dir .` means the current folder, so location matters.

## Command reference (this step)
| Command | What it does | When I use it |
|---|---|---|
| `dbt debug` | Checks the project, the profile and the database connection | First thing after setup, and whenever something connection-related breaks |
| `dbt seed` | Loads CSVs from `seeds/` into the database as tables | After changing a seed CSV or on a fresh database |
| `--profiles-dir .` | Tells dbt which folder holds `profiles.yml` (here, the current one) | On every command in this project |
| `dbt system update` | Updates the dbt binary itself | Deliberately, not mid-project |

## Open questions
- Is the profiles-dir behaviour in Fusion a bug or a documented limit? Re-check after a future update.
