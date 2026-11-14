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
| F-0001 | PS-TOOL-LIC-chatgpt | SCOPE EEA/CH/UK ONLY — not the Principal's contract; does not satisfy DC-PS§3.7 (DR-0010). User owns Output; OpenAI assigns rights 'if any'; may not be unique; no express ban on selling/licensing; stock not mentioned; commercial use → Business Use addendum | ChatGPT, EEA/CH/UK | https://openai.com/policies/eu-terms-of-use/ | 2026-11-14 | RES (A-0002 r2) | 90 | 2027-02-12 | UNVERIFIED |
| F-0002 | PS-TOOL-LIC-chatgpt | ROW Terms (govern the Principal, DR-0006) NOT READ — placeholder; research deferred (DR-0010) | ChatGPT, outside EEA/CH/UK | https://openai.com/policies/row-terms-of-use/ | — | — | — | — | UNVERIFIED |
| F-0003 | PS-TOOL-LIC-chatgpt | Usage limits: no likeness without consent in ways that could confuse authenticity; no IP infringement; no deception. Service Terms §6: no reproducing a person's likeness from image/video inputs without express consent and rights | All OpenAI services | https://openai.com/policies/service-terms/ ; https://openai.com/policies/usage-policies/ | 2026-11-14 | RES (A-0002 r2) | 90 | 2027-02-12 | UNVERIFIED |
| F-0004 | PS-TOOL-SPEC-chatgpt | ChatGPT Images 2.5 on all tiers; any aspect ratio; pixel size, format and numeric Plus limit not published | ChatGPT Plus | https://help-lb.openai.com/en/articles/11084440 | 2026-11-14 | RES (A-0002 r2) | 180 | 2027-05-13 | UNVERIFIED |
| F-0005 | PS-TOOL-PROV-chatgpt | C2PA + SynthID on ChatGPT, Codex and API images; C2PA removable by editing/conversion; SynthID may survive some changes; no visible watermark | ChatGPT and API | https://help-lb.openai.com/en/articles/8912793-c2pa-and-synthid-in-openai-generated-images | 2026-11-14 | RES (A-0002 r2) | 180 | 2027-05-13 | UNVERIFIED |
| F-0006 | PS-TOOL-PRICE-openai | Plus has no API access/credits; API billed separately; credits only Pro and Business; Enterprise, Plus, Go, Free ineligible | OpenAI plans | https://developers.openai.com/api/docs/guides/chatgpt-api-credits | 2026-11-14 | RES (A-0002 r2) | 90 | 2027-02-12 | UNVERIFIED |
| F-0007 | PS-TOOL-PRICE-openai | gpt-image-2.6 Standard USD 5/8/30 per 1M tokens (text in/image in/image out); 2.6 Batch 2.50/4/15 DERIVED (table unlabelled, A1 FND-13); older per-image range USD 0.005–0.211 is for DEPRECATED models (shutdown 2026-12-01 / 2027-02-10, A1 FND-12) | OpenAI API | https://developers.openai.com/api/docs/pricing | 2026-11-14 | RES (A-0002 r2) | 30 | 2026-12-14 | UNVERIFIED |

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
