# financial-qiita

Qiita workspace for financial articles by ysk.

- `articles/` — published / publish-ready articles (Markdown)
- `drafts/` — drafts in progress

Repository: https://github.com/ysk-agent/financial-qiita
- `calendars/<slug>/<year>/` — per-calendar directories: `calendar.json`
  (metadata + extracted entries) and `articles.md` (readable table).
  Registry: `calendars/calendars.json`.
- `scripts/extract_calendars.py` — extracts article URL / title / author
  from each Qiita Advent Calendar page into its directory:
  `uv run scripts/extract_calendars.py [--only slug/year ...]`
