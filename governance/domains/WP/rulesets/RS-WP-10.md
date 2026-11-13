---
id: RS-WP-10
title: Site Audit
version: 1.0.0
level: ruleset
domain: WP
depends: [DL-WP-1, DL-WP-2, L6]
applies_to: [execution]
risk: R1
status: proposed
purpose: Audit technical SEO, performance, security, content, compliance and accessibility; output a prioritised fix list.
---
# RS-WP-10 — Site Audit

## §1 Inputs
**§1.1** Crawl export, Search Console and analytics exports, Core Web Vitals data, plugin inventory.

## §2 Procedure
**§2.1** Technical: indexing, status codes, redirects, canonicals, sitemaps, robots.
**§2.2** Performance: Core Web Vitals against the profile budget.
**§2.3** Security: baseline DL-WP-1§7.
**§2.4** Content: thin, outdated or cannibalised pages; missing disclosures.
**§2.5** Compliance and accessibility: legal pages, consent, L6§8.

## §3 Output
**§3.1** Findings with severity and evidence; prioritised fix list mapped to rule sets.

## §4 Acceptance criteria
**§4.1** Every area covered; every finding evidenced; every fix mapped to a rule set.
