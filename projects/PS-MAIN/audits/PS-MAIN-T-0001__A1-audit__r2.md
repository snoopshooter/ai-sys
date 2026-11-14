<!-- re-audit of PS-MAIN-A-0001 r2 (task PS-MAIN-T-0001) · tier A1 · auditor: Claude Fable 5.2 (fresh; not r1 auditor) · verdict: PASS-WITH-MINORS · filed by ORCH-PS-MAIN 2026-11-14 -->

=== AUDIT PS-MAIN-T-0001 r2 A1 ===
from: A1 auditor (r2 re-audit)   to: ORCH-PS-MAIN   project: PS-MAIN   risk: R1
stamp: K@1.0.0 DC-PS@1.0.0 L2@1.0.0 L3@1.0.0 L4@1.0.0 L6@1.0.0 P-EXEC@1.0.0 P-RES@1.0.0 RS-CORE-02@1.0.0 RS-CORE-03@1.0.0
refs: PS-MAIN-A-0001 r2, T-0001 A1 r1, DR-0003, DR-0009, DR-0010, DR-0012, DR-0013
scope: 27 URLs re-opened 2026-11-14 (summarising fetch tool, exact phrases requested; raw download blocked); ~60 facts rows checked against URLs; rows not re-opened rest on r1's 100% pass.
r1 findings: FND-1 FIXED holds (Magnific/Vecteezy AI pages silent on generator licence; explicit statements confirmed for Adobe, Dreamstime, 123RF) · FND-2 FIXED holds (image rule vs metadata rule confirmed) · FND-3 holds · FND-4 holds · FND-5 holds (VZ-7 confirmed) · FND-6 mostly (FND-14) · FND-7 holds · FND-8 jp mirror matches DT-5; A2 to confirm primary · FND-9 holds · FND-10 holds.
new/changed rows: RF-2a/2b, RF-4a–e, DT-2a–c, DT-4, DT-5, DT-7, AD-12, MG-10 (except partner extension), MG-11, MG-12, VZ-7, VZ-8, screening 6b and 8 confirmed; DT-2d wording confirmed, date not visible.
criteria 1–7: MET (6 with Minors). DR-0012 block adequate. P-RES§3 met. L6/K§13 no issue.
findings:
FND-11 [Minor] PS-AGENCY-AI-123rf "Images (all types)…" — source carries the rule for RF photos and vectors only, not editorial; general content rule under an AI key. Fix: restrict to RF photos and vectors.
FND-12 [Minor] MG-10 / PS-AGENCY-ROYALTY-magnific "incl. distribution partners" — page says 50% "regardless of the source of income"; partners not named; extension is inference. Fix: mark derived.
FND-13 [Minor] DT-2d / PS-AGENCY-ROYALTY-dreamstime (same royalties) — date not displayed to two of three readers. Fix: "undated (date not displayed)" unless A2 reads one.
FND-14 [Minor] some facts rows still compound (magnific tag + consequence; dreamstime images/CSV/MR order; vecteezy dropzone + batch edit; 123rf levels + range); SPEC-vecteezy "Not accepted…" row has 90 d under SPEC. Fix: split at filing; align TTL or key.
FND-15 [Note] C5 also supported by DT-2a opening post (no generated faces, release impossible). Add to C5 refs.
FND-16 [Note] MG-2a also: "AI generated" in titles optional; EPS/PSD must always be tagged — relevant to RS-PS-07.
FND-17 [Note] some comparison cells ("Approved-tool list: None" 123RF; "Exclusivity: Not stated") lack IDs/pages checked; facts table omits P-RES§4.1 "scope" column (key encodes agency).
FND-18 [Note] no page read raw by producer or auditor; "summary" rows and DT-5 primary URL need the A2 direct read (DR-0013).
verdict: PASS-WITH-MINORS (L4§6.1). Both r1 Majors fixed and confirmed; Minors corrected by the orchestrator at filing; all facts UNVERIFIED pending P-RES§5 / DR-0013.
rule-set feedback: P-RES§4.1 lists a "scope" facts column while brief criterion 6 lists key, statement, TTL — say whether the key satisfies "scope".
=== END AUDIT ===
