select
    event_id,
    customer_id,
    CAST(event_date AS DATE) as event_date,
    event_type,
    plan_id,
    CAST(mrr_after AS DECIMAL(10, 2)) as mrr_after
from {{ ref('raw_subscription_events') }}