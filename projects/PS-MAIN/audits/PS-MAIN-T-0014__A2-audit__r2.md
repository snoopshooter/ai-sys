<!-- A2 re-check of PS-MAIN-T-0014 r2 (Codex, issue #24) · verdict: PASS · filed verbatim 2026-11-16 -->

=== AUDIT PS-MAIN-T-0014 r2 A2 ===
auditor model: GPT-5.6 Sol   independent: yes
scope / sample: 100% audit of all 245 full-batch prompts; all 21 canary rows compared field-for-field with their corresponding full-batch rows; scripted CSV structure, counts, keys, prompt lengths, copy-space wording, no-text sentences, negative-prompt baseline terms, parameters, image counts, pilot flags, lens/camera/render treatments, and lighting checked; manual review of all BG prompts and the named A1-fix rows. Aspect-ratio agreement with A-0011 r3 was supported by the Output Report’s independent 0-mismatch check; the source shot list itself was not included in this A2 packet.

criteria:
 1 MET (Full CSV contains 245 unique `(shot ID, variant)` rows; every prompt names an explicit lens or permitted camera/render treatment and explicit lighting or light source; all parameters are empty and therefore valid; no artist, brand, product, character, celebrity, or copyrighted-work names were found. The Output Report §2 records that the row set equals A-0011 r3 and that aspect ratios produced 0 mismatches.)
 2 MET (Canary CSV parses with 21 data rows and the full CSV with 245; every image count is `1`; the Output Report §2 records runner dry-run exit 0 and “all checks PASS” for both batches. The 21 canary rows are field-for-field identical to their corresponding full-batch rows.)
 3 MET (All 245 prompts contain copy-space wording, none contains “for text,” and each contains exactly one no-text sentence. Every negative prompt contains `text`, `logos`, `watermark`, `people`, and `hands`, together with the additional baseline avoidance terms.)
 4 MET (SUR-S10 V2 explicitly shows hovering through a separated offset shadow, limits the balloons to three or four, and prevents them from covering the strawberry; HOME-S09 V1/V2 keep light patches off the stated copy-space wall area and include `window` in the negative prompt; SUR-S15 V2 specifies a slightly raised camera looking down. MOM-S03 retains distinct wide/close viewpoints and 50mm/85mm treatments; HOME-S12 retains close/wide room compositions and 50mm/24mm treatments; GRAD-S17 remains distinct from GRAD-S06 through charcoal versus navy surfaces, spotlight/bokeh treatments versus even light, and the explicit `navy surface`/`bokeh` exclusions in GRAD-S17 V2.)
findings:
 none
verdict: PASS
rule-set feedback (optional): RS-PS-03§2.2 could incorporate DR-0072’s explicit allowance for a camera/render treatment in non-photographic background prompts. Future A2 packets should include the accepted shot-list ratio/orientation table when independent ratio verification is required rather than supplying only the producer’s validation result.
=== END AUDIT ===

