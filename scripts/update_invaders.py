#!/usr/bin/env python3
"""Refresh invaders.json with the latest mosaic statuses from the pnote.eu map.

pnote.eu follows Invader Spotter's statuses within a few days, but its data can't be
fetched from the browser (no CORS), so a scheduled GitHub Action runs this script and
commits the result next to index.html.

invaders.json keeps the app's own row format: [id, lat, lng, s, d, pts, hint]
  s = coarse status, index into S_NAME  (OK, Damaged, Destroyed, Hidden, Unknown)
  d = detailed status, index into DETAIL (see below)
Only statuses (and missing hints) come from pnote; coordinates and points stay ours,
because pnote's coordinates are deliberately blurred by up to 10 m.

Usage:  python3 scripts/update_invaders.py [path/to/invaders.json]
Exits 0 whether or not anything changed; the workflow commits only if the file changed.
"""
import email.utils
import json
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

SOURCE = "https://pnote.eu/projects/invaders/map/invaders.json"
DETAIL = ["OK", "a little damaged", "damaged", "very damaged", "destroyed", "hidden", "unknown"]
# pnote status -> (coarse s, default detail d, details that already agree with it)
STATUS = {
    "OK":        (0, 0, {0}),
    "damaged":   (1, 2, {1, 2, 3}),
    "destroyed": (2, 4, {4}),
    "hidden":    (3, 5, {5}),
}


def fetch():
    req = urllib.request.Request(SOURCE, headers={"User-Agent": "invader-radar-data-updater"})
    with urllib.request.urlopen(req, timeout=60) as r:
        data = json.load(r)
        modified = r.headers.get("Last-Modified")
    if not isinstance(data, list) or len(data) < 1000:
        sys.exit(f"Refusing to update: source returned {type(data).__name__} with {len(data)} entries")
    as_of = email.utils.parsedate_to_datetime(modified) if modified else datetime.now(timezone.utc)
    return data, as_of.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def main():
    path = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "invaders.json")
    current = json.loads(path.read_text(encoding="utf-8"))
    rows = [list(r) for r in current["rows"]]
    by_id = {r[0]: r for r in rows}

    src, as_of = fetch()
    changed = added = unknown = 0
    for x in src:
        st = STATUS.get(x.get("status"))
        if st is None:
            unknown += 1
            continue
        s, d_default, d_ok = st
        hint = (x.get("hint") or "").strip()
        row = by_id.get(x["id"])
        if row is None:
            lat, lng = x.get("obf_lat"), x.get("obf_lng")
            if lat is None or lng is None:
                continue
            row = [x["id"], round(lat, 6), round(lng, 6), s, d_default, 0, hint]
            rows.append(row); by_id[row[0]] = row; added += 1
            continue
        before = list(row)
        if row[3] != s or row[4] not in d_ok:
            row[3], row[4] = s, d_default
        if not row[6] and hint:
            row[6] = hint
        if row != before:
            changed += 1

    print(f"{len(src)} from source, {changed} updated, {added} added, {unknown} with an unrecognised status")
    if not changed and not added:
        print("No changes.")
        return

    def key(r):
        code, _, num = r[0].partition("_")
        return (code, int(num) if num.isdigit() else 0, r[0])
    rows.sort(key=key)
    out = {"asOf": as_of, "source": SOURCE, "detail": DETAIL, "rows": rows}
    # one row per line keeps git diffs readable
    body = ",\n".join(json.dumps(r, ensure_ascii=False, separators=(",", ":")) for r in rows)
    head = json.dumps({k: v for k, v in out.items() if k != "rows"}, ensure_ascii=False)[:-1]
    path.write_text(f'{head}, "rows": [\n{body}\n]}}\n', encoding="utf-8")
    print(f"Wrote {path} (statuses as of {as_of}).")


if __name__ == "__main__":
    main()
