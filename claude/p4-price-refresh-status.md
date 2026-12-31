GATE WATCH: 10-year near or above 5.00% (5.06 booked for 2026-12-30 by the 00:30 run; unchanged this run)

# P4 price refresh status

- Run time (UTC): 2026-12-31 ~03:30 job (SNDK retry run)
- Trading date recorded: 2026-12-30 (Wednesday)
- Result: PUSHED
- Commit: f1166ab on main, fast-forward ef7abd7..f1166ab; status doc follows in its own commit
- First check: 64 of 65 tickers already at pxd 2026-12-30 from the 00:30 run (7c709c7) — the literal 80-ticker stop threshold cannot be met on a 65-ticker board, and the 00:30 status doc explicitly asked this run to retry SNDK, so this run did the targeted retry only.
- Prices changed: 1 — SNDK 86.52 -> 85.55 (-1.12%), pxd 2026-12-29 -> 2026-12-30. Board now 65/65 on 2026-12-30.
- SNDK source: stocktitan.net live page "Regular close December 30, 2026" 85.55, change -0.97 (-1.12%); stated previous close 86.52 ties the board's own 29-Dec close exactly; close inside the day range 85.03-89.60; volume 69.5M in line with recent sessions. Corroboration: marketbeat alert headline dated 2026-12-30 "Shares Down 1.1%". Move under 6%, no --allow needed.
- Derived rewrites (SNDK only): mcapB 102.47 -> 101.32 (same ratio), pe 5.51 -> 5.45, ps 3.54 -> 3.5, fpe 3.23 -> 3.19, M3 pfcf 7.3 -> 7.22; peg stays None. hi52/lo52 unchanged (inside range).
- HISTORY: no new row — 2026-12-30 row already appended by the 00:30 run, and SNDK is watch-only (no shares), so mv is unaffected. SPY/QQQ/ust10 already booked 2026-12-30 by the 00:30 run; BENCH untouched this run.
- Unresolved tickers: none.
- Sources stale/broken this run: stockanalysis.com quote page a stored copy stamped Dec 4; its /history/ a stored copy ending Dec 24; fool.com quote page a Dec-29 stored copy with internally disagreeing fields — all discarded, close taken from the dated stocktitan page per the fallback rule.
- Sanity gate: PASS (exit 0), 1 price changed, largest move SNDK -1.12%. LEDGER ties unchanged.
- Workflow note: the first ASOF splice in this run accidentally dropped one prior ASOF entry (the "|| PREVIOUS ENTRY:" marker is split across generated source lines); caught before any commit and rebuilt from the pristine pulled index.html — the pushed ASOF carries all 8 entries. Nothing stale or lost in the pushed build.
- Live page NOT verified again this run: sandbox proxy blocks sakulratpradit.github.io (HTTP 403) and WebFetch provenance could not be satisfied for the pages URL. Remote verified instead: origin/main is f1166ab and its index.html carries SNDK 85.55 and the new ASOF. Pages deploys from main.
- Calendar note: this run books Dec 30, NOT the year close. Dec 31 (Thu) is 2026's last session; the run firing 00:30 UTC Jan 1 books it and owns YEAR CLOSE duties A+C+D+E, December month-end C and the December dividend factor D.
