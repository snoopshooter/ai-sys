<!-- PS-MAIN-A-0010 r1 · task PS-MAIN-T-0010 · producer: OpenAI Codex (DR-0043) via GitHub issue #12, reply comment 2026-11-15T18:04:04Z, filed verbatim by ORCH-PS-MAIN · status: IN-AUDIT (A1, DR-0043) -->

=== RESEARCH PS-MAIN-T-0010 r1 ===
from: RES (OpenAI Codex, Deep Research, PS-MAIN-T-0010)   to: ORCH-PS-MAIN
project: PS-MAIN   risk: R1
stamp: K@1.0.0 DC-PS@1.0.0 L2@1.0.0 L3@1.0.0 L6@1.0.0 P-RES@1.0.0 · AM-0001..AM-0011
refs: BRIEF PS-MAIN-T-0010 · PS-MAIN-A-0006 r2 · DR-0018 · DR-0019 · DR-0029 · DR-0034 · DR-0043

**question:** For a Ukraine-resident contributor outside Crimea, Donetsk and Luhansk: can Ukrainian PayPal accounts receive commercial payments; can a new Skrill account be opened; what does Vecteezy’s contributor agreement provide on eligibility, sanctions, withholding and payouts; do BFL and Stability accept Ukrainian-issued cards; what are OpenAI’s Ukraine exceptions; and what is Payoneer’s current Ukraine rule?

**decision informed:** The Principal’s choice among stock agencies and image-generation APIs. This report supplies facts and gaps, not a recommendation.

**scope:** Ukraine; Principal is not in Crimea, Donetsk or Luhansk per DR-0029. Providers: PayPal, Skrill, Vecteezy/Eezy, Black Forest Labs, Stability AI, OpenAI and Payoneer. Public pages only; no account was created, no sign-in occurred, and no form or payment was submitted.

**method:** Original public pages were opened in a browser/fetch tool on 2026-11-15. Searches were limited to the cited providers’ official domains and, where a provider expressly named its processor, that processor’s official documentation. Page date is the visible effective, revised, modified or updated date; `n/s` means no date was shown. Quotations are short extracts of operative wording. Conclusions based on the absence of wording are labelled as document-review findings, not affirmative promises by the provider.

## answer · confidence: medium

1. **OQ2 — PayPal: YES, with account-specific caveats.** PayPal’s current Ukraine merchant-fee publication expressly supplies rates for receiving commercial transactions and treats Ukraine (`UA`) as a PayPal Payouts market. This is materially stronger than the older humanitarian announcement limited to personal payments. It supports commercial and agency-payout receipt in principle, but does not guarantee that every Ukrainian account or every sender integration is eligible.
2. **OQ3 — Skrill: UNCLEAR.** Skrill says service is available only for countries present in the live registration dropdown. The public support page does not explicitly name Ukraine, and the dynamically rendered registration form did not expose its country values to the unauthenticated browser read. No account was created to test it.
3. **OQ6 — Vecteezy: UNCLEAR as to Ukraine-specific eligibility; clear on withholding and payout mechanics.** The public application page says everyone with creative resources may apply, while the agreement requires contractual capacity and age 18+. The agreement contains no country list or express sanctions/export clause. It permits tax withholding and provides a US$25 threshold, payment to a contributor-designated online account such as PayPal or Payoneer, payment in USD, and an approximately 45–60-day timetable.
4. **OQ8 — BFL and Stability AI: UNCLEAR.** Both identify third-party processing involving Stripe and both contemplate charging a supplied payment method, but neither publishes a rule saying that cards issued in Ukraine are accepted. Stripe documents cross-border card acceptance and issuer-dependent declines, not a guarantee for a particular provider or Ukrainian card.
5. **OQ9 — OpenAI: UNCLEAR.** Official OpenAI documentation lists “Ukraine (with certain exceptions)” but does not name the exceptions on that page, and no other official OpenAI Developers or Platform page found in the search names them. Treating them as particular sanctioned Ukrainian regions would be an inference, not a published OpenAI answer.
6. **OQ10 — Payoneer: YES outside its named excluded regions.** A Payoneer page modified 2026-08-31 expressly describes registration, receiving business payments, and withdrawal to Ukrainian bank accounts. Its Ukraine update says service continues for Ukrainian customers, while its regional pages exclude Crimea and block accounts associated with the Donetsk and Luhansk regions.

## findings

### OQ2 — Can a Ukraine-registered PayPal account receive commercial/business payments or stock-agency payouts?

**Verdict: YES, with account- and integration-specific caveats. Confidence: medium-high.**

**PP-1 — Commercial receiving is published for the Ukraine fee schedule.**  
Fact: PayPal’s Ukraine merchant-fee page defines commercial transactions and gives both domestic and international receiving rates. Ukraine falls within the page’s “all other markets” receiving rows rather than a send-only category.  
Operative quote: “Standard rate for receiving domestic transactions.”  
URL: https://partnermanager-migration.glb.paypal.com/ua/business/paypal-business-fees  
Page date: n/s  
Accessed: 2026-11-15  
Confidence: high for published product capability; medium for any particular account.

