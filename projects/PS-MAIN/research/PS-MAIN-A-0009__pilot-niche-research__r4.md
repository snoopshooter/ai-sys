<!-- artifact: PS-MAIN-A-0009 · task: PS-MAIN-T-0009 (RS-PS-01, re-brief of PS-MAIN-T-0005) · revision: r4 — one consolidated document; revises r3 after the A1 r3 audit (FAIL, cycle 1); replaces PS-MAIN-A-0004 r1 + r2-interim + r2 change packet + Addendum 1 · status: SUBMITTED · producer: researcher (Claude Opus), new T-0009 r4 chat (DR-0046 (1), DR-0025 precedent); no new measurements -->

```
=== RESEARCH PS-MAIN-T-0009 ===
from: RES (Deep Research, T-0009 r4 chat)   to: ORCH-PS-MAIN   in-reply-to: BRIEF PS-MAIN-T-0009 · AUDIT PS-MAIN-T-0009 r3 A1
project: PS-MAIN   risk: R1   rule set: RS-PS-01@1.0.0   date: 2026-11-15   revision: r4
stamp: K@1.0.0 DC-PS@1.0.0 L2@1.0.0 L3@1.0.0 L6@1.0.0 DL-PS-1@1.0.0 P-RES@1.0.0 RS-PS-01@1.0.0 + AM-0001..AM-0011 (RATIFIED, pending recompilation; AM-0010/AM-0011 per DR-0039)
refs: BRIEF PS-MAIN-T-0009 · PS-MAIN-A-0009 r3 · AUDIT T-0009 A1 r3 · PS-MAIN-A-0004 r1, r2-interim, r2 + Addendum 1 · AUDIT T-0005 A1 r2, A2 r2 · runs/PS-MAIN-T-0009__query-plan__2026-11-14.md · runs/PS-MAIN-T-0009__adobe-stock-counts__2026-11-15.md · runs/PS-MAIN-T-0005__adobe-stock-counts__2026-11-14.md · runs/PS-MAIN-T-0005__adobe-stock-count-row25__2026-11-14.md · DR-0015 · DR-0026 · DR-0033 · DR-0037 · DR-0039 · DR-0042 · DR-0046
```

#### Change log r3 → r4 (A1 r3 audit, cycle 1)
No new measurements, fetches or counts. All counts come from the run files listed in refs.

