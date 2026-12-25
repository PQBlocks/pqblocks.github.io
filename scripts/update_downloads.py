#!/usr/bin/env python3
"""Keep the homepage download count current from the public PyPI and npm statistics APIs (no keys needed).

How the number stays real and never drops
- PyPI's API only reaches back about 180 days, so a ledger (data/downloads.json) keeps one number per registry
  per day. Each run adds the days it can see; a stored day is never lowered, so days that later fall out of
  PyPI's window stay counted. The total is the sum of the ledger.
- PyPI includes mirrors. Counts represent downloads, not unique installations.
- Only complete UTC days are counted (today is still partial).
- Safety: the run aborts and writes nothing if any request fails, if a registry returns no data, or if the
  total would go down. A package with no statistics yet (HTTP 404) counts as zero.
- Run at least every ~150 days or PyPI days can be missed (the site workflow runs it several times a day).

Outputs: data/downloads.json (ledger), docs/includes/downloads.md (homepage block),
docs/assets/downloads.json (public copy with the daily figures).

    python3 scripts/update_downloads.py            # live update
    python3 scripts/update_downloads.py --selftest  # offline checks
"""
import datetime
import json
import pathlib
import sys
import time
import urllib.error
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
LEDGER = ROOT / "data" / "downloads.json"
BLOCK = ROOT / "docs" / "includes" / "downloads.md"
PUBLIC = ROOT / "docs" / "assets" / "downloads.json"
NPM_START = datetime.date(2025, 1, 1)      # before the first npm publish
NPM_CHUNK_DAYS = 300                       # the npm range API allows at most 18 months per request


def get(url):
    """JSON from a URL; None for HTTP 404 (no statistics yet); raises on any other failure."""
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "pqblocks-site-downloads"})
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code == 404:
                print(f"::warning::No download data for {url} (HTTP 404)")
                return None
            if e.code not in (429, 500, 502, 503, 504) or attempt == 3:
                raise
        time.sleep(5 * (attempt + 1))


def packages():
    cat = json.loads((ROOT / "data" / "catalog.json").read_text())
    pkgs = cat["packages"] if isinstance(cat, dict) else cat
    return registry_names(pkgs)


def registry_names(pkgs):
    pypi = sorted({p["package"] for p in pkgs if p.get("on_pypi")})
    npm = sorted({p.get("import_npm") or p["package"] for p in pkgs if p.get("on_npm")})
    return pypi, npm


def pypi_days(names):
    days = {}
    for name in names:
        data = get(f"https://pypistats.org/api/packages/{name}/overall")
        for row in (data or {}).get("data", []):
            if row["category"] == "with_mirrors":
                days[row["date"]] = days.get(row["date"], 0) + row["downloads"]
        time.sleep(0.5)
    return days


def npm_days(names, last):
    days = {}
    for name in names:
        start = NPM_START
        while start <= last:
            end = min(start + datetime.timedelta(days=NPM_CHUNK_DAYS - 1), last)
            data = get(f"https://api.npmjs.org/downloads/range/{start}:{end}/{name}")
            for row in (data or {}).get("downloads", []):
                days[row["day"]] = days.get(row["day"], 0) + row["downloads"]
            start = end + datetime.timedelta(days=1)
        time.sleep(0.3)
    return days


def merge(stored, fresh, last_day):
    """Add fresh days to the stored ones: complete days only, and a stored day is never lowered."""
    out = dict(stored)
    for day, n in fresh.items():
        if day <= last_day:
            out[day] = max(out.get(day, 0), n)
    return dict(sorted(out.items()))


def total(ledger):
    return sum(sum(ledger[reg].values()) for reg in ("pypi", "npm"))


def render(count, through):
    d = datetime.date.fromisoformat(through)
    return ('<div class="pqb-stat" markdown>\n'
            f'<p class="pqb-stat__number">{count:,}+</p>\n'
            '<p class="pqb-stat__label">Total downloads</p>\n'
            f'<p class="pqb-stat__asof">Through {d.day} {d.strftime("%B %Y")}</p>\n'
            '</div>\n')


def update(ledger, fresh, last_day):
    """Return the new ledger, or raise if the result would be unsafe to publish."""
    for reg in ("pypi", "npm"):
        if not fresh[reg]:
            raise RuntimeError(f"{reg} returned no data; nothing written")
    new = {reg: merge(ledger.get(reg, {}), fresh[reg], last_day) for reg in ("pypi", "npm")}
    if total(new) < total({r: ledger.get(r, {}) for r in ("pypi", "npm")}):
        raise RuntimeError("the total would go down; nothing written")
    return new


def selftest():
    dual = {"package": "pqblocks-example", "import_npm": "@pqblocks/example", "on_pypi": True, "on_npm": True}
    assert registry_names([dual, dual, {"held": "missing topic"}]) == (["pqblocks-example"], ["@pqblocks/example"])
    # a stored day is never lowered, later days are added, partial days are ignored
    assert merge({"2026-01-01": 10}, {"2026-01-01": 4, "2026-01-02": 7, "2026-01-03": 9}, "2026-01-02") == \
        {"2026-01-01": 10, "2026-01-02": 7}
    # a higher revised number for a stored day is taken
    assert merge({"2026-01-01": 10}, {"2026-01-01": 12}, "2026-01-02") == {"2026-01-01": 12}
    # days that fall out of the fresh window stay counted
    old = {"pypi": {"2026-01-01": 5, "2026-07-01": 6}, "npm": {"2026-07-01": 1}}
    new = update(old, {"pypi": {"2026-07-01": 6, "2026-07-02": 2}, "npm": {"2026-07-01": 1}}, "2026-07-02")
    assert total(new) == 5 + 6 + 2 + 1 and new["pypi"]["2026-01-01"] == 5
    # a registry that returns nothing aborts the run
    for bad in ({"pypi": {}, "npm": {"2026-07-01": 1}}, {"pypi": {"2026-07-01": 6}, "npm": {}}):
        try:
            update(old, bad, "2026-07-02")
        except RuntimeError:
            pass
        else:
            raise AssertionError("an empty registry must abort")
    block = render(21186, "2026-12-13")
    assert "21,186+" in block and "Total downloads" in block and "Through 13 December 2026" in block
    assert "Counted" not in block and "PyPI" not in block and "npm" not in block
    print("selftest ok")


def main():
    last_day = datetime.datetime.now(datetime.timezone.utc).date() - datetime.timedelta(days=1)
    pypi_names, npm_names = packages()
    ledger = json.loads(LEDGER.read_text()) if LEDGER.exists() else {"pypi": {}, "npm": {}}
    fresh = {"pypi": pypi_days(pypi_names), "npm": npm_days(npm_names, last_day)}
    new = update(ledger, fresh, last_day.isoformat())
    count = total(new)
    through = max(max(new["pypi"]), max(new["npm"]))
    LEDGER.write_text(json.dumps(new, indent=0, sort_keys=True) + "\n")
    BLOCK.write_text(render(count, through))
    PUBLIC.write_text(json.dumps({"total": count, "through": through, "note": "Daily PyPI downloads including mirrors and npm downloads. Each registry retains its highest observed daily count. Recent days may be revised.",
                                  "pypi": new["pypi"], "npm": new["npm"]}, indent=0, sort_keys=True) + "\n")
    print(f"total {count:,} through {through} ({len(pypi_names)} PyPI + {len(npm_names)} npm packages)")


if __name__ == "__main__":
    selftest() if "--selftest" in sys.argv else main()
