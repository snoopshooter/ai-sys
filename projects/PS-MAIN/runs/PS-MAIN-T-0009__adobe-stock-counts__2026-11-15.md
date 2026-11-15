=== DATA PS-MAIN-T-0009 adobe-stock-counts (DR-0026, DR-0037) ===

Collected: 2026-11-15 (all 45 plan queries and both reference runs, one session)
Collector: data-collection subagent (observe and record only; no judgments, scores or recommendations)
Tool: built-in browser pane on the Principal's computer (mcp__remote-devices__Claude_Browser__*), own tab (tab-8)
Clock source: the session's current-time tool (Principal's time zone, UTC+02:00)
Session (read-only navigation method): 2026-11-15 09:54:00 (equivalence check) to 10:01:16 +02:00
Sign-in state: logged out throughout ("Sign in" button present on every results page; never signed in or out)
Locale: homepage checked at session start (2026-11-15 09:48): https://stock.adobe.com/, html lang en-US, English UI, no redirect, so no "Change region" switch was needed. Every results page showed English UI; no locale parameter in any URL.

## Method actually used
Method changed mid-day on ORCH-PS-MAIN instruction (approval prompts from click/type actions); see D2 and D3.
1. Equivalence check (before the measured session): compared the `surreal food` count from a typed homepage search (click search box, type, Enter) with the count from loading the same results URL directly. Result below: equal, so the run went ahead.
2. For each of the 45 plan queries, in plan-table order (rows 1-21, then confirmatory rows 5, 23, 24), with `surreal food` first and again last: navigated tab-8 directly to https://stock.adobe.com/search?k=<query, spaces as +>&search_type=usertyped (the URL form the typed searches produced). No clicking and no typing.
3. On each results page: read the result line with get_page_text (page <main> text). Also read via find the sort control (combobox "Relevance") and the header "Sign in" button. Recorded the result line word for word, the page URL, and the clock-tool time.
4. Time = clock-tool reading taken right after that page's result was captured, before the next navigation. Readings are about 8-10 s apart.
5. Asset type All, no filters, default sort: every result line ends "in all". The sort combobox showed "Relevance" on every page. Every URL carried only the `k` and `search_type` parameters (no filter parameters). See D5.

## Equivalence check (surreal food)
| Way | Result line (verbatim) | URL | Time |
|---|---|---|---|
| Typed search from homepage (click box, type `surreal food`, Enter) | 228,419 results for surreal food in all | https://stock.adobe.com/search?k=surreal+food&search_type=usertyped | 2026-11-15 09:49:14 +02:00 (clock read just after) |
| Direct navigation to the URL | 228,419 results for surreal food in all | https://stock.adobe.com/search?k=surreal+food&search_type=usertyped | 2026-11-15 09:54:00 +02:00 |
Outcome: counts match (228,419 = 228,419); the read-only method went ahead.

## Deviations
- D1 (restart): A first session on 2026-11-14 (typed-search method, from 21:48 +02:00) stopped after 5 queries when the usage limit hit. ORCH-PS-MAIN then asked for a fresh session the next morning with all 45 queries. No file was written for 2026-11-14. Those 5 typed results, for the record only: surreal food 228,409 (21:49:11); surreal still life 158,869 (21:49:49); conceptual still life 183,996 (21:50:16); mothers day 2,931,890 (21:50:36); vertical farming 536,362 (no clock reading). URLs were of the form above.
- D2 (typed session stopped): The 2026-11-15 session began with the typed-search protocol (homepage, click search box, type, Enter) and ran 13 queries, 09:48:37-09:54. ORCH-PS-MAIN then switched the method to read-only navigation because the Principal was getting repeated approval prompts. The 13 typed results are kept in the appendix, not in the results table. Per instruction, the list was restarted from the top so that every row's set comes from the one read-only session.
- D3 (method change): Search box click/type/Enter replaced by direct navigation to the results URL. Homepage step dropped for each query (locale was checked on the homepage at session start).
- D4 (displayed-query check): The read-only tools do not expose the header search box's value (find/read_page show only its placeholder "Search"). The displayed-vs-requested query check therefore used the query text in the result line ("… results for <query> in all"), backed up by the page title. In the typed runs (appendix) the header box value was also read and matched.
- D5 (filter panel): The filter panel was not opened (that needs a click). Its controls are not in the accessibility tree while it is closed. Default state rests on what could be read: "in all", sort combobox "Relevance", and no filter parameters in any URL. (The T-0005 run read the full default filter panel on 2026-11-14.)
- D6 (tab): On 2026-11-14, preview_start did not open a new tab. It navigated the existing tab "seed" (already on stock.adobe.com) to the stock.adobe.com homepage. After that a separate tab (tab-8) was opened with tabs_create and only tab-8 was used. The "seed" tab was not touched again. Other tabs were left alone.
- D7 (clipboard): During typed run T10 (`food top view`, appendix) the browser reported that the page wrote to the computer's OS clipboard during synthetic input. Nothing was copied on purpose. No such report came during the read-only session.
- D8 (time): One clock reading per query, taken right after the result was captured (method step 4). Typed run T13 has no clock reading of its own.

