# AI Agents System — Governance Kit v1.0.0 (proposed)

A governed network of AI chats and agents for running several digital-business projects at once — **photostock portfolios (PS)**, **WordPress sites (WP)**, **Shopify stores (SH)** — built on the constitution → laws → task rule sets framework, with typed chat roles, two audit tiers, a strict stop-and-ask rule, arbitration and periodic recompilation.

Every document is **v1.0.0, status `proposed`**. Nothing binds until you ratify it (DR-0001 in `registers/DECISIONS.md`).

---

## 1. Architecture

```
                               PRINCIPAL (you)
          ratifies governance · answers escalated questions · approves R3 · reads digests
                                      │
                           ROOT ORCHESTRATOR ───── Arbitration chats
              governance owner, registers,         Recompilation + consistency audits
              cross-project priorities             Deep Research (facts)
          ┌───────────────────────┼───────────────────────┐
  PROJECT ORCH  PS-MAIN    PROJECT ORCH  WP-ALPHA    PROJECT ORCH  SH-HOME     (+ optional Stream orchestrators)
          │                       │                       │
   Execution · Deep Research · Working chats  ──►  A1 audit (Claude Fable) ──► A2 audit (Gemini / OpenAI)
          │
   Action Manifest ──► approval gate (Orchestrator | Principal) ──► OPERATOR agent ──► agencies / WordPress / Shopify
```

**Governance stack — what a chat loads at check-in**

| Layer | Files | Your original framework |
|---|---|---|
| **K** — System Constitution (kernel) | 1 file, ~10 KB | constitution (shared part) |
| **DC** — Domain Constitution | 1 per domain, ~5 KB | constitution (domain part) → K + DC ≈ 15 KB, growth room to 25 KB |
| **L1–L7** core laws + **DL** domain laws | 7 + 2 per domain | "5–10 laws" → 9 per domain |
| **P** — chat-type protocols | 6 | chat types + check-in |
| **RS** — task rule sets | 10 core + 10 per domain | "20–30 rule sets" → 20 per domain |
| Registers | REGISTRY · DECISIONS · AMENDMENTS_PENDING · FACTS | live data, not law |
| Profiles | one per site / shop / portfolio | facts and parameters, not law |

Precedence: K > DC > L > DL > P/RS > brief (K§4).

---

## 2. What I kept, changed and added — and why

**Kept intact:** constitution-first; laws; rule sets per task type; orchestrator / execution / deep research / working / arbitration chats; mandatory check-in; two audit levels; *"if anything is unclear, do not proceed until every question is answered"*; the four impact levels of an answer (subject / instruction / law / constitution); arbitration; periodic recompilation with consistency checks and review of past work.

**Changes and additions:**

