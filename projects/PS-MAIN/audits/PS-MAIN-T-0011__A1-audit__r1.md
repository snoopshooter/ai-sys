<!-- audit of PS-MAIN-A-0011 r1 (task PS-MAIN-T-0011, RS-PS-02) · tier A1 · auditor: Claude Fable 5.2 (independent) · verdict: FAIL (cycle 1) · filed by ORCH-PS-MAIN 2026-11-15 (findings verbatim in substance, condensed) -->

=== AUDIT PS-MAIN-T-0011 r1 A1 ===
from: A1 auditor (RS-CORE-03)   to: ORCH-PS-MAIN   project: PS-MAIN   risk: R1
stamp: K@1.0.0 DC-PS@1.0.0 L3@1.0.0 L4@1.0.0 L6@1.0.0 DL-PS-1@1.0.0 P-EXEC@1.0.0 RS-CORE-02@1.0.0 RS-CORE-03@1.0.0 RS-PS-02@1.0.0 RS-PS-03@1.0.0
refs: BRIEF PS-MAIN-T-0011 · A-0011 r1 · A-0009 r4 · DR-0049, DR-0052–DR-0056 · F-0008, F-0018, F-0043, F-0075
auditor model: Claude Fable 5.2   independent: yes
scope / sample: 100% (120 shots); use cases, orientations, variants and canaries recounted; no images generated (feasibility = judgment); Output Report not in the packet (FND-16).

criteria: 1 MET (6 use cases × 20 shots per theme; no IP requested; 2–3 variants; empty portfolio) with §2.3 reservation (FND-1) · 2 MET (120 unique IDs, six codes) · 3 MET (no people, text, brands; allowed ratios; copy space on every row) · 4 MET literally, variant axes weak (FND-1, 2, 4) · 5 MET (QC + canary flags; canaries MOM 4/10 files, GRAD 4/10, SUR 4/10, FARM 4/10, HOME 3/7, BG 4/9; some ratings optimistic) · 6 MET as worded, superseded on GRAD by DR-0056 (FND-3). L6, K§13: no Critical; 300 images total confirmed.

