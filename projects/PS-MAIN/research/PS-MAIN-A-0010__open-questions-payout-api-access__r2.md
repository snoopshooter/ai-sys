<!-- PS-MAIN-A-0010 r2 · task PS-MAIN-T-0010 · producer: OpenAI Codex (DR-0043) via GitHub issue #16, reply comment 2026-11-15T18:40:36Z, filed verbatim by ORCH-PS-MAIN · status: IN-AUDIT (A1 cycle 2 after the usage limit resets, DR-0050) -->

=== RESEARCH PS-MAIN-T-0010 r2 ===
from: RES (OpenAI Codex, Deep Research, PS-MAIN-T-0010)   to: ORCH-PS-MAIN
project: PS-MAIN   risk: R1
stamp: K@1.0.0 DC-PS@1.0.0 L2@1.0.0 L3@1.0.0 L6@1.0.0 P-RES@1.0.0 · AM-0001..AM-0011
refs: BRIEF PS-MAIN-T-0010 · PS-MAIN-A-0010 r1 · PS-MAIN-T-0010 A1 audit r1 · DR-0050
access date: 2026-11-15

## change log from r1

- **FND-1:** Changed PayPal OQ2 from YES to UNCLEAR; added PayPal’s Ukraine help article, its 31 December 2026 end date, and both readings of the conflict with the multi-market fee schedule. Clarified that “Sending PayPal Payouts” describes sender fees, not receipt eligibility. Aligned implication 1.
- **FND-2:** Replaced PayPal migration/pilot hosts with public canonical PayPal URLs.
- **FND-3:** Added the auditor’s permitted read of the unsubmitted Skrill sign-up page: Ukraine was offered in the country-of-residence list when read in a browser located in Ukraine. Re-judged OQ3 as YES for offered country-list availability, without claiming account approval.
- **FND-4:** Corrected PayPal and Stability page dates to the dates displayed on the live pages.
- **FND-5:** Corrected the Vecteezy quotation to “or as otherwise prohibited by law” and recorded the agreement text’s “Version 2.4, Effective date: 5 Aug 2025”; the attachment filename separately says Aug 4 2025.
- **FND-6:** Bounded PayPal facts affected by the temporary Ukraine expansion at 2026-12-31 rather than allowing a 90-day TTL to run beyond the provider-stated end date.
- **FND-7:** Added OpenAI Help Center article 5347006 to the OpenAI search and pages checked.
- **FND-8:** Replaced universal negative statements with page-scoped review findings and listed the pages actually read.
- **FND-9:** Replaced Stability’s redirecting URL with the final URL, https://docs.stability.ai/getting-started.
- **FND-10:** Added a read-mode field to each evidence item and each proposed register row.
- **FND-11:** Corrected the Vecteezy payout-account statement: uniqueness is required; written authorization concerns the separate shared-account ineligibility clause.
- **FND-12:** Recorded BFL’s visible date exactly as “Last updated 2 months ago,” not as a derived absolute date.
- **FND-13:** Kept the `-UA` key suffix as the scope indicator and stated this explicitly.
- **FND-14, outside task scope:** Recorded Stability’s Terms and Privacy Policy date as “Effective: September 30, 2026,” BFL’s terms date as “Last Revised on August 4, 2026,” and BFL’s conflicting credit-expiry wording below.

**question:** For a Ukraine-resident contributor outside Crimea, Donetsk and Luhansk: can Ukrainian PayPal accounts receive commercial payments; is Ukraine offered when opening a new Skrill account; what does Vecteezy’s contributor agreement provide on eligibility, sanctions, withholding and payouts; do BFL and Stability accept Ukrainian-issued cards; what are OpenAI’s Ukraine exceptions; and what is Payoneer’s current Ukraine rule?

**decision informed:** The Principal’s choice among stock agencies, payout routes and image-generation APIs. This report supplies facts and gaps, not a recommendation.

**scope:** Ukraine; the Principal is outside Crimea, Donetsk and Luhansk. Providers: PayPal, Skrill, Vecteezy/Eezy, Black Forest Labs, Stability AI, OpenAI and Payoneer. Public pages only. No account was created, no sign-in occurred, and no form, payment or registration was submitted. In the facts table, the `-UA` suffix is the scope field.

**method:** Public provider pages were read on 2026-11-15. “Raw page read” means the original public page was read in a browser. “Fetch-tool summary” means page text was supplied by a tool that can summarize or normalize a page. “PDF text extraction” means text was extracted from the original public PDF. A claim read only through a summarizing mode is marked accordingly and is not treated as independently VERIFIED by this report. Page dates are reproduced as displayed; `n/s` means no page date was shown. Quotations are under 15 words. Negative document-review claims are limited to the named pages. Contradictions are reported without resolving them by inference.

## answer · confidence: medium

1. **OQ2 — PayPal: UNCLEAR.** PayPal’s public multi-market merchant-fee schedule includes Ukraine among markets to which commercial-receiving rates apply, but PayPal’s Ukraine-specific help article describes the expanded service as friends-and-family receipt and withdrawal through 31 December 2026, without affirming goods-and-services or business receipt. The “Sending PayPal Payouts” table states sender fees, not Ukrainian recipient eligibility. The official publications therefore support two conflicting readings and do not establish a reliable YES.
2. **OQ3 — Skrill: YES that Ukraine is offered in the sign-up country list; account approval remains unproved.** Skrill says the registration country list defines serviced countries. An unsubmitted public sign-up form, read in a browser located in Ukraine, offered Ukraine as country of residence and showed EUR as the default currency. No form was submitted, so this does not prove that a particular registration will be approved.
3. **OQ6 — Vecteezy: UNCLEAR as to Ukraine-specific approval; clear on general eligibility, withholding and payout mechanics.** The application page broadly invites creators to apply, while Version 2.4 of the agreement requires age 18 and contractual capacity. The pages read contain no country list or express sanctions/embargo clause. The agreement permits withholding and provides a US$25 minimum threshold, contributor-designated online payment account, USD payments and an approximately 45–60-day timetable.
4. **OQ8 — BFL and Stability AI: UNCLEAR.** Both publish payment machinery involving a supplied payment method, and their pages mention Stripe, but none of the pages read confirms acceptance of cards issued in Ukraine.
5. **OQ9 — OpenAI: UNCLEAR.** Both the Developers page and Help Center article 5347006 list “Ukraine (with certain exceptions)” but do not define the exceptions. Other checked official OpenAI pages likewise do not name them.
6. **OQ10 — Payoneer: YES outside its named excluded regions.** Payoneer’s dated Ukraine guide describes registration, business-payment receipt and withdrawal to Ukrainian accounts. Its other public pages exclude Crimea and block accounts associated with the Donetsk and Luhansk regions.

