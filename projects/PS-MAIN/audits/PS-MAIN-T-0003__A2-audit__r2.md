<!-- audit of PS-MAIN-T-0003 r2 output · tier A2 (OpenAI cross-check, P-RES§5) · auditor: OpenAI Codex ("GPT-5.6 Sol"), via GitHub issue #9 (DR-0024, DR-0031) · verdict: FAIL · filed verbatim by ORCH-PS-MAIN 2026-11-14 -->

=== AUDIT PS-MAIN-T-0003 r2 A2 ===
auditor model: GPT-5.6 Sol (OpenAI)   independent: yes

scope / sample: 100% cross-provider factual audit. I opened every cited findings-table source and every “facts for register” source on 2026-11-14. Where multiple rows use the same page, the same direct read supports each listed row. `UNREACHABLE` means the cited operative content could not be obtained from that URL; I checked equivalent official pages on the same domain where available. URLs are plain text as required.

### Row-by-row cross-check

#### Adobe Stock

| Row | Result | Independent evidence |
|---|---|---|
| UAD-1 | CONFIRMED | Page dated “Last updated on Sep 3, 2026.” It requires age 18+, acceptance of the contributor agreement, tax/payment setup, and says the contributor’s “name, email address, and country of residence” must match legal documents. https://helpx.adobe.com/stock/contributor/get-started/manage-your-account/account-submission-guidelines.html |
| UAD-2 | CONFIRMED | Page dated 2026-06-11 states “US $25,” a 45-day wait, and a valid PayPal, Payoneer, or Skrill account. It says PayPal is “Available globally,” Payoneer is available outside the US, and Skrill is available in “most countries”; absent a valid tax form Adobe withholds up to 30%. https://helpx.adobe.com/stock/contributor/payments-earnings/payment-taxes/payment-requirements.html |
| UAD-3 | CONFIRMED | The official payment-request page requires the $25 balance and account verification and describes the payout-request process. https://helpx.adobe.com/stock/contributor/payments-earnings/payment-taxes/request-payment-content.html |
| UAD-4 | CONTRADICTED | The 2026-09-14 page says it is about “payment providers that operate in Russia and Belarus”; it documents limitations in those two countries. It does **not** say these are the only countries with payout restrictions, nor does it establish registration availability in every unmentioned country. https://helpx.adobe.com/stock/contributor/payments-earnings/payment-taxes/region-specific-payment-information.html |
| UAD-5 | CONFIRMED | Page dated 2026-06-11 says foreign individuals complete W-8BEN and foreign entities W-8BEN-E, maximum withholding applies until validation, and: “a US or foreign TIN is not required to file a valid W-8 form and benefit from the tax treaty.” It also says a tax form is needed to request payout. https://helpx.adobe.com/stock/contributor/payments-earnings/payment-taxes/tax-faq-non-us-citizens.html |
| UAD-6 | CONFIRMED | Adobe’s general tax FAQ describes completing and signing tax information in its Tax Center and selecting the applicable treaty rate/article. https://helpx.adobe.com/stock/contributor/payments-earnings/payment-taxes/general-tax-faq.html |
| UAD-7 | CONFIRMED | Page dated 2026-10-09 lists “Ukraine \| 10% \| 10% \| 12(2)” for motion picture/TV and images/other content. https://helpx.adobe.com/stock/contributor/payments-earnings/payment-taxes/tax-witholding-rates-country.html |
| UAD-8 | CONFIRMED | Agreement says “Effective as of June 18, 2024. Replaces all prior versions.” Section 5.1 allows third-party processors such as PayPal; §5.2 requires a foreign person claiming treaty relief to submit Form W-8. https://wwwimages2.adobe.com/content/dam/cc/en/legal/servicetou/Adobe-Stock-Contributor-Agreement-en_US-20240618.pdf |
| UAD-9 | CONFIRMED | The PDF is explicitly dated 2012-10-16 and names Cuba, Iran, North Korea, Sudan, and Syria as examples of embargoed countries. The output correctly marks it stale. https://www.adobe.com/cc-shared/assets/pdf/legal/licenses-terms/pdf/general-terms-of-use.pdf |

