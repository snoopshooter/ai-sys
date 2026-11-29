# PS-MAIN-T-0033 A1 audit, r1

RECEIPT: I (A1 auditor, Claude Sonnet 5.5) did not produce or brief PS-MAIN-A-0031 / A-0032 r1 and saw only the load-set, the three deliverable files, the two provenance CSVs, the A-0026 r2 / A-0027 r2 references and the shot list (L4 clause 3.1, 3.3).

```
=== AUDIT PS-MAIN-T-0033 r1 A1 ===
auditor model: Claude Sonnet 5.5   independent: yes
scope / sample: both CSVs and the table, 100% by my own script (python3 -I, /private/tmp/claude-501/a1chk/chk.py, read-only).
 20 images viewed by me at w1600 in Claude in Chrome (own tab, closed after; no other sites), L4 clause 4.2 minimum of 20:
 A-1078, A-1081, A-1084, A-1085, A-1088, A-1092, A-1100, A-1102, A-1103, A-1107, A-1112, A-1113,
 A-1114, A-1115, A-1117, A-1118, A-1119, A-1123, A-1124, A-1126.
 Zoom on A-1100 (centre of the fan) and A-1102 (brush handle). Other 30 rows judged from the table text only.

criteria:
 1 (RS-PS-07 clause 4.1) MET.
   - Every OK row has title, 14-22 keywords, Adobe category, 123RF description. No names or brands (the one scan hit, "apple slices" on A-1103, is the fruit, which I saw).
   - Keyword relevance on 20 viewed images: lead keywords match what is visible (see FND-2/FND-3 for the few weaker terms).
   - AI flag is a portal step, correctly listed (report section 3).
   - CSV formats match the references (script below).
 2 (50 rows A-1077..A-1126, OK/REVIEW + note; CSVs = exactly the OK rows, same order; script check reported) MET.
   - Table has 50 rows (47 OK, 3 REVIEW). CSV row sets equal and in asset order.
   - Executor's script output is in report section 5 and my independent run agrees on every item.

my script results (all PASS unless stated):
 - Adobe: no BOM, UTF-8, header byte-identical to A-0026 r2 (`Filename,Title,Keywords,Category,Releases`), 5 columns on all rows, LF endings only and trailing LF (same as A-0026 r2, which is also LF-only), Releases empty.
 - 123RF: header byte-identical to A-0027 r2, every field double-quoted (raw regex per line), ASCII only, CRLF on every line including the last, no bare LF/CR, country "US", 123rf_filename empty.
 - 47 rows each; filenames all found in the M-0009/M-0010 provenance CSVs (50 files); the 3 files missing are exactly A-1100, A-1102, A-1112 (the REVIEW items); asset order ascending; 123RF oldfilename = Adobe Filename minus .jpg for every row, same order.
 - Titles 48-67 chars (<= 70). Keywords 14-22 (>= 7, <= 49), no duplicates or empties. 123RF keywords equal Adobe keywords item by item, no spaces after commas.
 - Descriptions all end " AI-generated image." and none equals the title. No digits (no years) in titles, keywords or descriptions. No AI/tool/prompt terms. No all-caps words. Categories used (13) are all F-0125 names.
 - Filename length 36-37 (above the F-0107 limit of 30): disclosed in the report warning and limitations, accepted per brief (DR-0170 practice). Not a finding.

findings:
 FND-1 [Note] report section 1 row A-1100 and section 6 · brief review flag · The REVIEW reason says several pencils "look sharpened at both ends". At 1600 px with zoom on the fan centre I see two overlapping pencil pairs with tips that are close together but each pencil reads as a normal single-tipped pencil, and no pencil text. The REVIEW is a conservative call, not an error (ambiguity is itself a reason under the brief). Fix direction: the Principal may clear it at full resolution; the report wording could say "ambiguous tip overlap" instead of "sharpened at both ends".
 FND-2 [Minor] A-1113 keywords (Adobe and 123RF) · AM-0018 (concept keywords only when the image clearly conveys them) · "moon" is the 10th keyword; the image is a glowing frosted sphere in a walnut shell, with no moon cue. Fix direction: drop "moon" (and keep "sphere" terms) if the Principal wants strict AM-0018.
 FND-3 [Minor] A-1118 keywords · DL-PS-2 clause 2.2 / AM-0018 · "garage" (and the table's "garage" in the title-adjacent note) is not visible: the image shows a brick wall, an open doorway and a path. It comes from the shot list, not the picture. Fix direction: remove "garage" from the keywords (the title already avoids it).
 FND-4 [Note] A-1124 description (123RF) · clause 2.2 · says "the upper half is open" although a stone wall and a bright window fill the upper half (blurred). Harmless to import. Fix direction: say "the upper half is soft and blurred".
 FND-5 [Note] A-1117 / A-1118 / A-1119 titles and keywords · DL-PS-2 clause 2.5, AM-0018 nameable subject · "home battery", "electric vehicle charger", "smart thermostat" are named from context (unlabelled devices). They match the shot-list nameable subjects and look plausible; already flagged by the executor in report section 6. No action needed.
 FND-6 [Note] report section 1 header "kw" / section 2 · F-0122, F-0131 · 14-22 keywords is below the "30-50 ideal" guidance; same as approved batch 2; disclosed. No action needed.

REVIEW calls (viewed by me):
 - A-1102: brush handle shows a printed numeral "10" at zoom: correct REVIEW (text).
 - A-1112: poles show "N" and "S": correct REVIEW (text).
 - A-1100: see FND-1 (conservative, acceptable).
 OK rows with possible text/logo/people/defects: none found in the 17 OK images I viewed. A-1084 (blurred shelf spines, no legible text), A-1081 (neutral wording right: pale block and nutmeg-like nuts, no shea claim), A-1078 (coconut, beach, palms, sunset all visible; straw plain), A-1117 (blank white slab, green strip, conduits, roller door), A-1118 (blank unit, black cable, brick), A-1119 (blank disc, glowing rim, rubber plant leaf), A-1088 and A-1092 (glass, ice, condensation coherent), A-1107 (teapot and leaves coherent), A-1126 (glass unit coherent), A-1103 (bento box matches), A-1114 (acorn and tree shadow match) all match titles, keywords and descriptions.

verdict: PASS-WITH-MINORS (no Critical or Major; Minors FND-2, FND-3 and Notes logged per AM-0020; no rewrite or re-audit needed)
rule-set feedback: RS-PS-07 clause 4.1 says "spot check of 10 images" while L4 clause 4.2 asks for max(20 items, 10%) for batches; the brief used 10. I sampled 20.
=== END AUDIT ===
```
