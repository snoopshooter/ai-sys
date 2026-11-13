---
id: RS-SH-03
title: Product Listing Creation
version: 1.0.0
level: ruleset
domain: SH
depends: [DL-SH-1, DL-SH-2, L6]
applies_to: [execution]
risk: R2
status: ratified
purpose: Create complete, import-ready product listings where every claim traces to supplier facts or samples.
---
# RS-SH-03 — Product Listing Creation

## §1 Inputs
**§1.1** Product facts from supplier or samples, images, pricing decision.

## §2 Procedure
**§2.1** Write title and description per DL-SH-1§2.1; variants per DL-SH-1§2.2.
**§2.2** SEO fields, alt texts, tags and collections.
**§2.3** Only verified claims (DL-SH-2§2.1); realistic shipping text (DL-SH-2§2.4).
**§2.4** Produce an import-ready CSV or API JSON payload.

## §3 Output
**§3.1** Listing payloads + claims-to-source table.

## §4 Acceptance criteria
**§4.1** All required fields present; every claim traced to a source; no prohibited claims; storewide SKU uniqueness checked; payload validates.
