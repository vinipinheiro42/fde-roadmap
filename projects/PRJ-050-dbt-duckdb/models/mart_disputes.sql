select status, count(*) as cases, sum(amount) as amount
from {{ ref('stg_disputes') }}
group by status