#### Dreamstime

| Row | Result | Independent evidence |
|---|---|---|
| UDT-1 | CONFIRMED | Official FAQ says payment can be requested at $100 and names bank check, PayPal, Payoneer (“Dreamstime Prepaid MasterCard”), and Skrill. It does not publish provider fees or country limitations there. https://www.dreamstime.com/faqs-detail-2 |
| UDT-2 | CONFIRMED | Standalone FAQ says: “earnings balance is $100 or more” and lists bank checks, PayPal, Payoneer, and Skrill. No page date is shown. https://www.dreamstime.com/faq23-how-do-i-receive-my-payment |
| UDT-3 | CONFIRMED | Contrary to the producer’s r2 access difficulty, the original page was readable in this audit. It says all non-US contributors complete W-8BEN Part I; treaty claimants “MUST complete Part II”; and a “US Taxpayer Identification Number (US TIN) on Line 6 of Part I” is required before a treaty claim is respected. It says tax is applied to each sale to US buyers, and an unrelieved non-treaty resident is subject to 30%. No publication/update date is shown. https://www.dreamstime.com/faqs-detail-6 |
| UDT-4 | CONFIRMED | Dreamstime’s 2022-03-11 post says it hosted “almost 30,000 Ukrainian” portfolios and awarded “100% royalties to Ukrainian contributors beginning February 24, 2022 until February 27, 2023.” The 2022-02-26 post also says it would award 100% royalties to contributors in Ukraine. https://www.dreamstime.com/blog/let-s-all-stand-ukraine-57652 ; https://www.dreamstime.com/blog/protect-ukraine-57556 |
| UDT-5 | CONFIRMED | The cited contributor forum corroborates the $100 threshold only; treating it as low-confidence corroboration is appropriate. https://www.dreamstime.com/boards/forum-3/thread-53466 |

#### 123RF

| Row | Result | Independent evidence |
|---|---|---|
| URF-1 | UNREACHABLE | The cited agreement URL redirects to the 123RF homepage and exposes none of the claimed clauses. Equivalent official page https://www.123rf.com/submit/photographersfaq.php confirms ID-based approval, automatic payout, PayPal/Payoneer/Skrill, and arrival by the 17th, but it does not confirm the agreement’s age clause, payout minimums, fee clause, withholding document, 30% rate, or Hong Kong-law clause. https://www.123rf.com/submit/agreement.php |
| URF-2 | CONFIRMED | Official FAQ says a contributor is approved after uploading valid ID and passing the initial ten images; payouts are automatic, should arrive by the 17th, and use PayPal, Payoneer, or Moneybookers/Skrill. https://www.123rf.com/submit/photographersfaq.php |
| URF-3 | CONFIRMED | Official 123RF blog, published 2020-06-22 and updated 2022-12-07, requires age over 18 and lists passports, national identity cards, driving licences, and company-incorporation documents. https://www.blog.123rf.com/get-started-as-a-123rf-contributor |
| URF-4 | CONFIRMED | Official blog dated 2014-02-03 lists minimums of PayPal $50, Skrill $100, and Payoneer $50, with payments around the 13th–17th. It is stale, as the output notes. https://www.blog.123rf.com/2-royalties-commissions-and-payment |

**Required original-page statement:**  
- https://www.123rf.com/submit/agreement.php currently contains no readable contributor agreement; it redirects to the stock-site homepage. Its claimed clauses remain unverified.  
- The official FAQ at https://www.123rf.com/submit/photographersfaq.php is only a partial substitute: it confirms ID approval, payout methods, automatic payout, and timing, but not the claimed agreement terms.

#### Vecteezy