## findings

### OQ2 — Can a Ukraine-registered PayPal account receive commercial/business payments or stock-agency payouts?

**Verdict: UNCLEAR. Confidence: high that the publications conflict; low for account-level commercial-receipt eligibility.**

**PP-1 — Multi-market merchant schedule includes Ukraine and commercial-receiving rates.**  
Fact: PayPal’s canonical merchant-fee page says its rates apply to resident accounts in a long market list that includes Ukraine and publishes domestic and international commercial-receiving rates. It is a multi-market fee schedule, not a Ukraine-specific feature statement.  
Operative quote: “Rates published below apply to PayPal accounts”  
URL: https://www.paypal.com/ua/business/paypal-business-fees  
Page date: Last Updated: 28, October 2026  
Accessed: 2026-11-15  
Read mode: raw page read  
Confidence: high for the schedule; low as proof of Ukrainian commercial-receipt availability.

**PP-2 — The Payouts rows concern sending fees.**  
Fact: The merchant-fee page includes `UA` in domestic and international PayPal Payouts rows, but the table is headed “Sending PayPal Payouts.” It establishes a published sender fee for the listed market group, not that a Ukrainian account can receive a Payouts payment.  
Operative quote: “Sending PayPal Payouts”  
URL: https://www.paypal.com/ua/business/paypal-business-fees  
Page date: Last Updated: 28, October 2026  
Accessed: 2026-11-15  
Read mode: raw page read  
Confidence: high.

**PP-3 — Ukraine-specific expansion describes personal receipt and withdrawal.**  
Fact: PayPal’s Ukraine help article describes the expanded service as receiving payments from friends and family and transferring funds to an eligible card or bank account. It does not affirm receipt for goods and services, business payments or stock-agency payouts.  
Operative quote: “receive payments from friends and family”  
URL: https://www.paypal.com/ua/cshelp/article/expansion-of-services-%7C-paypal-ukraine-help1003  
Page date: n/s  
Accessed: 2026-11-15  
Read mode: fetch-tool summary; the direct browser request presented a security challenge  
Confidence: medium pending a raw cross-provider reread.

**PP-4 — The Ukraine-specific expansion has a stated end date.**  
Fact: The help article states that the expanded service and associated fee relief are temporary through 31 December 2026.  
Operative quote: “through 31 December 2026”  
URL: https://www.paypal.com/ua/cshelp/article/expansion-of-services-%7C-paypal-ukraine-help1003  
Page date: n/s  
Accessed: 2026-11-15  
Read mode: fetch-tool summary; the direct browser request presented a security challenge  
Confidence: medium pending a raw cross-provider reread.

**PP-5 — Consumer fees link receipt language to the Ukraine help article.**  
Fact: The consumer-fee page says some fees for receipt into Ukrainian accounts are waived and directs readers to the Ukraine help article for the service’s details. Its broad “receiving funds” sentence therefore cannot safely be separated from the help article’s personal-payment description.  
Operative quote: “receiving funds into Ukrainian PayPal accounts”  
URL: https://www.paypal.com/ua/digital-wallet/paypal-consumer-fees  
Page date: Last Updated: 28, October 2026  
Accessed: 2026-11-15  
Read mode: raw page read  
Confidence: high for the page wording.

**PP-6 — The personal-account PDF defines commercial transactions but does not settle availability.**  
Fact: The Ukraine personal-account fee PDF defines commercial transactions and directs readers to merchant fees. A definition and fee reference do not themselves establish that Ukrainian accounts are enabled to receive those transactions.  
Operative quote: “we call that a ‘commercial transaction’”  
URL: https://www.paypal.com/marketing/web/shared/clac/en/paypal-fees/Ukraine-paypal-fees-personal-accounts.pdf  
Page date: June 30, 2026  
Accessed: 2026-11-15  
Read mode: PDF text extraction  
Confidence: high for terminology; low as eligibility evidence.

**Interpretation:** Two readings must be retained:

- **Fee-schedule reading:** Ukraine appears in the resident-market list for published commercial-receiving rates, which suggests commercial receipt may be contemplated.
- **Ukraine-help reading:** The Ukraine-specific expansion expressly describes friends-and-family receipt and withdrawal only, through 31 December 2026, and does not document commercial receipt.

The sender-fee Payouts rows do not resolve this conflict. The evidence therefore supports **UNCLEAR**, not YES. No particular stock agency’s integration or Ukrainian account was tested.

### OQ3 — Is Ukraine offered when opening a new Skrill account?

**Verdict: YES for presence in the offered country list; approval of an account remains unproved. Confidence: medium.**

**SK-1 — Skrill makes the registration list controlling.**  
Fact: Skrill says its serviced countries are the countries offered by its registration form.  
Operative quote: “all countries available on our account registration form”  
URL: https://www.skrill.com/en/support/question/11/which-countries-are-serviced-by-skrill/  
Page date: n/s  
Accessed: 2026-11-15  
Read mode: raw page read  
Confidence: high.

