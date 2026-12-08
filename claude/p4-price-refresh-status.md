GATE WATCH: 10-year near or above 5.00%

# P4 price refresh — status

- **Run time:** 2026-12-08 ~03:45 UTC (03:30 UTC second slot)
- **Trading date recorded:** 2026-12-07 (Monday) — catch-up only
- **Result:** PUSHED
- **Commit:** c9ef70e
- **Prices changed:** 2 of 63 — the earlier 00:30-slot run (ac2879b) had already booked the other 61 plus SPY/QQQ/10Y, so this run touched ONLY the two tickers it left unresolved. FIRST-CHECK note: the "80 or more tickers" guard is unsatisfiable on a 63-name board; applied by intent (earlier run succeeded → do not redo it), with a targeted fix for the two names it could not book.
  - **CRWD 267.31 → 245.47 (-8.17%)** — over the 6% gate, booked with `--allow CRWD`. Sources: StockTitan overview "CrowdStrike Holdings (CRWD) closed at $245.47 on December 7, 2026" + GuruFocus post-close article (published 22:09 UTC Dec 7) "fell 8.2% to $245.47"; schwab.wallst 3:37 PM ET print 244.72 confirms placement; stated prev close 267.31 chain-ties the Dec-4 board to the cent. Matches the 00:30 run's known context (thestreet wrap -8.2%).
  - **NET 384.01 → 362.30 (-5.65%)** — under the gate. Sources: StockTitan overview "Cloudflare (NET) closed at $362.30 on December 7, 2026" + GuruFocus post-close article (22:19 UTC Dec 7) "fell 5.7% to $362.30"; marketbeat Dec-7 alert mid-day 362.1130 confirms placement and states prev close 384.01, tying the board.
- **Unresolved:** none — board is now 63/63 at the 2026-12-07 close.
- **Largest move this run:** CRWD -8.17%.
- **Quote vs history disagreements:** n/a — stockanalysis.com still frozen at Dec 4 (8th consecutive stale run; quote page stamp "At close: Dec 4, 2026"); both closes came from dated post-close sources per the fallback rules.
- **10-year:** not re-booked (ust10[2026-12-07] = 5.00 already written by the 00:30 run). GATE WATCH stands: 10-year at/near 5.00%.
- **Also updated:** mcapB scaled with each price (CRWD 274.32→251.91, NET 136.33→128.62); pe/ps recomputed (CRWD pe 2727.44, ps 43.81; NET pe None, ps 47.11); fpe/peg and M3 pfcf scaled; hi52/lo52 unchanged (both closes inside stored ranges); pxd → 2026-12-07 for both; ASOF prepended.
- **Deliberately untouched:** HISTORY (2026-12-07 row already exists; CRWD and NET are watch-only, so mv is unaffected), BENCH (spyLast/qqqLast current), risk_series (spy and ust10 rows for 2026-12-07 already present), all fundamentals, POS/TRADES/GROUPS. No month-end duties (Dec 7 is not the month's last session).
- **Sanity gate:** PASS (2 changed, 1 allowed — CRWD; no nulls, no vanished tickers, LEDGER ties).
- **Push:** fast-forward 6a7c443..c9ef70e, no force. Remote HEAD re-fetched and confirmed = c9ef70e; pushed index.html verified to carry 245.47 and 362.30.
- **Blocker (verbatim):** Live-page fetch of https://sakulratpradit.github.io/p4-trrsg5/ was blocked by the sandbox's URL-provenance gate ("The permission request for this URL was not answered in time and was withdrawn") and a web search did not surface the URL, so the live render was NOT verified this run; the pushed file is identical to the gate-checked build.
