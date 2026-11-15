<!-- audit of PS-MAIN-A-0010 r1 (task PS-MAIN-T-0010) · tier A1, also the cross-provider check (DR-0043) · auditor: Claude Fable 5.2 (independent) · verdict: FAIL -->

=== AUDIT PS-MAIN-T-0010 r1 A1 ===
from: A1 auditor (Execution, RS-CORE-03)   to: ORCH-PS-MAIN
project: PS-MAIN   risk: R1
stamp: K@1.0.0 DC-PS@1.0.0 L2@1.0.0 L3@1.0.0 L4@1.0.0 L6@1.0.0 P-EXEC@1.0.0 P-RES@1.0.0 RS-CORE-02@1.0.0 RS-CORE-03@1.0.0 (+ AM-0001..AM-0011)
refs: BRIEF PS-MAIN-T-0010 · PS-MAIN-A-0010 r1 · FACTS F-0057, F-0061, F-0065, F-0068, F-0069, F-0070, F-0071, F-0073, F-0074 · DR-0013, DR-0022, DR-0023, DR-0027, DR-0029, DR-0042, DR-0043, DR-0045 · AM-0010
auditor model: Claude Fable 5.2 (claude-fable-5-2)   independent: yes — I neither produced nor briefed A-0010; I saw only the brief, the filed output, the load-set and the registers; no producer transcript. Producer: OpenAI Codex, so this audit is also the cross-provider check (P-RES§5.1, DR-0043).

## scope / sample
100% of the six verdicts, all 29 finding rows (PP-1..PN-6) and all 36 "facts for register" rows. Sources read on 2026-11-15.

Read modes (AM-0010):
- **raw** = page opened in the built-in browser and its rendered text read. For long pages I read the page text through a read-only in-page script that returns the text around keywords (DR-0042); short pages were read in full. No sign-in, no account, no form input, no clicks on sign-up or checkout.
- **summary** = fetch tool that returns extracted text or quotes. Used for the PDFs (the browser pane rendered them blank), the PayPal newsroom page and the Stripe page.
- Skrill sign-up page: opened and read only. I read the rendered form text and the browser's own network log for that page load (DR-0045). Nothing was typed, opened or submitted. One read-only script call to re-request the country list was refused by the session's permission layer and was not retried; it is not part of the evidence.