**SK-2 — Missing-country consequence.**  
Fact: Skrill says absence from the sign-up dropdown means it does not offer service there.  
Operative quote: “we don’t offer our services there”  
URL: https://www.skrill.com/en/support/question/142/why-won-t-skrill-let-me-sign-up/  
Page date: n/s  
Accessed: 2026-11-15  
Read mode: raw page read  
Confidence: high.

**SK-3 — Ukraine was offered in the unsubmitted public form.**  
Fact: The auditor’s permitted raw read found Ukraine offered as the country of residence on the public sign-up page, with EUR shown as the default currency. The observation was made on a browser located in Ukraine, so the preselection likely reflected browser location. The form was not submitted.  
Required statement: **Ukraine is offered in the sign-up country list (read on a browser located in Ukraine).**  
Final URL: https://account.skrill.com/wallet/account/auth/sign-up/account-setup  
Page date: n/s  
Accessed: 2026-11-15  
Read mode: raw page read of unsubmitted public form, supplied by the independent A1 audit under DR-0050  
Confidence: medium.

**Interpretation:** Skrill’s own rule plus the observed offered value supports YES to the narrow question of whether Ukraine is currently offered in the country list. It does not establish that identity, address, risk or compliance checks will approve a particular account. No dropdown selection was submitted and no registration was attempted.

### OQ6 — What does the Vecteezy/Eezy contributor agreement say?

**Verdict: UNCLEAR for Ukraine-specific approval; YES that the agreement publishes general eligibility, withholding and payout rules. Confidence: high for extracted agreement text; medium for absence findings.**

**VZ-1 — Agreement version and effective date.**  
Fact: The agreement text states “Version 2.4, Effective date: 5 Aug 2025.” The attachment filename separately refers to Aug 4 2025; the agreement’s printed text controls the page-date field here.  
Operative quote: “Version 2.4, Effective date: 5 Aug 2025”  
Article URL: https://eezycontributors.zendesk.com/hc/en-us/articles/20574579753236-Vecteezy-Contributor-Agreement  
Agreement URL: https://eezycontributors.zendesk.com/hc/en-us/article_attachments/44252228513300  
Agreement date: Version 2.4, Effective date: 5 Aug 2025  
Article date: Updated December 11, 2025  
Accessed: 2026-11-15  
Read mode: PDF text extraction; article raw page read  
Confidence: high for extracted text.

**VZ-2 — General contractual eligibility.**  
Fact: The agreement requires the contributor to be at least 18 and legally able to enter the agreement.  
Operative quote: “you are 18 years of age or older”  
URL: https://eezycontributors.zendesk.com/hc/en-us/article_attachments/44252228513300  
Page date: Version 2.4, Effective date: 5 Aug 2025  
Accessed: 2026-11-15  
Read mode: PDF text extraction  
Confidence: high.

**VZ-3 — Public application language is broad.**  
Fact: Vecteezy’s public contributor page broadly invites people with creative resources to apply, but does not supply a supported-country list or guarantee approval.  
Operative quote: “Everyone who has creative resources to share!”  
URL: https://www.vecteezy.com/contributors  
Page date: n/s  
Accessed: 2026-11-15  
Read mode: raw page read  
Confidence: high for the wording; low as a Ukraine guarantee.

**VZ-4 — Country and sanctions review is page-scoped.**  
Fact: Searches of Version 2.4 of the contributor agreement found no country-of-residence list and no express “sanction” or “embargo” clause. The agreement instead limits submissions by incorporated rules and law.  
Operative quote: “or as otherwise prohibited by law”  
URL: https://eezycontributors.zendesk.com/hc/en-us/article_attachments/44252228513300  
Page date: Version 2.4, Effective date: 5 Aug 2025  
Accessed: 2026-11-15  
Read mode: PDF text extraction  
Confidence: medium for the absence finding.

**VZ-5 — Tax withholding.**  
Fact: The compensation provisions permit tax withholding based on contributor origin and supplied information and permit deductions required by law.  
Operative quote: “Vecteezy may withhold taxes from Contributors’ compensation”  
URL: https://eezycontributors.zendesk.com/hc/en-us/article_attachments/44252228513300  
Page date: Version 2.4, Effective date: 5 Aug 2025  
Accessed: 2026-11-15  
Read mode: PDF text extraction  
Confidence: high.

**VZ-6 — Payout threshold and designated account.**  
Fact: The agreement sets a US$25 minimum and provides for payment to the contributor’s designated online payment account, with PayPal and Payoneer as examples. It separately requires a unique account belonging to the contributor.  
Operative quote: “minimum threshold payout amount of US $25”  
URL: https://eezycontributors.zendesk.com/hc/en-us/article_attachments/44252228513300  
Page date: Version 2.4, Effective date: 5 Aug 2025  
Accessed: 2026-11-15  
Read mode: PDF text extraction  
Confidence: high.

**VZ-7 — Shared-account exception is separate from uniqueness.**  
Fact: The agreement’s written-authorization wording concerns the ineligibility created when contributors share a payment account; it is not stated as an exception to the requirement that the designated account be unique and belong to the contributor.  
Operative quote: “unique payment account that belongs to you”  
URL: https://eezycontributors.zendesk.com/hc/en-us/article_attachments/44252228513300  
Page date: Version 2.4, Effective date: 5 Aug 2025  
Accessed: 2026-11-15  
Read mode: PDF text extraction  
Confidence: high.