**PP-2 — Ukraine is expressly included in PayPal Payouts fee rows.**  
Fact: The same Ukraine merchant-fee publication describes PayPal Payouts, formerly Mass Pay, and includes `UA` in both the domestic and international Payouts fee table and fee-cap table.  
Operative quote: “PayPal Payouts (which includes the service formerly known as Mass Pay)”  
URL: https://pilot-payflowpro-edgemigration.payflow.edge.paypal.com/ua/business/paypal-business-fees  
Page date: n/s  
Accessed: 2026-11-15  
Confidence: high that PayPal publishes Payouts for the Ukrainian market; medium as proof that every agency’s sender configuration can pay every Ukrainian recipient.

**PP-3 — The current consumer page recognizes money received into Ukrainian accounts.**  
Fact: PayPal says some fees for money sent to or received into Ukrainian accounts remain waived until further notice, and separately defines commercial transactions.  
Operative quote: “receiving funds into Ukrainian PayPal accounts until further notice”  
URL: https://www.paypal.com/ua/digital-wallet/paypal-consumer-fees  
Page date: Last Updated 28 September 2026  
Accessed: 2026-11-15  
Confidence: medium-high.

**PP-4 — Ukraine-specific consumer terms distinguish selling/commercial transactions from personal payments.**  
Fact: The Ukraine consumer-fee PDF defines selling, requested-money receipts and other business payments as commercial transactions and directs users to merchant fees.  
Operative quote: “we call that a ‘commercial transaction’”  
URL: https://www.paypal.com/marketing/web/shared/clac/en/paypal-fees/Ukraine-paypal-fees-personal-accounts.pdf  
Page date: n/s  
Accessed: 2026-11-15  
Confidence: high for terminology, medium for account-level eligibility.

**Interpretation:** These current official publications overturn the earlier evidence gap created by PayPal’s 2022 humanitarian announcement, which addressed personal transfers. A Ukraine-registered PayPal account is no longer documented as send-only: PayPal now publishes Ukrainian commercial-receiving and Payouts terms. Nevertheless, a stock agency’s payment still depends on the agency’s PayPal integration, the sender’s markets, the recipient account type/status, compliance checks, and PayPal eligibility. No test payment was made.

### OQ3 — Is Ukraine available when opening a new Skrill account?

**Verdict: UNCLEAR. Confidence: low.**

**SK-1 — Skrill makes the registration dropdown controlling.**  
Fact: Skrill says that it services only the countries available in the live account-registration form.  
Operative quote: “all countries available on our account registration form”  
URL: https://www.skrill.com/en/support/question/11/  
Page date: n/s  
Accessed: 2026-11-15  
Confidence: high for the rule, none for whether Ukraine is currently in the dropdown.

**SK-2 — The jurisdiction table does not independently establish Ukraine availability.**  
Fact: Skrill lists EEA countries, US jurisdictions and a residual category described as other serviced countries, but it does not name Ukraine. The residual category remains circular because “serviced” is defined by the registration dropdown.  
Operative quote: “Any other serviced country”  
URL: https://www.skrill.com/en/support/question/11/  
Page date: n/s  
Accessed: 2026-11-15  
Confidence: high.

**SK-3 — The public registration route was checked without submission.**  
Fact: The registration URL loaded only a dynamically rendered account-setup shell in the available unauthenticated browser read; its country-option values were not exposed. No data was entered and no account was created.  
Final URL: https://account.skrill.com/wallet/account/auth/sign-up/account-setup  
Page date: n/s  
Accessed: 2026-11-15  
Confidence: high for the access result.

**SK-4 — Skrill confirms that absence from the dropdown means no service.**  
Fact: Its sign-up troubleshooting page says a user whose country is missing from the dropdown cannot register from that country.  
Operative quote: “this means we don’t offer our services there”  
URL: https://www.skrill.com/en/support/question/142/  
Page date: n/s  
Accessed: 2026-11-15  
Confidence: high for the rule.

**Interpretation:** There is no primary-source basis in the readable public material for either YES or NO. Ukraine is not expressly named as prohibited, but absence from a prohibition list is not proof that it is currently selectable. The answer remains UNCLEAR until Skrill publishes the dropdown values in readable form or an independent permitted browser cross-check can inspect the unsubmitted form.

### OQ6 — What does the Vecteezy/Eezy contributor agreement say?

**Verdict: UNCLEAR for Ukraine-specific eligibility; YES that the agreement publishes general eligibility, withholding and payout rules. Confidence: high for the agreement text, medium for Ukraine eligibility.**

**VZ-1 — Official agreement and version.**  
Fact: Eezy’s contributor help center links the current public PDF as the Vecteezy Contributor Agreement dated August 4, 2025. The help article was updated December 11, 2025.  
Operative quote: “Please download the attached file”  
Article URL: https://eezycontributors.zendesk.com/hc/en-us/articles/20574579753236-Vecteezy-Contributor-Agreement  
Agreement URL: https://eezycontributors.zendesk.com/hc/en-us/article_attachments/44252228513300  
Agreement date: August 4, 2025  
Article date: Updated December 11, 2025  
Accessed: 2026-11-15  
Confidence: high.

**VZ-2 — General contractual eligibility.**  
Fact: The agreement binds a person who accepts it during registration or uploads files and requires age 18 and legal capacity to contract.  
Operative quote: “you are 18 years of age or older”  
URL: https://eezycontributors.zendesk.com/hc/en-us/article_attachments/44252228513300  
Page date: August 4, 2025  
Accessed: 2026-11-15  
Confidence: high.