| finding | severity | what changed |
|---|---|---|
| FND-1 (row 10 D) | Major | **FIXED: scored as the rubric reads.** Row 10 now gets **D4 int** for two category-level signals from distinct sources: K18 (IEA) and K19 (Heat Pumping Technologies). K19 is a separate publisher, and its heat-pump sales figures are not on K18's page (T-0005 A1 r2 re-read: K18 has "heat pumps not mentioned there"). The word "mixed" is gone. A flat global figure next to +17% in Europe is not contrary evidence. Disclosed weakness: K19 attributes its figures to IEA WEI 2026, the report behind K18. If "distinct source" were read as "distinct underlying report", row 10 would be D3 (gaps 1, F). Row 10 goes to Σ20 and **rank 4** (behind row 3 on G). Row 5 moves to #5. Graduation (row 13) leaves the top 5 and becomes the first alternate (rank 6). Every dependent place is updated: Answer, table C and tie-breaks, D, F, gaps 1/3/4/6, Implications, criteria 1/6. |
| FND-2 (sensitivities) | Minor | **FIXED.** Section F now has a sensitivity table next to the recommendations. It lists every band-edge or query sensitivity that would change the top 5, each with its consequence: row 8 at C5 (a people theme enters at #5), row 9 at C3 (`earth day`), row 7 at C3, row 4 at C2, row 6 at C2, and row 10 at C3 or D3. Each of rows 8, 9, 7, 4 and 6 would displace the rank-5 entry. The section D band-edge list and gaps 3 now give each consequence too. |
| FND-3 (K20 TTL) | Minor | **FIXED.** K20 and F-?23 are marked **EXPIRED** (published 2025-07-29; 30-day market-data TTL, L6§5.2) and UNVERIFIED. Row 20's D3 does not depend on K20: without it the row is still D3 ("broad use inferred"). K20 is listed for the cross-provider check, which reads Gartner's current forecast (Implication 7). Not fetched here. |
| FND-4 (direct URLs) | Note | **RECORDED.** DR-0046 (2) confirms that loading the URL a typed search produces is read-only navigation within DR-0042 (section D). |
| FND-5 (reference date) | Note | **RECORDED.** Lead time stays measured from 2026-11-14 per DR-0046 (3), for all revisions. Row 25 stays a candidate (sections B, D, gaps 6). |
| FND-6 (K17 wording) | Note | **FIXED.** K17 now says seven rows use 2026-11-14 counts: rows 16, 19, 22 and 25 alone, and rows 5, 23 and 24 beside a 2026-11-15 confirmatory count. This matches D and F-?24. |
| A1 rule-set feedback | — | Noted in the new section "Rule-set feedback". Method unchanged. |

**question:** Which of the 25 candidate stock themes rank best on RS-PS-01§2.4 when each competition query covers its whole theme? Which 5 clusters should the pilot start with?
**decision informed:** the pilot's first five concept clusters, which feed RS-PS-02 (DR-0003).

#### Answer (confidence: medium, DR-0015 Q-?7)
1. 25 candidates: 13 evergreen and 12 seasonal, all dated and all scored. Under AM-0011, 21 rows use theme-wide queries, set before measuring and scored from the highest count. The other 4 rows' r2 queries already covered their themes.
2. Top 5 by score (unweighted sum; AM-0007 tie-breaks G → C → R → L):
   - (1) surreal/playful conceptual still life, Σ22
   - (2) Mother's Day 2027 still life, Σ21
   - (3) sustainable food production / vertical farming, Σ20
   - (4) home energy transition (heat pumps, rooftop solar), Σ20
   - (5) abstract gradient/iridescent backgrounds, Σ19
3. Ranks 3 and 4 are tied at Σ20 and split by G. Rank 5 comes from seven themes tied at Σ19; row 5 wins as the only G5. Three entries are conditional:
   - #4 (home energy) rests on the D4 reading of K19 and on a count 12.0% below a band edge. Either one reversed puts Graduation 2027 back at #5.
   - #5 (abstract backgrounds) is displaced by any one of five sensitivities (rows 8, 9, 7, 4, 6; table in F). One of them, row 8 at C5, would bring a people theme into the top 5.
   - None of the top 5 as scored needs people.
4. Out of the r2 top 5: unbranded skincare (r2 #4, now rank 13) and local cuisine flat lays (r2 #5, now rank 8). In both, the highest theme-wide count is far above the r2 query's count. Out of the r3 top 5: Graduation 2027 (r3 #5, now rank 6, first alternate).
5. Main uncertainty: Adobe Stock's matching for multi-word queries isn't published. Some broad queries (`skincare products`, `food top view`, `spring gardening`) set C, and the result moves with query choice (gaps 3). Demand scores are still qualitative estimates.

#### Response to the audits (T-0005; T-0009 A1 r3 in the change log above)
| finding | severity | response | evidence |
|---|---|---|---|
| A2 FND-1 (row 15 D5) | Major | **FIXED** | Rescored to D4 under the stated rubric. K3 is the only theme-specific source, and its page shows no publication date of its own. The title says "2026 … Mid-Year Check-in" and related items are dated Jul–Aug 2026, but neither is a verifiable publication date. No dated 2026 theme-specific primary source found. Row 15 now Σ18, rank 15. |
| A2 FND-2 (rows 1, 7 narrow queries) | Major | **FIXED** | Theme-wide queries were set before measuring for every row whose query was narrower than its theme: 18 scored rows plus 3 confirmatory rows at C1 (query plan filed 2026-11-14). All were measured in one session, and C is scored from the highest count (AM-0011). Rows 1 and 7 now score C4 and C1. |
| A2 FND-3 (K18 date) | Minor | **FIXED** | K18 dated 2026-05-28. A2 read that date on the original page; press coverage of the report is dated the same day. My summary read saw no date on the page. |
| A2 FND-4 (K20 stale) | Minor | **NOT FIXED — not confirmed; K20 now marked EXPIRED** | I could not confirm Gartner's newer forecast on a gartner.com page: the document pages failed to load and the press-release search found only regional releases. A2 reports $244B and +11.6% (February 2026). A secondary blog gives $244.2bn and +13.3%, with dating that contradicts itself. Following the brief ("if confirmed"), K20 stays. It is now marked EXPIRED/UNVERIFIED and listed for the cross-provider check (A1 r3 FND-3). Row 20's D3 holds without it. |
| A2 FND-5, FND-6 | Note | no action | Calendar dates and arithmetic confirmed by A2. Same rules apply here. |
| A1 r2 FND-1 | Minor | **FIXED** | Covered by the A2 FND-2 response. Sensitivities are in gaps 3 and the section F table. |
| A1 r2 FND-2 | Minor | **FIXED** | One consolidated document; no change packets. |
| A1 r2 FND-3 | Minor | **FIXED** | Rows 17 and 18: L is now labelled an estimate (E). Assumption: the season starts at the March equinox, 20 Mar 2027 (K28). Sensitivity in gaps 6. |
| A1 r2 FND-4 | Minor | **FIXED** | At most one quoted phrase per source. K1b is now paraphrased only. |
| A1 r2 FND-5 | Note | **FIXED** | The family-demand sentence is cited to K1a (dated) and K1b; "undated" removed. D4 stands, as it is not a 2026 signal. |
| A1 r2 FND-6 | Note | **FIXED** | Band-edge list with the threshold stated (section D, AM-0011). |
| A1 r2 FND-7 | Note | **FIXED** | Row 16 is labelled D4 dir. The score rests on K25, which names the theme (2019). The two int sources would also give 4. |
| A1 r2 FND-8 | Note | outside artifact | The clipboard write recurred in the T-0009 typed run T10 (run file D7). Raised again for the Principal. |

#### A. Key claims
Accessed 2026-11-14 unless marked; re-reads on 2026-11-15 are marked †. All web sources were **read via summary** (AM-0002). Under AM-0010 none of them is a sole basis for VERIFIED; each needs a direct read by browser or by the cross-provider check. K17 is the only exception: it was read directly from the raw browser run files. r4 made no new reads.

| K | claim (paraphrased) | source | published | confidence |
|---|---|---|---|---|
| K1a | Perennial sellers: food, families, health and wellness, nature and wildlife, business (teamwork, digital transformation, future of work). A lasting trend towards environmentally conscious food production. Multigenerational and multiracial family groups in high demand. Upload about 3 months before customers look; cover diverse religious holidays. No holiday is called underserved. | https://helpx.adobe.com/stock/contributor/help/artist-hub-migration/creat-what-s-in-demand.html | 2024-07-30, upd. 2024-11-05 | high (primary) |
| K1b | Most seasonal holiday content features Christian holidays; covering others meets a market need ("underserved" is my interpretation). Repeats the family-demand and 3-month points. | https://stock.adobe.com/pages/artisthub/get-started/create-stock-content-that-sells-stock-contributor-guide-pt-1 | n/s | medium-high (primary, undated) |
| K2 | Adobe 2026 trends: Surreal Silliness (surreal imagery that intrigues and entertains); Local Flavor (authenticity of places, food not in the text); All the Feels (vivid colour; "iridescent" only in an image file name); Connectioneering. Keyword searches up 150% since 2024 for the trends taken together. | https://blog.adobe.com/en/publish/2026/01/08/how-creators-leveraging-adobe-2026-creative-trends | 2026-01-08 | high (names) / medium (figure) |
| K3 | AI is still Getty's top-searched keyword. AI imagery is moving towards "blue‑collar and everyday‑life storytelling". Ramadan appears only as two brand campaigns. Nothing on security, energy or health. | https://www.gettyimages.com/visualgps/creative-trends/technology/2026-creative-trends-mid-year-check-in † | no date on the page (title "2026 … Mid-Year"; related items Jul–Aug 2026) | medium-high |
| K4 | Getty's 2026 themes: human-centred AI, personal authenticity, sustainability at a cultural crossroads. No data. | https://www.gettyimages.com/the-download/episode-38-trends-were-tracking-2026 | 2026-01-15 (episode) | medium |
| K5 | Trending keywords: education/STEM, skin care and dermatologist, AI and digital transformation. No telehealth, cybersecurity or energy terms. | https://submit.shutterstock.com/help/en/articles/10617501-creative-insights-trending-keywords-in-search | 2025-07-18 | medium (stale) |
| K6 | NRF: record US Easter spending expected, $24.9B (2026). | https://nrf.com/research-insights/holiday-data-and-trends/easter | 2026-04-29 | high (primary) |
| K7 | NRF: record US Mother's Day spending expected, $38B (2026). | https://nrf.com/research-insights/holiday-data-and-trends/mothers-day | 2026-05-04 | high (primary) |
| K8 | 2027: Western Easter 28 Mar, Orthodox Easter 2 May, Ash Wednesday 10 Feb. Gives UK Mothering Sunday 7 Mar (derived). | https://www.almanac.com/content/when-easter-sunday-easter-dates | 2026-10-22 | high |
| K9 | Ramadan 2027 projected about 8 Feb; Eid al-Fitr about 9–10 Mar (moon sighting). | https://www.thenationalnews.com/news/uae/2026/10/06/ramadan-2027-uae-dates-eid-al-fitr-holiday/ | 2026-09-09, upd. 2026-10-06 | medium-high (with K24) |
| K10 | US Mother's Day 2027 = 9 May (second Sunday in May). | https://www.calendardate.com/mothers_day_2027.htm | n/s | high (rule-derived) |
| K11 | Holi 2027 = Tuesday 23 Mar. | https://publicholidays.com/holi/ | mod. 2026-10-31 | medium |
| K12 | Lunar New Year 2027 = 6 Feb. | https://chinahighlights.com/travelguide/festivals/when-chinese-new-year.htm | n/s | medium (single secondary) |
| K13 | About 313M AI vs 342M non-AI images on Adobe Stock (Apr 2025), so about 48% AI (derived). Adobe disputes this. | https://petapixel.com/2025/05/22/almost-half-of-the-images-on-adobe-stock-are-ai-generated | 2025-05-22 | low-medium (stale, disputed) |
| K14 | Community experts report more "similar content" rejections and a higher bar for AI. No reply from Adobe staff. | https://community.adobe.com/questions-38/similar-content-the-end-of-ai-contributors-1552169 | 2026-03-02 | low (opinion) |
| K15 | Common image-model failures: hands, text, counting above 3, spatial relations, uncanny faces. | https://imagebench.pages.dev/learn/common-failures ; https://arxiv.org/pdf/2505.18985v2 | ~2025; 2025-09-14 | medium |
| K16 | Bigstock: start holiday uploads 4–6 months ahead (context only; not scored). | https://vip-go.bigstockphoto.com/uncategorized/whens-the-best-time-to-upload-images/ | 2010, mod. 2018 | low (old) |
| K17 | Live Adobe Stock counts for every query in table C (raw browser reads by the data job, DR-0026). | the three run files under refs | 2026-11-15 09:54:48–10:01:16 +02:00 (45 plan queries). **Seven rows** use 2026-11-14 counts from the T-0005 runs (sessions from 16:29:34 and 21:13:33 +02:00): rows 16, 19, 22 and 25 alone; rows 5, 23 and 24 beside a 2026-11-15 confirmatory count | high as observed / medium as a competition proxy |
| K18 | About $665bn into renewable power in 2026, $365bn of it into solar; electricity plus end-use electrification about $2tn. Heat pumps not mentioned on the page (T-0005 A1 r2 re-read). | https://www.iea.org/news/impacts-of-middle-east-conflict-set-to-reshape-energy-investment-plans-as-disruptions-put-focus-on-security † | 2026-05-28 (A2 original-page read; press coverage same date, e.g. https://solarquarter.com/2026/05/28/iea-report-solar-investment-to-hit-365-billion-in-2026-as-renewables-capture-majority-of-global-power-spending/) | high (primary) |
| K19 | Heat-pump sales in Europe +17% year on year in Q1 2026; global sales broadly flat in 2025. The page attributes these figures to IEA World Energy Investment 2026 (A-0004 r2; T-0005 A1 r2 re-read), the report behind K18's press release. | https://heatpumpingtechnologies.org/heat-pumps-hold-firm-as-electrification-reaches-a-record-share-of-energy-investment/ | 2026-06-23 | medium-high |
| K20 | Worldwide security spending forecast: $213bn (2025), $240bn (2026, +12.5%). A newer forecast exists but couldn't be confirmed (response table). | https://www.gartner.com/en/newsroom/press-releases/2025-07-29-gartner-forecasts-worldwide-end-user-spending-on-information-security-to-total-213-billion-us-dollars-in-2025 | 2025-07-29 | **EXPIRED** (market data, 30-day TTL, L6§5.2) · **UNVERIFIED** · no score depends on it (row 20 D3 holds without it) · for the cross-provider check, which reads Gartner's current forecast |
| K21 | Getty's healthcare trends page discusses digital-health adoption but makes no telehealth-specific demand statement. | https://www.gettyimages.com/visualgps/industry-trends/healthcare | n/s | medium |
| K22 | Holika Dahan 21 Mar, Holi 22 Mar 2027 (New Delhi); one day later in Singapore, Malaysia and Oceania. | https://hindutone.com/festivals/holi-2027/ | 2026-10-21 | medium |
| K23 | Holika Dahan 21 Mar 2027 (Delhi); Holi 22 Mar (Pune). | https://dekhopanchang.com/en/festivals/holika-dahan/2027 ; https://dekhopanchang.com/en/festivals/holi/2027/pune | n/s | medium |
| K24 | India's gazetted 2027 holidays (DoPT O.M. 12/2/2023-JCA): Holi Tue 23 Mar; Id-ul-Fitr Wed 10 Mar (may change with moon sighting); Good Friday 26 Mar. | https://utilities.cept.gov.in/dop/pdfbind.ashx?id=15435 | 2026-07-16 | high (primary) |
| K25 | 123RF Ramadan/Eid trend article: buyers look 1–2 months ahead. No data. | https://www.blog.123rf.com/content-trends-that-sell-ramadan-eid-mubarak | 2019-03-06 | low-medium (stale) |
| K26 | NRF: record US Valentine's Day spending expected, $29.1B (2026). | https://nrf.com/media-center/press-releases/valentine-s-day-spending-expected-to-reach-new-records | 2026-01-27 | high (primary) |
| K27 | No candidate agency publishes a buyer search window for a specific event. Only generic statements exist: 123RF 1–2 months; Dreamstime strategist 2–3 months (interview); Vecteezy about 90 days. | https://stock.adobe.com/ee/calendar · https://news.designrush.com/common-mistake-stock-media-dreamstime-interview · https://www.vecteezy.com/blog/contributor/tips-for-holiday-resources · https://www.vecteezy.com/blog/contributor/calendar | various (2021–2025) | medium (generic) |
| K28 | March equinox 2027: 20 Mar 2027, 20:25 UTC. | https://starwalk.space/en/news/E8BED818-3F11-23FC-95A5-4F47FBB3782D † | 2026-09-24, mod. 2026-10-19 | medium (single secondary) |

#### B. Method (complete)
- **Demand, D (estimate).**
  - Rubric: 5 = an occasion with at least $20B of measured US spend, or at least two primary signals including one theme-specific signal dated 2026. 4 = at least one theme-specific signal, or two category-level signals. 3 = one category-level signal, or broad use inferred. 2 = narrow or regional, no signal. 1 = none, or contrary evidence.
  - Signals are counted per distinct source. Sources are limited to the AM-0007 list.
  - Basis labels: *dir* = the source names the theme. *dir\** = measured US consumer spend on the occasion (reading it as stock demand is interpretation). *int* = the source names a broader category or trend, which I map to the theme. *none* = no signal found.
  - Applying the rubric to row 10 (A1 r3 FND-1; no method change):
    - K18 (IEA press release, iea.org) and K19 (Heat Pumping Technologies, heatpumpingtechnologies.org) are different publishers on different pages.
    - K19 carries a claim that is not on K18's page: heat-pump sales (Europe +17% in Q1 2026; global flat in 2025). K18 does not mention heat pumps.
    - So they count as two category-level signals → D4, as for rows 4 and 9.
    - K19's global "flat" figure is not contrary evidence; Europe is up. The rubric has no "mixed" category, and none is used.
    - Disclosed weakness: K19 attributes its figures to IEA WEI 2026, the report behind K18. Read as one underlying report, row 10 would be D3 (gaps 1, F).
- **Competition, C (measured; RS-PS-01§2.2 + AM-0011).**
  - Each row's queries cover the whole scored theme: one query, or up to three named queries.
  - Queries were fixed before measuring: query plan filed 2026-11-14, 45 queries.
    - Every subject named in the theme title gets a query, in 1–3 words a buyer would type.
    - Seasonal themes use the occasion name.
    - Spelling variants are added where the r2 spelling was the less common one.
    - Queries clearly wider than the theme were avoided.
  - C is scored from the **highest** count in the row's set.
  - Rule set in advance: if a row's highest count fell below its r2 count, I would stop with a QBATCH. It did not happen on any row.
  - Measured on stock.adobe.com, en-US, logged out, asset type All, no filters, default sort. The result line was read word for word (K17).
  - Bands unchanged: under 150,000 → 5; 150,000–499,999 → 4; 500,000–1,999,999 → 3; 2,000,000–6,999,999 → 2; 7,000,000 or more → 1.
  - Dreamstime: no new counts (other agencies out of scope). r1's indicative snapshots belonged to old queries and are dropped from table C. They remain in A-0004 r1.
- **Generation fit, G (estimate).** 5 = no people or text, simple objects or textures. 4 = moderate geometry or blank labels, no people (cards and invitations planned text-free with copy space). 3 = precise equipment, close hands or faces, animal anatomy. 2 = groups of 3 or more, people with screens, expected text or numbers. 1 = accurate text, crowds, technical precision. Evidence: K15.
- **Lead time, L (derived).**
  - Evergreen themes score 5 ("rule").
  - Seasonal themes: calendar months from **2026-11-14** to the event date. For multi-day observances, the first day counts (DR-0026).
  - Reference date: **2026-11-14 per DR-0046 (3).** That is the date the pilot ranking's method was fixed, and it is kept for all revisions so scores don't drift by day. Row 25 (Valentine's Day, exactly 3.0 months) stays a candidate.
  - Bands: on or after 14 Apr 2027 → 5; 14 Mar – 13 Apr 2027 → 4; 14 Feb – 13 Mar 2027 → 3; before 14 Feb 2027 → excluded (RS-PS-01§2.1).
  - Labels: *Dv* = from a dated event in the facts table. *E* = from an estimated season start, with the assumption stated.
- **IP risk, R (estimate).** 5 = nothing typical. 4 = incidental, caught at curation (trade dress, logos, likeness). 3 = frequently IP-adjacent. 1 = IP inherent → excluded.
- **Ranking (AM-0007).** Unweighted sum out of 25. Ties broken by G, then C, then R, then L. No shared ranks remain.
- **Band edges (AM-0011).** A count is within 10% of an edge if |count − edge| ÷ edge ≤ 10%. Section D also lists counts just outside 10% where the other band would change the top 5.
- **Sensitivities (A1 r3 FND-2).** For each band-edge or query alternative, one change at a time, the other scores as stated, I recompute Σ and the rank. Any change to the top 5 is stated in section F. Not scored.

#### C. Ranked table (complete, 25 rows)
Competition evidence lists each query with its Adobe Stock count. The count that sets C is in **bold**. Counts are from 2026-11-15 unless marked (14 Nov).

| rank | row | theme (type, date) | buyer use cases | demand evidence (basis) | competition evidence (queries · counts) | D·C·G·L·R = Σ | r2 Σ | lead time | people | risks |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | Surreal/playful conceptual still life (evergreen) | ads, social, blog headers, posters | Adobe 2026 Surreal Silliness [K2, *dir*]; All the Feels [K2, *int*] | `surreal food` **228,419** · `conceptual still life` 184,032 · `surreal still life` 158,881 | D4 dir · C4 M · G5 E · L5 rule · R4 E = **22** | 22 | evergreen | no | C set by the food subset; the two theme-level phrases count less (gaps 3); AI oversupply; no artist styles or famous works (L6§2.3, DL-PS-1§2.1) |
| 2 | 2 | Mother's Day 2027 still life (US 9 May 2027; UK 7 Mar not scored) | retail/florist promos, banners, card backgrounds with blank copy space | NRF: record US spend of $38B expected [K7, *dir\**]; Adobe seasonal guidance [K1a, *int*] | `mothers day` **2,931,919** | D5 dir\* · C2 M · G4 E · L5 Dv · R5 E = **21** | 22 | 5.8 mo | no (optional yes) | deadline-bound; clichés; branded packaging; no generated lettering |
| 3 | 3 | Sustainable food production / indoor vertical farming (evergreen) | agritech, ESG reports, investor decks, food brands | Adobe: lasting trend towards environmentally conscious food production [K1a, *dir*; vertical-farming framing *int*]; Getty sustainability [K4, *int*] | `sustainable agriculture` **2,428,515** · `vertical farming` 536,415 · `hydroponics` 357,913 | D4 dir · C2 M · G4 E · L5 rule · R5 E = **20** | 23 | evergreen | no | LED-rack repetition artifacts (DL-PS-1§4.2–4.3); niche B2B |
| 4 | 10 | Home energy transition: heat pumps, rooftop solar (evergreen) | installers, utilities, energy and real-estate firms | IEA WEI 2026 renewables and solar investment [K18, *int*]; heat-pump sales in Europe +17% (Q1 2026), global flat (2025) [K19, *int*]: two category-level signals from distinct sources → D4 (B) | `solar panels house` **440,241** · `rooftop solar` 249,664 · `heat pump` 107,425 | D4 int · C4 M · G3 E · L5 rule · R4 E = **20** | 20 | evergreen | no | D4 counts K19 as distinct from K18 (K19 cites the same IEA report; at D3 Σ19, rank 9); count 12.0% below the 500k edge (at C3 Σ19, rank 9); implausible equipment; unit trade dress |
| 5 | 5 | Abstract gradient/iridescent backgrounds (evergreen) | web heroes, slides, packaging, UI | All the Feels colour reading [K2, *int*] | `abstract gradient background` **15,454,703** (14 Nov) · `iridescent background` 1,573,369 | D3 int · C1 M · G5 E · L5 rule · R5 E = **19** | 19 | evergreen | no | extreme supply; similar-content rejections [K14]; in the top 5 only through the G tie-break; displaced by any one of five sensitivities (F) |
| 6 | 13 | Graduation 2027 (season from about 1 May 2027, estimate) | schools, party retail, card backgrounds | Shutterstock education/STEM keywords [K5, *int*, 2025] | `graduation` **1,937,472** | D3 int · C3 M · G4 E · L5 E · R4 E = **19** | 19 | ≈5.6 mo (E) | no | count 3.1% below the C2 edge; school crests; readable diploma text (DL-PS-1§3.1) |
| 7 | 9 | Earth Day 2027 / green living (22 Apr 2027) | CSR, NGOs, schools, eco brands | Getty sustainability [K4, *int*]; Adobe sustainability trend [K1a, *int*] | `green living` **3,382,279** · `earth day` 1,747,962 · `sustainable living` 1,665,329 | D4 int · C2 M · G4 E · L5 Dv · R4 E = **19** | 20 | 5.3 mo | no | C2 only because `green living` outranks `earth day` (at C3 Σ20, rank 3; F); distorted globes; official Earth Day logos |
| 8 | 4 | Local/regional cuisine flat lays (evergreen) | menus, recipe sites, delivery apps, tourism | Adobe perennial: food [K1a, *int*]; Local Flavor (authenticity of places; no food in the text) [K2, *int*] | `food top view` **7,778,401** · `food flat lay` 2,615,871 · `food flatlay` 567,404 | D4 int · C1 M · G4 E · L5 rule · R5 E = **19** | 21 | evergreen | no | C set by `food top view` (11.1% above 7M; at C2 Σ20, F); dish accuracy (DL-PS-1§4.6); "plastic" AI look |
| 9 | 6 | Easter 2027 still life (28 Mar 2027) | retail promos, flyers, card backgrounds with blank copy space, recipe blogs | NRF: record US spend of $24.9B expected [K6, *dir\**] | `easter` **7,881,185** | D5 dir\* · C1 M · G4 E · L4 Dv · R5 E = **19** | 20 | 4.5 mo | no | count 12.6% above the 7M edge (at C2 Σ20, F); branded candy; clichés; no generated lettering |
| 10 | 14 | US Tax Day 2027 (15 Apr 2027, derived) | accountants, fintech, banks | none found [*none*; broad use inferred] | `tax time` **105,410** · `tax day` 49,406 · `tax season` 46,084 | D3 none · C5 M · G2 E · L5 Dv · R4 E = **19** | 19 | 5.0 mo | no | pseudo-text and digits are discarded (DL-PS-1§3.1); currency |
| 11 | 8 | Multigenerational/multiracial family life (evergreen) | insurance, health, retirement, real estate | Adobe: multigenerational and multiracial family groups in high demand [K1a (upd. 2024-11-05) + K1b, *dir*, not 2026]; Connectioneering [K2, *int*] | `multiracial family` **152,290** · `multigenerational family` 64,175 · `three generations family` 60,279 | D4 dir · C4 M · G2 E · L5 rule · R4 E = **19** | 20 | evergreen | **yes** | count 1.5% above the C5 edge (at C5 Σ20, rank 5: a people theme in the top 5; F); group anatomy and faces; likeness (DL-PS-1§3.2); agency AI-people policies |
| 12 | 25 | Valentine's Day 2027 (14 Feb 2027) | retail, florist and jewellery promos, banners, card backgrounds, social | NRF: record US spend of $29.1B expected [K26, *dir\**] | `valentines day` **14,086,179** (14 Nov) | D5 dir\* · C1 M · G4 E · L3 Dv · R5 E = **18** | 18 | 3.0 mo | no (optional yes) | tightest timeline (gaps 6); branded chocolate and jewellery trade dress; clichés |
| 13 | 7 | Unbranded skincare/cosmetic scenes (evergreen) | beauty e-commerce, mockups, spas | Shutterstock trending: skin care, dermatologist [K5, *dir*, 2025]; Adobe health and wellness [K1a, *int*] | `skincare products` **18,264,121** · `cosmetic products` 18,049,735 · `cosmetic mockup` 1,690,742 | D4 dir · C1 M · G4 E · L5 rule · R4 E = **18** | 21 | evergreen | no | C set by the broad "products" queries (gaps 3; at C3 Σ20, rank 3, F); blank labels, no pseudo-text; iconic bottle trade dress; no health claims (L6§4.1) |
| 14 | 19 | Pets at home (evergreen) | pet retail, vets, insurers | none found [*none*; broad use inferred] | `pet at home` **2,679,430** (14 Nov) | D3 none · C2 M · G3 E · L5 rule · R5 E = **18** | 18 | evergreen | no (optional) | paw and eye anatomy |
| 15 | 15 | Practical AI at work, no clichés (evergreen) | B2B tech, HR, manufacturing | Getty: AI is the top keyword; AI imagery moving to blue-collar and everyday scenes [K3, *dir*, no date on the page]; K5 and K1a [*int*] | `ai at work` **1,344,497** · `ai worker` 411,828 · `ai workplace` 375,268 | D4 dir · C3 M · G2 E · L5 rule · R4 E = **18** | 20 | evergreen | **yes** | people plus machinery; Getty favours real workers [K3] |
| 16 | 12 | St Patrick's Day 2027 (17 Mar 2027) | bar/retail promos, invitations with blank copy space | none found, regional [*none*] | `st patricks day` **642,396** | D2 none · C3 M · G4 E · L4 Dv · R4 E = **17** | 18 | 4.1 mo | no | narrow market; beer brands; stereotypes |
| 17 | 16 | Eid al-Fitr 2027 décor (about 9–10 Mar 2027, moon sighting) | MENA/SE Asia retail, banks, telecoms, card backgrounds | 123RF Ramadan/Eid article [K25, *dir*, 2019; carries the 4]; Getty Ramadan brand campaigns [K3, *int*]; K1b [*int*] | `eid al fitr` **1,519,616** (14 Nov) | D4 dir · C3 M · G4 E · L3 Dv · R3 E = **17** | 17 | 3.8 mo | no | date depends on moon sighting; no generated sacred or Arabic text; no identifiable mosques; cultural accuracy |
| 18 | 17 | Spring cleaning / home refresh (season from 20 Mar 2027, estimate) | home services, retail | none found [*none*; broad use inferred] | `spring cleaning` **2,132,283** · `home refresh` 785,467 | D3 none · C2 M · G4 E · L4 E · R4 E = **17** | 17 | ≈4.2 mo (E) | no (optional) | count 6.6% above the C3 edge; branded products; gloved hands |
| 19 | 18 | Spring gardening / seed starting (season from 20 Mar 2027, estimate) | garden centres, seed shops, DIY | Adobe nature and wildlife [K1a, *int*] | `spring gardening` **24,614,082** · `seedling` 2,026,479 | D3 int · C1 M · G4 E · L4 E · R5 E = **17** | 18 | ≈4.2 mo (E) | no (optional) | C set by a probably loose-matched count (gaps 3); seed starting may begin before the anchor (gaps 6); hands in soil |
| 20 | 22 | Summer beach travel 2027 (from about 1 Jun 2027, estimate) | travel, airlines, hotels | none measured [*none*; broad use inferred] | `vacation beach` **15,290,136** (14 Nov) | D3 none · C1 M · G4 E · L5 E · R4 E = **17** | 17 | ≈6.6 mo (E) | no (optional) | extreme supply; identifiable resorts and landmarks |
| 21 | 20 | Cybersecurity/data privacy (evergreen) | IT services, SaaS, banks | Gartner security spending [K20, *int*, EXPIRED/UNVERIFIED, not relied on]; without K20 D3 holds as broad use inferred | `cyber security` **4,211,261** · `cybersecurity` 2,604,782 · `data privacy` 2,508,329 | D3 int · C2 M · G3 E · L5 rule · R4 E = **17** | 17 | evergreen | no | code and UI gibberish; sci-fi clichés fading [K3] |
| 22 | 21 | Holi 2027 (23 Mar 2027; panchang sources say 22 Mar) | Indian brands, travel, events | Adobe: most seasonal content features Christian holidays [K1b, *int*] | `holi` **626,262** | D3 int · C3 M · G2 E · L4 Dv · R5 E = **17** | 18 | 4.3 mo | **yes** | groups; powder physics; cultural sensitivity |
| 23 | 23 | Cozy home interiors (evergreen) | real estate, furniture, décor | none found [*none*; broad use inferred] | `cozy interior` **9,950,822** · `cozy room` 7,069,274 (14 Nov) | D3 none · C1 M · G4 E · L5 rule · R3 E = **16** | 16 | evergreen | no | iconic furniture trade dress; artworks; book spines |
| 24 | 11 | Telehealth/digital health (evergreen) | clinics, health apps, insurers | Adobe health and wellness [K1a, *int*]; Getty healthcare page has no telehealth demand statement [K21] | `digital health` **2,601,656** · `telemedicine` 260,863 · `telehealth` 141,970 | D3 int · C2 M · G2 E · L5 rule · R4 E = **16** | 19 | evergreen | **yes** | screen pseudo-text; device trade dress; medical accuracy |
| 25 | 24 | Business teamwork/hybrid work (evergreen) | corporate, HR, recruitment | Adobe: teamwork, future of work [K1a, *dir*]; K5 [*int*] | `business team` **7,391,691** (14 Nov) · `hybrid work` 57,153 | D4 dir · C1 M · G2 E · L5 rule · R4 E = **16** | 16 | evergreen | **yes** | count 5.6% above the 7M edge (already C1, the lowest band); extreme supply; groups and screens |

**How the ties were broken (AM-0007):**
- Σ20: rows 3 and 10 split by G (4 before 3).
- Σ19: row 5 (G5); row 13 (G4, C3); row 9 (G4, C2); rows 4 and 6 (G4, C1, R5) split by L (5 before 4); rows 14 and 8 (G2) split by C (5 before 4).
- Σ18: rows 25 and 7 (G4, C1) split by R (5 before 4); row 19 (G3); row 15 (G2).
- Σ17: rows 12 and 16 (G4, C3) split by R; row 17 (G4, C2); rows 18 and 22 (G4, C1) split by R; row 20 (G3); row 21 (G2).
- Σ16: row 23 (G4); rows 11 and 24 (G2) split by C.

#### D. Measurement notes
- **Session:** one read-only session, 2026-11-15 09:54:48–10:01:16 +02:00, logged out. The homepage was checked at session start: en-US, no redirect. One time per query.
- **Method change** (run file D2–D3): the data job loaded each result URL directly (`/search?k=<query>&search_type=usertyped`) instead of typing into the search box. **DR-0046 (2) confirms this is within DR-0042:** opening the URL a typed search produces and reading it is read-only navigation, and the equivalence was checked and disclosed (A1 r3 FND-4).
  - Equivalence check before the session: typed and direct `surreal food` both gave 228,419.
  - 12 of the 13 queries run both ways gave identical counts. `easter` was 7,881,183 typed and 7,881,185 direct, 3 minutes apart.
  - Results were read with the browser's page-text tool. No page scripts in the measured session.
- **Default filters:** the filter panel wasn't opened (D5). The default state rests on three things: every result line ends "in all", the sort is "Relevance", and no URL carries filter parameters. The full panel was read on 2026-11-14 (T-0005 run).
- **Displayed-vs-requested query:** checked from the query text in each result line (D4). All 46 matched.
- **Reference query:** `surreal food` gave 228,419 first and last, against 228,402 and 228,409 on 2026-11-14 (+0.007% in a day). Band unchanged.
- **Older counts used (seven rows):** rows 16, 19, 22 and 25 keep their 2026-11-14 counts (T-0005 run files), because their queries already covered the theme. Rows 5, 23 and 24 combine a 2026-11-14 r2 count with a 2026-11-15 confirmatory count. One day of drift (about 0.01%) changes no band.
- **Band edges, AM-0011** (rows within 10%), each with its consequence at the other band:
  - row 8: 152,290, +1.5% from 150k → at C5 Σ20, rank 5. A people theme enters the top 5; row 5 (abstract backgrounds) drops to #6.
  - row 13: 1,937,472, −3.1% from 2M → at C2 Σ18, rank 11. No top-5 effect (already rank 6); the first alternate becomes Earth Day 2027.
  - row 17: 2,132,283, +6.6% from 2M → at C3 Σ18. No top-5 effect.
  - row 24: 7,391,691, +5.6% from 7M (C1, the lowest band) → at C2 Σ17. No top-5 effect.
  - Just outside the threshold, listed because the other band would change the top 5:
    - row 4: +11.1% from 7M → at C2 Σ20, tied with row 3 on every tie-break. Row 5 leaves the top 5.
    - row 10 (top-5 #4): −12.0% from 500k → at C3 Σ19, rank 9. Row 10 leaves; Graduation (row 13) enters at #5.
    - row 6: +12.6% from 7M → at C2 Σ20, rank 4 (behind row 3 on L). Row 5 leaves.
  - L edges: row 25 is exactly 3.0 months out, from the fixed reference date (DR-0046 (3)). Row 14 is one day past the 5-month edge; at L4 Σ18, no top-5 effect.

#### E. Excluded
- Timing (under 3 months to the event date, RS-PS-01§2.1, DR-0026): Lunar New Year 2027 (6 Feb, 2.7 months); start of Ramadan 2027 (about 8 Feb, 2.8 months). Eid al-Fitr is kept as row 16.
- Trademarks: sports fandom, branded fitness events, the Olympics, branded tech and crypto logos, licensed holiday characters.
- Protected architecture: named landmarks and skylines.
- Editorial: news, disasters, war (including Ukraine), elections, protests.
- Likeness (L6§2.4): celebrities and public figures.

#### F. Top-5 recommended clusters (raw score order, no override)
None needs people as scored. Each fits a batch of 20–50 images with at most 3 variants per concept (DL-PS-1§5.1).
1. **Surreal/playful conceptual still life** (row 1, Σ22): everyday objects in impossible or humorous arrangements, with copy space. Guardrail: no artist styles or famous compositions (L6§2.3, DL-PS-1§2.1). Depends on a weakness: C4 is set by the food subset. Even at C3, the upper bound in gaps 3, it stays #1 (Σ21, wins the G tie-break against row 2). It stays #1 under every sensitivity in the table below.
2. **Mother's Day 2027 still life** (row 2, Σ21): US date 9 May 2027. Text-free florals, gift boxes and card backgrounds with copy space. Under Adobe's roughly 3-month guidance (K1a), aim for files live by about January 2027. That target is interpretation; no buyer window is published (K27). D5 rests on consumer spend (*dir\**). It stays in the top 5 under every band-edge and query sensitivity below. Only scoring it on the UK date would drop it (gaps 6).
3. **Sustainable food production / indoor vertical farming** (row 3, Σ20): hydroponic racks, greenhouse rows, sprouts, harvest close-ups. Guardrail: rack geometry and repetition artifacts. Drops from #1 in r2 because `sustainable agriculture` sets C2. It stays in the top 5 under every single sensitivity below: it falls to #4 if row 7 or row 9 reaches Σ20, and shares #3/#4 with row 4 if row 4 reaches C2.
4. **Home energy transition: heat pumps, rooftop solar** (row 10, Σ20): unbranded heat-pump units beside houses, rooftop solar arrays, home-energy concepts with copy space; no people needed. Guardrails: plausible equipment geometry (G3; DL-PS-1§4.2), no brand marks or recognisable unit trade dress (DL-PS-1§3.1), no named installers. It depends on two weaknesses:
   - (a) D4 counts K19 as a second distinct source. K19 attributes its heat-pump figures to the IEA report behind K18 (B, gaps 1).
   - (b) The count is 12.0% below the C3 edge (outside the 10% threshold).
   - Under either one it falls to Σ19, rank 9, and **Graduation 2027 (row 13)** takes fifth place. The top 5 is then r3's: rows 1, 2, 3, 5, 13.
   - It also drops to #6 if two of rows 4, 6, 7, 9 reach Σ20 together, since its G3 loses the tie-break to their G4.
5. **Abstract gradient/iridescent backgrounds** (row 5, Σ19): gradients, iridescent and holographic textures for UI and slides. Guardrails: similar-content rejection risk (K14), strict variety within the 3-variant limit (DL-PS-1§5), near-duplicate check against the portfolio (DL-PS-1§5.2). Depends on a weakness: it is #5 only because its G5 wins a tie among seven themes at Σ19. Supply is extreme (15.5M) and D rests on interpretation (D3 int). r1 left it out on judgment; the brief requires the top 5 to follow the scores. It is the most exposed place: any one of five sensitivities below moves it to #6.
- **Alternates** (by rank): Graduation 2027 first (rank 6, no people; it re-enters if row 10 loses D4 or C4), then Earth Day 2027 (rank 7), then local cuisine flat lays (rank 8).
- **Later wave:** the people themes (rows 8, 15, 21, 11, 24), once the agencies' AI-people facts are VERIFIED. Row 8 would enter the top 5 at C5 (table below). If it did, the brief puts it there ("unless the scores put them there"), and it would need those facts before any R2 work.

**Sensitivities that would change the top 5** (one change at a time, other scores as stated; not scored; evidence from K17 counts):

| # | trigger | kind | evidence | new score and rank | effect on the top 5 |
|---|---|---|---|---|---|
| S1 | row 10 read as D3 (K19 not distinct from K18) | demand-rubric reading | K18, K19 (B) | row 10 Σ19, rank 9 | row 10 out; Graduation (row 13) in at #5 → rows 1, 2, 3, 5, 13 |
| S2 | row 10 count above 500k → C3 | band edge, −12.0% (outside 10%) | `solar panels house` 440,241 | row 10 Σ19, rank 9 | as S1 |
| S3 | row 8 count below 150k → C5 | band edge, +1.5% (within 10%) | `multiracial family` 152,290 | row 8 Σ20, rank 5 (G2 behind rows 3, 10) | row 5 out; **people theme** row 8 in at #5 |
| S4 | row 9 scored on `earth day` → C3 | query (C2 only because `green living` outranks `earth day`) | 1,747,962 vs **3,382,279** | row 9 Σ20, rank 3 (C3 beats row 3's C2) | row 5 out; row 3 → #4, row 10 → #5 |
| S5 | row 7 scored on `cosmetic mockup` → C3 | query (broad "products" counts set C1) | 1,690,742 vs **18,264,121** | row 7 Σ20, rank 3 | row 5 out; row 3 → #4, row 10 → #5 |
| S6 | row 4 scored on `food flat lay` → C2 | query; also band edge +11.1% | 2,615,871 vs **7,778,401** | row 4 Σ20, tied with row 3 on G, C, R and L (#3/#4, AM-0007 cannot separate them) | row 5 out; row 10 → #5 |
| S7 | row 6 count below 7M → C2 | band edge, +12.6% (outside 10%) | `easter` 7,881,185 | row 6 Σ20, rank 4 (behind row 3 on L) | row 5 out; row 10 → #5 |
| S8 | any two of S4–S7 together | combination | — | two Σ20 rows with G4 | row 10 (G3) also drops to #6, together with row 5 |

No other band-edge or query alternative changes the top 5. Checked: row 1 at C3 (Σ21, still #1), row 13 at C2, row 17 at C3, row 18 at C2, row 24 at C2, row 14 at L4.

#### Contradictions and gaps
1. **Demand.**
   - No candidate agency publishes demand volumes, so every D is an estimate with a basis label.
   - K5 (2025-07) is stale. K20 (2025-07) is EXPIRED and UNVERIFIED, and no score depends on it (FND-3).
   - K3 has no publication date of its own, which caps row 15 at D4.
   - Row 10's D4 counts K18 and K19 as distinct sources: different publishers, and K19 has a heat-pump figure that K18's page lacks. But K19 attributes its figures to IEA WEI 2026, the report behind K18. Read as one source, row 10 is D3 and the top 5 reverts to r3's (S1).
2. **Competition scope.** Adobe Stock only, en-US, logged out, counts include AI content (Generative AI filter at "All"). Dreamstime, 123RF and Vecteezy not measured; Magnific is out (DR-0018).
3. **Query matching** (interpretation; Adobe's matching rules not checked). Multi-word queries behave unevenly.
   - Some return far more than a narrower sibling: `spring gardening` 24.6M vs `seedling` 2.0M; `skincare products` 18.3M vs `cosmetic mockup` 1.7M; `food top view` 7.8M vs `food flat lay` 2.6M.
   - Others return less than a subset: `surreal still life` 158,881 vs `surreal food` 228,419.
   - Under AM-0011's highest-count rule, the broad results set C for rows 4, 7 and 18. Row 9 is C2 only because `green living` (3,382,279) outranks `earth day` (1,747,962).
   - Sensitivities (not scored; section F table):
     - row 7 at C3 (`cosmetic mockup`) → Σ20, rank 3, and row 5 leaves the top 5 (S5);
     - row 4 at C2 (`food flat lay`) → Σ20, tied with row 3 on every tie-break, and row 5 leaves the top 5 (S6);
     - row 9 at C3 (`earth day`) → Σ20, rank 3, and row 5 leaves the top 5 (S4);
     - row 18 at C2 → Σ18, no top-5 effect;
     - row 1, if C were set by the sum of its three counts (571,332, an upper bound on the union) → C3, Σ21, still #1.
   - So top-5 place 5 depends on how these queries match. If two apply together, place 4 does too (S8).
4. **Abstract backgrounds (#5)** owes its place to the G tie-break among seven Σ19 rows. Supply is extreme and similar-content risk is noted [K14]. It is displaced by any one of S3–S7.
5. **K20.** EXPIRED (published 2025-07-29; 30-day TTL). Gartner's newer 2026 forecast isn't confirmed on a primary page, and the two reports disagree on growth (11.6% vs 13.3%). Score unaffected: row 20 is D3 with or without K20. Listed for the cross-provider check (Implication 7).
6. **Lead time.**
   - Measured from 2026-11-14, the reference date fixed for all revisions by DR-0046 (3). Row 25 (Valentine's Day, 3.0 months) therefore stays a candidate. Measured from 2026-11-15 it would be 2.97 months out; DR-0046 settles that this is not used.
   - Rows 17 and 18 assume the season starts at the March equinox (20 Mar 2027, K28, single secondary source). If meteorological spring (1 Mar) is used, both get L3 and Σ16.
   - Indoor seed starting may begin in February (interpretation, no source). An anchor before 14 Feb would exclude row 18.
   - Tax Day is treated as a single day. If "tax season" (opening about late January, estimate) were the event, row 14 would fail the filter.
   - Scored on the UK date (7 Mar), Mother's Day would get L3 and Σ19, rank 6. It would leave the top 5 and Graduation would enter. The row is defined by the US date, so this is a scope choice, not a band-edge or query sensitivity.
   - The agencies' generic search-timing statements (K27) aren't used (DR-0026).
7. **Calendar.**
   - Holi: 23 Mar (K24, K11) vs 22 Mar (K22, K23), unresolved; L4 on either date.
   - Eid depends on moon sighting. Lunar New Year rests on one secondary source.
   - Tax Day was derived; no IRS notice was checked.
   - Graduation and summer season starts are estimates.
8. **Unchanged from r2.** The AI-saturation figure (K13) is stale and disputed. The tension between authenticity and AI people is interpretation. Generation-fit evidence dates from 2023–2025.
9. **AM-0010.** Every web claim here was read via summary. Dates, spending figures and calendar facts need a direct read of the original page (browser or cross-provider check) before any becomes VERIFIED.

#### Implications (options for the decision-maker)
1. Adopt the top 5 as scored for RS-PS-02: rows 1, 2, 3, 10, 5 (impact S).
2. Treat #4 home energy transition as conditional on its D4 reading and its band edge (S1, S2). If the orchestrator or Principal reads "distinct source" as "distinct underlying report", row 10 is D3 and Graduation 2027 returns at #5. Defining that term would be a rule-set matter (I; rule-set feedback).
3. Treat #5 abstract backgrounds as conditional, with Graduation 2027 as first alternate. Any one of S3–S7 displaces it (S). If S3 applies, a people theme enters and needs the agencies' AI-people facts VERIFIED first. Substituting it without such a trigger (extreme supply, tie-break entry) is a judgment override. It needs a Principal decision, since the brief requires the top 5 to follow the scores (S).
4. Accept the query-matching sensitivity (gaps 3) as disclosed. Or, at the next cycle, amend RS-PS-01: before scoring, check that each multi-word query's count is consistent with its narrower siblings, or prefer queries whose matching has been verified (I).
5. Run the people themes as a later wave once the agencies' AI-people facts are VERIFIED (S).
6. Re-collect counts if RS-PS-02 starts after the 30-day TTL on F-?24 (S).
7. In the cross-provider check (P-RES§5, AM-0010), read Gartner's current security-spending forecast to replace expired K20 (F-?23). Also read K19's original page to confirm which report its heat-pump figures come from (S1) (S).

#### Facts for register (all UNVERIFIED; AM-0010 direct read required before VERIFIED)

| F-? | statement | scope | source | proposed TTL |
|---|---|---|---|---|
| F-?1 | Western Easter 2027 = 28 Mar | PS calendar | K8; K24 (Good Friday 26 Mar) | until 2027-03-28 |
| F-?2 | Orthodox Easter 2027 = 2 May | PS calendar | K8 (single source) | until 2027-05-02 |
| F-?3 | UK Mothering Sunday 2027 = 7 Mar (derived: Easter minus 21 days) | PS calendar | K8, derived | until 2027-03-07 |
| F-?4 | US Mother's Day 2027 = 9 May (second Sunday in May) | PS calendar | K10, derived | until 2027-05-09 |
| F-?5 | Valentine's Day 2027 = 14 Feb (fixed date) | PS calendar | derived | until 2027-02-14 |
| F-?6 | St Patrick's Day 2027 = 17 Mar; Earth Day 2027 = 22 Apr (fixed dates) | PS calendar | derived | until each event |
| F-?7 | Holi 2027 = 23 Mar (gazetted in India; US page). Contradicted: panchang sources give 22 Mar, Holika Dahan 21 Mar | PS calendar | K24, K11 vs K22, K23 | until 2027-03-23 |
| F-?8 | Eid al-Fitr 2027 about 9–10 Mar (moon sighting; India gazetted 10 Mar, may change) | PS calendar | K9, K24 | 30 d (AM-0009) |
| F-?9 | Ramadan 2027 starts about 8 Feb (moon sighting) | PS calendar | K9 | 30 d |
| F-?10 | Lunar New Year 2027 = 6 Feb | PS calendar | K12 (single secondary) | until 2027-02-06 |
| F-?11 | US Tax Day 2027 = 15 Apr (derived; no IRS notice checked) | PS calendar | derived | until event; needs a source before any R2 use |
| F-?12 | March equinox 2027 = 20 Mar (20:25 UTC) | PS calendar | K28 (single secondary) | until 2027-03-20 |
| F-?13 | Adobe: perennial categories; sustainability and food-production trend; multigenerational and multiracial families in high demand; upload about 3 months ahead | Adobe Stock | K1a | 90 d |
| F-?14 | Adobe: most seasonal content features Christian holidays; family-demand statement repeated | Adobe Stock | K1b | 90 d |
| F-?15 | No candidate agency publishes a buyer search window for a specific event; only generic statements exist | Adobe, 123RF, Dreamstime, Vecteezy | K27, K25 | 90 d |
| F-?16 | NRF 2026: Valentine's Day $29.1B expected (US) | US market | K26 | 30 d |
| F-?17 | NRF 2026: Easter $24.9B expected (US) | US market | K6 | 30 d |
| F-?18 | NRF 2026: Mother's Day $38B expected (US) | US market | K7 | 30 d |
| F-?19 | Adobe 2026 trends; +150% since 2024 for keywords related to the 2026 trends taken together | market | K2 | 30 d |
| F-?20 | Getty mid-2026: AI is the top keyword; shift to blue-collar and everyday scenes (page has no publication date) | market | K3 | 30 d |
| F-?21 | IEA (2026-05-28): about $665bn renewables, $365bn solar in 2026 | market | K18 | 30 d |
| F-?22 | Heat-pump sales in Europe +17% (Q1 2026); global sales flat (2025); attributed on the page to IEA WEI 2026 | market | K19 | 30 d |
| F-?23 | Gartner: $240bn security spending forecast for 2026 (July 2025 forecast); a newer forecast is reported but unconfirmed | market | K20 | **file as EXPIRED** (published 2025-07-29, 30 d TTL); cross-provider check to read Gartner's current forecast |
| F-?24 | Adobe Stock counts for the 45 theme-wide queries (2026-11-15) plus the 7 r2 counts reused for rows 5, 16, 19, 22, 23, 24, 25 (2026-11-14); en-US, logged out, filter All | Adobe Stock | K17 (three run files) | 30 d |
| F-?25 | Adobe Stock about 48% AI (Apr 2025), disputed | Adobe Stock | K13 | file as EXPIRED; refresh |
| F-?26 | Image-model failure modes (hands, text, counting, faces) | generation | K15 | 180 d |

#### Open questions
None blocking. The decision options are in Implications 2, 3, 4 and 7.

#### Rule-set feedback (from A1 r3; noted only, method unchanged)
1. AM-0011's highest-count rule lets one loosely matched broad query set C (e.g. `skincare products` 18.3M vs `cosmetic mockup` 1.7M). It also pushes multi-query rows towards lower C (gaps 3; S4–S6).
2. RS-PS-01 doesn't say how a mixed or partly contrary demand signal counts. It also doesn't define "distinct source" when one page reports another report's figures (row 10, K18/K19; S1).
3. AM-0011 doesn't say whether band-edge-flip consequences must be stated. This revision states them (D, F table) because the A1 r3 audit and the brief's scope item 5 asked for it.

**criteria**
1. ✓ RS-PS-01§4.1: 25 candidates, all scored (at least 15 required), 5 recommendations. Every score is measured (C), derived (L Dv), labelled estimate with its basis (D, G, R, some L), or rule (evergreen L). Every D follows the stated rubric; row 10 is D4 for two category-level signals from distinct sources (B). No IP-dependent themes (E). All 12 seasonal themes dated (facts table; estimates marked).
2. ✓ Each row has use cases, demand evidence with basis, competition queries with counts, five labelled scores, a people flag and risks (C).
3. ✓ 13 of 25 evergreen (52%), above one third.
4. ✓ Method stated for each signal (B), with query plan, protocol, session window and run files (D, K17).
5. ✓ Every competition query covers its whole theme or names its aggregation: highest of up to three queries set before measuring (B, C, query plan; AM-0011). Rows within 10% of a band edge listed with consequences, plus three just outside that would change the top 5 (D).
6. ✓ The top 5 follows the scores: ranks 1–5 in raw order with AM-0007 tie-breaks. Every band-edge or query sensitivity that would change the top 5 is stated next to the recommendations (F table S1–S8; gaps 3–4).
7. ✓ One consolidated document; no change packets.

self-check: P-RES§3 ✓ · L6 ✓ · scope ✓
- Primary sources first: NRF, IEA, Gartner, Government of India, Adobe.
- Single-source and derived dates flagged. Contradictions reported, not resolved: Holi date, Gartner growth figure, query-matching behaviour, K18/K19 provenance overlap.
- Expired facts flagged (K20, F-?23, F-?25) and not relied on for any score (L6§5.3).
- No IP-dependent themes. No people themes in the top 5 as scored; S3 would bring one in and is disclosed. Guardrails for each top-5 cluster. No health claims.
- At most one short quoted phrase per source. Web claims marked read via summary (AM-0002, AM-0010). TTLs per AM-0009.
- No new themes, bands, rubrics or measurements. No other agencies' counts.
- No shot lists, prompts, agency selection or earnings forecasts.
- Questions kept out of the report: none were needed, so there is no QBATCH.

```
=== END RESEARCH ===
```