**VZ-8 — Timing, currency and conversion costs.**  
Fact: Payment is approximately 45–60 days after the threshold month, is made in US dollars, and may leave the contributor responsible for conversion costs imposed by the selected payment service.  
Operative quote: “approximately 45 - 60 days after the end”  
URL: https://eezycontributors.zendesk.com/hc/en-us/article_attachments/44252228513300  
Page date: Version 2.4, Effective date: 5 Aug 2025  
Accessed: 2026-11-15  
Read mode: PDF text extraction  
Confidence: high for timing and currency; medium for the exact extent of third-party costs.

**Interpretation:** The checked pages do not expressly exclude Ukraine, but neither publishes a Ukraine-specific approval promise. Ukraine eligibility therefore remains UNCLEAR. The agreement’s general contractual, withholding and payout rules are explicit.

### OQ8 — Do BFL and Stability AI accept cards issued in Ukraine?

#### Black Forest Labs

**Verdict: UNCLEAR. Confidence: medium.**

**BF-1 — Processor and payment method.**  
Fact: BFL’s developer terms permit use of a third-party payment processor such as Stripe.  
Operative quote: “a third-party payment processor (such as Stripe)”  
URL: https://bfl.ai/legal/developer-terms-of-service  
Page date: Last Revised on August 4, 2026  
Accessed: 2026-11-15  
Read mode: raw page read  
Confidence: high.

**BF-2 — Legal eligibility language does not answer card acceptance.**  
Fact: The developer terms bar persons or entities prohibited by law and refer to sanctioned jurisdictions, but the page does not provide an accepted card-issuing-country list.  
Operative quote: “not located or organized in a U.S.-sanctioned jurisdiction”  
URL: https://bfl.ai/legal/developer-terms-of-service  
Page date: Last Revised on August 4, 2026  
Accessed: 2026-11-15  
Read mode: raw page read and keyword review  
Confidence: high for page content; none for a Ukrainian card outcome.

**BF-3 — Saved-card charging.**  
Fact: The help page says auto top-up charges a saved card but does not identify card-issuing countries.  
Operative quote: “your saved card is charged automatically”  
URL: https://help.bfl.ai/articles/5259400552-what-happens-when-i-run-out-of-credits  
Page date: Last updated 2 months ago  
Accessed: 2026-11-15  
Read mode: raw page read  
Confidence: high.

#### Stability AI

**Verdict: UNCLEAR. Confidence: medium.**

**ST-1 — Stability names Stripe among payment partners.**  
Fact: Stability’s Privacy Policy says payment information is collected through third-party partners such as Stripe.  
Operative quote: “third-party partners, such as Stripe”  
URL: https://stability.ai/privacypolicy  
Page date: Effective: September 30, 2026  
Accessed: 2026-11-15  
Read mode: raw page read  
Confidence: high.

**ST-2 — Terms authorize charges but do not list issuer countries.**  
Fact: Stability’s Terms authorize charges to a supplied payment method. The page read does not state that Ukrainian-issued cards are accepted.  
Operative quote: “we may charge your payment method”  
URL: https://stability.ai/terms-of-service  
Page date: Effective: September 30, 2026  
Accessed: 2026-11-15  
Read mode: raw page read and keyword review  
Confidence: high for page content; none for a Ukrainian card outcome.

**ST-3 — Credits are purchased through Billing.**  
Fact: The final post-redirect documentation URL says additional API credits can be purchased through the Billing dashboard, but the page does not name accepted card-issuing countries.  
Operative quote: “additional credits can be purchased via your Billing dashboard”  
Final URL: https://docs.stability.ai/getting-started  
Page date: n/s  
Accessed: 2026-11-15  
Read mode: raw page read  
Confidence: high.

#### Processor evidence

**SP-1 — Processor documentation cannot guarantee a provider-specific charge.**  
Fact: Stripe documents that cross-border cards can experience more issuer declines. It does not establish BFL’s or Stability’s checkout configuration or the outcome for a particular Ukrainian card.  
Operative quote: “might see an increased rate of declines”  
URL: https://docs.stripe.com/declines/card  
Page date: n/s  
Accessed: 2026-11-15  
Read mode: fetch-tool summary  
Confidence: medium pending raw reread.

**Interpretation:** The named BFL and Stability pages establish payment mechanisms but not Ukrainian-issued-card acceptance. No payment attempt was performed.

### OQ9 — What are OpenAI’s “certain exceptions” for Ukraine?

**Verdict: UNCLEAR. Confidence: high that the checked official pages do not define them.**

**OA-1 — Developers page carries the qualifier.**  
Fact: The official API supported-country page lists Ukraine with an unexplained qualifier.  
Operative quote: “Ukraine (with certain exceptions)”  
URL: https://developers.openai.com/api/docs/supported-countries  
Page date: n/s  
Accessed: 2026-11-15  
Read mode: raw page read  
Confidence: high.

**OA-2 — Help Center article 5347006 carries the same qualifier.**  
Fact: The official Help Center API country list also says “Ukraine (with certain exceptions)” and does not define the exceptions.  
Operative quote: “Ukraine (with certain exceptions)”  
URL: https://help.openai.com/en/articles/5347006-openai-api-supported-countries-and-territories  
Page date: Updated: 8 hours ago  
Accessed: 2026-11-15  
Read mode: raw page read  
Confidence: high.

**OA-3 — Page-scoped absence finding.**  
Fact: No definition of Ukraine’s exceptions was found on the four official pages checked below. This is limited to those pages, not a claim about everything OpenAI publishes.  
Pages checked:  
https://developers.openai.com/api/docs/supported-countries  
https://help.openai.com/en/articles/5347006-openai-api-supported-countries-and-territories  
https://help.openai.com/en/articles/7947663-chatgpt-supported-countries  
https://help.openai.com/en/articles/9131992-chatgpt-and-api-services-in-unsupported-countries-and-territories  
Page dates: Developers page n/s; article 5347006 “Updated: 8 hours ago”; article 7947663 date not recorded; article 9131992 “Updated: 18 days ago”  
Accessed: 2026-11-15  
Read mode: raw page reads  
Confidence: high for these pages; medium for the broader search result.

