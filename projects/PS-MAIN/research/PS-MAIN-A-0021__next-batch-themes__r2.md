=== RESEARCH PS-MAIN-T-0025 r2 ===
from: RES (Deep Research subagent, T-0025)   to: ORCH-PS-MAIN
producer model: Claude Opus 5.5   artifact: PS-MAIN-A-0021 r2 (supersedes r1)   status: SUBMITTED, not accepted (K§2.4; acceptance belongs to ORCH-PS-MAIN, L4§8)
project: PS-MAIN   risk: R1   date: 2026-11-27   rule set: RS-PS-01@1.1.0
stamp: K@1.0.0 DC-PS@1.0.0 L2@1.0.0 L3@1.0.0 L6@1.1.0 DL-PS-1@1.1.0 P-RES@1.1.0 RS-PS-01@1.1.0 + AM-0015..AM-0017
refs: BRIEF PS-MAIN-T-0025 · AUDIT PS-MAIN-T-0025 A1 r1 (FAIL; projects/PS-MAIN/audits/PS-MAIN-T-0025__A1-audit__r1.md) · A-0009 r3 (rubric, sources K1a–K28; r4 scoring per DR-0049) · A-0011 r3 · A-0017 r17 §2 · runs/PS-MAIN-canary-outcome-review-20261127__r1.md · DR-0026, DR-0046, DR-0048, DR-0049, DR-0054, DR-0148, DR-0149, DR-0150 · F-0008, F-0013, F-0018, F-0103, F-0113, F-0116, F-0125..F-0132
target path: projects/PS-MAIN/research/PS-MAIN-A-0021__next-batch-themes__r2.md
filing: verbatim as returned by the researcher (the researcher has no write tool); filed by ORCH-PS-MAIN with no edits.

## Change note r1 → r2
| FND | severity | fix in r2 |
|---|---|---|
| FND-1 | Major | I searched for a dated, podium-specific demand signal on 2026-11-27: agency pages, Adobe contributor help, and mockup trend posts. I found none; the one mockup-trend post found (Screenhance, 2026-02-24, updated 2026-08-31) does not mention podiums. I did find one category-level signal from the allowed list of published spending data: US Census Q3 2026 e-commerce sales (N10). Under the A-0009 rubric, one category-level signal = D3. The basis changes from *none* to *int*; the score and rank (Σ20, rank 5) do not. Podium stays in the recommendation by score order. Swapping in back-to-school (rank 7, NRF-backed) is offered as Implication 2. |
| FND-2 | Minor | Removed "passed" for all future dates; only Valentine's Day's Adobe live-by date (14 Nov) has actually passed. Added an explicit pipeline-duration assumption (§D, an estimate). Verdicts are now reachable / marginal / not reachable under that assumption, per agency. The Easter verdict now shows the open Dreamstime and 123RF windows. The Dreamstime hold (DR-0149(3)) is noted. |
| FND-3 | Minor | Every sibling query was re-measured on 2026-11-27 (15 queries). All 52 queries are now same-day counts, and the carry-over rule is no longer used. No band or rank changed. |
| FND-4 | Minor | Named the D5 clause for Graduation and showed the D4, C2 and both-together consequences for the top 6 (§C sensitivities). |
| FND-5 | Minor | WebFetch counts kept and disclosed (§B). The substitution question is moved to the separate QBATCH (Q-?1) after this packet. |
| FND-6 | Minor | Producer, model and status header added. DR-0149 and DR-0150 added to refs. Orchestrator to file verbatim. |
| FND-7 | Minor | Every date and timing claim is now sourced or labelled: Eid, Ramadan and LNY to K9/K24/K12; Tax Day to the IRS rule plus TaxAct (N11); season starts labelled E (unsourced estimate); review-time claims removed (no submission timestamps in the inputs). F-0018 added to refs. |
| FND-8 | Note | NRF figures labelled as forecasts / survey-based projections. |
| FND-9 | Note | G6 skyline concept now reads "generic, unidentifiable skyline" (and it is a cut concept). |
| FND-10 | Note | Month convention stated: days ÷ 30.44, one decimal. Values recomputed: St Patrick's 3.6, spring 3.7, summer 6.1, Father's Day 6.7. L bands are set by calendar dates, so no L score changed. |
| FND-11 | Note | Allocation fitted to the profile's 20–50 batch size: 50 images. Notes for the Orchestrator (brief stamp; A2 required as the first task under RS-PS-01@1.1.0) are in "Notes for ORCH". |
| FND-12 | Note | Concept ranking basis stated (§G); the cut concepts are named per theme. |
| FND-13 | Note | Independence Day demand checked. NRF 2026 survey (N12) is a theme-specific dated signal → D4. Row rescored to Σ19, rank 12. |
| FND-14 | Note | Per-theme 123RF approvals are now labelled as inferred (item names not read). Adobe outcome updated from DR-0150. |
| r1 errors found in self-review | — | r1 said "39 queries"; the actual number was 37. r2 measures 52. The DR-0148 vs brief task-ID flag (r1 gap 1) is withdrawn: DR-0149(2) settles it. |

QUESTION: Which 4–6 themes, and which concepts within them, should the next batch (at most 50 images, profile 20–50) use so it sells and passes review at Adobe Stock, Dreamstime and 123RF?
DECISION INFORMED: the themes and concepts for the next RS-PS-02 shot list.

## ANSWER (confidence: medium on competition and timing; low–medium on demand)
1. I scored 25 candidates: 10 evergreen (40%) and 15 seasonal, all dated. Valentine's Day, Lunar New Year and the start of Ramadan 2027 are excluded because they are under 3 months away.
2. Score order:
   - (1) surreal/playful still life, Σ22
   - (2=) Graduation 2027, Σ21
   - (2=) Father's Day 2027, Σ21
   - (4) Mother's Day 2027, Σ21
   - (5) product podium / display backgrounds, Σ20 (D3 *int*, Census e-commerce)
   - (6) sustainable food / vertical farming, Σ20
