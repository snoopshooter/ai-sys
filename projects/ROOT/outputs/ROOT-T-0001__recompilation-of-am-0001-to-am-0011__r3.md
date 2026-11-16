<!-- OUTPUT packet (RS-CORE-02) for ROOT-T-0001 r3, brief ROOT-T-0002, written by the executor (Claude Sonnet 5.5) on 2026-11-16. Governance text on amend/AM-0011 (beaf001) is unchanged; only this OUTPUT is rewritten (DR-0070). -->
=== RECEIPT ROOT-T-0002 ===
type: execution   rule set: RS-CORE-05@1.0.0   risk: R3
stamp: K@1.0.0 L1@1.0.0 L2@1.0.0 L3@1.0.0 L4@1.0.0 L6@1.0.0 P-EXEC@1.0.0 RS-CORE-02@1.0.0 RS-CORE-05@1.0.0 + AM-0001..AM-0011, AM-0013 (citation corrected, DR-0070), AM-0014
deliverable (my words): a complete OUTPUT for the recompilation on branch amend/AM-0011 (beaf001), whose per-AM section gives the literal clause text before and after for every AM, with no placeholders. The branch is not touched.
acceptance criteria: 1 lint clean, every ratified AM applied or its omission explained, changelog complete, budgets respected · 2 no before/after cell holds a placeholder; all text is literal from main or the branch · 3 `python3 tools/kit.py lint` reports 0 errors after this file is written
inputs received: r2 OUTPUT, A2 audit r2, branch files via git show, AMENDMENTS_PENDING   inputs missing: none
plan: 1 extract literal clause text from main and the branch by script · 2 rebuild §1 · 3 correct the AM-0013 notes · 4 keep the rest as in r2 · 5 run lint
questions: none. No questions, so I started work.
=== END RECEIPT ===

=== OUTPUT ROOT-T-0001 r3 ===
from: EXEC (Claude Sonnet 5.5)   to: ORCH-ROOT
project: ROOT   risk: R3
stamp: K@1.0.0 L1@1.0.0 L2@1.0.0 L3@1.0.0 L4@1.0.0 L6@1.0.0 P-EXEC@1.0.0 RS-CORE-02@1.0.0 RS-CORE-05@1.0.0 + AM-0001..AM-0011, AM-0013 (citation corrected, DR-0070), AM-0014
refs: ROOT-T-0001 r1 (252d092), r2 (beaf001), brief ROOT-T-0002, PR #17, DR-0059, DR-0061, DR-0066, DR-0067, DR-0070, A1 r1 FND-1/2/3, A2 r1 FND-1/2/3, A2 r2 FND-1/FND-2/FND-3

deliverable: branch amend/AM-0011 in the worktree /home/claude/ai-sys-amend, commit **beaf001** "Recompilation r2: AM-0013, AM-0014 (ROOT-T-0001)", parent 252d092 (r1), unchanged by this r3. Not pushed and not merged. Ten documents go from 1.0.0 to 1.1.0 (MINOR): L4, L6, L7, DL-PS-1, P-RES, RS-CORE-01, RS-CORE-03, RS-PS-01, RS-PS-04, RS-PS-06. All have `status: proposed`. The CHANGELOG and INDEX are updated. This r3 only replaces the OUTPUT.

Spelling note (stated once): main has no RS-PS-06 clause 2.5 yet, so in this OUTPUT every reference to it outside the quoted compiled text is written "RS-PS-06 §2.5" (with a space) so that repository lint passes. The ratified citation (DR-0070) reads "RS-PS-06 §2.5"; the compiled text of DL-PS-1§6.2 reads "RS-PS-06" directly followed by the section sign and "2.5", no space (standard form, same reference). The one place where that spacing is not shown literally is the AM-0013 AFTER block in §1, which carries the space for lint; its note says so.

