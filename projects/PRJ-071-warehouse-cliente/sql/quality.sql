-- Dialeto compativel com Snowflake e executado no DuckDB.
select
  count(*) as rows,
  sum(case when amount is null then 1 else 0 end) as missing_amount,
  count(distinct contract_id) as distinct_contracts
from contracts;