**VZ-3 — Public application eligibility is broad, but not a country list.**  
Fact: Vecteezy’s contributor page says anyone with creative resources may apply. It does not identify supported or excluded countries.  
Operative quote: “Everyone who has creative resources to share!”  
URL: https://www.vecteezy.com/contributors  
Page date: n/s  
Accessed: 2026-11-15  
Confidence: medium-high.

**VZ-4 — Country and sanctions wording.**  
Fact: A full-text review of the August 4, 2025 agreement found no country-of-residence list and no express “sanction,” “embargo” or export-control clause. The agreement instead requires compliance with law and incorporates Vecteezy’s License Agreement and Terms of Use. This is an absence finding, not an affirmative promise to serve every country.  
Operative quote: “except as otherwise prohibited by law”  
URL: https://eezycontributors.zendesk.com/hc/en-us/article_attachments/44252228513300  
Page date: August 4, 2025  
Accessed: 2026-11-15  
Confidence: medium-high.

**VZ-5 — Tax withholding.**  
Fact: The compensation section permits Vecteezy to withhold taxes based on contributor origin and supplied information and to make deductions required by law.  
Operative quote: “Vecteezy may withhold taxes from Contributors’ compensation”  
URL: https://eezycontributors.zendesk.com/hc/en-us/article_attachments/44252228513300  
Page date: August 4, 2025  
Accessed: 2026-11-15  
Confidence: high.

**VZ-6 — Payout threshold and account.**  
Fact: The agreement requires accrued compensation to reach US$25 and says Vecteezy pays into the contributor’s designated online payment account, giving PayPal and Payoneer as examples. The payment account must belong uniquely to the contributor.  
Operative quote: “minimum threshold payout amount of US $25”  
URL: https://eezycontributors.zendesk.com/hc/en-us/article_attachments/44252228513300  
Page date: August 4, 2025  
Accessed: 2026-11-15  
Confidence: high.

**VZ-7 — Timing, currency and conversion costs.**  
Fact: Payment is approximately 45–60 days after the end of the threshold month, in US dollars. The contributor bears conversion costs and the financial institution controls its rate and fees.  
Operative quote: “approximately 45 - 60 days after the end of the month”  
URL: https://eezycontributors.zendesk.com/hc/en-us/article_attachments/44252228513300  
Page date: August 4, 2025  
Accessed: 2026-11-15  
Confidence: high.

**VZ-8 — Compensation may be retained after termination for breach.**  
Fact: If Vecteezy terminates an account for breach, it may retain unpaid accrued compensation as liquidated damages. Otherwise, the agreement says compensation continues for licenses issued during the post-termination removal period.  
Operative quote: “may retain all accrued compensation not yet paid”  
URL: https://eezycontributors.zendesk.com/hc/en-us/article_attachments/44252228513300  
Page date: August 4, 2025  
Accessed: 2026-11-15  
Confidence: high.

**Interpretation:** The agreement does not expressly exclude Ukraine, and the public contributor page uses universal application language. However, because neither source publishes a country list or Ukraine-specific service confirmation, the Ukraine eligibility conclusion remains UNCLEAR rather than inferred YES. The tax and payout provisions themselves are explicit.

### OQ8 — Do BFL and Stability AI accept cards issued in Ukraine?

#### Black Forest Labs

**Verdict: UNCLEAR. Confidence: medium.**

**BF-1 — Processor and payment method.**  
Fact: BFL’s developer terms say it may use a third-party processor such as Stripe and may charge the payment method attached to the account.  
Operative quote: “a third-party payment processor (such as Stripe)”  
URL: https://bfl.ai/legal/developer-terms-of-service  
Page date: Last Revised August 4, 2026  
Accessed: 2026-11-15  
Confidence: high.

**BF-2 — Eligibility is legal/sanctions based, not card-issuer based.**  
Fact: BFL permits an account if the user can contract and is not barred by applicable law, giving sanctioned persons and sanctioned jurisdictions as examples. It publishes no card-issuance-country list.  
Operative quote: “not located or organized in a U.S.-sanctioned jurisdiction”  
URL: https://bfl.ai/legal/developer-terms-of-service  
Page date: Last Revised August 4, 2026  
Accessed: 2026-11-15  
Confidence: high for the terms; medium for practical availability.

**BF-3 — BFL stores a card for automatic top-up.**  
Fact: BFL’s help center says auto top-up charges a saved card when the balance reaches a chosen threshold, but does not identify accepted card brands or card-issuing countries.  
Operative quote: “your saved card is charged automatically”  
URL: https://help.bfl.ai/articles/5259400552-what-happens-when-i-run-out-of-credits  
Page date: Last updated August 27, 2026  
Accessed: 2026-11-15  
Confidence: high.

#### Stability AI

**Verdict: UNCLEAR. Confidence: medium.**

**ST-1 — Stability uses Stripe among its payment partners.**  
Fact: Stability’s privacy policy says payment information is collected through third-party partners such as Stripe.  
Operative quote: “third-party partners, such as Stripe”  
URL: https://stability.ai/privacypolicy  
Page date: n/s  
Accessed: 2026-11-15  
Confidence: high.

