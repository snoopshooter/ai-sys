---
id: RS-PS-07
title: Metadata Authoring
version: 1.0.0
level: ruleset
domain: PS
depends: [DL-PS-2, L6]
applies_to: [execution]
risk: R2
status: proposed
purpose: Write truthful titles, ordered relevant keywords, categories and AI flags; export per-agency CSV in verified format.
---
# RS-PS-07 — Metadata Authoring

## §1 Inputs
**§1.1** Final files (the executor must see them), shot list, agency metadata FACTS (VERIFIED).

## §2 Procedure
**§2.1** Per image write title, description where the agency uses one, keywords ordered by relevance, categories and flags (AI-generated, people/property) per DL-PS-2§2 and DL-PS-2§4.
**§2.2** Describe what is visible; never invent places, events or identities (DL-PS-2§2.5).
**§2.3** Produce one CSV per agency in that agency's VERIFIED format.

## §3 Output
**§3.1** Metadata table + per-agency CSV files.

## §4 Acceptance criteria
**§4.1** Every image has complete metadata; lengths and counts within limits; zero trademarks or names; keyword relevance passes a spot check of 10 images; AI flag set per FACTS; CSVs match the verified format.