Not read (stay flagged):
- `partnermanager-migration.glb.paypal.com` and `pilot-payflowpro-edgemigration.payflow.edge.paypal.com` — fetch tool refused both (robots-disallowed); the browser has no approval for these hosts and I did not ask for one, because they are not PayPal's public site. UNREACHABLE. The same content was read raw at the canonical URL (see FND-2).
- Cited PDF `…/Ukraine-paypal-fees-personal-accounts.pdf` and the Vecteezy agreement PDF — summary only.
- "Pages checked" entries not opened: docs.stripe.com/currencies, bfl.ai/legal/privacy-policy, kb.stability.ai refund page, platform.openai.com/docs/. None carries a register row.
- The fetch tool hit its usage limit before a second pass over the Vecteezy PDF (PAYOUT #6 second half, the 4 vs 5 August date).

## cross-check table — verdicts and finding rows
Quotes are my own, from my read. "Page date" is what my read showed.

| Row | Result | My operative quote | URL read | Page date | Read |
|---|---|---|---|---|---|
| **OQ2 verdict YES** | **CONTRADICTED as a YES** — evidence supports UNCLEAR (FND-1) | "send and receive peer-to-peer (P2P) payments from friends and family" | https://www.paypal.com/ua/cshelp/article/expansion-of-services-%7C-paypal-ukraine-help1003 | n/s; services "through 31 December 2026" | raw |
| PP-1 | PARTLY — wording CONFIRMED on the canonical URL; cited host UNREACHABLE; date wrong | "Standard rate for receiving domestic transactions" | https://www.paypal.com/ua/business/paypal-business-fees | Last Updated: 28, October 2026 | raw |
| PP-2 | PARTLY — wording CONFIRMED on canonical URL; cited host UNREACHABLE; date wrong; table is headed "Sending PayPal Payouts" | "We charge you a fee for each payment you send using PayPal Payouts" | same | Last Updated: 28, October 2026 | raw |
| PP-3 | PARTLY — statement CONFIRMED; page date differs (producer: 28 September 2026) | "receiving funds into Ukrainian PayPal accounts until further notice" | https://www.paypal.com/ua/digital-wallet/paypal-consumer-fees | Last Updated: 28, October 2026 | raw |
| PP-4 | PARTLY — definition CONFIRMED; PDF shows a date (producer: n/s); URL redirects to paypalobjects.com | "All fees and services described on this page apply to Ukrainian personal accounts" | https://www.paypalobjects.com/marketing/web/shared/clac/en/paypal-fees/Ukraine-paypal-fees-personal-accounts.pdf | "June 30, 2026" | summary |
| Gap 1 newsroom | CONFIRMED | "peer-to-peer (P2P) payments between friends and family" | https://newsroom.paypal-corp.com/2022-03-Expanding-PayPals-Money-Services-To-Help-Ukraine-Humanitarian-Efforts | 17 March 2022 | summary |
| **OQ3 verdict UNCLEAR** | Supported by the producer's evidence; my read adds evidence pointing to YES (FND-3) | form field "Country of residence" pre-filled "Ukraine" | https://account.skrill.com/wallet/account/auth/sign-up/account-setup | n/s (footer © 2026) | raw + network log |
| SK-1 | CONFIRMED | "in all countries available on our account registration form" | https://www.skrill.com/en/support/question/11/ | n/s | raw (full) |
| SK-2 | CONFIRMED — Ukraine not named; third column holds only the residual line | "Any other serviced country" | same | n/s | raw (full) |
| SK-3 | PARTLY — final URL CONFIRMED; "country values not exposed" not reproduced: my load showed Ukraine in the field | page requested `…/registrations/countries/UA/currencies` → 200 | https://account.skrill.com/wallet/account/auth/sign-up/account-setup | n/s | raw + network log |
| SK-4 | CONFIRMED | "this means we don’t offer our services there" | https://www.skrill.com/en/support/question/142/ | n/s | raw |
| **OQ6 verdict UNCLEAR (eligibility) / explicit (tax, payout)** | Supported | — | — | — | — |
| VZ-1 | CONFIRMED (article); agreement date PARTLY — file name says Aug 4 2025, extracted text says "Version 2.4, Effective date: 5 Aug 2025" | "Please download the attached file" | https://eezycontributors.zendesk.com/hc/en-us/articles/20574579753236-Vecteezy-Contributor-Agreement | article updated 2025-12-11 | raw |
| VZ-2 | CONFIRMED | "you are 18 years of age or older" | https://eezycontributors.zendesk.com/hc/en-us/article_attachments/44252228513300 | 4 or 5 Aug 2025 (see VZ-1) | summary |
| VZ-3 | CONFIRMED — text sits in the collapsed FAQ answer (page markup) | "Everyone who has creative resources to share!" | https://www.vecteezy.com/contributors | n/s | raw |
| VZ-4 | PARTLY — absence CONFIRMED by keyword report (no sanction, embargo, export, OFAC, countries, resident); the quote is not verbatim (FND-5) | "or as otherwise prohibited by law" | PDF as VZ-2 | as VZ-2 | summary |
| VZ-5 | CONFIRMED | "Vecteezy may withhold taxes from Contributors' compensation" | PDF as VZ-2 | as VZ-2 | summary |
| VZ-6 | CONFIRMED | "minimum threshold payout amount of US $25" | PDF as VZ-2 | as VZ-2 | summary |
| VZ-7 | PARTLY — timing, USD and conversion cost CONFIRMED; "institution controls its rate and fees" not seen in my read | "approximately 45 - 60 days after the end of the month" | PDF as VZ-2 | as VZ-2 | summary |
| VZ-8 | CONFIRMED (first sentence); post-termination continuation not re-read | "may retain all accrued compensation not yet paid" | PDF as VZ-2 | as VZ-2 | summary |
| Gap 5 threshold article | CONFIRMED | "must be between $25 and $2,000" | https://eezycontributors.zendesk.com/hc/en-us/articles/27469902019988-Minimum-Payment-Threshold | updated 2024-06-11 | raw |
| Gap 6 Terms of Use | CONFIRMED — no sanction/embargo/Ukraine wording | "Last updated October 6, 2025" | https://www.vecteezy.com/terms | 6 October 2025 | raw (keyword) |
| **OQ8 verdict UNCLEAR (both)** | Supported | — | — | — | — |
| BF-1 | CONFIRMED | "a third-party payment processor (such as Stripe)" | https://bfl.ai/legal/developer-terms-of-service | Last Revised on August 4, 2026 | raw (keyword) |
| BF-2 | CONFIRMED | "not located or organized in a U.S.-sanctioned jurisdiction" | same | same | raw (keyword) |
| BF-3 | CONFIRMED; visible date is relative only | "your saved card is charged automatically" | https://help.bfl.ai/articles/5259400552-what-happens-when-i-run-out-of-credits | "Last updated 2 months ago" | raw (full) |
| Gap 8 BFL credits | CONFIRMED — real contradiction | "Your credits don't expire" vs terms "expire twelve (12) months after purchase" | https://help.bfl.ai/articles/8031234243-what-are-credits | "Last updated 5 months ago" | raw (full) |
| ST-1 | PARTLY — wording CONFIRMED; page shows a date (producer: n/s) | "via our third-party partners, such as Stripe" | https://stability.ai/privacypolicy | Effective: September 30, 2026 | raw |
| ST-2 | PARTLY — wording CONFIRMED; page shows a date (producer: n/s) | "we may charge your payment method" | https://stability.ai/terms-of-service | Effective: September 30, 2026 | raw |
| ST-3 | PARTLY — wording CONFIRMED at a different URL; the cited URL redirects to the docs home page, which lacks the sentence | "additional credits can be purchased via your Billing dashboard" | https://docs.stability.ai/getting-started | n/s | raw |
| SP-1 | CONFIRMED | "they might see an increased rate of declines" | https://docs.stripe.com/declines/card | n/s | summary (full page text returned) |
| **OQ9 verdict UNCLEAR** | Supported; confirmed on one more official page the producer did not list (FND-7) | "Ukraine (with certain exceptions)" | https://help.openai.com/en/articles/5347006-openai-api-supported-countries-and-territories | "Updated: yesterday" | raw |
| OA-1 | CONFIRMED | "Ukraine (with certain exceptions)" | https://developers.openai.com/api/docs/supported-countries | n/s | raw (full, 3,249 chars) |
| OA-2 | CONFIRMED | "may result in your account being blocked or suspended" | same | n/s | raw |
| OA-3 | PARTLY — no naming on the page read; platform.openai.com/docs/ not opened; search scope narrower than the brief | no footnote or definition on the page | same | n/s | raw |
| **OQ10 verdict YES outside Crimea, Donetsk, Luhansk** | Supported | — | — | — | — |
| PN-1 | CONFIRMED | "withdraw funds to a Ukrainian account or card" | https://www.payoneer.com/resources/country-guides/how-to-start-a-business-using-payoneer/ | Last Modified – August 31st, 2026 | raw |
| PN-2 | CONFIRMED | "Ability to accept B2B transfers and payments from companies" | same | same | raw |
| PN-3 | CONFIRMED | "both in foreign currency and in hryvnia" | same | same | raw |
| PN-4 | CONFIRMED | "забезпечує можливість доступу до коштів для українських клієнтів" | https://www.payoneer.com/uk/resources/news-events/ukraine-update/ | Last Modified – 3 September 2025 (published 2022-03-01) | raw |
| PN-5 | CONFIRMED (both pages) | "accounts in these regions will be blocked starting on March 21, 2022" | https://payoneer.custhelp.com/app/answers/detail/a_id/40109/~/ofac-sanctions-%E2%80%93-donetsk-and-luhansk---faq | n/s | raw (full) |
| PN-6 | CONFIRMED | "больше не может предоставлять платежные решения резидентам Крыма" | https://www.payoneer.com/ru/resources/payment-solutions-payoneer-in-crimea/ | Last Modified — 24 July 2025 | raw |

## cross-check table — facts for register

| Key # | Result | Basis (row above) | Read |
|---|---|---|---|
| PS-PAYPROV-paypal-UA 1 | PARTLY — statement CONFIRMED on canonical URL; cited URL UNREACHABLE; page date is 28 October 2026, not n/s. The page is a multi-market schedule served under /ua/ ("Ukraine (UA)" is one entry in its market list) | PP-1 | raw |
| PS-PAYPROV-paypal-UA 2 | PARTLY — same; Ukraine falls under "All other markets … 4.40% + fixed fee" | PP-1 | raw |
| PS-PAYPROV-paypal-UA 3 | PARTLY — same URL/date defect; row "AL, AD, BA, FO, GE, MD, RS, & UA … Domestic PayPal Payouts" exists, in the "Sending PayPal Payouts" table | PP-2 | raw |
| PS-PAYPROV-paypal-UA 4 | PARTLY — same; "International PayPal Payouts" row for the same group | PP-2 | raw |
| PS-PAYPROV-paypal-UA 5 | CONFIRMED; page date 28 October 2026 (producer: 28 September). TTL: see FND-6 | PP-3 | raw |
| PS-PAYPROV-skrill-UA 1 | CONFIRMED | SK-1 | raw |
| PS-PAYPROV-skrill-UA 2 | CONFIRMED | SK-2 | raw |
| PS-PAYPROV-skrill-UA 3 | CONTRADICTED by my read as a statement about the page (it is true only of the producer's own access) | SK-3 | raw + network log |
| PS-AGENCY-ELIG-vecteezy-UA 1 | CONFIRMED | VZ-2 | summary |
| PS-AGENCY-ELIG-vecteezy-UA 2 | CONFIRMED | VZ-3 | raw |
| PS-AGENCY-ELIG-vecteezy-UA 3 | CONFIRMED with limitation — absence, tool-reported; date in the statement uncertain (4 vs 5 Aug) | VZ-4 | summary |
| PS-AGENCY-ELIG-vecteezy-UA 4 | CONFIRMED with limitation — same | VZ-4 | summary |
| PS-AGENCY-TAX-vecteezy-UA 1 | CONFIRMED ("depending upon Contributor's country of origin") | VZ-5 | summary |
| PS-AGENCY-TAX-vecteezy-UA 2 | CONFIRMED ("make tax deductions and provide documentation as required by law") | VZ-5 | summary |
| PS-AGENCY-PAYOUT-vecteezy-UA 1 | CONFIRMED | VZ-6 | summary |
| PS-AGENCY-PAYOUT-vecteezy-UA 2 | CONFIRMED ("online payment account (e.g., PayPal, Payoneer) that you designate") | VZ-6 | summary |
| PS-AGENCY-PAYOUT-vecteezy-UA 3 | PARTLY — "unique payment account that belongs to you" CONFIRMED; the written-authorization exception attaches to the ineligibility of shared accounts, not to the uniqueness rule itself | VZ-6 | summary |
| PS-AGENCY-PAYOUT-vecteezy-UA 4 | CONFIRMED | VZ-7 | summary |
| PS-AGENCY-PAYOUT-vecteezy-UA 5 | CONFIRMED ("paid to you in US dollars") | VZ-7 | summary |
| PS-AGENCY-PAYOUT-vecteezy-UA 6 | PARTLY — conversion costs CONFIRMED; "additional financial-institution fees" not seen in my read | VZ-7 | summary |
| PS-TOOL-AVAIL-bfl-UA 1 | CONFIRMED | BF-1 | raw |
| PS-TOOL-AVAIL-bfl-UA 2 | CONFIRMED (date visible only as "2 months ago") | BF-3 | raw |
| PS-TOOL-AVAIL-bfl-UA 3 | PARTLY — true of the cited terms page (no card-country wording; no "Ukrain"/"Crimea" match); the statement claims it for all BFL publications | BF-1/BF-2 | raw (keyword) |
| PS-TOOL-AVAIL-stability-UA 1 | CONFIRMED; page date is Effective: September 30, 2026, not n/s | ST-1 | raw |
| PS-TOOL-AVAIL-stability-UA 2 | CONFIRMED; page date is Effective: September 30, 2026, not n/s | ST-2 | raw |
| PS-TOOL-AVAIL-stability-UA 3 | PARTLY — true of the cited terms page (no "Stripe", card-country or "Ukrain"/"sanction" match); the statement claims it for all Stability publications | ST-2 | raw (keyword) |
| PS-TOOL-AVAIL-openai-UA 1 | CONFIRMED | OA-1 | raw |
| PS-TOOL-AVAIL-openai-UA 2 | CONFIRMED | OA-1 | raw |
| PS-TOOL-AVAIL-openai-UA 3 | PARTLY — describes the producer's search, which cannot be re-read; platform.openai.com/docs/ not opened by me; the help-center page I read also names no exceptions | OA-3 | raw |
| PS-PAYPROV-payoneer-UA 1 | CONFIRMED (sections "What businesses in Ukraine can use Payoneer", "How register account Payoneer") | PN-1 | raw |
| PS-PAYPROV-payoneer-UA 2 | CONFIRMED | PN-2 | raw |
| PS-PAYPROV-payoneer-UA 3 | CONFIRMED | PN-3 | raw |
| PS-PAYPROV-payoneer-UA 4 | CONFIRMED | PN-5 | raw |
| PS-PAYPROV-payoneer-UA 5 | CONFIRMED ("apply these sanctions to the entire population of these regions") | PN-5 | raw |
| PS-PAYPROV-payoneer-UA 6 | CONFIRMED | PN-6 | raw |

## criteria
1. Each question answered YES / NO / UNCLEAR with quoted primary evidence, URL, page date and access date — **NOT MET**. Five verdicts follow from the evidence (OQ3, OQ6, OQ8, OQ9 UNCLEAR; OQ10 YES). OQ2 "YES" does not (FND-1). URLs for PP-1/PP-2 are not PayPal's public pages and page dates are wrong on at least seven rows (FND-2, FND-4).
2. Facts for register, one per row, with key, statement, source URL, page date, TTL — **NOT MET** in part. Keys follow the brief and DR-0027, one statement per row, TTL 90 d given. But rows paypal 1–4 carry unreachable source hosts and "n/s" where the page shows a date (FND-2); stability 1–2 carry "n/s" where the page shows a date (FND-4); three rows state a universal negative or a search result that no single source supports (FND-8); paypal 5's TTL outlives the provider's stated end date (FND-6).
3. Contradictions and gaps listed with pages checked — **NOT MET**. The list is otherwise full and accurate (BFL credit-expiry conflict and the Vecteezy threshold difference both check out), but it omits the one contradiction that decides OQ2: PayPal's own Ukraine help article, linked from the sentence the producer quotes in PP-3 (FND-1).
4. Criteria and self-check block at the end (AM-0001) — **MET**.

Other checks: scope respected (no Magnific, nothing re-litigated from A-0006 r2); no sign-in or account creation claimed; packet format per P-RES§4.1 and L3§2 is complete; no secrets; L6 and K§13 raise nothing. P-RES§1.1 (no recommendation): implication 2's "strongest … evidence among the researched payout providers" is a comparison of evidence, not a choice — acceptable; implication 1 overstates (FND-1).

## findings
FND-1 [Major] answer item 1; OQ2 verdict and "Interpretation"; contradictions 1–2; implication 1 · brief AC1 and AC3; P-RES§3.3; K§2.2 · The YES rests on a multi-market fee schedule that lists "Ukraine (UA)" among roughly a hundred markets; it is not a Ukraine-specific statement of what a Ukrainian account may do. PayPal's Ukraine-specific help article — linked from the very sentence quoted in PP-3 — describes the expanded services as friends-and-family P2P receipt plus withdrawal, "on a temporary basis through 31 December 2026", and says nothing about goods-and-services or business receipt. The Payouts rows are in a table headed "Sending PayPal Payouts" (the fee a UA-registered sender pays), which the report half-admits in gap 2 yet still counts toward YES. The report says current publications "overturn the earlier evidence gap" and that PayPal "can be treated as documented for commercial receipt"; neither follows. The two PayPal sources conflict and the report resolves the conflict silently instead of reporting it. Evidence: https://www.paypal.com/ua/cshelp/article/expansion-of-services-%7C-paypal-ukraine-help1003 (raw). The PayPal UA user agreement (https://www.paypal.com/ua/legalhub/paypal/useragreement-full, last updated 28 May 2026, keyword read) does not mention Ukraine at all. · Fix: state the verdict the evidence supports (UNCLEAR), add the help article and its end date to findings and to the contradictions list with both readings, and bring implication 1 into line.

FND-2 [Major] PP-1, PP-2; contradictions 1; register rows PS-PAYPROV-paypal-UA 1–4 · brief AC1 and AC2 (URL, page date); L6§5.1; DR-0022 · The cited hosts `partnermanager-migration.glb.paypal.com` and `pilot-payflowpro-edgemigration.payflow.edge.paypal.com` are not PayPal's public site; a cross-check cannot open them (fetch: robots-disallowed; browser: unapproved host). The same page is public at https://www.paypal.com/ua/business/paypal-business-fees and shows "Last Updated: 28, October 2026", while the report records "n/s". A register row must carry the URL actually checked and reachable. · Fix: cite the canonical URL and the date it shows; say in the method how the migration hosts were reached.

FND-3 [Minor] OQ3; SK-3; register row PS-PAYPROV-skrill-UA 3; open question 1 · P-RES§5.1; AM-0010; AM-0003 · The producer's UNCLEAR is honest for what it could read and is not a defect. My read of the unsubmitted sign-up page differs: the "Country of residence" field was pre-filled "Ukraine" with currency "EUR", and the page itself requested `/api/signup/countries?language=en&acceptable=true` and `/api/unified-onboarding/v1/registrations/countries/UA/currencies` (both 200; the second returned a currency list with default EUR). Limits: I did not open the dropdown; the country-list response was cut off in the log before the letter U; the pre-fill presumably follows the visiting device's location. This points to YES but is one observation, not a published statement. · Fix: record the cross-check observation with its limits; row 3 as written should not be registered.

FND-4 [Minor] PP-3, PP-4, ST-1, ST-2, register rows paypal 5, stability 1–2 · brief AC1 (page date); P-RES§3.2; AM-0010 · Page dates do not match the pages: consumer-fees page shows "Last Updated: 28, October 2026" (report: 28 September 2026); both Stability pages show "Effective: September 30, 2026" (report: n/s); the Ukraine personal-accounts PDF shows "June 30, 2026" (report: n/s; my read summary). A fetch tool returned the September date for the consumer-fees page in my session too, so the producer probably read a cached copy. · Fix: re-read dates from the live pages and mark any claim read through a fetch tool `read via summary` (AM-0002).

FND-5 [Minor] VZ-1, VZ-4; register rows ELIG-vecteezy 3–4 · brief constraint "quote the operative wording"; K§2.2 · (a) VZ-4's quote "except as otherwise prohibited by law" is not in the agreement; the text reads "or as otherwise prohibited by law". (b) The agreement's own text gives "Version 2.4, Effective date: 5 Aug 2025"; "August 4, 2025" comes from the attachment's file name. My read of the PDF is summary-only, so (b) needs a raw confirmation. · Fix: quote verbatim; give the date printed in the document and name the file-name date separately.

FND-6 [Minor] register row PS-PAYPROV-paypal-UA 5 (TTL 90 d) · L6§5.2; DR-0027 · PayPal's help article limits the Ukraine services and fee waivers to "through 31 December 2026"; a 90-day TTL from 2026-11-15 runs to 2027-02-13, past that date. · Fix: bound the TTL by the provider's stated end date.

FND-7 [Minor] OA-3; contradictions 11; register row openai 3 · brief Q5 ("any official OpenAI page"); AC3 · The search covered only the Developers and Platform domains. An official help-center page exists (https://help.openai.com/en/articles/5347006-openai-api-supported-countries-and-territories, "Updated: yesterday") with the same qualifier and no definition. The UNCLEAR verdict holds; the pages-checked list is incomplete. · Fix: add the help-center page(s) to the pages checked.

FND-8 [Minor] register rows bfl 3, stability 3, openai 3, skrill 3 · L6§5.1; DR-0013 · These rows assert a universal negative ("publishes no … rule") or a search/access outcome, each tied to a single URL. The quoted source can support only "the cited page contains no …". · Fix: scope each statement to the page(s) actually read, or list the pages.

FND-9 [Minor] ST-3 · brief AC1 (URL) · https://platform.stability.ai/docs/getting-started redirects (302) to https://docs.stability.ai/ , which lacks the quoted sentence; it sits at https://docs.stability.ai/getting-started. · Fix: cite the final URL.

FND-10 [Minor] method section; all rows · AM-0002; AM-0010 · The method says pages were opened "in a browser/fetch tool" without saying which rows were raw and which came through a fetch tool. Given FND-4, the distinction matters. · Fix: mark read mode per row.

FND-11 [Note] PS-AGENCY-PAYOUT-vecteezy-UA 3 · The written-authorization wording qualifies the ineligibility of accounts that share a payment account, not the uniqueness requirement. · Fix: align the statement with the sentence order of the clause.

FND-12 [Note] BF-3 · The help page shows only "Last updated 2 months ago"; the absolute date "August 27, 2026" is not visible text. · Fix: say where the absolute date was read (markup) or give the relative form.

FND-13 [Note] "facts for register" table · P-RES§4.1 · No scope column; scope is carried only by the "-UA" key suffix. · Fix: none needed if the orchestrator accepts the key as scope.

FND-14 [Note] for the orchestrator, outside this task · Stability's Terms and Privacy Policy now show "Effective: September 30, 2026"; BFL's developer terms say prepaid credits "expire twelve (12) months after purchase" while its help page says credits do not expire. Existing rows F-0073/F-0074 and any Stability licence row may need a look at their recorded dates.

## verdict
**FAIL** (L4§6.1) — 2 Major, 8 Minor, 4 Notes, no Critical. Five of six verdicts stand. OQ2 is the failure: the YES is not supported and the deciding contradiction is missing. Revision cycle 1 (L4§7.1).

## VERIFIED / UNVERIFIED recommendation (DR-0013, DR-0022, AM-0010)
Recommend **VERIFIED** (my quote from the original page supports the whole statement; raw read unless marked):
- PS-PAYPROV-payoneer-UA 1, 2, 3, 4, 5, 6 — whole key.
- PS-PAYPROV-skrill-UA 1, 2.
- PS-AGENCY-ELIG-vecteezy-UA 2.
- PS-TOOL-AVAIL-bfl-UA 1, 2.
- PS-TOOL-AVAIL-stability-UA 1, 2 — with page date corrected to Effective 2026-09-30 (a wrong date alone does not block, DR-0023).
- PS-TOOL-AVAIL-openai-UA 1, 2.
- PS-PAYPROV-paypal-UA 5 — with page date 2026-10-28 and TTL bounded at 2026-12-31 (FND-6).

Recommend **VERIFIED only if filed with the canonical URL** https://www.paypal.com/ua/business/paypal-business-fees and page date 2026-10-28 (DR-0022: the row must carry the URL actually checked); as written they are UNVERIFIED:
- PS-PAYPROV-paypal-UA 1, 2, 3, 4. These are fee-schedule facts only. Rows 3–4 concern fees for *sending* Payouts. None of the four may be read as "a Ukrainian account can receive commercial payments"; that conclusion stays UNVERIFIED and F-0069 should not be widened on this report.

Confirmed through a fetch tool only (PDF; verbatim wording returned, browser could not render it). I recommend **VERIFIED with the flag "A1 read via summary"** if the orchestrator accepts two independent provider reads; under a strict reading of AM-0010 they wait for a raw PDF read:
- PS-AGENCY-ELIG-vecteezy-UA 1; PS-AGENCY-TAX-vecteezy-UA 1, 2; PS-AGENCY-PAYOUT-vecteezy-UA 1, 2, 4, 5.

Recommend **UNVERIFIED**:
- PS-PAYPROV-skrill-UA 3 — contradicted by my read (FND-3).
- PS-AGENCY-ELIG-vecteezy-UA 3, 4 — absence claims, tool-reported only; document date in the statement uncertain (FND-5).
- PS-AGENCY-PAYOUT-vecteezy-UA 3 — exception misattached (FND-11).
- PS-AGENCY-PAYOUT-vecteezy-UA 6 — second half not seen.
- PS-TOOL-AVAIL-bfl-UA 3, PS-TOOL-AVAIL-stability-UA 3, PS-TOOL-AVAIL-openai-UA 3 — wider than any source read (FND-8).

By key (DR-0022, a grouped key is VERIFIED only when every statement is): only **PS-PAYPROV-payoneer-UA** is whole. All other keys need the split used in DR-0033/DR-0047 or wait for r2.

Verdicts for the decision sheet: OQ10 YES (outside Crimea, Donetsk, Luhansk) — confirmed. OQ3, OQ6 (Ukraine eligibility), OQ8, OQ9 — UNCLEAR confirmed, with new Skrill evidence pointing to YES. OQ2 — treat as UNCLEAR, not YES.

## rule-set feedback
- RS-CORE-03 / AM-0010: say how a PDF counts when the browser cannot render it and only a text-extracting fetch is possible — "raw" or "summary"?
- P-RES§4.1 has no place for the read mode per row; AM-0002 asks for it. A "read" column in the findings template would settle it.
- Research briefs could ask for the canonical public URL explicitly; this report cited internal-looking mirror hosts that no cross-check can open.
- L6§5.2 has no rule for a fact whose source states its own end date; a line "TTL never runs past a provider-stated end date" would cover FND-6.
- DR-0042/DR-0045 allow read-only scripts and passive network-log reads; they do not say whether re-requesting, by script, a public endpoint the page itself already loaded counts as reading. The session's permission layer refused it here.
=== END AUDIT ===
