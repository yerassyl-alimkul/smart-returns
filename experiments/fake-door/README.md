# Fake-door landing test (real)

Replaces the synthetic landing test on slide 21 (7.6% at €15, 4.3% at €25).

**Question.** Will small store owners leave their details for a size widget at €15 a month, and does €25 cut that?
**Design.** One landing page (`/site/index.html`), visitors split 50/50: A shows €15, B shows €25. Same page otherwise.
Events: `visit` (first page view per browser), `cta_click` (opened the trial form), `signup` (sent email with consent).
After signup the page says honestly that the product is not live yet and nothing was charged.

**Where the data goes.** Supabase table `public.sr_fakedoor_events` (project `task-agent-yera`). The page can only insert rows; nobody can read them from the browser. Emails are kept until June 2027, then deleted.

**Run.** 14 days. Post the link in seller communities with `?src=<place>` so each channel is tracked. Force a variant for checks with `?v=A` or `?v=B` (exclude test traffic: use `?src=team`).

**Decision rule (set before the data).**
- Success: signup rate at €15 ≥ 5% of visitors, with at least 100 visitors on that version.
- €25 is kept only if its signup rate is not clearly lower (Bayesian P(A better) < 90%).
- Fewer than 100 visitors per version after 14 days: report as "not enough traffic", do not claim a result.

**Read the results.**
1. Run `stats.sql` in the Supabase SQL editor (or ask Claude).
2. Put the counts into `analyze.py` and run `python3 analyze.py A_visitors A_signups B_visitors B_signups`.
3. Replace 7.6% on slides 21 and 23 and in the model (Inputs: trial rate) with the real rate, and remove the "synthetic" note.
