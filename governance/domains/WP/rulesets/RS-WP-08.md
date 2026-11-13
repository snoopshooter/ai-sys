---
id: RS-WP-08
title: Custom Code (Child Theme / Site Plugin)
version: 1.0.0
level: ruleset
domain: WP
depends: [DL-WP-1, L6]
applies_to: [execution]
risk: R2
status: ratified
purpose: Implement the minimal secure code change in a child theme or site plugin, tested on staging, with deploy manifest.
---
# RS-WP-08 — Custom Code

## §1 Inputs
**§1.1** Requirement; site stack FACTS; repository access (read/write to the repo only, never production).

## §2 Procedure
**§2.1** Choose the minimal solution: settings or blocks before code; a vetted plugin before custom code where sensible.
**§2.2** Implement in the child theme or site plugin following DL-WP-1§5.2; include readme, version and changelog.
**§2.3** Test on staging and record evidence.
**§2.4** Write the deployment manifest (tagged release).

## §3 Output
**§3.1** Repository diff + test plan with results + deployment manifest.

## §4 Acceptance criteria
**§4.1** No core or parent-theme edits; escaping, sanitising, nonces and capability checks present; no PHP notices; staging evidence attached; rollback = previous tag.