3. Recommendation: these 6 themes, **50 images**: MOM 10 · GRAD 10 · SUR 9 · FATHER 8 · PODIUM 6 · FARM 7. Mother's Day and Graduation go first; they need files live by about early February 2027.
4. Pilot themes:
   - Keep surreal, Mother's Day, Graduation and vertical farming.
   - Pause home energy (rank 8).
   - Drop abstract gradients for now: C1 with 15.5M results, and it has the highest "too general" and similar-content exposure.
5. Under the pipeline assumption in §D (live about 25 Dec 2026 – 8 Jan 2027, an estimate):
   - Not reachable for Adobe: Eid, St Patrick's Day, early spring. Easter is marginal for Adobe; its Dreamstime and 123RF windows are open.
   - Reachable: Tax Day and Earth Day (tight); Graduation, Mother's Day, Father's Day, summer, 4 July, back-to-school.
6. Canary (acceptance only, not demand):
   - 123RF approved 10/10 (item names not read).
   - Adobe accepted 9/10 (DR-0150); one was rejected, reason pending.
   - Dreamstime refused 12/12 on metadata, and Dreamstime is now on hold (DR-0149(3)).
7. Main uncertainties:
   - Counts were read through WebFetch (QBATCH Q-?1).
   - Graduation and back-to-school are within 3% of a band edge.
   - Demand rests mostly on NRF forecasts, read as a proxy for stock demand.
   - Podium's demand is category-level only.

## A. Findings
All web sources were accessed on 2026-11-27 and **read via summary** (AM-0002/AM-0010). None of them is a sole basis for VERIFIED.

| K | claim (paraphrased) | source | published | confidence |
|---|---|---|---|---|
| N1 | Adobe Stock result counts for 52 queries (table C), all read on 2026-11-27. Reference `surreal food`: 228,737, against 228,419 on 2026-11-15 (+0.14%). | stock.adobe.com/search?k=<query>&search_type=usertyped (logged out; result line "… in all") | live | high as read / medium as a competition proxy |
| N2 | NRF forecasts record US Father's Day spending of $27.9B (2026; $24B in 2025). Planned gifts: cards 60%, clothing 58%, outing 55%, gift cards 52%. | https://nrf.com/media-center/press-releases/father-s-day-spending-to-hit-record-27-9-billion | 2026-06-10 | high (primary; forecast) |
| N3 | NRF expects record US graduation spending of $7.2B (2026); 39% plan to buy a gift. | https://www.nrf.com/research-insights/holiday-data-and-trends/graduation | 2026-05-19 (page metadata) | high (primary; forecast) |
| N4 | NRF projects record back-to-school (K-12) spending of $43.3B and back-to-college spending of $103.5B (2026). | https://nrf.com/media-center/press-releases/majority-of-back-to-school-shoppers-get-a-head-start-on-the-season | 2026-07-14 | high (primary; forecast) |
| N5 | Adobe's four 2026 trends: All the Feels, Connectioneering, Surreal Silliness, Local Flavor. | https://blog.adobe.com/en/publish/2025/12/09/four-creative-trends-define-marketing-2026 | 2025-12-09 | high (primary) |
| N6 | Dreamstime AI rules: AI statement in the description; the Illustrations and Clip Art/AI-generated category; generated faces only with a release; no rule on generic content stated. Library: 70,124,823 AI files. | https://www.dreamstime.com/ai-generated-images | n/s | high for the rules / medium for the count |
| N7 | Stocksy 2027 Visual Insights report (sponsored coverage); no data. | https://www.creativeboom.com/insight/stocksys-2027-visual-insights-report-explores-why-some-images-connect-with-audiences-and-others-dont/ | 2026-10-26 | low (context only) |
| N8 | Canary outcomes: 123RF dashboard shows APPROVED 10, PENDING 0, item names not read. Dreamstime 12 refusals ("info issues", which lists "info too general"), dated 11/23–11/26. | runs/PS-MAIN-canary-outcome-review-20261127__r1.md | 2026-11-27 | high (observation) |
| N8b | Adobe accepted 9/10, 1 rejected. Visible accepted: A-1019 lettuce, A-1016 pear, A-1026 bokeh, A-1022 bulb, A-1011 grad cap, A-1020 house, A-1013 tassel, A-1008 ranunculus. A-1014 and A-1009 were not visible. | DR-0150 | 2026-11-27 | high (Principal report + screenshot) |
| N8c | Dreamstime is on HOLD: past the alert threshold, the DL-PS-2§5.1 pause applies, and RS-PS-09 must come before any resubmission. The T-0025/T-0026 IDs are renumbered. | DR-0149 | 2026-11-27 | high (KB) |
| N9 | Canary subjects: SUR-S02, SUR-S09, HOME-S06, HOME-S13, GRAD-S04, GRAD-S11, FARM-S14, MOM-S15, MOM-S08, BG-S13. | A-0017 r17 §2; A-0011 r3 | 2026-11-16/22 | high (KB) |
| N10 | US retail e-commerce Q3 2026: $347.3B seasonally adjusted, +1.6% on the quarter and +10.4% on the year; 17.9% of total retail. | https://census.gov/retail/mrts/www/data/pdf/ec_current.pdf | 2026-11-19 | high (primary; category-level) |
| N11 | IRS: individual returns are due 15 April, moved to the next business day if it falls on a weekend or holiday (page reviewed 2026-05-22). TaxAct gives the 2027 deadline as 15 Apr 2027. Derived: 15 Apr 2027 is a Thursday. | https://www.irs.gov/filing/individuals/when-to-file ; https://blog.taxact.com/important-tax-dates-and-deadlines-2027/ | 2026-05-22 ; 2026-11-03 | high (rule) / medium (secondary) |
| N12 | NRF 2026 Independence Day survey: 87% plan to celebrate; record average food spend of $94.41 per person; no total given. | https://nrf.com/research-insights/holiday-data-and-trends/independence-day | 2026-06-24 (metadata) | high (primary; survey projection) |
| K-carried | From A-0009 r3 (F-0078..F-0102, UNVERIFIED): K1a (Adobe demand; about 3 months ahead), K2, K4, K5 (Shutterstock keywords, 2025-07-18), K6 (Easter $24.9B), K7 (Mother's Day $38B), K8 (Easter 28 Mar 2027), K9 (Ramadan about 8 Feb, Eid about 9–10 Mar 2027), K10 (Mother's Day 9 May 2027), K12 (LNY 6 Feb 2027, single secondary), K14 (opinion), K18, K19, K24 (India gazette: Id-ul-Fitr 10 Mar 2027), K25 (123RF 1–2 months, 2019), K27 (Dreamstime 2–3 months; no event windows), K28 (equinox 20 Mar 2027) | A-0009 r3 §A | as listed there | as there |
| F-0103 | Gartner forecasts $244bn security spending in 2026 | register (VERIFIED) | 2026-02-05 | high |

