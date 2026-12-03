select
    plan_id,
    plan_name,
    CAST(monthly_price AS DECIMAL(10, 2)) as monthly_price
from {{ ref('raw_plans') }}