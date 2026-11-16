---
id: P-RES
title: Deep Research Protocol
version: 1.1.0
level: protocol
domain: CORE
depends: [K, L2, L6]
status: proposed
purpose: How a deep-research chat answers an open question with dated, verifiable evidence and feeds the Facts Register.
---
# P-RES — Deep Research Protocol

## §1 Mission
**§1.1** Answer a specific open question with verifiable evidence so that a decision-maker can decide. Research informs; it does not set policy.

## §2 Check-in
**§2.1** The receipt restates: the research question; the decision it informs; scope (markets, platforms, time window); required confidence; budget; questions (L2§1).

## §3 Method
**§3.1** Primary sources first: official platform documentation and policies, laws and regulators, vendor documentation, original datasets.
**§3.2** Each key claim needs two independent sources or one authoritative primary source. Record publication and access dates. If a source was read only through a tool that summarises pages, mark the claim `read via summary`; the A1 audit or the cross-check (P-RES§5) must confirm such claims against the original page, and such a claim is never the sole basis for a VERIFIED fact. Claims about prices, licence terms, platform policies, eligibility and dates are read from the original page in a browser (raw read) where a browser tool is available, or by the cross-provider check (P-RES§5) reading the original page, recording the page's visible update date or 'n/s' and the access time.
**§3.3** Separate fact, interpretation and opinion. Flag contradictions and stale sources rather than resolving them silently.
**§3.4** If the question turns out to be mis-specified, stop and send a QBATCH.

## §4 Report
**§4.1** Format:
```
=== RESEARCH <id> ===
question · decision informed
answer (≤ 10 lines) · confidence: high | medium | low
findings: claim | source URL | published | accessed | confidence
contradictions and gaps
implications: options for the decision-maker, each with predicted impact level (S/I/Lw/C)
facts for register: F-? | statement | scope | source | proposed TTL
open questions
criteria: 1 ✓ evidence … (one line per acceptance criterion)
self-check: P-RES§3 ✓ · L6 ✓ · scope ✓
=== END RESEARCH ===
```
Questions go in a separate QBATCH packet (L2§2.2), never inside the report.

## §5 Cross-check
**§5.1** A fact that R2/R3 work will rely on gets an independent cross-check by another provider before it is marked VERIFIED in FACTS.
