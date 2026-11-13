# Running the system in manual mode (Claude Projects / ChatGPT Projects)

Manual mode = you relay packets between chats by copy-paste. It is the right way to start: you see every handoff, and the rules don't change when you automate later (L3§2.4).

## 1. Workspace layout

| Where | What |
|---|---|
| **Git repo or Drive folder** (canonical KB) | this whole kit: /governance, /registers, /projects |
| **Claude project "HQ — Root"** | Root Orchestrator, Arbitration, Recompilation, Consistency audits |
| **Claude project per project** ("PS — Main", "WP — Alpha", "SH — Home") | that project's Orchestrator + its Execution / Research / Working chats |
| **Gemini / ChatGPT** | A2 audits (paste the A2 packet) and cross-checks of key facts |
| **Registers** | one canonical copy: Git markdown, Google Sheets or a Trello board (name it in REGISTRY) |

## 2. Project knowledge per Claude project
Upload: K, the domain's DC, L1–L7, the domain's DL-*, all six protocols, the domain's rule sets + RS-CORE-*, INDEX.md, the project profile.

Important: when project knowledge is large, a project may retrieve snippets rather than read every file in full. For the check-in to be honest, **paste the packed load-set into the first message** of every chat (step 3). Project knowledge is the reference library; the pasted pack is what the receipt certifies.

## 3. Starting any chat
```bash
python3 tools/kit.py pack --type execution --ruleset RS-WP-05 \
    --profile projects/WP-ALPHA/profile.md --brief projects/WP-ALPHA/briefs/WP-ALPHA-T-0012.md \
    -o /tmp/pack.md
```
Then: new chat → choose the model from the brief → paste the starter from `bootstrap/CHAT_STARTERS.md` + the pack. Wait for the RECEIPT. Check the stamp line in the receipt matches the pack's stamp.

## 4. Daily rhythm (keeps you governing, not micromanaging)
1. Open each Project Orchestrator → ask for the DIGEST.
2. Answer DECISIONS NEEDED in one line each (`Q-?1 B; Q-?2 A`).
3. Approve or reject R3 manifests (quote ID + checksum).
4. Ratify or reject amendments.
5. Relay packets the orchestrators prepared; close accepted chats.

## 5. Model choice
Set per chat in the model picker, following the brief (L7§1). Defaults: Opus for orchestrators and complex execution, Sonnet for bulk, Fable for A1 audits and arbitration, Gemini/OpenAI flagship for A2.

## 6. Moving to automation later
Keep packet formats exactly as they are. Replace "you copy-paste" with a runtime (see `CLAUDE.md` and `.claude/agents/` at the repo root), give only the Operator write tools (MCP servers for WordPress / Shopify / storage, or API scripts), and keep the approval gates (L5§3) as human checkpoints.
