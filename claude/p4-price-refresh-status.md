# P4 price refresh — status

**GATE WATCH: 10-year near or above 5.00%** (Dec 22 close booked 5.02 by the 00:30 run; babypips Dec-22 recap "closed flat at 5.02%", tradingeconomics ~5.03 — two sources within 0.03, NOT provisional)

## Latest run: 03:30 UTC backup check — NO ACTION NEEDED

- **Run time (UTC):** 2026-12-23 03:32 → 03:35 (03:30 UTC backup job)
- **Trading date recorded:** 2026-12-22 (Tuesday) — already fully booked by the 00:30 run
- **First check result:** all 65 of 65 tickers carry pxd = 2026-12-22, the most recent completed US trading day; BENCH spyLastD/qqqLastD = 2026-12-22; HISTORY row for 2026-12-22 present; risk series appended. Earlier run succeeded → stopped per job rule, nothing touched.
- **Status:** NOT PUSHED (no data changes this run; status doc only)
- **Commit hash (data):** `f1cf8e1` (pushed by the 00:30 run)
- **Prices changed this run:** 0 (65/65 already current)
- **Unresolved tickers:** none
- **Blockers:** none

## 00:30 UTC run (the one that did the work) — COMPLETE

- **Run time (UTC):** 2026-12-23 00:33 → ~01:40
- **Status:** PUSHED — commit `f1cf8e1` (92df80d..f1cf8e1, fast-forward, no force, no rejection)
- **Prices changed:** 65 of 65 (every ticker resolved; none left stale, none unresolved)
- **Benchmarks:** SPY 728.70 (-0.38%) — financialcontent/chroniclejournal "Official Closing Price 4:10 PM EST, 12/22/2026", prev 731.48 ties board; 4 intraday affiliate prints consistent. QQQ 669.19 (-1.30%) — Schwab ETF page "As of close 12/22/2026", prev 677.99 ties; **QQQ single-source**. spyHigh unchanged (779.09). Not a month-end run — BENCH month-ends/dividend factors untouched.
- **Risk series:** spy[2026-12-22]=728.70, ust10[2026-12-22]=5.02 appended.
- **HISTORY row appended:** 2026-12-22, n=36, mv 757,812.02, unreal -5,299.27 (-0.69%), net +964.61. Portfolio gave back ~17.1k on the day (semi/EDA selloff: chip-export-curb news + an NVDA downgrade ended a four-day rally).
- **Largest moves:** CDNS -13.86% (277.71), COHR -12.62%, SNPS -10.68%, TSEM -8.57%, TER -8.35%, LITE -8.12%, RKLB -7.98%. Best: V +1.39% (438.72).
- **Sanity gate:** PASS with --allow for 15 verified movers (CDNS COHR SNPS TSEM TER LITE RKLB MRVL MPWR CRDO CIEN ALAB ANT VRT FN) — every one confirmed by a second independent source agreeing exactly on the dollar close (stocktitan/fool/Schwab/fox/financialcontent combinations; details in ASOF). SNDK -6.00% sat exactly at the threshold and did not trip. Threshold never raised.
- **ANT (facts-only):** 137.85 -7.17%, from financialcontent's official OHLC row (O 143.51 / H 146.50 / L 135.12 / C 137.85, vol 168.7M; prev 148.50 ties board); move corroborated by massive.com (-8.22% intraday) and upstox (-7.23%, print 137.60 — their feed, not used). Price/mcap/pxd only; no grade, no view.
- **Quote vs history disagreements:** stockanalysis.com quote AND history pages were stale all session (Dec 18 copies) — the primary was unusable, so nothing to arbitrate there; all closes came from dated live post-close sources with the prev-close tie as the day-anchor test (same method as the two prior runs). One source conflict: GE — fool 347.91 (prev 349.22 ties board) vs fox 347.82 (prev 349.30 did not tie) → took fool. SE — fool 76.13 (prev 75.74 ties) over fox 76.17 (prev 75.77 off by 3¢) → took fool. Fox pre-market caches' "Close" column reconciled exactly to the board's Dec-21 closes on TER/STX/KTOS/RKLB/PANW/FTNT/NFLX (prev+chg), corroborating the prior run's bookings.
- **Single-source bookings (each with exact prev-close tie, all <2% moves):** MSFT 458.91, ARM 187.13, V 438.72, NFLX 63.20, APP 497.60, NET 388.59, ETN 329.44, BE 207.01, SE 76.13, SPCX 150.35, STRL 295.22, and QQQ 669.19.
- **hi52 extended:** FTNT 195.13 → 196.73. No lo52 changes.
- **Stale/broken sources this session:** stockanalysis.com (quote+history, Dec 18 copies; the www. variant served ONE live page — PANW), Google-indexed finance pages unused, benzinga (live only for TSM/SPY-intraday), marketscreener (all caches days old), ycharts (client_error), marketchameleon (client_error), tradingeconomics (live for the 10Y page and a dated FTNT article), fox pre-market caches unusable for the new day.
- **Live page:** could not fetch https://sakulratpradit.github.io/p4-trrsg5/ from this sandbox (URL provenance gate; no approver in a scheduled run). Verified instead by rendering the pushed index.html in headless Chromium: page loads, "Prices verified Dec 22: 65 of 65" banner, NVDA 134.93 and SPY 728.70 visible, zero page errors (one blocked external tradingview resource is the sandbox proxy, not the page).
- **Blockers:** none.
