<!-- A2 audit of PS-MAIN-A-0011 r3 (task PS-MAIN-T-0013) · Codex via issue #20 · verdict: PASS · filed verbatim 2026-11-16 -->

=== AUDIT PS-MAIN-T-0013 r1 A2 ===
auditor model: GPT-5.6 Sol   independent: yes
scope / sample: 100% review of the 17 changed shot rows listed in the r2 → r3 change log, including SUR-S10; review of all six themes’ canary counts and QC ratings; programmatic comparison of all 120 shot-ID rows against r2; unchanged-row spot-check of MOM-S01, GRAD-S08, SUR-S02, FARM-S11, and HOME-S06.

criteria:
 1 MET (RS-PS-02§4.1. Evidence: §§2–7 contain 20 shots and all six defined use cases—ADV, BLOG, PRES, PACK, SOC, and WEB—in each theme. The shot-row check found 120 shots, only allowed orientations, and no shot with more than three variants. The changed rows add no people, readable text, brands, protected works, artist styles, or other IP elements. The output’s §0 variant rule and shot descriptions distinguish concepts by subject or composition; the supplied portfolio state reports no existing concepts against which these would duplicate.)
 2 MET (SUR-S10. Evidence: V1 is an eye-level side view with the strawberry low at right and two balloons; V2 is a top-down view with a few balloons appearing as discs ringed around the strawberry and strings converging on its stem. The pair changes both viewpoint class and count/arrangement class, rather than shifting or repositioning the same image, satisfying DR-0057 (1) and RS-PS-02§2.3.)
 3 MET (r2 → r3 change log and the 17 corresponding shot rows. Evidence: the row-level comparison found exactly these changed rows and no others: MOM-S03, MOM-S04, GRAD-S03, GRAD-S14, GRAD-S17, SUR-S07, SUR-S10, SUR-S15, FARM-S08, FARM-S09, FARM-S14, HOME-S04, HOME-S09, HOME-S12, HOME-S15, HOME-S17, and BG-S15. HOME-S18 is identical to r2. The changed rows resolve the named issues: HOME-S12 and HOME-S04 align geometry with copy space; all eight FND-3 variants state subject placement and copy area, with GRAD-S17 V2 removing bokeh; MOM-S04, GRAD-S14, SUR-S07, FARM-S09, and HOME-S17 name the missing QC risks; HOME-S09 removes the window from frame; BG-S15 is consistently rated medium for banding; and MOM-S03 V2 now says “tighter medium view.” The unchanged-row spot-check found MOM-S01, GRAD-S08, SUR-S02, FARM-S11, and HOME-S06 identical to r2.)
 4 MET (§§2–7 canary fields and QC-risk entries. Evidence: MOM has 4 canaries, GRAD 4, SUR 3, FARM 3, HOME 3, and BG 4; every designated canary row is rated low. HOME-S09 is genuinely low risk: its frame contains only a plain floor and wall with soft-edged light patches, while the window and frame geometry are explicitly outside the image. The remaining HOME canaries, HOME-S06 and HOME-S13, are also rated low, so HOME retains three qualifying canaries.)

findings:
 none

verdict: PASS
=== END AUDIT ===