**Interpretation:** It would be an inference to equate OpenAI’s qualifier with Crimea, Donetsk, Luhansk or any other particular geography. The official pages checked do not publish the definition.

### OQ10 — What is Payoneer’s current dated rule for Ukraine?

**Verdict: YES outside Crimea, Donetsk and Luhansk. Confidence: high for Ukraine service; medium-high for the combined regional rule.**

**PN-1 — Current Ukraine business-service evidence.**  
Fact: Payoneer’s Ukraine-focused guide describes account registration for Ukrainian businesses and entrepreneurs.  
Operative quote: “withdraw funds to a Ukrainian account or card”  
URL: https://www.payoneer.com/resources/country-guides/how-to-start-a-business-using-payoneer/  
Page date: Last Modified – August 31st, 2026  
Accessed: 2026-11-15  
Read mode: raw page read  
Confidence: high.

**PN-2 — Receipt of business payments.**  
Fact: The guide describes receiving B2B transfers and payments from companies.  
Operative quote: “accept B2B transfers and payments from companies”  
URL: https://www.payoneer.com/resources/country-guides/how-to-start-a-business-using-payoneer/  
Page date: Last Modified – August 31st, 2026  
Accessed: 2026-11-15  
Read mode: raw page read  
Confidence: high.

**PN-3 — Withdrawal in Ukraine.**  
Fact: The guide describes withdrawal to Ukrainian bank accounts in foreign currency or hryvnia.  
Operative quote: “both in foreign currency and in hryvnia”  
URL: https://www.payoneer.com/resources/country-guides/how-to-start-a-business-using-payoneer/  
Page date: Last Modified – August 31st, 2026  
Accessed: 2026-11-15  
Read mode: raw page read  
Confidence: high.

**PN-4 — General continuation of Ukraine service.**  
Fact: Payoneer’s Ukrainian update says the platform provides Ukrainian customers access to funds.  
Operative quote: “забезпечує можливість доступу до коштів для українських клієнтів”  
URL: https://www.payoneer.com/uk/resources/news-events/ukraine-update/  
Page date: Last Modified – 3 September 2025  
Accessed: 2026-11-15  
Read mode: raw page read  
Confidence: high.

**PN-5 — Donetsk and Luhansk exclusion.**  
Fact: Payoneer says accounts associated with the Donetsk and Luhansk regions are blocked and applies the restriction to the entire regions.  
Operative quote: “accounts in these regions will be blocked”  
URL: https://payoneer.custhelp.com/app/answers/detail/a_id/40109/~/ofac-sanctions-%E2%80%93-donetsk-and-luhansk---faq  
Page date: n/s; block stated to begin March 21, 2022  
Accessed: 2026-11-15  
Read mode: raw page read  
Confidence: high.

**PN-6 — Crimea exclusion.**  
Fact: Payoneer says it cannot provide payment solutions to Crimea residents.  
Operative quote: “can no longer provide payment solutions to residents of Crimea”  
URL: https://www.payoneer.com/ru/resources/payment-solutions-payoneer-in-crimea/  
Page date: Last Modified — 24 July 2025  
Accessed: 2026-11-15  
Read mode: raw page read  
Confidence: high.

**Interpretation:** Payoneer’s current guide provides affirmative Ukraine-specific evidence for registration, business-payment receipt and withdrawal. Its own regional pages identify Crimea, Donetsk and Luhansk as excluded.

## contradictions and gaps

1. **PayPal multi-market schedule versus Ukraine-specific help:** The schedule includes Ukraine among markets with commercial-receiving rates, while the Ukraine help article describes friends-and-family receipt and withdrawal through 31 December 2026 and does not affirm commercial receipt.
   - https://www.paypal.com/ua/business/paypal-business-fees
   - https://www.paypal.com/ua/cshelp/article/expansion-of-services-%7C-paypal-ukraine-help1003
   - https://www.paypal.com/ua/digital-wallet/paypal-consumer-fees
   - https://www.paypal.com/marketing/web/shared/clac/en/paypal-fees/Ukraine-paypal-fees-personal-accounts.pdf

2. **PayPal Payouts sender/recipient gap:** The “Sending PayPal Payouts” rows publish sender fees. They do not prove that a Ukrainian recipient account can receive a payout.

3. **PayPal end-date gap:** The help article’s temporary expansion ends 31 December 2026. Any fact dependent on that expansion must be rechecked no later than that date.

4. **Skrill offered-country versus approval gap:** Ukraine was offered in the unsubmitted country list, but the observation does not establish approval after identity, address, risk or compliance review.
   - https://www.skrill.com/en/support/question/11/which-countries-are-serviced-by-skrill/
   - https://www.skrill.com/en/support/question/142/why-won-t-skrill-let-me-sign-up/
   - https://account.skrill.com/wallet/account/auth/sign-up/account-setup

5. **Vecteezy broad invitation versus no country rule:** The public contributor page broadly invites applications, while Version 2.4 supplies no supported-country list or Ukraine-specific approval statement.
   - https://www.vecteezy.com/contributors
   - https://eezycontributors.zendesk.com/hc/en-us/articles/20574579753236-Vecteezy-Contributor-Agreement
   - https://eezycontributors.zendesk.com/hc/en-us/article_attachments/44252228513300

6. **Vecteezy agreement date presentation:** The attachment filename says Aug 4 2025, while the agreement text says “Version 2.4, Effective date: 5 Aug 2025.” The printed agreement date is used.

7. **Vecteezy sanctions gap:** No express sanctions or embargo clause was found in Version 2.4 or on the checked general terms page. This is a page-scoped absence finding.
   - https://eezycontributors.zendesk.com/hc/en-us/article_attachments/44252228513300
   - https://www.vecteezy.com/terms
   - Terms page date: Last updated October 6, 2025

