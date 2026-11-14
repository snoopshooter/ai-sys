=== DATA PS-MAIN-T-0005 adobe-stock-counts (DR-0026) ===

Collected: 2026-11-14 (all rows)
Collector: data-collection subagent (observe and record only; no judgments, scores or recommendations)
Tool: built-in browser pane on the Principal's computer (mcp__remote-devices__Claude_Browser__*), single tab
Session start: 2026-11-14 16:29:34 +02:00
Part A end (after row-1 re-run): 2026-11-14 16:39:02 +02:00
Clock source: the session's current-time tool (Principal's time zone, UTC+02:00). No browser/page clock was read; times per row were not captured individually.
Sign-in state: logged out for the whole session ("Sign in" button visible in the header; never signed in or out).

## Method actually used
1. Opened https://stock.adobe.com in the built-in browser (site access for stock.adobe.com granted via request_access, scope "site").
2. For each row: navigated to https://stock.adobe.com (homepage, html lang = en-US, search type "All"), put keyboard focus in the homepage search box ("Search our full collection of images and HD & 4K stock videos"), typed the query exactly as listed (lowercase, no quotes) via keyboard input, pressed Enter.
3. Waited about 4 seconds, then read from the results page: the H1 result line, the page URL, and the value shown in the header search box (to check that the page's query matched the typed query).
4. No filters were added, asset type stayed "All", sort was left at its default ("Relevance").
5. After row 24, re-ran row 1 the same way.

## Default filter state observed (not changed)
Filter panel opened once on the row-1 results page, read only (panel open/close is a view toggle; no filter value was changed):
- Asset type: All (selected)
- Price: All
- Background: All
- Generative AI: All (selected); "Generative AI Only" and "Exclude Generative AI" not selected
- Orientation: All; People: All; Usage Rights: All (Commercial Use / Editorial Use not selected)
- Undiscovered Content, Local Artists, Copy Space: not selected
- Sort by: Relevance

## Deviations
- D1: The first load of https://stock.adobe.com was reported by the browser as served with HTTP status 403 and then showed the site redirected to the Ukrainian locale (https://stock.adobe.com/ua). To meet "English (US)", used the footer "Change region" control, picked "United States" (link /?locale=en_US). Every later homepage load showed html lang en-US and English UI, with no locale parameter in the URL.
- D2: Row 2 was first run from the header search box on the row-1 results page instead of from the homepage. That run gave "1,610,387 results for happy mothers day in all" with a long URL carrying explicit default filter parameters (https://stock.adobe.com/search?filters%5Bcontent_type%3Aphoto%5D=1&filters%5Bcontent_type%3Aillustration%5D=1&filters%5Bcontent_type%3Azip_vector%5D=1&filters%5Bcontent_type%3Avideo%5D=1&filters%5Bcontent_type%3Atemplate%5D=1&filters%5Bcontent_type%3A3d%5D=1&filters%5Bcontent_type%3Aaudio%5D=0&filters%5Binclude_stock_enterprise%5D=0&filters%5Bis_editorial%5D=0&filters%5Bcontent_type%3Aimage%5D=1&filters%5Bfree_collection%5D=0&k=happy+mothers+day&order=relevance&search_page=1&search_type=usertyped&acp=&aco=happy+mothers+day&get_facets=1). Row 2 was then re-run from the homepage per the method; the table records the homepage run (same count).
- D3: Row 1 (first run): the search box was focused with a mouse click. Rows 2-24 and the row-1 re-run: the search box was focused by a page script (element focus) right after the homepage loaded; the query itself was still typed by keyboard input and run with Enter.
- D4: During row 4 (food flatlay) the browser reported that the page wrote to the computer's OS clipboard during the synthetic input. Nothing was copied on purpose; the Principal may want to check the clipboard before pasting.
- D5: Per-row timestamps were not captured; only session start/end times are available (see header).

## Typed-vs-shown query check
For all 24 rows and the re-run, the result line and the header search box showed the same query as typed. No mismatches to flag.

## Results

| Row | Query | Result line (verbatim) | URL | Notes |
|---|---|---|---|---|
| 1 | surreal food | 228,402 results for surreal food in all | https://stock.adobe.com/search?k=surreal+food&search_type=usertyped | Logged out; filter defaults read here (see above) |
| 2 | happy mothers day | 1,610,387 results for happy mothers day in all | https://stock.adobe.com/search?k=happy+mothers+day&search_type=usertyped | Homepage run; see D2 for the earlier header-box run (same count) |
| 3 | vertical indoor farming | 108,100 results for vertical indoor farming in all | https://stock.adobe.com/search?k=vertical+indoor+farming&search_type=usertyped | |
| 4 | food flatlay | 567,280 results for food flatlay in all | https://stock.adobe.com/search?k=food+flatlay&search_type=usertyped | Clipboard note, see D4 |
| 5 | abstract gradient background | 15,454,703 results for abstract gradient background in all | https://stock.adobe.com/search?k=abstract+gradient+background&search_type=usertyped | |
| 6 | easter eggs background | 2,612,325 results for easter eggs background in all | https://stock.adobe.com/search?k=easter+eggs+background&search_type=usertyped | |
| 7 | serum mockup | 233,493 results for serum mockup in all | https://stock.adobe.com/search?k=serum+mockup&search_type=usertyped | |
| 8 | multi generational | 18,046 results for multi generational in all | https://stock.adobe.com/search?k=multi+generational&search_type=usertyped | |
| 9 | earth day | 1,747,888 results for earth day in all | https://stock.adobe.com/search?k=earth+day&search_type=usertyped | |
| 10 | heat pump | 107,412 results for heat pump in all | https://stock.adobe.com/search?k=heat+pump&search_type=usertyped | |
| 11 | telehealth | 141,960 results for telehealth in all | https://stock.adobe.com/search?k=telehealth&search_type=usertyped | |
| 12 | st patricks day background | 356,157 results for st patricks day background in all | https://stock.adobe.com/search?k=st+patricks+day+background&search_type=usertyped | |
| 13 | graduation cap | 912,849 results for graduation cap in all | https://stock.adobe.com/search?k=graduation+cap&search_type=usertyped | |
| 14 | tax time | 105,408 results for tax time in all | https://stock.adobe.com/search?k=tax+time&search_type=usertyped | |
| 15 | ai worker | 411,841 results for ai worker in all | https://stock.adobe.com/search?k=ai+worker&search_type=usertyped | |
| 16 | eid al fitr | 1,519,616 results for eid al fitr in all | https://stock.adobe.com/search?k=eid+al+fitr&search_type=usertyped | |
| 17 | spring cleaning | 2,132,112 results for spring cleaning in all | https://stock.adobe.com/search?k=spring+cleaning&search_type=usertyped | |
| 18 | seedling | 2,026,303 results for seedling in all | https://stock.adobe.com/search?k=seedling&search_type=usertyped | |
| 19 | pet at home | 2,679,430 results for pet at home in all | https://stock.adobe.com/search?k=pet+at+home&search_type=usertyped | |
| 20 | cybersecurity | 2,604,255 results for cybersecurity in all | https://stock.adobe.com/search?k=cybersecurity&search_type=usertyped | |
| 21 | happy holi | 241,261 results for happy holi in all | https://stock.adobe.com/search?k=happy+holi&search_type=usertyped | |
| 22 | vacation beach | 15,290,136 results for vacation beach in all | https://stock.adobe.com/search?k=vacation+beach&search_type=usertyped | |
| 23 | cozy room | 7,069,274 results for cozy room in all | https://stock.adobe.com/search?k=cozy+room&search_type=usertyped | |
| 24 | business team | 7,391,691 results for business team in all | https://stock.adobe.com/search?k=business+team&search_type=usertyped | |

## Row-1 re-run

| Run | Query | Result line (verbatim) | URL | Notes |
|---|---|---|---|---|
| First (start of session) | surreal food | 228,402 results for surreal food in all | https://stock.adobe.com/search?k=surreal+food&search_type=usertyped | Search box focused by mouse click |
| Re-run (after row 24) | surreal food | 228,402 results for surreal food in all | https://stock.adobe.com/search?k=surreal+food&search_type=usertyped | Logged out; search box focused by page script (D3) |

=== END DATA ===