## Results (read-only navigation session, 2026-11-15)
| Run | Plan row | Query | Result line (verbatim) | URL | Time (+02:00) | Match y/n |
|---|---|---|---|---|---|---|
| 1 | 1 (first reference run) | surreal food | 228,419 results for surreal food in all | https://stock.adobe.com/search?k=surreal+food&search_type=usertyped | 09:54:48 | y |
| 2 | 1 | surreal still life | 158,881 results for surreal still life in all | https://stock.adobe.com/search?k=surreal+still+life&search_type=usertyped | 09:54:56 | y |
| 3 | 1 | conceptual still life | 184,032 results for conceptual still life in all | https://stock.adobe.com/search?k=conceptual+still+life&search_type=usertyped | 09:55:04 | y |
| 4 | 2 | mothers day | 2,931,919 results for mothers day in all | https://stock.adobe.com/search?k=mothers+day&search_type=usertyped | 09:55:11 | y |
| 5 | 3 | vertical farming | 536,415 results for vertical farming in all | https://stock.adobe.com/search?k=vertical+farming&search_type=usertyped | 09:55:19 | y |
| 6 | 3 | hydroponics | 357,913 results for hydroponics in all | https://stock.adobe.com/search?k=hydroponics&search_type=usertyped | 09:55:27 | y |
| 7 | 3 | sustainable agriculture | 2,428,515 results for sustainable agriculture in all | https://stock.adobe.com/search?k=sustainable+agriculture&search_type=usertyped | 09:55:36 | y |
| 8 | 4 | food flat lay | 2,615,871 results for food flat lay in all | https://stock.adobe.com/search?k=food+flat+lay&search_type=usertyped | 09:55:44 | y |
| 9 | 4 | food flatlay | 567,404 results for food flatlay in all | https://stock.adobe.com/search?k=food+flatlay&search_type=usertyped | 09:55:52 | y |
| 10 | 4 | food top view | 7,778,401 results for food top view in all | https://stock.adobe.com/search?k=food+top+view&search_type=usertyped | 09:56:00 | y |
| 11 | 6 | easter | 7,881,185 results for easter in all | https://stock.adobe.com/search?k=easter&search_type=usertyped | 09:56:08 | y |
| 12 | 7 | skincare products | 18,264,121 results for skincare products in all | https://stock.adobe.com/search?k=skincare+products&search_type=usertyped | 09:56:17 | y |
| 13 | 7 | cosmetic products | 18,049,735 results for cosmetic products in all | https://stock.adobe.com/search?k=cosmetic+products&search_type=usertyped | 09:56:24 | y |
| 14 | 7 | cosmetic mockup | 1,690,742 results for cosmetic mockup in all | https://stock.adobe.com/search?k=cosmetic+mockup&search_type=usertyped | 09:56:33 | y |
| 15 | 8 | multigenerational family | 64,175 results for multigenerational family in all | https://stock.adobe.com/search?k=multigenerational+family&search_type=usertyped | 09:56:42 | y |
| 16 | 8 | multiracial family | 152,290 results for multiracial family in all | https://stock.adobe.com/search?k=multiracial+family&search_type=usertyped | 09:56:51 | y |
| 17 | 8 | three generations family | 60,279 results for three generations family in all | https://stock.adobe.com/search?k=three+generations+family&search_type=usertyped | 09:57:00 | y |
| 18 | 9 | earth day | 1,747,962 results for earth day in all | https://stock.adobe.com/search?k=earth+day&search_type=usertyped | 09:57:09 | y |
| 19 | 9 | green living | 3,382,279 results for green living in all | https://stock.adobe.com/search?k=green+living&search_type=usertyped | 09:57:17 | y |
| 20 | 9 | sustainable living | 1,665,329 results for sustainable living in all | https://stock.adobe.com/search?k=sustainable+living&search_type=usertyped | 09:57:26 | y |
| 21 | 10 | heat pump | 107,425 results for heat pump in all | https://stock.adobe.com/search?k=heat+pump&search_type=usertyped | 09:57:34 | y |
| 22 | 10 | rooftop solar | 249,664 results for rooftop solar in all | https://stock.adobe.com/search?k=rooftop+solar&search_type=usertyped | 09:57:42 | y |
| 23 | 10 | solar panels house | 440,241 results for solar panels house in all | https://stock.adobe.com/search?k=solar+panels+house&search_type=usertyped | 09:57:50 | y |
| 24 | 11 | telehealth | 141,970 results for telehealth in all | https://stock.adobe.com/search?k=telehealth&search_type=usertyped | 09:57:59 | y |
| 25 | 11 | telemedicine | 260,863 results for telemedicine in all | https://stock.adobe.com/search?k=telemedicine&search_type=usertyped | 09:58:08 | y |
| 26 | 11 | digital health | 2,601,656 results for digital health in all | https://stock.adobe.com/search?k=digital+health&search_type=usertyped | 09:58:17 | y |
| 27 | 12 | st patricks day | 642,396 results for st patricks day in all | https://stock.adobe.com/search?k=st+patricks+day&search_type=usertyped | 09:58:24 | y |
| 28 | 13 | graduation | 1,937,472 results for graduation in all | https://stock.adobe.com/search?k=graduation&search_type=usertyped | 09:58:34 | y |
| 29 | 14 | tax day | 49,406 results for tax day in all | https://stock.adobe.com/search?k=tax+day&search_type=usertyped | 09:58:43 | y |
| 30 | 14 | tax season | 46,084 results for tax season in all | https://stock.adobe.com/search?k=tax+season&search_type=usertyped | 09:58:52 | y |
| 31 | 14 | tax time | 105,410 results for tax time in all | https://stock.adobe.com/search?k=tax+time&search_type=usertyped | 09:59:01 | y |
| 32 | 15 | ai at work | 1,344,497 results for ai at work in all | https://stock.adobe.com/search?k=ai+at+work&search_type=usertyped | 09:59:11 | y |
| 33 | 15 | ai workplace | 375,268 results for ai workplace in all | https://stock.adobe.com/search?k=ai+workplace&search_type=usertyped | 09:59:21 | y |
| 34 | 15 | ai worker | 411,828 results for ai worker in all | https://stock.adobe.com/search?k=ai+worker&search_type=usertyped | 09:59:30 | y |
| 35 | 17 | spring cleaning | 2,132,283 results for spring cleaning in all | https://stock.adobe.com/search?k=spring+cleaning&search_type=usertyped | 09:59:39 | y |
| 36 | 17 | home refresh | 785,467 results for home refresh in all | https://stock.adobe.com/search?k=home+refresh&search_type=usertyped | 09:59:49 | y |
| 37 | 18 | spring gardening | 24,614,082 results for spring gardening in all | https://stock.adobe.com/search?k=spring+gardening&search_type=usertyped | 09:59:58 | y |
| 38 | 18 | seedling | 2,026,479 results for seedling in all | https://stock.adobe.com/search?k=seedling&search_type=usertyped | 10:00:07 | y |
| 39 | 20 | cybersecurity | 2,604,782 results for cybersecurity in all | https://stock.adobe.com/search?k=cybersecurity&search_type=usertyped | 10:00:16 | y |
| 40 | 20 | cyber security | 4,211,261 results for cyber security in all | https://stock.adobe.com/search?k=cyber+security&search_type=usertyped | 10:00:25 | y |
| 41 | 20 | data privacy | 2,508,329 results for data privacy in all | https://stock.adobe.com/search?k=data+privacy&search_type=usertyped | 10:00:33 | y |
| 42 | 21 | holi | 626,262 results for holi in all | https://stock.adobe.com/search?k=holi&search_type=usertyped | 10:00:41 | y |
| 43 | 5 (confirmatory) | iridescent background | 1,573,369 results for iridescent background in all | https://stock.adobe.com/search?k=iridescent+background&search_type=usertyped | 10:00:49 | y |
| 44 | 23 (confirmatory) | cozy interior | 9,950,822 results for cozy interior in all | https://stock.adobe.com/search?k=cozy+interior&search_type=usertyped | 10:00:58 | y |
| 45 | 24 (confirmatory) | hybrid work | 57,153 results for hybrid work in all | https://stock.adobe.com/search?k=hybrid+work&search_type=usertyped | 10:01:08 | y |
| 46 | 1 (last reference run) | surreal food | 228,419 results for surreal food in all | https://stock.adobe.com/search?k=surreal+food&search_type=usertyped | 10:01:16 | y |

