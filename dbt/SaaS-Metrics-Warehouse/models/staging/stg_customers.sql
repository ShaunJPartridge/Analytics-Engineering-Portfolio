select
    customer_id,
    company_name,
    segment,
    country,
    CAST(signup_date as DATE) as signup_date
from {{ ref('raw_customers') }}