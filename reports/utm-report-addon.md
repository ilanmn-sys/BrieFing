# UTM report trigger: addition (paste at the end of the brief)

6. POST IMPACT (post → traffic): after the existing queries, run Q6 and pipe it to the impact script.
   - Run Q6 (the last query in `reports/creator-utm-queries.sql`) with `mcp__Kremer__run-sql` (one statement) and save the rows as CSV with the header `creator,day,visits,signups` to `/tmp/q6.csv`.
   - Commands (from the repo root), `<LAST>` = the date of the last UTM report (YYYY-MM-DD):
     ```
     python3 scripts/post-impact.py --q6 /tmp/q6.csv --since <LAST> --moved-only --format md
     python3 scripts/post-impact.py --q6 /tmp/q6.csv --since <LAST> --format csv   # all posts, for the notes
     ```
     The script reads `agents/elevate-nyc-content-watch/state/found.json` itself. The data's newest day is yesterday (the visits table lags a day), so a post from yesterday has a partial window: the script says so in `note`; show the lift anyway but write "(חלקי)".
   - In the DM add at most 4 lines under the heading `🎯 פוסטים שהזיזו`: only posts since the last report with lift ≥3x or ≥10 extra visits (the script's `moved` = yes already applies both rules, plus "traffic stepped up on the post day"). Each line: creator, lift, visits, signups, and the post URL as a hyperlink on the platform name, e.g. `<URL|Instagram> Sajjaad: 4.3x, 14 ביקורים (+10.8), 2 הרשמות`. Grouped posts ("same window") are one line. Lift `n/a` (baseline 0) → write the absolute extra visits only.
   - If no row qualifies, write the single line `— אין פוסט חדש שהזיז`.
   - A post whose note says "window overlaps event days" or "pre-existing" is not a hit by itself: do not list it as proof, mention it at most as "(ביום האירוע)".
   - If Q6 or the script fails, say so in the DM (degrade loudly); never print a made-up lift.
