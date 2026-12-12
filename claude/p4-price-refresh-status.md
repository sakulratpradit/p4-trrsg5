# P4 price refresh status

- Run time: 2026-12-12 ~03:35-04:10 UTC (03:30 UTC mop-up run)
- Trading date recorded: 2026-12-11 (Friday)
- Status: PUSHED
- Commit: 17970dc (prices) on top of 044079c; built page and mirror in one commit
- Prices changed: 22 of the 23 left unresolved by the 00:30 run (board now 63/64 at 2026-12-11)
- Largest move booked: MPWR +5.56% to 1361.21 (all 22 moves under the 6% gate; no --allow used; no 52-week range extended)
- Sanity gate: PASS (exit 0)

## Unresolved (1)
- TSEM: left at Dec-10 close 121.44 (pxd 2026-12-10). The only Dec-11 source found is gurufocus 18:14 ET "rose 6.1% to $128.85" (exact chain-tie to 121.44). A move over 6% requires a second independent source; none found after multiple searches (6ix.com confirms only the Dec-10 base; stockanalysis/techi/tipranks/marketscreener/bybit caches all pre-close; technewsreel robots-blocked). NEXT RUN: re-check TSEM first — expected close near 128.85.

## Source disagreements (value taken vs variant, as the job requires)
- MRVL: took quantisnow headline 149.06 (+2.67%, exact tie to Dec-10 145.17); same page's FAQ said 148.86; marketscreener intraday-captured table said 148.73 (discarded as partial-session capture).
- STX: took quantisnow headline 509.10 (+0.84%); FAQ said 509.54; its stated prev close 504.86 vs board's Dec-10 504.57 (0.06% apart; consolidated-vs-auction print scale).
- ISRG: took quantisnow headline 402.79 (+1.79%); FAQ said 402.67.
- PLTR: 179.83 from stoculator OHLC; boxed by polymarket resolved bracket 178-180 and fool.com 2:31 PM widget 179.79 (range 173.11-180.98 matches).

## Also done
- HISTORY row 2026-12-11 refreshed in place (same trading day, no duplicate): mv 705717.93 -> 706960.46, unreal -56150.83 (-7.36%), net -49886.95.
- Price-linked ratios rewritten for all 22 (pe from eps, ps from mcapB/revB, fpe/peg/M3-pfcf scaled).
- SPY 705.36 / QQQ 640.57 / 10Y 4.88 already booked by the 00:30 run — untouched. 10Y 4.88 is below the 4.95 gate-watch line. Not a month-end or year-end run.

## Source health (this run)
- stockanalysis.com quote AND /history/ caches: pre-close for all 23 names (quote stamps Nov 13 - Dec 4).
- Google Finance: caches Sep 25 - Oct 27 old, per-ticker. financialcontent/stocknear: 2025-old. chartmill, futunn: JS-walled. investrade: dead. technewsreel: robots-blocked.
- Fresh post-close Dec-11 copies came from: gurufocus 16:1x-18:1x ET pieces, quantisnow /company pages ("as of the Dec 11, 2026 close"), stoculator/techi/stockalarm OHLC history tables (each validated by the Dec-10 row tying the board), finexus post-close stock-data block, polymarket resolution.
- Live page https://sakulratpradit.github.io/p4-trrsg5/ : COULD NOT BE FETCHED from this sandbox (github.io is not on the network allowlist; WebFetch provenance also blocked it). Verified instead that remote main (9b81b70) serves the exact built page: origin/main index.html carries the new ASOF and the new prices. Pages normally redeploys within minutes of a push; if the page looks stale, that is the remaining unverified step of this run.
