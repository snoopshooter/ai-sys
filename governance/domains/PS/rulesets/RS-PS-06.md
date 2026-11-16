---
id: RS-PS-06
title: Post-processing & Technical Prep
version: 1.1.0
level: ruleset
domain: PS
depends: [DL-PS-1]
applies_to: [execution, operator]
risk: R1
status: ratified
purpose: Apply only the instructed fixes, upscale and convert so every file meets every target agency's verified spec.
---
# RS-PS-06 — Post-processing & Technical Prep

## §1 Inputs
**§1.1** KEEP and FIX files with fix instructions; agency spec FACTS (VERIFIED).

## §2 Procedure
**§2.1** Apply fixes (retouch, inpainting) limited strictly to the instruction.
**§2.2** Upscale to the highest target-agency requirement; check at 100% zoom (DL-PS-1§6.1).
**§2.3** Convert format and colour profile; check file-size limits; create per-agency variants only if specs differ.
**§2.4** Keep file names unchanged (DL-PS-1§6.3).
**§2.5** Keep every generated original unmodified in media/01-generated; post-process copies only. Never remove or alter provenance metadata or watermarks (C2PA, SynthID, etc.) where the generator's terms in FACTS forbid it; record in the tech table whether provenance survived each step.

## §3 Output
**§3.1** Final files + tech table: file · dimensions · format · profile · size · OK per agency.

## §4 Acceptance criteria
**§4.1** Every file meets every target agency's spec; fixed files show no new artifacts (before/after check); names unchanged.
