select
    customer_id,
    company_name,
    segment,
    country,
    cast(signup_date as date) as signup_date
from {{ ref('raw_customers') }}