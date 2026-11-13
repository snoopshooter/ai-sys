---
id: RS-CORE-10
title: Domain & Project Onboarding
version: 1.0.0
level: ruleset
domain: CORE
depends: [L1, L3, L5, L6]
applies_to: [orchestrator, execution, research]
risk: R2
status: ratified
purpose: Add a new project to an existing domain, or a whole new domain (e.g. Etsy, Amazon KDP), safely.
---
# RS-CORE-10 — Domain & Project Onboarding

## §1 When
**§1.1** A new project in an existing domain, or a new domain.

## §2 New project in an existing domain
**§2.1** Copy the domain's profile template to /projects/<PRJ>/profile.md; the Principal fills goals, markets, brand, budget and thresholds.
**§2.2** Deep Research verifies the domain FACTS for this project's platforms and markets (unverified or expired ones).
**§2.3** Set up credentials in the runtime with minimum scopes (L5§6.3); record references only.
**§2.4** Register the project in REGISTRY; start a Project Orchestrator with the profile.
**§2.5** First batch under every rule set: 100% A1 and A2 (L4§4.1).

## §3 New domain
**§3.1** Working chat: map the business pipeline end to end — stages, external systems, risks, facts needed.
**§3.2** Deep Research: platform policies, API and automation options, legal constraints → FACTS.
**§3.3** Draft DC-<DOMAIN> (≤ 10 KB), 1–3 domain laws, 6–12 rule sets and a profile template, mirroring the existing domain packs.
**§3.4** Consistency audit (RS-CORE-06) with A1 and A2; Principal ratifies; pilot one project with ≤ 10 tasks before scaling.

## §4 Acceptance criteria
**§4.1** Profile complete; facts verified for R2/R3 use; credentials scoped; lint clean; pilot plan set.
