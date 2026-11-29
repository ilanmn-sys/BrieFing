-- =============================================================================
-- Creator UTM performance: Elevate NYC (20) + London (10) creators
-- Warehouse: Snowflake via the Kremer MCP (mcp__Kremer__run-sql). Read-only.
-- Built 2026-11-10; London added 2026-11-25; 6 NYC Israeli creators/speakers added 2026-11-25
--   (UTMs from Ilan's 27.10 checklist emails; Kierra Mcmillian, dinner guest, had no UTM).
--   Report: reports/creator-utm-performance.md
--
-- HOW TO RERUN
--   Edit only the parameter CTEs at the top of each query:
--     params    -> end_date (CURRENT_DATE() by default; the visits table lags
--                  one day, so the newest row is yesterday).
--     events    -> start_date per event (first day its links were shared):
--                  nyc 2026-10-27, london 2026-11-23.
--     utm_list  -> one row per creator: event, creator, agency, utm_source,
--                  utm_campaign. Results come out per event with a TOTAL row each.
--   Each query is a single statement (no SET variables), because Kremer's
--   run-sql runs one statement per call.
--
-- TABLES
--   Q1 bigbrain.l3.fact_tof_visits_daily       one row per website visit, with that
--      visit's own UTMs (visit_marketing_source / visit_medium / visit_campaign_name)
--      and funnel flags. Touch-level: every visit keeps its own UTMs. NOT first- or
--      last-touch; a person who clicked two creator links counts under both.
--   Q2 bigbrain.l3.fact_campaign_monitoring_dwh  marketing attribution table.
--      type='people' = visitors, type='attribution' = accounts + revenue.
--      One "winning" touch per signup, chosen by priority (high-priority clicks,
--      then impressions, then brand clicks, then low-priority clicks); only if
--      none match does it fall back to the last touch in the 24h before signup.
--      Click windows: 12h desktop, 24h other devices. Rebuilt on a schedule, so
--      numbers can move after the fact.
--
-- METRIC DEFINITIONS
--   signup_accounts     = is_hard_signup=1 (an account was created)
--   activated_accounts  = signup + is_first_load_event_after_signup=1 (first board
--                         load; the only activation flag in the table)
--   payers_14d/_28d     = paid within 14/28 days of signup. Not mature until
--                         28 days after the last signup in the window.
--   arr_from_latest_mrr = SUM(mrr_999999)*12 on attribution rows
--   No utm_content / utm_term: the visits table has no such columns, and the
--   creator links carried none.
--   Bots/demo excluded with COALESCE(is_bot_or_demo,0)=0; record_source='signup_flow'.
-- =============================================================================


-- -----------------------------------------------------------------------------
-- Q1. Visits -> signups -> activation -> payers, per creator (visits table)
-- -----------------------------------------------------------------------------
WITH params AS (
    SELECT CURRENT_DATE() AS end_date            -- visits table lags ~1 day
),
events (event, start_date) AS (
    -- Per-event start date = the day the links first went out.
    SELECT * FROM VALUES ('nyc', '2026-10-27'::DATE), ('london', '2026-11-23'::DATE)
),
utm_list (event, creator, creator_group, utm_source, utm_campaign) AS (
    SELECT * FROM VALUES
      ('nyc',    'Soojin', 'Creator Buzz', 'elevate', 'multi-multi-event-multi-soojin'),
      ('nyc',    'Audrey', 'Creator Buzz', 'elevate', 'multi-multi-event-multi-audrey'),
      ('nyc',    'Aria', 'Creator Buzz', 'elevate', 'multi-multi-event-multi-aria'),
      ('nyc',    'Maitri', 'Creator Buzz', 'elevate', 'multi-multi-event-multi-maitri'),
      ('nyc',    'Alexis', 'Creator Buzz', 'elevate', 'multi-multi-event-multi-alexis'),
      ('nyc',    'Natasha', 'Creator Buzz', 'elevate', 'multi-multi-event-multi-natasha'),
      ('nyc',    'Danielle', 'Creator Buzz', 'elevate', 'multi-multi-event-multi-daniellefarage'),
      ('nyc',    'Fiona', 'Creator Buzz', 'elevate', 'multi-multi-event-multi-fifbuilds'),
      ('nyc',    'Max Talks Tech', 'Creator Buzz', 'elevate', 'multi-multi-event-multi-maxtalkstech'),
      ('nyc',    'Mariana (Mar) Antaya', 'Narrative', 'elevate', 'multi-multi-event-multi-mariana'),
      ('nyc',    'Kayvon', 'Narrative', 'elevate', 'multi-multi-event-multi-kayvon'),
      ('nyc',    'Sajjaad', 'Narrative', 'elevate', 'multi-multi-event-multi-sajjaad'),
      ('nyc',    'Taki', 'Narrative', 'elevate', 'multi-multi-event-multi-taki'),
      ('nyc',    'Naya', 'Narrative', 'elevate', 'multi-multi-event-multi-naya'),
      ('nyc',    'Mor Nissim', 'Israeli creator', 'elevate', 'multi-multi-event-multi-mor'),
      ('nyc',    'Eilon (Ayalon) Gruper', 'Israeli creator', 'elevate', 'multi-multi-event-multi-eilon'),
      ('nyc',    'Lauren Vriens', 'Speaker', 'elevate', 'multi-multi-event-multi-laurenvriens'),
      ('nyc',    'Jean Kang', 'Speaker', 'elevate', 'multi-multi-event-multi-jeankang'),
      ('nyc',    'Jade Bonacolta', 'Speaker', 'elevate', 'multi-multi-event-multi-jadebonacolta'),
      ('nyc',    'Hilary Gridley', 'Speaker', 'elevate', 'multi-multi-event-multi-hilarygridley'),
      ('london', 'Charlie Hills', 'Creator Buzz', 'elevate', 'multi-multi-event-london-charlie'),
      ('london', 'Lara Acosta', 'Creator Buzz', 'elevate', 'multi-multi-event-london-lara'),
      ('london', 'Moddy', 'Creator Buzz', 'elevate', 'multi-multi-event-london-moddy'),
      ('london', 'Beatrice Vladut', 'Creator Buzz', 'elevate', 'multi-multi-event-london-beatrice'),
      ('london', 'Agi', 'Creator Buzz', 'elevate', 'multi-multi-event-london-agi'),
      ('london', 'Tunde Alao', 'Creator Buzz', 'elevate', 'multi-multi-event-london-tunde'),
      ('london', 'Hila Naor', 'Scherf', 'elevate', 'multi-multi-event-london-hila'),
      ('london', 'Amichai Sheqel', 'Scherf', 'elevate', 'multi-multi-event-london-amichai'),
      ('london', 'Christian Zimmer', 'Narrative', 'elevate', 'multi-multi-event-london-christian'),
      ('london', 'Zain Ul Abedeen', 'Narrative', 'elevate', 'multi-multi-event-london-zain')
),
v AS (
    SELECT u.creator, u.creator_group, u.utm_campaign, f.*
    FROM utm_list u
    JOIN events e ON e.event = u.event
    JOIN bigbrain.l3.fact_tof_visits_daily f
      ON LOWER(f.visit_marketing_source) = u.utm_source
     AND LOWER(f.visit_campaign_name)    = u.utm_campaign
    CROSS JOIN params p
    WHERE f.record_source = 'signup_flow'
      AND f.day BETWEEN e.start_date AND p.end_date
      AND COALESCE(f.is_bot_or_demo, 0) = 0
)
SELECT
    u.event,
    u.creator_group,
    u.creator,
    u.utm_campaign,
    MIN(v.day)                                                                      AS first_visit_day,
    MAX(v.day)                                                                      AS last_visit_day,
    COUNT(DISTINCT v.visit_id)                                                      AS visits,
    COUNT(DISTINCT v.visitor_id)                                                    AS visitors,
    COUNT(DISTINCT IFF(v.is_get_started = 1, v.visitor_id, NULL))                   AS get_started_visitors,
    COUNT(DISTINCT IFF(v.is_soft_signup = 1, v.pulse_user_id, NULL))                AS soft_signup_users,
    COUNT(DISTINCT IFF(v.is_hard_signup = 1, v.pulse_account_id, NULL))             AS signup_accounts,
    COUNT(DISTINCT IFF(v.is_hard_signup = 1 AND v.is_first_load_event_after_signup = 1,
                       v.pulse_account_id, NULL))                                   AS activated_accounts,
    COUNT(DISTINCT IFF(v.is_payer_14 = 1, v.pulse_account_id, NULL))                AS payers_14d,
    COUNT(DISTINCT IFF(v.is_payer_28 = 1, v.pulse_account_id, NULL))                AS payers_28d
FROM utm_list u
LEFT JOIN v ON v.creator = u.creator
GROUP BY u.event, ROLLUP ((u.creator_group, u.creator, u.utm_campaign))   -- per-event TOTAL rows
ORDER BY u.event, u.creator IS NULL, visits DESC;


-- -----------------------------------------------------------------------------
-- Q2. Attributed visitors, signups, paying accounts and ARR (attribution table)
-- -----------------------------------------------------------------------------
WITH params AS (
    SELECT CURRENT_DATE() AS end_date            -- visits table lags ~1 day
),
events (event, start_date) AS (
    -- Per-event start date = the day the links first went out.
    SELECT * FROM VALUES ('nyc', '2026-10-27'::DATE), ('london', '2026-11-23'::DATE)
),
utm_list (event, creator, creator_group, utm_source, utm_campaign) AS (
    SELECT * FROM VALUES
      ('nyc',    'Soojin', 'Creator Buzz', 'elevate', 'multi-multi-event-multi-soojin'),
      ('nyc',    'Audrey', 'Creator Buzz', 'elevate', 'multi-multi-event-multi-audrey'),
      ('nyc',    'Aria', 'Creator Buzz', 'elevate', 'multi-multi-event-multi-aria'),
      ('nyc',    'Maitri', 'Creator Buzz', 'elevate', 'multi-multi-event-multi-maitri'),
      ('nyc',    'Alexis', 'Creator Buzz', 'elevate', 'multi-multi-event-multi-alexis'),
      ('nyc',    'Natasha', 'Creator Buzz', 'elevate', 'multi-multi-event-multi-natasha'),
      ('nyc',    'Danielle', 'Creator Buzz', 'elevate', 'multi-multi-event-multi-daniellefarage'),
      ('nyc',    'Fiona', 'Creator Buzz', 'elevate', 'multi-multi-event-multi-fifbuilds'),
      ('nyc',    'Max Talks Tech', 'Creator Buzz', 'elevate', 'multi-multi-event-multi-maxtalkstech'),
      ('nyc',    'Mariana (Mar) Antaya', 'Narrative', 'elevate', 'multi-multi-event-multi-mariana'),
      ('nyc',    'Kayvon', 'Narrative', 'elevate', 'multi-multi-event-multi-kayvon'),
      ('nyc',    'Sajjaad', 'Narrative', 'elevate', 'multi-multi-event-multi-sajjaad'),
      ('nyc',    'Taki', 'Narrative', 'elevate', 'multi-multi-event-multi-taki'),
      ('nyc',    'Naya', 'Narrative', 'elevate', 'multi-multi-event-multi-naya'),
      ('nyc',    'Mor Nissim', 'Israeli creator', 'elevate', 'multi-multi-event-multi-mor'),
      ('nyc',    'Eilon (Ayalon) Gruper', 'Israeli creator', 'elevate', 'multi-multi-event-multi-eilon'),
      ('nyc',    'Lauren Vriens', 'Speaker', 'elevate', 'multi-multi-event-multi-laurenvriens'),
      ('nyc',    'Jean Kang', 'Speaker', 'elevate', 'multi-multi-event-multi-jeankang'),
      ('nyc',    'Jade Bonacolta', 'Speaker', 'elevate', 'multi-multi-event-multi-jadebonacolta'),
      ('nyc',    'Hilary Gridley', 'Speaker', 'elevate', 'multi-multi-event-multi-hilarygridley'),
      ('london', 'Charlie Hills', 'Creator Buzz', 'elevate', 'multi-multi-event-london-charlie'),
      ('london', 'Lara Acosta', 'Creator Buzz', 'elevate', 'multi-multi-event-london-lara'),
      ('london', 'Moddy', 'Creator Buzz', 'elevate', 'multi-multi-event-london-moddy'),
      ('london', 'Beatrice Vladut', 'Creator Buzz', 'elevate', 'multi-multi-event-london-beatrice'),
      ('london', 'Agi', 'Creator Buzz', 'elevate', 'multi-multi-event-london-agi'),
      ('london', 'Tunde Alao', 'Creator Buzz', 'elevate', 'multi-multi-event-london-tunde'),
      ('london', 'Hila Naor', 'Scherf', 'elevate', 'multi-multi-event-london-hila'),
      ('london', 'Amichai Sheqel', 'Scherf', 'elevate', 'multi-multi-event-london-amichai'),
      ('london', 'Christian Zimmer', 'Narrative', 'elevate', 'multi-multi-event-london-christian'),
      ('london', 'Zain Ul Abedeen', 'Narrative', 'elevate', 'multi-multi-event-london-zain')
),
a AS (
    SELECT u.creator, c.*
    FROM utm_list u
    JOIN events e ON e.event = u.event
    JOIN bigbrain.l3.fact_campaign_monitoring_dwh c
      ON LOWER(c.source)   = u.utm_source
     AND LOWER(c.campaign) = u.utm_campaign
    CROSS JOIN params p
    WHERE c.type IN ('people', 'attribution')
      AND c.created_at >= e.start_date
      AND c.created_at <  DATEADD(day, 1, p.end_date)
)
SELECT
    u.event,
    u.creator_group,
    u.creator,
    u.utm_campaign,
    COUNT(DISTINCT IFF(a.type = 'people', a.original_visitor_id, NULL))                       AS attributed_visitors,
    COUNT(DISTINCT IFF(a.type = 'attribution', a.pulse_account_id, NULL))                     AS attributed_signups,
    COUNT(DISTINCT IFF(a.type = 'attribution' AND a.is_qualified_signup = 1,
                       a.pulse_account_id, NULL))                                             AS qualified_signups,
    COUNT(DISTINCT IFF(a.type = 'attribution' AND a.first_arr_date IS NOT NULL,
                       a.pulse_account_id, NULL))                                             AS paying_accounts,
    COALESCE(SUM(IFF(a.type = 'attribution', a.mrr_999999, 0)), 0) * 12                       AS arr_from_latest_mrr
FROM utm_list u
LEFT JOIN a ON a.creator = u.creator
GROUP BY u.event, ROLLUP ((u.creator_group, u.creator, u.utm_campaign))
ORDER BY u.event, u.creator IS NULL, attributed_visitors DESC;


-- -----------------------------------------------------------------------------
-- Q3. Discovery: any elevate-sourced or creator-looking campaign NOT in the list
--     (catches typos, new creators, or links edited by the creator)
-- -----------------------------------------------------------------------------
SELECT LOWER(visit_marketing_source) AS utm_source, visit_medium AS utm_medium,
       visit_campaign_name AS utm_campaign, MIN(day) AS first_day, MAX(day) AS last_day,
       COUNT(DISTINCT visit_id) AS visits
FROM bigbrain.l3.fact_tof_visits_daily
WHERE record_source = 'signup_flow'
  AND day >= '2026-10-20'
  AND COALESCE(is_bot_or_demo, 0) = 0
  AND (LOWER(visit_marketing_source) = 'elevate'
       OR LOWER(visit_campaign_name) LIKE '%multi-event-multi%'
       OR LOWER(visit_campaign_name) LIKE 'ww-en-brand-%')
GROUP BY 1, 2, 3
ORDER BY visits DESC;


-- -----------------------------------------------------------------------------
-- Q4. Daily trend (single creator; see Q5 for all London creators) (spot event-day spikes vs. post-driven traffic)
-- -----------------------------------------------------------------------------
SELECT day, COUNT(DISTINCT visit_id) AS visits,
       COUNT(DISTINCT IFF(is_hard_signup = 1, pulse_account_id, NULL)) AS signup_accounts
FROM bigbrain.l3.fact_tof_visits_daily
WHERE record_source = 'signup_flow'
  AND day >= '2026-10-27'
  AND COALESCE(is_bot_or_demo, 0) = 0
  AND LOWER(visit_campaign_name) = 'multi-multi-event-multi-mariana'   -- change me
GROUP BY 1
ORDER BY 1;


-- -----------------------------------------------------------------------------
-- Q5. Daily trend per London creator (event-day spike vs. content-driven)
-- -----------------------------------------------------------------------------
SELECT day, REPLACE(LOWER(visit_campaign_name), 'multi-multi-event-london-', '') AS creator,
       COUNT(DISTINCT visit_id) AS visits,
       COUNT(DISTINCT IFF(is_hard_signup = 1, pulse_account_id, NULL)) AS signup_accounts
FROM bigbrain.l3.fact_tof_visits_daily
WHERE record_source = 'signup_flow'
  AND day >= '2026-11-23'
  AND COALESCE(is_bot_or_demo, 0) = 0
  AND LOWER(visit_marketing_source) = 'elevate'
  AND LOWER(visit_campaign_name) LIKE 'multi-multi-event-london-%'
GROUP BY 1, 2
ORDER BY 2, 1;


-- -----------------------------------------------------------------------------
-- Q6. Daily visits + signups per creator UTM (all creators) -> feeds scripts/post-impact.py
--     Output columns: creator, day, visits, signups  (days with no visits are absent;
--     the script treats missing days as 0). Save the result as CSV and pipe it in:
--       python3 scripts/post-impact.py --q6 q6.csv
--     Same bot filter and utm_list approach as Q1; window = creator's event start -> today.
-- -----------------------------------------------------------------------------
WITH params AS (
    SELECT CURRENT_DATE() AS end_date            -- visits table lags ~1 day
),
events (event, start_date) AS (
    SELECT * FROM VALUES ('nyc', '2026-10-27'::DATE), ('london', '2026-11-23'::DATE)
),
utm_list (event, creator, creator_group, utm_source, utm_campaign) AS (
    SELECT * FROM VALUES
      ('nyc',    'Soojin', 'Creator Buzz', 'elevate', 'multi-multi-event-multi-soojin'),
      ('nyc',    'Audrey', 'Creator Buzz', 'elevate', 'multi-multi-event-multi-audrey'),
      ('nyc',    'Aria', 'Creator Buzz', 'elevate', 'multi-multi-event-multi-aria'),
      ('nyc',    'Maitri', 'Creator Buzz', 'elevate', 'multi-multi-event-multi-maitri'),
      ('nyc',    'Alexis', 'Creator Buzz', 'elevate', 'multi-multi-event-multi-alexis'),
      ('nyc',    'Natasha', 'Creator Buzz', 'elevate', 'multi-multi-event-multi-natasha'),
      ('nyc',    'Danielle', 'Creator Buzz', 'elevate', 'multi-multi-event-multi-daniellefarage'),
      ('nyc',    'Fiona', 'Creator Buzz', 'elevate', 'multi-multi-event-multi-fifbuilds'),
      ('nyc',    'Max Talks Tech', 'Creator Buzz', 'elevate', 'multi-multi-event-multi-maxtalkstech'),
      ('nyc',    'Mariana (Mar) Antaya', 'Narrative', 'elevate', 'multi-multi-event-multi-mariana'),
      ('nyc',    'Kayvon', 'Narrative', 'elevate', 'multi-multi-event-multi-kayvon'),
      ('nyc',    'Sajjaad', 'Narrative', 'elevate', 'multi-multi-event-multi-sajjaad'),
      ('nyc',    'Taki', 'Narrative', 'elevate', 'multi-multi-event-multi-taki'),
      ('nyc',    'Naya', 'Narrative', 'elevate', 'multi-multi-event-multi-naya'),
      ('nyc',    'Mor Nissim', 'Israeli creator', 'elevate', 'multi-multi-event-multi-mor'),
      ('nyc',    'Eilon (Ayalon) Gruper', 'Israeli creator', 'elevate', 'multi-multi-event-multi-eilon'),
      ('nyc',    'Lauren Vriens', 'Speaker', 'elevate', 'multi-multi-event-multi-laurenvriens'),
      ('nyc',    'Jean Kang', 'Speaker', 'elevate', 'multi-multi-event-multi-jeankang'),
      ('nyc',    'Jade Bonacolta', 'Speaker', 'elevate', 'multi-multi-event-multi-jadebonacolta'),
      ('nyc',    'Hilary Gridley', 'Speaker', 'elevate', 'multi-multi-event-multi-hilarygridley'),
      ('london', 'Charlie Hills', 'Creator Buzz', 'elevate', 'multi-multi-event-london-charlie'),
      ('london', 'Lara Acosta', 'Creator Buzz', 'elevate', 'multi-multi-event-london-lara'),
      ('london', 'Moddy', 'Creator Buzz', 'elevate', 'multi-multi-event-london-moddy'),
      ('london', 'Beatrice Vladut', 'Creator Buzz', 'elevate', 'multi-multi-event-london-beatrice'),
      ('london', 'Agi', 'Creator Buzz', 'elevate', 'multi-multi-event-london-agi'),
      ('london', 'Tunde Alao', 'Creator Buzz', 'elevate', 'multi-multi-event-london-tunde'),
      ('london', 'Hila Naor', 'Scherf', 'elevate', 'multi-multi-event-london-hila'),
      ('london', 'Amichai Sheqel', 'Scherf', 'elevate', 'multi-multi-event-london-amichai'),
      ('london', 'Christian Zimmer', 'Narrative', 'elevate', 'multi-multi-event-london-christian'),
      ('london', 'Zain Ul Abedeen', 'Narrative', 'elevate', 'multi-multi-event-london-zain')
)
SELECT
    u.creator,
    f.day,
    COUNT(DISTINCT f.visit_id)                                          AS visits,
    COUNT(DISTINCT IFF(f.is_hard_signup = 1, f.pulse_account_id, NULL)) AS signups
FROM utm_list u
JOIN events e ON e.event = u.event
JOIN bigbrain.l3.fact_tof_visits_daily f
  ON LOWER(f.visit_marketing_source) = u.utm_source
 AND LOWER(f.visit_campaign_name)    = u.utm_campaign
CROSS JOIN params p
WHERE f.record_source = 'signup_flow'
  AND f.day BETWEEN e.start_date AND p.end_date
  AND COALESCE(f.is_bot_or_demo, 0) = 0
GROUP BY u.creator, f.day
ORDER BY u.creator, f.day;
