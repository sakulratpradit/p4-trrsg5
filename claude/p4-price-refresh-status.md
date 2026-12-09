# P4 price refresh — status

GATE WATCH: 10-year near or above 5.00% (Dec-8 close booked 5.01; Longbridge NY close 5.0096% +1.61bp, vistapglobal close table 5.00%, MND intraday header 4.986).

- **Run time (UTC):** 2026-12-09 ~00:35–01:00 (00:30 slot)
- **Trading date recorded:** 2026-12-08 (Tue)
- **Result:** PUSHED
- **Commit:** 3022d1f (ab5ce1d..3022d1f, fast-forward, no force)
- **Prices changed:** 63 of 63 (+ SPY 724.36 / QQQ 649.73, both 2026-12-08; spyHigh unchanged 779.09)
- **Unresolved tickers:** none
- **Sanity gate:** PASS with --allow APP --allow FTNT --allow DDOG (each ≥6% move confirmed on an independent second source):
  - APP +11.40% → 433.38 (TheStreet at-close Dec 8 4:00 PM ET; fool.com Dec-8 session panel +11.40%, prev-close field 433.38 ties to the cent, day range 386.50–436.30)
  - FTNT +9.60% → 184.56 (TheStreet; StockTitan fresh overview "$184.56 close" ties to the cent)
  - DDOG +8.15% → 188.88 (TheStreet; fool.com Dec-8 panel +8.14%, FAQ/prev-close field 188.88 ties — fool header printed 188.86, 188.88 booked from two ties; noted as the run's only source disagreement)
- **Primary source:** stockanalysis.com stale for the **9th consecutive run** (quote + history frozen at Dec 4). All 63 closes + SPY/QQQ from pro.thestreet.com "At close Dec 8, 4:00 PM ET" uppercase pages, every one chain-tied to the 7 Dec board to the cent (GLW/ORCL/NET stamped 4:03 PM as usual). Lowercase TheStreet caches stale (Oct 26); marketscreener caches stale (Dec 4–7).
- **risk_series:** spy[2026-12-08]=724.36; ust10[2026-12-08]=5.01 (two dated post-close sources, agree within 0.01).
- **HISTORY row appended:** 2026-12-08, n=36, mv=715,629.60, cost=763,111.29, unreal −47,481.69 (−6.22%), net −41,217.81, cash 1,267.41.
- **Not a month-end / year-end run:** duties C–F not applicable.
- **Blocker (verification only):** could not verify the live GitHub Pages render from this sandbox — the egress proxy refuses sakulratpradit.github.io (HTTP 403) and WebFetch requires search provenance the page doesn't have. Remote main confirmed at 3022d1f via ls-remote; Pages serves index.html from main, and the identical build passed gen_dashboard + sanity_check locally.
- **Watch:** Fed decision Wed Dec 9. SNPS reported Dec 8 AMC (regular close booked; AH not booked); AVGO reports Dec 9, CIEN Dec 10.