| Row | Result | Independent evidence |
|---|---|---|
| UVZ-1 | CONFIRMED | The Payment & Billing section lists separate Payoneer and PayPal setup articles and a “What payment methods do you offer” article. https://eezycontributors.zendesk.com/hc/en-us/sections/360003831652-Payment-Billing |
| UVZ-2 | CONFIRMED | Article updated 2023-07-19 requires “An active PayPal account that can receive payments” and says ID verification and tax information must also be completed. https://eezycontributors.zendesk.com/hc/en-us/articles/17535089639316-How-do-I-add-my-PayPal-payment-information-to-my-Contributor-account |
| UVZ-3 | CONFIRMED | Article updated 2023-08-17 says connection is “typically” approved within three business days, while new accounts are subject to Payoneer approval; it also requires ID verification and tax information for payout. https://eezycontributors.zendesk.com/hc/en-us/articles/17535251708948-How-do-I-add-my-Payoneer-payment-information-to-my-Contributor-account |
| UVZ-4 | CONFIRMED | Article updated 2020-04-16 says the minimum is “$25 after taxes,” payment is automatic, smaller balances roll forward, and no payment issues without a completed and approved tax form. https://eezycontributors.zendesk.com/hc/en-us/articles/360029388671-What-is-the-minimum-payout-amount |
| UVZ-5 | CONFIRMED | Article updated 2024-06-11 says the contributor-set threshold must be between $25 and $2,000. https://eezycontributors.zendesk.com/hc/en-us/articles/27469902019988-Minimum-Payment-Threshold |
| UVZ-6 | CONFIRMED | The cited official contributor post describes monthly payment. https://www.vecteezy.com/blog/contributor/join-us |
| UVZ-7 | CONFIRMED | Article updated 2021-06-21 says W-8BEN applies to non-US individuals, a treaty claim can reduce 30%, and: “a U.S. ITIN number is not required … as long as you are the rights holder for all submitted content.” It separately says non-rights-holders need a US TIN. Earnings roll over if an approved form is absent by the 10th, and missing/inaccurate-form withholding is not refunded. https://eezycontributors.zendesk.com/hc/en-us/articles/360039323612-Contributor-Tax-Information |
| UVZ-8 | CONFIRMED | Article updated 2021-03-05 says US-download earnings are subject to US withholding and non-US contributors receive Form 1042-S. https://eezycontributors.zendesk.com/hc/en-us/articles/360057988011-Tax-basics-for-non-US-citizens-or-non-US-taxpayers |
| UVZ-9 | CONFIRMED | Article shows “June 11, 2021 20:32 Updated” and lists “Ukraine \| 12(2) \| 10.00% \| 10.00%”; it says non-treaty countries receive 30% withholding. https://eezycontributors.zendesk.com/hc/en-us/articles/360040283911-What-is-the-Withholding-Rate-For-My-Country |
| UVZ-10 | CONFIRMED | Site Terms state “Last updated October 6, 2025,” identify Eezy LLC, and do not contain a specific export/sanctions clause. They are general site terms, not the unread contributor agreement. https://www.vecteezy.com/terms |

#### Payout providers