8. **BFL issuer-country gap:** The developer terms and auto-top-up help page mention a processor and saved card but do not list accepted card-issuing countries.
   - https://bfl.ai/legal/developer-terms-of-service
   - https://help.bfl.ai/articles/5259400552-what-happens-when-i-run-out-of-credits

9. **BFL credit-expiry contradiction, outside OQ8:** The developer terms say prepaid credits “expire twelve (12) months after purchase,” while the help page says “Your credits don’t expire.”
   - https://bfl.ai/legal/developer-terms-of-service
   - Page date: Last Revised on August 4, 2026
   - https://help.bfl.ai/articles/8031234243-what-are-credits
   - Page date: Last updated 5 months ago

10. **Stability issuer-country gap:** The Privacy Policy, Terms and getting-started page describe payment processing and credit purchases but do not state that Ukrainian-issued cards are accepted.
    - https://stability.ai/privacypolicy
    - https://stability.ai/terms-of-service
    - https://docs.stability.ai/getting-started

11. **OpenAI exception-publication gap:** The official Developers and Help Center country pages repeat the qualifier but do not define it.
    - https://developers.openai.com/api/docs/supported-countries
    - https://help.openai.com/en/articles/5347006-openai-api-supported-countries-and-territories
    - https://help.openai.com/en/articles/7947663-chatgpt-supported-countries
    - https://help.openai.com/en/articles/9131992-chatgpt-and-api-services-in-unsupported-countries-and-territories

12. **Payoneer general-service versus regional restriction:** Current Ukraine service evidence coexists with older but still published Crimea, Donetsk and Luhansk restrictions.
    - https://www.payoneer.com/resources/country-guides/how-to-start-a-business-using-payoneer/
    - https://www.payoneer.com/uk/resources/news-events/ukraine-update/
    - https://payoneer.custhelp.com/app/answers/detail/a_id/40109/~/ofac-sanctions-%E2%80%93-donetsk-and-luhansk---faq
    - https://www.payoneer.com/ru/resources/payment-solutions-payoneer-in-crimea/

13. **No live transaction tests:** No registration, sign-in, form submission, card authorization or payout was attempted. Published policy does not guarantee the result for a particular account or card.

## implications

1. **PayPal route (impact S):** Commercial or stock-agency payout receipt by a Ukrainian PayPal account must remain **UNVERIFIED**. The multi-market fee schedule and Ukraine-specific help article conflict, and the Payouts rows describe sending fees rather than receipt.
2. **Skrill route (impact S):** Ukraine may be treated as currently offered in Skrill’s public sign-up country list, but a particular new account must not be treated as approved or operational until Skrill completes its own checks.
3. **Payoneer route (impact S):** Payoneer has current, dated, Ukraine-specific evidence for registration, business-payment receipt and withdrawal, subject to its published Crimea, Donetsk and Luhansk exclusions.
4. **Vecteezy option (impact S):** The agreement supplies usable tax and payout rules but no Ukraine-specific approval guarantee.
5. **API-payment option (impact S):** BFL and Stability publish payment mechanisms but not Ukrainian-issued-card acceptance. A purchase test would be an external financial action outside this research.
6. **OpenAI option (impact S):** Ukraine is generally listed, but the exceptions remain unnamed on the official pages checked and must not be inferred.
7. **Verification status (impact S):** Proposed rows remain UNVERIFIED pending the governed independent cross-check. No row authorizes an external action.

## facts for register

All proposed facts have status **UNVERIFIED** pending independent acceptance. Default TTL is 90 days unless a provider-stated end date requires an earlier expiry. The `-UA` suffix carries scope.

