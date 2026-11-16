# CHANGELOG — governance set

Format per L1§7: one entry per recompilation; redirect lines for renumbered clauses (L1§4.4).

## Recompilation AM-0001..AM-0011, AM-0013, AM-0014 — 2026-11-15 (r2 2026-11-16) — proposed (ROOT-T-0001; DR-0020, DR-0039, DR-0067)
- Trigger: 11 ratified, uncompiled amendments (L1§4.1); r2 adds AM-0013 and AM-0014, ratified during the recompilation (DR-0067) — 13 amendments compiled. Procedure RS-CORE-05§3. All bumps MINOR (K§5.3): new or clarified rules, no past work invalidated.
- Changed documents: `status: ratified` → `status: proposed` until the Principal ratifies the set by merging (L1§5.3; set back to `ratified` in a status-only commit, as for 1.0.0).
- Unchanged documents keep their 1.0.0 version and `ratified` status.

| Document | Old → new | AMs applied | Clauses |
|---|---|---|---|
| L4 | 1.0.0 → 1.1.0 | AM-0006, AM-0014 | §2.1 note added under the table (AM-0006), then its text replaced by AM-0014 (one bump per recompilation) |
| L6 | 1.0.0 → 1.1.0 | AM-0009 | §5.2 appended (calendar-date TTLs) |
| L7 | 1.0.0 → 1.1.0 | AM-0008 | §2.4 replaced (Deep Research load-set + L2 + L3) |
| P-RES | 1.0.0 → 1.1.0 | AM-0001, AM-0002, AM-0010 | §4.1 template lines `criteria`, `self-check` + QBATCH sentence; §3.2 appended (AM-0002, then AM-0010) |
| DL-PS-1 | 1.0.0 → 1.1.0 | AM-0013 | §6.2 "strip unrelated metadata" replaced (provenance metadata and watermarks protected by generator terms are never stripped) |
| RS-CORE-01 | 1.0.0 → 1.1.0 | AM-0003 | §3.4 appended |
| RS-CORE-03 | 1.0.0 → 1.1.0 | AM-0010 | §3.5 appended (research re-read check; added to the procedure checklist without renumbering) |
| RS-PS-01 | 1.0.0 → 1.1.0 | AM-0007, AM-0011 | §2.1 appended (lead time); §2.4 appended (total, ties, allowed demand sources); §2.2 appended (competition queries) |
| RS-PS-04 | 1.0.0 → 1.1.0 | AM-0005 | §2.1 appended |
| RS-PS-06 | 1.0.0 → 1.1.0 | AM-0004 | §2.5 added |

- Compression (RS-CORE-05§3.3): P-RES§3.2 — AM-0002 and AM-0010 both required marking summarised claims `read via summary`; the marking is stated once (AM-0002 wording) and AM-0010's "is never the sole basis for a VERIFIED fact" joins that sentence as ", and such a claim is never the sole basis for a VERIFIED fact". No other rewording; no rules deleted as obsolete.
- Superseded within this recompilation (K§4.3, later ratification prevails): AM-0006's L4§2.1 note text ("Deep Research tasks (P-RES) have no rule set: A1 decides acceptance; …") is replaced in full by AM-0014's text; AM-0006 is compiled only through AM-0014.
- Citation form (AM-0013): the ratified row reads "RS-PS-06 clause 2.5 (added on amend/AM-0011)" because that clause did not yet exist on `main`; compiled as the standard citation `RS-PS-06§2.5` (K§5.1), which resolves on this branch. No change of meaning.
- Collateral edits (RS-CORE-05§2.3): none needed. Citations of the amended clauses (K§5.1, K§6.2, K§7.2, K§13.1, L1§9.1, L2§1.2, L7§2.8, DC-PS§3.3, P-ORCH§2.1, P-ORCH§3.4, RS-CORE-01§3.3, RS-CORE-03§1.1, RS-CORE-04§1.1, RS-CORE-06§3.7) were checked and have no conflict. L7§2.8 (`tools/kit.py pack` builds load-sets per §2) now matches §2.4: the research load-set adds L2 and L3 (tool fixed on `main`, DR-0061). DL-PS-1§6.2 has no citing clause; subject-matter check ("strip", "watermark", "provenance"): DL-PS-1§3.1 (discard images containing watermarks) and RS-PS-03§2.3 can both be followed alongside §6.2 — no conflict. Subject-matter check ("accept"): the new L4§2.1 note agrees with K§2.4, K§3.2, K§7.1, L4§1.1, L4§8.1, P-ORCH§1.2, P-ORCH§4.1, and with `applies_to: research` in RS-PS-01, RS-WP-03, RS-SH-02, RS-CORE-10.
- Redirects: none (no clause renumbered).
- Not applied: AM-0012 (PROPOSED, not ratified).
- Sweep candidates (L1§6): none (no MAJOR change).

## 1.0.0 — ratified on merge of the ratification pull request (DR-0001)
- All 63 governed documents and the 3 profile templates: `status: proposed` → `status: ratified`. No text or version changes.
- Principal reviewed K, L2 and L5 before merging (Q1 answer B).

## 1.0.0 — 2026-11-13 — initial proposal (status: proposed)
- Created K, L1–L7, P-ORCH, P-EXEC, P-RES, P-WORK, P-ARB, P-OPS, RS-CORE-01…10.
- Domain packs: DC-PS, DL-PS-1/2, RS-PS-01…10; DC-WP, DL-WP-1/2, RS-WP-01…10; DC-SH, DL-SH-1/2, RS-SH-01…10.
- Awaiting Principal ratification (DR-0001). On ratification: set `status: ratified` in every file; no version change.
- Redirects: none.
