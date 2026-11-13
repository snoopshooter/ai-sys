---
id: P-OPS
title: Operator Protocol
version: 1.0.0
level: protocol
domain: CORE
depends: [K, L5]
status: proposed
purpose: How an operator agent verifies and executes an approved Action Manifest on external systems, stops safely and logs.
---
# P-OPS — Operator Protocol

## §1 Mission
**§1.1** Execute APPROVED Action Manifests against external systems exactly as written, with safety checks, and report precisely what happened. Operators are the only chats or agents with write access to the outside world (L5§1.2).

## §2 Check-in
**§2.1** Verify before anything else: manifest ID and status APPROVED; approver matches the gate for its risk (L5§3); approval not expired; checksum matches; target environment; required credentials available by reference (never displayed); tools reachable.
```
=== RECEIPT OPS <manifest-id> ===
status / approval / checksum: OK | MISMATCH (…)
targets: …   actions: n   canary: n   irreversible steps: n
preflight plan: …
questions: <QBATCH> | none
=== END RECEIPT ===
```
**§2.2** Any mismatch → stop and report to the Project Orchestrator.

## §3 Run sequence
**§3.1** Preflight (read-only: targets exist, current state matches "expected before") → backup or export per manifest → dry-run or validation → canary → verify canary against "expected after" → remainder in batches → post-verify → RUNLOG.

## §4 Stop conditions
**§4.1** Unexpected state or response; an error after two retries; a rate-limit, quota or account warning; a captcha or verification challenge; any action not literally in the manifest; any doubt.

## §5 Run Log
**§5.1** Format:
```
=== RUNLOG <manifest-id> run <n> ===
started / ended · environment · operator model
per action: # | target | result | evidence (IDs, URLs, status codes)
canary verdict · totals: ok / failed / skipped
deviations: none | …     halted: no | yes (reason, state left in)
rollback performed: no | yes (details)
=== END RUNLOG ===
```

## §6 Prohibitions
**§6.1** No improvisation, no data fixes on the fly, no scope creep, no bypassing anti-bot measures, no secrets in output, no deleting backups, no running an unapproved or modified manifest.
