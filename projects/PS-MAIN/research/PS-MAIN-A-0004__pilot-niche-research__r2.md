<!-- artifact: PS-MAIN-A-0004 · task: PS-MAIN-T-0005 · revision: r2 (CHANGE PACKET against r1 + r2-interim; read together with ...__r1.md and ...__r2-interim.md; an ADDENDUM for row 25 follows when received) · status: SUBMITTED · filed by ORCH-PS-MAIN 2026-11-14 · producer: researcher (Claude Opus), r2 chat (DR-0025) · copied from the agent hand-back; content unchanged -->

```
=== RESEARCH PS-MAIN-T-0005 r2 — CHANGE PACKET (against r1 + r2-interim) ===
from: RES (r2 chat)   to: ORCH-PS-MAIN
project: PS-MAIN   risk: R1   rule set: RS-PS-01@1.0.0   date: 2026-11-14
stamp: K@1.0.0 DC-PS@1.0.0 L2@1.0.0 L3@1.0.0 L4@1.0.0 L6@1.0.0 DL-PS-1@1.0.0 P-RES@1.0.0 RS-PS-01@1.0.0 + AM-0001..AM-0009 (RATIFIED, pending)
refs: BRIEF PS-MAIN-T-0005 · PS-MAIN-A-0004 r1 · r2-interim · AUDIT T-0005 r1 A1 · DR-0015 · DR-0016 · DR-0018 · DR-0025 · DR-0026 · runs/PS-MAIN-T-0005__adobe-stock-counts__2026-11-14.md
```

#### Response to the A1 audit (L4§7.1)

| FND | severity | response | evidence |
|---|---|---|---|
| FND-1 | Major | **FIXED** | C is now scored only from live Adobe Stock counts, collected 2026-11-14 by a separate browser job (run file, DR-0026). One method covers all rows; r1's Adobe Stock score bands unchanged. Dreamstime shown as indicative, not scored: live search blocked by robots.txt, landing pages only partly reachable. Under Adobe-only scoring, #7 Skincare keeps C4 (233,493), so the auditor's projected drop from 4 to 3 doesn't apply; Skincare now ranks 4th on score alone. |
| FND-2 | Major | **FIXED** | Every row records the exact query, URL, filter (asset type All, nothing else), date and session window (2026-11-14 16:29:34–16:39:02 +02:00; no time per count, accepted in DR-0026). Row 10 now uses one query (`heat pump`). Row 20's images-only filter gone. Row-1 re-run matched exactly (228,402). New row 25 has no count yet (Q-?1). |
| FND-3 | Major | **FIXED** | Rows 10 and 20 now cite IEA (K18, K19) and Gartner (K20); both drop from D4 to D3. Every D cell carries a basis label (direct, direct\*, interpretation, none). Rows 4, 5, 11 and 16 rescored in the interim. Further errors found and fixed: K1 split into K1a and K1b; corrected readings of K2, K3 and K5. Row 8 drops from D5 to D4 because its theme-specific source isn't dated 2026, which the rubric requires for a 5. |
| FND-4 | Minor | **CONTESTED** | r1 said 23 Mar, not 22 Mar (r1 lines 38, 78, 114). 23 Mar is the Government of India's gazetted Holi holiday (K24, primary). 23 Mar is Holi/Dhulandi, the colour day. Panchang sources say 22 Mar; reported, not resolved. No effect on scores. |
| FND-5 | Minor | **FIXED** | One rule (DR-0026): lead time runs to the event date (first day for multi-day observances); the RS-PS-01§2.1 3-month filter applies to the event date, boundary included. Lunar New Year (6 Feb) and Ramadan's start (about 8 Feb) excluded. Eid al-Fitr (about 9–10 Mar, L3) replaces Ramadan. Valentine's Day (14 Feb) is exactly 3.0 months out, the brief's earliest seasonal target, so it moves from the excluded list to candidate row 25 (L3). |
| FND-6 | Minor | **FIXED** | G 5 → 4 for rows 2, 6 and 12, now planned as text-free card backgrounds with blank copy space. New row 25 scored the same way. |
| FND-7 | Note | addressed | L2 and L3 now in the load-set (AM-0008); packet headers follow L3§2.2. |
| FND-8 | Note | unchanged | Scope as stated in contradictions and gaps below. |
| FND-9 | Note | no action | DR-0016 covers it. This r2 chat stopped at check-in with a QBATCH (K§7.2). |

**Question and decision informed:** unchanged from r1.

#### Answer (confidence: medium)
1. 25 candidates: 13 evergreen, 12 seasonal, all dated. 24 fully scored. Valentine's Day 2027 added by the event-date rule; its C is pending (Q-?1).
2. Top by score (AM-0007 unweighted sum, with its tie-breaks): sustainable food production / vertical farming 23; surreal still life 22; Mother's Day 2027 22; unbranded skincare 21; local cuisine flat lays 21.
3. The recommended top 5 is exactly these five, with no judgment override. None needs people. Same five themes r1 recommended, in a different order.
4. Competition measured on live Adobe Stock with one method. Dreamstime indicative only. Demand and generation-fit scores remain estimates, each with a basis label.
5. One condition: if Adobe Stock shows fewer than 500,000 results for `valentines day`, Valentine's Day enters the top 5 and local cuisine drops out.
6. Main uncertainties: the queries for #1 and #7 are narrower than their themes and may overstate C; demand evidence is qualitative; the share of AI content on the agencies is unknown.

