# P4 price-refresh status

GATE WATCH: 10-year near or above 5.00% — booked 5.02% for 2026-12-21 (crossed above 5.00 intraday and closed there; two dated post-close sources agree: dailyletter.us 4:35 PM "closes at about 5.02 percent"; thecompanychronicle 5:35 PM ET "ended at 5.02%"; MND after-hours ticker 5.015, babypips 5.018, investingLive 5.016 all consistent).

- Run time (UTC): 2026-12-22 00:33 → ~03:05 (the 00:30 scheduled run; waited out the archive, then booked from fallback sources)
- Trading date recorded: 2026-12-21 (Monday)
- Result: **PUSHED** — commit `1b009a1` (prices) on origin/main; this status doc follows in its own commit
- Prices changed: **12 of 65** — GOOGL 290.16 (+2.72%), NVDA 141.44 (+0.16%), AMZN 269.62 (+1.98%), ANT 148.50 (−4.24%), META 722.49 (+1.41%), MSFT 458.76 (+1.46%), TSLA 391.54 (−0.46%), SPCX 151.77 (−1.45%), AAPL 342.01 (+1.26%), SNDK 91.85 (−0.51%), AMD 504.94 (−1.54%), ALAB 224.49 (−6.70%)
- Largest move: ALAB −6.70% (tripped the 6% gate; second-source confirmed — unusualwhales 4:23 PM EST close piece "$224.49, down 6.7%" and investingLive wrap "−6.70%" agree exactly; pushed with --allow ALAB). Sanity gate: PASS.

## Blocker (verbatim for the next run)
stockanalysis.com was unreachable the whole session: every quote/history/list/ETF page was served as a STORED pre-close copy (newest capture 3:33 PM EST Dec 21, "Market open"), and re-fetches kept returning the same copies through 02:50 UTC. Google Finance stored copies were weeks stale (Sep/Oct). ycharts Feb 2026. The 12 closes above came from dated post-close sources instead, per the 18-Dec precedent: fool.com "Stock Market Today" closing editions (4:45/5:00/5:09/5:45 PM EST, ticker bar + "As of 4:00 PM ET" widgets), a fool 4:24 PM EST SNDK piece, marketscreener regional copies with explicit "Market Closed" stamps and dated OHLC rows (GOOGL au, NVDA au, AMZN ae), thecompanychronicle 5:35 PM ET close piece (7 of its 8 dollar closes verified EXACT against the fool bar before trusting its AMD), and unusualwhales' 4:23 PM EST close piece. Every booked value ties to the Dec-18 prior close through the source's own change figure, and no value was derived or taken from a single unconfirmed source.

## Unresolved (53 tickers, left at pxd 2026-12-18)
- AVGO — SOURCE CONFLICT: thecompanychronicle close 399.79 (= +2.24%) vs cmg-plus "+2.4%". Not booked; resolve with stockanalysis when it comes back.
- MU (−0.8% cmg-plus), VST (+6.5% cmg-plus AND unusualwhales — will need --allow and a dollar close), KLAC (−3.78%), AMAT (−3.20%), LRCX (−3.07%), COHR (−3.00%) (all investingLive) — percent-only, single-source; no dollar close found. The fool/unusualwhales intraday pieces for AMAT (−4.2% at 9:59 AM) and KLAC (−5.2% at 10:04 AM) are NOT closes (both recovered into the bell per investingLive's close percents).
- The other 46: no dated post-close source found at all this session.

## SPY / QQQ / BENCH — NOT refreshed
unusualwhales (4:23 PM EST) printed SPY "closed at $731.48" (+0.6%) and QQQ "finished at $677.99" flat — single source, and QQQ-flat conflicts investingLive's Nasdaq-100 +0.26%. Per the rule (leave the pair unchanged when it cannot be read properly) BENCH spyLast/qqqLast stay at 2026-12-18 values; spyHigh untouched; risk_series spy row for 12-21 skipped (gaps are tolerated). The 03:30 sibling should book SPY 731.48 only if a second dated source agrees.

## Notes for the 03:30 sibling run
- FIRST CHECK will NOT trip (12 of 65 < 80%): re-run the day. Pull first — base is `1b009a1`.
- HISTORY already has a 2026-12-21 row (n=36, mv 771,440.47 — a MIXED mark: only 7 of 36 held names were at 12-21 prices). Do NOT append a duplicate date; RECOMPUTE that row's mv/cost/unreal/net in place after booking more names.
- ust10 2026-12-21 = 5.02 already in risk_series — do not overwrite except against two agreeing sources.
- Booked names already carry pxd 2026-12-21 and scaled mcapB/pe/ps/fpe/peg/M3-pfcf; fundamentals untouched; ANT facts-only respected (price/mcap/ps only, no grades).
- Live page NOT verified this run: the sandbox proxy blocks sakulratpradit.github.io and WebFetch provenance could not be granted unattended. Pushed bytes are the gate-checked build (identical index.html and mirror).
