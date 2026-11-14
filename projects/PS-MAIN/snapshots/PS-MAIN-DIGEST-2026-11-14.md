<!-- DIGEST PS-MAIN 2026-11-14 · P-ORCH§5 · written by ORCH-PS-MAIN 09:10 Kyiv (scheduled 07:45, delayed by the 5-hour usage limit) -->

```
=== DIGEST PS-MAIN 2026-11-14 ===
stamp: K@1.0.0 DC-PS@1.0.0 L1..L7@1.0.0 P-ORCH@1.0.0
```

## 1. DECISIONS NEEDED

| Q-ID | Question | Options | Recommendation | Level | Issue |
|---|---|---|---|---|---|
| Q-0003 | Licence test (L6§3.3, DC-PS§3.7): the four image APIs give you the output rights ("assign rights, if any" / "you own" / "we won't claim ownership"); none mentions stock licensing. Is that enough to count as "permits stock licensing"? | A — yes, treat an unrestricted rights assignment as permitting stock licensing, provided the agency's own generator-rights test is met, provenance marks are kept and AI is disclosed. B — no, require an explicit statement → no listed API qualifies and the pilot stops. C — get legal review first. | A, with the A2 cross-check confirming the quoted licence wording. Not legal advice. | S (I if made general) | #2 |
| Q-0004 | Magnific asks for a first test of 150–200 files; our rules say canary ≤ 10 and anything over 50 files/agency/day is R3. | A — leave Magnific out of the pilot; revisit after the pilot. B — allow it once as an R3 manifest you approve by ID + checksum, spread over ≥ 4 days. C — amend RS-PS-08 to allow agency-mandated first batches. | A | S (C = I) | #3 |
| Q-0005 | Screen more agencies? 10 screened, 5 accept AI content (123RF, Adobe Stock, Dreamstime, Magnific, Vecteezy); cap of 6 not reached. | A — no, five is enough for the pilot; re-screen when the facts expire (90 days). B — screen up to five more. | A | S | #4 |
| Q-0006 | Ratify AM-0001..AM-0009 (all PROPOSED; one-line effects in §3). | A — ratify all nine. B — ratify some (name the rejects). C — A, plus delegate future PATCH/MINOR rule-set amendments to the Root Orchestrator (L1§3.1, recorded as a DR); you keep law, protocol and constitution changes. | A + C | I / Lw | #5 |
| Q-0007 | Where automated generation runs (DR-0008). Not urgent: needed before the first generation run. | A — GitHub Actions on a schedule; API key and a Drive service-account key stored as repository secrets (you add them once). B — Claude cloud sessions started by scheduled tasks; keys in the environment. C — a script on your own computer. | A | S | #6 |

Waiting on research (no action yet):
- Agency subset — after T-0003 (eligibility, payouts and tax for a Ukraine resident).
- Image API provider — after T-0004 r2 passes A1 and the OpenAI cross-check.
- Top-5 concept clusters — after T-0005 r2 and A2. Preview: clusters 1–4 survived the A1 re-check (surreal still life; sustainable food / vertical farming; local cuisine flat lays; Mother's Day 2027); #5 Skincare did not.

## 2. APPROVALS NEEDED
None. No manifests exist yet; nothing has touched an external system.

## 3. RATIFICATIONS (Q-0006)
| AM | Target | Level | Effect |
|---|---|---|---|
| AM-0001 | P-RES§4.1 | I | Research reports end with a criteria/self-check block; questions go in a separate QBATCH. |
| AM-0002 | P-RES§3.2 | I | Claims read only through a summarising tool are marked "read via summary" and must be confirmed against the original. |
| AM-0003 | RS-CORE-01§3.4 | I | Criteria that depend on what a third party publishes say "where published", so honest gaps aren't failures. |
| AM-0004 | RS-PS-06§2 | I | Keep every generated original unmodified; never strip provenance (C2PA/SynthID). |
| AM-0005 | RS-PS-04§2.1 | I | Pin dated model versions; otherwise record the exact model string the API returns. |
| AM-0006 | L4§2.1 | Lw | Research tasks: A1 decides acceptance; facts become VERIFIED only after the cross-provider check. |
| AM-0007 | RS-PS-01§2.1, §2.4 | I | Niche scoring: lead time to the buyer search window; unweighted sum; tie-breaks; allowed demand sources. |
| AM-0008 | L7§2.4 | Lw | Research chats also load L2 and L3 (question and packet formats). |
| AM-0009 | L6§5.2 | Lw | New fact TTL for calendar dates. |

## 4. ALERTS
- Process deviation (DR-0016, self-reported): the overnight briefs told agents to continue past open questions, against K§7.2 and L2§1. Corrected: agents now stop at check-in when they have questions.
- Usage limit: the 5-hour window ran out early this morning. T-0003 research, the T-0004 re-audit and the T-0005 revision are paused until 11:00 Kyiv.
- All 37 facts are UNVERIFIED. That is expected until the OpenAI cross-check; nothing R2/R3 can rely on them yet.
- Budget: USD 0 of USD 100 spent (no API calls yet).

## 5. PROGRESS
| Task | What | Status |
|---|---|---|
| T-0001 | Agency landscape and AI policies | ACCEPTED (A1 PASS-WITH-MINORS); A2 packet ready |
| T-0002 | ChatGPT licence and specs | ACCEPTED; ChatGPT is not a production tool (DR-0010), A2 skipped |
| T-0003 | Ukraine eligibility, payouts, tax, API availability | in progress; paused by the usage limit |
| T-0004 | Image API options (OpenAI, Google, BFL, Stability) | r2 in A1 re-audit; paused by the usage limit |
| T-0005 | Pilot niche research (24 themes scored) | A1 FAIL (3 Majors: unreproducible Dreamstime counts, missing query strings, two unsupported demand citations); r2 after 11:00 |

Metrics: 5 tasks briefed, 2 accepted, 6 A1 audits run (4 FAIL on first pass, all narrow; 2 PASS-WITH-MINORS on second), 16 decision records, 9 amendments proposed, 37 fact keys filed.

A2 packets to paste (OpenAI):
- T-0001: `PS-MAIN-T-0001__A2-packet.md` (87 KB). Upload it to ChatGPT with web search on and say "Follow the instructions in this file." Paste the reply back here.
- T-0004 and T-0005: after their A1 passes.

## 6. IF NO DECISION
- Research continues at 11:00 regardless (T-0003, T-0004 re-audit, T-0005 r2).
- Q-0003 open → no generator can be approved; image generation cannot start.
- Q-0004 open → Magnific is treated as out of the pilot.
- Q-0005 open → no further screening.
- Q-0006 open → AM-0001..0009 stay PROPOSED; current rules apply unchanged.
- Q-0007 open → no runtime is set up; it only blocks the first generation run.

```
=== END DIGEST ===
```
