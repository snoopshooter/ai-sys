---
id: RS-CORE-05
title: Amendment & Recompilation
version: 1.0.0
level: ruleset
domain: CORE
depends: [L1, L2]
applies_to: [orchestrator, execution, arbitration]
risk: R3
status: ratified
purpose: Draft precise amendments and recompile the governance set into new versions with diff, changelog and clean lint.
---
# RS-CORE-05 — Amendment & Recompilation

## §1 When
**§1.1** Amendment proposals; recompilation triggers (L1§4.1); hotspot reviews (L4§10.2).

## §2 Drafting an amendment
**§2.1** Locate the highest level where the issue originates (K§2.7).
**§2.2** Write the exact replacement text: minimal change, stable clause IDs where possible.
**§2.3** Find every clause that cites the target (search by ID) and check for collateral conflicts.

## §3 Recompilation procedure
**§3.1** Inputs: current governance set, RATIFIED amendments, CHANGELOG, INDEX. Model: strongest available.
**§3.2** Apply amendments in AM order; overlaps resolve by later ratification (K§4.3). A true conflict between amendments → stop, QBATCH.
**§3.3** Compress: remove duplication, merge clauses that say the same thing, delete rules made obsolete (list them).
**§3.4** Bump versions per K§5.3; write the CHANGELOG entry with redirect lines for renumbered clauses (L1§4.4).
**§3.5** Run `tools/kit.py lint` until it reports zero errors; check size budgets; regenerate INDEX.
**§3.6** Submit: new files, a diff per document, the changelog, AMs to mark COMPILED, and MAJOR changes as sweep candidates.

## §4 Amendment Proposal template
```
=== AMENDMENT AM-? ===
target: <DOC>§<n> (version)   level: I | Lw | C   bump: MAJOR | MINOR | PATCH
origin: DR-… | AR-… | hotspot | task <id>
current text: "…"
new text: "…"
reason: …
collateral: clauses citing target: … (checked: no conflict | conflict …)
affected past work: none | query: stamp contains <DOC>@<old MAJOR>
=== END AMENDMENT ===
```

## §5 Acceptance criteria
**§5.1** Lint clean; every ratified AM applied or its omission explained; changelog complete; budgets respected.