**Derived calendar facts:**
- Father's Day 2027 is Sun 20 Jun (the third Sunday; 1 Jun 2027 is a Tuesday).
- Mother's Day 2027 is Sun 9 May (1 May 2027 is a Saturday).
- 4 Jul, 14 Feb, 17 Mar and 22 Apr are fixed dates.

## B. Method
- **Rubric:** unchanged from A-0009 r3 §B.
  - D5 = an occasion with at least $20B of measured US spend, OR at least two primary signals including one theme-specific signal dated 2026.
  - D4 = at least one theme-specific signal, or two category-level signals.
  - D3 = one category-level signal, or broad use inferred.
  - Σ is the unweighted sum out of 25; ties broken by G, then C, then R, then L.
- **Competition (C).**
  - Queries were fixed before measuring; each set covers its whole theme; C is scored from the highest count (RS-PS-01§2.2).
  - **All 52 queries were measured on 2026-11-27.** The r1 sibling carry-over is not used.
  - Bands: <150k → 5; 150k–499,999 → 4; 500k–1,999,999 → 3; 2M–6,999,999 → 2; ≥7M → 1.
- **Disclosed deviations from DR-0026:**
  - Read through WebFetch (a summarising tool), not by the browser data job.
  - en-US not confirmed; result lines were in English and read "in all".
  - One read per query, one session; per-query times not captured.
  - Usertyped result URL used (DR-0046).
  - Whether this read can substitute for DR-0026 is Q-?1 in the QBATCH.
  - Dreamstime counts not collected.
- **Lead time (L):** to the event date (DR-0026).
  - Bands by calendar date: L5 on or after 27 Apr 2027; L4 27 Mar–26 Apr; L3 27 Feb–26 Mar; excluded before 27 Feb.
  - "Months" shown = days from 2026-11-27 ÷ 30.44, one decimal (display only).
  - Labels: Dv = dated event (source given); E = estimated season start, unsourced.
- **Acceptance risk:** not scored. It is an estimate per agency from N6, N8, N8b, N8c, F-0008, F-0013/F-0116 and K14 (opinion).

## C. Ranked table (all counts 2026-11-27; the count that sets C is in bold)
Acc.risk column: A = Adobe, D = Dreamstime, R = 123RF.

