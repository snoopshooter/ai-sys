---
id: REG-REGISTRY
title: Registry — tasks, artifacts, manifests
level: register
status: live
purpose: Index of all work; source for sweeps (RS-CORE-07) and metrics (L4§10). Root Orchestrator maintains it.
---
# REGISTRY

> Canonical copy: this GitHub repository (named in projects/ROOT/profile.md, L3§7.3). Large media live in Google Drive and are referenced by path.
> Paste only relevant rows into chats (L7§3.2).

## Projects
| Code | Domain | Name | Profile | Project Orchestrator | Status |
|---|---|---|---|---|---|
| PS-MAIN | PS | Main stock portfolio | /projects/PS-MAIN/profile.md | — | planned |

## Tasks
| Task ID | Title | Rule set@v | Risk | Status | Model | Audit plan | Stamp | Brief | Output | Audits | Accepted (date) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PS-MAIN-T-0001 | Agency landscape and AI-content policies | P-RES@1.0.0 | R1 | ACCEPTED | Claude Opus (researcher) | self-check + A1 (+OpenAI cross-check of P1 facts) | K@1.0.0 DC-PS@1.0.0 L6@1.0.0 P-RES@1.0.0 | projects/PS-MAIN/briefs/PS-MAIN-T-0001__agency-landscape-and-policies__r1.md | projects/PS-MAIN/research/PS-MAIN-A-0001__agency-landscape-research__r2.md | …T-0001__A1-audit__r1.md (FAIL); …__r2.md (PASS-WITH-MINORS); …T-0001__A2-audit__r2.md (FAIL → T-0006, DR-0023) | 2026-11-14 |
| PS-MAIN-T-0002 | ChatGPT image licence, specs and provenance | P-RES@1.0.0 | R1 | ACCEPTED | Claude Opus (researcher) | self-check + A1 (+OpenAI cross-check of P1 facts) | K@1.0.0 DC-PS@1.0.0 L6@1.0.0 P-RES@1.0.0 | projects/PS-MAIN/briefs/PS-MAIN-T-0002__chatgpt-image-licence-and-specs__r1.md | projects/PS-MAIN/research/PS-MAIN-A-0002__chatgpt-image-terms-research__r2.md | …T-0002__A1-audit__r1.md (FAIL); …__r2.md (PASS-WITH-MINORS) | 2026-11-14 |
| PS-MAIN-T-0003 | Eligibility, payouts and tax forms for a Ukraine-resident contributor | P-RES@1.0.0 | R1 | ACCEPTED | Claude Opus (researcher) | self-check + A1 (+OpenAI cross-check) | K@1.0.0 DC-PS@1.0.0 L6@1.0.0 P-RES@1.0.0 | projects/PS-MAIN/briefs/PS-MAIN-T-0003__eligibility-payouts-ukraine__r1.md | — | — | — |
| PS-MAIN-T-0004 | Automated generation: image API options, terms, price, specs | P-RES@1.0.0 | R1 | ACCEPTED | Claude Opus (researcher) | self-check + A1 (+OpenAI cross-check) | K@1.0.0 DC-PS@1.0.0 L6@1.0.0 P-RES@1.0.0 | projects/PS-MAIN/briefs/PS-MAIN-T-0004__automated-generation-api-options__r1.md | projects/PS-MAIN/research/PS-MAIN-A-0003__generation-api-options-research__r2.md | …T-0004__A1-audit__r1.md (FAIL); …__r2.md (PASS-WITH-MINORS); …T-0004__A2-audit__r2.md (FAIL → T-0007, DR-0032) | 2026-11-14 |
| PS-MAIN-T-0005 | Pilot niche research: top concept clusters | RS-PS-01@1.0.0 | R1 | CLOSED — re-briefed as T-0009 (A2 FAIL, cycle 2, DR-0037) | Claude Opus (researcher) | self-check + A1 + A2 | K@1.0.0 DC-PS@1.0.0 P-RES@1.0.0 L6@1.0.0 DL-PS-1@1.0.0 RS-PS-01@1.0.0 | projects/PS-MAIN/briefs/PS-MAIN-T-0005__pilot-niche-research-top-concept-clusters__r1.md | projects/PS-MAIN/research/PS-MAIN-A-0004__pilot-niche-research__r1.md | projects/PS-MAIN/audits/PS-MAIN-T-0005__A1-audit__r1.md (FAIL) | — |
| PS-MAIN-T-0006 | Agency fact corrections after OpenAI cross-check (Adobe, Dreamstime, Vecteezy) | P-RES@1.0.0 | R1 | ACCEPTED | Claude Opus (researcher) | self-check + A1 (+OpenAI cross-check of corrected facts) | K@1.0.0 DC-PS@1.0.0 L2@1.0.0 L3@1.0.0 L6@1.0.0 P-RES@1.0.0 | projects/PS-MAIN/briefs/PS-MAIN-T-0006__agency-fact-corrections-after-a2__r1.md | — | — | — |
| PS-MAIN-T-0007 | API fact corrections after OpenAI cross-check (Google pricing/auth, Stability licence, OpenAI terms date) | P-RES@1.0.0 | R1 | ACCEPTED | Claude Opus (general-purpose, browser raw reads) | self-check + A1 (+OpenAI cross-check of corrected facts) | K@1.0.0 DC-PS@1.0.0 L2@1.0.0 L3@1.0.0 L6@1.0.0 P-RES@1.0.0 | projects/PS-MAIN/briefs/PS-MAIN-T-0007__api-fact-corrections-after-a2__r1.md | — | — | — |
| PS-MAIN-T-0008 | Adobe Stock eligibility evidence for Ukraine; 123RF agreement terms (after OpenAI cross-check) | P-RES@1.0.0 | R1 | ACCEPTED | Claude Opus (general-purpose, browser raw reads) | self-check + A1 (+OpenAI cross-check) | K@1.0.0 DC-PS@1.0.0 L2@1.0.0 L3@1.0.0 L6@1.0.0 P-RES@1.0.0 | projects/PS-MAIN/briefs/PS-MAIN-T-0008__adobe-eligibility-123rf-terms__r1.md | — | — | — |
| PS-MAIN-T-0009 | Pilot niche research r3: theme-wide competition queries, consolidated ranking (re-brief of T-0005) | RS-PS-01@1.0.0 | R1 | CLOSED (A1 r4 PASS-WITH-MINORS; A2 PASS-WITH-MINORS, DR-0049) | Claude Opus (general-purpose) + browser data job | self-check + A1 + A2 | K@1.0.0 DC-PS@1.0.0 DL-PS-1@1.0.0 L2@1.0.0 L3@1.0.0 L6@1.0.0 P-RES@1.0.0 RS-PS-01@1.0.0 | projects/PS-MAIN/briefs/PS-MAIN-T-0009__niche-research-r3-theme-wide-queries__r1.md | — | — | — |
| PS-MAIN-T-0010 | Open questions for agency/API choice: PayPal/Skrill/Payoneer Ukraine, Vecteezy agreement, card acceptance BFL/Stability, OpenAI Ukraine exceptions | P-RES@1.0.0 | R1 | ON HOLD at r2 (Principal, DR-0051) | OpenAI Codex (DR-0043) | self-check + A1 by Claude (= cross-provider check) | K@1.0.0 DC-PS@1.0.0 L2@1.0.0 L3@1.0.0 L6@1.0.0 P-RES@1.0.0 | projects/PS-MAIN/briefs/PS-MAIN-T-0010__open-questions-payout-api-access__r1.md | — | — | — |
| PS-MAIN-T-0011 | Shot lists for the six pilot themes | RS-PS-02@1.0.0 | R1 | CLOSED — A2 FAIL (2nd FAIL), re-briefed as T-0013 (DR-0065) | executor (Claude Opus) | self-check + A1 + A2 (first under RS-PS-02) | K@1.0.0 DC-PS@1.0.0 L3@1.0.0 L4@1.0.0 L6@1.0.0 DL-PS-1@1.0.0 P-EXEC@1.0.0 RS-CORE-02@1.0.0 RS-PS-02@1.0.0 | projects/PS-MAIN/briefs/PS-MAIN-T-0011__shot-lists-for-the-six-pilot-themes__r1.md | — | — | — |
| PS-MAIN-T-0012 | Gemini generation runner on GitHub Actions | RS-PS-04@1.0.0 | R1 | ACCEPTED (A1 r2 PASS-WITH-MINORS, DR-0071) | executor (Claude Opus) | self-check + A1 (code review) | K@1.0.0 DC-PS@1.0.0 L3@1.0.0 L4@1.0.0 L5@1.0.0 L6@1.0.0 DL-PS-1@1.0.0 P-EXEC@1.0.0 RS-CORE-02@1.0.0 RS-PS-04@1.0.0 | projects/PS-MAIN/briefs/PS-MAIN-T-0012__gemini-generation-runner-on-github-actions__r1.md | — | — | — |
| ROOT-T-0001 | Recompilation of AM-0001 to AM-0011 | RS-CORE-05@1.0.0 | R3 | READY — PR #17 awaits Principal merge (DR-0073) | — | self-check + A1 + A2 + Principal approval | K@1.0.0 L1@1.0.0 L2@1.0.0 L3@1.0.0 L4@1.0.0 L6@1.0.0 P-EXEC@1.0.0 RS-CORE-02@1.0.0 RS-CORE-05@1.0.0 | projects/ROOT/briefs/ROOT-T-0001__recompilation-of-am-0001-to-am-0011__r1.md | — | — | — |
| PS-MAIN-T-0013 | Shot lists r3 - fix SUR-S10 and audit minors | RS-PS-02@1.0.0 | R1 | ACCEPTED (A1 PASS-WITH-MINORS, A2 PASS; DR-0069) | executor (Claude Sonnet) | self-check + A1 | K@1.0.0 DC-PS@1.0.0 L3@1.0.0 L4@1.0.0 L6@1.0.0 DL-PS-1@1.0.0 P-EXEC@1.0.0 RS-CORE-02@1.0.0 RS-PS-02@1.0.0 | projects/PS-MAIN/briefs/PS-MAIN-T-0013__shot-lists-r3-fix-sur-s10-and-audit-minors__r1.md | — | — | — |
| PS-MAIN-T-0014 | Gemini prompt batches for the pilot shot lists | RS-PS-03@1.0.0 | R1 | REVISION (A2 FAIL cycle 1, DR-0072) | executor (Claude Opus) | self-check + A1 | K@1.0.0 DC-PS@1.0.0 L3@1.0.0 L4@1.0.0 L6@1.0.0 DL-PS-1@1.0.0 P-EXEC@1.0.0 RS-CORE-02@1.0.0 RS-PS-03@1.0.0 | projects/PS-MAIN/briefs/PS-MAIN-T-0014__gemini-prompt-batches-for-the-pilot-shot-lists__r1.md | — | — | — |
| ROOT-T-0002 | Recompilation OUTPUT completion | RS-CORE-05@1.0.0 | R3 | ACCEPTED (A2 PASS-WITH-MINORS); PR #17 awaits Principal merge | executor (Claude Sonnet) | self-check + A1 + A2 + Principal approval | K@1.0.0 L1@1.0.0 L2@1.0.0 L3@1.0.0 L4@1.0.0 L6@1.0.0 P-EXEC@1.0.0 RS-CORE-02@1.0.0 RS-CORE-05@1.0.0 | projects/ROOT/briefs/ROOT-T-0002__recompilation-output-completion__r1.md | — | — | — |

