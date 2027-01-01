select
  cohort,
  count(*) as contracts,
  sum(case when months_observed < 6 then 1 else 0 end) as censored,
  sum(case when months_observed >= 6 and defaulted = 1 then 1 else 0 end) as matured_defaults
from contracts
group by cohort
order by cohort;
