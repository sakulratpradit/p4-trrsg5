# P4 price refresh status

GATE WATCH: 10-year near or above 5.00% — booked close 4.98 (Longbridge NY-close 4.9772 +7.42bp; babypips approx close 4.995); intraday prints 4.97–4.98, babypips says "just under 5%".

- Run time: 2026-12-18 ~00:35–01:45 UTC (00:30 UTC scheduled job)
- Trading date recorded: 2026-12-17 (Thursday)
- PUSHED: yes — commit d415d1f (f5eeda8..d415d1f, fast-forward, no force)
- Prices changed: 49 of 65 tickers, plus SPY 719.14 (+3.30%), QQQ 667.39 (+4.45%), 10Y 4.98; risk_series spy+ust10 2026-12-17 appended; HISTORY row 2026-12-17 appended (mv 758,297.07, unreal −4,814.22 / −0.63%, net +1,449.66)
- Largest move: CRDO +15.66% (107.14); then ALAB +14.66, ARM +12.77, HOOD +12.12, NVDA +11.75, AMD +11.60. 26 moves ≥6%, every one second-sourced and passed with --allow; sanity gate RESULT: PASS.
- hi52 extended: ANT 131.40 → 137.50 (facts only, not graded), ANET 216.74 → 219.67. MU regular close +7.24% booked; its after-hours drop on the Q1 print (−5% to −9%) is NOT booked — the 18-Dec runs pick it up.

## Unresolved — left at Dec-16 closes, pxd 2026-12-16 (03:30 mop-up to re-check), 16 tickers
NFLX SE STRL TSEM BWXT SNDK FN CGNX LHX KTOS AVAV ISRG V PANW — no dated Dec-17 close found (every quote cache tried was pre-close or weeks stale; per-ticker searches surfaced only intraday pieces).
CEG — gurufocus post-close 268.03 +6.4% chain-ties exactly, but the only corroboration is gurufocus's own intraday piece; a >6% move needs an independent second source, so NOT booked per the gate rule.
FSLR — two "close" claims conflict: heygotrade us-stock page "148.21, December 17, 2026 close" vs Robinhood live page 147.00 (session range 142.74–148.25; RH live price may be after-hours-tainted). No third source found; left unchanged — a stale price is recoverable, a wrong one is not.

## Quote page vs history disagreements
None usable this run: stockanalysis.com quote AND history pages served stale stored copies for every name tried (MSFT Dec 14, NVDA Dec 15, PANW/APP/V Dec 4–11, SNDK/NFLX history Dec 4). All booked closes came from dated independent sources chain-tied to the Dec-16 board (fool 5:47 PM ET wrap, thecompanychronicle 4:42 PM ET, 22 gurufocus 16:1x–17:3x ET post-close pieces, unusualwhales close article, quantisnow fresh copies with Dec-16 FAQ ties for CRWD/GEV, marketchameleon dated close for APP, vistapglobal 21:56 UTC wrap re-ties).

## Caveats for the mop-up / next run
- PANW: three variants seen — quantisnow headline 462.82 +1.68%, its FAQ "as of the Dec 17, 2026 close" 465.99, Robinhood live 468.00; session range 451.73–471.33. Resolve with a dated close source.
- Intraday-only brackets collected: STRL 320.57 +7.16% (9:56 AM), SNDK 96.84 +5.25% (2:20 PM, prev 92.01 ties), GEV-intraday 810.39 (11:09 AM; booked close 802.55 from quantisnow), NFLX 59.33 −0.45% (10:36 AM), APP 437.74 −2.34% (10:06 AM, pre-rally; booked close 450.08 marketchameleon).
- TSM 357.07 +7.10% booked from aroundprague.cz close update citing Yahoo (intraday 354.98 +6.47% at 2:50 PM, prev 333.40 printed ties the board) — a cleaner primary print would be welcome.
- GOOGL booked 279.92 +5.23% (fool article text + vistapglobal header); fool's ticker-bar "GOOG 275.29" is share class C, not a conflict.
- Sources stale/broken this run: stockanalysis (all stale), Google Finance (Oct-old caches + bot wall), Schwab cache (intraday 1:55 PM), marketalleys closing tape (client error), swingfolio (client error), gurufocus latest-news feed (stale cache), github.io blocked from the sandbox shell.
- Live page https://sakulratpradit.github.io/p4-trrsg5/ NOT verified this run: the sandbox proxy now rejects sakulratpradit.github.io (HTTP 403) and WebFetch could not establish provenance for it. The push itself is confirmed on origin/main (d415d1f); Pages deploys from main automatically.

## Blockers
None hard. 16 tickers unresolved as listed above — report stands, mop-up to finish.
