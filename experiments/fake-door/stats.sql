-- Counts per version, excluding team test traffic
select variant,
  count(distinct session_id) filter (where event = 'visit')     as visitors,
  count(distinct session_id) filter (where event = 'cta_click') as clicked_trial,
  count(distinct session_id) filter (where event = 'signup')    as signups
from public.sr_fakedoor_events
where coalesce(source, '') <> 'team'
group by variant order by variant;

-- Visitors and signups by channel
select source, variant,
  count(distinct session_id) filter (where event = 'visit')  as visitors,
  count(distinct session_id) filter (where event = 'signup') as signups
from public.sr_fakedoor_events
group by source, variant order by visitors desc;
