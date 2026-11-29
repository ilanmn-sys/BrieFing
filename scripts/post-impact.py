#!/usr/bin/env python3
"""Post -> traffic impact. Joins Q6 (daily visits/signups per creator UTM) with
agents/elevate-nyc-content-watch/state/found.json.

  python3 scripts/post-impact.py --q6 q6.csv [--since YYYY-MM-DD] [--format md|csv]
  cat q6.csv | python3 scripts/post-impact.py --q6 -

Q6 CSV columns: creator,day,visits,signups (days with no row = 0 visits).
Per post: visits in the 2 days starting on the post date, vs the creator's baseline =
average daily visits over days in the creator's window (event start -> last day in the CSV,
or --end) that have no post by that creator on the day or the 2 days before.
Posts of the same creator whose dates are <=2 days apart share one window (grouped).
Zero baseline: lift is "n/a" and only the absolute extra visits is reported.
"moved" = lift >= 3x or extra visits >= 10 (the thresholds of the daily DM).
"""
import argparse, csv, json, sys, datetime as dt, re, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FOUND = os.path.join(ROOT, "agents/elevate-nyc-content-watch/state/found.json")
QUERIES = os.path.join(ROOT, "reports/creator-utm-queries.sql")
EVENT_DAYS = {"nyc": (dt.date(2026, 10, 27), dt.date(2026, 10, 29)),
              "london": (dt.date(2026, 11, 23), dt.date(2026, 11, 24))}
START = {"nyc": dt.date(2026, 10, 27), "london": dt.date(2026, 11, 23)}
LONDON = {"charlie hills", "lara acosta", "moddy", "beatrice vladut", "agi", "tunde alao",
          "hila naor", "amichai sheqel", "christian zimmer", "zain ul abedeen"}


def d(s):
    return dt.date.fromisoformat(str(s)[:10])


def toks(s):
    return set(re.findall(r"[a-z0-9]+", s.lower()))


def match_creator(found_name, utm_names):
    """found.json uses full names ('Maitri Mangal'); Q6 uses the utm_list name ('Maitri')."""
    ft = toks(found_name)
    for u in utm_names:
        if u.lower() == found_name.lower():
            return u
    best = None
    for u in utm_names:
        ut = re.findall(r"[a-z0-9]+", re.sub(r"\(.*?\)", "", u.lower()))
        if ut and ut[0] in ft and (best is None or len(u) > len(best)):
            best = u
    return best


