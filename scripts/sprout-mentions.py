#!/usr/bin/env python3
"""Pull @mondaydotcom story mentions (and other mentions) by tracked creators from Sprout Social
and log them, append-only, in agents/elevate-nyc-content-watch/state/story-mentions.json.

  python3 scripts/sprout-mentions.py --from 2026-11-23 [--to now] [--dry-run] [--json]

The environment proxy injects the Sprout token: the Authorization header here is a dummy.
Stories die in 24h, so run daily. Dedup key = Sprout message guid. Cursor pagination
(paging.next_cursor -> page_cursor), never "page". Exit code 1 on any API failure (loud).
Prints one JSON summary line: new mentions per creator + the new rows.
"""
import argparse, json, os, re, sys, time, urllib.request, urllib.error, datetime as dt

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATE = os.path.join(ROOT, "agents/elevate-nyc-content-watch/state")
API = "https://api.sproutsocial.com/v1/1671587/messages"
GROUP = 1774155
PROFILES = {"instagram": 5027452, "tiktok": 5258238}
FIELDS = ["created_time", "from", "post_type", "inbox_permalink", "guid"]
# Mentions only: story mentions + other mention-type items. Plain DMs/comments are not logged.
KEEP = re.compile(r"MENTION|PHOTO_TAG", re.I)


def call(body, retries=3):
    data = json.dumps(body).encode()
    for i in range(retries):
        req = urllib.request.Request(API, data=data, method="POST", headers={
            "Authorization": "Bearer dummy", "Content-Type": "application/json", "Accept": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            msg = e.read().decode("utf-8", "replace")[:300]
            if e.code in (429, 500, 502, 503) and i < retries - 1:
                time.sleep(2 * (i + 1)); continue
            raise SystemExit(f"Sprout HTTP {e.code}: {msg}")
        except urllib.error.URLError as e:
            if i < retries - 1: time.sleep(2 * (i + 1)); continue
            raise SystemExit(f"Sprout unreachable: {e}")


def pull(profile_id, t0, t1):
    out, cursor = [], None
    while True:
        body = {"fields": FIELDS, "limit": 100, "sort": ["created_time:asc"],
                "filters": [f"customer_profile_id.eq({profile_id})", f"group_id.eq({GROUP})",
                            f"created_time.in({t0}..{t1})"]}
        if cursor: body["page_cursor"] = cursor
        r = call(body)
        out += r.get("data", [])
        cursor = (r.get("paging") or {}).get("next_cursor")
        if not r.get("data") or not cursor: return out


def handle_map():
    m = {}
    roster = json.load(open(os.path.join(STATE, "roster.json"), encoding="utf-8"))["creators"]
    for c in roster:
        mm = re.search(r"instagram\.com/([^/?#]+)", c.get("instagram") or "")
        if mm: m[mm.group(1).lower()] = c["name"]
        mm = re.search(r"tiktok\.com/@([^/?#]+)", c.get("tiktok") or "")
        if mm: m["tiktok:" + mm.group(1).lower()] = c["name"]
    h = json.load(open(os.path.join(STATE, "handles.json"), encoding="utf-8"))
    m.update({k.lower().lstrip("@"): v for k, v in h.get("instagram", {}).items()})
    m.update({"tiktok:" + k.lower().lstrip("@"): v for k, v in h.get("tiktok", {}).items()})
    return m


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--from", dest="t0", required=True, help="YYYY-MM-DD or ISO UTC")
    ap.add_argument("--to", dest="t1", default="now")
    ap.add_argument("--dry-run", action="store_true", help="do not write story-mentions.json")
    ap.add_argument("--all-types", action="store_true", help="keep every post_type from tracked creators")
    a = ap.parse_args()
    iso = lambda s: s if "T" in s else s + "T00:00:00"
    t0 = iso(a.t0)
    t1 = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S") if a.t1 == "now" else iso(a.t1)
    hmap = handle_map()
    path = os.path.join(STATE, "story-mentions.json")
    store = json.load(open(path, encoding="utf-8")) if os.path.exists(path) else {
        "note": "Append-only log of @mondaydotcom story/post mentions by tracked creators, from Sprout (scripts/sprout-mentions.py). Dedup key = id (Sprout guid). Story media is not exposed by Sprout.",
        "mentions": []}
    seen = {m["id"] for m in store["mentions"]}
    new, types, unmapped = [], {}, {}
    for platform, pid in PROFILES.items():
        for m in pull(pid, t0, t1):
            pt = m.get("post_type", "")
            sn = ((m.get("from") or {}).get("screen_name") or "").lower().lstrip("@")
            key = sn if platform == "instagram" else "tiktok:" + sn
            if KEEP.search(pt) or a.all_types:
                types[pt] = types.get(pt, 0) + 1
            if not (KEEP.search(pt) or a.all_types): continue
            creator = hmap.get(key)
            if not creator:
                unmapped[sn] = unmapped.get(sn, 0) + 1; continue
            if m["guid"] in seen: continue
            seen.add(m["guid"])
            new.append({"id": m["guid"], "creator": creator, "handle": sn, "platform": platform,
                        "time_utc": m["created_time"], "post_type": pt,
                        "inbox_permalink": m.get("inbox_permalink")})
    if new and not a.dry_run:
        store["mentions"] += new
        tmp = path + ".tmp"
        json.dump(store, open(tmp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        os.replace(tmp, path)
    per = {}
    for n in new: per[n["creator"]] = per.get(n["creator"], 0) + 1
    print(json.dumps({"window": [t0, t1], "new_total": len(new), "new_per_creator": per,
                      "types_seen": types, "unmapped_mention_senders": len(unmapped),
                      "dry_run": a.dry_run, "new": new}, ensure_ascii=False))


if __name__ == "__main__":
    main()