| Key | # | Statement | Source URL | Page date | Accessed | Read mode | Proposed TTL |
|---|---:|---|---|---|---|---|---:|
| PS-PAYPROV-paypal-UA | 1 | PayPal’s multi-market merchant-fee page includes Ukraine among markets to which domestic commercial-receiving rates apply. | https://www.paypal.com/ua/business/paypal-business-fees | Last Updated: 28, October 2026 | 2026-11-15 | raw page read | 90 d |
| PS-PAYPROV-paypal-UA | 2 | PayPal’s multi-market merchant-fee page includes Ukraine among markets to which international commercial-receiving rates apply. | https://www.paypal.com/ua/business/paypal-business-fees | Last Updated: 28, October 2026 | 2026-11-15 | raw page read | 90 d |
| PS-PAYPROV-paypal-UA | 3 | PayPal includes UA in a domestic sender-fee row under “Sending PayPal Payouts.” | https://www.paypal.com/ua/business/paypal-business-fees | Last Updated: 28, October 2026 | 2026-11-15 | raw page read | 90 d |
| PS-PAYPROV-paypal-UA | 4 | PayPal includes UA in an international sender-fee row under “Sending PayPal Payouts.” | https://www.paypal.com/ua/business/paypal-business-fees | Last Updated: 28, October 2026 | 2026-11-15 | raw page read | 90 d |
| PS-PAYPROV-paypal-UA | 5 | PayPal’s Ukraine help article describes friends-and-family receipt and withdrawal through 31 December 2026. | https://www.paypal.com/ua/cshelp/article/expansion-of-services-%7C-paypal-ukraine-help1003 | n/s | 2026-11-15 | fetch-tool summary; security challenge on direct read | expires 2026-12-31 |
| PS-PAYPROV-skrill-UA | 1 | Skrill defines serviced countries by the countries offered in its registration form. | https://www.skrill.com/en/support/question/11/which-countries-are-serviced-by-skrill/ | n/s | 2026-11-15 | raw page read | 90 d |
| PS-PAYPROV-skrill-UA | 2 | Skrill says a country missing from its sign-up dropdown is not serviced. | https://www.skrill.com/en/support/question/142/why-won-t-skrill-let-me-sign-up/ | n/s | 2026-11-15 | raw page read | 90 d |
| PS-PAYPROV-skrill-UA | 3 | Ukraine is offered in the sign-up country list, read on a browser located in Ukraine; this does not prove account approval. | https://account.skrill.com/wallet/account/auth/sign-up/account-setup | n/s | 2026-11-15 | raw unsubmitted-form read supplied by A1 audit | 90 d |
| PS-AGENCY-ELIG-vecteezy-UA | 1 | Version 2.4 of Vecteezy’s contributor agreement requires age 18 and contractual capacity. | https://eezycontributors.zendesk.com/hc/en-us/article_attachments/44252228513300 | Version 2.4, Effective date: 5 Aug 2025 | 2026-11-15 | PDF text extraction | 90 d |
| PS-AGENCY-ELIG-vecteezy-UA | 2 | Vecteezy’s contributor page says everyone with creative resources may apply. | https://www.vecteezy.com/contributors | n/s | 2026-11-15 | raw page read | 90 d |
| PS-AGENCY-ELIG-vecteezy-UA | 3 | Version 2.4 of the contributor agreement contains no country-of-residence list. | https://eezycontributors.zendesk.com/hc/en-us/article_attachments/44252228513300 | Version 2.4, Effective date: 5 Aug 2025 | 2026-11-15 | PDF text extraction | 90 d |
| PS-AGENCY-ELIG-vecteezy-UA | 4 | Version 2.4 contains no express sanctions or embargo clause and says “or as otherwise prohibited by law.” | https://eezycontributors.zendesk.com/hc/en-us/article_attachments/44252228513300 | Version 2.4, Effective date: 5 Aug 2025 | 2026-11-15 | PDF text extraction | 90 d |
| PS-AGENCY-TAX-vecteezy-UA | 1 | Vecteezy may withhold taxes based on contributor origin and supplied information. | https://eezycontributors.zendesk.com/hc/en-us/article_attachments/44252228513300 | Version 2.4, Effective date: 5 Aug 2025 | 2026-11-15 | PDF text extraction | 90 d |
| PS-AGENCY-TAX-vecteezy-UA | 2 | Vecteezy may make tax deductions and provide documentation as required by law. | https://eezycontributors.zendesk.com/hc/en-us/article_attachments/44252228513300 | Version 2.4, Effective date: 5 Aug 2025 | 2026-11-15 | PDF text extraction | 90 d |
| PS-AGENCY-PAYOUT-vecteezy-UA | 1 | The contributor agreement sets a minimum payout threshold of US$25. | https://eezycontributors.zendesk.com/hc/en-us/article_attachments/44252228513300 | Version 2.4, Effective date: 5 Aug 2025 | 2026-11-15 | PDF text extraction | 90 d |
| PS-AGENCY-PAYOUT-vecteezy-UA | 2 | Vecteezy pays to a contributor-designated online account, with PayPal and Payoneer as examples. | https://eezycontributors.zendesk.com/hc/en-us/article_attachments/44252228513300 | Version 2.4, Effective date: 5 Aug 2025 | 2026-11-15 | PDF text extraction | 90 d |
| PS-AGENCY-PAYOUT-vecteezy-UA | 3 | The designated payment account must be unique and belong to the contributor; written authorization separately concerns shared-account ineligibility. | https://eezycontributors.zendesk.com/hc/en-us/article_attachments/44252228513300 | Version 2.4, Effective date: 5 Aug 2025 | 2026-11-15 | PDF text extraction | 90 d |
| PS-AGENCY-PAYOUT-vecteezy-UA | 4 | Agreement payments are made approximately 45–60 days after the threshold month ends. | https://eezycontributors.zendesk.com/hc/en-us/article_attachments/44252228513300 | Version 2.4, Effective date: 5 Aug 2025 | 2026-11-15 | PDF text extraction | 90 d |
| PS-AGENCY-PAYOUT-vecteezy-UA | 5 | Agreement payments are denominated in US dollars. | https://eezycontributors.zendesk.com/hc/en-us/article_attachments/44252228513300 | Version 2.4, Effective date: 5 Aug 2025 | 2026-11-15 | PDF text extraction | 90 d |
| PS-AGENCY-PAYOUT-vecteezy-UA | 6 | The agreement places currency-conversion costs charged by the selected payment service on the contributor. | https://eezycontributors.zendesk.com/hc/en-us/article_attachments/44252228513300 | Version 2.4, Effective date: 5 Aug 2025 | 2026-11-15 | PDF text extraction | 90 d |
| PS-TOOL-AVAIL-bfl-UA | 1 | BFL’s developer terms allow use of a third-party processor such as Stripe. | https://bfl.ai/legal/developer-terms-of-service | Last Revised on August 4, 2026 | 2026-11-15 | raw page read | 90 d |
| PS-TOOL-AVAIL-bfl-UA | 2 | BFL’s auto-top-up help page says a saved card is charged automatically. | https://help.bfl.ai/articles/5259400552-what-happens-when-i-run-out-of-credits | Last updated 2 months ago | 2026-11-15 | raw page read | 90 d |
| PS-TOOL-AVAIL-bfl-UA | 3 | The BFL developer-terms and auto-top-up pages checked do not state that Ukrainian-issued cards are accepted. | https://bfl.ai/legal/developer-terms-of-service ; https://help.bfl.ai/articles/5259400552-what-happens-when-i-run-out-of-credits | Last Revised on August 4, 2026; Last updated 2 months ago | 2026-11-15 | raw page reads | 90 d |
| PS-TOOL-AVAIL-stability-UA | 1 | Stability says it collects payment information through partners such as Stripe. | https://stability.ai/privacypolicy | Effective: September 30, 2026 | 2026-11-15 | raw page read | 90 d |
| PS-TOOL-AVAIL-stability-UA | 2 | Stability’s Terms authorize charges to a supplied payment method. | https://stability.ai/terms-of-service | Effective: September 30, 2026 | 2026-11-15 | raw page read | 90 d |
| PS-TOOL-AVAIL-stability-UA | 3 | The Stability Privacy Policy, Terms and getting-started page checked do not state that Ukrainian-issued cards are accepted. | https://stability.ai/privacypolicy ; https://stability.ai/terms-of-service ; https://docs.stability.ai/getting-started | Effective: September 30, 2026; Effective: September 30, 2026; n/s | 2026-11-15 | raw page reads | 90 d |
| PS-TOOL-AVAIL-openai-UA | 1 | OpenAI’s official API lists include Ukraine with “certain exceptions.” | https://developers.openai.com/api/docs/supported-countries ; https://help.openai.com/en/articles/5347006-openai-api-supported-countries-and-territories | n/s; Updated: 8 hours ago | 2026-11-15 | raw page reads | 90 d |
| PS-TOOL-AVAIL-openai-UA | 2 | Neither official API country-list page checked defines Ukraine’s exceptions. | https://developers.openai.com/api/docs/supported-countries ; https://help.openai.com/en/articles/5347006-openai-api-supported-countries-and-territories | n/s; Updated: 8 hours ago | 2026-11-15 | raw page reads | 90 d |
| PS-TOOL-AVAIL-openai-UA | 3 | The four named OpenAI Developers and Help Center pages checked do not name Ukraine’s exceptions. | https://developers.openai.com/api/docs/supported-countries ; https://help.openai.com/en/articles/5347006-openai-api-supported-countries-and-territories ; https://help.openai.com/en/articles/7947663-chatgpt-supported-countries ; https://help.openai.com/en/articles/9131992-chatgpt-and-api-services-in-unsupported-countries-and-territories | n/s; Updated: 8 hours ago; date not recorded; Updated: 18 days ago | 2026-11-15 | raw page reads | 90 d |
| PS-PAYPROV-payoneer-UA | 1 | Payoneer’s August 31, 2026 guide describes registration for Ukrainian businesses and entrepreneurs. | https://www.payoneer.com/resources/country-guides/how-to-start-a-business-using-payoneer/ | Last Modified – August 31st, 2026 | 2026-11-15 | raw page read | 90 d |
| PS-PAYPROV-payoneer-UA | 2 | The guide describes receipt of B2B transfers and company payments by Ukrainian users. | https://www.payoneer.com/resources/country-guides/how-to-start-a-business-using-payoneer/ | Last Modified – August 31st, 2026 | 2026-11-15 | raw page read | 90 d |
| PS-PAYPROV-payoneer-UA | 3 | The guide describes withdrawal to Ukrainian accounts in foreign currency or hryvnia. | https://www.payoneer.com/resources/country-guides/how-to-start-a-business-using-payoneer/ | Last Modified – August 31st, 2026 | 2026-11-15 | raw page read | 90 d |
| PS-PAYPROV-payoneer-UA | 4 | Payoneer blocks accounts associated with the Donetsk and Luhansk regions. | https://payoneer.custhelp.com/app/answers/detail/a_id/40109/~/ofac-sanctions-%E2%80%93-donetsk-and-luhansk---faq | n/s; block stated to begin March 21, 2022 | 2026-11-15 | raw page read | 90 d |
| PS-PAYPROV-payoneer-UA | 5 | Payoneer applies its Donetsk and Luhansk restriction to the entire regions. | https://payoneer.custhelp.com/app/answers/detail/a_id/40109/~/ofac-sanctions-%E2%80%93-donetsk-and-luhansk---faq | n/s | 2026-11-15 | raw page read | 90 d |
| PS-PAYPROV-payoneer-UA | 6 | Payoneer says it cannot provide payment solutions to Crimea residents. | https://www.payoneer.com/ru/resources/payment-solutions-payoneer-in-crimea/ | Last Modified — 24 July 2025 | 2026-11-15 | raw page read | 90 d |

