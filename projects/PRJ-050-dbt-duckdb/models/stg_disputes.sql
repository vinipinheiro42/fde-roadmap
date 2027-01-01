select event_id, amount, status
from {{ ref('dispute_events') }}
