# P4 price refresh — status

**Run:** 2026-12-15 ~03:35–04:55 UTC (03:30 UTC mop-up slot, Tue)
**Trading date recorded:** 2026-12-14 (Mon)
**Result:** PUSHED — commit `b0eceb1` ("Daily price refresh 2026-12-14 (03:30 mop-up): 28 prices + SPY")
**Prices changed:** 28 of 28 unresolved names booked — the board is now 64/64 at the Mon 14 Dec close. SPY also resolved.

## What this run did
- The 00:30 run had booked 36/64 + QQQ + 10Y, leaving 28 names and SPY unresolved. This run resolved all of them.
- **SPY 697.43 -1.11%** booked (www.stockanalysis.com/etf/spy live fetch, "At close: Dec 14, 2026, 4:00 PM EST"; its printed prev 705.29 is the known Dec-11 vendor variant vs board 705.36). BENCH spyLast/spyLastD set; spyHigh unchanged at 779.09 (2026-10-06). SPY is -10.5% off its high — above the -15% crash-reserve trigger.
- Risk series: spy[2026-12-14] = 697.43 appended. ust10[2026-12-14] = 4.86 was already booked by the 00:30 run (under the 4.95 gate-watch line).
- HISTORY row 2026-12-14 refreshed in place: mv 697,146.29 → **695,112.39**, unreal -67,998.90 (-8.91%), net -61,734.02, n=36, cash 1,267.41.
- Price-linked ratios (pe/ps/fpe/peg/M3 pfcf) rewritten for all 28 names per the 26 Oct rule.
- Not a month-end or year-end run; no BENCH month-end or dividend-factor duty.

## Largest move
CRDO -7.33% to 83.70 (next: MPWR -5.36% to 1,288.30).

## Over-6% rule
- **CRDO 83.70 (-7.33% vs board)** — SECOND-SOURCED: StockTitan overview "closed at $83.70 on December 14, 2026" (updated 21:29 EST) + the 00:30 run's live stockanalysis quote (83.70, "At close Dec 14"). Gate run with `--allow CRDO`; **lo52 extended 86.49 → 83.70**. Note: CRDO's move is -7.33% against the board's Dec-11 print 90.32 but only -5.31% against stockanalysis's own prev 88.39 — the Dec-11 vendor disagreement (techi 90.32 vs stockanalysis 88.39) is still open; it does not affect today's close.

## Quote page vs history table disagreements
None encountered — every stockanalysis /history/ table fetched tonight was a stale stored copy (latest row Dec 11), so no history row competed with a quote-page close. All closes came from quote pages or dated post-close sources, chain-tied to the Dec-11 board.

## Sources (every number from a tool call this session)
- **9 live stockanalysis quote-page variants** ("At close: Dec 14, 2026, 4:00 PM EST", prev closes tie board exactly): AMZN 253.28 +0.35%, CDNS 305.74 +1.81%, HOOD 66.95 -0.27%, GLW 100.25 -1.60%, LHX 266.07 +0.07%, NFLX 59.41 -4.01%, AVAV 130.22 -4.12%, MPWR 1288.30 -5.36%, TSEM 125.53 -2.58%.
  - TSEM's printed prev 128.85 also **second-sources the Dec-11 gurufocus print** that the last two runs could not confirm; vs the board's Dec-10 price the two-session move is +3.37%, under the gate.
- **10 StockTitan company/charts pages** ("closed at $X on December 14, 2026", updated 16:36–22:11 EST, each chain-tied to the Dec-11 board): ARM 151.90 -3.22% (printed change ties exactly), MRVL 147.51, SNPS 453.55 +4.26%, ASML 1271.57 -3.16%, STX 525.71 +3.26%, LITE 575.05, ALAB 184.34, KTOS 32.59, ETN 317.45, VST 127.60, GE 338.40 -2.25% (charts-page printed change ties exactly), CRDO 83.70 (second source, above).
- **3 pro.stockalarm.io quotes** ("Dec 14, 4:00 PM ET", prev closes tie board exactly, OHLC sane): SPCX 146.95 +1.51%, BE 176.65 +0.40%, STRL 287.00 +0.20%.
- **4 Schwab public research pages** ("As of 4:00pm ET, 12/14/2026"): AMAT 297.27 -4.07% (prev 309.87 ties board exactly), CIEN 249.96 +2.86% and APP 431.93 -3.70% (both confirmed to the cent by pro.stockalarm.io), **CRWD 227.34 -1.75% — SINGLE SOURCE**, see below.

## Flags / not fully resolved
- **CRWD 227.34 is the one single-source print of the run.** Schwab's post-close page ("As of 4:00pm ET, 12/14/2026", live fetch) was the only Dec-14 source found; stockalarm/ycharts/benzinga/stockanalysis copies for CRWD were all stale. The same Schwab backend tied the board to the cent on AMAT, BE, CIEN and APP tonight, and the move is small (-1.75%), so it was booked — next run should confirm it in passing.
- **CRDO Dec-11 print disagreement** (board 90.32 techi vs stockanalysis prev 88.39) remains unreconciled at the vendor level. Today's close 83.70 is double-sourced regardless. The frozen Dec-11 HISTORY row was not touched.
- **Live page verification:** the GitHub Pages URL could not be fetched from this sandbox (provenance wall, nothing to approve in a scheduled run — same as the 12 Dec run). Substitute check: the exact pushed HTML was rendered with the repo's own Playwright check — **935 table rows, ZERO PAGE ERRORS**.
- Broken/stale sources tonight: stockanalysis canonical (lowercase) quote/history/statistics pages all served pre-close stored copies; Google Finance (all quote/beta/labs variants) served Sep–Oct caches; StockTitan /overview/ pages mostly stale while /company/ pages were fresh; benzinga/qz/stockcharts/mql5/iocharts stale or empty; ycharts stale. Working recipe tonight: StockTitan **/company/** pages, uppercase or www-subdomain **stockanalysis quote variants**, **pro.stockalarm.io/quote/**, and **Schwab public research** — all surfaced via quoted-URL web searches to satisfy fetch provenance.

## ANT
Facts-only rule respected: ANT was booked by the 00:30 run from two dated sources; this run did not touch it and grades nothing.
