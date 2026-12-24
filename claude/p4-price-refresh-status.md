# P4 price-refresh status

GATE WATCH: 10-year near or above 5.00% (booked 5.02 PROVISIONAL for 2026-12-23; TE Dec-23 wrap "around 5.03", MND intraday 5.024, TE stats Dec-24 5.021 — no explicit official close found; correct next run)

- Run time (UTC): 2026-12-24 00:33 – 02:25 (00:30 UTC job)
- Trading date recorded: 2026-12-23 (Wednesday)
- Status: **PUSHED** — commit `7f5da88` (f3dd9e0..7f5da88, no force; remote HEAD verified via ls-remote)
- Prices changed: **65 of 65** (all tickers booked, pxd 2026-12-23)
- Unresolved tickers: **none** (stocks). **QQQ could NOT be read** for 12-23 — every source served stale stored copies (Schwab ETF page, foxbusiness, financialcontent ×3, google, stockanalysis quote+history); BENCH qqqLast left at 669.19 / 2026-12-22 per job rule. SPY booked 734.44 (Schwab ETF "As of close 12/23/2026", prev 728.70 ties); spyHigh unchanged 779.09.
- Movers >6%: ANT +10.92% to 152.91 — second-sourced and allowed (`--allow ANT`): mlq.ai dated wrap (pub Dec 23 22:42 ET, "closes up 10.9% at $152.91", prev 137.85 ties board) + fool.com "Stock Market Today, Dec. 23" ("closed at $152.91, up 10.92%"); tokenpost printed 152.89 (minor variance, outvoted). ANT facts-only: price/mcapB/pxd updated, no view/grade written.
- Sanity gate: **PASS** (exit 0). Largest moves after ANT: COHR +5.27, BE +5.07, NVDA +4.36, CRDO +3.94. hi52 extended: ANET 231.83, V 440.76, PANW 496.60, FTNT 199.41.
- Source situation (same failure mode as 12-22, worse): stockanalysis.com quote pages served stored intraday copies and history pages served Dec 18–22 copies for nearly all names (exception: NVDA history, post-close capture — booked 140.81 from it with prev-close tie). ANT's stockanalysis history 12-23 row was a PARTIAL-SESSION capture (13:41 ET, "close" 151.73) and was NOT used. Schwab research pages were fresh for ~13 names (GOOGL META AMZN AMD MSFT LRCX KLAC ANET PLTR DDOG TSLA CDNS TSEM), stocktitan dated-close lines for ~25, **thestreet pro "At close Dec 23 4:00 PM ET" for 21** (the workhorse this run), foxbusiness Closed-Market for TER/CRWD/LITE, financialcontent Official Closing Price for SE (76.22; fox's 3:59 PM 76.24 rejected — prev did not tie). FN: thestreet 354.17 (prev 350.93 ties exactly) chosen over fox 354.10 (fox prev 350.78 did not tie). SNDK: thestreet-implied prev 86.35 vs board 86.34 = 1-cent display rounding, booked 87.32.
- HISTORY: 12-23 row appended (n 36, mv 766,463.93, unreal +3,352.64, net +9,616.52); 12-22 row sha marked f1cf8e1.
- risk_series: spy 2026-12-23 = 734.44; ust10 2026-12-23 = 5.02 **PROVISIONAL** (see GATE WATCH line).
- Live page: **could not verify render this session** — sakulratpradit.github.io is not on this sandbox's network allowlist (HTTP 403 via proxy) and WebFetch provenance could not be satisfied by search. Substitute check: pushed index.html rendered locally in Chromium with **ZERO PAGE ERRORS**, new ASOF visible, NVDA 140.81, HISTORY 12-23 row present. (The only blocked request was an external TradingView widget host.)
- Not a month-end / year-end run: BENCH month-ends, dividend factors, yr o/c untouched (gen_dashboard rolls yr c/cd itself).
- Index context (fool.com Dec-23 wrap): S&P 500 7,378 +0.82%; Nasdaq Composite 25,029 +1.14%.
- Blockers verbatim: "sakulratpradit.github.io:443 — connect_rejected, HTTP 403 (this session's network settings don't allow this host)".
