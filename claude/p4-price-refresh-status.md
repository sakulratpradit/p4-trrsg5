# P4 price refresh - status

**PUSHED (03:30 UTC mop-up job, run 2026-12-17 03:35 → ~03:55 UTC). Commit `7419734` on main; sanity gate PASS (no --allow needed); local render of the committed page: zero page script errors (one blocked external resource, s3.tradingview.com, is the sandbox proxy, not the page).**

- **Trading date recorded:** 2026-12-16 (**Wednesday** — the 00:30 entry mislabeled it TUE). **Board now 65 of 65 dated 2026-12-16.** Header shows "Prices verified Dec 16: 65 of 65".
- **Prices changed this run:** 2 — the two the 00:30 run left unresolved:
  - **GE 320.20, -2.72%** (StockTitan charts page: "GE regular close for Dec 16, 2026 $320.20, change -2.72%"; the implied prev close 329.15 ties the board's Dec-15 print exactly; the page's own "Prev close" field misprints 320.20 — flagged, chain-tie trusted. Inside the 00:30 run's Robinhood bracket 320.02-331.45 and matches longbridge's printed -2.72%.)
  - **NET 348.51, +1.45%** (StockTitan overview: "closed at $348.51 on December 16, 2026", printed prev 343.54 ties the board exactly. Inside the Robinhood bracket 339.45-357.47.)
- **Largest move this run:** GE -2.72%. Both moves under the 6% gate; nothing blocked, nothing reverted, no --allow used.
- **Unresolved:** none. 65 of 65 booked.
- **Derived fields rewritten for GE and NET:** mcapB scaled (GE 341.5 → 332.21; NET 121.96 → 123.72), pe (GE 36.93; NET stays None, eps < 0), ps (GE 6.32; NET 45.32), fpe/peg/M3-pfcf scaled by the price ratio. 52-week ranges: neither close sits outside the stored range; nothing extended.
- **HISTORY row 2026-12-16:** unchanged — GE and NET are watch-only (no shares), so mv does not move.
- **SPY/QQQ caveat from the 00:30 run RESOLVED:** everhint.com Market Snapshot Daily Wrap Dec 16 (published 4:05 PM ET at the close) prints **SPY 696.02 +1.08%** and **QQQ 638.84 +1.96%** — an independent dated source placing both within 0.02% of the booked **696.15 / 638.94**. The 10-13 cent gaps read as 4:00 PM last-trade vs closing-auction variance; the booked auction prints (marketchameleon dated close; beinsure +1.98% exact prev-close tie) are **kept, now second-sourced at placement level**. No cent-exact second source for the auction print was found (stockanalysis SPY page still a Dec-11 stored copy; marketalleys Dec-16 closing tape failed client-side; ycharts quote section absent; Robinhood SPY stored copy was pre-market).
- **Source situation:** stockanalysis.com quote AND history pages were still stale stored copies for GE (Nov 20 quote / Oct 27 history), NET (Dec 11 both) and SPY (Dec 11). StockTitan pages were fresh and dated, same as the 00:30 run.
- **Risk series / 10Y / BENCH:** already booked by the 00:30 run (spy 696.15, ust10 4.90, spyLast/qqqLast + dates) — untouched this run. Not a month-end or year-end run; duties A-F not in play.

## Still open for the next run / main session (carried from 00:30)

1. **CIEN 279.37** — kalshi vendor variant (prev 245.60 vs board 245.79); the +13.66% gap-up driver was not identified. Worth a look in the morning session.
2. **GLW prev-close vendor variant** (thestreet/massive 99.16 vs board 99.10).
3. **ISRG 407.17** — coindesk quote had no printed calendar date (chain-tie exact); a dated second source would be welcome.

- **Live page:** push landed on main (7fc1697 → 7419734, then the status-doc commit). GitHub Pages URL not fetchable from this sandbox (not in search index); the committed index.html was rendered locally with Playwright instead: no page script errors, header and staleness badges correct.