**ST-2 — Terms authorize charges but give no issuer-country list.**  
Fact: Stability requires accurate billing information and authorizes charges to the provided payment method, but does not state which card brands or issuing countries are accepted for API-credit purchases.  
Operative quote: “we may charge your payment method”  
URL: https://stability.ai/terms-of-service  
Page date: n/s  
Accessed: 2026-11-15  
Confidence: high.

**ST-3 — API credits are purchased in the billing dashboard.**  
Fact: The developer documentation says API credits can be bought after free credits are depleted, but the public page does not specify Ukrainian cards.  
Operative quote: “additional credits can be purchased via your Billing dashboard”  
URL: https://platform.stability.ai/docs/getting-started  
Page date: n/s  
Accessed: 2026-11-15  
Confidence: high.

#### Processor evidence

**SP-1 — Stripe supports cross-border cards but cannot guarantee a specific charge.**  
Fact: Stripe documents card acceptance and cross-border issuer treatment. It also warns that issuers can restrict foreign purchases and that cross-border cards can have increased decline rates. This establishes technical possibility, not provider-specific acceptance.  
Operative quote: “might see an increased rate of declines”  
URL: https://docs.stripe.com/declines/card  
Page date: n/s  
Accessed: 2026-11-15  
Confidence: high.

**Interpretation:** Neither provider’s public documentation promises acceptance of cards issued in Ukraine. Stripe’s documentation cannot turn that silence into YES because BFL/Stability may configure restrictions and any issuing bank may decline an international or recurring transaction. A real payment attempt would be an external financial action and was not performed.

### OQ9 — What are OpenAI’s “certain exceptions” for Ukraine?

**Verdict: UNCLEAR. Confidence: high that the public official page does not name them.**

**OA-1 — Ukraine is supported with an unexplained qualifier.**  
Fact: The official OpenAI API country list includes Ukraine but adds a qualifier.  
Operative quote: “Ukraine (with certain exceptions)”  
URL: https://developers.openai.com/api/docs/supported-countries  
Page date: n/s  
Accessed: 2026-11-15  
Confidence: high.

**OA-2 — Consequence of being outside the published list.**  
Fact: The page says access from outside supported countries or territories can lead to blocking or suspension, making the unnamed exception operationally significant.  
Operative quote: “may result in your account being blocked or suspended”  
URL: https://developers.openai.com/api/docs/supported-countries  
Page date: n/s  
Accessed: 2026-11-15  
Confidence: high.

**OA-3 — No official naming page found.**  
Fact: Searches on the permitted official OpenAI Developers and Platform domains for Ukraine, “certain exceptions,” supported countries, regions and territories returned the country-list page but no official page defining the exceptions.  
Pages checked:  
https://developers.openai.com/api/docs/supported-countries  
https://platform.openai.com/docs/  
Page dates: n/s  
Accessed: 2026-11-15  
Confidence: medium-high because absence can change.

**Interpretation:** US sanctions or export-control rules may explain some or all of the qualifier, but OpenAI does not say so on the checked official pages. Naming Crimea, Donetsk or Luhansk as OpenAI’s exceptions would therefore be an unsupported inference. The only verified answer is that Ukraine is generally listed and the exceptions are not publicly named on the official pages found.

### OQ10 — What is Payoneer’s current dated rule for Ukraine?

**Verdict: YES outside Crimea, Donetsk and Luhansk. Confidence: high for Ukraine service; medium-high for the combined regional rule.**

**PN-1 — Current dated Ukraine business-service evidence.**  
Fact: Payoneer’s Ukraine-focused business guide expressly says Ukrainian entrepreneurs, companies, freelancers and agencies can register, receive payments and withdraw to Ukrainian accounts.  
Operative quote: “withdraw funds to a Ukrainian account or card”  
URL: https://www.payoneer.com/resources/country-guides/how-to-start-a-business-using-payoneer/  
Page date: Last Modified August 31, 2026  
Accessed: 2026-11-15  
Confidence: high.

**PN-2 — Payment receipt from clients and marketplaces.**  
Fact: The same guide describes receiving money from international customers, marketplace integrations, local receiving details and payment requests.  
Operative quote: “Ability to accept B2B transfers and payments from companies”  
URL: https://www.payoneer.com/resources/country-guides/how-to-start-a-business-using-payoneer/  
Page date: Last Modified August 31, 2026  
Accessed: 2026-11-15  
Confidence: high.

**PN-3 — Current withdrawal to a Ukrainian bank.**  
Fact: The guide says funds can be withdrawn to a Ukrainian bank account in foreign currency or hryvnia after verification.  
Operative quote: “withdrawn to a bank account in Ukraine”  
URL: https://www.payoneer.com/resources/country-guides/how-to-start-a-business-using-payoneer/  
Page date: Last Modified August 31, 2026  
Accessed: 2026-11-15  
Confidence: high.

**PN-4 — Payoneer’s Ukraine update continues service generally.**  
Fact: Payoneer’s Ukrainian update says the platform gives Ukrainian customers access to funds and separately identifies regional blocks.  
Operative quote: “забезпечує можливість доступу до коштів для українських клієнтів”  
English rendering: provides Ukrainian customers with the ability to access funds.  
URL: https://www.payoneer.com/uk/resources/news-events/ukraine-update/  
Page date: Last Modified September 3, 2025  
Accessed: 2026-11-15  
Confidence: high.