#### A. Key claims: new and changed rows only
All accessed 2026-11-14. K6–K8, K10 and K12–K16 unchanged from r1 (also read via summary in r1, AM-0002). Every row below read via summary except K17.

| K | claim (paraphrased) | source | published | confidence |
|---|---|---|---|---|
| K1a | Perennial sellers: food, families, health and wellness, nature and wildlife, business (teamwork, digital transformation, future of work). Lasting trend towards sustainability and environmentally conscious food production. Upload about 3 months before customers look; cover diverse religious holidays. Page doesn't call any holiday underserved. | https://helpx.adobe.com/stock/contributor/help/artist-hub-migration/creat-what-s-in-demand.html | 2024-07-30, updated 2024-11-05 | high (primary) |
| K1b | Most seasonal holiday content features Christian holidays ("underserved" is interpretation). Multigenerational and multiracial family groups currently in high demand. Same sustainability and 3-month statements as K1a. | https://stock.adobe.com/pages/artisthub/get-started/create-stock-content-that-sells-stock-contributor-guide-pt-1 | not shown | medium-high (primary, undated) |
| K2 | Surreal Silliness = intriguing, entertaining surreal imagery. Local Flavor = authenticity of specific places; text never mentions food. All the Feels = multi-sensory with vibrant colour; "iridescent" only in an image file name. +150% search growth since 2024 applies to keywords for all 2026 trends together. | https://blog.adobe.com/en/publish/2026/01/08/how-creators-leveraging-adobe-2026-creative-trends | 2026-01-08 | high (trend names) / medium (figure) |
| K3 | AI still Getty's top-searched keyword. AI imagery shifting to blue-collar and everyday stories; sci-fi imagery fading. Ramadan only as two named brand campaigns. Nothing on security, energy or health. | https://www.gettyimages.com/visualgps/creative-trends/technology/2026-creative-trends-mid-year-check-in | undated (mid-2026) | medium-high |
| K4 | Getty's 2026 themes: human-centred AI, personal authenticity, sustainability "at a cultural crossroads". No data. | https://www.gettyimages.com/the-download/episode-38-trends-were-tracking-2026 | 2026-01-15 (episode date) | medium |
| K5 | Trending keywords: education/STEM, skin care and dermatologist, AI and digital transformation. No telehealth, cybersecurity or energy terms. | https://submit.shutterstock.com/help/en/articles/10617501-creative-insights-trending-keywords-in-search | 2025-07-18 | medium (stale) |
| K9 | Unchanged from r1; now corroborated by K24: India's gazetted Id-ul-Fitr is 10 Mar 2027, subject to moon sighting. | The National + K24 | as r1 / 2026-07-16 | medium-high |
| K11 | Holi 2027 is Tuesday 23 Mar (US page). | https://publicholidays.com/holi/ | modified 2026-10-31 | medium |
| K17 | Replaced: live Adobe Stock counts for 24 queries (table C), collected by the data job, read directly from the run file, not via summary. | run file | collected 2026-11-14 16:29–16:39 +02:00 | high as observed / medium as a competition proxy |
| K18 | About $665bn to renewable power in 2026, $365bn of it to solar. Electricity supply plus end-use electrification about $2tn. | https://iea.org/news/impacts-of-middle-east-conflict-set-to-reshape-energy-investment-plans-as-disruptions-put-focus-on-security | June 2026 (date not on page) | high (primary) |
| K19 | Heat-pump sales in Europe +17% y/y in Q1 2026; global sales flat in 2025 (quoting WEI 2026). | https://heatpumpingtechnologies.org/?p=66918 | 2026-06-23 | medium-high |
| K20 | Worldwide security spending: $193bn (2024), $213bn (2025), $240bn forecast for 2026 (+12.5%). | https://www.gartner.com/en/newsroom/press-releases/2025-07-29-gartner-forecasts-worldwide-end-user-spending-on-information-security-to-total-213-billion-us-dollars-in-2025 | 2025-07-29 | medium (primary but stale; newer forecast exists, unread) |
| K21 | Getty's healthcare trends page says nothing on telehealth (checked, absent). | https://www.gettyimages.com/visualgps/industry-trends/healthcare | n/a | medium |
| K22 | Holika Dahan 21 Mar, Holi 22 Mar 2027 (Drik-based, New Delhi); Singapore, Malaysia, Oceania one day later. | https://hindutone.com/festivals/holi-2027/ | 2026-10-21 | medium |
| K23 | Holika Dahan 21 Mar 2027 (Delhi); Holi 22 Mar (Pune). | https://dekhopanchang.com/en/festivals/holika-dahan/2027 ; https://dekhopanchang.com/en/festivals/holi/2027/pune | n/a | medium |
| K24 | India's gazetted 2027 holidays (DoPT O.M. F.No.12/2/2023-JCA): Holi Tue 23 Mar; Id-ul-Fitr Wed 10 Mar (subject to moon sighting); Good Friday 26 Mar. | https://utilities.cept.gov.in/dop/pdfbind.ashx?id=15435 ; https://www.staffnews.in/2026/07/list-of-holidays-for-the-year-2027-gazetted.html | 2026-07-16 | high (primary) |
| K25 | 123RF's Ramadan/Eid trend article; buyers look 1–2 months ahead; no data. | https://www.blog.123rf.com/content-trends-that-sell-ramadan-eid-mubarak | 2019-03-06 | low-medium (stale) |
| K26 | NRF expects record US Valentine's Day spending of $29.1B (2026). | https://nrf.com/media-center/press-releases/valentine-s-day-spending-expected-to-reach-new-records | 2026-01-27 | high (primary) |
| K27 | No candidate agency publishes a buyer search window for a specific event. Adobe gives none. 123RF says 1–2 months, generically (K25). A Dreamstime PR strategist said 2–3 months in a third-party interview. Vecteezy says weeks to months and advises uploading 90 days ahead. | https://stock.adobe.com/ee/calendar · https://news.designrush.com/common-mistake-stock-media-dreamstime-interview · https://www.vecteezy.com/blog/contributor/tips-for-holiday-resources · https://www.vecteezy.com/blog/contributor/calendar | 2024-02-28 (upd. 2025-05-01); 2021 (mod. 2025-09-19) | medium (generic) |

