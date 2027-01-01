GATE WATCH: 10-year near or above 5.00% — 5.21 booked 2026-12-31 (by the 00:30 run; first year-end close above 5% since 2001).

# P4 price refresh — status

- **Run time (UTC):** 2027-01-01 ~04:10 (03:30 retry slot)
- **Trading date recorded:** 2026-12-31 (last trading day of 2026 — YEAR-CLOSE retry run)
- **PUSHED:** yes — commit `fb47bcc` (on top of `bf4f9c4`, no conflicts, no force)
- **Prices changed this run:** 1 — SNDK 85.55 → 83.77 (-2.08%), pxd 2026-12-31. Board now 65/65 at 2026-12-31.
- **Unresolved tickers:** none.

## What this run did
The 00:30 run (commit `9c0b651`) had already booked 64/65 closes plus SPY/QQQ, December month-end + dividend factors (duties C+D), the 10-year (5.21), and the 12-31 HISTORY row. This run booked only the two flagged leftovers:

1. **SNDK 83.77 (2026-12-31).** Primary: stocktitan overview "Regular close December 31, 2026" 83.77, -1.78 (-2.08%), stated previous close 85.55 ties the board's 12-30 close exactly; close inside day range 82.88–86.57; volume 69.1M normal. Corroboration: startupfortune year-end article (published 1 Jan 2027, "closed Thursday, December 31, at $83.77") and marketbeat's dated 12-31 "-2.1%" headline. Derived: mcapB 101.32→99.21 (same ratio), pe 5.45→5.34, ps 3.5→3.42, fpe 3.19→3.12; peg None; M3 empty; hi52/lo52 unchanged. Watch-only (no shares) — HISTORY unaffected. yr2026 c/cd froze at 83.77 / 2026-12-31 on this build, so **duty A needed no hand-fix**.
2. **SGOV year-end price booked (duty E.5): endPx = 100.46.** TheStreet Pro quote "At close Dec 31, 4:01 PM ET" 100.46 +0.06 (+0.06%); implied previous close 100.40 ties the POEMS 12-30 mark exactly; iShares official NAV 100.4552 as of 12-31 corroborates within a cent (iShares' own market-close field was still "as of Dec 30"). Also set CASH.parked mark/markDate = 100.46 / 2026-12-31. The closed year's "incl. dividends & SGOV" line is now frozen.

Sanity gate: **PASS** (1 move, -2.08%, under the 6% threshold; nothing blocked, no --allow used).

## YEAR CLOSE 2026 (duty E — all five items now complete)
- HISTORY 2026-12-31 row: n=36, **mv 740,257.82**, cost 763,111.29, cash 1,991.38 (year's end value = 2027's start value)
- Index month-ends: BENCH spy 2026-12 = **725.75**, qqq 2026-12 = **663.70** (dividends included)
- Factors after December duty D: spyAdj **1.00323**, qqqAdj **1.001783**
- yr2026 cd = 2026-12-31 for **all 65 tickers** (SNDK was the last, fixed this run)
- SGOV endPx **100.46** booked (was the one item missing after 00:30)

## Stale / broken sources this run
stockanalysis (SNDK quote intraday 3:52 PM, SNDK history ends Dec 24, SGOV quote Dec 18, SGOV history Dec 4), google finance (Oct-21 / Jun-10 caches; beta form blocked by a verification interstitial), benzinga SGOV (Feb-2025 cache), schwab SGOV (Oct-9 cache), foxbusiness SGOV (Dec-30 intraday, internally inconsistent), fourpercentrule (Dec 22), digrin (monthly only), stockmarketwatch (no data).

## Could not be done
- **Live-page render check not completed.** The push to main succeeded, but the GitHub Pages build-status API is not permitted through the sandbox proxy, and WebFetch could not establish provenance for the live URL in an unattended run. The pushed index.html passed the sanity gate and is byte-identical to the verified build; still, nobody has eyeballed the rendered page this run.

## Next run duties
Mon 4 Jan 2027 = FIRST TRADING DAY: duty B (write yr 2027 'o' for all 65 tickers from the history-table open) + duty F (check "Performance by year" shows 2026 closed without "so far" and 2027 "so far" with Start = 2026 End = 740,257.82 + cash).