Typed-vs-shown query check: all 46 result lines show the requested query. No mismatches to flag.

## Surreal food reference runs
| Run | Result line (verbatim) | URL | Time (+02:00) |
|---|---|---|---|
| First (run 1) | 228,419 results for surreal food in all | https://stock.adobe.com/search?k=surreal+food&search_type=usertyped | 2026-11-15 09:54:48 |
| Last (run 46) | 228,419 results for surreal food in all | https://stock.adobe.com/search?k=surreal+food&search_type=usertyped | 2026-11-15 10:01:16 |
Earlier values from the plan: 228,402 and 228,409 (2026-11-14).

## Appendix: superseded typed-search runs, 2026-11-15 (not part of the results table; see D2)
Protocol: homepage https://stock.adobe.com/ (html lang en-US, logged out). Clicked the search box with the mouse, checked by page script that the empty homepage search box had focus, typed the query by keyboard, pressed Enter, waited 4 s. Read the H1 result line, the URL and the header search box value by page script. The header box matched the typed query in all 13 runs.
| Run | Query | Result line (verbatim) | URL | Time (+02:00) |
|---|---|---|---|---|
| T1 | surreal food | 228,419 results for surreal food in all | https://stock.adobe.com/search?k=surreal+food&search_type=usertyped | 09:49:14 |
| T2 | surreal still life | 158,881 results for surreal still life in all | https://stock.adobe.com/search?k=surreal+still+life&search_type=usertyped | 09:49:33 |
| T3 | conceptual still life | 184,032 results for conceptual still life in all | https://stock.adobe.com/search?k=conceptual+still+life&search_type=usertyped | 09:50:21 |
| T4 | mothers day | 2,931,919 results for mothers day in all | https://stock.adobe.com/search?k=mothers+day&search_type=usertyped | 09:50:41 |
| T5 | vertical farming | 536,415 results for vertical farming in all | https://stock.adobe.com/search?k=vertical+farming&search_type=usertyped | 09:50:58 |
| T6 | hydroponics | 357,913 results for hydroponics in all | https://stock.adobe.com/search?k=hydroponics&search_type=usertyped | 09:51:19 |
| T7 | sustainable agriculture | 2,428,515 results for sustainable agriculture in all | https://stock.adobe.com/search?k=sustainable+agriculture&search_type=usertyped | 09:51:39 |
| T8 | food flat lay | 2,615,871 results for food flat lay in all | https://stock.adobe.com/search?k=food+flat+lay&search_type=usertyped | 09:51:57 |
| T9 | food flatlay | 567,404 results for food flatlay in all | https://stock.adobe.com/search?k=food+flatlay&search_type=usertyped | 09:52:15 |
| T10 | food top view | 7,778,401 results for food top view in all | https://stock.adobe.com/search?k=food+top+view&search_type=usertyped | 09:52:34 (clipboard note, D7) |
| T11 | easter | 7,881,183 results for easter in all | https://stock.adobe.com/search?k=easter&search_type=usertyped | 09:52:52 |
| T12 | skincare products | 18,264,121 results for skincare products in all | https://stock.adobe.com/search?k=skincare+products&search_type=usertyped | 09:53:25 |
| T13 | cosmetic products | 18,049,735 results for cosmetic products in all | https://stock.adobe.com/search?k=cosmetic+products&search_type=usertyped | no own reading (between 09:53:25 and 09:54:00) |
Observation: of the 13 queries run both ways on 2026-11-15, 12 gave the same count both ways. `easter` read 7,881,183 typed (T11) and 7,881,185 by direct navigation (run 11, about 3 minutes later).

=== END DATA ===
