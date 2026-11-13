---
id: RS-PS-03
title: Prompt Batch Engineering
version: 1.0.0
level: ruleset
domain: PS
depends: [DL-PS-1, L6]
applies_to: [execution]
risk: R1
status: proposed
purpose: Write one clean, tool-valid prompt per shot variant, free of protected names, with a pilot for new tools or themes.
---
# RS-PS-03 — Prompt Batch Engineering

## §1 Inputs
**§1.1** Accepted shot list; target generation tool and its VERIFIED facts (capabilities, parameters, licence).

## §2 Procedure
**§2.1** One prompt per shot variant, plus negative prompt and parameters where the tool supports them.
**§2.2** Describe content in photographic terms — subject, setting, lens, light, composition, mood — never by artist, brand or work names (DL-PS-1§2.1).
**§2.3** Add avoidance terms for known failure modes (text, logos, watermarks, extra fingers) as the tool supports.
**§2.4** If the tool or theme is new, mark 3–5 prompts as a pilot to be generated and reviewed before the full batch.

## §3 Output
**§3.1** Table or CSV: shot ID · variant · prompt · negative prompt · parameters · aspect ratio · image count · pilot flag.

## §4 Acceptance criteria
**§4.1** One row per variant; zero forbidden names (checked against DL-PS-1§2.1); parameters valid for the tool; aspect ratios match the shot list.
