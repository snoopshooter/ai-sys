<!-- audit of PS-MAIN-A-0004 r1 + r2-interim + r2 change packet + Addendum 1 (task PS-MAIN-T-0005) · tier A1 re-audit (cycle 2) · auditor: Claude Fable 5.2 (independent) · verdict: PASS-WITH-MINORS · filed by ORCH-PS-MAIN 2026-11-14 -->

```
=== AUDIT PS-MAIN-T-0005 r2 A1 ===
from: A1 auditor (Execution, RS-CORE-03)   to: ORCH-PS-MAIN
project: PS-MAIN   risk: R1
stamp: K@1.0.0 DC-PS@1.0.0 L2@1.0.0 L3@1.0.0 L4@1.0.0 L6@1.0.0 DL-PS-1@1.0.0 P-EXEC@1.0.0 P-RES@1.0.0 RS-CORE-02@1.0.0 RS-CORE-03@1.0.0 RS-PS-01@1.0.0 + AM-0001..AM-0009 (RATIFIED, pending)
refs: BRIEF PS-MAIN-T-0005 · PS-MAIN-A-0004 r1, r2-interim, r2 change packet, Addendum 1 · AUDIT T-0005 r1 A1 · DR-0026 · DR-0033 · both run files
auditor model: Claude Fable 5.2 (claude-fable-5-2)   independent: yes
```

RECEIPT: did not produce or brief PS-MAIN-A-0004; saw no producer transcript; read only the audit packet, the r1 audit and the two run files. No QBATCH.

scope / sample: 100% (L4§4.1, first task under RS-PS-01@1.0.0): all 25 rows. Recomputed every Σ, every C band against the run files, every L against the event-date rule, all tie-breaks and the full ranking. Re-opened K1a, K1b, K2, K3, K18, K19, K20, K24 (both URLs), K26. Spot-checked K4, K5, K6, K7, K11, K21, K22, K23, K25.

## Criteria
1. MET — 25 candidates, all scored; 5 recommendations; every score measured, derived or labelled estimate with basis; no IP-dependent themes; all 12 seasonal rows dated (rows 13, 17, 18, 22 by season-start estimate).
2. MET — every row has use cases, demand evidence with basis label, competition evidence with query and count, five scores, people flag, risks.
3. MET — 13 of 25 evergreen (rows 1, 3, 4, 5, 7, 8, 10, 11, 15, 19, 20, 23, 24) = 52%.
4. MET — method for D, C, G, L, R and ranking stated; queries, filter state, URLs, date and session windows in the run files.

## r1 findings
| r1 FND | Status | Evidence |
|---|---|---|
| FND-1 (Major) | FIXED | C scored from Adobe Stock only; all 25 counts in table C and Addendum 1 match the run files digit for digit; Dreamstime labelled indicative, not scored; row 7 keeps C4 (233,493). |
| FND-2 (Major) | FIXED | One recorded query per row, one protocol; row 10 single query; row 20's images-only filter gone; per-count times missing in session 1 (accepted, DR-0026), present in session 2. |
| FND-3 (Major) | FIXED | Rows 10 and 20 now rest on K18/K19 and K20, which say what is claimed; every D cell carries a basis label; rows 4, 5, 8, 11, 16 rescored consistently with the rubric. |
| FND-4 (Minor) | CONTESTED-valid | r1 never says 22 Mar (K11, row 21 and facts table all say 23 Mar); the r1 premise was wrong; the 22/23 Mar contradiction is reported, not resolved (P-RES§3.3); L is 4 on either date. |
| FND-5 (Minor) | FIXED | One rule applied to every seasonal row; Lunar New Year and Ramadan start excluded; Eid and Valentine's Day included. Residual label inconsistency = new FND-3. |
| FND-6 (Minor) | FIXED | G is 4 for rows 2, 6, 12 and 25, defined as text-free backgrounds with copy space. |
| FND-7 (Note) | Addressed | L2 and L3 in the stamp; change packet and addendum carry L3§2.2 headers. |
| FND-8, FND-9 (Notes) | No action needed | Scope still stated; DR-0016 covers the process point. |