**PN-5 — Donetsk and Luhansk exclusion.**  
Fact: Payoneer says accounts connected with the Donetsk and Luhansk regions were blocked due to sanctions. Its FAQ applies the restriction to the whole regions, not only the so-called DNR/LNR-controlled areas.  
Operative quote: “accounts in these regions will be blocked”  
URLs:  
https://www.payoneer.com/uk/resources/news-events/ukraine-update/  
https://payoneer.custhelp.com/app/answers/detail/a_id/40109/~/ofac-sanctions-%E2%80%93-donetsk-and-luhansk---faq  
Page date: September 3, 2025 for the Ukraine update; FAQ n/s and describes the March 21, 2022 block  
Accessed: 2026-11-15  
Confidence: high.

**PN-6 — Crimea exclusion.**  
Fact: Payoneer says it cannot provide payment solutions to Crimea residents and closed resident accounts.  
Operative quote: “can no longer provide payment solutions to residents of Crimea”  
URL: https://www.payoneer.com/ru/resources/payment-solutions-payoneer-in-crimea/  
Page date: Last Modified July 24, 2025  
Accessed: 2026-11-15  
Confidence: high.

**Interpretation:** The current 2026 Ukraine guide supplies dated affirmative evidence that Payoneer serves Ukrainian businesses and permits registration, receipt and withdrawal. Read together with Payoneer’s own regional pages, the published exclusions are Crimea and accounts associated with the Donetsk and Luhansk regions. The Principal is outside those regions per DR-0029.

## contradictions and gaps

1. **PayPal historical-versus-current scope:** PayPal’s 2022 Ukraine announcement concerned friends-and-family receipt, while its current Ukraine fee pages publish commercial-receiving and PayPal Payouts terms. The current publications are broader, but PayPal does not publish an agency-by-agency recipient compatibility table.
   - Checked: https://newsroom.paypal-corp.com/2022-03-Expanding-PayPals-Money-Services-To-Help-Ukraine-Humanitarian-Efforts
   - Checked: https://www.paypal.com/ua/digital-wallet/paypal-consumer-fees
   - Checked: https://partnermanager-migration.glb.paypal.com/ua/business/paypal-business-fees
   - Checked: https://pilot-payflowpro-edgemigration.payflow.edge.paypal.com/ua/business/paypal-business-fees

2. **PayPal Payouts sender/recipient gap:** The Payouts fee table proves PayPal publishes Payouts for `UA`, but its principal wording describes fees charged to senders. It does not promise that every Ukrainian account can receive from every foreign Payouts sender.

3. **Skrill controlling data inaccessible:** Skrill makes the sign-up dropdown authoritative, but its support page does not reproduce the dropdown and the unauthenticated dynamic sign-up page did not expose its option list. Ukraine is neither expressly confirmed nor expressly excluded.
   - Checked: https://www.skrill.com/en/support/question/11/
   - Checked: https://www.skrill.com/en/support/question/142/
   - Checked: https://account.skrill.com/wallet/account/auth/sign-up/account-setup

4. **Vecteezy universal language versus no country rule:** The public contributor page says everyone may apply, while the agreement gives only age/capacity requirements and legal-compliance language. Neither source supplies a supported-country list or names Ukraine.
   - Checked: https://www.vecteezy.com/contributors
   - Checked: https://eezycontributors.zendesk.com/hc/en-us/articles/20574579753236-Vecteezy-Contributor-Agreement
   - Checked: https://eezycontributors.zendesk.com/hc/en-us/article_attachments/44252228513300

5. **Vecteezy payout threshold presentation:** The agreement states a US$25 minimum, while a help article permits the contributor to set a threshold between $25 and $2,000. These are compatible if $25 is the floor, but the agreement does not describe the optional higher setting.
   - Checked: https://eezycontributors.zendesk.com/hc/en-us/article_attachments/44252228513300
   - Checked: https://eezycontributors.zendesk.com/hc/en-us/articles/27469902019988-Minimum-Payment-Threshold

6. **Vecteezy sanctions gap:** No express sanctions or export-control clause was found in the current contributor agreement. The incorporated general Terms of Use were also checked, but they did not provide a Ukraine contributor-country rule.
   - Checked: https://www.vecteezy.com/terms
   - Page date: Last updated October 6, 2025
   - Accessed: 2026-11-15

7. **BFL card-country gap:** BFL names Stripe as an example processor and refers to a saved card, but publishes no accepted card-brand or issuing-country table for API credits.
   - Checked: https://bfl.ai/legal/developer-terms-of-service
   - Checked: https://help.bfl.ai/articles/5259400552-what-happens-when-i-run-out-of-credits
   - Checked: https://bfl.ai/legal/privacy-policy

8. **BFL credit-term inconsistency:** BFL’s August 4, 2026 developer terms say prepaid credits expire after 12 months, while its current help article says credits do not expire while the account remains open. This does not settle Ukrainian-card acceptance and should be resolved separately before relying on credit longevity.
   - Checked: https://bfl.ai/legal/developer-terms-of-service
   - Checked: https://help.bfl.ai/articles/8031234243-what-are-credits

9. **Stability processor/product gap:** Stability’s privacy policy names Stripe generally, but no public API-credit page was found that guarantees Stripe is the processor for every Platform API purchase or states accepted card-issuing countries.
   - Checked: https://stability.ai/privacypolicy
   - Checked: https://stability.ai/terms-of-service
   - Checked: https://platform.stability.ai/docs/getting-started
   - Checked: https://kb.stability.ai/knowledge-base/refund-policies

