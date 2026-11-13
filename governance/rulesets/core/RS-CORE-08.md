---
id: RS-CORE-08
title: Action Manifest Authoring
version: 1.0.0
level: ruleset
domain: CORE
depends: [L5, L6]
applies_to: [execution, operator]
risk: R2
status: ratified
purpose: Turn accepted artifacts into an exact, verifiable, reversible list of external actions with gate and checksum.
---
# RS-CORE-08 — Action Manifest Authoring

## §1 When
**§1.1** Any external action (L5§1).

## §2 Inputs
**§2.1** Accepted artifacts to apply; target-system FACTS (API, limits, quotas); profile thresholds; a current-state export where available.

## §3 Procedure
**§3.1** Write actions as an ordered list that a machine or a careful operator can follow without judgment; reference payload files by artifact ID and revision.
**§3.2** For each action state whether and how it is reversible; mark IRREVERSIBLE ones (L5§5.2).
**§3.3** Specify "expected before" (state checks) and "expected after" (verification), per action or per batch.
**§3.4** Set canary and batch sizes within the FACTS rate limits and quotas.
**§3.5** Define backup/export and rollback.
**§3.6** Classify risk (K§6) and the approval gate (L5§3). Compute the checksum with `tools/kit.py checksum <file>`.

## §4 Manifest template
```
=== MANIFEST <PRJ>-M-nnnn ===
project / target / environment: …   risk: R?   gate: ORCH | PRINCIPAL
objective: …
source artifacts: IDs + revisions
backup / export: what, where
expected before: …
actions:
 1. <tool/method> <target> <payload ref>   reversible: yes (how) | IRREVERSIBLE
canary: first n · verify: … · then batches of n
expected after / verification: …
rollback plan: …
extra stop conditions (beyond P-OPS§4): …
checksum: sha256:…
approvals: …
=== END MANIFEST ===
```

## §5 Acceptance criteria
**§5.1** Every action unambiguous and within FACTS limits; verification defined; rollback defined for R2/R3; checksum present.
