#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = ["httpx", "beautifulsoup4"]
# ///
"""Extract article URL / title / author for each registered Advent Calendar.

Reads the registry at calendars/calendars.json, fetches each Qiita Advent
Calendar page, and writes per-calendar outputs:

    calendars/<slug>/<year>/calendar.json   (metadata + entries)
    calendars/<slug>/<year>/articles.md     (readable table)

Non-Qiita calendars get a calendar.json with "extraction": "unsupported"
and no articles.md content beyond the source link.

Usage:
    uv run scripts/extract_calendars.py                 # all Qiita calendars
    uv run scripts/extract_calendars.py --only botter/2025 market-api/2026
    uv run scripts/extract_calendars.py --offline page.html --slug botter --year 2025

Notes:
- Qiita calendar pages are slow through some proxies (50s+ observed);
  the default read timeout is generous and each page is fetched once,
  sequentially.
- This environment's NO_PROXY may contain bracketed IPv6 entries that
  httpx cannot parse; they are sanitised in-process below.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import sys
from pathlib import Path

# httpx chokes on bracketed IPv6 entries in NO_PROXY (e.g. "[::1]").
for _var in ("NO_PROXY", "no_proxy"):
    if _var in os.environ:
        parts = [p for p in os.environ[_var].split(",") if not p.strip().startswith("[")]
        os.environ[_var] = ",".join(parts) or "localhost,127.0.0.1"

import httpx  # noqa: E402
from bs4 import BeautifulSoup  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
REGISTRY = ROOT / "calendars" / "calendars.json"
USER_AGENT = "financial-qiita-extractor/0.1 (+https://github.com/ysk-agent/financial-qiita)"


def calendar_dir(entry: dict) -> Path:
    return ROOT / "calendars" / entry["slug"] / str(entry["year"] or "unknown")


def parse_qiita_calendar(html: str, year: int) -> list[dict]:
    """Parse the series tables of a Qiita Advent Calendar page.

    Each series is a <section> with an <h2>Series N</h2> and one or more
    duplicate renderings of the same table (responsive variants); only the
    first table per section is used. A filled cell contains an author
    anchor (href="/<user>", text "@<user>") and an article anchor whose
    href is the article URL (Qiita or external) and whose text is the
    title. Dates are computed from the cell's grid position: the first
    cell is the Sunday of the week containing Dec 1.
    """
    soup = BeautifulSoup(html, "html.parser")
    entries: list[dict] = []
    dec1 = dt.date(year, 12, 1)
    first_sunday = dec1 - dt.timedelta(days=(dec1.weekday() + 1) % 7)

    for section in soup.find_all("section"):
        h2 = section.find("h2")
        if not h2 or not re.fullmatch(r"Series \d+", h2.get_text(strip=True)):
            continue
        series = int(h2.get_text(strip=True).split()[-1])
        table = section.find("table")
        if table is None:
            continue
        cells = table.find_all("td")
        for idx, td in enumerate(cells):
            date = first_sunday + dt.timedelta(days=idx)
            author_a = None
            article_a = None
            for a in td.find_all("a", href=True):
                href = a["href"]
                text = a.get_text(strip=True)
                if re.fullmatch(r"/[^/]+", href) and text.startswith("@"):
                    author_a = (href.lstrip("/"), text)
                elif href.startswith("http") or "/items/" in href:
                    article_a = (href, text)
            if author_a is None and article_a is None:
                continue
            if article_a is None:
                # Registered but no article linked yet: the planned title
                # sits as plain text in the title div.
                div = td.find("div", class_="style-mpez5z")
                if div and div.get_text(strip=True):
                    article_a = (None, div.get_text(strip=True))
            entries.append(
                {
                    "date": date.isoformat(),
                    "series": series,
                    "author": author_a[0] if author_a else None,
                    "title": article_a[1] if article_a else None,
                    "url": article_a[0] if article_a else None,
                }
            )
    # Nested <section> wrappers make the same table reachable twice;
    # drop exact duplicates.
    seen: set[tuple] = set()
    unique: list[dict] = []
    for e in entries:
        key = (e["date"], e["series"], e["author"], e["title"], e["url"])
        if key not in seen:
            seen.add(key)
            unique.append(e)
    unique.sort(key=lambda e: (e["date"], e["series"]))
    return unique


def write_outputs(entry: dict, entries: list[dict] | None, status: str) -> None:
    d = calendar_dir(entry)
    d.mkdir(parents=True, exist_ok=True)
    meta = {
        "name": entry["name"],
        "slug": entry["slug"],
        "year": entry["year"],
        "group": entry["group"],
        "platform": entry["platform"],
        "calendar_url": entry["url"],
        "extraction": status,
        "entries": entries or [],
    }
    (d / "calendar.json").write_text(
        json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    lines = [
        f"# {entry['name']} — Advent Calendar {entry['year'] or ''}".rstrip(),
        "",
        f"Calendar: {entry['url']}",
        f"Extraction: {status} · {len(entries or [])} entries",
        "",
        "| Date | Series | Author | Title |",
        "| --- | --- | --- | --- |",
    ]
    for e in entries or []:
        title = e["title"] or ""
        if e["url"]:
            title = f"[{title}]({e['url']})"
        author = f"@{e['author']}" if e["author"] else ""
        lines.append(f"| {e['date']} | {e['series']} | {author} | {title} |")
    (d / "articles.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--only", nargs="*", default=None,
                    help="subset as slug/year, e.g. botter/2025")
    ap.add_argument("--offline", type=Path, default=None,
                    help="parse a saved HTML file instead of fetching")
    ap.add_argument("--slug", default=None, help="slug for --offline")
    ap.add_argument("--year", type=int, default=None, help="year for --offline")
    ap.add_argument("--timeout", type=float, default=240.0)
    args = ap.parse_args()

    registry = json.loads(REGISTRY.read_text(encoding="utf-8"))["calendars"]

    if args.offline:
        if not (args.slug and args.year):
            ap.error("--offline needs --slug and --year")
        entry = next(
            (c for c in registry if c["slug"] == args.slug and c["year"] == args.year),
            {"slug": args.slug, "year": args.year, "name": args.slug,
             "group": "", "platform": "qiita",
             "url": f"https://qiita.com/advent-calendar/{args.year}/{args.slug}"},
        )
        entries = parse_qiita_calendar(args.offline.read_text(encoding="utf-8"), args.year)
        write_outputs(entry, entries, "ok (offline)")
        print(f"{args.slug}/{args.year}: {len(entries)} entries (offline)")
        return 0

    targets = registry
    if args.only:
        wanted = set(args.only)
        targets = [c for c in registry if f"{c['slug']}/{c['year']}" in wanted]

    failures = 0
    with httpx.Client(
        follow_redirects=True,
        timeout=httpx.Timeout(args.timeout, connect=30.0),
        headers={"User-Agent": USER_AGENT},
    ) as client:
        for entry in targets:
            label = f"{entry['slug']}/{entry['year']}"
            if entry["platform"] != "qiita":
                write_outputs(entry, None, "unsupported")
                print(f"{label}: skipped (platform {entry['platform']})")
                continue
            try:
                r = client.get(entry["url"])
                r.raise_for_status()
            except Exception as exc:  # noqa: BLE001 - report and continue
                failures += 1
                print(f"{label}: FETCH FAILED: {exc}", file=sys.stderr)
                continue
            entries = parse_qiita_calendar(r.text, int(entry["year"]))
            status = "ok" if entries else "fetched, 0 entries parsed (layout may differ)"
            write_outputs(entry, entries, status)
            print(f"{label}: {len(entries)} entries")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