| rank | theme (type, date + source) | buyer use cases | demand evidence (basis) | competition (queries · counts) | D·C·G·L·R = Σ | lead time | acc.risk A/D/R | risks |
|---|---|---|---|---|---|---|---|---|
| 1 | Surreal/playful still life (evergreen; pilot) | ads, social, headers | K2 dir (2026-01-08); N5 dir (2025-12-09) | **`surreal food` 228,737** · `conceptual still life` 185,219 · `surreal still life` 159,299 | 4·4·5·5·4 = **22** | evergreen | M/M/L | AI oversupply; no artist styles |
| 2= | Graduation 2027 (season about 1 May, E) | schools, party retail, cards | N3 dir\* (2026, forecast) + K5 int (2025) | **`graduation` 1,944,134** | 5·3·4·5·4 = **21** | 5.1 mo | M/M/L | −2.8% from 2M; crests and text |
| 2= | Father's Day 2027 (20 Jun, derived) | retail, BBQ, grooming, cards | N2 dir\* ($27.9B forecast) | **`fathers day` 1,066,916** | 5·3·4·5·4 = **21** | 6.7 mo | M/M/L | tool and grill trade dress |
| 4 | Mother's Day 2027 (9 May; K10) | florists, retail, cards | K7 dir\* ($38B forecast) | **`mothers day` 2,931,963** | 5·2·4·5·5 = **21** | 5.4 mo | L/L–M/L | deadline; clichés |
| 5 | Product podium / display backgrounds (evergreen) | cosmetics, e-commerce, mockups | N10 int (Census e-commerce Q3 2026); no theme-specific signal found | **`podium background` 2,593,708** · `product podium` 2,210,728 · `podium mockup` 1,263,307 | 3·2·5·5·5 = **20** | evergreen | M–H/H/L–M | generic by nature; AI saturation [K14] |
| 6 | Sustainable food / vertical farming (evergreen) | agritech, ESG, food brands | K1a dir; K4 int | **`sustainable agriculture` 2,442,022** · `vertical farming` 541,089 · `hydroponics` 359,927 | 4·2·4·5·5 = **20** | evergreen | L–M/L/L | rack repetition |
| 7 | Back to school 2027 (about mid-Jul, E) | retail, education | N4 dir\* ($43.3B K-12, forecast) | **`back to school` 2,059,867** | 5·2·4·5·4 = **20** | ≈7.6 mo | M/M/L | +3.0% from 2M; supply trade dress |
| 8 | Home energy transition (evergreen) | installers, utilities | K18, K19 int (D4 per A-0009 r4; D3 under AM-0012) | **`solar panels house` 441,174** · `rooftop solar` 251,706 · `heat pump` 108,685 | 4·4·3·5·4 = **20** | evergreen | M/M/L | equipment plausibility |
| 9 | Abstract gradient/iridescent backgrounds (evergreen) | UI, slides | K2 int | **`abstract gradient background` 15,490,678** · `iridescent background` 1,577,366 | 3·1·5·5·5 = **19** | evergreen | H/H/L | extreme supply |
| 10 | Local cuisine flat lays (evergreen) | menus, recipes | K1a, K2 int | **`food top view` 7,789,486** · `food flat lay` 2,619,436 · `food flatlay` 572,745 | 4·1·4·5·5 = **19** | evergreen | M/L–M/L | +11.3% from 7M |
| 11 | Easter 2027 (28 Mar; K8) | retail, cards | K6 dir\* ($24.9B forecast) | **`easter` 7,878,625** | 5·1·4·4·5 = **19** | 4.0 mo | L/L–M/L | L4 by 1 day |
| 12 | US Independence Day 2027 (4 Jul, fixed) | retail, events, BBQ | N12 dir\* (2026 survey) | **`fourth of july` 1,587,017** · `4th of july` 1,587,002 | 4·3·3·5·4 = **19** | 7.2 mo | M/M/L | flag geometry (G3) |
| 13 | Earth Day 2027 (22 Apr, fixed) | CSR, NGOs | K4, K1a int | **`green living` 3,389,554** · `earth day` 1,748,635 · `sustainable living` 1,671,499 | 4·2·4·4·4 = **18** | 4.8 mo | M/M/L | logos; globes |
| 14 | Unbranded skincare scenes (evergreen) | beauty e-commerce | K5 dir; K1a int | **`skincare products` 18,301,082** · `cosmetic products` 18,086,745 · `cosmetic mockup` 1,694,712 | 4·1·4·5·4 = **18** | evergreen | M/M/L | pseudo-text; no health claims |
| 15 | Pets at home (evergreen) | pet retail | none | **`pet at home` 2,689,163** | 3·2·3·5·5 = **18** | evergreen | M/M/L | anatomy |
| 16 | US Tax Day 2027 (15 Apr; N11) | accountants, fintech | none | **`tax time` 105,650** · `tax day` 49,491 · `tax season` 46,652 | 3·5·2·4·4 = **18** | 4.6 mo | M/M/L | digits |
| 17 | Eid al-Fitr 2027 (about 9–10 Mar; K9, K24) | MENA/SEA retail | K25 dir (2019) | **`eid al fitr` 1,526,948** | 4·3·4·3·3 = **17** | 3.4 mo | M/M/L | sacred text |
| 18= | Summer beach travel 2027 (about 1 Jun, E) | travel | none | **`vacation beach` 15,298,954** | 3·1·4·5·4 = **17** | ≈6.1 mo | M/M/L | landmarks |
| 18= | Summer refreshment still life (about 1 Jun, E) | beverage, cafés | none | **`summer fruits` 11,676,048** · `summer drinks` 6,486,774 · `iced drinks` 4,063,032 | 3·1·4·5·4 = **17** | ≈6.1 mo | M/L–M/L | refraction |
| 20 | Cybersecurity/data privacy (evergreen) | IT, SaaS | F-0103 int | **`cyber security` 4,250,513** · `cybersecurity` 2,633,724 · `data privacy` 2,530,231 | 3·2·3·5·4 = **17** | evergreen | M/M/L | UI gibberish |
| 21 | St Patrick's Day 2027 (17 Mar, fixed) | bar/retail | none | **`st patricks day` 642,932** | 2·3·4·3·4 = **16** | 3.6 mo | M/M/L | narrow market |
| 22 | Spring cleaning (from 20 Mar; K28, E) | home services | none | **`spring cleaning` 2,134,706** · `home refresh` 786,133 | 3·2·4·3·4 = **16** | ≈3.7 mo | M/M/L | +6.7% from 2M |
| 23= | Spring gardening (from 20 Mar; K28, E) | garden retail | K1a int | **`spring gardening` 24,623,226** · `seedling` 2,034,593 | 3·1·4·3·5 = **16** | ≈3.7 mo | L/L/L | loose matching |
| 23= | Spring flowers, named species (from 20 Mar; K28, E) | florists, cards | K1a int | **`spring flowers` 34,152,932** · `tulips` 3,391,773 · `daffodils` 546,125 | 3·1·4·3·5 = **16** | ≈3.7 mo | L/L/L | loose matching |
| 25 | Cozy home interiors (evergreen) | real estate, décor | none | **`cozy interior` 9,981,952** · `cozy room` 7,080,211 | 3·1·4·5·3 = **16** | evergreen | M/M/L | furniture trade dress |

**Ties:**
- Σ21: Graduation and Father's Day are tied on every tie-break; shown in calendar order. Mother's Day comes after them on C.
- Σ20: podium (G5) > farming (G4, C2, R5) > back-to-school (G4, C2, R4) > home energy (G3).
- Σ19: abstract (G5) > cuisine (L5) > Easter (L4) > Independence Day (G3).
- Σ18: Earth Day (G4, C2) > skincare (G4, C1) > pets (G3) > Tax Day (G2).
- Σ17: Eid (C3) > summer beach = summer refreshment (tied on all) > cybersecurity (G3).
- Σ16: St Patrick's > spring cleaning > spring gardening = spring flowers > cozy.

**Band edges (≤10%):**
- Graduation: −2.8% from 2M.
- Back to school: +3.0% from 2M.
- Spring cleaning: +6.7% from 2M.
- Just outside: home energy −11.8% from 500k; food top view +11.3% from 7M; Easter +12.6% from 7M.

**L edges:** Easter is 1 day past the L4 edge; Earth Day is 5 days before the L5 edge; Graduation (E) is 4 days past the L5 edge.

**Sensitivities for the top 6:**
- **Graduation D5 (FND-4).** The clause used is "at least two primary signals including one theme-specific signal dated 2026". N3 (NRF, primary, theme-specific, 2026-05-19) and K5 (Shutterstock, primary, category-level, 2025-07-18) are distinct organisations, so the AM-0012 question does not arise.
  - At **D4** (if K5 is not counted, being stale): Σ20, rank 5 (G4, C3 ahead of farming). The top 6 is unchanged; farming moves to 6.
  - At **C2** (count −2.8% from the edge): Σ20, tied with back-to-school on every tie-break at rank 6=. The 6th slot becomes a Graduation / back-to-school tie.
  - At **D4 and C2** together: Σ19, rank 9. Graduation leaves the top 6 and back-to-school (rank 6) enters.