## Recomputation
- Σ: all 25 sums correct (row 3 = 23; rows 1, 2 = 22; rows 7, 4 = 21; rows 9, 6, 10, 8, 15 = 20; rows 5, 13, 11, 14 = 19; rows 12, 18, 25, 19, 21 = 18; rows 16, 17, 22, 20 = 17; rows 23, 24 = 16).
- C bands from run-file counts: all correct — C5 rows 3, 8, 10, 11, 14; C4 rows 1, 7, 12, 15, 21; C3 rows 2, 4, 9, 13, 16; C2 rows 6, 17, 18, 19, 20; C1 rows 5, 22, 23, 24, 25.
- L against the event-date rule (from 2026-11-14): all correct — row 2 (9 May, 5.8) 5; row 9 (22 Apr, 5.3) 5; row 14 (15 Apr, 5.0, one day past the edge) 5; row 13 (from 1 May est., 5.6) 5; row 22 (from 1 Jun est., 6.6) 5; row 6 (28 Mar, 4.5) 4; row 12 (17 Mar, 4.1) 4; rows 17, 18 (from 20 Mar, 4.2) 4; row 21 (22/23 Mar, 4.3) 4; row 16 (9–10 Mar, 3.8) 3; row 25 (14 Feb, exactly 3.0) 3. Inclusive boundary for row 25 agrees with "at least 3 months ahead" (RS-PS-01§2.1) and the brief's "earliest seasonal target is mid-February 2027". Exclusions correct: Lunar New Year 2.7 months, Ramadan start 2.8 months.
- Tie-breaks (G, C, R, L per AM-0007) and ranking: all correct. Σ22: row 1 (G5) before row 2 (G4). Σ21: row 7 (C4) before row 4 (C3). Σ20: rows 9, 6 (G4; C3 then C2), row 10 (G3), rows 8, 15 (G2; C5 then C4). Σ19: row 5 (G5), row 13 (G4), then rows 11 and 14 identical on all four tie-breaks (13= right). Σ18: rows 12, 18, 25 (G4; C4, C2, C1), row 19 (G3), row 21 (G2). Σ17: row 16 (C3), row 17 (C2), row 22 (C1), row 20 (G3). Σ16: row 23 (G4) before row 24 (G2). Final order by row: 3, 1, 2, 7, 4, 9, 6, 10, 8, 15, 5, 13, 11=14, 12, 18, 25, 19, 21, 16, 17, 22, 20, 23, 24 — matches the change packet plus Addendum 1. Top 5 (rows 3, 1, 2, 7, 4) is raw score order and the same five themes as r1.

## Source checks (summarising fetch tool with targeted questions)
- K1a confirmed (perennial categories, sustainability/food-production sentence, three-month guidance, "different religious and sacred holidays", no "underserved", updated 5 Nov 2024); discrepancy: page also carries the multigenerational/multiracial "high demand" sentence (FND-5). https://helpx.adobe.com/stock/contributor/help/artist-hub-migration/creat-what-s-in-demand.html
- K1b confirmed as claimed; no date. https://stock.adobe.com/pages/artisthub/get-started/create-stock-content-that-sells-stock-contributor-guide-pt-1
- K2 confirmed: four trend names, 8 Jan 2026; 150% covers keywords for the 2026 trends as a group; Local Flavor text has no food; "iridescent" only in image link slugs; "vibrant colors" only in an artist's quote. https://blog.adobe.com/en/publish/2026/01/08/how-creators-leveraging-adobe-2026-creative-trends
- K3 confirmed: undated; AI top global keyword; blue-collar/everyday shift; sci-fi fading; Ramadan only as two brand campaigns; nothing on security, energy, health. https://www.gettyimages.com/visualgps/creative-trends/technology/2026-creative-trends-mid-year-check-in
- K18 confirmed: ≈$665bn renewables, $365bn solar, ≈$2tn electricity plus electrification; no date; heat pumps not mentioned there. https://iea.org/news/impacts-of-middle-east-conflict-set-to-reshape-energy-investment-plans-as-disruptions-put-focus-on-security
- K19 confirmed via the canonical URL (the ?p=66918 form returned a bot-check page): 23 Jun 2026; Europe +17% y/y Q1 2026; global broadly flat 2025; cites IEA WEI 2026. https://heatpumpingtechnologies.org/heat-pumps-hold-firm-as-electrification-reaches-a-record-share-of-energy-investment/
- K20 confirmed: 29 Jul 2025; $193bn, $213bn, $240bn (+12.5%).
- K24 confirmed on the government PDF: O.M. 12/2/2023-JCA of 16 Jul 2026; Holi Tue 23 Mar; Id-ul-Fitr Wed 10 Mar, changeable on moon sighting; Good Friday 26 Mar. Secondary page agrees on dates, no moon-sighting note, shows 18 Jul 2026.
- K26 confirmed: 27 Jan 2026; $29.1bn; record.
- K4, K5, K6, K7, K11, K21, K22, K23, K25 confirmed as claimed; K23's Holika Dahan date on the Pune page is implied ("evening before"), not stated.

