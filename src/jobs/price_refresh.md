# P4 daily price refresh - job instructions

GIT ACCESS (updated 21 Sep 2026 - the old token-in-URL method is rejected by the sandbox proxy):
  TOKEN is given in the scheduled-task prompt. TOKEN does not persist between shell calls; re-declare it in every command block, then:
  AUTH=$(printf 'x-access-token:%s' "$TOKEN" | base64 -w0)
  git -c http.extraheader="Authorization: Basic $AUTH" <pull|fetch|push> https://github.com/sakulratpradit/p4-trrsg5.git main
  Wherever this file says `git pull/fetch/push origin main`, use that form instead.
  After ANY fetch, run: git update-ref refs/remotes/origin/main FETCH_HEAD   (so origin/main is current)
  Pipe all git output through: sed -E 's/github_pat_[A-Za-z0-9_]+/[REDACTED]/g'

RUNS TWICE (00:30 and 03:30 UTC, Tue-Sat) so that one failed start does not leave the board stale.
FIRST CHECK: if 80 or more tickers already have `pxd` equal to the most recent completed US trading day, the earlier run succeeded - STOP and do nothing else except the status step at the end.

Refresh closing prices on Salee's Pillar-4 US portfolio dashboard.

You are one of several writers to this repo. Another session may have pushed since your last run. FOLLOW deploy/src/README.md EXACTLY — it is the contract that stops writers from overwriting each other. Read it before you touch anything.


=========================================================================
WHERE PRICES COME FROM — READ THIS SECTION IN FULL BEFORE FETCHING ANYTHING
=========================================================================

The FMP MCP server is DOWN and its tools are gone. Do not wait for them.
All raw HTTP to data providers is firewalled from this sandbox (curl/python
to financialmodelingprep, eodhd, tiingo, polygon, alphavantage, twelvedata,
sec.gov, query1.finance.yahoo.com all return nothing). Use WebSearch and
WebFetch only.

PRIMARY SOURCE: the stockanalysis.com QUOTE page.
    https://stockanalysis.com/stocks/<lowercase-ticker>/

*** DO NOT TAKE THE CLOSE FROM THE /history/ TABLE. ***
This is the single most important instruction in this prompt. On roughly one
name in six, the /history/ table's row for the MOST RECENT trading day is a
PARTIAL-SESSION capture, not the official close — it shows anomalously low
volume, and on some names the quote page's price is higher than the history
row's own stated high for that day, which is arithmetically impossible. On
2026-07-31 this defect put wrong prices on this board (COIN written 143.31
against a true 146.26; HOOD written 87.92 against a true 86.56). The QUOTE
page carries the official closing-auction print. The history table is for
VALIDATION ONLY.

THE RESOLUTION RULE — apply per ticker, every time:
  1. WebFetch the quote page. Ask for, verbatim: the last price, the previous
     close, the date/time stamp next to the price, the day change and percent
     change, and the market cap.
  2. WebFetch the /history/ page. Ask for the most recent 6 rows verbatim:
     date, open, high, low, close, volume.
  3. USE THE QUOTE PAGE PRICE if and only if BOTH hold:
       (a) its stamp reads "<target date>, 4:00 PM EDT" (or EST in winter), and
       (b) its stated previous close EQUALS the history table's prior-day close.
     That second test is what proves the quote page is on the right day.
  4. If the quote page is stale (it sometimes serves a snapshot weeks old —
     ASTS once served a Jul 13 page in August) or is stamped at an intraday
     time such as 3:49 PM (NET did exactly this), fall back to the history
     table and SAY SO in your report.
  5. If neither page is trustworthy, leave that ticker's price UNCHANGED and
     list it as unresolved. A stale price is recoverable; a wrong one is not.

SANITY CHECK EVERY TABLE YOU RECEIVE: a close cannot be below that row's low
or above its high. EOSE once printed a close of 3.17 on a row whose stated low
was 3.22. If a row is internally impossible, discard the whole table for that
ticker and resolve it externally.