- **Back-to-school at C3:** Σ21, 2=. Vertical farming leaves the top 6.
- **Podium:** Σ20 at D3, whether the basis is *int* (N10) or *none*. At C3 (`podium mockup` matching) → Σ21.
- **Surreal:** D5 if the two Adobe posts count as distinct sources (AM-0012) → Σ23, no rank change.
- **Home energy:** D3 → Σ19.

**Not scored:**
- People themes (A-0009 rows 8, 11, 15, 21, 24): the pilot is people-free (DR-0054).
- Excluded on timing: Valentine's Day (14 Feb, 2.6 mo), LNY (6 Feb, K12, 2.3 mo), Ramadan start (about 8 Feb, K9, 2.4 mo).
- IP and editorial exclusions per A-0009 §E.

## D. Seasonal calendar from 2026-11-27
**Agency horizons** (interpretation; no event window is published, K27):
- Adobe: about 3 months (K1a).
- Dreamstime: 2–3 months (K27, interview).
- 123RF: 1–2 months (K25, 2019, stale).

**Review times:** not established. The inputs hold no submission timestamps, so I derive no durations.

**Dreamstime:** submissions are on HOLD until the RS-PS-09 analysis (DR-0149(3)). The Dreamstime windows below apply only once the hold lifts.

**Pipeline-duration assumption (estimate, unsourced beyond the KB dates):**
- Pilot pace: the ranking was accepted 2026-11-15 (DR-0049) and the first submissions were made by 2026-11-23 (Dreamstime refusal dates, N8). That is about 8 days for 10 files.
- The next batch adds:
  - the A1 and A2 audits on this research (first task under RS-PS-01@1.1.0, L4§2.1);
  - about 5× the files;
  - the Principal's curation review (AM-0016);
  - agency review time.
- Assumption: submission about 2026-12-18 to 2026-12-25, files live about **2026-12-25 to 2027-01-08**.
- Verdict rule: a live-by date after 8 Jan = reachable; 25 Dec–8 Jan = marginal; before 25 Dec = not reachable under the assumption. Those dates are still in the future, not passed.

| event (source) | date | days / mo | L | Adobe live-by (−3 mo) | Dreamstime live-by (−3 to −2 mo) | 123RF live-by (−2 to −1 mo) | verdict |
|---|---|---|---|---|---|---|---|
| Valentine's Day (fixed) | 14 Feb | 79 / 2.6 | excl. | 14 Nov (passed) | 14 Nov–14 Dec | 14 Dec–14 Jan | excluded by rule (<3 mo) |
| LNY (K12) / Ramadan start (K9) | 6 / about 8 Feb | 71–73 / 2.3–2.4 | excl. | 6–8 Nov (passed) | Nov–Dec | Dec–Jan | excluded by rule |
| Eid al-Fitr (K9, K24) | about 9–10 Mar | 102 / 3.4 | L3 | about 9 Dec: not reachable | 9 Dec–9 Jan: partly (late end) | 9 Jan–9 Feb: reachable | Adobe no |
| St Patrick's Day (fixed) | 17 Mar | 110 / 3.6 | L3 | 17 Dec: not reachable | 17 Dec–17 Jan: partly | reachable | Adobe no |
| Spring equinox (K28) | 20 Mar | 113 / 3.7 | L3 | 20 Dec: not reachable | 20 Dec–20 Jan: partly | reachable | Adobe no |
| Easter (K8) | 28 Mar | 121 / 4.0 | L4 | 28 Dec: marginal | 28 Dec–28 Jan: reachable | 28 Jan–28 Feb: reachable | Adobe marginal; others open |
| Tax Day (N11) | 15 Apr | 139 / 4.6 | L4 | 15 Jan: reachable (tight) | reachable | reachable | tight |
| Earth Day (fixed) | 22 Apr | 146 / 4.8 | L4 | 22 Jan: reachable (tight) | reachable | reachable | tight |
| Graduation (E) | about 1 May | 155 / 5.1 | L5 | about 1 Feb (DR-0056) | reachable | reachable | reachable |
| Mother's Day (K10) | 9 May | 163 / 5.4 | L5 | about 9 Feb (DR-0049) | reachable | reachable | reachable |
| Summer (E) | about 1 Jun | 186 / 6.1 | L5 | about 1 Mar | reachable | reachable | reachable |
| Father's Day (derived) | 20 Jun | 205 / 6.7 | L5 | about 20 Mar | reachable | reachable | reachable |
| Independence Day (fixed) | 4 Jul | 219 / 7.2 | L5 | about 4 Apr | reachable | reachable | reachable; next batch is fine |
| Back to school (E) | about 15 Jul | 230 / 7.6 | L5 | about mid-Apr | reachable | reachable | reachable; next batch is fine |

## E. Keep or drop the pilot themes
Own depth is small: 10 canary files, 1–2 per theme (N9), so market supply and score decide, not own-portfolio saturation.

- **123RF approval per theme is inferred.** The dashboard shows 10 approved, but item names were not read and U1–U3's status is not shown (N8).
- **Adobe per-file status** is from DR-0150.

| pilot theme | rank | Adobe (N8b) | 123RF (inferred) | verdict |
|---|---|---|---|---|
| Surreal | 1 | A-1016 accepted; A-1014 not visible (1 rejected file unidentified) | approved (inferred) | **Keep** |
| Mother's Day | 4 | A-1008 accepted; A-1009 not visible | approved (inferred) | **Keep, now** (live by about 9 Feb) |
| Graduation | 2= | A-1011 and A-1013 accepted | approved (inferred) | **Keep, now** (live by about 1 Feb) |
| Vertical farming | 6 | A-1019 accepted | approved (inferred) | **Keep, reduced** |
| Home energy | 8 | A-1020 and A-1022 accepted | approved (inferred) | **Pause** (G3) |
| Abstract gradients | 9 | A-1026 accepted | approved (inferred) | **Drop for now** (C1, 15.5M) |

