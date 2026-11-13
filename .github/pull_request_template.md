<!--
Use this template for governance amendments and recompilations (L1, RS-CORE-05).
For project work or register updates, delete the template and describe the change briefly.
Merging a governance PR = Principal ratification (projects/ROOT/profile.md).
-->

## Amendment

| Field | Value |
|---|---|
| AM ID(s) | AM-… |
| Target clause(s) + current version | e.g. L4§2.1 @1.0.0 |
| Impact level | I / Lw / C |
| Version bump | MAJOR / MINOR / PATCH |
| Origin | DR-… / AR-… / hotspot / task … |

**Reason (one paragraph):**

**Collateral check — clauses that cite the target:** (none / list, conflicts checked)

**Affected past work:** none / sweep query: stamp contains `<DOC>@<old MAJOR>` (RS-CORE-07)

## Checklist
- [ ] Minimal change, written at the highest level where the issue originates (K§2.7)
- [ ] `version:` bumped in every changed governed file (K§5.3) — CI `prcheck`
- [ ] `governance/CHANGELOG.md` entry added, with redirect lines for renumbered clauses (L1§4.4)
- [ ] `python3 tools/kit.py lint` → 0 errors; `python3 tools/kit.py index` re-run
- [ ] Size budgets respected (K§12.2)
- [ ] AMENDMENTS_PENDING rows updated (status → COMPILED after merge)
- [ ] Lw / C level: A1 **and** A2 consistency audits attached (L1§5.2)
