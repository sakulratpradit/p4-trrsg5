# P4 price refresh — status

**Run time (UTC):** 2026-12-12, 00:30 job (started 00:32, finished ~01:40)
**Trading date recorded:** 2026-12-11 (Friday)
**Result:** PUSHED
**Commit:** 214e508 (4683b1e..214e508 on main)
**Prices changed:** 41 of 64, plus SPY 705.36 / QQQ 640.57 (BENCH) and 10Y 4.88 + SPY into risk_series.json
**Sanity gate:** PASS (exit 0) with --allow AVGO --allow TER --allow MU --allow COHR --allow NET — all five >6% movers confirmed against a second independent dated source before allowing.

## Largest move
AVGO +8.72% to 350.80 (Broadcom beat-and-raise; confirmed to the exact percent by Longbridge's post-close top-5 list, by fool.com's 4:43 PM ET wrap widget, and by thecompanychronicle's close article).

## >6% movers, all second-sourced
- AVGO 322.66 → 350.80 (+8.72%) — StockTitan close + Longbridge +8.72% exact
- TER 211.44 → 225.77 (+6.78%) — StockTitan close + gurufocus 23:13 UTC "rose 6.8% to $225.77"
- MU 709.77 → 756.75 (+6.62%) — StockTitan close + Longbridge +6.62% exact
- COHR 239.19 → 255.83 (+6.96%) — StockTitan close + gurufocus 22:56 UTC "rose 7.0% to $255.83"
- NET 330.87 → 309.43 (−6.48%) — StockTitan close + gurufocus 22:22 UTC + Longbridge −6.48% exact

## Quote page vs history table
Not applicable this run in the usual sense: the stockanalysis.com quote cache served a fresh post-close copy ONLY for NVDA (127.53, "At close: Dec 11, 2026, 4:00 PM EST", previous close 125.57 = board's verified Dec-10 close). Its /history/ cache was stale (latest row Dec 9) for validation, so the quote page was validated against the board's own verified Dec-10 close instead — same test, and it tied exactly. Every other stockanalysis quote copy was pre-close (some weeks old: MRVL Nov 27, LRCX Nov 20), so per the fallback rule closes came from:
- **StockTitan overview pages** (26 names) — explicit "closed at $X on December 11, 2026" with post-close "Last updated" stamps; each page's value chain-tied to the Dec-10 board.
- **gurufocus post-close pieces** (22:03–23:19 UTC, 8 names): AMD 420.28, AMAT 309.87, ASML 1313.11, VST 125.45, CEG 225.93, ALAB 187.07, NFLX 61.89, GE 346.19.
- **fool.com post-close wrap** (4:43 PM ET, quote widgets "as of 4:00 PM ET 12/11/26"): ANT 121.64, SPCX 144.76; also cross-ties AAPL/AMZN/META/MSFT/NVDA/RKLB/GOOGL to the cent. vistapglobal 22:09 UTC wrap ties ANT/SPCX/GOOGL too.

## Unresolved (23) — left unchanged at Dec-10 closes, pxd 2026-12-10 (staleness badges will show)
ARM, MRVL, CDNS, MPWR, LRCX, KLAC, STX, GLW, CRDO, FN, CGNX, PLTR, LHX, KTOS, AVAV, ISRG, ORCL, BWXT, ETN, BE, STRL, TSEM, CIEN.
Reason: every cached copy reachable for these (stockanalysis quote/history, StockTitan overview, Google Finance, marketscreener) predated Friday's close, and the only Dec-11 figures found were intraday "last traded" prints (marketbeat/lincolnian-family instant alerts, fool widgets stamped 2:31 PM ET), which this job must not book as closes. One source (blockchain.news) printed an AMD "close" of 398.43 −7.16% that contradicted two verified sources — discarded; one (thecerbatgem CRDO) carried vendor data that didn't tie to the board at all — discarded. The 03:30 UTC run should mop these up as overnight crawls refresh.

## Benchmarks and series
- BENCH spyLast 705.36 / spyLastD 2026-12-11; qqqLast 640.57 / qqqLastD 2026-12-11. spyHigh unchanged (779.09, 2026-10-06). Not a month-end run, so no BENCH month-end or dividend-factor duty.
- **SPY caveat:** marketalleys 21:15 UTC closing tape prints 705.36 in its text and 705.29 in its own ticker bar; the stated text close was booked. QQQ 640.57 tied exactly by two sources (closing tape + lincolnian prev-close math).
- risk_series.json: spy[2026-12-11] = 705.36; ust10[2026-12-11] = 4.88 — two dated post-close sources agree within 0.03 (Longbridge "NY close Friday Dec 11" 4.8831%, −2.81bp; thecompanychronicle 4.88 vs 4.93 Thu, citing the Treasury par yield curve). Not provisional. No GATE WATCH: no source showed ≥4.95 for Dec 11.
- HISTORY row appended: d 2026-12-11, n 36, mv 705,717.93, cost 763,111.29, unreal −57,393.36 (−7.52%), real 6,263.88, net −51,129.48, cash 1,267.41. Previous (Dec-10) row's sha set to 3998506 per that run's status commit.
- CEG lo52 extended 228.63 → 225.93 (new 52-week closing low).

## Stale/broken sources this run
stockanalysis.com quote cache pre-close for 63 of 64 (NVDA only exception); its /history/ cache stale at Dec 9–10; Google Finance copies weeks old (Oct); marketscreener AMD stamped Dec 10; etftrends and mortgagedaily pages failed outright (client_error); marketalleys fetch worked only on the no-www URL; two provenance walls hit early (stockanalysis ANT/ARM) before switching to search-then-fetch for every URL.

## Live page
Push verified (4683b1e..214e508). Direct fetch of https://sakulratpradit.github.io/p4-trrsg5/ is still blocked in this sandbox (provenance wall, no one present to approve), same as the Dec-11 run. Local Playwright render check on the exact built page: 935 table rows, ZERO PAGE ERRORS.
