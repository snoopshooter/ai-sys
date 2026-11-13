---
id: RS-CORE-09
title: Incident Response & Rollback
version: 1.0.0
level: ruleset
domain: CORE
depends: [L5]
applies_to: [orchestrator, operator, execution]
risk: R3
status: proposed
purpose: Stop, contain, notify, recover and learn from incidents; fix the rule that failed.
---
# RS-CORE-09 — Incident Response & Rollback

## §1 When
**§1.1** Any incident (L5§9).

## §2 Immediate response
**§2.1** Stop: halt all Operator runs in the project; freeze related manifests.
**§2.2** Contain: rotate exposed secrets; unpublish or revert where the manifest's rollback covers it (Orchestrator approval; Principal if R3).
**§2.3** Notify the Principal at once: what happened, impact, current state, actions taken, decision needed.

## §3 Recovery
**§3.1** Run the rollback manifest, verify, and file the RUNLOG.

## §4 Post-incident review
**§4.1** Within 72 hours, in an Execution chat, blameless: timeline; root cause (5 whys); which rule failed or was missing; amendments at the highest fitting level; detection improvements; sweep if past work is affected.

## §5 Acceptance criteria
**§5.1** State restored, or the residual state explicitly accepted by the Principal; review filed; amendments proposed.