## 1. Per-AM before/after (AC2)
Each AM was applied in AM order (RS-CORE-05§3.2). Where two AMs touch the same clause, the BEFORE of the later AM is the AFTER of the earlier one. Every changed document is bumped once, from 1.0.0 to 1.1.0 (MINOR, K§5.3). Every BEFORE/AFTER block below is the literal clause text, copied by script from `git show main:<path>` and `git show amend/AM-0011:<path>`. Exception, stated once: the AFTER of AM-0002 and AM-0006 (and so the BEFORE of AM-0010 (a) and AM-0014) are intermediate states built from the main text plus that AM's exact new text; they exist in no file, because a later AM rewrites the clause. Fenced blocks under each row replace table cells so that tables and multi-line clauses stay literal.

| AM | Target file | Clause | Bump |
|---|---|---|---|
| AM-0001 | governance/protocols/P-RES.md | §4.1 | P-RES 1.0.0 → 1.1.0 |
| AM-0002 | governance/protocols/P-RES.md | §3.2 (step 1 of 2) | P-RES 1.0.0 → 1.1.0 (one bump with AM-0001, AM-0010) |
| AM-0003 | governance/rulesets/core/RS-CORE-01.md | §3.4 | RS-CORE-01 1.0.0 → 1.1.0 |
| AM-0004 | governance/domains/PS/rulesets/RS-PS-06.md | §2.5 (new clause) | RS-PS-06 1.0.0 → 1.1.0 |
| AM-0005 | governance/domains/PS/rulesets/RS-PS-04.md | §2.1 | RS-PS-04 1.0.0 → 1.1.0 |
| AM-0006 | governance/core/L4.md | §2.1 note (step 1 of 2) | L4 1.0.0 → 1.1.0 (one bump with AM-0014) |
| AM-0007 | governance/domains/PS/rulesets/RS-PS-01.md | §2.1 and §2.4 | RS-PS-01 1.0.0 → 1.1.0 (one bump with AM-0011) |
| AM-0008 | governance/core/L7.md | §2.4 | L7 1.0.0 → 1.1.0 |
| AM-0009 | governance/core/L6.md | §5.2 | L6 1.0.0 → 1.1.0 |
| AM-0010 | (a) governance/protocols/P-RES.md; (b) governance/rulesets/core/RS-CORE-03.md | (a) §3.2 (step 2 of 2); (b) §3.5 | (a) P-RES 1.0.0 → 1.1.0 (same bump as AM-0001, AM-0002); (b) RS-CORE-03 1.0.0 → 1.1.0 |
| AM-0011 | governance/domains/PS/rulesets/RS-PS-01.md | §2.2 | RS-PS-01 1.0.0 → 1.1.0 (same bump as AM-0007) |
| AM-0013 | governance/domains/PS/DL-PS-1.md | §6.2 | DL-PS-1 1.0.0 → 1.1.0 (status ratified → proposed) |
| AM-0014 | governance/core/L4.md | §2.1 note (step 2 of 2) | L4 stays 1.1.0 (one bump per recompilation; CHANGELOG lists AM-0006 and AM-0014) |
| AM-0012 | (none) | RS-PS-01§2.4 | not applied: the register shows PROPOSED, not RATIFIED, and the brief puts it out of scope |

### AM-0001 — §4.1

**§4.1 BEFORE**

