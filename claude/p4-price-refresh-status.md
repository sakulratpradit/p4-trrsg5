# P4 price refresh — status

GATE WATCH: 10-year near or above 5.00% — booked 4.98 for 2026-12-17 by the 00:30 run (stands; nothing new booked this run).

- **Run time (UTC):** 2026-12-18 ~04:55 (03:30 UTC mop-up job; this session started ~03:30)
- **Trading date recorded:** 2026-12-17 (Thursday)
- **Result:** PUSHED
- **Commit:** b7eebf0
- **Prices changed:** 14 (the mop-up of the 16 the 00:30 run left at Dec-16). Board now 63 of 65 dated 2026-12-17.
- **Booked:** FSLR 148.21 +5.46, CGNX 49.19 +3.84, CEG 268.03 +6.36, FN 393.01 +8.75, TSEM 150.73 +9.94, STRL 318.27 +6.39, BWXT 133.09 +3.49, KTOS 32.59 +3.36, AVAV 133.92 +8.47, NFLX 60.48 +1.48, SE 71.93 +1.04, V 423.64 +1.12, PANW 465.99 +2.35 (quantisnow-FAQ caveat from the 00:30 run resolved — tradingeconomics ties 465.99 exactly), ISRG 410.22 +0.75.
- **All 5 moves >6% second-sourced** (gate run with --allow CEG FN TSEM STRL AVAV): CEG gurufocus + tradingeconomics peers table (the independent source the 00:30 run lacked); FN gurufocus + foxbusiness 4:00 PM Closed quote; TSEM gurufocus + stockscan.io dated close; STRL gurufocus + tgmcharts "Delayed quote: Dec 17, 2026, 4:00 PM EST"; AVAV stockscan + tradingeconomics (both print 133.92 +8.47% Dec/17).
- **Unresolved (2), left at Dec-16 closes with pxd 2026-12-16:**
  - SNDK — dated sources conflict: tradingeconomics Dec/17 prints 97.59 +6.06%, but statmuse and a 247wallst widget both print 96.55 +4.93% undated; a >6% move with no clean second source is not booked.
  - LHX — no dated Dec-17 source found at all (gurufocus summary errored; tradingeconomics copy was Dec 15; foxbusiness copy Dec 16; financialcontent Oct 30). Note: the foxbusiness Dec-16 close printed 256.38 vs the board's 256.42 — a 4-cent vendor variant on the Dec-16 print, flagged for the next run.
- **Sanity gate:** PASS (exit 0). No 52-week range moved. HISTORY row 2026-12-17 refreshed in place: mv 760,331.71, unreal -2,779.58 (-0.36%), net +3,484.30.
- **SPY/QQQ/10Y:** already booked by the 00:30 run (SPY 719.14, QQQ 667.39, 10Y 4.98) — untouched. Not a month-end run; BENCH month-ends untouched.
- **Source weather:** stockanalysis.com quote AND history pages served stale stored copies for every name tried (quotes Nov 6–Dec 11, history Oct 26–Dec 12); Google Finance caches Sep–Oct old; fool.com widgets pre-close. Closes came from gurufocus post-close pieces (7), tradingeconomics dated pages (3), foxbusiness closed-market quote (ISRG), indmoney timestamped quote (SE), gurufocus summary 4:00 PM quote (KTOS), stockscan (AVAV, w/ TE).
- **Blocker (verification only):** the live page https://sakulratpradit.github.io/p4-trrsg5/ could not be fetched from this sandbox (WebFetch permission withdrawn — no one present to approve; github.io not on the shell allowlist). Substitute check: Playwright `check_dashboard.js` on the pushed index.html printed **ZERO PAGE ERRORS**, 894 table rows rendered.
- **MU reminder from the 00:30 run stands:** Thursday's after-hours drop on the Q1 print is not booked; the 18/19-Dec runs (FRI 18 DEC closes) pick it up.
