#!/usr/bin/env python3
"""Build the JSON snapshot behind the Elevate Creator Report artifact.

  python3 scripts/build-report-snapshot.py --q1 q1.csv --q6 q6.csv --out snapshot.json

q1 CSV: creator,visits,accounts,activated,payers_28d,visits_yesterday   (Q1, one row per creator)
q6 CSV: creator,day,visits,signups                                      (Q6, daily)
Other inputs are read from the repo: reports/creator-utm-inputs.csv (fees, travel, roster of
creators), reports/creator-followers.csv, agents/elevate-nyc-content-watch/state/{found,
story-mentions,roster}.json. "moved" posts come from scripts/post-impact.py (run as a subprocess,
so the thresholds stay in one place). Read-only: writes only --out.
"""
import argparse, csv, datetime as dt, json, os, re, subprocess, sys
from zoneinfo import ZoneInfo

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATE = os.path.join(ROOT, "agents/elevate-nyc-content-watch/state")
INPUTS = os.path.join(ROOT, "reports/creator-utm-inputs.csv")
FOLLOWERS = os.path.join(ROOT, "reports/creator-followers.csv")
START = {"nyc": dt.date(2026, 10, 27), "london": dt.date(2026, 11, 23)}
EVENT_DAYS = {"nyc": {dt.date(2026, 10, 28), dt.date(2026, 10, 29)}}
DAILY_FROM = dt.date(2026, 10, 27)
TRAVEL_ONLY = {"hila", "amichai", "mor", "eilon"}      # keyed by first token
SPEAKERS = {"lauren", "jean", "jade", "hilary"}
GUEST = {"kierra"}
AGENCY = {"creator buzz": "Creator Buzz", "narrative": "Narrative", "scherf": "Scherf",
          "direct (il)": "Direct", "direct (scherf)": "Scherf", "elevate speaker": "Direct",
          "dinner guest": "Direct"}
NOTES = {
    "moddy": "Burst 24.11 17:31-17:41 UTC (154 of 156 visits on 24.11) likely bots",
    "hila": "Hotel cost estimated (rate not quoted)",
    "mor": "No content fee on file: travel cost only",
    "eilon": "No content fee on file: travel cost only",
    "kierra": "monday.com employee / dinner guest, no UTM link",
}


def d(s): return dt.date.fromisoformat(str(s)[:10])
def num(x):
    try: return float(str(x).replace(",", "").strip() or 0)
    except ValueError: return 0.0
def toks(s): return re.findall(r"[a-z0-9]+", re.sub(r"\(.*?\)", "", s.lower()))
def alltoks(s): return set(re.findall(r"[a-z0-9]+", s.lower()))
def first(s):
    t = toks(s); return t[0] if t else ""


def match(name, canon):
    """Map a name from any file onto a canonical creator name (inputs csv). Exact (normalised)
    first, then the canonical's first token present in `name` (longest canonical wins)."""
    n = " ".join(toks(name))
    for c in canon:
        if " ".join(toks(c)) == n or c.lower() == name.lower(): return c
    nt = alltoks(name); best = None; bs = 0
    for c in canon:
        ct = toks(c)
        if ct and ct[0] in nt:
            s = sum(1 for t in ct if t in nt)
            if s > bs: best, bs = c, s
    return best


def rows(path):
    with open(path, newline="", encoding="utf-8") as f:
        return [{(k or "").strip().lower(): (v or "").strip() for k, v in r.items()} for r in csv.DictReader(f)]


