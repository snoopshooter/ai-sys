# PS-MAIN-T-0010 — revision r2 (A1 FAIL, cycle 1) — research pack for OpenAI Codex

Role: research producer (AGENTS.md). Governance load-set, brief and profile: `projects/PS-MAIN/codex/T-0010__research-pack.md` (unchanged — follow it).

Inputs for this revision (read only these, plus the sources you cite):
1. Your r1: `projects/PS-MAIN/research/PS-MAIN-A-0010__open-questions-payout-api-access__r1.md`
2. The A1 audit of r1 (FAIL, cycle 1): `projects/PS-MAIN/audits/PS-MAIN-T-0010__A1-audit__r1.md`
3. Orchestrator decision DR-0050 (below).

Task: produce **r2 as one consolidated RESEARCH packet** (header `=== RESEARCH PS-MAIN-T-0010 r2 ===`) that fixes every finding FND-1 … FND-13 of the A1 audit, with a short change log at the top (finding ID → what changed). In particular:
- FND-1 [Major]: re-judge OQ2 (PayPal) from the evidence, including PayPal's Ukraine help article (https://www.paypal.com/ua/cshelp/article/expansion-of-services-%7C-paypal-ukraine-help1003) and its "through 31 December 2026" end date; report the conflict between that article and the multi-market fee schedule with both readings; the "Sending PayPal Payouts" table is a sender fee, not receipt. Align the answer and implication 1.
- FND-2 [Major]: cite only PayPal's public, canonical URLs (e.g. https://www.paypal.com/ua/business/paypal-business-fees) with the date each page shows; no migration/pilot hosts.
- FND-4, FND-12: give page dates exactly as shown on each page.
- FND-5: quote verbatim ("or as otherwise prohibited by law"); Vecteezy agreement version and effective date as printed in the agreement text.
- FND-6: TTL never runs past a provider-stated end date.
- FND-7: include help.openai.com article 5347006 in the OpenAI search.
- FND-8: scope negative statements to the pages actually read (list them).
- FND-9: cite final (post-redirect) URLs.
- FND-10: add a read-mode column per row (raw page read / fetch-tool summary / PDF text extraction).
- FND-3 / DR-0050: add the auditor's Skrill observation as evidence — the unsubmitted public sign-up page offered "Ukraine" as country of residence — stated as "Ukraine is offered in the sign-up country list (read on a browser located in Ukraine)", not as proof an account will be approved. Re-judge OQ3 accordingly.
- FND-11, FND-13: align wording; keep the key as scope.
- FND-14 (for the orchestrator, outside scope): record the dates you see on Stability's Terms and BFL's credit-expiry wording if you read those pages anyway.

Constraints as in the original pack: public pages only; never sign in, create an account or submit a form; quote operative wording under 15 words with plain-text URL and page date; contradictions reported, not resolved by inference.

**Your final message is the deliverable: the complete r2 packet text, from the header to `=== END RESEARCH ===`. Do not commit; do not open a PR** — your workspace is discarded.

DR-0050 (2026-11-15): T-0010 A1 r1 FAIL (cycle 1). r2 by Codex (consolidated) with the A1 audit; re-audit by a fresh Claude Fable chat (DR-0043). The auditor's Skrill reading is a raw read of an unsubmitted public form (within DR-0042/DR-0045); a pre-filled country likely reflects the browser's location (the Principal's computer is in Ukraine), so it shows Ukraine is offered in the list, not that an account will be approved.
