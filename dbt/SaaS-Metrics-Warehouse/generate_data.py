"""Generate synthetic SaaS subscription data for the project.

Everything here is synthetic. It writes three CSV files into ./seeds:
  raw_customers.csv, raw_plans.csv, raw_subscription_events.csv
"""
import csv
import random
from datetime import date, timedelta
from pathlib import Path

SEED = 42
START = date(2023, 1, 1)
MONTHS = 36

PLANS = [
    ("starter", "Starter", 29),
    ("pro", "Pro", 99),
    ("business", "Business", 299),
    ("enterprise", "Enterprise", 899),
]
PLAN_ORDER = [p[0] for p in PLANS]
PRICE = {p[0]: p[2] for p in PLANS}
START_WEIGHTS = [0.55, 0.30, 0.12, 0.03]
MONTHLY_CHURN = {"starter": 0.045, "pro": 0.025, "business": 0.015, "enterprise": 0.008}
UPGRADE = 0.025
DOWNGRADE = 0.010
REACTIVATE = 0.010
SEGMENT_BY_PLAN = {
    "starter": "SMB",
    "pro": "SMB",
    "business": "Mid-Market",
    "enterprise": "Enterprise",
}
COUNTRIES = ["US", "US", "US", "CA", "GB", "DE", "AU", "FR"]


def add_months(d, n):
    m = d.month - 1 + n
    return date(d.year + m // 12, m % 12 + 1, 1)


def main():
    rng = random.Random(SEED)
    out = Path(__file__).parent / "seeds"
    out.mkdir(exist_ok=True)

    customers = []
    events = []
    state = {}  # customer_id -> {"plan": str, "active": bool}
    counters = {"event": 1, "customer": 1}

    def log(customer_id, when, event_type, plan, mrr):
        events.append([
            "E{:06d}".format(counters["event"]), customer_id, when.isoformat(),
            event_type, plan, mrr,
        ])
        counters["event"] += 1

    for m in range(MONTHS):
        month = add_months(START, m)

        # Existing customers first, so a new signup is never changed in its first month.
        for customer_id, s in state.items():
            when = month + timedelta(days=rng.randint(0, 27))
            plan = s["plan"]
            if s["active"]:
                r = rng.random()
                if r < MONTHLY_CHURN[plan]:
                    s["active"] = False
                    log(customer_id, when, "cancel", plan, 0)
                elif r < MONTHLY_CHURN[plan] + UPGRADE and plan != PLAN_ORDER[-1]:
                    s["plan"] = PLAN_ORDER[PLAN_ORDER.index(plan) + 1]
                    log(customer_id, when, "upgrade", s["plan"], PRICE[s["plan"]])
                elif (r < MONTHLY_CHURN[plan] + UPGRADE + DOWNGRADE
                      and plan != PLAN_ORDER[0]):
                    s["plan"] = PLAN_ORDER[PLAN_ORDER.index(plan) - 1]
                    log(customer_id, when, "downgrade", s["plan"], PRICE[s["plan"]])
            elif rng.random() < REACTIVATE:
                s["active"] = True
                log(customer_id, when, "reactivate", plan, PRICE[plan])

        # New signups, growing over time.
        for _ in range(20 + 2 * m + rng.randint(-3, 3)):
            customer_id = "C{:04d}".format(counters["customer"])
            counters["customer"] += 1
            plan = rng.choices(PLAN_ORDER, weights=START_WEIGHTS)[0]
            when = month + timedelta(days=rng.randint(0, 27))
            customers.append([
                customer_id,
                "Company {:04d}".format(counters["customer"] - 1),
                SEGMENT_BY_PLAN[plan],
                rng.choice(COUNTRIES),
                when.isoformat(),
            ])
            state[customer_id] = {"plan": plan, "active": True}
            log(customer_id, when, "new", plan, PRICE[plan])

    def write(name, header, rows):
        with open(out / name, "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(header)
            w.writerows(rows)

    write("raw_customers.csv",
          ["customer_id", "company_name", "segment", "country", "signup_date"], customers)
    write("raw_plans.csv",
          ["plan_id", "plan_name", "monthly_price"], PLANS)
    write("raw_subscription_events.csv",
          ["event_id", "customer_id", "event_date", "event_type", "plan_id", "mrr_after"], events)
    print("customers:", len(customers), "events:", len(events))


if __name__ == "__main__":
    main()
