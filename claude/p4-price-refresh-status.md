GATE WATCH: 10-year near or above 5.00% (booked 5.07 for 2026-12-29)

# P4 price refresh - status

- Run time (UTC): 2026-12-30 ~01:00 (00:30 scheduled run)
- Trading date recorded: 2026-12-29 (Tuesday, full session)
- Result: PUSHED (commit hash below)
- Prices changed: 65 of 65 (all booked, none unresolved), plus SPY 736.27, QQQ 674.72, 10Y 5.07
- Largest move: ALAB -5.31% (then MU -4.54%, CRDO -4.08%, ARM -3.92%, TER -3.40%); no mover >= 6%, no --allow needed
- Sanity gate: PASS first run, nothing blocked
- HISTORY 12-29 row appended (mv 757,433.75, cash 1,991.38); 12-28 row sha marked 41a3da5
- hi52 extended: PANW 500.95 -> 507.71, FTNT 202.79 -> 208.01
- ANT facts-only: price/mcap/pxd updated (-2.48%), no view, no grade

## Sources / disagreements (details in ASOF)
- stockanalysis quote pages mostly served stale stored copies again; RKLB was the ONE name the quote page served fresh ('At close Dec 29, 4:00 PM EST', prev 54.21 ties) - primary source used where available.
- Workhorses this run: stocktitan 'Regular close December 29, 2026' (29 names), fool.com quote pages fetched live post-close (24 names), foxbusiness 'Closed Market Dec 29' (6), schwab (SE + SPY + QQQ), benzinga (AMZN), kr.benzinga (ARM).
- fool decode: the dated 'Last close 2026-12-29' row / 'Previous Close' field is the official close (validated vs kr.benzinga on ARM, exact prev ties elsewhere). Cent-level field disagreements resolved to the dated field and listed in ASOF (widest: ASML 1375.28 vs 1375.76 implied).
- Prev-close display-rounding notes (board values left as booked): NET 11c, GLW 2c, LHX 7c, ETN 2c.
- MND TABLE CONFLICT: mortgagenewsdaily 10yr table now prints a 'Dec 28' close of 5.064 vs the board's two-source 5.03; sources split, existing 2026-12-28 ust10 entry NOT changed. 12-29 booked 5.07 from two dated post-close sources (dailyletter.us 4:24 PM ET wrap; thecompanychronicle wrap).
- Google Finance unusable (served Oct/Nov stored copies on every ticker tried).

## Next run
- 31 Dec = LAST TRADING DAY 2026: YEAR CLOSE duties A+C+D+E + December month-end C + Q4 dividend factor D. Try hard to resolve every ticker.
