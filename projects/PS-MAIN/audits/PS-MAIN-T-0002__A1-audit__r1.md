<!-- audit of PS-MAIN-A-0002 r1 (task PS-MAIN-T-0002) · tier A1 · auditor: Claude Fable 5.2 (independent) · verdict: FAIL · filed by ORCH-PS-MAIN 2026-11-14 -->

=== AUDIT PS-MAIN-T-0002 r1 A1 ===
from: A1 auditor (Execution, RS-CORE-03)   to: ORCH-PS-MAIN
project: PS-MAIN   risk: R1
stamp: K@1.0.0 DC-PS@1.0.0 L2@1.0.0 L3@1.0.0 L4@1.0.0 L6@1.0.0 P-EXEC@1.0.0 P-RES@1.0.0 RS-CORE-02@1.0.0 RS-CORE-03@1.0.0
refs: BRIEF PS-MAIN-T-0002 · artifact PS-MAIN-A-0002 r1 · DR-0003 · DR-0010
auditor model: Claude Fable 5.2   independent: yes

scope / sample: 100% of findings rows #1–#28, the 7 register rows, implications and gaps. 26 pages re-opened on 2026-11-14 (segment-level reads through web fetch; direct download blocked by the session proxy). Auditor-side gaps: ROW Terms did not load (3 URL variants); Services Agreement not attempted; community/ScanCode leads not opened.

criteria:
1 MET — ownership / "if any" assignment, non-uniqueness, Third Party Output carve-out and Input warranty match the Europe Terms; ROW text is a declared, deferred gap.
2 NOT MET — Europe Terms part confirmed; usage-limit part wrong on the Service Terms (FND-1) and loose on the Usage Policies likeness clause (FND-2).
3 MET — Images 2.5 on all tiers, any aspect ratio, Save-to-download confirmed; absence findings for pixel size, format and numeric limit look right; API sizes/formats in #18 confirmed.
4 MET — C2PA + SynthID, verify-tool semantics, removal/survival statements confirmed; labelling consequences kept as implications.
5 MET — Plus USD 20/month, API billed separately, credit amounts and expiry, SIWC exclusion, per-1M-token prices confirmed (attribution: FND-4).
6 MET — keys present, TTLs consistent with L6§5.2, all UNVERIFIED.
7 MET — gaps and contradictions listed and real.

method (P-RES§3): primary sources met; dates met; fact vs interpretation mostly met (FND-7); no recommendation met; quote limit met.

findings:
FND-1 [Major] row #9 and register row 3 · AC2, RS-CORE-03§3.5, K§2.2 · Service Terms (upd 2026-10-16) section 6 "Image and Video Capabilities" exists: bars reproducing a person's likeness from image/video inputs without express consent and necessary rights, bars identifying people from inputs, sets a rights warranty/licence for images shared publicly on the Services. Row #9 says there are no image-specific terms, at "high" confidence. · Fix: correct #9; carry the section 6 likeness limit into the usage-limits register row.
FND-2 [Minor] row #10, register row 3 · Usage Policies likeness ban is qualified ("in ways that could confuse authenticity"); output states it unqualified. · Fix: restate with qualifier or mark the broader reading as interpretation.
FND-3 [Minor] rows #8, #22, implication 4 · Europe Terms also ban circumventing rate limits/restrictions and bypassing protective measures or safety mitigations, and rights-infringing use; omitted, and relevant to automation and to the #22 absence claim on removing provenance. · Fix: add; note the clause as a possible contrary reading in #22.
FND-4 [Minor] row #26 · The 823-token / USD 0.02469 example is in the image generation guide, labelled for GPT-Image-2.6; the 2.5 Flare page says the calculator does not estimate 2.5 token use; pricing-page Standard table lists only 2.6 at 8/30, 2.5 figures come from the model page. · Fix: re-attribute; say which page supports each price.
FND-5 [Minor] register row 7, implication 4 · 0.25 upper bound and "320 images" use GPT Image 1 (shut down 2026-10-23); highest live figure is 0.211. · Fix: make range and derived volume consistent with live models.
FND-6 [Minor] row #17 · Plans page: Plus = "More complex and accurate image creation"; "faster" is Pro only. · Fix: align wording.
FND-7 [Minor] rows #20, #7 · Images 2.5 card does not say C2PA is "easier to strip" (it says watermarking makes provenance more resilient); "does not require a business plan" is an absence inference. · Fix: mark as interpretation / absence.
FND-8 [Minor] QBATCH block · L2§2.1, L2§8.1 · Questions in a table at the end, not the L2§2.2 template, no recommendation. Already answered (DR-0010); format only. · Fix: use L2§2.2 in future.
FND-9 [Note] row #24 · Credits guide names Pro and Business as eligible and Enterprise ineligible; "Free, Go, Plus not eligible" is derived; Enterprise omitted. · Fix: mark derived, add Enterprise.
FND-10 [Note] answer line 1, register row 1 · Europe Terms are not the Principal's contract (ROW governs, DR-0010); register row 1 must keep EEA/CH/UK scope and must not be read as satisfying DC-PS§3.7. · Fix: keep scope label prominent.
FND-11 [Note] row #15 lead · Search results show an "OpenAI_Support" post in the cited community thread; still a lead only.

verdict: FAIL — one Major (FND-1), per L4§6.1. Other rows hold or have Minor wording issues; absence findings in #6, #15, #16, #17, #22 consistent with auditor's reads.

rule-set feedback:
- P-RES§4 has no QBATCH slot inside the RESEARCH packet; its "open questions" field invites the L2§8.1 pattern (FND-8).
- P-RES§3.2 could say how to record a source read only through a summarising fetch tool; the P-RES§5 cross-check should include a manual browser read of the Europe Terms, Service Terms and, when reachable, the ROW Terms.
=== END AUDIT ===
