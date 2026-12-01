-- Table used by site/index.html (Supabase project task-agent-yera)
create table if not exists public.sr_fakedoor_events (
  id bigint generated always as identity primary key,
  created_at timestamptz not null default now(),
  session_id text not null check (char_length(session_id) between 8 and 64),
  variant text not null check (variant in ('A15','B25')),
  event text not null check (event in ('visit','cta_click','signup')),
  email text check (email is null or char_length(email) <= 200),
  store_url text check (store_url is null or char_length(store_url) <= 300),
  platform text check (platform is null or char_length(platform) <= 40),
  orders_band text check (orders_band is null or char_length(orders_band) <= 40),
  source text check (source is null or char_length(source) <= 80)
);
alter table public.sr_fakedoor_events enable row level security;
create policy sr_fakedoor_insert on public.sr_fakedoor_events for insert to anon with check (true);
grant insert on public.sr_fakedoor_events to anon;
revoke select, update, delete on public.sr_fakedoor_events from anon, authenticated;