1. **Two-tier constitution + Project Profiles.** You will run unrelated businesses in parallel. One monolithic constitution either grows past 25 KB or gets copied per project and drifts. The **Kernel** holds what is universal; each **domain** adds a short Domain Constitution; each **site/shop/portfolio** gets a Profile holding facts and parameters only (it cannot change rules). A chat still loads one coherent "constitution" of ≈ 15–25 KB.
2. **A sixth chat type: Operator (agent).** Your use cases act on the outside world (uploads, publishing, price changes). I separated *deciding* from *doing*: execution chats write an **Action Manifest**; only an Operator with scoped credentials executes it — preflight → backup → dry-run → canary → verify → log. This is where chats safely become agents, and it keeps secrets out of every other chat (L5, P-OPS).
3. **Typed packets.** All chats talk in the same formats (BRIEF, RECEIPT, QBATCH, OUTPUT, AUDIT, MANIFEST, RUNLOG…). Today you relay them by copy-paste; later a runtime relays them — with no rule changes (L3§2).
4. **Addressable clauses, semantic versions, governance stamps.** Every clause has an ID (`L4§2.1`); every brief and artifact records the exact versions it was made under. When a rule changes MAJOR, the retroactive review touches only work stamped with the old version — not "everything" (K§5, RS-CORE-07).
5. **Question protocol v2 — same strictness, far less of your time.** The rule is unchanged. Added: all questions come in **one batch**, each with options, a **recommended answer** and a predicted impact level; they go to the **orchestrator first**, which may answer *only* by citing governance or a past decision; only genuinely new decisions reach you, merged into a one-screen digest. You answer `Q1 B; Q2 A` (L2).
6. **Decision Records as case law.** Every answer becomes a DR with its level. Instruction/law/constitution-level DRs bind immediately through AMENDMENTS_PENDING (loaded at every check-in) and are compiled into the texts on triggers — ≥ 10 pending, any constitution-level change, or monthly. You don't recompile after every answer, and nothing is lost in between (L1§4, L2§5).
7. **Risk-tiered audits (R0–R3).** Not every task needs an external audit (cost); every R3 does. Batches are sampled (first batch 100%, then max(20, 10%), auto-escalation on bad samples). Auditors never see the executor's transcript, and A2 sees A1's report only afterwards — so A1's misses become measurable (L4).
8. **Facts Register with expiry.** Agency AI policies, Shopify API limits, search-engine spam policies and consumer law change. They live as **dated facts with TTL**, never hard-coded into laws; an expired fact cannot support R2/R3 work; Deep Research refreshes it (L6§5). I deliberately did **not** write any platform policy into the rules from memory — the research backlog in `registers/FACTS.md` lists what to verify first.
9. **Assumption Lane for Working chats only.** Exploration is the one place where proceeding on labelled assumptions is allowed — because nothing a working chat produces is ever a deliverable (P-WORK§3).
10. **Orchestrator succession.** Long orchestrator chats degrade. After ~30 tasks / 14 days, or at the first sign of drift, the orchestrator writes a State Snapshot and a fresh one takes over (P-ORCH§6).
11. **Management by exception + hotspots.** You govern through digests and metrics. A rule set with < 70% first-pass audit rate, or a clause cited in ≥ 3 major findings, automatically triggers a rule review — fix rules, not outputs (L4§10).
12. **Tooling.** `tools/kit.py` lints the entire governance set (IDs, cross-references down to the clause, size budgets), builds load-sets with their stamp, builds A2 packets, and checksums manifests.

**Where I push back on the original:** keep "don't proceed until every question is answered" as law — but *you* personally answering every question won't scale to 1,000+ chats. Routing questions through the orchestrator (cite-or-escalate) is what makes the strict rule sustainable. Also, using a stronger model (Fable) to audit the primary (Opus) is right; I made "auditor at least as capable as executor" a rule (L4§3.2).

---

## 3. File map

```
README.md                         ← you are here
CLAUDE.md, .claude/agents/        automated mode: Claude Code main session = orchestrator; executor,
                                  auditor-a1, researcher, arbiter, operator subagents
governance/
  core/K.md, L1.md … L7.md        kernel + core laws
  protocols/P-ORCH … P-OPS.md     six chat-type protocols (receipts & packet formats inside)
  rulesets/core/RS-CORE-01…10     briefs, submission, A1/A2 audit, amendments & recompilation,
                                  consistency audit, retroactive sweep, manifests, incidents, onboarding
  domains/PS|WP|SH/               DC-*, DL-*-1/2, rulesets/RS-*-01…10, PROFILE_TEMPLATE.md
  INDEX.md                        generated catalogue (orchestrators load this, not every rule set)
  CHANGELOG.md
registers/                        REGISTRY, DECISIONS, AMENDMENTS_PENDING, FACTS (+ research backlog)
projects/ROOT/profile.md          system-wide settings: storage, merge rules, delegations, defaults
projects/_example/briefs/         a ready Deep Research brief (agency policy baseline)
bootstrap/CHAT_STARTERS.md        paste-ready first messages for every chat type + project instructions
runtime/MANUAL_MODE.md            how to run it in Claude Projects / ChatGPT Projects
examples/                         generated load-sets (execution, research, orchestrator)
tools/kit.py                      lint · index · pack · checksum · facts · new-project · new-brief · prcheck
tools/setup_github.sh             one-time labels / settings / branch protection
.github/                          CI workflow, amendment PR template, issue forms, CODEOWNERS
```

---

## 4. Working in GitHub

The repository is the knowledge base (DR-0002). Large media go to Google Drive, one folder per project, referenced by path.

