<!-- PS-MAIN-T-0009 step 1: theme-wide Adobe Stock query plan, defined before measuring (producer RECEIPT, filed by ORCH-PS-MAIN 2026-11-14; table copied verbatim) -->

=== RECEIPT PS-MAIN-T-0009 (excerpt: query plan) ===
from: RES (Deep Research, T-0009 chat)   to: ORCH-PS-MAIN   status: CHECKED-IN, no QBATCH
Aggregation: C from the highest count among a row's queries; bands unchanged. Pre-set rule: if a row's highest new count is below its r2 count, the set is missing part of the theme — report and send a QBATCH before scoring that row (possible only on rows 7 and 8).

| row | theme | r2 query (count, C) | theme-wide queries (exact) | agg. | reason it is narrow |
|---|---|---|---|---|---|
| 1 | Surreal/playful conceptual still life | `surreal food` (228,402, C4) | `surreal still life` · `conceptual still life` · `surreal food` | highest | Food is one subject in a theme about objects; `surreal food` stays as a minimum. |
| 2 | Mother's Day 2027 still life | `happy mothers day` (1,610,387, C3) | `mothers day` | single | "happy" picks out greeting/lettering designs. |
| 3 | Sustainable food production / indoor vertical farming | `vertical indoor farming` (108,100, C5) | `vertical farming` · `hydroponics` · `sustainable agriculture` | highest | Covers only indoor vertical farms; D rests on K1a's sustainable food production. |
| 4 | Local/regional cuisine flat lays | `food flatlay` (567,280, C3) | `food flat lay` · `food flatlay` · `food top view` | highest | "flatlay" is the minority spelling. |
| 6 | Easter 2027 still life | `easter eggs background` (2,612,325, C2) | `easter` | single | "eggs background" leaves out florals, bunnies, table scenes. |
| 7 | Unbranded skincare/cosmetic scenes | `serum mockup` (233,493, C4) | `skincare products` · `cosmetic products` · `cosmetic mockup` | highest | One product type in one use. |
| 8 | Multigenerational/multiracial family life | `multi generational` (18,046, C5) | `multigenerational family` · `multiracial family` · `three generations family` | highest | Split spelling, no "family", multiracial half not covered. |
| 9 | Earth Day 2027 / green living | `earth day` (1,747,888, C3) | `earth day` · `green living` · `sustainable living` | highest | Title and D evidence include green living. |
| 10 | Home energy transition: heat pumps, rooftop solar | `heat pump` (107,412, C5) | `heat pump` · `rooftop solar` · `solar panels house` | highest | Solar half not counted. |
| 11 | Telehealth/digital health | `telehealth` (141,960, C5) | `telehealth` · `telemedicine` · `digital health` | highest | Digital-health half and common synonym not covered. |
| 12 | St Patrick's Day 2027 | `st patricks day background` (356,157, C4) | `st patricks day` | single | "background" restricts results. |
| 13 | Graduation 2027 | `graduation cap` (912,849, C3) | `graduation` | single | The cap is one prop. |
| 14 | US Tax Day 2027 | `tax time` (105,408, C5) | `tax day` · `tax season` · `tax time` | highest | Three common names, one measured. |
| 15 | Practical AI at work | `ai worker` (411,841, C4) | `ai at work` · `ai workplace` · `ai worker` | highest | "worker" misses office scenes. |
| 17 | Spring cleaning / home refresh | `spring cleaning` (2,132,112, C2) | `spring cleaning` · `home refresh` | highest | Title also names home refresh. |
| 18 | Spring gardening / seed starting | `seedling` (2,026,303, C2) | `spring gardening` · `seedling` | highest | Covers seed starting only. |
| 20 | Cybersecurity/data privacy | `cybersecurity` (2,604,255, C2) | `cybersecurity` · `cyber security` · `data privacy` | highest | Two-word spelling and data-privacy half not covered. |
| 21 | Holi 2027 | `happy holi` (241,261, C4) | `holi` | single | "happy" picks out greeting designs. |

Confirmatory rows (already C1; can only rise; run for completeness, aggregation = highest of r2 and new count): row 5 add `iridescent background`; row 23 add `cozy interior`; row 24 add `hybrid work`.
Unchanged (query already covers the theme): row 16 `eid al fitr`; row 19 `pet at home`; row 22 `vacation beach`; row 25 `valentines day`.

Data-job method (as the T-0005 run files): stock.adobe.com homepage, en-US (switch to US and record if redirected), logged out; click the search box, type the string exactly (lowercase, no quotes), Enter; asset type All, no filters, default sort; record the result line word for word, the URL and the time of each query; check the query shown matches the query typed. Run all 45 queries (42 scored + 3 confirmatory) in one session; run `surreal food` first and again last as the continuity reference (earlier: 228,402 and 228,409).
=== END RECEIPT (excerpt) ===
