# Elevate Creator Report snapshot

`scripts/build-report-snapshot.py` builds the single JSON file (about 33 KB, limit 150 KB) that the
"Elevate Creator Report" artifact page reads. Daily agent run:

1. Run Q1 (per-creator totals) from `reports/creator-utm-queries.sql` via `mcp__Kremer__run-sql`, one statement per call. Add the column `visits_yesterday` (visits on `CURRENT_DATE()-1`) and save as `q1.csv` with header `creator,visits,accounts,activated,payers_28d,visits_yesterday`, one row per utm_list creator (no ROLLUP/TOTAL rows).
2. Run Q6 (daily visits and signups per creator) and save as `q6.csv` with header `creator,day,visits,signups`.
3. `python3 scripts/build-report-snapshot.py --q1 q1.csv --q6 q6.csv --out snapshot.json` (stderr lists any name that failed to match across files; the same text lands in `notes` as WARN).
4. Publish `snapshot.json` to the artifact's db / data file; the page only reads it. Never CC Yuval.
Inputs read from the repo: `reports/creator-utm-inputs.csv` (fees, travel, CRM ids), `reports/creator-followers.csv`, and content-watch `state/{found,story-mentions,roster}.json`. "moved" posts come from `scripts/post-impact.py`. Read-only: no board or Slack writes.