## New findings
FND-1 [Minor] table C rows 7 and 1 (also 8, 10); section F items 2 and 4 · RS-PS-01§2.2; K§2.2 · C for two top-5 clusters comes from queries much narrower than the theme (`serum mockup` for all skincare/cosmetic scenes; `surreal food` for all surreal still life); disclosed, but no sensitivity given. Recomputed: row 7 at C3 → Σ20, exact tie with row 9 (Earth Day) on G, C, R and L for fifth place; at C2 it leaves the top 5. Row 1 at C3 stays in the top 5; row 4 stays if its D falls to 3. Recommendation #4 (Skincare) therefore depends on the query choice. · Fix: state the sensitivity for row 7 next to the recommendation, or measure a theme-wide query under the same protocol.
FND-2 [Minor] the r2 artifact as a whole · L3§7.2, K§2.5, RS-CORE-02§5.1 · r2 exists only as r1 + interim + change packet + addendum; table C still shows row 25 "pending" and ranks 17–24 as before the addendum; the "where row 25 would land" table, section F's condition bullet, answer line 5 and gaps item 8 are deleted only by prose; a downstream RS-PS-02 reader must assemble four parts. · Fix: file one consolidated r2 with content unchanged.
FND-3 [Minor] table C rows 17 and 18 (L "Dv", "from 20 Mar 2027") · RS-PS-01§4.1; K§2.2 · season starts for rows 13 and 22 are labelled estimates, but the same kind of date for rows 17 and 18 is labelled derived; gaps item 7 admits the equinox was not checked; "seed starting" plausibly begins before 20 Mar, which would touch the 3-month filter for row 18. · Fix: label both L values as estimates and state the assumption.
FND-4 [Minor] interim §5, K1b line; change-packet self-check · brief constraint ("quote at most one short phrase per source") · K1b carries two quoted phrases while the self-check asserts at most one per source. · Fix: paraphrase one and correct the self-check.
FND-5 [Note] K1a/K1b split; row 8 "(undated)"; F-?13 · the "high demand" family sentence is also on the dated K1a page (updated 5 Nov 2024); no score effect (still not a 2026 signal, D4 stands). · Fix: cite K1a alongside K1b and drop "undated".
FND-6 [Note] gaps item 4 (band edges) · rows 17 (2,132,112, 6.6% above 2M) and 24 (7,391,691, 5.6% above 7M) are also within 10% of a C edge and not listed; no top-5 row affected (closest: row 4 at 13.5% above 500k). · Fix: list them, or state the threshold.
FND-7 [Note] table C row 16 ("D4 int") · evidence cell includes K25 labelled dir (2019); score is 4 on either reading. · Fix: make the label match the basis that carries the score.
FND-8 [Note] run file 1, deviation D4 (outside the artifact) · the page wrote to the Principal's OS clipboard during row 4. · Fix: make sure the Principal has seen it.

## Could not verify
- Adobe Stock counts not re-run live; relied on the two run files from the independent data job; row-1 re-runs (228,402, 228,402, 228,409) support reproducibility.
- AM-0002 confirmation: re-reads also via a summarising fetch tool (independent, returned quotes, not raw pages); the A2 / P-RES§5 cross-check should not treat this as raw-page confirmation.
- Drik Panchang page failed to load; the 22 Mar reading rests on K22 and K23 only.
- Not re-opened: K8, K9, K10, K12–K16 (unchanged from r1) and K27 (feeds no score).
- DR-0026 and DR-0033 texts not in the packet; relied on the launch message and the brief; the inclusive boundary is supported independently by RS-PS-01§2.1.
- Producer's r1 line numbers (38, 78, 114) not checked; substance confirmed.

## Verdict
PASS-WITH-MINORS (L4§6.1). No Critical or Major; four Minors and four Notes. All three r1 Majors fixed; the FND-4 contest is valid. The A2 audit is still required (brief audit plan, L4§2.1).

## Rule-set feedback
- RS-PS-01§2.2 has no rule that a competition query must match its theme, and none on band-edge sensitivity (FND-1, FND-6); the producer's implication proposes the same.
- AM-0002 requires confirmation "against the original page", but auditors here have only summarising fetch tools; clarify what counts.
- RS-CORE-02 does not say whether a revision may be a change packet or must be a consolidated artifact (FND-2).

```
=== END AUDIT ===
```