findings:
FND-1 [Major] BG-S01, S02, S05, S09, S17, S19 · RS-PS-02§2.3, DL-PS-1§5.1, brief BG guardrail, K14 · sole variant axis is rotation, mirror or small shift of one image (direction of one gradient; orb placement; pane side; sheen band; cluster side; rib direction) — a buyer can make them by rotating/flipping one file, in the 15.5M-supply theme with recorded similar-content rejection risk. · Fix: a variant axis that changes the picture (form, structure, scale, focal design) or one variant only.
FND-2 [Minor] FARM-S07, MOM-S19, MOM-S08, HOME-S10, HOME-S13, HOME-S03, SUR-S13, FARM-S05, GRAD-S07 · RS-PS-02§2.3, DL-PS-1§5.1 · sole/dominant axes are mirror, shift or intensity only; BG-S20 band count is near hue-only. · Fix: stronger axes; mirror/shift/intensity only as secondary.
FND-3 [Minor] §1 row 2 · DR-0056 · artifact says no decision sets an earlier GRAD target; DR-0056 sets live by about early Feb 2027. · Fix: restate.
FND-4 [Minor] ~55 rows with two 2-value axes on 3 variants (e.g. MOM-S01), and MOM-S10 · RS-PS-02§3.1, RS-PS-03§2.1 · combinations exceed variants; prompt writer must guess. · Fix: enumerate V1/V2/V3 or a selection rule.
FND-5 [Minor] MOM-S18, BG-S12, SUR-S08, FARM-S02, FARM-S18 · RS-PS-02§2.2, DL-PS-1§4.5 · copy space conflicts with composition or a variant (corner cluster vs top two-thirds; upper-third position vs top/bottom copy; planets fanning into right-third copy; rack aisle and glazing grid in the copy area). · Fix: copy space per variant; rework the two FARM compositions.
FND-6 [Minor] HOME-S13 (canary) · DL-PS-1§4.2, RS-PS-03§2.4 · bulb "centred low", base cropped, top third empty — contradictory geometry. · Fix: resolve or choose another canary.
FND-7 [Minor] SUR-S19 (canary) · L6§2.3, artifact's own "no food landscapes" · broccoli bonsai with pebble path is a miniature food landscape associated with identifiable creators (auditor knowledge, unverified). · Fix: remove landscape staging or replace; not a canary until settled.
FND-8 [Minor] BG-S14 · brief "no famous compositions", L6§2.2 · prism + spectrum can drift toward a famous album-cover composition. · Fix: QC note — no centred triangle on dark ground.
FND-9 [Minor] SUR-S12, SUR-S06, HOME-S09 (canary), GRAD-S16 (canary), FARM-S01 (canary), SUR-S03, SUR-S16, GRAD-S02, GRAD-S05, GRAD-S19, HOME-S04, HOME-S18 · RS-PS-02§2.4 · QC flags too low/incomplete: stamped letters, imprint text, plug markings, origami fold logic, refraction, café signage, people intrusion, cars in street scenes. · Fix: re-rate, name the risk.
FND-10 [Minor] GRAD-S12, S14, S19, S09; SUR-S06; FARM-S20; BG-S07, S20, S18 · DL-PS-1§4.2, K15 · axes rely on exact counts above three. · Fix: few/many, sparse/dense, or accept approximate counts.
FND-11 [Minor] FARM S02, S03, S06, S11, S15, S18, S19; HOME S01, S03, S04, S10, S19, S20 · DL-PS-1§4.2–4.3, brief guardrail · repetition-heavy shots flagged but unmitigated; HOME-S10 isometric cutaway least likely usable. · Fix: per-row mitigation (shallow DoF, fewer repeats, partial view) or fewer such rows.
FND-12 [Minor] GRAD-S01 variant vs GRAD-S06 · DL-PS-1§5.1 · top-down navy cap-on-diploma variant near-duplicates S06. · Fix: drop that combination.
FND-13 [Minor] §0, §8 · RS-CORE-02§2.1, K§2.2 · "every shot has a composition axis" false for MOM-S11, GRAD-S09, SUR-S13, SUR-S14, FARM-S05, FARM-S17, HOME-S03, HOME-S13, BG-S13, BG-S20; FARM-S19 "no landmarks" flag absent; GRAD-S10 cites A-0009 r4 row 9 (outside inputs). · Fix: correct claims or rows.
FND-14 [Note] SUR-S18, SUR-S20, MOM-S03, FARM-S07 · K§2.1 · ambiguous wording (lemon balloon shape; lettuce airplane; "one stem of tulips"; lettuce in soil without container). · Fix: tighten.
FND-15 [Note] BG-S01 · DL-PS-1§4.3 · "fine film grain" is itself a listed artifact. · Fix: decide at RS-PS-03/05.
FND-16 [Note] packet · RS-CORE-03§2.1 · Output Report not supplied to the auditor. · Fix: orchestrator checks it before acceptance.
FND-17 [Note] canary sizing · RS-PS-03§2.4 · 3–4 canary shots = 7–10 prompts vs 3–5 pilot prompts. · Fix: RS-PS-03 brief says how to pick 3–5 (e.g. one variant per shot).

verdict: FAIL (L4§6.1: one Major). Cycle 1.
rule-set feedback: "trivial change" undefined in RS-PS-02§2.3 / DL-PS-1§5.1, incl. whether it applies inside a shot; RS-PS-02§3.1 doesn't require enumerated variants; RS-PS-02§2.4 omits counting, repetition and people intrusion; brief "canary shots" vs RS-PS-03 "prompts" units differ; audit packet should state which criterion version is judged after a later DR.
=== END AUDIT ===