SECOND SOURCES — required for any move of 6% or more, and for anything odd:
  - Google Finance: https://www.google.com/finance/quote/<T>:<EXCHANGE>
    Carries an explicit "Closed: <date>, 4:00 PM GMT-4" line, so you can tell
    whether it is current. IMPORTANT QUIRKS: staleness is per-ticker (it has
    served caches days or weeks old for individual names — AMPX, ENPH, EOSE);
    the /finance/quote/ and /finance/beta/quote/ forms have INDEPENDENT caches,
    so try both; and what the page labels "Previous Close" is actually the
    after-hours price, so derive the real previous close by subtracting the day
    change from the price.
  - fool.com ARTICLE-embedded quote widgets. An article published AFTER 4:00 PM
    ET on the target date carries that day's official close in a box reading
    "Current Price / Today's Change / Day's Range / Volume". These are reliable.
    The fool.com /quote/<exchange>/<ticker>/ pages are a separate thing and are
    often stale — check for a printed date before trusting one.
  - ycharts.com/companies/<TICKER> — clean "<Month> <day>, 16:00" stamp, but it
    runs 2-3 cents BELOW the official closing-auction print. Good for confirming
    a value is in the right place; do not quote it as the close.
  - marketscreener.com — carries an explicit "(Market Closed)" stamp on some
    names. Good when stockanalysis fails outright.

NEVER USE THESE — they return a price with NO DATE ATTACHED, which is far more
dangerous than a source that fails, because a confident wrong number is
indistinguishable from a right one:
    stocktwits.com, cnn.com, kraken.com, simplywall.st, tradingview.com