10. **Stripe cannot decide provider acceptance:** Stripe documents technical support and possible cross-border declines, but BFL and Stability control their own payment configurations and card issuers can separately decline transactions.
    - Checked: https://docs.stripe.com/currencies
    - Checked: https://docs.stripe.com/declines/card

11. **OpenAI exception-publication gap:** The official supported-country page contains the qualifier but no definition, footnote or linked explanation. No naming page was found on the official OpenAI Developers or Platform domains.
    - Checked: https://developers.openai.com/api/docs/supported-countries
    - Checked: https://platform.openai.com/docs/

12. **Payoneer page-age tension:** The current 2026 Ukraine business guide affirmatively describes service. The regional restrictions originate from sanctions imposed in 2022, although Payoneer retained or modified its own Crimea and Ukraine pages in 2025. No later Payoneer page was found retracting the Crimea, Donetsk or Luhansk exclusions.
    - Checked: https://www.payoneer.com/resources/country-guides/how-to-start-a-business-using-payoneer/
    - Checked: https://www.payoneer.com/uk/resources/news-events/ukraine-update/
    - Checked: https://payoneer.custhelp.com/app/answers/detail/a_id/40109/~/ofac-sanctions-%E2%80%93-donetsk-and-luhansk---faq
    - Checked: https://www.payoneer.com/ru/resources/payment-solutions-payoneer-in-crimea/

13. **Payoneer scope wording:** Payoneer’s Donetsk/Luhansk FAQ applies its block to the entire two regions because the guidance it followed did not distinguish cities. This is broader than merely naming the so-called DNR/LNR-controlled areas.

14. **No live transaction tests:** No registration, sign-in, form submission, card authorization or payout was attempted. Consequently, provider documentation establishes published policy, not the outcome for a particular account or card.

## implications

1. **Payout-route option (impact S):** PayPal can be treated as documented for commercial receipt in Ukraine, including a published Payouts framework, but a selected stock agency’s actual PayPal integration and the Principal’s account eligibility still require confirmation before an R2/R3 dependency is marked VERIFIED.

2. **Alternative payout option (impact S):** Payoneer has the strongest current, dated, Ukraine-specific service evidence among the researched payout providers. Its own pages exclude Crimea, Donetsk and Luhansk; DR-0029 places the Principal outside those areas.

3. **Skrill option (impact S):** Skrill must remain UNVERIFIED for new-account availability in Ukraine. It should not be treated as a dependable agency payout route until the live country dropdown is independently cross-checked without completing registration.

4. **Vecteezy agency option (impact S):** The agreement supplies usable tax and payout rules but not a Ukraine country guarantee. The decision-maker can distinguish “agreement does not bar Ukraine” from the stronger, unsupported statement “Vecteezy confirms service in Ukraine.”

5. **API-payment option (impact S):** BFL and Stability both have published payment machinery, but Ukrainian-issued-card acceptance remains unknown. A purchase test would be a financial external action and therefore requires the applicable approval and operator controls; this research does not authorize it.

6. **OpenAI option (impact S):** Ukraine is generally supported, but the unpublished exceptions remain a platform-standing risk. The exception must not be silently equated with sanctions geography until OpenAI publishes or directly supplies an authoritative definition.

7. **Verification status (impact S):** All proposed register rows below remain UNVERIFIED pending the planned independent A1/cross-provider raw-page check. None of this R1 report alone authorizes account creation, payout changes, purchases or other external action.

## facts for register

All proposed facts have status **UNVERIFIED** pending the independent cross-check. Default proposed TTL is **90 days** because these are provider eligibility, payout, payment or platform-policy facts. Each row contains one factual statement.

