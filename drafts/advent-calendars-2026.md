# Advent Calendars — finance / algorithmic trading / financial IT

Survey checked 2026-12-02 (JST). Purpose: reading/reference map, not participation.
Coverage: calendars verified through web search on Qiita (main platform), plus
Adventar and company blogs where noted. This is a search-based survey, not
Qiita's official exhaustive list; small org calendars may be missed.

## A. Trading / quant community calendars

### A1. botter (slug: `botter`) — the long-running bot-trading lineage
- 2017: predecessor community calendar "暗号通貨" (Qiita) already carried
  systematic-trading posts (e.g. Dec 3, "ビットコインのシステムトレードを
  4ヶ月やって得た気づき"; Dec 17, bitFlyer API FX bot).
  https://qiita.com/advent-calendar/2017/cryptocurrencies
- 2019 / 2020: "Botter Advent Calendar" editions listed by Perp Screener's
  link collection (platform not re-verified).
- 2021–2025: "仮想通貨botter" on Qiita, same slug.
  - 2025: 43 participants, 144 followers. Crypto-bot topics in general;
    2025 entries already spill into stocks ("お前も日本株botterに転生してみないか").
  - https://qiita.com/advent-calendar/2021/botter
  - https://qiita.com/advent-calendar/2022/botter
  - https://qiita.com/advent-calendar/2023/botter
  - https://qiita.com/advent-calendar/2024/botter
  - https://qiita.com/advent-calendar/2025/botter
- 2026: renamed "botter／AI投資" — bot trading on any asset class, plus
  AI-for-investing without a bot. 30 participants, 82 followers at check time.
  Day 1 (@blog_UKI) was published on note as a survey of botter AI-agent use.
  https://qiita.com/advent-calendar/2026/botter

### A2. マケデコ / Market API (J-Quants community)
- 2022: "マケデコ&J-Quants Advent Calendar", slug `market-jquants`.
  https://qiita.com/advent-calendar/2022/market-jquants
- 2023–2026: slug `market-api`. Scope: FX / JP stocks / US stocks / crypto
  strategies, dead-edge post-mortems, trading techniques, J-Quants API projects.
  - 2024: 19 participants. Entries incl. Realized Volatility theory+impl,
    ML overfitting countermeasures for financial time series.
  - 2025: entries incl. stochastic-vol correlation modelling, J-Quants API V2
    release post by the J-Quants team, "LLM×トレーディング".
  - 2026: Series 1 full; Series 2 running in parallel.
  - https://qiita.com/advent-calendar/2023/market-api
  - https://qiita.com/advent-calendar/2024/market-api
  - https://qiita.com/advent-calendar/2025/market-api
  - https://qiita.com/advent-calendar/2026/market-api

### A3. Numerai (Adventar)
- "Numerai Advent Calendar" on Adventar (calendar id 7631, cited in a botter
  link collection; year not confirmed from the sources checked). Quant /
  data-science competition for stock-market prediction — adjacent to A1/A2.
  https://adventar.org/calendars/7631

## B. Financial IT / fintech calendars

### B1. Payments theme by PAY (PAY.JP) — sponsor "present" calendars, Qiita
- 2024: "決済を実装した体験談や決済サービス（クレカ、QRコード、何でもOK！）"
  https://qiita.com/advent-calendar/2024/payjp-02
- 2025: two calendars —
  "オンライン決済サービスPAY.JPを使ってみた情報をシェアしよう！" (payjp-01) and
  "決済を実装した体験談や決済関連（クレカ、QRコード、何でもOK！）" (payjp-02).
  https://qiita.com/advent-calendar/2025/payjp-01
  https://qiita.com/advent-calendar/2025/payjp-02

### B2. NRI (Nomura Research Institute) — the incumbent financial-IT presence
NRI's own calendar index (on its 2025 page) lists:
- NRI OpenStandia: 2022, 2023, 2024 (2024 also had an IAM edition and a
  midPoint edition) — OSS / identity-management arm, not finance-specific.
- NRI xPalette: 2025, 2026 — general NRI engineering; the 2026 Series 2
  opener is explicitly financial ("金融系 EKS エンジニアが、ECS ならどうやる？").
  https://qiita.com/advent-calendar/2025/nri-xpalette
  https://qiita.com/advent-calendar/2026/nri-xpalette

### B3. Other fintech / financial org calendars (Qiita)
- 株式会社ペイメントフォー (payments, ex-?) — 2026 org calendar.
  https://qiita.com/advent-calendar/2026/paymentfor
- コインチェック (Coincheck, crypto exchange) — 2026 org calendar,
  employees only.
  https://qiita.com/advent-calendar/2026/coincheck
- bitFlyer (crypto exchange) — 2022 org calendar (confirmed via bitFlyer's
  own announcement quoting the calendar URL).
  https://qiita.com/advent-calendar/2022/bitflyer
- Money Forward Engineering — 2022 org calendar (slug `moneyforward`).
  https://qiita.com/advent-calendar/2022/moneyforward
- Merpay — 2019 org calendar on Qiita.
  https://qiita.com/advent-calendar/2019/merpay

### B4. Fintech calendars on company blogs (off-Qiita)
- Merpay & Mercoin Advent Calendar 2024 / 2025 — Mercari engineering blog;
  2025 includes a Payment Platform year-in-review (Dec 19).
  https://engineering.mercari.com/blog/entry/20251126-merpay-mercoin-advent-calendar-2025/
- Kyash Advent Calendar 2025 — Kyash Product Blog, an annual series;
  the Day-25 post discusses stablecoins and settlement finality.
  https://blog.kyash.co/entry/2025/12/25/234707
- 株式会社スマートバンク Advent Calendar 2024 — SmartBank blog (B/43,
  household-finance app).
  https://blog.smartbank.co.jp/entry/sb_advent_calendar_2024_day20

### B5. Adjacent tech theme
- Blockchain — Qiita 2026: tokenized stocks, RWA, stablecoins named as
  2026 topics; blockchain tech in general, not trading.
  https://qiita.com/advent-calendar/2026/blockchain

## C. Findings / gaps
- The trading side is concentrated in exactly two durable communities —
  botter (2017→2026, crypto-born, now asset-agnostic + AI) and マケデコ
  (2022→2026, J-Quants / Market API centred). No other quant/strategy
  community calendar surfaced.
- Financial IT is concentrated in payments / crypto / fintech startups
  plus NRI as the SIer. Searches for megabanks and major securities /
  insurance groups (MUFG, SMBC, Mizuho, Nomura, Daiwa, SBI, Rakuten
  Securities, major insurers) found no Qiita Advent Calendar under their
  names as of this check — incumbent banks/securities appear largely
  absent from Qiita's calendar scene (search-based finding, not proof
  of non-existence).
