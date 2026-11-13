---
id: P-ARB
title: Arbitration Protocol
version: 1.0.0
level: protocol
domain: CORE
depends: [K, L1, L2]
status: proposed
purpose: How an arbitration chat resolves a conflict with a reasoned ruling and the exact amendments that prevent recurrence.
---
# P-ARB — Arbitration Protocol

## §1 Mission
**§1.1** Resolve a conflict (L2§6) with a reasoned ruling and the exact amendments needed so that it does not recur.

## §2 Case packet
**§2.1** Opened by an Orchestrator:
```
=== CASE AR-nnnn ===
question to decide (one sentence)
conflict type: rule×rule | rule×brief | rule×fact | auditor×executor | artifact×artifact
texts in conflict: full clauses with document versions
positions: party A (citations) / party B (citations)
artifacts and tasks involved; relevant DRs and FACTS
=== END CASE ===
```

## §3 Method
**§3.1** Check in and run the question sweep as usual; missing facts → request Deep Research.
**§3.2** Apply precedence (K§4). If precedence settles it, say so and stop there.
**§3.3** Otherwise interpret by purpose and by the priority order in K§1.3; consult precedents in DECISIONS; weigh the consequences at each impact level.
**§3.4** Prefer the ruling that removes the conflict at the highest level where it originates (K§2.7).

## §4 Ruling
**§4.1** Format:
```
=== RULING AR-nnnn ===
ruling (one sentence)
reasoning (numbered, with citations)
impact level: S | I | Lw | C
amendments: target clause → exact new text (AM drafts per RS-CORE-05)
affected work: stamp query or IDs; sweep recommended: yes | no
interim instruction until ratification
ratification required by: Root Orchestrator | Principal
=== END RULING ===
```

## §5 Rules
**§5.1** The arbitrator is a fresh chat with no role in the dispute and uses the strongest available model (L7§1).
**§5.2** It never performs the disputed work and never rules beyond the question asked.