Acceptance at 123RF and Adobe says nothing about demand or sales. The Dreamstime refusals were metadata, not image quality.

## F. Acceptance risk (estimates)
- **Adobe:** F-0008 (at most 3 similar; AI disclosure) and K14 (opinion: a tighter similar-content bar). Higher risk for podium; low for named florals and food production. The 9/10 canary is a positive signal (N8b).
- **Dreamstime:** N6, F-0013/F-0116, N8 ("info too general") and F-0113 (quota scaling). Prefer concepts with nameable subjects (D+). The current HOLD (N8c) defers all Dreamstime submissions.
- **123RF:** low (F-0018, F-0131/F-0132; N8).
- **All agencies:** people-free, text-free, no logos, trade dress or landmarks, no news content (DL-PS-1§3; L6§2).

## G. Recommended themes and concepts (50 images, one image per concept)
**Ranking basis within each theme (FND-12; estimate):**
1. Lower QC risk first (L before M, on the A-0011 §0 scale).
2. Then D+ (a nameable species, variety or material) first.
3. Then estimated breadth of buyer use (my judgment).
Cut concepts are the lowest-ranked; they are held as a reserve for later batches.

**Tags:** A = Adobe, D = Dreamstime, R = 123RF; D+ = specific subject.
**Rule for every concept:** check against the 10 canary files at shot-list stage (DL-PS-1§5.2).

**G1. Mother's Day 2027**: 10 images, no cuts. Rank 4; K7 $38B forecast; C2; live by about 9 Feb.
| # | subject | composition | copy space | why it sells | QC | tags |
|---|---|---|---|---|---|---|
| 1 | Coral ranunculus and white sweet peas in a plain ceramic vase | eye-level 3/4, right third | left two-thirds | florist promos | L | A D+ R |
| 2 | Pink hydrangea in kraft wrap with a ribbon on a porch step | low side, right half | left half | garden centres | L | A D+ R |
| 3 | Pancakes with berries and edible violas on a plain plate | 45°, lower right | upper left | brunch promos | L | A D+ R |
| 4 | Floral border of peonies, tulips and eucalyptus around a blank centre | top-down, full bleed | centre | card and banner backgrounds | M (repetition) | A D+ R |
| 5 | Lavender tea in a glass cup with a dried lavender bundle | window light, lower left | top and right | self-care | M (glass) | A D+ R |
| 6 | Pastel macarons and a lilac sprig on a cake stand | eye-level, right half | left half | bakeries | M (repeated shapes) | A D+ R |
| 7 | Potted basil and thyme, blank seed packets, empty garden gloves | top-down, potting bench | right third | garden gifts | M (pseudo-text) | A D+ R |
| 8 | Unbranded spa set: blank jars, rolled towels, petals | top-down, edges | centre | spa vouchers | M (pseudo-text) | A D R |
| 9 | Plain kraft gift bag with tissue paper and tulips | eye-level, left third | right two-thirds | retail | M (bag text) | A D R |
| 10 | Blank velvet box with a pearl necklace on blush silk | close 3/4 | top half | jewellery promos | M (pearl strand) | A D R |

**G2. Graduation 2027**: 10 images, no cuts. Rank 2=; N3 + K5; C3 (edge); live by about 1 Feb.
| # | subject | composition | copy space | why it sells | QC | tags |
|---|---|---|---|---|---|---|
| 1 | Nursing graduation: mortarboard with a generic stethoscope | top-down, lower right | upper left | nursing schools | L | A D+ R |
| 2 | Law graduation: mortarboard with a wooden gavel | low 3/4, right half | left half | law schools | L | A D+ R |
| 3 | Rolled diploma, a house key and a small plant ("next chapter") | side, right third | left two-thirds | banks, real estate | L | A D R |
| 4 | Mortarboard and paper plane on a blue gradient | side, lower left | upper right | career services | L | A D R |
| 5 | Preschool: small pastel mortarboard, crayons, tiny rolled diploma | top-down | right half | preschools | M (crayon wrappers) | A D+ R |
| 6 | STEM: mortarboard with safety goggles and a plain breadboard | top-down | top third | STEM programmes | M (markings) | A D+ R |
| 7 | Mortarboard on a closed laptop with a mug | 3/4, left half | right half | online degrees | M (laptop logo) | A D R |
| 8 | Gold confetti border, cap in one corner, blank centre | top-down, navy | centre | invitations | M (confetti) | A D R |
| 9 | Plain balloon arch over an empty dessert table | wide eye-level | centre and top | party retail | M (strings) | A D R |
| 10 | Mortarboard on a coat hook beside a plain backpack | eye-level, right third | left two-thirds | school-to-work | M (trade dress) | A D R |

**G3. Surreal/playful still life**: 9 images. Cut #10 and #11. Rank 1; K2/N5; C4.
| # | subject | composition | copy space | why it sells | QC | tags |
|---|---|---|---|---|---|---|
| 1 | Waffle cone holding a cumulus-cloud scoop | pastel blue, lower left | right half | summer and "dreams" ads | L | A D+ R |
| 2 | Monstera leaf sprouting from a teacup | 3/4, right third | left two-thirds | growth and sustainability | L | A D+ R |
| 3 | Popsicle of frozen viola and pansy petals | top-down, pastel pink | right half | beauty and summer | L | A D+ R |
| 4 | Armchair upholstered in pink cotton candy | eye-level, left third | right two-thirds | comfort and sale humour | L | A D R |
| 5 | Lemon wearing a tiny knitted sweater | eye-level, pastel yellow | left half | winter vitamins | M (knit) | A D+ R |
| 6 | Pineapple wrapped in a striped wool scarf | eye-level, right half | left half | tropical-winter sale | M (knit) | A D+ R |
| 7 | Coffee foam forming a cloud that rains into the saucer | side, lower third | top | burnout / café ads | M (liquid) | A D R |
| 8 | Toast lifted from a plain toaster by balloons | side, lower right | upper left | breakfast ads | M (strings) | A D R |
| 9 | Real donut floating like a life ring on a pool | top-down | upper half | summer food ads | M (water) | A D R |
| 10 (cut) | Watermelon-half "pool" with a plain rubber duck | 45° | top third | summer | M (refraction) | A D R |
| 11 (cut) | Paper boat in a cup of black tea | close side | top | calm / break | M (liquid) | A D R |

