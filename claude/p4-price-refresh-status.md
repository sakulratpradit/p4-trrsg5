GATE WATCH: 10-year near or above 5.00% (booked 5.06 for 2026-12-30; three dated post-close sources agree)

# P4 price refresh status

- Run time (UTC): 2026-12-31 ~00:30 job (this run)
- Trading date recorded: 2026-12-30 (Wednesday)
- Result: PUSHED
- Commit: 7c709c7 (prices) on main, fast-forward 5a27cc6..7c709c7; status doc follows in its own commit
- Prices changed: 64 of 65, plus SPY 729.61, QQQ 669.63, ust10 5.06 (all 2026-12-30)
- Largest move: NET +4.90% (then DDOG +3.79%, CRWD +3.41%, FTNT +3.27%, PANW +2.99%). No mover >=6%; sanity gate PASS first try, no --allow needed.
- hi52 extended: NET 398.00->417.01, FTNT 208.01->214.82, PANW 507.71->522.92, PLTR 209.05->212.92
- Unresolved tickers: SNDK - every reachable source was an intraday capture (schwab "As of 2:50pm ET 12/30", indmoney 3:59pm IST-stamped, cryptonomist 14:10 ET pivot note, statmuse undated); stocktitan/fool/fox/benzinga all served pre-close cached copies for it. Price left at 29-Dec 86.52, pxd 2026-12-29 (staleness badge will show). 03:30 run: retry SNDK first.
- Quote/history or field disagreements (dated/official field taken over last-trade arithmetic, 29-Dec precedent): HOOD 70.28 vs 70.27, V 443.11 vs 442.77 (34c, widest), TSM 341.38 vs 341.67, NFLX 62.28 vs 62.22, MU 698.22 vs 697.63, AMAT 291.13 vs 291.09, MRVL 157.96 vs 157.91, ORCL 113.42 vs 113.39, PANW 522.92 vs 522.82, SPCX 151.00 vs 150.96, QQQ 669.63 vs 669.53. GLW prev-tie off 4c (fool 29-Dec row 105.91 vs board 105.87) - board left as booked.
- Cross-validation: ceoeconomy.com close wrap (published 5:30 PM ET Dec 30) ties the board to the cent on PLTR 212.92, ANT 153.37, TSLA 387.54, LRCX 175.84, NVDA 136.67, ARM 175.40, META 705.19; vistapglobal watchlist corroborates SPCX 151 -2.27%.
- Sources stale/broken this run: stockanalysis.com quote pages all served stored copies (Dec 11-29 stamps, incl. during-session Dec-30 crawls); schwab research pages stale (Dec 17-30 intraday); google finance stale per ticker (Oct-May copies); benzinga quote pages stale/garbled; kr.benzinga client_error; foxbusiness stale except META/ANT (live, Dec-30 closed stamps); stocktitan cache-lottery (~30 live Dec-30 pages, rest stale); fool.com the workhorse (32 names via live pages).
- Live page NOT verified: the sandbox network policy blocks sakulratpradit.github.io (HTTP 403 at the proxy) and the GitHub Pages API path is not permitted through the proxy; WebFetch provenance could not be satisfied for the pages URL. Push was accepted fast-forward, gate passed before push. If the page looks wrong, that is the first place to look.
- Sanity gate: PASS (exit 0). LEDGER ties unchanged. HISTORY 2026-12-30 row appended (mv 749,204.36, cost 763,111.29, unreal -13,906.93, cash 1,991.38); 12-29 row sha marked 14de250.
- Calendar note: this run books Dec 30, NOT the year close. Dec 31 (Thu) is 2026's last session; the run firing 00:30 UTC Jan 1 books it and owns YEAR CLOSE duties A+C+D+E, December month-end C and the December dividend factor D. BENCH month-ends and dividend factors untouched tonight, as required.
