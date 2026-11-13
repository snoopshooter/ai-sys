---
id: DL-WP-1
title: Site Operations & Change Safety
version: 1.0.0
level: domain-law
domain: WP
depends: [L5]
status: ratified
purpose: Backups, staging, update policy, code standards, smoke tests and the security baseline for WordPress sites.
---
# DL-WP-1 — Site Operations & Change Safety

## §1 Scope
**§1.1** Anything that changes a site's code, configuration, plugins, theme or hosting.

## §2 Backups
**§2.1** Before any R2 or R3 change: a fresh full backup (files and database) or host snapshot, confirmed to exist, be complete and be recent; its location goes in the manifest.
**§2.2** Standing backups: daily database, weekly full, an off-site copy, at least 30 days' retention (the profile may extend).

## §3 Staging
**§3.1** Where staging exists, every code, plugin, theme or update change is applied and verified there first. Without staging, any non-content change is R3.

## §4 Updates
**§4.1** Patch and minor plugin/theme updates: weekly window, staging first, then production, then smoke test (§6). Major core, PHP or plugin updates are R3.
**§4.2** Security updates for actively exploited vulnerabilities may skip the weekly window, never the backup.

## §5 Code
**§5.1** Custom code lives in a Git repository and is deployed by tagged release. The admin theme/plugin editor is disabled (`DISALLOW_FILE_EDIT`).
**§5.2** Follow WordPress coding standards: escape output, sanitise input, use nonces and capability checks, prepare SQL statements.

## §6 Smoke test
**§6.1** After every change: home page, a post, a page, an archive, search, contact form, affiliate or checkout links if present; admin login; no new PHP errors in the log; Core Web Vitals within budget.

## §7 Security baseline
**§7.1** 2FA for every admin; least-privilege roles; one Application Password per integration, revoked when unused; XML-RPC disabled unless needed; security headers; correct file permissions; scheduled malware scans; monthly review of admin users and application passwords.
