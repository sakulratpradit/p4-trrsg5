# P4 price-refresh status

GATE WATCH: 10-year near or above 5.00% (ust10 2026-12-28 booked 5.03 — TheStreet Pro Dec-28 wrap, 4:43 PM EST update, "little changed at 5.03%" as of 4 p.m. + mortgagenewsdaily post-close ticker 5.026 crawled 17:58 ET; two dated sources within 0.03)

- Run time (UTC): 2026-12-29 ~00:30 (Tue 00:30 UTC run)
- Trading date recorded: **2026-12-28** (Mon; first full session after the Christmas break)
- Status: **PUSHED** — commit `41a3da5` (e973fee → 41a3da5, fast-forward, no force; remote main confirmed at 41a3da5 via ls-remote; pushed index.html byte-identical to the locally sanity-checked build)
- Prices changed: **65 of 65** (every ticker resolved, each from a page stamped Dec 28 whose stated or implied previous close ties the board's own 24-Dec close). SPY 738.58 and QQQ 678.67 booked 2026-12-28 (prevs 740.23 / 680.84 tie); spyHigh unchanged 779.09. risk_series: spy 738.58, ust10 5.03 for 2026-12-28. HISTORY 12-28 row appended (n 36, mv 766,440.44, cost 763,111.29, unreal +3,329.15, cash 1,991.38 per 27-Dec POEMS recon); 12-24 row sha marked e973fee. hi52 extended: ANET 234.54→234.69, FTNT 202.14→202.79.
- Largest moves: ASML +4.28%, RKLB −3.95%, LRCX +3.84%, HOOD −3.67%, AVAV −3.52%, TER +3.50%. No mover ≥6%; sanity gate PASS first run, no --allow needed.
- Sources (primary stockanalysis.com quote pages served stale stored copies again — NVDA quote stamped Dec 24, history page captured intraday 2:29 PM ET with a partial Dec-28 row, close=high on low volume — so closes came from dated post-close pages, cache-lottery per URL): stocktitan "Regular close December 28, 2026" (39 names incl. NVDA 141.85, GOOGL 290.16, AVGO 404.12, TSLA 385.83); schwab.wallst.com research "As of 4:00pm ET, 12/28/2026" (15 names incl. AMZN 274.04, ASML 1402.11, HOOD 73.83, CIEN 266.31); foxbusiness "Closed Market Dec 28" (9 names incl. MSFT 463.73, META 729.11, ANT 154.16); benzinga "At close Dec 28 4:00 PM EST" (TSM 348.03); stockanalysis quote, live copy, "At close: Dec 28, 2026, 4:00 PM EST" (PANW 500.11).
- Quote page vs other-source disagreements (and which was taken):
  - GLW: schwab 4:00pm close 107.07 (prev 107.11 ties exactly) taken over a fox print of 107.06 stamped 3:35 PM EDT (intraday stamp — rejected).
  - MU: fox and schwab agree Dec-28 close 746.26, but BOTH state the Dec-24 previous close as 760.04 vs the board's stocktitan-sourced 760.19 (15-cent half-day print discrepancy from the Christmas Eve 1:00 PM close). Close booked 746.26 (two sources agree); the historical 12-24 value was left as booked.
  - GE: appears 0.47 "too high" vs schwab's stated prev — GE's $0.47 quarterly dividend went ex on Dec 28 (geaerospace.com / marketbeat); schwab's change (−0.42) is vs the div-adjusted prev 359.65. Close booked 359.23; raw move vs board −0.25%.
- Unresolved tickers: **none**.
- ANT facts-only honoured: price/mcapB/pxd updated (−1.84%), no view, no grade, derived ratios recomputed arithmetically only.
- Sanity gate: PASS (exit 0), threshold 6%, no allows, no warnings blocking.
- Live page check: https://sakulratpradit.github.io/p4-trrsg5/ could NOT be opened from this sandbox (proxy rejects github.io with 403; WebFetch provenance also unsatisfiable — same limitation the 25/26-Dec runs logged). Remote main verified at the pushed commit and index.html byte-identical to the sanity-checked build; eyes-on confirmation of the rendered page remains outstanding.
- Blockers verbatim: "sakulratpradit.github.io:443 — connect_rejected, HTTP 403 (this session's network settings don't allow this host)"
- Next runs:
  1. Thu 31 Dec 2026 is the LAST TRADING DAY OF THE YEAR — the run booking it (Fri 1 Jan 00:30 UTC) fires duties A (resolve every ticker), C (Dec month-ends for SPY/QQQ), D (December dividend factor BEFORE the month-end value), and E (YEAR CLOSE checklist). Tue 29 Dec and Wed 30 Dec closes are booked by the Wed/Thu 00:30 runs first.
  2. Mon 4 Jan 2027: duty B/F (write yr['2027']['o'] opens from history-table rows; the HISTORY row makes the new year live).
  3. Source note for the next run: schwab.wallst.com /research/Public/Stocks/Summary?symbol=X (and its case/path variants — each variant is a separate cache key) and stocktitan /overview/X vs /company/X variants were the reliable post-close routes tonight; google finance is unusable (bot checks / months-old copies).
