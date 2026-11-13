---
id: RS-PS-08
title: Submission Package & Upload
version: 1.0.0
level: ruleset
domain: PS
depends: [DL-PS-2, L5, RS-CORE-08]
applies_to: [execution]
risk: R3
status: proposed
purpose: Assemble a fully passed per-agency package and the Action Manifest for an Operator upload within quotas.
---
# RS-PS-08 — Submission Package & Upload

## §1 Inputs
**§1.1** Final files, metadata CSVs, curation/technical/metadata PASS records, agency FACTS (upload method, quotas, AI labelling step).

## §2 Procedure
**§2.1** Assemble the package per agency; confirm every file holds all three PASSes (DL-PS-2§3.1).
**§2.2** Write the Action Manifest (RS-CORE-08): upload method and endpoint, file list, metadata CSV, canary (DL-PS-2§3.2), pacing within quota (DL-PS-2§3.3), post-upload steps (AI labelling, submit for review), verification (files visible with correct metadata in the agency portal).
**§2.3** Set the gate: above the profile threshold → R3, Principal (DC-PS§5.1).

## §3 Output
**§3.1** Package listing + manifest.

## §4 Acceptance criteria
**§4.1** Package complete; manifest within quotas; canary defined; AI-disclosure step present; risk class and gate correct.