**G4. Father's Day 2027**: 8 images. Cut #9 and #10. Rank 2=; N2 $27.9B forecast; C3; live by about 20 Mar.
| # | subject | composition | copy space | why it sells | QC | tags |
|---|---|---|---|---|---|---|
| 1 | Golf ball on a tee with a gift ribbon, green turf | low macro | top half | golf retail; "outing" 55% [N2] | L | A D R |
| 2 | Ribeye steaks with rosemary on a charcoal grill, light smoke | close 3/4 | top third | BBQ retail | M (smoke, grate) | A D+ R |
| 3 | Fly-fishing reel and flies on dock planks | top-down | left third | outdoor retail | M (reel) | A D+ R |
| 4 | Pour-over coffee kit with beans on walnut | 45°, right half | left half | cafés | M (glass) | A D+ R |
| 5 | Gift box: plain navy tie, unbranded wallet, cufflinks | top-down | right half | clothing 58% [N2] | M (logo) | A D R |
| 6 | Workbench with plain hand tools (no tape measure) and a wrapped gift | 3/4, left half | right half | DIY retail | M (trade dress) | A D R |
| 7 | Unbranded grooming kit on slate | top-down | top half | grooming retail | M (pseudo-text) | A D R |
| 8 | Enamel camp mug and lantern by a campfire at dusk | low side | upper right | outdoor brands | M (fire) | A D R |
| 9 (cut) | Tie-shaped cookies, plain icing | top-down | right half | bakeries | M (icing text) | A D R |
| 10 (cut) | Blank kraft card with a paper-cut tie and crayons | top-down | card face | cards 60% [N2] | M (crayon text) | A D R |
Note: #10 serves the top NRF gift category but ranks last on QC risk under the stated basis.

**G5. Product podium / display backgrounds**: 6 images. Cut #7–#9. Rank 5; N10 int; C2. Dreamstime: send only the D+ items, after the hold lifts.
| # | subject | composition | copy space | why it sells | QC | tags |
|---|---|---|---|---|---|---|
| 1 | Two travertine cylinder plinths with a generic leaf shadow | straight-on | above | cosmetics placement | L | A D+ R |
| 2 | Wood-slice podium with moss and ferns | 3/4 | top and left | eco products | L | A D+ R |
| 3 | Green terrazzo block with a dried palm leaf | 3/4 | right half | summer and home goods | L | A D+ R |
| 4 | Peony-framed podium | front | centre top | seasonal crossover | L | A D+ R |
| 5 | Pastel peach arch, sphere and plinth | front | centre top | kids and confectionery | L | A D R |
| 6 | Round stone platform in shallow rippled water | low eye-level | top half | hydrating skincare | M (refraction) | A D+ R |
| 7 (cut) | Black marble steps with a brass rim, spotlight | front | top third | luxury | M (reflections) | A D+ R |
| 8 (cut) | Ice-block podium with frost | low side | top | beverages | M (refraction) | A D R |
| 9 (cut) | Ivory satin drape over a plinth | front | top half | accessories | M (folds) | A D R |

**G6. Sustainable food / vertical farming**: 7 images. Cut #8 and #9. Rank 6; K1a, K4; C2.
| # | subject | composition | copy space | why it sells | QC | tags |
|---|---|---|---|---|---|---|
| 1 | Oyster mushrooms on cultivation substrate blocks | side, right half | left half | alternative protein | L | A D+ R |
| 2 | Crates of freshly cut basil and mint on a stainless table | top-down | right third | supply chain | L | A D+ R |
| 3 | Microgreen trays (pea, radish, sunflower) under warm LED | close 3/4, lower half | top half | agritech | M (repetition) | A D+ R |
| 4 | Butterhead lettuce in a net cup in a hydroponic channel | side close-up | right third | hydroponics suppliers | M (roots, water) | A D+ R |
| 5 | Strawberries in vertical grow towers | low diagonal, shallow depth of field | top | agritech investors | M (repetition) | A D+ R |
| 6 | Jars of heirloom beans with blank lids and labels | eye-level | top band | food security | M (pseudo-text) | A D+ R |
| 7 | Soil-moisture probe in a raised bed of kale (no display text) | low close | top | precision agriculture | M (device text) | A D+ R |
| 8 (cut) | Rooftop greenhouse beds with a generic, unidentifiable blurred skyline | wide | sky | urban farming | M (repetition; skyline) | A D R |
| 9 (cut) | Plain container farm exterior with LED glow, no markings | 3/4 dusk | left half | agritech start-ups | M (markings) | A D R |

**Alternates (score order):** back-to-school (rank 7; live by about mid-April), home energy (rank 8).

## Contradictions and gaps
1. **Podium demand** is category-level only (N10). E-commerce growth read as demand for product-staging images is interpretation. No theme-specific dated signal was found among the allowed sources.
2. **Graduation and back-to-school band edges, and Graduation's D5 basis:** see §C sensitivities.
3. **Count method:** WebFetch summary read (§B; QBATCH Q-?1). Broad queries probably match loosely (`spring flowers` 34M, `summer fruits` 11.7M).
4. **Competition is Adobe only.** Dreamstime holds about 70.1M AI files (N6) but no per-theme counts were taken; 123RF was not measured.
5. **Demand:**
   - NRF figures are forecasts or survey projections of US consumer spend, not stock demand (dir\*).
   - No Google Trends export.
   - No 2027 agency trend report found as of 2026-11-27.
6. **Timing:**
   - Season starts for graduation, summer and back-to-school are unsourced estimates.
   - Agency horizons are generic (K27; 123RF from 2019).
   - Review times are unknown.
   - The pipeline assumption is an estimate.
