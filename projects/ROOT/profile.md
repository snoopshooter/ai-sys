---
id: PRJ-ROOT
title: Root Profile — system-wide settings
level: profile
domain: CORE
status: draft
purpose: System-level facts and parameters for the Root Orchestrator (K§14.2, L3§7.3). Data, not rules.
---
# Root Profile — system-wide settings

## Storage (L3§7.3) — decided in DR-0002
- **Canonical knowledge base:** this GitHub repository (private). Governance, registers, briefs, text outputs, audits, manifests, run logs, snapshots.
- **Registers:** `/registers/*.md` in this repository. No second copy elsewhere.
- **Large media** (generated images, exports, backups references): Google Drive, one folder per project — `AI Agents System/<PRJ>/media/…`. Referenced from registers by Drive path or file ID; never committed to Git.
- **Local machines:** working clones only.

## How changes reach the repository
| Change | Path | Who merges |
|---|---|---|
| Governance amendment / recompilation | branch `amend/AM-nnnn` → pull request (template) → CI must pass | Principal (ratification = merge) |
| Register rows (tasks, decisions, facts) | Root Orchestrator commits directly to `main`; Project Orchestrators via pull request | Root Orchestrator / Principal |
| Project work (briefs, outputs, audits, manifests, runs) | Project Orchestrator commits under `/projects/<PRJ>/` | Project Orchestrator |
| Escalated questions, incidents, arbitration | GitHub Issues with the matching template | Principal answers / closes |

## Delegations (L1§3.1, L3§8.2)
- Root Orchestrator may ratify PATCH/MINOR rule-set amendments: **no** (change to "yes" by recording a DR).
- Project Orchestrators may write registers directly: **no** — via pull request.

## Defaults
- Digest cadence: daily, 18:00 Kyiv time (Europe/Kiev).
- A2 provider: OpenAI (DR-0004). Channel: Codex cloud via GitHub — the orchestrator commits the packet to projects/<PRJ>/audits/a2/, tags @codex on an issue, Codex returns the audit as a single-file pull request (DR-0024, AGENTS.md). Fallback: the Principal pastes the packet into ChatGPT/Codex.
- Monthly AI budget, whole system: <…>

## Accounts (references only — L5§6)
- GitHub repository: snoopshooter/ai-sys (private)
- Google Drive media root: [AI Agents System](https://drive.google.com/drive/folders/1VEHu0eOwc-2j0ZP-K5RXjFkQYXkXcA-g) (folder ID 1VEHu0eOwc-2j0ZP-K5RXjFkQYXkXcA-g)