| Row | Result | Independent evidence |
|---|---|---|
| UPP-1 | CONFIRMED | PayPal release dated 2022-03-17, updated 2023-08-22, describes P2P receipt, withdrawal to eligible Visa/Mastercard cards, and temporary fee waivers through 2023-12-31. It does not establish commercial agency-payout receipt. https://newsroom.paypal-corp.com/2022-03-Expanding-PayPals-Money-Services-To-Help-Ukraine-Humanitarian-Efforts |
| UPP-2 | CONFIRMED | Both URLs resolve to the same page, dated “Last Updated: 28, October 2026.” It says some fees for sending to or receiving into Ukrainian accounts are waived “until further notice.” The page’s regional conversion tables support the cited 4.0% and 3.0% values; it does not expressly confirm commercial agency-payout receipt. https://www.paypal.com/ua/digital-wallet/paypal-consumer-fees ; https://www.paypal.com/ua/webapps/mpp/paypal-fees |
| UPP-3 | CONFIRMED | The cited Russia-locale legal page is old and describes Ukraine as send-only; the output appropriately marks it stale and contradictory. https://www.paypal.com/ru/legalhub/paypal/residence-full?locale.x=en_RU |
| UPP-4 | CONFIRMED | Undated page says “most Payoneer customers can continue to use all Payoneer services as usual,” including receiving from “marketplaces and clients” and bank withdrawal. It says Payoneer “will cease services” in impacted Donetsk and Luhansk regions by 2022-03-21, confirming that the page is stale. https://payoneer.custhelp.com/app/answers/detail/a_id/40041/~/update:-ukraine |
| UPP-5 | CONFIRMED | Page says accounts in Donetsk and Luhansk would be blocked from 2022-03-21 and that Payoneer applied this to the entire regions. https://payoneer.custhelp.com/app/answers/detail/a_id/40109/~/ofac-sanctions-%E2%80%93-donetsk-and-luhansk---faq |
| UPP-6 | CONFIRMED | Official Ukraine withdrawal guide describes withdrawing to the customer’s Ukrainian bank account and identifies the currencies and a usual minimum. Its use as the current principal evidence, with only medium confidence because it is a marketing guide, is appropriate. https://www.payoneer.com/resources/how-to-withdraw-money-from-payoneer/ |
| UPP-7 | CONFIRMED | Skrill’s terms say its account can send and receive payments and define account availability by supported registration/service conditions; Ukraine is not named in the restricted-country provision. The output correctly leaves actual Ukrainian signup availability unclear because the live dropdown was not checked. https://www.skrill.com/fileadmin/content/pdf/legal/generalterms/EN.pdf |

#### US tax and sanctions

| Row | Result | Independent evidence |
|---|---|---|
| UTX-1 | CONFIRMED | Treaty identifies a general effective date of 2001-01-01. Article 12(2) caps source-state royalty tax at 10% of gross; Article 12(3) defines covered royalties; Article 22 is limitation on benefits. https://www.irs.gov/pub/irs-trty/ukrain.pdf |
| UTX-2 | CONFIRMED | IRS Table 1 is “Rev. May 2023,” cautions that it is not a comprehensive eligibility guide, and lists the Ukraine royalty categories at 10% under Article 12(2), with industrial equipment shown as n/a. https://www.irs.gov/pub/irs-lbi/tax-treaty-table-1.pdf |
| UTX-3 | CONFIRMED | IRS guidance states the general 30% withholding rule for US-source royalty income, treaty reduction through Form W-8BEN, and Form 1042-S reporting. https://www.irs.gov/individuals/international-taxpayers/federal-income-tax-withholding-and-reporting-on-other-kinds-of-us-source-income-paid-to-nonresident-aliens |
| UTX-4 | CONFIRMED | IRS instructions say certain treaty claims require an SSN/ITIN on line 5 “or” a foreign TIN on line 6. They say line 10 is used only for additional treaty conditions and that royalty claimants complete it if the treaty has different rates for different royalty types. The form generally expires at the end of the third succeeding calendar year. https://www.irs.gov/instructions/iw8ben |
| UTX-5 | CONFIRMED | The historical February 2006 W-8BEN form used line 6 for a US TIN and line 7 for a foreign TIN, explaining Dreamstime’s old line reference. https://www.irs.gov/pub/irs-prior/fw8ben--2006.pdf |
| USN-1 | CONFIRMED | OFAC’s current programme page identifies the Crimea-related advisory and links the Ukraine-/Russia-related authorities and licences. https://ofac.treasury.gov/sanctions-programs-and-country-information/ukraine-russia-related-sanctions |
| USN-2 | CONFIRMED | FAQ 1008, dated 2022-03-02, expressly refers to “the comprehensive nature of the sanctions” on the DNR/LNR regions. https://ofac.treasury.gov/faqs/1008 |
| USN-3 | CONFIRMED | EO 14065 §1(a)(i), published 2022-02-23, covers DNR/LNR “or such other regions of Ukraine as may be determined” by Treasury in consultation with State. https://www.federalregister.gov/documents/2022/02/23/2022-04020/blocking-property-of-certain-persons-and-prohibiting-certain-transactions-with-respect-to-continued |
| USN-4 | CONFIRMED | Published GLs 18–25 repeat the same “such other regions” formulation; the document is 87 FR 47621, dated 2022-08-04. https://ofac.treasury.gov/system/files/126/fr87_47621.pdf |
| USN-5 | CONFIRMED | 31 CFR 589.306 defines Crimea to include its land territory and claimed maritime areas. The cited Cornell page is a secondary eCFR reproduction, as disclosed. https://www.law.cornell.edu/cfr/text/31/589.306 |

