# P4 price refresh - status

**PUSHED (00:30 UTC scheduled job, run 2026-12-17 00:32 → ~02:45 UTC). Commit `549b43a` on main; sanity gate PASS; local render of the committed page: zero page errors.**

- **Trading date recorded:** 2026-12-16 (Tue). **63 of 65 booked**, plus SPY 696.15, QQQ 638.94, 10-year 4.90 (+6bp).
- **Prices changed:** 63 (every booked name moved; chip rally day — S&P 500 +1.17%, Nasdaq +1.48%, SOX +6% on US-China trade hopes and the Micron-Apple $8.5bn memory deal).
- **Largest move:** CIEN +13.66% to 279.37. Then SNDK +11.87%, TSEM +11.30%, STX +11.14%, FN +10.65%, ALAB +10.44%.
- **Unresolved (2), left at Dec-15 closes with pxd 2026-12-15:** **GE** and **NET** — every page tried for them came back a stale stored copy (StockTitan overview/charts Dec 4-15, massive.com intraday, thestreet lowercase-URL copy Oct, foxbusiness Dec 15, Google Finance weeks old). The 03:30 mop-up should re-check both. Robinhood Dec-16 session pages give sanity brackets: GE traded 320.02-331.45 (open 326.00; longbridge >100B losers table prints GE -2.72%), NET traded 339.45-357.47 (open 356.40; massive 2:16 PM intraday 346.53 +0.87% with prev 343.54 tying the board).
- **Source situation (same as recent runs):** stockanalysis.com quote AND history pages served pre-close stored copies for every name tried, including SPY/QQQ. Closes came from dated independent pages, each chain-tied to the Dec-15 board: 23 StockTitan company/overview pages ("closed at $X on December 16, 2026", 17:14-19:25 EST), 8 pro.thestreet.com quotes ("Dec 16, 4:00 PM ET": PLTR PANW NFLX APP ETN TER GLW HOOD), 9 fool.com 4:55 PM ET wrap widgets (ANT SPCX AAPL AMZN MSFT NVDA TSLA META MU), 4 pro.stockalarm.io quotes with sane OHLC (AMAT CDNS TSM FN), stocktitan charts page (V), massive.com "At close" (CRWD), kalshi.com/stocks (CIEN), coindesk 4 PM ET quote (ISRG), tokenpost close report (AMD).
- **Sanity gate:** run with `--allow` for all 21 moves over 6% (AMD ARM MRVL MPWR LRCX KLAC TER MU SNDK STX ANET GLW LITE ALAB CRDO FN GEV VRT BE TSEM CIEN), each verified against a second independent source (fool/sedaily/beinsure/longbridge/247wallst percent tables; unusualwhales + gurufocus intraday pieces for BE/ANET/GEV; Robinhood Dec-16 session pages whose day ranges bracket each booked close). PASS, exit 0. Nothing was reverted.
- **HISTORY row 2026-12-16 appended:** mv 715,083.91, cost 763,111.29, unreal -48,027.38 (-6.29%), net -41,763.50, cash 1,267.41. Previous row's sha set to 61d6b4f.
- **Risk series:** spy[2026-12-16] = 696.15; ust10[2026-12-16] = 4.90 (two dated post-close sources within 0.03: ceoeconomy close report 4.90 +6bp; AP/Yahoo wrap ticker 4.8950). No GATE WATCH — both sources below 4.95.
- **Crash reserve check:** SPY 696.15 vs spyHigh 779.09 = -10.6%, above the -15% trigger.
- **52-week ranges:** ANT hi52 extends 129.22 → 131.40. No other range moved.

## Caveats for the 03:30 mop-up / main session

1. **SPY 696.15 is SINGLE-SOURCED** (marketchameleon.com after-hours page: "close $696.15", data dated 16-Dec-2026, AH session VWAP 696.38 consistent; schwab 3:28 PM ET intraday 697.89 and day range 687.76-698.62 bracket it). Verify against a second source and correct if needed — the risk-series rule allows a correction confirmed by a second source.
2. **CIEN 279.37** came from kalshi.com/stocks/cien (labeled close of the latest completed session, Dec 16; its printed prev 245.60 vs board 245.79 is a vendor variant). Robinhood's Dec-16 range 254.25-282.83 brackets it and its open 258.44 confirms the gap up. The driver of the +13.66% move was not identified this run — worth a look in the morning session.
3. **GLW prev-close vendor variant:** thestreet/massive print prev 99.16 vs board's Dec-15 99.10; close 105.59 booked (+6.55% vs board, +6.48% per source).
4. **ISRG 407.17** from coindesk's quote ("as of today at 4:00 PM ET", live fetch on Dec 16 US evening, chain-tie to board prev 401.79 exact) — the page prints no calendar date, flagged per the no-date rule; a second source would be welcome.
5. **GE and NET need booking** (see above for brackets).

- **Live page:** the push landed on main (61d6b4f → 549b43a). The GitHub Pages URL could not be fetched from this sandbox (the fetch tool requires the URL to appear in a search result first, and it is not indexed); instead the committed index.html was rendered locally with Playwright: ZERO PAGE ERRORS, header shows "Fundamentals as of Dec 17, 2026 ~02:20 UTC" and "Prices verified Dec 16: 63 of 65 · 2 on an older close" — the staleness badges are working as designed.