| Key | # | Statement | Source URL | Page date | Accessed | Proposed TTL |
|---|---:|---|---|---|---|---:|
| PS-PAYPROV-paypal-UA | 1 | PayPal’s Ukraine merchant-fee publication supplies rates for receiving domestic commercial transactions. | https://partnermanager-migration.glb.paypal.com/ua/business/paypal-business-fees | n/s | 2026-11-15 | 90 d |
| PS-PAYPROV-paypal-UA | 2 | PayPal’s Ukraine merchant-fee publication supplies rates for receiving international commercial transactions. | https://partnermanager-migration.glb.paypal.com/ua/business/paypal-business-fees | n/s | 2026-11-15 | 90 d |
| PS-PAYPROV-paypal-UA | 3 | PayPal’s Payouts table expressly includes market code UA for domestic PayPal Payouts. | https://pilot-payflowpro-edgemigration.payflow.edge.paypal.com/ua/business/paypal-business-fees | n/s | 2026-11-15 | 90 d |
| PS-PAYPROV-paypal-UA | 4 | PayPal’s Payouts table expressly includes market code UA for international PayPal Payouts. | https://pilot-payflowpro-edgemigration.payflow.edge.paypal.com/ua/business/paypal-business-fees | n/s | 2026-11-15 | 90 d |
| PS-PAYPROV-paypal-UA | 5 | PayPal says some fees for receipt into Ukrainian PayPal accounts are waived until further notice. | https://www.paypal.com/ua/digital-wallet/paypal-consumer-fees | Last Updated 2026-09-28 | 2026-11-15 | 90 d |
| PS-PAYPROV-skrill-UA | 1 | Skrill defines serviced countries by the countries available in its registration form’s country-of-residence dropdown. | https://www.skrill.com/en/support/question/11/ | n/s | 2026-11-15 | 90 d |
| PS-PAYPROV-skrill-UA | 2 | Skrill’s readable public support page does not expressly name Ukraine as a serviced or excluded country. | https://www.skrill.com/en/support/question/11/ | n/s | 2026-11-15 | 90 d |
| PS-PAYPROV-skrill-UA | 3 | Ukraine’s presence in Skrill’s live registration dropdown could not be confirmed from the unauthenticated dynamically rendered page. | https://account.skrill.com/wallet/account/auth/sign-up/account-setup | n/s | 2026-11-15 | 90 d |
| PS-AGENCY-ELIG-vecteezy-UA | 1 | Vecteezy’s contributor agreement requires the accepting contributor to be at least 18 and legally capable of entering a binding contract. | https://eezycontributors.zendesk.com/hc/en-us/article_attachments/44252228513300 | 2025-08-04 | 2026-11-15 | 90 d |
| PS-AGENCY-ELIG-vecteezy-UA | 2 | Vecteezy’s public contributor page says everyone with creative resources to share is eligible to apply. | https://www.vecteezy.com/contributors | n/s | 2026-11-15 | 90 d |
| PS-AGENCY-ELIG-vecteezy-UA | 3 | Vecteezy’s August 4, 2025 contributor agreement contains no country-of-residence list. | https://eezycontributors.zendesk.com/hc/en-us/article_attachments/44252228513300 | 2025-08-04 | 2026-11-15 | 90 d |
| PS-AGENCY-ELIG-vecteezy-UA | 4 | Vecteezy’s August 4, 2025 contributor agreement contains no express sanctions or embargo clause. | https://eezycontributors.zendesk.com/hc/en-us/article_attachments/44252228513300 | 2025-08-04 | 2026-11-15 | 90 d |
| PS-AGENCY-TAX-vecteezy-UA | 1 | Vecteezy may withhold taxes from compensation based on contributor origin and supplied information. | https://eezycontributors.zendesk.com/hc/en-us/article_attachments/44252228513300 | 2025-08-04 | 2026-11-15 | 90 d |
| PS-AGENCY-TAX-vecteezy-UA | 2 | Vecteezy may make tax deductions and provide documentation as required by law. | https://eezycontributors.zendesk.com/hc/en-us/article_attachments/44252228513300 | 2025-08-04 | 2026-11-15 | 90 d |
| PS-AGENCY-PAYOUT-vecteezy-UA | 1 | The contributor agreement sets a minimum payout threshold of US$25. | https://eezycontributors.zendesk.com/hc/en-us/article_attachments/44252228513300 | 2025-08-04 | 2026-11-15 | 90 d |
| PS-AGENCY-PAYOUT-vecteezy-UA | 2 | Vecteezy pays into a contributor-designated online payment account, with PayPal and Payoneer given as examples. | https://eezycontributors.zendesk.com/hc/en-us/article_attachments/44252228513300 | 2025-08-04 | 2026-11-15 | 90 d |
| PS-AGENCY-PAYOUT-vecteezy-UA | 3 | The designated payout account must belong uniquely to the contributor unless Vecteezy gives written authorization. | https://eezycontributors.zendesk.com/hc/en-us/article_attachments/44252228513300 | 2025-08-04 | 2026-11-15 | 90 d |
| PS-AGENCY-PAYOUT-vecteezy-UA | 4 | Agreement payments are made approximately 45–60 days after the end of the month in which the threshold is reached. | https://eezycontributors.zendesk.com/hc/en-us/article_attachments/44252228513300 | 2025-08-04 | 2026-11-15 | 90 d |
| PS-AGENCY-PAYOUT-vecteezy-UA | 5 | Agreement payments are denominated in US dollars. | https://eezycontributors.zendesk.com/hc/en-us/article_attachments/44252228513300 | 2025-08-04 | 2026-11-15 | 90 d |
| PS-AGENCY-PAYOUT-vecteezy-UA | 6 | The contributor bears currency-conversion costs and any additional financial-institution fees. | https://eezycontributors.zendesk.com/hc/en-us/article_attachments/44252228513300 | 2025-08-04 | 2026-11-15 | 90 d |
| PS-TOOL-AVAIL-bfl-UA | 1 | BFL’s developer terms allow it to use a third-party processor such as Stripe. | https://bfl.ai/legal/developer-terms-of-service | Revised 2026-08-04 | 2026-11-15 | 90 d |
| PS-TOOL-AVAIL-bfl-UA | 2 | BFL’s help center says automatic credit top-up charges a saved card. | https://help.bfl.ai/articles/5259400552-what-happens-when-i-run-out-of-credits | Updated 2026-08-27 | 2026-11-15 | 90 d |
| PS-TOOL-AVAIL-bfl-UA | 3 | BFL publishes no card-issuing-country rule confirming acceptance of Ukrainian-issued cards. | https://bfl.ai/legal/developer-terms-of-service | Revised 2026-08-04 | 2026-11-15 | 90 d |
| PS-TOOL-AVAIL-stability-UA | 1 | Stability says it collects payment information through third-party partners such as Stripe. | https://stability.ai/privacypolicy | n/s | 2026-11-15 | 90 d |
| PS-TOOL-AVAIL-stability-UA | 2 | Stability’s terms authorize charges to a supplied payment method. | https://stability.ai/terms-of-service | n/s | 2026-11-15 | 90 d |
| PS-TOOL-AVAIL-stability-UA | 3 | Stability publishes no card-issuing-country rule confirming acceptance of Ukrainian-issued cards. | https://stability.ai/terms-of-service | n/s | 2026-11-15 | 90 d |
| PS-TOOL-AVAIL-openai-UA | 1 | OpenAI’s official API list includes Ukraine with the wording “with certain exceptions.” | https://developers.openai.com/api/docs/supported-countries | n/s | 2026-11-15 | 90 d |
| PS-TOOL-AVAIL-openai-UA | 2 | The official supported-country page does not name Ukraine’s exceptions. | https://developers.openai.com/api/docs/supported-countries | n/s | 2026-11-15 | 90 d |
| PS-TOOL-AVAIL-openai-UA | 3 | No official OpenAI Developers or Platform page found in the performed search names Ukraine’s exceptions. | https://developers.openai.com/api/docs/supported-countries | n/s | 2026-11-15 | 90 d |
| PS-PAYPROV-payoneer-UA | 1 | Payoneer’s August 31, 2026 guide describes account registration for Ukrainian entrepreneurs. | https://www.payoneer.com/resources/country-guides/how-to-start-a-business-using-payoneer/ | Modified 2026-08-31 | 2026-11-15 | 90 d |
| PS-PAYPROV-payoneer-UA | 2 | Payoneer’s August 31, 2026 guide describes receipt of international client and marketplace payments by Ukrainian users. | https://www.payoneer.com/resources/country-guides/how-to-start-a-business-using-payoneer/ | Modified 2026-08-31 | 2026-11-15 | 90 d |
| PS-PAYPROV-payoneer-UA | 3 | Payoneer’s August 31, 2026 guide describes withdrawal to Ukrainian bank accounts in hryvnia or foreign currency. | https://www.payoneer.com/resources/country-guides/how-to-start-a-business-using-payoneer/ | Modified 2026-08-31 | 2026-11-15 | 90 d |
| PS-PAYPROV-payoneer-UA | 4 | Payoneer blocks accounts associated with the Donetsk and Luhansk regions. | https://payoneer.custhelp.com/app/answers/detail/a_id/40109/~/ofac-sanctions-%E2%80%93-donetsk-and-luhansk---faq | n/s; block effective 2022-03-21 | 2026-11-15 | 90 d |
| PS-PAYPROV-payoneer-UA | 5 | Payoneer applies its Donetsk and Luhansk restriction to the whole of those regions. | https://payoneer.custhelp.com/app/answers/detail/a_id/40109/~/ofac-sanctions-%E2%80%93-donetsk-and-luhansk---faq | n/s | 2026-11-15 | 90 d |
| PS-PAYPROV-payoneer-UA | 6 | Payoneer says it cannot provide payment solutions to residents of Crimea. | https://www.payoneer.com/ru/resources/payment-solutions-payoneer-in-crimea/ | Modified 2025-07-24 | 2026-11-15 | 90 d |