**Current OFAC-region conclusion:** The official materials checked name Crimea and the so-called DNR/LNR. EO 14065 retains authority to add “such other regions,” but I found no current Treasury/OFAC determination naming Kherson, Zaporizhzhia, or any other Ukrainian region as an added “Covered Region.” OFAC materials discussing Russia’s purported annexation of Kherson and Zaporizhzhia do not themselves constitute the EO 14065 geographic determination. Therefore the output’s “no additional determination found” statement is CONFIRMED, with the continuing open-ended clause correctly retained as a watch item.

#### Generation APIs

| Row | Result | Independent evidence |
|---|---|---|
| UOA-1 | CONFIRMED | OpenAI’s current API list says exactly “Ukraine (with certain exceptions)” without defining the exceptions. https://developers.openai.com/api/docs/supported-countries |
| UOA-2 | CONFIRMED | Services Agreement v.010126 bars use in or for US-embargoed countries or persons on restricted-party lists and restricts access to supported countries. https://cdn.openai.com/osa/openai-services-agreement.pdf |
| UOA-3 | CONFIRMED | Current prepaid-billing page says minimum initial purchase $5, default $10, purchased credits expire after one year, and credits are generally non-refundable. https://help.openai.com/en/articles/8264778 |
| UOA-4 | CONFIRMED | Page says prepaid cards cannot buy API credits and only standard credit/debit cards are supported; the card must be issued by a bank in a supported region. https://help.openai.com/en/articles/7232916-why-was-my-credit-card-declined |
| UOA-5 | CONFIRMED | Image guide says GPT Image use may require API Organization Verification. Verification guidance requires an original physical government-issued ID from a supported country and says an individual can verify only one account or organisation. https://developers.openai.com/api/docs/guides/image-generation ; https://help.openai.com/en/articles/10910291 |
| UOA-6 | CONFIRMED AS SECONDARY ONLY | The cited page is a non-authoritative press report attributing historical Ukraine blocking to Crimea and “LDNR.” The output correctly labels it low-confidence secondary evidence and does not use it as authoritative proof of OpenAI’s exceptions. https://sundries.com.ua/en/openai-blocked-chatgpt-in-ukraine-in-order-not-to-violate-the-sanctions-that-have-been-applied-to-the-annexed-crimea-since-2014-ldnr/ |
| UGG-1 | CONFIRMED | Google’s available-regions page lists “Ukraine” with no qualifier. https://ai.google.dev/gemini-api/docs/available-regions |
| UGG-2 | CONFIRMED | Current Gemini terms are effective 2026-03-23, require age 18+, limit use to professional/business purposes, require use in an available region, and route paid-service billing through Cloud Billing. The report’s displayed 2026-04-28 date is stale/incorrect. https://ai.google.dev/gemini-api/terms |
| UGG-3 | CONFIRMED | Cloud Billing says country/currency choices cannot later be changed and lists Crimea among restricted territories. Payment/profile configuration depends on the selected country and account. https://docs.cloud.google.com/billing/docs/how-to/create-billing-account |
| UGG-4 | CONFIRMED | Currency page says that where a country is not listed, its currency may be unsupported and charges may be incurred in USD. Ukraine has no row in the displayed table. https://docs.cloud.google.com/billing/docs/resources/currency |
| UGG-5 | CONFIRMED AS LOW-CONFIDENCE CORROBORATION | Google Pay lists Ukraine for online/in-app payments, but the page is not Cloud-Billing-specific; the output correctly treats it as low-confidence only. https://support.google.com/googlepay/answer/12429287 |
| UBF-1 | CONFIRMED | Terms revised 2026-08-04 permit an account only where the person is not barred and is not in a US-sanctioned jurisdiction. Section 7(f) says BFL may charge, and the customer must pay, sales, use, VAT, consumption, and similar taxes on FLUX use. https://bfl.ai/legal/developer-terms-of-service |
| UBF-2 | CONFIRMED | Official service terms describe prepaid credits and their non-refundable character. https://bfl.ai/legal/flux-api-service-terms |
| UBF-3 | CONFIRMED | Billing documentation says payment redirects to Stripe and “We accept all major credit cards through Stripe”; auto-top-up has a $5 minimum. No Ukrainian-card guarantee is published. https://docs.bfl.ml/account_management/credits_billing |
| UST-1 | CONFIRMED | Terms effective 2026-09-30 bar access from US-embargoed countries or territories and restricted persons; unused credits expire after one year and are subject to the stated refund restrictions. https://stability.ai/terms-of-service |
| UST-2 | CONFIRMED | FAQ requires an account, API key, and credits on the billing page; it does not state a card processor, payment method, or country list. https://docs.stability.ai/faq |

