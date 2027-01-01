select idempotency_key
from {{ ref('stg_redacted') }}
where note like '%4111%'
