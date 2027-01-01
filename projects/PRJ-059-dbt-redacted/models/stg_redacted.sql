select idempotency_key, note
from {{ ref('redacted_notes') }}