## open questions

- OQ3 remains open: Is Ukraine currently selectable in Skrill’s live country-of-residence dropdown?
- OQ6 remains open only as to country-specific service confirmation: Will Vecteezy currently approve a new contributor resident in Ukraine, rather than merely allowing that person to apply?
- OQ8 remains open: Will BFL’s and Stability AI’s current checkout configurations authorize a Ukrainian-issued Visa or Mastercard?
- OQ9 remains open: Which territories, persons or other circumstances does OpenAI mean by “certain exceptions” for Ukraine?
- PayPal account-level compatibility remains to be confirmed for each selected stock agency’s payout integration before operational reliance.
- Payoneer’s published Donetsk/Luhansk and Crimea exclusions should be rechecked at the end of the proposed 90-day TTL because sanctions and provider interpretations can change.

criteria:
1 ✓ Each of the six questions has a YES or UNCLEAR verdict; no unsupported NO was inferred. Each verdict includes short quoted primary evidence, a plain-text URL, visible page date or `n/s`, access date 2026-11-15, and confidence.
2 ✓ Facts for register are one fact per row under PS-PAYPROV-paypal-UA, PS-PAYPROV-skrill-UA, PS-AGENCY-ELIG-vecteezy-UA, PS-AGENCY-TAX-vecteezy-UA, PS-AGENCY-PAYOUT-vecteezy-UA, PS-TOOL-AVAIL-bfl-UA, PS-TOOL-AVAIL-stability-UA, PS-TOOL-AVAIL-openai-UA and PS-PAYPROV-payoneer-UA, each with source, page date and proposed 90-day TTL.
3 ✓ Contradictions and gaps are listed with the official pages checked, including the Skrill dropdown access gap, Vecteezy country/sanctions silence, BFL/Stability issuer-country silence, unnamed OpenAI exceptions, PayPal sender/recipient caveat and Payoneer page-age tension.
4 ✓ Criteria and P-RES/L6/scope self-check appear at the end.

self-check: P-RES§3 ✓ · L6 ✓ · scope ✓

=== END RESEARCH ===