### Facts-for-register cross-check

The following proposed statements inherit the results above. All remain **UNVERIFIED** until the findings are resolved and the orchestrator files them under the required process.

| Key / statement number | Result | Basis |
|---|---|---|
| PS-AGENCY-ELIG-adobestock-UA #1 | CONFIRMED | UAD-1 |
| PS-AGENCY-ELIG-adobestock-UA #2 | CONTRADICTED | UAD-4 does not say Russia and Belarus are the only restricted countries; absence of Ukraine is not affirmative availability evidence. |
| PS-AGENCY-ELIG-adobestock-UA #3 | CONFIRMED | UAD-3 |
| PS-AGENCY-ELIG-dreamstime-UA #1 | CONFIRMED | UDT-1 |
| PS-AGENCY-ELIG-dreamstime-UA #2 | CONFIRMED | UDT-4 |
| PS-AGENCY-ELIG-123rf-UA #1 | UNREACHABLE | Agreement redirects; age and ID are independently confirmed by URF-2/3, but “review only after ID” as an agreement clause was not read. |
| PS-AGENCY-ELIG-123rf-UA #2 | CONFIRMED | URF-3 |
| PS-AGENCY-ELIG-123rf-UA #3 | UNREACHABLE | Current agreement content unavailable; absence of a country/sanctions clause cannot be verified. |
| PS-AGENCY-ELIG-vecteezy-UA #1 | CONFIRMED | UVZ-2/3 |
| PS-AGENCY-ELIG-vecteezy-UA #2 | CONFIRMED WITH LIMITATION | UVZ-10 confirms the general site terms only, not the contributor agreement. |
| PS-AGENCY-PAYOUT-adobestock-UA #1–#3 | CONFIRMED | UAD-2/3 |
| PS-AGENCY-PAYOUT-dreamstime-UA #1–#2 | CONFIRMED | UDT-1/2 |
| PS-AGENCY-PAYOUT-123rf-UA #1 | CONFIRMED | URF-2 |
| PS-AGENCY-PAYOUT-123rf-UA #2 | CONFIRMED ONLY BY STALE EQUIVALENT | URF-4 confirms the amounts; the cited current agreement is unreachable. |
| PS-AGENCY-PAYOUT-123rf-UA #3 | CONFIRMED | URF-2 |
| PS-AGENCY-PAYOUT-123rf-UA #4 | UNREACHABLE | No equivalent official page found confirming the “Additional Transaction Fees” clause. |
| PS-AGENCY-PAYOUT-vecteezy-UA #1–#3 | CONFIRMED | UVZ-1–6 |
| PS-AGENCY-TAX-adobestock-UA #1–#3 | CONFIRMED | UAD-5–7 |
| PS-AGENCY-TAX-dreamstime-UA #1–#2 | CONFIRMED | UDT-3 was directly readable in this audit. |
| PS-AGENCY-TAX-123rf-UA #1–#2 | UNREACHABLE | Agreement redirects; no equivalent official 123RF tax page read in this audit confirms these statements. |
| PS-AGENCY-TAX-vecteezy-UA #1–#4 | CONFIRMED | UVZ-7–9 |
| PS-TAX-US-UA #1–#5 | CONFIRMED | UTX-1–4 |
| PS-SANCT-US-UA #1–#3 | CONFIRMED | USN-1–5 |
| PS-PAYPROV-payoneer-UA #1–#2 | CONFIRMED | UPP-4–6; #2 is stale and must retain that warning. |
| PS-PAYPROV-paypal-UA #1–#3 | CONFIRMED | UPP-1/2; commercial agency-payout availability remains unestablished. |
| PS-PAYPROV-skrill-UA #1 | CONFIRMED WITH LIMITATION | Ukraine is not named in the restricted terms, but actual dropdown/signup availability remains unchecked. |
| PS-TOOL-AVAIL-openai-UA #1–#5 | CONFIRMED | UOA-1–5 |
| PS-TOOL-AVAIL-gemini-UA #1 | CONFIRMED | UGG-1 |
| PS-TOOL-AVAIL-gemini-UA #2 | CONFIRMED, DATE CORRECTION NEEDED | Substance is correct; current terms say effective 2026-03-23, not 2026-04-28. |
| PS-TOOL-AVAIL-gemini-UA #3–#4 | CONFIRMED | UGG-3/4 |
| PS-TOOL-AVAIL-bfl-UA #1–#2 | CONFIRMED | UBF-1–3 |
| PS-TOOL-AVAIL-stability-UA #1–#2 | CONFIRMED | UST-1/2 |