7. **The unidentified Adobe rejection** (DR-0150) may affect SUR or MOM risk once the reason is known (RS-PS-09).
8. **Dreamstime HOLD** (DR-0149(3)): this batch's Dreamstime fit is prospective only.
9. **A-0011 r3** still holds about 235 ungenerated pilot rows that RS-PS-02 may reuse.

## Implications (options for the decision-maker)
1. Adopt the six themes in score order, 50 images; Mother's Day and Graduation are generated first (S).
2. Replace podium (D3 *int*, highest Dreamstime risk) with back-to-school (rank 7, D5 NRF; its window allows either this batch or the next). This is a departure from score order and needs a Principal decision (S).
3. Send Dreamstime only D+ concepts, and only after the RS-PS-09 analysis lifts the hold (S).
4. Re-collect counts with the DR-0026 browser job if any count is to support R2 work, or if RS-PS-02 starts after 2026-12-27; or answer Q-?1 (S/I).

## Facts for register (all UNVERIFIED; read via summary)
| F-? | statement | scope | source | proposed TTL |
|---|---|---|---|---|
| F-?1 | Adobe Stock counts for 52 queries (table C), 2026-11-27, logged out, "in all", read via WebFetch | Adobe Stock | N1 | 30 d |
| F-?2 | NRF forecast: record Father's Day spend of $27.9B (2026); cards 60%, clothing 58%, outing 55%, gift cards 52% | US market | N2 | 30 d |
| F-?3 | NRF forecast: record graduation spend of $7.2B (2026) | US market | N3 | 30 d |
| F-?4 | NRF projection: back-to-school K-12 $43.3B, college $103.5B (2026) | US market | N4 | 30 d |
| F-?5 | Adobe 2026 creative trends (blog 2025-12-09) | market | N5 | 30 d |
| F-?6 | Dreamstime AI rules re-read (AI statement; AI category; faces only with a release) | Dreamstime | N6 | 90 d |
| F-?7 | Dreamstime holds 70,124,823 AI files (2026-11-27) | Dreamstime | N6 | 30 d |
| F-?8 | US e-commerce Q3 2026: $347.3B SA; +10.4% y/y; 17.9% of retail | US market | N10 | 30 d |
| F-?9 | NRF 2026 Independence Day survey: 87% plan to celebrate; $94.41 per person on food | US market | N12 | 30 d |
| F-?10 | US Tax Day 2027 = Thu 15 Apr (IRS rule + TaxAct) | PS calendar | N11 | until 2027-04-15 |
| F-?11 | Father's Day 2027 = Sun 20 Jun (derived) | PS calendar | derived | until 2027-06-20 |
| F-?12 | Independence Day 2027 = 4 Jul (fixed) | PS calendar | derived | until 2027-07-04 |

## Open questions
- **Q-?1:** see the QBATCH below.
- Non-blocking decision: Implication 2 (podium or back-to-school).

## Criteria
1. ✓ RS-PS-01§4.1:
   - 25 candidates scored with labels; 10/25 evergreen (40%).
   - Method in §B.
   - Every score measured (C, read via summary), derived (L Dv), rule (evergreen L) or a labelled estimate.
   - No IP-dependent themes; seasonal themes dated with sources (§D).
   - 6 recommendations.
2. ✓ Seasonal fit computed from 2026-11-27, with per-agency horizons, a stated pipeline-duration assumption and a stated month convention (§D).
3. ✓ All 6 recommended themes carry demand evidence (podium: N10 *int*), competition, timing and acceptance-risk evidence, and 9–11 concepts each. The allocation is 50 images, with cuts and the ranking basis stated (§G).
4. ✓ Facts for the register listed separately.

self-check: P-RES§3 ✓ · L6 ✓ · scope ✓
- Primary sources first: NRF, Census, IRS, Adobe, Dreamstime, live Adobe Stock.
- All web claims read via summary; at most one short quoted phrase per source.
- Contradictions reported, not resolved.
- People-free; no IP, logos, landmarks or news content.
- No prompts, shot lists, metadata rules or resubmission advice.
- No invented counts: all 52 counts were read 2026-11-27.
- The question is in a separate QBATCH.
=== END RESEARCH ===

=== QBATCH PS-MAIN-T-0025 ===
Q-?1 [impact: I | blocks: nothing in this R1 packet; blocks reliance on the counts in R2 work]
Context: DR-0026 requires live Adobe Stock counts collected in a browser by a separate data-collection job. These counts were read through WebFetch, a tool that passes the page through a summarising model. The 2026-11-15 reference query reproduced within 0.14%, and the A1 auditor matched 6 counts exactly. The en-US locale and per-query times were not captured.
Question: May WebFetch-read counts stand in for the DR-0026 browser job?
A) No. They stay labelled "read via summary"; the browser job re-collects them before any R2 reliance.
B) Yes for R1 scoring only, provided a reference query is reproduced and the deviations are disclosed; the browser job is still needed for R2 or VERIFIED use.
C) Yes generally, as an amendment to RS-PS-01§2.2 and DR-0026.
Recommended: B. It matches how this packet already uses the counts (R1 only), keeps the "read via summary" rule (AM-0010), and avoids a browser run for each ranking. C would need Principal ratification.
Source: DR-0026 (2) vs brief T-0025 "Adobe Stock live result counts … per DR-0026 method"; AM-0010; launching message ("if you can get Adobe Stock result counts by web fetch, use them").
=== END QBATCH ===

Notes for ORCH (outside the packet; no authority):
- FND-11: the brief stamp lists P-EXEC and RS-CORE-02, which were not in the load-set; the load-set has L2 and P-RES, which the brief stamp does not list. This is the first task under RS-PS-01@1.1.0, so A2 is required before acceptance (L4§2.1). The brief's 40–60 range conflicts with the profile's 20–50; I followed the profile, as instructed.
- New KB facts used: DR-0149 (T-ID renumbering; Dreamstime hold) and DR-0150 (Adobe 9/10).
- Files read for r2: projects/PS-MAIN/audits/PS-MAIN-T-0025__A1-audit__r1.md; registers/DECISIONS.md (DR-0149, DR-0150); the r1 inputs listed earlier.
- I did not write any file.
