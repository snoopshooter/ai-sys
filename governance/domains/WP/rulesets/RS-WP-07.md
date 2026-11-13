---
id: RS-WP-07
title: Publishing via API
version: 1.0.0
level: ruleset
domain: WP
depends: [DL-WP-1, DL-WP-2, L5, RS-CORE-08]
applies_to: [execution]
risk: R2
status: ratified
purpose: Turn accepted articles into a draft-first REST API publishing manifest with per-URL verification and rollback.
---
# RS-WP-07 — Publishing via API

## §1 Inputs
**§1.1** Accepted articles, SEO fields, media, link change list; site API FACTS.

## §2 Procedure
**§2.1** Manifest order per post: upload media → create post as draft → set taxonomy and SEO fields → verify the draft renders → publish or schedule.
**§2.2** Link updates to existing posts are separate actions.
**§2.3** Volumes above the profile R3 threshold go to the Principal gate (DC-WP§5.1).
**§2.4** Verification per URL: HTTP 200, correct title and meta, present in sitemap, no layout break.

## §3 Output
**§3.1** Manifest + JSON payload per post.

## §4 Acceptance criteria
**§4.1** Payloads valid for the REST schema; drafts before publishing; verification per URL; rollback defined (revert to previous revision or unpublish).