criteria:
1 NOT MET — The table supplies a verdict for each in-scope agency, but Adobe’s **YES (derived)** is not supported by its cited evidence. UAD-4 is a page specifically about Russia and Belarus; it never says that its list is exhaustive. Under the report’s own declared standard, Adobe has neither affirmative Ukrainian service evidence nor an exhaustive country-restriction list, so its result should be UNCLEAR. Dreamstime YES and the 123RF/Vecteezy UNCLEAR results are supported.

2 MET — Methods and minimums are stated for all four agencies. Adobe, Dreamstime, and Vecteezy are supported by current official pages. 123RF minimums are supported only by its stale 2014 official blog because the current agreement URL is unreachable; that weakness is prominently flagged. Provider-side uncertainty for Ukrainian PayPal commercial receipt and Skrill signup is preserved.

3 MET — The report identifies W-8BEN or the available agency terminology, treaty fields, default withholding, TIN rules, and the 10% Ukraine rates. Dreamstime’s original page was directly readable and confirms the quoted old-line-number procedure. 123RF’s tax procedure remains explicitly unresolved because the agreement and rate page were not obtained. Interpretation is separated and referred to an adviser.

4 MET — Official sanctions and region evidence is included. The pages checked name Crimea and the so-called DNR/LNR, with the continuing power to designate “such other regions.” No current OFAC determination naming an additional Ukrainian region was found.

5 NOT MET — The neutral comparison table incorporates the unsupported Adobe eligibility result. This is a substantive comparison-cell error, not merely a citation-quality issue. Other eligibility, payout, tax, carried T-0001, and API columns are present and appropriately qualified.

