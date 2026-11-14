---
id: REG-AMEND
title: Amendments Pending
level: register
status: live
purpose: Proposed and ratified-but-uncompiled amendments. RATIFIED rows are loaded at every check-in and prevail over the text they amend (K§4.3).
---
# AMENDMENTS PENDING

> Statuses: PROPOSED → RATIFIED | REJECTED → COMPILED (L1§2–§4).
> `tools/kit.py pack` injects every row whose Status is RATIFIED into each load-set.
> Recompile when: any C-level row is RATIFIED, ≥ 10 RATIFIED rows, a budget is exceeded, or 30 days pass (L1§4.1).

| AM | Date | Target clause (version) | Level | Bump | New text (exact) | Origin | Ratified by | Status |
|---|---|---|---|---|---|---|---|---|
| AM-0001 | 2026-11-14 | P-RES§4.1 (1.0.0) | I | MINOR | Add to the RESEARCH template, before `=== END RESEARCH ===`: `criteria: 1 ✓ evidence … (one line per acceptance criterion)` and `self-check: P-RES§3 ✓ · L6 ✓ · scope ✓`. Add sentence: "Questions go in a separate QBATCH packet (L2§2.2), never inside the report." | DR-0012; A1 audits of T-0001, T-0002, T-0004 (rule-set feedback); L4§8.1 gap | Principal 2026-11-14 (DR-0020) | RATIFIED |
| AM-0002 | 2026-11-14 | P-RES§3.2 (1.0.0) | I | MINOR | Append: "If a source was read only through a tool that summarises pages, mark the claim `read via summary`; the A1 audit or the cross-check (P-RES§5) must confirm such claims against the original page." | A1 audit of T-0002 (rule-set feedback); all three research reports used summarising fetch tools | Principal 2026-11-14 (DR-0020) | RATIFIED |
| AM-0003 | 2026-11-14 | RS-CORE-01§3.4 (1.0.0) | I | MINOR | Append: "A criterion that depends on what an outside party publishes says so (e.g. 'where published'), so that an honestly reported gap with the pages checked is not a failure." | A1 audit of T-0004 (rule-set feedback: AC2 vs AC4) | Principal 2026-11-14 (DR-0020) | RATIFIED |
| AM-0004 | 2026-11-14 | RS-PS-06§2 (1.0.0) | I | MINOR | Add §2.5: "Keep every generated original unmodified in media/01-generated; post-process copies only. Never remove or alter provenance metadata or watermarks (C2PA, SynthID, etc.) where the generator's terms in FACTS forbid it; record in the tech table whether provenance survived each step." | T-0004 implication 2 (BFL and Stability forbid removing credentials; OpenAI indemnity excludes modified output); T-0002 FND-3 | Principal 2026-11-14 (DR-0020) | RATIFIED |
| AM-0005 | 2026-11-14 | RS-PS-04§2.1 (1.0.0) | I | MINOR | Append: "Use a pinned, dated model snapshot where the provider offers one; if only an alias exists, record the alias plus the exact model/version string returned by the API (L6§3.2)." | T-0004 implication 4 (OpenAI 2.6 alias-only; BFL version: latest); model churn | Principal 2026-11-14 (DR-0020) | RATIFIED |
| AM-0006 | 2026-11-14 | L4§2.1 (1.0.0) | Lw | MINOR | Add note under the table: "Deep Research tasks (P-RES) have no rule set: A1 decides acceptance; facts reach VERIFIED only after the cross-provider check in P-RES§5, which counts as their A2." | Ambiguity met tonight applying L4§2.1 to research briefs T-0001..T-0005; needs A1+A2 consistency audit before ratification (L1§5.2) | Principal 2026-11-14 (DR-0020) | RATIFIED |
| AM-0007 | 2026-11-14 | RS-PS-01§2.1, §2.4 (1.0.0) | I | MINOR | §2.1: "Lead time is measured to the start of the buyer search window where the agency publishes one (else to the event date)." §2.4: "Total = unweighted sum of the five scores (max 25); ties broken by generation fit, then competition, then IP risk, then lead time." Add: "Allowed demand sources: agency trend/insight pages, Google Trends exports, published spending data; state each source." | T-0005 QBATCH Q-?1, Q-?2, Q-?8; DR-0015 | Principal 2026-11-14 (DR-0020) | RATIFIED |
| AM-0008 | 2026-11-14 | L7§2.4 (1.0.0) | Lw | MINOR | "Deep Research: + L2 + L3 + L6 + the research brief." (adds the question-batch and packet formats research chats must use) | T-0005 QBATCH Q-?4; DR-0015 | Principal 2026-11-14 (DR-0020) | RATIFIED |
| AM-0009 | 2026-11-14 | L6§5.2 (1.0.0) | Lw | MINOR | Append: "calendar dates fixed by rule: until the event; dates depending on observation (e.g. moon sighting): 30 days." | T-0005 QBATCH Q-?6; DR-0015 | Principal 2026-11-14 (DR-0020) | RATIFIED |