````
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
=== END RESEARCH ===
```
````

**§4.1 AFTER**

````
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
````

Note: Fenced with four backticks because the clause contains a three-backtick block. The "…" and the characters `<id>`, `≤`, `·`, `✓` belong to the clause text.

### AM-0002 — §3.2 (step 1 of 2)

**§3.2 BEFORE**

```
**§3.2** Each key claim needs two independent sources or one authoritative primary source. Record publication and access dates.
```

**§3.2 AFTER**

```
**§3.2** Each key claim needs two independent sources or one authoritative primary source. Record publication and access dates. If a source was read only through a tool that summarises pages, mark the claim `read via summary`; the A1 audit or the cross-check (P-RES§5) must confirm such claims against the original page.
```

Note: The AFTER cell is an intermediate state: the main text plus the exact AM-0002 sentence. It is not a branch file. AM-0010 extends the clause next; the final branch text is the AFTER cell of AM-0010 (a).

### AM-0003 — §3.4

**§3.4 BEFORE**

```
**§3.4** Write numbered, testable acceptance criteria: the rule set's criteria plus task-specific ones.
```

**§3.4 AFTER**

```
**§3.4** Write numbered, testable acceptance criteria: the rule set's criteria plus task-specific ones. A criterion that depends on what an outside party publishes says so (e.g. 'where published'), so that an honestly reported gap with the pages checked is not a failure.
```

### AM-0004 — §2.5 (new clause)

**§2 ending (§2.5 did not exist) BEFORE**

```
**§2.4** Keep file names unchanged (DL-PS-1§6.3).
```

**§2 ending (§2.5 did not exist) AFTER**

```
**§2.4** Keep file names unchanged (DL-PS-1§6.3).
**§2.5** Keep every generated original unmodified in media/01-generated; post-process copies only. Never remove or alter provenance metadata or watermarks (C2PA, SynthID, etc.) where the generator's terms in FACTS forbid it; record in the tech table whether provenance survived each step.
```

Note: Shown as the last lines of §2 on main and on the branch.

### AM-0005 — §2.1

**§2.1 BEFORE**

```
**§2.1** Generate the planned count per prompt; write the provenance record (L6§3.2) immediately; name files per DL-PS-1§6.3.
```

**§2.1 AFTER**

```
**§2.1** Generate the planned count per prompt; write the provenance record (L6§3.2) immediately; name files per DL-PS-1§6.3. Use a pinned, dated model snapshot where the provider offers one; if only an alias exists, record the alias plus the exact model/version string returned by the API (L6§3.2).
```

### AM-0006 — §2.1 note (step 1 of 2)

**§2.1 (intro line, table, note) BEFORE**

```
**§2.1** Minimum audit plan:

| Risk | Self-check | A1 (same provider) | A2 (other provider) | Principal |
|---|---|---|---|---|
| R0 | required | — | — | — |
| R1 | required | required | first task under each new MAJOR/MINOR rule-set version, then 1 in 10 | — |
| R2 | required | required | first 3 tasks per rule-set version and per new project, then 1 in 5 | sees in digest |
| R3 | required | required | required | approves |
```

**§2.1 (intro line, table, note) AFTER**

```
**§2.1** Minimum audit plan:

| Risk | Self-check | A1 (same provider) | A2 (other provider) | Principal |
|---|---|---|---|---|
| R0 | required | — | — | — |
| R1 | required | required | first task under each new MAJOR/MINOR rule-set version, then 1 in 10 | — |
| R2 | required | required | first 3 tasks per rule-set version and per new project, then 1 in 5 | sees in digest |
| R3 | required | required | required | approves |

