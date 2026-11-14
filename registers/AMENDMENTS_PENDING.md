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
| AM-0001 | 2026-11-14 | P-RES§4.1 (1.0.0) | I | MINOR | Add to the RESEARCH template, before `=== END RESEARCH ===`: `criteria: 1 ✓ evidence … (one line per acceptance criterion)` and `self-check: P-RES§3 ✓ · L6 ✓ · scope ✓`. Add sentence: "Questions go in a separate QBATCH packet (L2§2.2), never inside the report." | DR-0012; A1 audits of T-0001, T-0002, T-0004 (rule-set feedback); L4§8.1 gap | — | PROPOSED |
| AM-0002 | 2026-11-14 | P-RES§3.2 (1.0.0) | I | MINOR | Append: "If a source was read only through a tool that summarises pages, mark the claim `read via summary`; the A1 audit or the cross-check (P-RES§5) must confirm such claims against the original page." | A1 audit of T-0002 (rule-set feedback); all three research reports used summarising fetch tools | — | PROPOSED |
