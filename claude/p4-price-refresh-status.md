# P4 price-refresh status

- **Run time (UTC):** 2026-12-03 ~00:33–01:10 (00:30 UTC scheduled run)
- **Trading date recorded:** 2026-12-02 (Tue)
- **Result:** PUSHED
- **Commit:** b240f4715ae0895bb32b12d3bb49ecf0c8a39a30 (`Daily price refresh 2026-12-02: 63 prices + SPY/QQQ`)
- **Prices changed:** 63 of 63 stocks + SPY 738.86 (-0.03%) + QQQ 666.26 (-0.56%)
- **Unresolved tickers:** none
- **Sanity gate:** PASS (`--allow ALAB`, the only >6% mover, confirmed by TheStreet at-close + marketscreener Market Closed stamp, -8.30%)
- **Largest move:** ALAB -8.30% (226.33 → 207.54); next STRL +4.87%, TSEM -4.74%, PWR +4.19%, AMAT -4.15%
- **HISTORY row appended:** 2026-12-02, mv 750,724.37, cost 763,111.29, unreal -12,386.92 (-1.62%), cash 1,267.41
- **52-week range:** V new hi52 433.11 (was 429.56)
- **risk_series:** spy[2026-12-02]=738.86 appended; **ust10 SKIPPED** again — no clean dated Dec-2 close (ycharts latest Nov 30 at 4.93; mortgagenewsdaily live header 5.0551 undated; Dec 1 also missing, gap carried — monthly risk run copes)

## Sources & disagreements
- stockanalysis.com stale site-wide for the 4th consecutive run (quote pages frozen at Nov 27, 1:00 PM EST).
- Primary: pro.thestreet.com UPPERCASE quote URLs, "At close Dec 2, 4:00 PM ET" (~50 names, each chain-validated: price minus day change equals the Dec-1 board close). Lowercase TheStreet caches are stale weeks back (nvda Oct 26, panw Oct 26, crwd Oct 23, net undated).
- StockTitan dated Dec-2 closes: NVDA 151.72, GOOGL 291.63, AVGO 340.36, AMD 457.75, MRVL 153.92, FSLR 151.82, BE 225.79 (StockTitan is per-ticker fresh only where news flowed; most other names stale Dec 1 or older).
- marketscreener "Market Closed 2026-12-02": CRWD 239.25 (+2.70%, prev 232.97 ties), CIEN 291.34 (-1.61%, prev 296.11 ties), QQQ 666.26 (5-day table ties the board 25 Nov–1 Dec), ALAB -8.30% second source. Note: marketscreener freshness is per-subdomain — www fresh, uk/in frozen weeks back for CRWD.
- financialcontent "Official Closing Price 4:10 PM EST, Dec 2": NET 329.98 (-0.76%, prev 332.50 ties).
- fool.com panels anchored to the Dec-1 last close: ANET 198.88 (+1.62%), PANW 404.54 (+1.75%). Several other fool panels were mixed-vintage (change computed off Nov 30) and were discarded (CRWD, NET, CIEN, BE, STRL, ARM, ALAB).
- Disagreements carried: BE Fox Business 3:59 PM 225.63 vs StockTitan dated close 225.79 → **225.79 booked**; LRCX TheStreet change label -7.70 vs board-implied -8.03 → close **199.11 booked** (ycharts Dec 02 16:00 at 199.08 confirms placement); CRWD intraday captures 224.76 (9:50 AM Fox), 236.84 (3:24 PM financialcontent), 239.21 (3:59 PM indmoney) superseded by the marketscreener close 239.25.
- Fox Business was intraday-stale for FSLR (3:10 PM) and CIEN (12:15 PM) — not used.
- CRWD reported Q3 FY27 Dec 2 AMC (AH ~-1%, not booked). MRVL AH move not booked.

## Blockers / limitations
- Live-page render check could NOT be done from this sandbox: WebFetch provenance refused the direct GitHub Pages URL (not surfaced by search) and the shell proxy blocks github.io (curl exit 000) and the GitHub Pages API path. Remote main verified at b240f47 via git ls-remote instead; the Pages deploy itself is unverified this run.