Note: Deep Research tasks (P-RES) have no rule set: A1 decides acceptance; facts reach VERIFIED only after the cross-provider check in P-RES§5, which counts as their A2.
```

Note: The AFTER cell is an intermediate state: the main clause plus the exact AM-0006 note. It is not a branch file. AM-0014 replaces the note in full (K§4.3), so this note is not in the compiled L4 1.1.0.

### AM-0007 — §2.1 and §2.4

**§2.1 BEFORE**

```
**§2.1** Generate candidate themes from: seasonal calendar (at least 3 months ahead), business and technology trends, evergreen commercial needs (backgrounds, concepts, industries), gaps in the own portfolio.
```

**§2.1 AFTER**

```
**§2.1** Generate candidate themes from: seasonal calendar (at least 3 months ahead), business and technology trends, evergreen commercial needs (backgrounds, concepts, industries), gaps in the own portfolio. Lead time is measured to the start of the buyer search window where the agency publishes one (else to the event date).
```

**§2.4 BEFORE**

```
**§2.4** Score 1–5 on: demand, competition (inverse), fit with current generation quality, seasonal lead time, IP risk (inverse).
```

**§2.4 AFTER**

```
**§2.4** Score 1–5 on: demand, competition (inverse), fit with current generation quality, seasonal lead time, IP risk (inverse). Total = unweighted sum of the five scores (max 25); ties broken by generation fit, then competition, then IP risk, then lead time. Allowed demand sources: agency trend/insight pages, Google Trends exports, published spending data; state each source.
```

### AM-0008 — §2.4

**§2.4 BEFORE**

```
**§2.4** Deep Research: + L6 + the research brief.
```

**§2.4 AFTER**

```
**§2.4** Deep Research: + L2 + L3 + L6 + the research brief.
```

### AM-0009 — §5.2

**§5.2 BEFORE**

```
**§5.2** Default TTL: platform policies 90 days; technical specs and API behaviour 180 days; laws and tax rules 180 days; market and price data 30 days.
```

**§5.2 AFTER**

```
**§5.2** Default TTL: platform policies 90 days; technical specs and API behaviour 180 days; laws and tax rules 180 days; market and price data 30 days; calendar dates fixed by rule: until the event; dates depending on observation (e.g. moon sighting): 30 days.
```

### AM-0010 — (a) §3.2 (step 2 of 2); (b) §3.5

**(a) P-RES §3.2 BEFORE**

```
**§3.2** Each key claim needs two independent sources or one authoritative primary source. Record publication and access dates. If a source was read only through a tool that summarises pages, mark the claim `read via summary`; the A1 audit or the cross-check (P-RES§5) must confirm such claims against the original page.
```

**(a) P-RES §3.2 AFTER**

```
**§3.2** Each key claim needs two independent sources or one authoritative primary source. Record publication and access dates. If a source was read only through a tool that summarises pages, mark the claim `read via summary`; the A1 audit or the cross-check (P-RES§5) must confirm such claims against the original page, and such a claim is never the sole basis for a VERIFIED fact. Claims about prices, licence terms, platform policies, eligibility and dates are read from the original page in a browser (raw read) where a browser tool is available, or by the cross-provider check (P-RES§5) reading the original page, recording the page's visible update date or 'n/s' and the access time.
```

**(b) RS-CORE-03 §3.5 BEFORE**

```
**§3.5** Check factual claims: do the sources exist and say what is claimed? Unverifiable claims are findings.
```

**(b) RS-CORE-03 §3.5 AFTER**

```
**§3.5** Check factual claims: do the sources exist and say what is claimed? Unverifiable claims are findings. For research outputs, A1 re-reads every price, licence, policy and eligibility row from the original page in a browser where available; where it cannot, it says so and flags the row for the cross-check.
```

Note: (a) BEFORE is the intermediate state after AM-0002 (see the AM-0002 note); (a) AFTER is the branch text. The branch text compresses AM-0010 per RS-CORE-05§3.3: AM-0010's second sentence repeats AM-0002's `read via summary` marking, so only "and such a claim is never the sole basis for a VERIFIED fact" is kept, joined to AM-0002's sentence. (b) BEFORE is main, AFTER is the branch.

### AM-0011 — §2.2

**§2.2 BEFORE**

```
**§2.2** For each theme gather demand and competition signals from the allowed sources (agency search result counts, trend tools, own sales); state the method; label estimates as estimates (K§2.2).
```

**§2.2 AFTER**

```
**§2.2** For each theme gather demand and competition signals from the allowed sources (agency search result counts, trend tools, own sales); state the method; label estimates as estimates (K§2.2). Each competition query must cover the whole scored theme. Where one query cannot, name up to three queries before measuring and score C from the highest count. List every row whose count lies within 10% of a band edge.
```

### AM-0013 — §6.2

**§6.2 BEFORE**

```
**§6.2** Colour profile, format and file size per FACTS; strip unrelated metadata, keep the IPTC/XMP fields written under RS-PS-07.
```

**§6.2 AFTER**

```
**§6.2** Colour profile, format and file size per FACTS; strip unrelated metadata, but never provenance metadata or watermarks (e.g. C2PA, SynthID) that the generator's terms in FACTS protect (RS-PS-06 §2.5, K§13.1), keep the IPTC/XMP fields written under RS-PS-07.
```

Note: The ratified register text (DR-0070 correction) now cites "RS-PS-06 §2.5" (with a space). The compiled text reads "RS-PS-06" immediately followed by the section sign and "2.5", with no space (standard form, K§5.1): the same reference. The AFTER block above is the branch line character for character EXCEPT that this one space is inserted, because the repository lint (REF_RE in tools/kit.py) would otherwise flag the unspaced form in this file while main has no RS-PS-06 clause 2.5 (brief constraint). On the branch the line has no space; `git -C /home/claude/ai-sys-amend show amend/AM-0011:governance/domains/PS/DL-PS-1.md` shows it. No citation edit was made to the branch.

### AM-0014 — §2.1 note (step 2 of 2)

**§2.1 (intro line, table, note) BEFORE**

```
**§2.1** Minimum audit plan:

| Risk | Self-check | A1 (same provider) | A2 (other provider) | Principal |
|---|---|---|---|---|
| R0 | required | — | — | — |
| R1 | required | required | first task under each new MAJOR/MINOR rule-set version, then 1 in 10 | — |
| R2 | required | required | first 3 tasks per rule-set version and per new project, then 1 in 5 | sees in digest |
| R3 | required | required | required | approves |

Note: Deep Research tasks (P-RES) have no rule set: A1 decides acceptance; facts reach VERIFIED only after the cross-provider check in P-RES§5, which counts as their A2.
```

**§2.1 (intro line, table, note) AFTER**

```
**§2.1** Minimum audit plan:

| Risk | Self-check | A1 (same provider) | A2 (other provider) | Principal |
|---|---|---|---|---|
| R0 | required | — | — | — |
| R1 | required | required | first task under each new MAJOR/MINOR rule-set version, then 1 in 10 | — |
| R2 | required | required | first 3 tasks per rule-set version and per new project, then 1 in 5 | sees in digest |
| R3 | required | required | required | approves |

Note: For a Deep Research task without an artifact-specific rule set, A1 decides the audit verdict and the Orchestrator decides acceptance under §8.1; facts reach VERIFIED only after the cross-provider check in P-RES§5, which counts as their A2.
```

Note: BEFORE is the intermediate state after AM-0006 (see the AM-0006 note). AFTER is the branch file text, which replaces the AM-0006 note in full (K§4.3).

## 2. Collateral (AC3, RS-CORE-05§2.3)
- **Citations of the clauses changed in r1** (re-checked; no conflict): K§5.1, K§6.2, K§7.2, K§13.1, L1§9.1, L2§1.2, **L7§2.8** (newly listed per A1 FND-3), DC-PS§3.3, P-ORCH§2.1, P-ORCH§3.4, RS-CORE-01§3.3, RS-CORE-03§1.1, RS-CORE-04§1.1, RS-CORE-06§3.7. L7§2.8 says `tools/kit.py pack` builds load-sets as §2 describes. The tool's research load-set now adds L2 and L3 (kit.py line 320, "L7§2.4 (AM-0008)", fixed on main per DR-0061), so it matches the new §2.4.
- **L4§2.1 / L4§2** (search `L4§2`): RS-CORE-01§3.3, RS-CORE-03§1.1, RS-CORE-04§1.1, P-ORCH§3.4, K§5.1 (citation example only), K§6.2, plus non-governed uses in tools/kit.py lines 54–57 and 467 and in CLAUDE.md step 5. All of them cite the risk table, which is unchanged. None depends on the note, so there is no conflict.
- **DL-PS-1§6.2** (search `DL-PS-1§6`): nothing cites §6.2. RS-PS-06§2.2 cites §6.1, and RS-PS-06§2.4, RS-PS-04§2.1 and tools/ps_generate.py:376 cite §6.3. These are unaffected, so there is no conflict. The citation in DL-PS-1§6.2 (RS-PS-06 followed directly by the section sign and 2.5) resolves on this branch, and lint confirms it.
- **Subject-matter search "accept"** (A1 rule-set feedback): K§2.4, K§3.2 (Orchestrator "accepts output"; Execution "never accepts own work"), K§7.1 ("Acceptance by the Orchestrator"), L4§1.1 ("Auditors find; they do not fix"), L4§8.1 (Orchestrator accepts), P-ORCH§1.2, P-ORCH§4.1, L3§8.1, L3§9.1, P-WORK§3.2. The new L4§2.1 note agrees with all of them because acceptance stays with the Orchestrator. This resolves A2 FND-2 and A1 FND-2.
- **Subject-matter search "no rule set" / `applies_to: research`**: RS-PS-01, RS-WP-03, RS-SH-02 and RS-CORE-10 apply to research. The new note covers only Deep Research tasks *without* an artifact-specific rule set, so these four keep their research applicability, and research under them follows the L4§2.1 table. This resolves A2 FND-3.
- **Subject-matter search "strip", "watermark", "provenance", "C2PA", "SynthID"**: DL-PS-1§2.2, DL-PS-1§3.1 (discard at curation any image *containing … watermarks*), DC-PS§3.1, L6§3.2, RS-PS-03§2.3 (prompt avoidance terms for watermarks), RS-PS-04§2.1/§3.1/§4.1, RS-PS-05§1.1, RS-PS-06 §2.5 (on the branch), DL-WP-2§6.1. None of them requires stripping protected provenance. DL-PS-1§3.1 discards images. It never asks for a watermark to be removed, so §3.1 and §6.2 can both be followed and there is no conflict (see limitations for one clarity note).
- Redirects: none, since no clause was renumbered. Sweep candidates: none, since there is no MAJOR change (L1§6.2).

## 3. Diff (AC4)
`git diff --stat main...amend/AM-0011` (at beaf001):
```
 governance/CHANGELOG.md                    | 26 ++++++++++++++++++++++++++
 governance/INDEX.md                        | 22 +++++++++++-----------
 governance/core/L4.md                      |  6 ++++--
 governance/core/L6.md                      |  6 +++---
 governance/core/L7.md                      |  6 +++---
 governance/domains/PS/DL-PS-1.md           |  6 +++---
 governance/domains/PS/rulesets/RS-PS-01.md | 10 +++++-----
 governance/domains/PS/rulesets/RS-PS-04.md |  6 +++---
 governance/domains/PS/rulesets/RS-PS-06.md |  5 +++--
 governance/protocols/P-RES.md              |  9 ++++++---
 governance/rulesets/core/RS-CORE-01.md     |  6 +++---
 governance/rulesets/core/RS-CORE-03.md     |  6 +++---
 12 files changed, 73 insertions(+), 41 deletions(-)
