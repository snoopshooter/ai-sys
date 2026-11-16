---
id: RS-PS-04
title: Generation Run
version: 1.1.0
level: ruleset
domain: PS
depends: [DL-PS-1, L5, L6]
applies_to: [execution, operator]
risk: R1
status: ratified
purpose: Produce images from an accepted prompt batch with full provenance and reconciled counts.
---
# RS-PS-04 — Generation Run

## §1 When
**§1.1** Producing images from an accepted prompt batch. Via API or automation it is an Operator run under an R1 manifest (L5§3.1); done by hand, the Principal runs it and returns the files.

## §2 Procedure
**§2.1** Generate the planned count per prompt; write the provenance record (L6§3.2) immediately; name files per DL-PS-1§6.3. Use a pinned, dated model snapshot where the provider offers one; if only an alias exists, record the alias plus the exact model/version string returned by the API (L6§3.2).
**§2.2** Never edit prompts during the run; a change becomes a new revision of the prompt batch.
**§2.3** Track cost and failures.

## §3 Output
**§3.1** File set + provenance table + run summary (generated, failed, cost).

## §4 Acceptance criteria
**§4.1** Every file has a provenance row; naming consistent; counts reconcile with the batch.