Also never back-solve a price from tradingkey.com — its dates are right but its
percentage moves are wrong (it printed COIN at -8.03% on a true -10.59% day).
Known dead or useless: cnbc.com (403), financecharts.com (403), barchart.com
(serves raw template placeholders), nasdaq.com ("Data is currently not
available"), morningstar.com (fields absent), msn.com and seekingalpha.com
(robots-disallowed), finviz.com (404), finance.yahoo.com history (404) and its
quote page (undated and wrong), investing.com and macrotrends.net (days to
weeks stale), marketbeat.com (paywall).

WebSearch quirk: passing allowed_domains for any host OTHER than
stockanalysis.com returns PROXY_REJECTED (HTTP 400). Use unrestricted queries
for everything else. WebFetch enforces provenance — a URL must have appeared in
a prior search result before you can fetch it.

ABSOLUTE RULE, above every other instruction here: every number you write must
have come from a tool call in THIS session. Never write a price from your own
knowledge, memory, or estimation, and never "round out" a table to make it look
complete. Prices fabricated from memory have reached this board before and they
were close enough to right that nothing looked wrong. A missing value is
completely acceptable. An invented value is a serious failure.

=========================================================================
THE JOB
=========================================================================
1. cd deploy && git pull --ff-only origin main && cd ..
2. python3 deploy/src/extract_data.py deploy/index.html deploy/src/portfolio_data.py
3. Edit deploy/src/portfolio_data.py. You own EXACTLY FOUR THINGS: `price`,
   `mcapB`, `pxd`, and `ASOF`. Do not touch fundamentals (pe/fpe/peg/ps/gm/pm/
   revB/revG/eps/epsG/roi/roe/fcfB/capexB/r40), M3, POS, TRADES, GROUPS, jan2,
   or any ticker/name/ex/g field. Another job owns those.
   - Use the most recent US regular-session CLOSE. Never after-hours or pre-market.
   - price and mcapB are linked by share count, which does not change day to
     day. If you change price, scale mcapB by the SAME ratio:
     new_mcapB = old_mcapB * (new_price / old_price).
   - `pxd` is the date of the close you just wrote, as "YYYY-MM-DD". SET IT FOR
     EVERY TICKER YOU UPDATE, and leave it alone for tickers you could not
     resolve — that is what drives the staleness badges on the page. Get this
     date from the SOURCE PAGE's own stamp, not from the container clock: this
     job fires at 00:30 UTC, which is the previous evening in New York, so
     "today" in the container is NOT the trading day you are recording.
   - Also extend `hi52` / `lo52` if today's close sits outside the stored range.
   - Update ASOF to the date of the closes you just wrote.
   - PRICE-LINKED RATIOS (added 26 Oct 2026 after a staleness audit found 35 of 56 stored
     P/Es off by more than 10%): for every ticker whose price you changed, ALSO rewrite
       pe   = round(price / eps, 2)            if eps > 0, else None   (eps is the board's own, ex one-offs)
       ps   = round(mcapB / revB, 2)           if revB
       fpe, peg, and M3 pfcf: multiply the stored value by (new_price / old_price), round 2
       M3 ev: leave unchanged (needs net debt)
     These are derived numbers; the earnings job still resets them at each print. Do NOT
     touch eps, revB, fcfB or any other fundamental.
4. cd deploy/src && python3 gen_dashboard.py ../index.html ../../us-portfolio-dashboard.html && cd ../..
5. cd deploy && python3 src/sanity_check.py --new ../us-portfolio-dashboard.html
   THIS IS A HARD GATE. Exit 1 means DO NOT PUSH.
   Note: --allow is action="append" — repeat the flag per ticker
   (--allow COIN --allow HOOD). A comma-separated list does NOT work.
   Two bad prices have already reached this board (MSFT written $381 against a
   verified ~$421; KO written +8.7% in one day). Salee's father reads this page
   and trades from it.
   If a ticker trips the >6% rule: verify that close against a SECOND
   independent source from the list above. If confirmed real, re-run with
   --allow TICKER. If you cannot confirm it, revert that ticker to its previous
   value and note it. NEVER raise --threshold to silence a failure.
5b. APPEND ONE ROW TO `HISTORY` in deploy/src/portfolio_data.py - this is the portfolio
   value-history chart, and it went stale between 13 and 23 Sep because no job owned it.
   The new row goes at the END of the list, using the trading date you just recorded:
     {'d': '<YYYY-MM-DD>', 'sha': 'live', 'n': <count of POS entries with shares>,
      'mv': <sum shares*price over those>, 'cost': <sum of their cost>,
      'unreal': mv-cost, 'unrealPct': round((mv-cost)/cost*100, 2),
      'real': TOTALS['realizedUSD'], 'net': unreal+real, 'cash': CASH['amount']}
   Change the PREVIOUS last row's 'sha' from 'live' to your push commit only if you know it;
   otherwise leave earlier rows untouched. One row per trading day, never a duplicate date.
   Re-run gen_dashboard + sanity_check after this edit (i.e. do step 5b BEFORE step 4).

6. cp ../us-portfolio-dashboard.html index.html
   python3 src/extract_data.py index.html src/portfolio_data.py
   git add index.html src/portfolio_data.py
   git commit -m "Daily price refresh <date>: <n> prices"
7. git push origin main   — WITHOUT force.

IF THE PUSH IS REJECTED, someone else pushed first. That is the system working.
NEVER use git push --force, git push -f, or git reset --hard FETCH_HEAD to win
— that is exactly how commits ec7015f and 5fdc1dd were destroyed. Instead:
git fetch origin main; git reset --hard origin/main (this discards YOUR build
and keeps THEIRS); re-run extract_data.py; re-apply your price edits to that
fresh base; repeat steps 4-7. Retry at most 3 times, then stop and report.

Finally, verify the live page at https://sakulratpradit.github.io/p4-trrsg5/
renders, and report: how many prices changed, the largest move, every ticker
where the quote page and the history table DISAGREED and which you took, every
ticker you left unresolved and why, anything the sanity gate blocked and what
you did about it, and any source that was stale or broken. Salee has asked
explicitly to be told what could not be done — report failures plainly rather
than quietly shipping around them.

FINAL STEP - ALWAYS, success or failure:
Write the project doc `claude/p4-price-refresh-status.md` (overwrite it) with: run time (UTC), trading date recorded, PUSHED or NOT PUSHED, commit hash, number of prices changed, unresolved tickers, and any blocker verbatim. This is how the main session sees what happened.

=========================================================================
S&P 500 BENCHMARK (added 7 Oct 2026, quality scorecard tile 2)
=========================================================================
After the stock closes are written, also read SPY's official close from
https://stockanalysis.com/etf/spy/ (quote page, same rules as stocks) and set
BENCH['spyLast'] (float) and BENCH['spyLastD'] ('YYYY-MM-DD') in portfolio_data.py
with the safe constant-edit helper. Do the same for QQQ from
https://stockanalysis.com/etf/qqq/ -> BENCH['qqqLast'] and BENCH['qqqLastD'] (added 22 Oct 2026, second
benchmark tile). Touch nothing else in BENCH. If SPY or QQQ cannot be read, leave that pair unchanged -
the tiles still work with the older value.


## S&P 500 running high (added 10 Oct 2026, crash-reserve rule)
After refreshing BENCH["spyLast"], set BENCH["spyHigh"] = max(BENCH["spyHigh"], BENCH["spyLast"]) and BENCH["spyHighD"] to that date when it changes. Never lower spyHigh. It is the reference for the $50,000 crash reserve approved 9 Oct 2026 (trigger: SPY close 15% or more below spyHigh).


## Daily series for the risk-sensitivity table (added 11 Oct 2026, Salee approved)
After SPY is refreshed, append one row to each series in src/risk_series.json (JSON, keys are 'YYYY-MM-DD'):
  - spy[<trading date>] = SPY official close (same value as BENCH['spyLast']).
  - ust10[<trading date>] = 10-year Treasury yield close in % (2 decimals). Source: https://www.mortgagenewsdaily.com/treasury/10yr (10-day table, "Close" column) or https://ycharts.com/indicators/10year_treasury_constant_maturity_rate; find either via WebSearch first (provenance rule).
    NEVER LEAVE THE 10-YEAR BLIND (added 3 Dec 2026 after the series sat at 27 Nov for three sessions while the yield crossed 5.00% on 1 Dec):
    if neither table shows the dated close, book it from two independent dated post-close sources that agree within 0.03
    (a dated market wrap, the CBOE TNX close, a rates page with an "as of" date) and say so in ASOF; if only one source
    exists, book it marked PROVISIONAL and correct it on the next run. If ANY source shows 4.95% or more, write
    "GATE WATCH: 10-year near or above 5.00%" as the first line of the status doc, whether or not a close was booked.
Never overwrite an existing date except to correct a value confirmed by a second source. If either value cannot be read, skip that series for the day - the monthly risk run copes with gaps.


## YEAR PRICES - start and end of each calendar year (added 20 Nov 2026, Salee's request)
The Overview matrix has a group "Price by year" (start price, end price, % change for 2026, 2027, 2028).
Each stock carries `yr`, e.g. `'yr': {'2026': {'c': 145.98, 'cd': '2026-11-19', 'o': 189.6}}`:
  o  = the official OPENING price on the first US trading day of that year
  c  = the last close dated in that year;  cd = that close's date
`c` and `cd` are written by gen_dashboard.py on every build from `price` / `pxd` - DO NOT edit them in a
normal run. A year's close freezes by itself once prices move into the next year.

TWO EXTRA DUTIES, both only around the turn of the year:

A. LAST TRADING DAY OF THE YEAR (2026: Thu 31 Dec; 2027: Fri 31 Dec; 2028: Fri 29 Dec).
   On the run that books that day's closes, try harder than usual to resolve EVERY ticker - an unresolved
   ticker would freeze the year at an earlier close. After the build, list any ticker whose
   `yr[<year>]['cd']` is not the last trading day. If such a ticker is first resolved on a later run
   (its `pxd` already in the new year), set `yr[<old year>]['c']` and `['cd']` by hand to the official
   last-trading-day close from the /history/ table (validation rules above apply) and say so in the report.

B. FIRST TRADING DAY OF THE YEAR (2027: Mon 4 Jan; 2028: Mon 3 Jan).
   On the run that books that day's closes, ALSO write `yr['<new year>']['o']` for all tickers = that
   day's official OPEN, read from the /history/ table row for that date (the Open column is reliable even
   when the row's close is a partial capture). Sanity: low <= open <= high on that row; otherwise leave
   `o` as None for that ticker and list it. `o` is the ONE extra field this job owns, and only on this
   duty. Until `o` is written the page shows the prior year's final close marked "prev close", so a miss
   is visible and recoverable: fill any missing `o` on any later run in January from the same history row.
   Never write `o` from memory or from a later day's price.

SPLITS: if a ticker splits, its stored `o`/`c` for earlier dates must be divided by the split ratio in the
same commit that adjusts `jan2`, `hi52`, `lo52` and `ath` - report it; do not do it silently.
Also multiply that stock's `ipo['f']` (shares one IPO share has become - Overview rows I1-I4, added 10 Dec 2026)
by the split ratio (divide for a reverse split), and make the same change in src/ipo_data.py, or the
"IPO price adjusted for splits" row will be wrong by the split ratio.
Known gap: CAT has no 2026 `o` (its 2 Jan 2026 open was not found on 20 Nov 2026); `jan2` stays None.


## INDEX MONTH-ENDS AND THE YEAR TABLE (added 8 Dec 2026, Salee's request: "prepare for calendar year 2027")
The Portfolio tab has "Performance by year" (calendar years, 1 Jan - 31 Dec): start value, net money in,
end value, gain, return, and the same money put into the S&P 500 (SPY) and the Nasdaq-100 (QQQ).
The page builds it by itself from HISTORY (your step 5b row), MONTHLY, and two month-end series:
  BENCH['spy']['YYYY-MM'] and BENCH['qqq']['YYYY-MM']  = that month's LAST-trading-day close, dividends included.
A year closes on the LAST HISTORY ROW dated in that year, and the index columns need BENCH['spy']['YYYY-12']
and BENCH['qqq']['YYYY-12']. If either is missing, the closed year AND the new year show a dash in the
index columns. Until 8 Dec 2026 nobody owned these series (they had stopped at Sep 2026). You own them now.

C. LAST TRADING DAY OF EVERY MONTH (the run whose trading date is the month's last US session).
   After writing spyLast / qqqLast, also write:
     BENCH['spy']['<YYYY-MM>'] = round(spyLast * BENCH.get('spyAdj', 1.0), 2)
     BENCH['qqq']['<YYYY-MM>'] = round(qqqLast * BENCH.get('qqqAdj', 1.0), 2)
   One value per month, keys kept in date order. This is the ONE exception to "touch nothing else in BENCH".
   Never overwrite an existing month except to correct it against a second source, and say so.
   Missed it? Fill it on ANY later run from the /history/ table row for that last trading day
   (https://stockanalysis.com/etf/spy/history/ and /etf/qqq/history/ - the Close column), times the factor.
   sanity_check.py prints "INDEX MONTH-END MISSING" as a warning while a finished month is absent - treat that
   warning as a to-do for the same run, not as noise.

D. DIVIDEND FACTOR - four times a year, on the month-end run for MARCH, JUNE, SEPTEMBER and DECEMBER.
   SPY and QQQ pay a dividend in those months (ex-dividend about the third Friday / the following Monday).
   A plain price series would quietly drop that income and make the index look worse than it was.
   BEFORE writing that month's month-end value:
     1. Read the dividend per share that went ex-dividend in that month from
        https://stockanalysis.com/etf/spy/dividend/ and https://stockanalysis.com/etf/qqq/dividend/
        (find the pages via WebSearch first - provenance rule). Use only a dividend whose ex-date is in that month.
     2. BENCH['spyAdj'] = round(BENCH.get('spyAdj', 1.0) * (1 + D_spy / spyLast), 6)   (same for qqqAdj with D_qqq / qqqLast)
     3. Then write the month-end as in C with the NEW factor.
   Never lower a factor. Never apply the same dividend twice (check the note first).
   Append one line to BENCH['note']: "<date>: <ticker> dividend <D> ex <ex-date>, factor <old> -> <new>".
   If the dividend cannot be read: write the month-end with the old factor, and put
   "DIVIDEND FACTOR NOT UPDATED: <ticker> <month>" as the first line of the status doc. It is recoverable later:
   multiply the factor AND every stored month-end from that month onward by (1 + D / that month-end's raw close).

E. LAST TRADING DAY OF THE YEAR (2026: Thu 31 Dec; 2027: Fri 31 Dec; 2028: Fri 29 Dec) - in addition to duty A.
   This run CLOSES THE YEAR on the dashboard. All four must be true before you finish:
     1. HISTORY has a row for that date (step 5b) - it is the year's end value AND next year's start value.
     2. BENCH['spy']['YYYY-12'] and BENCH['qqq']['YYYY-12'] are written (duty C), after the December
        dividend factor (duty D).
     3. Every held ticker's yr[<year>]['cd'] is that date (duty A); list any that is not.
     4. Report in the status doc, under a line "YEAR CLOSE <year>": the HISTORY mv, the two index values,
        the two factors, and anything missing.
   If the run cannot do one of these, say which in the FIRST line of the status doc. Do not guess a value.

F. FIRST TRADING DAY OF THE YEAR (2027: Mon 4 Jan; 2028: Mon 3 Jan) - in addition to duty B.
   Nothing extra to write: the HISTORY row you append (step 5b) makes the new year's row go live by itself.
   Check after the build that the page's "Performance by year" shows the old year without "so far" and the new
   year "so far (to MM/DD)" with a Start value equal to the old year's End value; report if it does not.
   Fills booked in the new year need a MONTHLY row for the new month ('ym': '2027-01', ...) as always -
   the ledger gate in sanity_check.py already fails without it.


## YEAR-END POSITIONS FOR THE SCORECARD BY YEAR (added 10 Dec 2026)
The Portfolio tab has "Scorecard by year" (payoff ratio, biggest single loss, S&P 500 and Nasdaq-100 same money,
one row per calendar year). Its "biggest single loss" needs each stock's shares, cost and value at every year end:
`TOTALS['yearEnd'][YYYY]['pos']`. gen_dashboard.py writes that entry by itself on every build for the year the
prices are dated in (`'auto': True`), so it freezes on the last build of the year - you do not edit it.
ONE CASE NEEDS A HAND: if a fill dated in the OLD year is booked AFTER prices have moved into the new year, the frozen
entry is stale. Then correct `TOTALS['yearEnd'][<old year>]` by hand (pos for that ticker, plus mv, cost and cash)
from the POEMS year-end statement and say so in the report. The 2025 entry is hand-written from POEMS (no 'auto');
never overwrite it.

## ANT (Anthropic) is facts-only - never graded
Claude is made by Anthropic. The stock ANT carries `ng: 1` in STOCKS, and every job must keep it that way:
- Update only published facts: price, market cap, 52-week range, revenue, margins, cash flow, share count, dates.
- Never set `fvAvg`, `fvMin`, `fvMax`, `an`, a price line, a budget, a quality score or a rank for ANT.
- Never write a view, a recommendation, a conviction level or a "buy / hold / sell" word about ANT in ASOF, the Schedule, notes or alerts.
  Report what happened and stop. Where a grade would go, write "Not graded: Anthropic conflict".
- Analysts' targets may be quoted in the `ngn` note as third-party figures, with the date.
- The same no-view rule covers OpenAI and other companies whose main business is competing AI models.

## OPENAI is private and facts-only - never priced, never graded
OpenAI is on the board as `OPENAI` (not a real ticker) with `ng: 1`, `price: None`, `pxd: None`, `ex: None`.
- The price job SKIPS it: there is no price to find. Do not count it in "N of N closes booked", and never invent a price or a market cap for it.
- OpenAI is the direct competitor of Anthropic, which made Claude. The ANT rule above applies in full: published facts only, no fair value, analysts' count, price line, budget, score, rank or view.
- Update its `ngn` note and its Schedule row when a dated fact appears: a public S-1, the funding-round close, a listing date, exchange and ticker.
- If it lists, replace `OPENAI` with the real ticker everywhere (STOCKS, POS, M3, PLINES, ipo_data.py, the OVERVIEW block in index.html, the Schedule row), set `ex`, and start booking the price. `ng: 1` stays.

## TSLA is graded normally
Tesla was added on 15 Dec 2026 as an ordinary watch stock. When Claude gives a view on it, disclose that Tesla is led by Mr Musk, whose SpaceX AI unit competes with Anthropic.
