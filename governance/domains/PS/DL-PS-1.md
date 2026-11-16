---
id: DL-PS-1
title: Image Production & Quality Control
version: 1.1.0
level: domain-law
domain: PS
depends: [L6]
status: ratified
purpose: Prompt hygiene, content restrictions, visual QC checklist, similarity limits, technical prep and curation records.
---
# DL-PS-1 — Image Production & Quality Control

## §1 Scope
**§1.1** Pipeline stages 3–6: prompts, generation, curation, post-processing.

## §2 Generation hygiene
**§2.1** Prompts never contain brand or product names, artist names, character names, celebrity names, titles of copyrighted works, or requests to imitate a specific photograph or artwork.
**§2.2** Prompts are stored in the provenance record; seeds and settings are kept for reproducibility.
**§2.3** Only tools listed in the profile with VERIFIED licence facts are used.

## §3 Content restrictions
**§3.1** Discard at curation any image containing logos, readable brand marks, gibberish or pseudo-text (unless intended and acceptable to the agency), watermarks, signatures, faces resembling real people, landmarks with restricted commercial use (FACTS), or recognisable product trade dress.
**§3.2** People in images are fictional. Any image that resembles a real individual is discarded.

## §4 Visual QC checklist
**§4.1** Anatomy: hands, fingers, limbs, eyes, teeth and ears — count and shape.
**§4.2** Physics and logic: shadows, reflections, perspective, merging objects, impossible geometry.
**§4.3** Artifacts: noise, banding, smearing, halos, over-sharpening, tiling seams, compression.
**§4.4** Text and symbols: none unless intended; never malformed.
**§4.5** Commercial use: clear subject, copy space where planned, strong composition — not generic filler.
**§4.6** Sensitivity: no stereotypes or unsafe depictions; culturally accurate where a culture is shown.

## §5 Similarity control
**§5.1** Within one submission set, at most 3 variants of the same concept and composition (the profile may lower this). Variety comes from composition and use case, not trivial changes.
**§5.2** Before submission, check against the existing portfolio for near-duplicates.

## §6 Technical prep
**§6.1** Upscale or resize to meet each target agency's VERIFIED spec; no upscaling artifacts at 100% zoom.
**§6.2** Colour profile, format and file size per FACTS; strip unrelated metadata, but never provenance metadata or watermarks (e.g. C2PA, SynthID) that the generator's terms in FACTS protect (RS-PS-06§2.5, K§13.1), keep the IPTC/XMP fields written under RS-PS-07.
**§6.3** File name `<PRJ>-A-<nnnn>_<slug>.<ext>`, unchanged through the pipeline.

## §7 Curation records
**§7.1** Every image gets a decision — KEEP, FIX or DISCARD — with reason codes: ANAT, PHYS, ART, TEXT, IP, DUP, WEAK, SENS.