6 NOT MET — The register section has keys and generally appropriate split TTLs, but `PS-AGENCY-ELIG-adobestock-UA #2` turns a page about Russia/Belarus into an exhaustive exclusion statement. Several 123RF agreement-dependent rows correctly say “SR,” but remain UNREACHABLE and cannot be promoted to VERIFIED. The Gemini terms publication/effective date also needs correction from 2026-04-28 to 2026-03-23.

7 MET — All four APIs have availability verdicts and account/payment requirements. OpenAI’s exceptions were investigated as far as public official material allows and remain explicitly unnamed. BFL and Stability correctly remain “not barred by terms; unclear in practice.”

8 MET — Contradictions, gaps, and open questions are extensive and materially accurate. Dreamstime OQ5 can now be narrowed because its original tax FAQ was directly readable during this audit; the 123RF half remains open.

findings:
 FND-1 [Major] answer item 1; Adobe eligibility row in “Neutral comparison: agencies”; criteria 1 and 5; `PS-AGENCY-ELIG-adobestock-UA #2` · P-RES§3.2, P-RES§3.3, L6§4.1, acceptance criteria 1/5/6 · Adobe’s page says it concerns “payment providers that operate in Russia and Belarus”; it does not say those are the only restricted countries. Therefore silence about Ukraine does not satisfy the output’s own requirement for an exhaustive restriction list, and Adobe cannot be derived as YES from UAD-4 · Change Adobe eligibility to UNCLEAR unless an authoritative Adobe source or actual registration/service evidence affirmatively establishes availability for a Ukraine resident; revise the comparison and register statement accordingly.

 FND-2 [Minor] UGG-2 and `PS-TOOL-AVAIL-gemini-UA #2` publication/effective date · P-RES§3.2 · The current official Gemini terms say “Effective March 23, 2026,” while the report records 2026-04-28. The substantive age, business-use, regional, and Cloud Billing claims are supported · Replace the recorded date with 2026-03-23 and retain the 2026-11-14 access date.

 FND-3 [Note] UDT-3, UG-14, OQ5, and Dreamstime tax register rows · P-RES§3.1, P-RES§5.1 · The original Dreamstime page was directly readable in this audit and confirms the stated W-8BEN, Part II, US-TIN, US-buyer, and default-rate content. It still shows no publication/update date and uses historical W-8BEN line numbering · Remove the “not reproduced” qualification for Dreamstime only, retain an aging/undated warning, and leave the 123RF half of UG-14/OQ5 open.

 FND-4 [Note] URF-1 and all agreement-dependent 123RF register rows · P-RES§3.1, P-RES§5.1, L6§5.1 · The cited agreement currently redirects to the homepage. The official photographer FAQ confirms ID approval, methods, automatic payment, and timing, while the 2014 official blog confirms payout minimums; no equivalent official page confirmed the claimed fee, withholding, rate-link, governing-law, or absence-of-sanctions clauses · Keep those agreement-only facts UNVERIFIED and split out independently confirmed FAQ/blog facts so none inherit the agreement’s unreachable status.

questions:
 none blocking the audit verdict. The unresolved factual items are already properly represented as research gaps: current 123RF agreement/tax terms, Ukrainian PayPal commercial payout receipt, Skrill live signup availability, current Payoneer regional policy, OpenAI’s unnamed exceptions, and acceptance of Ukrainian-issued cards by BFL/Stability processors.

verdict: FAIL

rule-set feedback (optional): The audit packet’s row-by-row cross-check requirement is clear. For future research tables, distinguish an **exhaustive restriction list** from a page merely focused on selected countries; non-mention on the latter should never support a derived availability verdict under P-RES§3.3.

=== END AUDIT ===

 [View task →](https://chatgpt.com/s/cd_6af877accb7881918b4073301416357b)