| You want to… | Do this |
|---|---|
| Change a rule | Branch `amend/AM-nnnn` → edit → bump `version:` → CHANGELOG entry → pull request (template guides you). **Merging = ratification.** |
| Answer escalated questions | Open issues labelled `decision-needed`; reply `Q-?1 B; Q-?2 A`; close. The orchestrator files the DR. |
| Handle a conflict / incident | Issue forms `Arbitration case` / `Incident`. |
| Start a project | `python3 tools/kit.py new-project --domain PS --code PS-MAIN --name "…"` → fill `projects/PS-MAIN/profile.md`. |
| Create a task | `python3 tools/kit.py new-brief --project PS-MAIN --ruleset RS-PS-01 --title "…"` → completes the BRIEF skeleton, stamp, criteria and REGISTRY row. |

**What CI checks** (`.github/workflows/governance-check.yml`, on every push and pull request):
1. `kit.py lint` — unique IDs, every `DOC§n.n` reference resolves, size budgets.
2. `INDEX.md` is regenerated and current.
3. On pull requests, `kit.py prcheck` — a governed file whose content changed must bump its `version:`, and CHANGELOG must be updated (L1§7). Status-only edits (ratification) are exempt.
4. A scan for committed secrets (L5§6).
5. Weekly (Monday) — `kit.py facts --strict` fails if any fact has expired, so GitHub e-mails you (L6§5).

On a free account the checks run and show red/green; with GitHub Pro, `tools/setup_github.sh` also makes a passing check mandatory before merging.

---

## 5. Start here — launch plan

**Phase 0 — Ratify (1–2 h).** Read K, L2, L4, L5 and one domain pack. Anything you disagree with → write it as an amendment (RS-CORE-05§4) or just tell the Root Orchestrator. When satisfied, close DR-0001 and set `status: ratified` in the files.

**Phase 1 — Pilot one project.** I recommend **photostock**: the shortest loop and an objective external quality signal (agency acceptance rate). Run `python3 tools/kit.py new-project --domain PS --code PS-MAIN` and fill in `projects/PS-MAIN/profile.md`.

**Phase 2 — Verify facts.** Run the example brief `projects/_example/briefs/PS-MAIN-T-0001…` in a Deep Research chat. No submission is allowed until agency facts are VERIFIED (DC-PS§3.3).

**Phase 3 — First 10 tasks end to end** (research → shot list → prompts → generation → curation → prep → metadata → manifest → upload canary), with 100% A1 + A2 on first batches. Measure first-pass rates. Run the first recompilation with what you learned.

**Phase 4 — Add WP and SH projects**; move the Operator to automation (MCP servers / API scripts with scoped credentials); add standing manifests for weekly stats and maintenance.

---

## 6. Using kit.py

```bash
python3 tools/kit.py lint                       # must be 0 errors before any ratification
python3 tools/kit.py index                      # refresh governance/INDEX.md
python3 tools/kit.py pack --type execution --ruleset RS-WP-05 \
        --profile projects/WP-ALPHA/profile.md --brief <brief.md> -o pack.md
python3 tools/kit.py pack --type execution --ruleset RS-CORE-03 --also RS-WP-05 \
        --brief <brief.md> --output <output.md> -o audit_a1.md      # A1 audit load-set
python3 tools/kit.py pack --type audit-a2 --ruleset RS-WP-05 \
        --brief <brief.md> --output <output.md> -o a2_packet.md     # paste into Gemini / ChatGPT
python3 tools/kit.py checksum projects/WP-ALPHA/manifests/WP-ALPHA-M-0003.md
python3 tools/kit.py facts                      # expired / expiring facts
python3 tools/kit.py new-project --domain WP --code WP-ALPHA --name "Hiking blog"
python3 tools/kit.py new-brief --project WP-ALPHA --ruleset RS-WP-05 --title "Best hiking boots guide"
python3 tools/kit.py prcheck --base origin/main  # what CI runs on pull requests
```

`pack` types: `orchestrator`, `execution`, `research`, `working`, `arbitration`, `operator`, `audit-a2`. Ratified rows in AMENDMENTS_PENDING are injected into every load-set automatically.
