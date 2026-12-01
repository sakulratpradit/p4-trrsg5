# P4 price refresh — status

- **Run time (UTC):** 2026-12-01 00:32 → ~02:50 UTC (the 00:30 UTC Tue-Sat job)
- **Trading date recorded:** 2026-11-30 (Monday, full session)
- **Result:** PUSHED
- **Commit:** dfac00a (01d13cc..dfac00a, main, no force; clean fast-forward push on first try)
- **Prices changed:** 63 of 63 stocks + SPY 732.92 (+0.63%) and QQQ 658.15 (+1.10%), BENCH dates set to 2026-11-30; spyHigh unchanged at 779.09 (drawdown −5.9%, above the −15% crash-reserve trigger)
- **Unresolved tickers:** none
- **Sanity gate:** first run BLOCKED on 13 movers >6% (expected); each was already confirmed by a second independent source, re-run with per-ticker --allow → PASS. ALAB (+6.00%) passed the gate but was double-sourced anyway. Playwright render check: 922 rows, ZERO PAGE ERRORS.
- **Movers >6% (all 2-sourced):** BE +18.03 (192.42; after-hours +8% more), NET +11.78 (331.75), STX +10.58 (563.59), PANW +10.14 (403.96), CRWD +8.54 (235.24), COHR +8.42, CIEN +7.73, GOOGL +7.35 (295.16), LITE +7.02, MU +6.73 (690.46), RKLB +6.66, TER +6.12, FN +6.01
- **HISTORY row appended:** d=2026-11-30, n=36, mv=737,314.87, cost=763,111.29, unreal=−25,796.42 (−3.38%), real=6,263.88, net=−19,532.54, cash=1,267.41
- **risk_series:** spy[2026-11-30]=732.92 appended. **ust10 SKIPPED for 2026-11-30** — no clean dated close: YCharts and MND table still ended at Nov 27 (4.94); TradingEconomics gave only "around 4.95%" for Monday; MND's undated live header read 4.978. Fill on a later run if a dated value appears.
- **Sources / staleness:** stockanalysis.com stale site-wide AGAIN (quote + history frozen at Nov 27, third run in a row); Google Finance caches weeks old per ticker; StockTitan and Fox Business caches mixed (some Nov 27, some fresh). Workhorse this run: pro.thestreet.com "At close Nov 30, 4:00 PM ET" quote pages (~48 tickers), StockTitan dated closes (9 + SPY), fool.com post-close wrap quote bar (mega-caps), Fox Business 4:00 PM prints (GOOGL, QQQ), fool.com quote-page price stats as the to-the-cent second source (MU, TER, CRWD, BE, NET). Every booked price chain-validated against the Nov 27 board (prev close must tie).
- **Disagreements noted (not errors):** PANW 247wallst 4:10pm card 404.33 vs TheStreet/fool close 403.96 → 403.96 booked; STX 247wallst 563.58 vs TheStreet 563.59 → 563.59 booked; NET intraday captures 324.82/329.63 superseded by two matching closes at 331.75. CRWD's true Nov 27 close was 217.20 (two sources) vs the board's 216.73 (a 12:58pm half-day print) — today's 235.24 supersedes it; the gate % was measured against 216.73.
- **Blockers:** none fatal. Live-page fetch of https://sakulratpradit.github.io/p4-trrsg5/ was refused by the sandbox fetch allowlist (could not be surfaced via search), so the render check was done locally with check_dashboard.js on the exact pushed index.html instead.
- **Heads-up for the main session:** MRVL closed 144.93 (+3.12%, two sources tie; a wrap article's "~+7%" was intraday) and **reports earnings Mon Dec 1 US time** — expect a gap on the next run.
