# P4 price refresh — status

GATE WATCH: 10-year near or above 5.00% (booked 5.03 for 2026-12-24; two dated sources).

- **Run time (UTC):** 2026-12-25, ~00:30 UTC window (completed ~02:3x UTC)
- **Trading date recorded:** 2026-12-24 (Christmas Eve half-day, 1:00 PM ET close; Dec 25 is a market holiday)
- **Result:** PUSHED
- **Commit:** 0e4c6e7 (price refresh; this status doc is a follow-up commit)
- **Prices changed:** 65 of 65 (all booked with pxd 2026-12-24; prior run had left all 65 at 2026-12-23)
- **Largest move:** TSEM -3.71% (133.07). No mover >= 6%; sanity gate PASS with no --allow needed.
- **Unresolved tickers:** none.

## Benchmarks / series
- SPY 740.23 booked 2026-12-24 (Schwab ETF "As of close 12/24/2026", prev 734.44 ties). spyHigh unchanged 779.09 (drawdown from high ~-5.0%; crash-reserve trigger is -15%).
- QQQ 680.84 booked 2026-12-24 (Schwab ETF "As of close 12/24/2026"). Its stated 12-23 prev close 677.26 chains from the board's 12-22 value 669.19 times the Nasdaq's ~+1.2% Dec-23 move, which also closes the sanity gap left by the unreadable 12-23 QQQ. qqqLastD jumps 12-22 -> 12-24 by design; month-end series untouched (not a month-end run).
- risk_series.json: spy 2026-12-24 = 740.23; ust10 2026-12-24 = 5.03 (mortgagenewsdaily rate bar 5.029 stamped 12/24, crawled ~2:07 PM ET just after the 2:00 PM early bond close + kalkine post-close wrap "5.02-5.03, within 1bp of Wednesday's 5.03 close" — two dated sources within 0.03).
- 12-23 ust10 PROVISIONAL 5.02: NOT corrected. MND's implied prior (5.029 - 0.014 = 5.015) supports 5.02; kalkine states Wednesday's close as 5.03. Sources split by 1bp, so the stored value stands; flag considered resolved at 5.02 unless a definitive close appears.

## Source notes (what was stale / disagreed)
- stockanalysis.com quote/history pages, google finance (both cache forms), financialcontent, thestreet pro quote pages, jp.benzinga: all served pre-close stored copies — unusable for 12-24.
- Fresh after the close: Schwab research summary/Chart.asp pages ("As of (close) 1:00pm ET 12/24/2026"), stocktitan overview//company/ pages ("Regular close December 24, 2026"), benzinga www + kr quote pages ("At close: Dec 24"), foxbusiness ("Closed Market, Last Updated Dec 24 1:00 PM").
- Quote vs other-source DISAGREEMENTS and which was taken:
  - CIEN: took Schwab "As of close" 267.35 (prev 274.38 ties board exactly) over foxbusiness 12:59 PM print 267.39 whose prev 274.13 did NOT tie.
  - SNDK: booked 87.46 (fox dated Dec-24 1:00 PM print, prev 87.32 ties; stocktitan close 87.46 corroborates). Fox's change figure +0.15 implies 87.47 — 1-cent display rounding, noted.
  - ANT: first Schwab print was stamped 12:59 PM; confirmed with Schwab Chart.asp "As of close 12/24/2026" 157.05 (+2.71%, prev 152.91 ties). Facts-only per the ANT rule: price/mcapB/pxd/hi52 updated, no view, no grade.
- Every booked price came from a dated post-close tool call in this session, tied to the board's own 12-23 close via the source's stated previous close or day change.

## Board changes
- hi52 extended: ANT 155.07->157.05, ANET 231.83->234.54, V 440.76->447.41, PANW 496.60->500.95, FTNT 199.41->202.14. No lo52 changes.
- Price-linked ratios rewritten for all 65 (pe from eps, ps from new mcapB, fpe/peg/M3-pfcf scaled by price ratio).
- HISTORY 2026-12-24 row appended: n=36, mv 766,807.87, cost 763,111.29, unreal +3,696.58 (+0.48%), real 6,263.88, net +9,960.46, cash 1,267.41. 12-23 row sha marked 7f5da88.

## Verification
- sanity_check.py: PASS (exit 0), 65 changed, threshold untouched.
- check_dashboard.js (Playwright): 894 table rows rendered, ZERO PAGE ERRORS.
- Live page https://sakulratpradit.github.io/p4-trrsg5/ could NOT be opened from this sandbox (github.io host not allowed by the proxy; Pages-build API path also blocked). The pushed index.html is byte-identical to the locally verified build and the push to main was clean (723b40f -> 0e4c6e7), but eyes-on confirmation of the live URL is outstanding.

## Reminders for the next runs
- Wed 31 Dec 2026 is the LAST TRADING DAY OF THE YEAR: duties A (resolve every ticker), C (Dec month-ends for SPY/QQQ), D (December dividend factor BEFORE the month-end value), E (YEAR CLOSE checklist) all fire on that run.
- Mon 4 Jan 2027: duty B/F (write yr['2027']['o'] opens from history-table rows; HISTORY row makes the new year live).
