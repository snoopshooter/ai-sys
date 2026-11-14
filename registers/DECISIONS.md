---
id: REG-DECISIONS
title: Decision Log (case law)
level: register
status: live
purpose: Every answered question and ruling as a Decision Record with impact level (L2§5). Orchestrators check here before escalating.
---
# DECISIONS

> Levels: S = subject of a task · I = instruction (rule set/protocol) · Lw = law · C = constitution (K/DC).
> I/Lw/C records spawn an amendment in AMENDMENTS_PENDING (L2§5.3).
> Repeated S-level questions of one kind (3×) → draft an I-level amendment (L2§5.4).

| DR | Date | Q / AR | Question | Answer | Level | Scope | Decided by | Citations | AM | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| DR-0001 | 2026-11-13 | — | Adopt governance kit v1.0.0 as proposed? | Ratified as proposed — by merging the ratification pull request | C | system | Principal | K§3.1, L1§5.3 | — | DECIDED on merge |
| DR-0002 | 2026-11-13 | — | Where is the canonical knowledge base? | Private GitHub repository (governance, registers, all text work); Google Drive for large media only; local = working clones | S | system | Principal | L3§7.3 | — | DECIDED |
| DR-0003 | 2026-11-14 | — | Pilot project and its profile basics | Photostock pilot PS-MAIN; agencies to be researched before choosing; generator: ChatGPT Plus; niches: any; AI tools budget USD 100/month | S | project PS-MAIN | Principal | DC-PS§4.1 | — | DECIDED |
| DR-0004 | 2026-11-14 | — | Default A2 external audit provider | OpenAI (ChatGPT) | S | system | Principal | L7§1.1 | — | DECIDED |
| DR-0005 | 2026-11-14 | — | Google Drive media storage | Create "AI Agents System/<PRJ>/media" with stage folders 01-generated … 04-submitted | S | system | Principal | L3§7.3 | — | DECIDED |
| DR-0006 | 2026-11-14 | Q-0001 | Principal's country of tax residence (agency eligibility, payouts, tax forms) | Ukraine | S | project PS-MAIN | Principal | DC-PS§7.1 | — | DECIDED |
| DR-0007 | 2026-11-14 | Q-0002 | Does the USD 100/month AI-tools budget include the ChatGPT Plus subscription? | No — USD 100/month is on top of existing subscriptions (ChatGPT Plus, Claude) | S | project PS-MAIN | Principal | L7§4.1 | — | DECIDED |
| DR-0008 | 2026-11-14 | — | Manual or automated image generation? | Automated — generation runs via an image-generation API executed by the Operator under manifests (RS-PS-04§1.1); provider chosen by the Principal after PS-MAIN-T-0004; USD 100/month is the ceiling (DR-0007) | S | project PS-MAIN | Principal | RS-PS-04§1.1, L7§4.1 | — | DECIDED |
| DR-0009 | 2026-11-14 | T-0001 QBATCH Q1–Q4 | FACTS keys/TTLs and naming for agency research | Q1: key PS-AGENCY-ROYALTY-<agency> adopted; royalty rates are contributor-agreement terms = platform policy → TTL 90 d. Q2: confirmed — quotas/entry gates 90 d (policy), upload methods and metadata limits 180 d (technical specs). Q3: slug "magnific", statement notes "formerly Freepik". Q4: Getty/iStock as one programme accepted; criterion 1 met. Q5 (screen more agencies) and Q6 (Magnific 150–200 first test vs canary/R3) escalated to the Principal — morning digest | S | project PS-MAIN | ORCH-PS-MAIN | L6§5.1, L6§5.2, L2§3.1, L2§3.2 | — | DECIDED |
| DR-0010 | 2026-11-14 | T-0002 QBATCH | Which ChatGPT terms apply; key naming; policy version | Principal is a Ukraine resident (DR-0006) → the ROW consumer Terms govern ChatGPT. ChatGPT is not a production tool (DR-0008), so ROW research is deferred; PS-TOOL-LIC-chatgpt stays UNVERIFIED and no ChatGPT-made image may be submitted. API facts use T-0004's key scheme (PS-TOOL-<LIC|SPEC|PRICE|PROV>-openai), not PS-TOOL-API-openai. Usage Policies: record the version effective 2026-11-20, noting the 2025-10-29 version applies until then. "Does an unrestricted ownership assignment count as permitting stock licensing?" needs interpretation → escalated to the Principal together with the API choice | S | project PS-MAIN | ORCH-PS-MAIN | L2§3.1, L2§3.3, L6§3.3, L6§5.3, DC-PS§3.3 | — | DECIDED |
| DR-0011 | 2026-11-14 | T-0004 QBATCH | Confidence, deprecated models, more candidates, Ukraine availability | Q-1: yes — all facts UNVERIFIED until A1 and the OpenAI cross-check. Q-2: keep deprecated-but-running models, flagged with shutdown dates. Q-3: no extra candidate now — two 4K-capable alternatives already covered; revisit on Principal request. Q-4: Ukraine availability of all four APIs added to PS-MAIN-T-0003 (still DRAFT, not yet briefed) | S | project PS-MAIN | ORCH-PS-MAIN | P-RES§5, L6§5.3, P-ORCH§3.1 | — | DECIDED |
| DR-0012 | 2026-11-14 | A1 QBATCH (T-0001, T-0004) | Does a Deep Research output owe an RS-CORE-02 Output Report for acceptance (L4§8.1)? | For PS-MAIN research tasks: each revision appends a "criteria + self-check" block (each acceptance criterion with evidence; P-RES§3 and L6 self-check) to the RESEARCH packet — the orchestrator raises the brief's requirement, which L4§2.2 allows. The governance gap (P-RES§4 vs L4§8.1) goes to the Principal as AM-0001 | S | project PS-MAIN | ORCH-PS-MAIN | L4§2.2, L4§8.1, L2§3.3 | AM-0001 | DECIDED |
