<!-- OUTPUT packet (RS-CORE-02) for PS-MAIN-A-0011 r1, from the executor hand-back, filed by ORCH-PS-MAIN 2026-11-15 (DR-0057 (2)) -->
=== OUTPUT PS-MAIN-T-0011 r1 ===
from: EXEC (Claude Opus)   to: ORCH-PS-MAIN   project: PS-MAIN   risk: R1
stamp: K@1.0.0 DC-PS@1.0.0 L3@1.0.0 L4@1.0.0 L6@1.0.0 DL-PS-1@1.0.0 P-EXEC@1.0.0 RS-CORE-02@1.0.0 RS-PS-02@1.0.0
deliverable: PS-MAIN-A-0011 r1 (filed at projects/PS-MAIN/outputs/, DR-0056)
counts: MOM, GRAD, SUR, FARM, HOME, BG — 20 shots, 6 use cases, 50 planned images each; QC low/med/high MOM 10/10/0 · GRAD 7/11/2 · SUR 7/13/0 · FARM 5/9/6 · HOME 3/11/6 · BG 5/15/0; canaries MOM 4 (10 files) · GRAD 4 (10) · SUR 4 (10) · FARM 4 (10) · HOME 3 (7) · BG 4 (9), all low risk.
decisions taken: 10 shots × 3 variants + 10 × 2 = 50 images per theme (top of profile batch size); canary files ≤ 10 per theme (profile canary cap); HOME 3 canaries (only three honestly low risk); HOME uses packaging twice; hue-only axes excluded; SUR excludes famous surrealist motifs and food landscapes in a named creator's manner; cars/EV chargers, thermostats, meters, coins, number balloons, charms excluded (F-0018, DL-PS-1§3.1).
facts used: F-0008, F-0018, F-0043, F-0075 (VERIFIED); A-0009 r4 rows (UNVERIFIED, scope and guardrails only); 9 May 2027 derived. New facts: none.
self-check: rule set ✓ · L6 ✓ · scope ✓; temporary check script /tmp/chk_a0011.py outside the repo.
open points: (1) output folder → DR-0056 outputs/; (2) GRAD upload target → DR-0056; (3) MOM timing follows DR-0049 (early Feb); (4) RS-PS-03§2.4 not in load-set; (5) 20 high-risk shots and trade-dress-medium rows HOME-S01, S12, S20, FARM-S15, SUR-S11 need close curation; (6) blank props rated medium for pseudo-text.
suggestion: RS-PS-03 may run high-risk shots as a small test first. Amendment proposals: none.
=== END OUTPUT ===