def rd(x): return int(round(x))
def ratio(a, b): return round(a / b, 2) if b else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--q1", required=True); ap.add_argument("--q6", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--data-through", help="default: last day in Q6")
    ap.add_argument("--today", help="default: today in Asia/Jerusalem")
    a = ap.parse_args()

    updated = a.today or dt.datetime.now(ZoneInfo("Asia/Jerusalem")).date().isoformat()
    inputs = rows(INPUTS)
    canon = [r["creator"] for r in inputs]
    warn = []

    q6 = {}
    for r in rows(a.q6):
        c = match(r["creator"], canon)
        if not c: warn.append("Q6 creator unmatched: " + r["creator"]); continue
        v, s = q6.setdefault(c, {}).get(d(r["day"]), (0, 0))
        q6[c][d(r["day"])] = (v + int(num(r["visits"])), s + int(num(r["signups"])))
    if not q6: sys.exit("Q6 is empty")
    through = d(a.data_through) if a.data_through else max(x for c in q6.values() for x in c)

    q1 = {}
    for r in rows(a.q1):
        c = match(r["creator"], canon)
        if not c: warn.append("Q1 creator unmatched: " + r["creator"]); continue
        q1[c] = r
    fol = {}
    for r in rows(FOLLOWERS):
        c = match(r["creator"], canon)
        if not c: warn.append("followers creator unmatched: " + r["creator"]); continue
        fol[c] = int(num(r["total"]))
    roster = {}
    for r in json.load(open(os.path.join(STATE, "roster.json"), encoding="utf-8"))["creators"]:
        c = match(r["name"], canon)
        if not c: warn.append("roster creator unmatched: " + r["name"]); continue
        roster[c] = r
    posts, stories = {}, {}
    for p in json.load(open(os.path.join(STATE, "found.json"), encoding="utf-8"))["found"]:
        c = match(p["creator"], canon)
        if not c: warn.append("found.json creator unmatched: " + p["creator"]); continue
        posts.setdefault(c, []).append(p)
    for m in json.load(open(os.path.join(STATE, "story-mentions.json"), encoding="utf-8"))["mentions"]:
        c = match(m["creator"], canon)
        if not c: warn.append("story-mentions creator unmatched: " + m["creator"]); continue
        stories[c] = stories.get(c, 0) + 1
    for c in canon:
        for label, dct in (("Q1", q1), ("Q6", q6), ("followers", fol), ("roster", roster)):
            if c not in dct and not (label == "Q6" or (label == "Q1" and c.startswith("Kierra"))):
                warn.append("%s has no %s row" % (c, label))

    creators = []
    for r in inputs:
        c = r["creator"]; ev = r["event"]; f1 = first(c)
        fee, travel = num(r["fee_usd"]), num(r["travel_usd"])
        cost = fee + travel
        q = q1.get(c, {})
        series_src = q6.get(c, {})
        days = [START[ev] + dt.timedelta(n) for n in range((through - START[ev]).days + 1)]
        series = [[x.isoformat(), series_src.get(x, (0, 0))[0], series_src.get(x, (0, 0))[1]] for x in days]
        visits = int(num(q.get("visits", sum(s[1] for s in series))))
        accounts = int(num(q.get("accounts", sum(s[2] for s in series))))
        if visits != sum(s[1] for s in series):
            warn.append("%s: Q1 visits %d != Q6 sum %d" % (c, visits, sum(s[1] for s in series)))
        typ = ("Travel only" if f1 in TRAVEL_ONLY else "Speaker" if f1 in SPEAKERS
               else "Guest creator" if f1 in GUEST else "Paid creator")
        ro = roster.get(c, {})
        agency = AGENCY.get((ro.get("source") or r["group"]).lower(), ro.get("source") or r["group"])
        if visits == 0: flag = "none"
        elif ev == "nyc":
            on = sum(s[1] for s in series if d(s[0]) in EVENT_DAYS["nyc"])
            flag = "event" if on / visits > 0.5 else "content"
        else: flag = "unclear" if visits < 10 else "content"
        ps = sorted(posts.get(c, []), key=lambda p: p["date"])
        followers = fol.get(c, 0)
        creators.append(dict(
            name=c, event=ev, type=typ, agency=agency, fee=rd(fee), travel=rd(travel), cost=rd(cost),
            followers=followers, visits=visits, accounts=accounts,
            activated=int(num(q.get("activated", 0))), payers=int(num(q.get("payers_28d", 0))),
            visitsYesterday=int(num(q.get("visits_yesterday", 0))),
            perVisit=ratio(cost, visits) if cost > 0 else None,
            perAccount=ratio(cost, accounts) if cost > 0 else None,
            visitsPer10k=round(visits / followers * 10000, 1) if followers else None,
            flag=flag, note=NOTES.get(f1, ""), posts=len(ps), storyMentions=stories.get(c, 0),
            lastPost=ps[-1]["date"] if ps else "", lastPostUrl=ps[-1]["url"] if ps else "",
            crmItemId=int(num(r["crm_item_id"])), series=series))

    def rank(x):
        if x["cost"] > 0 and x["visits"] > 0: return (0, x["perVisit"], 0)
        if x["cost"] == 0: return (1, -x["visits"], -x["accounts"])
        return (2, -x["cost"], 0)
    creators.sort(key=lambda x: (x["event"] != "nyc", rank(x)))     # nyc first, then london

    events = {}
    for ev in ("london", "nyc"):
        cs = [x for x in creators if x["event"] == ev]
        t = {k: sum(x[k] for x in cs) for k in ("visits", "accounts", "activated", "payers", "cost",
                                              "followers", "posts", "storyMentions")}
        events[ev] = dict(creators=len(cs), **t, perVisit=ratio(t["cost"], t["visits"]),
                          perAccount=ratio(t["cost"], t["accounts"]))

    daily = []
    for n in range((through - DAILY_FROM).days + 1):
        day = DAILY_FROM + dt.timedelta(n); row = {"day": day.isoformat()}
        for ev in ("london", "nyc"):
            vs = [q6.get(x["name"], {}).get(day, (0, 0)) for x in creators if x["event"] == ev]
            row[ev] = {"visits": sum(v[0] for v in vs), "signups": sum(v[1] for v in vs)}
        daily.append(row)

    moved = []
    try:
        out = subprocess.run([sys.executable, os.path.join(ROOT, "scripts/post-impact.py"), "--q6", a.q6,
                              "--format", "csv", "--moved-only", "--end", through.isoformat()],
                             capture_output=True, text=True, check=True).stdout
        for r in csv.DictReader(out.splitlines()):
            lift = r["lift_x"]
            moved.append(dict(creator=r["creator"], date=r["post_date"], platform=r["platform"], url=r["url"],
                              lift=float(lift) if lift not in ("", "n/a") else None,
                              extraVisits=num(r["extra_visits"]), visits=int(num(r["window_visits"])),
                              signups=int(num(r["signups_window"])), note=r["note"]))
        moved.sort(key=lambda m: m["date"], reverse=True); moved = moved[:15]
    except Exception as e:
        warn.append("post-impact failed: %s" % e)

    notes = ["Moddy burst 24.11 17:31-17:41 UTC likely bots (154 of 156 visits on 24.11)",
             "Hila hotel cost estimated at Amichai's GBP 230/night (rate not quoted)",
             "Payer flags mature 28 days after signup (NYC ~24.11 onward, London ~22.12)",
             "Visits table lags a day: data through %s" % through.isoformat()]
    notes += ["WARN " + w for w in warn]

    snap = dict(updated=updated, dataThrough=through.isoformat(), events=events, creators=creators,
                daily=daily, moved=moved, notes=notes)
    with open(a.out, "w", encoding="utf-8") as f:
        json.dump(snap, f, ensure_ascii=False, separators=(",", ":"))
    size = os.path.getsize(a.out)
    for w in warn: print("WARN", w, file=sys.stderr)
    print("wrote %s (%d bytes), %d creators, through %s" % (a.out, size, len(creators), through), file=sys.stderr)
    if size > 150_000: sys.exit("snapshot exceeds 150KB")


if __name__ == "__main__":
    main()