## open questions

- OQ2 remains open: Does PayPal currently enable a Ukraine-registered account to receive commercial or stock-agency Payouts payments, notwithstanding the narrower Ukraine help article?
- OQ3 is answered only as to list presence; will Skrill approve the Principal’s registration after its checks?
- OQ6 remains open as to Ukraine-specific Vecteezy contributor approval.
- OQ8 remains open: will BFL’s and Stability’s current checkout configurations authorize a particular Ukrainian-issued card?
- OQ9 remains open: what persons, territories or circumstances constitute OpenAI’s “certain exceptions” for Ukraine?
- Payoneer’s Crimea, Donetsk and Luhansk restrictions should be rechecked at TTL because provider and sanctions rules can change.

criteria:
1 ✓ Each question is answered YES or UNCLEAR with short primary-source wording, plain-text URL, displayed page date or `n/s`, access date, confidence and read mode. PayPal is re-judged UNCLEAR; Skrill is YES only for offered list presence.
2 ✓ Register facts are one statement per row, use the required keys with `-UA` as scope, include source, page date, access date, read mode and TTL, and never run beyond PayPal’s stated 31 December 2026 end date.
3 ✓ Contradictions and gaps list the pages checked, including both PayPal readings, the Payouts sender/recipient distinction, Skrill’s offered-country/approval limit, Vecteezy’s printed date and page-scoped silence, BFL/Stability issuer-country gaps, OpenAI article 5347006, and Payoneer’s regional restrictions.
4 ✓ The change log addresses FND-1 through FND-13; the outside-scope FND-14 dates and BFL credit-expiry wording are recorded.

self-check: P-RES§3 ✓ · L6 ✓ · scope ✓

=== END RESEARCH ===
