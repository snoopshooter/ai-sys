=== DATA PS-MAIN-T-0005 adobe-stock-count row 25 (DR-0033) ===

Collected: 2026-11-14
Collector: data-collection subagent (observe and record only; no judgments, scores or recommendations)
Tool: built-in browser pane on the Principal's computer (mcp__remote-devices__Claude_Browser__*), single tab (tabId "seed")
Session start: 2026-11-14 21:13:33 +02:00
Clock source: the session's current-time tool (Principal's time zone, UTC+02:00), read right after each results page was read. No browser/page clock was read.
Sign-in state: logged out for the whole session ("Sign in" button present in the header on the homepage and on both results pages; never signed in or out).
Reference method: projects/PS-MAIN/runs/PS-MAIN-T-0005__adobe-stock-counts__2026-11-14.md

## Method actually used
1. Opened https://stock.adobe.com in the built-in browser. The page loaded at https://stock.adobe.com/ with html lang = en-US and English UI; no locale redirect occurred, so the footer "Change region" control was not used.
2. For each query: on the homepage (https://stock.adobe.com/), clicked the homepage search box ("Search our full collection of images and HD & 4K stock videos"), typed the query exactly as listed (lowercase, no quotes) via keyboard input, pressed Enter.
3. Waited about 4 seconds, then read from the results page: the H1 result line, the page URL, html lang, and the value of the header search box (input name "k") to check that the page's query matched the typed query.
4. No filters were added, asset type stayed "All" (result line ends "in all"), sort was left at its default. The filter panel was not opened in this session; neither results URL carried filter or order parameters.
5. Ran row 25 first, then navigated back to the homepage and re-ran row 1 the same way.

## Deviations
- D1: The browser pane already had a tab (tabId "seed") at stock.adobe.com; opening https://stock.adobe.com reused that tab rather than creating a new one. One other pre-existing tab in the pane was not touched.
- D2: The search box was focused with a mouse click (element reference) for both queries, as in row 1 of the reference run (not by page script as in the reference run's rows 2-24, D3 there).
- D3: The header search box value and H1 were read with a page script (read only); nothing on the page was changed by script.
- D4: The Browser pane was reported as hidden on the Principal's screen during the session.

## Typed-vs-shown query check
For both queries, the H1 result line and the header search box (input "k") showed the same query as typed. No mismatches to flag.

## Results

| Row | Query | Result line (verbatim) | URL | Time (+02:00) |
|---|---|---|---|---|
| 25 | valentines day | 14,086,179 results for valentines day in all | https://stock.adobe.com/search?k=valentines+day&search_type=usertyped | 2026-11-14 21:14:14 |
| 1 (re-run) | surreal food | 228,409 results for surreal food in all | https://stock.adobe.com/search?k=surreal+food&search_type=usertyped | 2026-11-14 21:14:46 |

Recorded value for row 1 in the reference run (16:29-16:39 +02:00, same date): "228,402 results for surreal food in all".

=== END DATA ===