## Artifacts
| Artifact ID | Title | Task | Rev | Status | Stamp | Location | Published to | Checked against |
|---|---|---|---|---|---|---|---|---|
| PS-MAIN-A-0001 | Agency landscape and AI-content policies (research) | PS-MAIN-T-0001 | r2 | ACCEPTED (A1); A2 FAIL — 19 of 30 fact keys VERIFIED, rest → T-0006 | K@1.0.0 DC-PS@1.0.0 L6@1.0.0 P-RES@1.0.0 | projects/PS-MAIN/research/PS-MAIN-A-0001__agency-landscape-research__r2.md | — | — |
| PS-MAIN-A-0002 | ChatGPT image terms, specs, provenance (research) | PS-MAIN-T-0002 | r2 | ACCEPTED (facts UNVERIFIED) | K@1.0.0 DC-PS@1.0.0 L6@1.0.0 P-RES@1.0.0 | projects/PS-MAIN/research/PS-MAIN-A-0002__chatgpt-image-terms-research__r2.md | — | — |
| PS-MAIN-A-0003 | Image-generation API options (research) | PS-MAIN-T-0004 | r2 | ACCEPTED (A1); A2 FAIL — 13 of 16 API keys VERIFIED, rest → T-0007 | K@1.0.0 DC-PS@1.0.0 L6@1.0.0 P-RES@1.0.0 | projects/PS-MAIN/research/PS-MAIN-A-0003__generation-api-options-research__r2.md | — | — |
| PS-MAIN-A-0004 | Pilot niche research (RS-PS-01) | PS-MAIN-T-0005 | r2 | A1 r2 PASS-WITH-MINORS; A2 FAIL → T-0009 (DR-0037) | K@1.0.0 DC-PS@1.0.0 L6@1.0.0 DL-PS-1@1.0.0 P-RES@1.0.0 RS-PS-01@1.0.0 | projects/PS-MAIN/research/PS-MAIN-A-0004__pilot-niche-research__r1.md | — | — |
| PS-MAIN-A-0005 | Agency fact corrections after A2 (research) | PS-MAIN-T-0006 | r2 | ACCEPTED (A1 r2 PASS-WITH-MINORS; r1 + r2 change packet); A2 PASS — all corrected keys VERIFIED (DR-0035); T6-25 → F-0075 | K@1.0.0 DC-PS@1.0.0 L2@1.0.0 L3@1.0.0 L6@1.0.0 P-RES@1.0.0 | projects/PS-MAIN/research/PS-MAIN-A-0005__agency-fact-corrections__r1.md | — | — |
| PS-MAIN-A-0006 | Ukraine eligibility, payouts, tax; API availability (research) | PS-MAIN-T-0003 | r2 | ACCEPTED (A1); A2 FAIL — 17 of 21 keys VERIFIED, rest → T-0008 (DR-0034) | K@1.0.0 DC-PS@1.0.0 L2@1.0.0 L3@1.0.0 L6@1.0.0 P-RES@1.0.0 | projects/PS-MAIN/research/PS-MAIN-A-0006__ukraine-eligibility-payouts-tax__r2.md | — | — |
| PS-MAIN-A-0007 | API fact corrections (change packet against A-0003 r2) | PS-MAIN-T-0007 | r2 | ACCEPTED; A2 (DR-0044): F-0043, F-0044 VERIFIED; F-0050 UNVERIFIED (unreachable) | K@1.0.0 DC-PS@1.0.0 L2@1.0.0 L3@1.0.0 L6@1.0.0 P-RES@1.0.0 | projects/PS-MAIN/research/PS-MAIN-A-0007__api-fact-corrections__r2.md | — | — |
| PS-MAIN-A-0008 | Adobe eligibility evidence; 123RF terms (change packet against A-0006 r2) | PS-MAIN-T-0008 | r2 | ACCEPTED (A1 r2 PASS-WITH-MINORS); A2 PASS — F-0054, F-0076, F-0077 VERIFIED; 123RF agreement-only rows UNREACHABLE (DR-0047) | K@1.0.0 DC-PS@1.0.0 L2@1.0.0 L3@1.0.0 L6@1.0.0 P-RES@1.0.0 | projects/PS-MAIN/research/PS-MAIN-A-0008__adobe-eligibility-123rf-terms__r2.md | — | — |
| PS-MAIN-A-0009 | Pilot niche research r4 (consolidated, theme-wide queries) | PS-MAIN-T-0009 | r4 | ACCEPTED; A2 PASS-WITH-MINORS; facts F-0078..F-0103 (DR-0049) | K@1.0.0 DC-PS@1.0.0 DL-PS-1@1.0.0 L2@1.0.0 L3@1.0.0 L6@1.0.0 P-RES@1.0.0 RS-PS-01@1.0.0 | projects/PS-MAIN/research/PS-MAIN-A-0009__pilot-niche-research__r3.md | — | — |
| PS-MAIN-A-0010 | Open questions: PayPal/Skrill/Payoneer Ukraine, Vecteezy agreement, BFL/Stability cards, OpenAI exceptions (research, Codex) | PS-MAIN-T-0010 | r2 | ON HOLD — not audited (DR-0051) | K@1.0.0 DC-PS@1.0.0 L2@1.0.0 L3@1.0.0 L6@1.0.0 P-RES@1.0.0 | projects/PS-MAIN/research/PS-MAIN-A-0010__open-questions-payout-api-access__r1.md |
| PS-MAIN-A-0011 | Pilot shot lists, six themes (120 shots, 245 planned images) | PS-MAIN-T-0011, T-0013 | r3 | ACCEPTED (DR-0069) | K@1.0.0 DC-PS@1.0.0 DL-PS-1@1.0.0 L3@1.0.0 L6@1.0.0 P-EXEC@1.0.0 RS-PS-02@1.0.0 | projects/PS-MAIN/outputs/PS-MAIN-A-0011__pilot-shot-lists__r1.md |

## Manifests
| Manifest ID | Project | Risk | Gate | Status | Approved by / at | Checksum | Run logs |
|---|---|---|---|---|---|---|---|

## Metrics (per rule set, rolling last 10 tasks)
| Rule set | Tasks | First-pass PASS % | Avg revisions | Questions / task | Audit misses | Cost / accepted | Hotspot? |
|---|---|---|---|---|---|---|---|
| P-RES (research) | 7 (T-0001–T-0004, T-0006, T-0007; T-0003); 5 accepted | 0 % (0 of 5 audited) | 1 | ~4 | 3 (T-0001 DR-0023; T-0004 DR-0032; T-0003 DR-0034) → AM-0010 | — | YES (L4§10.2): P-RES§3.2/§3.3 cited in ≥3 Majors (T-0001 A2 FND-A2-001/003; T-0003 FND-1/3; T-0006 FND-2); common cause: summarising fetch tool, no raw page read for producer or A1 → rule-set review task (RS-CORE-05) to brief after current tasks |
| RS-PS-01 | 2 (T-0005, T-0009) | 0 % (0 of 1) | — | 8 | 1 (T-0005 A2 FND-1, DR-0037) | — | not yet: 1 of 10 tasks; AM-0007 ratified |
