# P4 price refresh — status

- **Run time (UTC):** 2026-12-11 00:32 → ~03:0x (00:30 slot; source hunt ran long — stockanalysis.com stale for the 11th consecutive run)
- **Trading date recorded:** 2026-12-10 (Thursday)
- **PUSHED:** YES — commit `3998506` ("Daily price refresh 2026-12-10: 63 prices + SPY/QQQ + 10Y"), remote main confirmed at 3998506 via ls-remote. No force, no retries needed.
- **Prices changed:** 63 of 63 (plus SPY 703.50, QQQ 632.60, 10Y 4.93)
- **Unresolved tickers:** none
- **Sanity gate:** PASS (exit 0) with `--allow` for 19 verified movers; no warnings.

## Session
Broad risk-off: Dow −3.13% (−1,587), S&P 500 7,046.57 −2.91%, Nasdaq −3.03% on sticky CPI, a hawkish Fed and AI-funding worries (vistapglobal Dec-10 21:48 UTC wrap + portfolio-terminal close page, figures tie). Portfolio mv 723,133.70 → 693,422.07 (−4.1% day). Largest move: **CIEN −11.61%** (264.25 → 233.57; FQ4 report Dec 10). Largest gainer: AVGO +1.99% (day after its Q4 beat).

## 6%-gate movers (19, each on two independent sources)
CIEN −11.61 (thestreet at-close + fool prev-close field 233.57 tie), AMAT −8.92 (uk marketscreener fresh quotes page + thestreet tie), SNDK −8.55 (StockTitan dated + thestreet tie), STRL −8.13 (thestreet + benzinga at-close tie), CRDO −7.92, VRT −7.88, CAT −7.77 (thestreet + StockTitan tie), TER −7.53 (thestreet + benzinga tie), LRCX −7.22, AMD −6.94, HOOD −6.93 (thestreet + fool field tie), GLW −6.88 (4:03 PM stamp as usual), BE −6.86 (thestreet + Fox 3:59 PM 180.29 placement), GEV −6.71, ALAB −6.60, BWXT −6.58 (thestreet + fool field tie), PWR −6.52, TSEM −6.40, STX −6.20.

## Disagreements / notes
- **CAT:** portfolio-terminal printed −3.65% vs two at-close ties at 530.20 (−7.77%) from thestreet + StockTitan — the −3.65% print was discarded as wrong.
- **vistapglobal body text** said GOOGL "closed at $283.82 after a 12.64% decline" — contradicts its own watchlist (271.98 −3.74%, which ties schwab's "As of close 12/10/2026"); body figure discarded.
- **VRT:** thestreet −7.87% vs StockTitan-implied −7.88% (same 170.46 close booked).
- No new 52-week highs or lows.

## Benchmarks / risk series
- SPY 703.50 −2.93% (thestreet "At close Dec 10, 4:00 PM ET", prev 724.75 ties). spyHigh unchanged 779.09; drawdown −9.7%, above the −15% crash-reserve trigger.
- QQQ 632.60 −3.23% (thestreet at-close, prev 653.69 ties).
- risk_series: spy[2026-12-10]=703.50; ust10[2026-12-10]=4.93 (vistapglobal 4.929 −0.008 + portfolio-terminal 4.929, agree exactly). Both sources under 4.95 — **no GATE WATCH line today**, first close clear of the watch band since 1 Dec.

## Sources (stale/broken)
- stockanalysis.com: still frozen at Dec 4 (11th stale run) — quote AND history.
- pro.thestreet.com lowercase pages and most marketscreener mirror/path combinations served stored copies days-to-weeks old; UPPERCASE thestreet pages and previously-unfetched marketscreener `/quotes/` URLs were fresh.
- Fidelity and moomoo quote pages are JS-only (no data via fetch). finviz "Key Facts" articles are year-old Zacks copy. heygotrade/journalarta Dec-11 dailies not yet published at run time.
- Workhorses this run: pro.thestreet.com uppercase (28 tickers + SPY/QQQ), StockTitan dated "closed at … on December 10, 2026" overview/company pages (~35), fresh marketscreener quotes pages (7), schwab (3), massive.com "At close" (2), fool/benzinga/Fox as second sources.

## Not done
- **Live-page render check could not be completed from this sandbox:** WebFetch to sakulratpradit.github.io required an interactive permission (nobody present to grant it), curl to github.io is blocked by the network allowlist, and the GitHub Pages API path is not permitted through the proxy. Verified instead that remote main is at `3998506` and the committed `index.html` carries the Dec-10 closes (NVDA 125.57, AAPL 341.43, CIEN 233.57, MPWR 1289.46 all present) — Pages serves from main, so the deploy should follow automatically; please glance at the live page when convenient.

## Month/year duties
Dec 10 is not a month-end or year-end session — duties A–F not triggered. Next: December month-end + Q4 dividend factor on the 31 Dec run (also YEAR CLOSE 2026).
