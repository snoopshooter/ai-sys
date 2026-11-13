---
id: REG-FACTS
title: Facts Register
level: register
status: live
purpose: Dated, sourced platform rules, specs, laws and market data with TTL (L6§5). Unverified or expired facts never support R2/R3 work.
---
# FACTS

> Default TTL: platform policies 90 d · technical specs / API 180 d · laws and tax 180 d · market and price data 30 d.
> Only Deep Research (P-RES) adds or refreshes rows; R2/R3-critical facts need a cross-provider check (P-RES§5).

## Register
| F-ID | Key | Statement | Scope | Source URL | Verified (date) | By | TTL | Expires | Status |
|---|---|---|---|---|---|---|---|---|---|

## Research backlog (facts the domains depend on — none verified yet)
Every row below is a question, not a fact. Brief one Deep Research task per group, starting with P1.

| Key | Question | Domain | Needed by | Priority |
|---|---|---|---|---|
| PS-AGENCY-AI-<agency> | Does the agency accept AI-generated images? Labelling, restrictions, prohibited subjects, editorial ban? | PS | DL-PS-2, RS-PS-07, RS-PS-08 | P1 |
| PS-AGENCY-SPEC-<agency> | Minimum resolution, formats, colour profile, max file size | PS | RS-PS-06 | P1 |
| PS-AGENCY-META-<agency> | Title length, keyword count, categories, CSV format, release fields | PS | RS-PS-07 | P1 |
| PS-AGENCY-UPLOAD-<agency> | Upload methods (web / FTP / SFTP / API), quotas, pacing, review times | PS | RS-PS-08 | P1 |
| PS-TOOL-LIC-<tool> | Does the generation tool's plan permit selling outputs as stock? Attribution or ownership conditions? | PS | DL-PS-1, RS-PS-03 | P1 |
| PS-LANDMARKS | Landmarks / architecture with restricted commercial use in target agencies | PS | DL-PS-1 | P2 |
| WP-HOST-<site> | Staging, backups, SSH/WP-CLI, PHP versions at the chosen host | WP | DL-WP-1, RS-WP-02 | P1 |
| WP-API | REST API endpoints and Application Password behaviour on current WordPress | WP | RS-WP-07 | P1 |
| WP-SEARCH-POLICY | Current search-engine spam policies and guidance on AI-assisted content | WP | DL-WP-2 | P1 |
| WP-AFFIL-<programme> | Disclosure wording, link-attribute and placement rules of each affiliate programme | WP | DL-WP-2 | P2 |
| SH-PLAN | Plan features and limits relevant to the profile | SH | RS-SH-01 | P1 |
| SH-API | Admin API version, scopes, rate limits, bulk operations | SH | RS-SH-06 | P1 |
| SH-PROHIBITED | Shopify acceptable-use and payment-provider prohibited / restricted products | SH | DL-SH-2 | P1 |
| SH-REFPRICE-<market> | Rules for "compare-at" / reference prices and discounts | SH | DL-SH-2, RS-SH-07 | P1 |
| MKT-CONSUMER-<market> | Withdrawal / return rights, price display incl. tax, imprint requirements | WP, SH | L6§7 | P1 |
| MKT-PRIVACY-<market> | Privacy policy and cookie-consent requirements | WP, SH | L6§7 | P1 |