def utm_creators(path):
    """Creator names as written in Q1's utm_list (so creators with zero visits still match)."""
    try:
        txt = open(path, encoding="utf-8").read()
    except OSError:
        return []
    return list(dict.fromkeys(re.findall(r"\('(?:nyc|london)',\s*'([^']+)',\s*'[^']+',\s*'elevate'", txt)))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--q6", required=True, help="Q6 CSV path or - for stdin")
    ap.add_argument("--found", default=FOUND)
    ap.add_argument("--since", help="only report posts dated >= this day")
    ap.add_argument("--queries", default=QUERIES, help="SQL file whose utm_list names the creators")
    ap.add_argument("--end", help="last day of data (default: max day in Q6)")
    ap.add_argument("--format", choices=["md", "csv"], default="md")
    ap.add_argument("--moved-only", action="store_true")
    a = ap.parse_args()

    f = sys.stdin if a.q6 == "-" else open(a.q6, newline="", encoding="utf-8")
    daily = {}
    for r in csv.DictReader(f):
        r = {k.strip().lower(): v for k, v in r.items()}
        daily.setdefault(r["creator"], {})[d(r["day"])] = (int(r["visits"]), int(r["signups"]))
    if not daily:
        sys.exit("Q6 input is empty")
    end = d(a.end) if a.end else max(x for c in daily.values() for x in c)
    names = utm_creators(a.queries) or list(daily)
    for n in names: daily.setdefault(n, {})   # creators with no visits at all = zeros
    found = json.load(open(a.found, encoding="utf-8"))["found"]

    posts = {}
    skipped = []
    for p in found:
        u = match_creator(p["creator"], names)
        if not u:
            skipped.append(p["creator"]); continue
        posts.setdefault(u, []).append(p)

    rows = []
    for u, ps in posts.items():
        ev = "london" if u.lower() in LONDON else "nyc"
        start = START[ev]
        ps.sort(key=lambda p: p["date"])
        # group chains of posts <=2 days apart
        groups, cur = [], [ps[0]]
        for p in ps[1:]:
            if (d(p["date"]) - d(cur[-1]["date"])).days <= 2: cur.append(p)
            else: groups.append(cur); cur = [p]
        groups.append(cur)
        pdates = {d(p["date"]) for p in ps}
        days = [start + dt.timedelta(n) for n in range((end - start).days + 1)]
        base_days = [x for x in days if not any((x - dt.timedelta(k)) in pdates for k in range(3))]
        vis = lambda x: daily[u].get(x, (0, 0))[0]
        sig = lambda x: daily[u].get(x, (0, 0))[1]
        baseline = sum(vis(x) for x in base_days) / len(base_days) if base_days else None
        for g in groups:
            g0, g1 = d(g[0]["date"]), d(g[-1]["date"])
            win = [g0 + dt.timedelta(n) for n in range((g1 - g0).days + 2)]  # first post .. last post + 1
            wv = sum(vis(x) for x in win); ws = sum(sig(x) for x in win)
            avail = [x for x in win if x <= end]
            partial = len(avail) < len(win)
            base_w = (baseline or 0) * len(win)
            extra = wv - base_w
            lift = (wv / base_w) if base_w > 0 else None
            pre = g0 < start
            if pre: lift, extra, wv, ws = None, None, "n/a", "n/a"
            ev0, ev1 = EVENT_DAYS[ev]
            on_event = any(ev0 <= x <= ev1 for x in win)
            rose = vis(g0) > vis(g0 - dt.timedelta(1))   # traffic must step up on the post day
            moved = rose and (not pre) and ((lift is not None and lift >= 3) or extra >= 10)
            for p in g:
                pd = d(p["date"])
                rows.append(dict(
                    creator=p["creator"], post_date=p["date"], platform=p["platform"], url=p["url"],
                    visits_post_day=vis(pd), visits_next_day=vis(pd + dt.timedelta(1)),
                    visits_prev_day=vis(pd - dt.timedelta(1)),
                    window_visits=wv, window_days=len(win),
                    baseline_per_day=round(baseline, 2) if baseline is not None else "",
                    extra_visits=round(extra, 1) if extra is not None else "n/a",
                    lift_x=round(lift, 1) if lift is not None else "n/a",
                    signups_window=ws, moved="yes" if moved else "",
                    note=("; ".join(filter(None, [
                        f"same window ({len(g)} posts)" if len(g) > 1 else "",
                        "partial window (data ends %s)" % end if partial else "",
                        "posted before creator window start (no UTM data)" if pre else "",
                        "window overlaps event days (event traffic inflates it)" if on_event and not pre else "",
                        "traffic not above prev day: pre-existing, not the post" if (not rose and not pre and (lift or 0) >= 3 or not rose and not pre and extra >= 10) else "",
                        "baseline 0: absolute only" if base_w == 0 and not pre else ""])))))
    rows.sort(key=lambda r: (r["post_date"], r["creator"]))
    if a.since: rows = [r for r in rows if r["post_date"] >= a.since]
    if a.moved_only: rows = [r for r in rows if r["moved"]]

    cols = ["creator", "post_date", "platform", "url", "visits_post_day", "visits_next_day",
            "visits_prev_day", "window_visits", "window_days", "baseline_per_day", "extra_visits",
            "lift_x", "signups_window", "moved", "note"]
    if a.format == "csv":
        w = csv.DictWriter(sys.stdout, cols); w.writeheader(); w.writerows(rows)
    else:
        print("| " + " | ".join(cols) + " |"); print("|" + "---|" * len(cols))
        for r in rows: print("| " + " | ".join(str(r[c]) for c in cols) + " |")
    if skipped:
        print("\n(no UTM / unmatched creators skipped: %s)" % ", ".join(sorted(set(skipped))), file=sys.stderr)
    print("data through %s" % end, file=sys.stderr)


if __name__ == "__main__":
    main()
