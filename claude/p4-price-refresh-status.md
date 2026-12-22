# P4 price-refresh status

GATE WATCH: 10-year near or above 5.00% — risk_series ust10 2026-12-21 = 5.02% (booked by the 00:30 run from two agreeing dated post-close sources; this run verified the row is present and left it untouched).

- Run time (UTC): 2026-12-22 03:32 → ~05:25 (the 03:30 scheduled run)
- Trading date recorded: 2026-12-21 (Monday)
- Result: **PUSHED** — commit `58d41d8` (prices) on origin/main, confirmed via ls-remote; this status doc follows in its own commit
- Prices changed: **53 of 65** — completes the day: all 65 tickers now carry pxd 2026-12-21 (the 00:30 run had booked 12)
- Largest move: VST +6.46% (148.90 — Amazon 20-yr nuclear PPA; stocktitan "closed at $148.90 on December 21, 2026" + gurufocus 16:12 ET post-close piece "rose 6.5% to $148.90" agree to the cent; --allow VST). Second-largest: NET +6.18% (398.00, new 52-wk high, hi52 extended; fool "Last close USD 398.00 dated 2026-12-21" + gurufocus 16:05 ET "rose 6.2% to $398.00" agree to the cent; --allow NET). Sanity gate: PASS (exit 0).
- SPY/QQQ: **BOOKED** 2026-12-21 — SPY 731.48 (Schwab ETF page "As of close 12/21/2026" + matches the 00:30 run's unusualwhales reading), QQQ 677.99 (Schwab performance page "As of close 12/21/2026" + fool live quote agree). risk_series spy 2026-12-21 = 731.48 appended. spyHigh unchanged (779.09 > 731.48). Not a month-end run: no month-end or dividend-factor writes.
- HISTORY: the existing 2026-12-21 row was RE-MARKED IN PLACE per the 00:30 run's instruction (no duplicate date): n=36, mv 774,956.99, unreal 11,845.70 (+1.55%), net 18,109.58, cash 1,267.41.
- hi52 extended: ANET 230.67, PANW 493.26, FTNT 195.13, NET 398.00. No lo52 changes.

## Where the prices came from (stockanalysis down again all session)
stockanalysis.com and Google Finance served only stale stored copies the whole session (stockanalysis newest capture Dec 19; Google Finance Sep/Oct). All 53 closes came from dated, live-fetched post-close sources, and EVERY one ties to the board's own 18-Dec close through the source's stated day change (dollar-change arithmetic reconciles to the cent):
- stocktitan.net /company/ and /overview/ pages — explicit "closed at $X on December 21, 2026" + day change (24 names: MRVL CDNS SNPS MPWR LRCX KLAC MU ANET APH LITE COHR CRDO FSLR CGNX RKLB KTOS AVAV DDOG ORCL HOOD FTNT VRT PWR BE CEG VST SE CAT STRL ASML — ASML via /company/ASML).
- fool.com quote pages — "Last close USD X, dated 2026-12-21" (TER GLW PLTR V CRWD PANW TSM LHX ISRG NET BWXT ETN GE CIEN).
- marketscreener live pages with "Market Closed ... 21/12/2026" stamps and an 18-Dec row matching the board (AVGO 399.79, AMAT 317.75 via uk /quotes/ subpage, NFLX 63.07 via ae mirror with 18-Dec row 61.53).
- Schwab research page "As of 4:00pm ET, 12/21/2026" — ARM 197.20 (single source, +1.0%, small move).
- STX 611.68, FN 375.00, APP 496.16, TSEM 146.41: fool live quote pages whose dated "Last close" still showed the board's exact 18-Dec value while the current price carried a Today change reconciling to it exactly (e.g. STX 613.57 − 1.89 = 611.68, within the shown day range). Single-source but internally dated and consistent; flag for routine confirmation when stockanalysis returns.

## Disagreements and oddities
- AVGO percent conflict from the 00:30 run RESOLVED: AVGO traded ex-dividend Mon 21 Dec — adjusted prev close 390.33 (Schwab, marketscreener chart) vs raw 391.05 (board, quotes tables). Dollar close 399.79 agreed by marketscreener (Market Closed 21/12 stamp) and thecompanychronicle; booked 399.79 (+2.24% vs board base).
- QQQ "flat vs NDX +0.26%" conflict RESOLVED the same way: QQQ went ex-dividend; fool live shows +0.19% off an adjusted 676.72 base, value 677.99 agreed by two sources.
- Note for duty D (December month-end run, Dec 31): SPY/QQQ December ex-dividend has now OCCURRED (on/around Mon 21 Dec); read the actual dividends from the stockanalysis dividend pages (or a dated fallback) and update spyAdj/qqqAdj BEFORE writing the 2026-12 month-ends.
- fool quote pages print "Previous Close" equal to the current price after hours — ignore that field; the dated "Last close" line and the Today change are the reliable parts.

## Unresolved tickers
None. All 65 at pxd 2026-12-21.

## Live-page verification
Could NOT be loaded from this sandbox: the proxy blocks sakulratpradit.github.io (HTTP 403) and WebFetch provenance could not be granted unattended. Done instead: origin/main confirmed at `58d41d8` via ls-remote, and the identical pushed build was opened locally in headless Chromium — title renders, ZERO PAGE ERRORS, and spot-checked values (AVGO 399.79, MU 800.00, NET 398.00, VST 148.90, SPY 731.48) are all present in the rendered page.

## Notes for the next run (Tue 22 Dec closes, runs Wed 00:30/03:30 UTC)
- Base is `58d41d8` + this doc's commit. Pull first.
- If stockanalysis is still serving stale stored copies, tonight's working path was: stocktitan /company/ or /overview/ pages (dated close line), fool /quote/ pages (dated "Last close"), marketscreener regional mirrors and /quotes/ subpages (per-URL cache lottery — uncached URL variants fetch live), Schwab wallst research/ETF pages ("As of close MM/DD/YYYY"). Google Finance, cboe, fidelity, saxo were dead ends (stale or JS-only).
- ANT facts-only respected: price/mcapB/pxd/ratio scaling only, no grades, no views.
