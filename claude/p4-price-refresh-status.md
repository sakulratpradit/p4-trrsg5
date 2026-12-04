# P4 price-refresh status

GATE WATCH: 10-year near or above 5.00% — ust10[2026-12-03] booked at 5.07; the 11 Nov valuation gate stays ON.

- **Run time (UTC):** 2026-12-04 ~00:32–01:40 (00:30 UTC scheduled run)
- **Trading date recorded:** 2026-12-03 (Thu)
- **Result:** PUSHED
- **Commit:** a9438813faa3dec85d4c1d09dc68e56e0ac87140 ("Daily price refresh 2026-12-03: 63 prices + SPY/QQQ + 10Y 5.07 (GATE WATCH)")
- **Prices changed:** 63 of 63, plus SPY 739.18 and QQQ 672.16 (both Schwab "as of close 12/03/2026", prev-close ties). BENCH spyHigh unchanged (779.09, 2026-10-06; drawdown −5.1%, above the −15% crash-reserve trigger). HISTORY row appended for 2026-12-03 (n=36, mv 759,305.51, unreal −3,805.78, net +2,458.10). risk_series: spy[2026-12-03]=739.18, ust10[2026-12-03]=5.07 (Longbridge/Reuters NY close 5.0744 +1.21bp + fool.com wrap "near 5.07%"; TradingEconomics 5.06 noted).
- **Largest move:** PANW +14.21% to 462.04 (NSA post-quantum encryption warning drove a cybersecurity surge; new high, hi52 419.91 → 462.04). Also CRWD +13.53% (Q3 beat), NET +13.23% (hi52 360.93 → 373.65), SNDK +12.27%, FTNT +11.32%, AMD +7.14%, MPWR +6.31% — all 7 over the 6% gate, each confirmed by a second independent source and passed with --allow. Mega-caps soft: META −2.90, MSFT −1.98, AMZN −1.41, AAPL −1.17.
- **Unresolved tickers:** none — all 63 booked.
- **Sanity gate:** PASS on the first run with the 7 allows above; nothing blocked. Playwright render check on the built page: 921 rows, ZERO PAGE ERRORS.

## Quote page vs other sources — disagreements and which was taken
- **META:** Fox 4:00 PM + fool wrap quote bar + fool FAQ all 627.51 vs fool quote-page header and ycharts 16:00 at 627.57 → **627.51 booked** (the wrap bar ties NVDA/AAPL/AMZN/MSFT/SPCX closes to the cent, so its META is a closing print).
- **PANW:** fool "Last close 2026-12-03" 462.04 vs GuruFocus 460.74 (intraday-ish) → **462.04 booked**. Note: four sources (fool, schwab, StockTitan, Fox) put the Dec-2 PANW close at 404.58 vs the board's 404.54 — yesterday's board value was 0.04 low; today's chain ties to 404.58.
- **NET:** fool + GuruFocus 373.65 vs ycharts 372.35 and 247wallst 4:11pm 373.72 → **373.65 booked** (two exact ties beat two scattered prints).
- **CIEN:** fool dated last close 293.40 vs Fox implied 293.15 → **293.40 booked**.
- **BE:** StockTitan dated close 227.18 vs Fox 3:59pm 227.32 → **227.18 booked** (same pattern as prior runs).
- **CRWD / SNDK / FTNT:** 247wallst 4:11pm card printed 271.85 / 100.57 / 164.72 vs two-source exact ties → **271.62 / 101.12 / 164.58 booked**.
- **FSLR:** single source (Fox 4:00 PM EDT stamp, chain ties, +0.92%) — booked; flagging since Fox's META print ran 0.06 off tonight.

## Sources stale or broken this run
- stockanalysis.com stale site-wide for the **5th consecutive run** (quote pages frozen at Nov 27, history ends Dec 1) — the job's primary source remains unusable; consider rewriting the source section of price_refresh.md around the per-ticker dated-source method.
- Google Finance caches weeks-to-months old on every ticker tried (ARM Oct 26, PANW Oct 23, NET Sep 25, SPY Oct 7). financialcontent per-host caches mostly Dec 1–2 (one 2025!). marketscreener fresh only for CRWD and QQQ-at-Dec-2; other tickers frozen Nov 11–Dec 1. Benzinga stale (Feb/Nov). qz.com failed outright. StockTitan caches split: fresh for NVDA/MRVL/AMD/SNDK/FTNT/BE/ARM-company-page, frozen at Dec 2 19:5x for META/PANW/MPWR/NET/CIEN. TheStreet lowercase URLs stale as usual (uppercase fresh). Schwab per-ticker: fresh for ANET and the two ETF pages, Dec 2 for PANW/CRWD/CIEN/NET.

## 10-year note for the interactive session
- Dec 3 booked 5.07 (two dated post-close sources within 0.03). **Dec 2's 5.08 PROVISIONAL left unchanged**: sources conflict on it — Longbridge's Dec-3 close/change implies Dec-2 was 5.0623 (~5.06) while TradingEconomics says "around 5.07" Wednesday, and the two swap the direction of the Dec-3 move. Not clean enough to overwrite; please resolve with a CBOE TNX or FRED print.

## Blockers / limitations
- Live-page render check at https://sakulratpradit.github.io/p4-trrsg5/ cannot be done from this sandbox (WebFetch provenance + proxy both block github.io, and the Pages-build API path is blocked by the proxy). Verified instead: remote main == pushed commit a943881 via ls-remote, and the identical built file renders locally with zero page errors.
- The FIRST CHECK threshold in price_refresh.md still says "80 or more tickers" against a 63-ticker board (noted last run too).
