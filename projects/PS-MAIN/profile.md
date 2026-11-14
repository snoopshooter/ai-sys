---
id: PRJ-PS-MAIN
title: Project Profile — Main stock portfolio
level: profile
domain: PS
status: draft
purpose: Facts and parameters for PS-MAIN (K§14.2). Principal fills in; no rules here.
---
# Project Profile — Photostock — PS-MAIN

## Identity
- Project code: PS-MAIN
- Owner: Principal
- Project Orchestrator: main Claude Code session on snoopshooter/ai-sys
- Canonical KB: this repository, /projects/PS-MAIN/
- Media (Google Drive): [AI Agents System / PS-MAIN / media](https://drive.google.com/drive/folders/1ie4i7BRZqh6oDTW6cM6Yl7E-gWjb8hJt)
  - 01-generated — raw outputs from the generator, with provenance rows (RS-PS-04)
  - 02-curated — KEEP/FIX images after RS-PS-05
  - 03-final — post-processed, spec-compliant files (RS-PS-06)
  - 04-submitted — files included in an executed manifest (RS-PS-08)

## Goals (12 months)
- Accepted images / month: _to set after T-0001 research_
- Revenue / month: _to set after T-0001 research_
- Acceptance-rate target per agency: _to set after T-0001 research_

## Agencies
_Not chosen yet — Principal asked for research (DR-0003). Candidates and policy facts come from PS-MAIN-T-0001, eligibility and payouts for a Ukraine-resident contributor from PS-MAIN-T-0003; the Principal selects; then each selected agency's FACTS must be VERIFIED before any submission (DC-PS§3.3)._

Candidate set (DR-0019): 123RF, Adobe Stock, Dreamstime, Vecteezy. Magnific accepts AI content but is out of the pilot (DR-0018). No further screening until the facts expire.

| Agency | Account reference (secret://…) | Status | FACTS verified? |
|---|---|---|---|

## Niches
- Focus: any — chosen by demand data (RS-PS-01)
- Avoid: nothing beyond L6§9 and each agency's prohibited categories

## Generation tools
| Tool | Plan | Licence FACT ID | Mode | Notes |
|---|---|---|---|---|
| Image-generation API — provider TBD | paid API within USD 100/month (DR-0007) | PS-TOOL-LIC-<api> — UNVERIFIED (task PS-MAIN-T-0004) | **automated** (DR-0008): Operator runs generation under R1 manifests on GitHub Actions (DR-0021); API key + Drive service-account key as repository secrets; files land in media/01-generated | Principal chooses the provider from T-0004's comparison. Licence test: output-rights assignment suffices on DR-0017's three conditions, wording VERIFIED by A2 |
| ChatGPT image generation (OpenAI) | ChatGPT Plus | PS-TOOL-LIC-chatgpt — UNVERIFIED (task PS-MAIN-T-0002) | optional, manual prompt prototyping only | Not used for production batches |

## Parameters (DC-PS §4)
- Batch size: 20–50 images (pilot)
- R3 submission threshold: 50 files per agency per day
- Rejection alert threshold: 30% per batch / 20% rolling 30 days
- Max variants per concept: 3
- Canary policy: on (≤ 10 files per new batch type per agency) until 3 clean batches
- Metadata languages: English

## Budget
- AI tools: USD 100 / month on top of existing subscriptions (ChatGPT Plus, Claude) — DR-0007. Ceiling for paid API automation and other tools.

## Model overrides (L7 §1)
- A2 external auditor: OpenAI (Principal pastes A2 packets into ChatGPT) — DR-0004

## Principal preferences
- Digest cadence: daily, 18:00 Kyiv time
- Country of tax residence: Ukraine — DR-0006 (drives agency eligibility, payout methods and tax forms; researched in PS-MAIN-T-0003)