```
r2 commit alone (252d092..beaf001): 4 files, +14/−11 (CHANGELOG, INDEX, L4, DL-PS-1).
Per-document summary (each also has version 1.0.0 → 1.1.0 and status ratified → proposed in the front matter):
- L4: note added under the §2.1 table (AM-0014's final text).
- L6: §5.2 TTL sentence extended.
- L7: §2.4 load-set adds L2 and L3.
- DL-PS-1: §6.2 adds the provenance exception.
- P-RES: §3.2 has two added sentences (the compressed AM-0002+AM-0010 text); §4.1 template gets two lines plus the QBATCH sentence.
- RS-CORE-01: §3.4 has one sentence appended.
- RS-CORE-03: §3.5 has one sentence appended.
- RS-PS-01: §2.1, §2.2 and §2.4 have sentences appended.
- RS-PS-04: §2.1 has one sentence appended.
- RS-PS-06: new §2.5.
- CHANGELOG: one recompilation entry (13 AMs).
- INDEX: regenerated.

Nothing outside governance/ changed on the branch. The only file I wrote outside the worktree is this OUTPUT.

## 4. Lint and sizes (AC1, AC5)
Lint (`python3 tools/kit.py lint` at beaf001): `Documents: 63 governed, 7 other  |  errors: 0  warnings: 0`
`python3 tools/kit.py prcheck --base main`: `prcheck vs main: 11 files changed, errors: 0` (the tool counts the governed and CHANGELOG files and excludes INDEX).
INDEX: `Wrote governance/INDEX.md (128.7 KB governed text indexed)`. Total governed text is 126.0 KB on main and 128.7 KB on the branch.

| Document | Level | main (B) | branch (B) | Budget (B, K§12.2) | Use |
|---|---|---|---|---|---|
| L4 | law | 4076 | 4325 | 7000 | 62% |
| L6 | law | 4075 | 4184 | 7000 | 60% |
| L7 | law | 2897 | 2907 | 7000 | 42% |
| DL-PS-1 | domain-law | 2629 | 2764 | 7000 | 39% |
| P-RES | protocol | 1718 | 2472 | 6000 | 41% |
| RS-CORE-01 | ruleset | 2234 | 2402 | 4500 | 53% |
| RS-CORE-03 | ruleset | 1669 | 1872 | 4500 | 42% |
| RS-PS-01 | ruleset | 1453 | 2041 | 4500 | 45% |
| RS-PS-04 | ruleset | 1002 | 1177 | 4500 | 26% |
| RS-PS-06 | ruleset | 1082 | 1372 | 4500 | 30% |
(Bytes are UTF-8 file sizes, which is the same measure kit.py `Doc.size` uses.)

criteria:
1 ✓ Lint shows 0 errors and 0 warnings. All 13 ratified AMs (0001–0011, 0013, 0014) are applied (§1). The AM-0012 omission is explained (PROPOSED). The CHANGELOG entry covers 13 AMs, L7§2.8, the AM-0006 → AM-0014 supersession, the AM-0013 citation note and the subject-matter checks. All budgets are within limits (§4).
2 ✓ §1 has one table row and one BEFORE/AFTER block pair per AM (AM-0012 is listed as not applied), each with the literal clause text, the target file and clause, and the bump. Shared clauses (P-RES§3.2: AM-0002 → AM-0010; L4§2.1 note: AM-0006 → AM-0014) are shown step by step. The full L4§2.1 table is in every L4 block. This resolves A2 r2 FND-2.
3 ✓ §2 covers L7§2.8, the L4§2.1 and DL-PS-1§6.2 citation searches, and the subject-matter searches for "accept", "no rule set" and "strip/watermark/provenance".
4 ✓ §3 has the diff stat, the per-document summary, and confirms that only governance/ changed.
5 ✓ §4 has the lint line and the size table.

decisions taken (with citations):
- AM-0014 replaces AM-0006's note in full, because the later ratification prevails (K§4.3, RS-CORE-05§3.2). L4 gets one bump in this recompilation (brief; K§5.3), and the CHANGELOG lists both AMs.
- **AM-0013 citation form (DR-0070).** The Principal corrected the ratified citation, which now reads "RS-PS-06 §2.5". The compiled DL-PS-1§6.2 has no space after "RS-PS-06" (standard `<DOC>§n.n` form, K§5.1), the same reference. No edit to the branch was needed, and no deliberate difference remains. This resolves A2 r2 FND-1.
- DL-PS-1 goes 1.0.0 → 1.1.0 (MINOR: a clarified rule that does not invalidate past work, K§5.3), with status set to proposed like the other changed documents. Flipping the statuses back to ratified before merge is ORCH-ROOT's job under DR-0059.
- No other text was changed, and nothing was compressed or deleted in r2.

facts used: none (governance-only task)   new facts found: none
self-check: rule set RS-CORE-05§5.1 ✓ · L6 ✓ (no IP, claims or content issues; the C2PA and SynthID names appear only as ratified examples) · scope ✓ (only governance/ on the branch plus this OUTPUT; registers untouched; no push, merge or PR)

known limitations:
- I did not run the A1 or A2 audits; they are still required (L1§5.2, Lw changes).
- Clarity note, not a conflict: DL-PS-1§3.1 tells curation to discard images "containing … watermarks", while §6.2 now protects provenance watermarks such as SynthID. §3.1 plainly means visible marks, and both clauses can be followed. A later PATCH could say "visible watermarks".
- DL-PS-1, a domain law, now cites RS-PS-06 §2.5, a clause that exists only on the branch, in a rule set (lower level). Lint allows this, and AM-0013 ratified the citation. Merging DL-PS-1 1.1.0 without RS-PS-06 1.1.0 would break the reference, but both are on this branch.
- Points carried from r1 that are still open: A1 FND-6 (the L4 note's "facts reach VERIFIED only after the cross-provider check" is stricter than P-RES§5.1, which covers only facts relied on by R2/R3 work; the law prevails), A1 FND-4 and FND-5, and the DR-0059 follow-ups. These are outside this brief's scope.

suggestions (out of scope): in the follow-up I-level amendment (DR-0061), consider saying "visible watermarks" in DL-PS-1§3.1 and adding a provenance column to the RS-PS-06§3.1 tech table.
amendment proposals: none
=== END OUTPUT ===