#### B. Method (complete; replaces r1 B)
- **Demand, D (estimate).** Rubric unchanged from r1: 5 = an occasion with at least $20B of measured US spend, or at least two primary signals including one theme-specific signal dated 2026; 4 = at least one theme-specific signal, or two category-level signals; 3 = one category-level signal, or broad use inferred; 2 = narrow or regional, no signal; 1 = none, or contrary evidence. Made explicit in r2: signals counted per distinct source; sources limited to the AM-0007 list; basis labels: *dir* = source names the theme; *dir\** = measured US consumer spend for the occasion (treating it as stock-image demand is interpretation); *int* = source names a broader category or trend, mapped to the theme; *none* = no signal found.
- **Competition, C (measured).** One query per row (table C) on stock.adobe.com: en-US, logged out, typed into the homepage search box, asset type All, no filters, default sort, result line read word for word (run file). Bands (r1's Adobe Stock bands, unchanged): under 150,000 → 5; 150,000–499,999 → 4; 500,000–1,999,999 → 3; 2,000,000–6,999,999 → 2; 7,000,000 or more → 1. Dreamstime indicative, not scored.
- **Generation fit, G (estimate).** r1 rubric unchanged. Themes with cards or invitations planned text-free with blank copy space score 4 (FND-6).
- **Lead time, L (derived).** Evergreen 5. Seasonal: calendar months from 2026-11-14 to the event date (first day of a multi-day observance, DR-0026): on or after 14 Apr 2027 (5+ months) → 5; 14 Mar – 13 Apr 2027 (4–5) → 4; 14 Feb – 13 Mar 2027 (3–4) → 3; before 14 Feb 2027 (<3) → excluded (RS-PS-01§2.1).
- **IP risk, R (estimate).** r1 rubric unchanged.
- **Ranking (AM-0007).** Unweighted sum out of 25. Ties broken by G, then C, then R, then L. Rows still tied share a rank.

#### C. Ranked table (complete, 25 rows)
Score labels: M = measured; E = estimate; Dv = derived from a dated event (source in the facts table); rule = evergreen scores 5. DT ind. = Dreamstime, indicative (r1's snapshot, shown only where r1 recorded the query). AS = Adobe Stock.

| rank | row | theme (type, date) | buyer use cases | demand evidence (basis) | competition evidence | D·C·G·L·R = Σ | r1 Σ | lead time | people | risks |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 3 | Sustainable food production / indoor vertical farming (evergreen) | agritech, ESG reports, investor decks, food brands | Adobe: lasting trend towards sustainability and environmentally conscious food production [K1a, *dir*; vertical-farming framing *int*]. Getty: sustainability [K4, *int*] | AS 108,100 `vertical indoor farming` · DT ind. 33,884 `farming vertical` | D4 dir · C5 M · G4 E · L5 rule · R5 E = **23** | 22 | evergreen | no | LED-rack repetition artifacts (DL-PS-1§4.2–4.3); niche B2B |
| 2 | 1 | Surreal/playful conceptual still life (evergreen) | ads, social, blog headers, posters | Adobe 2026 Surreal Silliness [K2, *dir*]; All the Feels [K2, *int*] | AS 228,402 `surreal food` · DT ind. 5,121 `unusual still life photography` | D4 dir · C4 M · G5 E · L5 rule · R4 E = **22** | 22 | evergreen | no | AI oversupply; query narrower than theme, C may be overstated; no artist styles or famous works (L6§2.3) |
| 3 | 2 | Mother's Day 2027 still life (US 9 May 2027; UK 7 Mar not scored) | retail/florist promos, banners, card backgrounds with blank copy space | NRF: record US spend of $38B expected [K7, *dir\**]; Adobe seasonal guidance [K1a] | AS 1,610,387 `happy mothers day` · DT ind. 328,744 `mothers day` | D5 dir\* · C3 M · G4 E · L5 Dv · R5 E = **22** | 22 | 5.8 mo | no (optional yes) | tied to a deadline; clichés; branded packaging; no generated lettering |
| 4 | 7 | Unbranded skincare/cosmetic scenes (evergreen) | beauty e-commerce, mockups, spas | Shutterstock trending: skin care, dermatologist [K5, *dir*, stale]; Adobe health and wellness [K1a, *int*] | AS 233,493 `serum mockup` · DT ind. 91,678 `cosmetic mockup` | D4 dir · C4 M · G4 E · L5 rule · R4 E = **21** | 21 | evergreen | no | blank labels, no pseudo-text; iconic bottle trade dress; no health claims (L6§4.1); query narrower than theme |
| 5 | 4 | Local/regional cuisine flat lays (evergreen) | menus, recipe sites, delivery apps, tourism | Adobe perennial: food [K1a, *int*]; Local Flavor (authenticity of places; no food in text) [K2, *int*] | AS 567,280 `food flatlay` · DT ind. 146,650 `flatlay food` | D4 int · C3 M · G4 E · L5 rule · R5 E = **21** | 22 | evergreen | no | dish accuracy (DL-PS-1§4.6); "plastic" AI look |
| 6 | 9 | Earth Day 2027 / green living (22 Apr 2027) | CSR, NGOs, schools, eco brands | Getty: sustainability [K4, *int*]; Adobe sustainability trend [K1a, *int*] | AS 1,747,888 `earth day` · DT: r1 query not recorded | D4 int · C3 M · G4 E · L5 Dv · R4 E = **20** | 20 | 5.3 mo | no | distorted globes; official Earth Day logos |
| 7 | 6 | Easter 2027 still life (28 Mar 2027) | retail promos, flyers, card backgrounds with blank copy space, recipe blogs | NRF: record US spend of $24.9B expected [K6, *dir\**] | AS 2,612,325 `easter eggs background` · DT ind. 651,119 `easter egg` | D5 dir\* · C2 M · G4 E · L4 Dv · R5 E = **20** | 21 | 4.5 mo | no | branded candy; clichés; no generated lettering |
| 8 | 10 | Home energy transition: heat pumps, rooftop solar (evergreen) | installers, utilities, energy and real-estate firms | IEA WEI 2026 solar and renewables investment [K18, *int*]; heat-pump sales mixed [K19, *int*] | AS 107,412 `heat pump` (solar not counted) · DT ind. 23,713 `heat pump` | D3 int · C5 M · G3 E · L5 rule · R4 E = **20** | 20 | evergreen | no | implausible equipment; unit trade dress; query covers half the theme |
| 9 | 8 | Multigenerational/multiracial family life (evergreen) | insurance, health, retirement, real estate | Adobe: such family groups in high demand (undated) [K1b, *dir*]; Connectioneering [K2, *int*] | AS 18,046 `multi generational` · DT ind. 4,997 `family multigenerational` | D4 dir · C5 M · G2 E · L5 rule · R4 E = **20** | 21 | evergreen | **yes** | group anatomy and faces; likeness (DL-PS-1§3.2); agency AI-people policies; narrow query may understate supply |
| 10 | 15 | Practical AI at work, no clichés (evergreen) | B2B tech, HR, manufacturing | Getty: AI is the top keyword; AI imagery shifting to blue-collar and everyday scenes [K3, *dir*]; K5 and K1a [*int*] | AS 411,841 `ai worker` · DT ind. 715,966 `artificial intelligence` | D5 dir · C4 M · G2 E · L5 rule · R4 E = **20** | 19 | evergreen | **yes** | people plus machinery; Getty favours real workers [K3] |
| 11 | 5 | Abstract gradient/iridescent backgrounds (evergreen) | web heroes, slides, packaging, UI | All the Feels colour reading [K2, *int*] | AS 15,454,703 `abstract gradient background` · DT: r1 query not recorded | D3 int · C1 M · G5 E · L5 rule · R5 E = **19** | 21 | evergreen | no | extreme supply; similar-content rejections [K14] |
| 12 | 13 | Graduation 2027 (season from May 2027, estimate) | schools, party retail, card backgrounds | Shutterstock education/STEM keywords [K5, *int*] | AS 912,849 `graduation cap` · DT ind. 51,756 `graduation cap` | D3 int · C3 M · G4 E · L5 E · R4 E = **19** | 19 | ≈5.6 mo (E) | no | crests; diploma text |
| 13= | 11 | Telehealth/digital health (evergreen) | clinics, health apps, insurers | Adobe health and wellness [K1a, *int*]; K5 removed; Getty healthcare page has nothing on it [K21] | AS 141,960 `telehealth` · DT: r1 query not recorded | D3 int · C5 M · G2 E · L5 rule · R4 E = **19** | 20 | evergreen | **yes** | screen pseudo-text; device trade dress; medical accuracy |
| 13= | 14 | US Tax Day 2027 (15 Apr 2027, derived) | accountants, fintech, banks | none found [*none*; broad use inferred] | AS 105,408 `tax time` · DT ind. 11,756 `tax season` | D3 none · C5 M · G2 E · L5 Dv · R4 E = **19** | 19 | 5.0 mo | no | pseudo-text and digits get discarded (DL-PS-1§3.1); currency |
| 15 | 12 | St Patrick's Day 2027 (17 Mar 2027) | bar/retail promos, invitations with blank copy space | none found, regional [*none*] | AS 356,157 `st patricks day background` · DT: r1 query not recorded | D2 none · C4 M · G4 E · L4 Dv · R4 E = **18** | 19 | 4.1 mo | no | narrow market; beer brands; stereotypes |
| 16 | 18 | Spring gardening / seed starting (from 20 Mar 2027) | garden centres, seed shops, DIY | Adobe nature and wildlife [K1a, *int*] | AS 2,026,303 `seedling` · DT ind. 144,401 `seedlings` | D3 int · C2 M · G4 E · L4 Dv · R5 E = **18** | 18 | 4.2 mo | no (optional) | hands in soil; high supply |
| 17 | 19 | Pets at home (evergreen) | pet retail, vets, insurers | none found [*none*; broad use inferred] | AS 2,679,430 `pet at home` · DT ind. 194,463 `family pet` | D3 none · C2 M · G3 E · L5 rule · R5 E = **18** | 18 | evergreen | no (optional) | paw and eye anatomy |
| 18 | 21 | Holi 2027 (23 Mar 2027; panchang sources say 22 Mar) | Indian brands, travel, events | Adobe: most seasonal content features Christian holidays [K1b, *int*] | AS 241,261 `happy holi` · DT ind. 62,385 `holi` | D3 int · C4 M · G2 E · L4 Dv · R5 E = **18** | 18 | 4.3 mo | **yes** | groups; powder physics; cultural sensitivity |
| 19 | 16 | Eid al-Fitr 2027 décor (about 9–10 Mar 2027, moon sighting; replaces Ramadan) | MENA/SE Asia retail, banks, telecoms, card backgrounds | Getty Ramadan brand campaigns [K3, *int*]; 123RF Ramadan/Eid page [K25, *dir*, 2019]; K1b [*int*] | AS 1,519,616 `eid al fitr` · DT: not applicable (r1 measured Ramadan) | D4 int · C3 M · G4 E · L3 Dv · R3 E = **17** | 18 (as Ramadan) | 3.8 mo | no | date depends on moon sighting; no generated sacred or Arabic text; no identifiable mosques; cultural accuracy |
| 20 | 17 | Spring cleaning / home refresh (from 20 Mar 2027) | home services, retail | none found [*none*; broad use inferred] | AS 2,132,112 `spring cleaning` · DT: r1 query not recorded | D3 none · C2 M · G4 E · L4 Dv · R4 E = **17** | 18 | 4.2 mo | no (optional) | branded products; gloved hands |
| 21 | 22 | Summer beach travel 2027 (from 1 Jun 2027, estimate) | travel, airlines, hotels | none measured [*none*; broad use inferred] | AS 15,290,136 `vacation beach` · DT ind. 3,805,592 `beach vacation` | D3 none · C1 M · G4 E · L5 E · R4 E = **17** | 17 | ≈6.6 mo (E) | no (optional) | extreme supply; identifiable resorts and landmarks |
| 22 | 20 | Cybersecurity/data privacy (evergreen) | IT services, SaaS, banks | Gartner security spending [K20, *int*, stale] | AS 2,604,255 `cybersecurity` · DT: r1 query not recorded | D3 int · C2 M · G3 E · L5 rule · R4 E = **17** | 18 | evergreen | no | code and UI gibberish; sci-fi clichés in decline [K3] |
| 23 | 23 | Cozy home interiors (evergreen) | real estate, furniture, décor | none found [*none*; broad use inferred] | AS 7,069,274 `cozy room` · DT: r1 query not recorded | D3 none · C1 M · G4 E · L5 rule · R3 E = **16** | 16 | evergreen | no | iconic furniture trade dress; artworks; book spines |
| 24 | 24 | Business teamwork/hybrid work (evergreen) | corporate, HR, recruitment | Adobe: teamwork, future of work [K1a, *dir*]; K5 [*int*] | AS 7,391,691 `business team` · DT: r1 query not recorded | D4 dir · C1 M · G2 E · L5 rule · R4 E = **16** | 16 | evergreen | **yes** | extreme supply; groups and screens |
| pending | 25 | Valentine's Day 2027 (14 Feb 2027), new under FND-5 | retail, florist and jewellery promos, banners, card backgrounds with blank copy space, social | NRF: record US spend of $29.1B expected [K26, *dir\**] | AS pending, query `valentines day` (Q-?1) | D5 dir\* · C pending · G4 E · L3 Dv · R5 E = **17 + C** | new | 3.0 mo | no (optional yes) | branded chocolate and jewellery trade dress; clichés; tightest timeline |

Where row 25 would land, by its future C: C1 → Σ18, rank 17 · C2 → Σ19, rank 13 · C3 → Σ20, rank 6 · C4 → Σ21, rank 4 (enters top 5) · C5 → Σ22, rank 3 (enters top 5).

#### D. Measurement notes (replace r1 D)
**Adobe Stock** (per the run file): site first redirected to the Ukrainian locale and was switched to US (deviation D1). Row 2 run twice, same count (D2). Generative AI filter stayed at default "All", so counts include AI content. Typed and displayed queries matched on all 24 rows; row-1 re-run identical. When this chat fetches Adobe Stock search pages itself, the query is ignored (r2 QBATCH), hence the separate browser job.
**Dreamstime:** values shown are r1 snapshots; the audit found 10 of 22 outside ±10% when re-run. Landing pages read 2026-11-14: `unusual still life photography` 6,641 (r1 5,121, +30%); `happy mothers day` 119,823; `abstract gradient background` 582,532. Three other landing-page URLs blocked by the session allowlist; live search blocked by robots.txt.

#### E. Excluded (replaces r1 E)
- Timing (under 3 months to the event date, RS-PS-01§2.1, DR-0026): Lunar New Year 2027 (6 Feb, 2.7 months); Ramadan 2027 start (about 8 Feb, 2.8 months; Eid al-Fitr kept as row 16).
- Valentine's Day moved to the candidates (row 25).
- Trademark, protected-architecture, editorial and likeness exclusions unchanged from r1.

#### F. Top-5 recommended clusters (replaces r1 F)
Raw score order, no override. None needs people. Each fits a 20–50 image batch with at most 3 variants per concept.
1. **Sustainable food production / indoor vertical farming** (row 3, Σ 23): hydroponic racks, greenhouse rows, sprouts, harvest close-ups. Guardrail: rack geometry and repetition artifacts.
2. **Surreal/playful conceptual still life** (row 1, Σ 22): everyday objects in impossible or humorous arrangements, with copy space. Guardrail: no artist styles or famous compositions (L6§2.3, DL-PS-1§2.1). C may be overstated by the narrow query.
3. **Mother's Day 2027 still life** (row 2, Σ 22): US date 9 May. Text-free florals, gift boxes and card backgrounds with copy space. Following Adobe's roughly 3-month guidance (K1a), aim to have files live by about January 2027 (interpretation; buyer search start isn't published).
4. **Unbranded skincare/cosmetic scenes** (row 7, Σ 21): blank bottles and jars, textures, spa props. Guardrails: blank labels, no health claims. C may be overstated by the narrow query.
5. **Local/regional cuisine flat lays** (row 4, Σ 21): overhead spreads by cuisine. Guardrails: cultural accuracy, no branded packaging. D now rests on interpretation.
- Condition (Q-?1): if Adobe Stock shows fewer than 500,000 results for `valentines day`, Valentine's Day takes rank 4 or 3 and #5 drops out (other major-occasion queries measured 1.5M–2.6M; interpretation, not measurement).
- Alternate and later wave: first alternate Earth Day 2027 (rank 6, no people, L5). People themes later (rows 8, 11, 15, with C of 4–5).

#### Contradictions and gaps (replaces r1 section)
1. Demand: no candidate agency publishes demand volumes, so every D is an estimate; basis labels show which are interpretation. K5 (2025-07) and K20 (2025-07) stale.
2. Competition: Adobe Stock only, en-US, logged out; other locales may differ (run file D1); counts include AI content. Dreamstime indicative only. 123RF and Vecteezy not measured; Magnific out (DR-0018).
3. Query fit: rows 1 and 7 (top 5) and rows 8 and 10 use queries narrower than their themes, so C may be overstated (interpretation). Row 2's `happy mothers day` leans towards lettered designs. All four kept from r1 for continuity.
4. Band edges: C — row 11 (141,960, near 150k), row 18 (2,026,303, near 2M), row 23 (7,069,274, near 7M). L — row 14 (15 Apr vs the 14 Apr edge), row 25 (exactly 3.0 months). No top-5 score within 10% of a band edge.
5. Ties: rows 11 and 14 still tied after every AM-0007 tie-break; share rank 13.
6. Lead time: agencies' generic search-timing statements (K27) differ (1–3 months) and aren't used (DR-0026). Tax Day treated as a single-day event; if "tax season" were the event (filing opens about late January, estimate), row 14 would fail the 3-month filter. Scored on the UK date (7 Mar), Mother's Day would get L3 and Σ 20.
7. Calendar: Holi 23 Mar (K24, K11) vs 22 Mar (K22, K23), unresolved. Eid depends on moon sighting. Lunar New Year on a single secondary source. Tax Day and spring equinox derived without a checked source; graduation-season and summer start dates are estimates.
8. Row 25: C pending (Q-?1).
9. Unchanged from r1: AI-saturation figure (K13) stale and disputed; authenticity vs AI-people tension is interpretation; generation-fit evidence dates from 2023–2025.

#### Implications (replaces r1 section)
1. Adopt the top 5 for RS-PS-02 (impact S): r1's five themes, now in raw score order, making DR-0015 Q-?3 moot.
2. Get the one missing count before RS-PS-02 starts (S; Q-?1).
3. Use Earth Day 2027 as the first alternate (S).
4. Run the people themes as a later wave, once the agencies' AI-people facts are VERIFIED (S).
5. Next cycle: add a rule that queries must match their theme (rows 1, 7, 8, 10), a note on band edges, and the Google Trends export (DR-0015 Q-?8) (I; an RS-PS-01 amendment).

#### Facts for register (replaces r1 section; all UNVERIFIED)

| F-? | statement | scope | source | proposed TTL |
|---|---|---|---|---|
| F-?1 | Western Easter 2027 = 28 Mar | PS calendar | K8; K24 (Good Friday 26 Mar) | until 2027-03-28 (fixed by rule) |
| F-?2 | Orthodox Easter 2027 = 2 May | PS calendar | K8 (single source) | until 2027-05-02 |
| F-?3 | UK Mothering Sunday 2027 = 7 Mar (derived: Easter minus 21 days) | PS calendar | K8, derived | until 2027-03-07 |
| F-?4 | US Mother's Day 2027 = 9 May (second Sunday in May) | PS calendar | K10, derived | until 2027-05-09 |
| F-?5 | Valentine's Day 2027 = 14 Feb (fixed date) | PS calendar | derived | until 2027-02-14 |
| F-?6 | St Patrick's Day 2027 = 17 Mar; Earth Day 2027 = 22 Apr (fixed dates) | PS calendar | derived | until each event |
| F-?7 | Holi 2027 = 23 Mar (gazetted in India; US page). Contradicted: panchang sources give 22 Mar, Holika Dahan 21 Mar | PS calendar | K24, K11 vs K22, K23 | until 2027-03-23 (computed by rule) |
| F-?8 | Eid al-Fitr 2027 about 9–10 Mar (moon sighting; India gazetted 10 Mar, subject to change) | PS calendar | K9, K24 | 30 d |
| F-?9 | Ramadan 2027 starts about 8 Feb (moon sighting) | PS calendar | K9 | 30 d |
| F-?10 | Lunar New Year 2027 = 6 Feb | PS calendar | K12 (single secondary) | until 2027-02-06 |
| F-?11 | US Tax Day 2027 = 15 Apr (derived; no IRS notice checked) | PS calendar | derived | until event; needs a source before any R2 use |
| F-?12 | Adobe: upload about 3 months before customers look; perennial categories; sustainability and food-production trend | Adobe Stock | K1a | 90 d |
| F-?13 | Adobe: most seasonal content features Christian holidays; multigenerational and multiracial families in high demand | Adobe Stock | K1b | 90 d |
| F-?14 | No candidate agency publishes a buyer search window for a specific event; only generic statements exist | Adobe, 123RF, Dreamstime, Vecteezy | K27, K25 | 90 d |
| F-?15 | NRF 2026: Valentine's Day $29.1B expected (US) | US market | K26 | 30 d |
| F-?16 | NRF 2026: Easter $24.9B expected (US) | US market | K6 | 30 d |
| F-?17 | NRF 2026: Mother's Day $38B expected (US) | US market | K7 | 30 d |
| F-?18 | Adobe 2026 trends; +150% since 2024 for keywords related to all 2026 trends | market | K2 | 30 d |
| F-?19 | Getty mid-2026: AI is the top keyword; shift to blue-collar and everyday scenes; sci-fi imagery fading | market | K3 | 30 d |
| F-?20 | IEA: about $665bn renewables, $365bn solar in 2026 | market | K18 | 30 d |
| F-?21 | Heat-pump sales in Europe +17% (Q1 2026); global sales flat (2025) | market | K19 | 30 d |
| F-?22 | Gartner: $240bn security spending forecast for 2026 (forecast from July 2025) | market | K20 | 30 d; stale, refresh |
| F-?23 | Adobe Stock counts for 24 queries (en-US, logged out, filter All, 2026-11-14) | Adobe Stock | K17 run file | 30 d |
| F-?24 | Adobe Stock about 48% AI (Apr 2025), disputed | Adobe Stock | K13 | file as EXPIRED; refresh |
| F-?25 | Image-model failure modes (hands, text, counting, faces) | generation | K15 | 180 d |

**criteria**
1. ✓ RS-PS-01§4.1: 25 candidates, 24 fully scored (≥15 required), 5 recommendations. Every score measured (C, run file) or labelled estimate or derived with its basis (B, C). No IP-dependent themes (E). All 12 seasonal themes dated (facts table).
2. ✓ Each row has use cases, demand evidence with basis, competition evidence with query, five labelled scores, a people flag and risks (C). Row 25's C pending (Q-?1).
3. ✓ 13 of 25 evergreen (52%), above one third.
4. ✓ Method for each signal stated (B), with queries, filter, date and session window (C, D, run file), plus bands and tie-breaks.

self-check: P-RES§3 ✓ · L6 ✓ · scope ✓ — primary sources first (NRF, IEA, Gartner, Government of India, Adobe); single-source or derived dates flagged; contradictions reported, not resolved (Holi date, agencies' timing statements); no IP-dependent themes; guardrails for each top-5 cluster; no health claims; no shot lists, prompts, agency selection or earnings forecasts; web claims marked read via summary (AM-0002); TTLs per AM-0009; Magnific not measured (DR-0018); at most one short quoted phrase per source.

```
=== END RESEARCH ===
```

```
=== QBATCH PS-MAIN-T-0005 r2 ===
Q-?1 [impact: S | blocks: row 25's C, total and rank; the top-5 condition]
Valentine's Day 2027 (14 Feb) is exactly 3.0 months away under DR-0026; r1 excluded it (FND-5). Row 25 = D5, G4, L3, R5, Σ 17 + C; fewer than 500,000 Adobe Stock results would put it in the top 5 in place of local cuisine.
How should row 25's C be settled? A) one more count, `valentines day`, same protocol. B) leave unscored, top 5 conditional. C) treat the 3-month boundary as exclusive and drop row 25.
Recommended: A. Source: DR-0026; BRIEF inputs; run file.
=== END QBATCH ===
```
→ Answered by DR-0033 (A). Count: 14,086,179 (runs/PS-MAIN-T-0005__adobe-stock-count-row25__2026-11-14.md). Producer addendum to follow.

```
=== RESEARCH PS-MAIN-T-0005 r2 — ADDENDUM 1 (to the r2 change packet) ===
from: RES (r2 chat)   to: ORCH-PS-MAIN
project: PS-MAIN   risk: R1   rule set: RS-PS-01@1.0.0   date: 2026-11-14
stamp: as r2 change packet
refs: r2 change packet · DR-0033 · runs/PS-MAIN-T-0005__adobe-stock-count-row25__2026-11-14.md
```

**1. Row 25 (Valentine's Day 2027, 14 Feb 2027)**
- Competition: Adobe Stock shows 14,086,179 results for `valentines day`, collected 2026-11-14 21:14:14 +02:00, en-US, logged out, asset type All, same protocol (row-25 run file). At least 7M → **C1 (measured)**.
- Scores: D5 dir\* · C1 M · G4 E · L3 Dv · R5 E = **18**.
- **Rank 17.** Five themes total 18: St Patrick's Day first (G4, C4), then spring gardening (G4, C2), then Valentine's Day (G4, C1), ahead of pets (G3) and Holi (G2).
- Rank shifts: Pets at home 17→18 · Holi 2027 18→19 · Eid al-Fitr 2027 19→20 · Spring cleaning 20→21 · Summer beach travel 21→22 · Cybersecurity 22→23 · Cozy home interiors 23→24 · Business teamwork 24→25. Ranks 1–16 unchanged, including the shared 13= for rows 11 and 14.
- The "where row 25 would land" table under section C is deleted.

**2. The top 5 is now unconditional.** C1 is far from the C ≥ 4 (under 500,000) that would have put Valentine's Day in the top 5. The five recommended clusters and their order stand as sent.

**3. Lines that change**
- Answer: line 1 now reads "25 candidates: 13 evergreen, 12 seasonal, all dated, all 25 fully scored. Valentine's Day 2027 was added by the event-date rule (rank 17, Σ 18)." Line 5 (the Valentine's condition) deleted. Line 4 now ends "…measured on live Adobe Stock with one method, in two sessions on 2026-11-14."
- Response table: FND-2 "The new row 25 has no count yet (Q-?1)" becomes "Row 25 measured 2026-11-14 21:14:14 +02:00 with the same protocol (DR-0033)." Other rows unchanged.
- K17: source now two run files — 24 queries, 16:29:34–16:39:02 +02:00; and row 25 plus a row-1 re-run, 21:13:33–21:14:46 +02:00, with a time for each query.
- Section D: add "Second session (row-25 run file): no locale redirect, so the region control wasn't used; the search box was focused by mouse click, as in reference row 1; a time was recorded for each query; typed and displayed queries matched."
- Section F: delete the "Condition (Q-?1)" bullet, including its interpretation note. Earth Day 2027 stays the first alternate.
- Contradictions and gaps: delete item 8. Item 2 now reads "Adobe Stock only, en-US, logged out. Collected in two sessions: the first redirected to the Ukrainian locale and was switched to US; the second had no redirect." Item 4: row 25's C not near a band edge (14.09M vs 7M); its L edge (exactly 3.0 months) still applies.
- Implications: item 2 done and deleted; items 3–5 become 2–4.
- Facts for register: F-?23 now "Adobe Stock counts for 25 queries (en-US, logged out, filter All, 2026-11-14, two sessions)", source both run files, TTL 30 d.
- Criteria: 1 now "25 candidates, all 25 fully scored (at least 15 required), 5 recommendations…"; 2 drops "Row 25's C is pending (Q-?1)"; 3, 4 and self-check unchanged.
- Open questions: none. Q-?1 answered (DR-0033).

**4. Consistency note (row-1 re-run):** `surreal food` 228,402 at the start and end of the first session (16:29–16:39 +02:00), 228,409 at 21:14:46 +02:00 — +7 in about 4.5 hours (+0.003%), band unchanged (C4). Counts drift slightly with new uploads, so the 30-day TTL on F-?23 stays.

```
=== END RESEARCH ===
```
