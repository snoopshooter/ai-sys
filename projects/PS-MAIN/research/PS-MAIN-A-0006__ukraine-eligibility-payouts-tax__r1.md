<!-- artifact: PS-MAIN-A-0006 · task: PS-MAIN-T-0003 · revision: r1 · status: SUBMITTED (A1 audit next) · filed by ORCH-PS-MAIN 2026-11-14 · producer: researcher (Claude Opus), fresh chat per DR-0025 · extracted verbatim from the agent hand-back -->

I've done the research and the check-in was clean, so this is the full packet. Questions that came up during the work (none of them block it) are in a separate QBATCH at the end.

```
=== RECEIPT PS-MAIN-T-0003 ===
from: RES (Deep Research chat, task PS-MAIN-T-0003, fresh chat)   to: ORCH-PS-MAIN
project: PS-MAIN   risk: R1
stamp: K@1.0.0 DC-PS@1.0.0 L2@1.0.0 L3@1.0.0 L6@1.0.0 P-RES@1.0.0 · ratified pending AM-0001, AM-0002, AM-0008 applied
refs: BRIEF PS-MAIN-T-0003 · PS-MAIN-A-0001 r2 · PS-MAIN-A-0003 r2 · DR-0006 · DR-0011 · DR-0015 · DR-0018 · DR-0019 · DR-0023
question: Can a Ukraine-resident contributor register/verify, get paid (methods, minimums, fees) and complete tax steps at each in-scope agency, and can a Ukraine-resident customer sign up and pay for each of the four generation APIs?
decision informed: the Principal's choice of agencies (DR-0003, DR-0019) and of generation API (DR-0008)
scope: 123RF, Adobe Stock, Dreamstime, Vecteezy (Magnific out, DR-0018); APIs OpenAI, Google Gemini, BFL, Stability AI; residence Ukraine; non-US tax steps as agencies/IRS describe them; status as of 2026-11-14. Out: Ukrainian domestic tax, earnings advice
required confidence: not stated in brief → medium accepted for R1 (DR-0015 Q-?7, S-level precedent, L2§5.2); VERIFIED only after cross-check (P-RES§5, AM-0006)
budget: one session; web search + summarising web fetch (AM-0002 marking applies)
questions at check-in: none, so proceeding
=== END RECEIPT ===
```

```
=== RESEARCH PS-MAIN-T-0003 ===
from: RES (Deep Research chat, task PS-MAIN-T-0003)   to: ORCH-PS-MAIN
project: PS-MAIN   risk: R1
stamp: K@1.0.0 DC-PS@1.0.0 L2@1.0.0 L3@1.0.0 L6@1.0.0 P-RES@1.0.0 (+ AM-0001, AM-0002, AM-0008)
refs: BRIEF PS-MAIN-T-0003 · PS-MAIN-A-0001 r2 · PS-MAIN-A-0003 r2 · DR-0006 · DR-0011 · DR-0015 · DR-0018 · DR-0019 · DR-0023 · F-0008–F-0032
```

**question:** For each in-scope ACCEPTS agency: can a Ukraine-resident contributor register and verify? Which payout methods and minimums apply? Which tax steps apply? For the four APIs: can a Ukraine-resident customer sign up and pay?
**decision informed:** the Principal's agency and API choice. This gives options only, no recommendation (P-RES§1.1).
**scope note:** Magnific is skipped. DR-0018 put it out of the pilot after the brief was written. In scope: 123RF, Adobe Stock, Dreamstime, Vecteezy, plus the four APIs.

**answer** · confidence: medium (payout and tax: medium–high; eligibility: medium–low; payout-provider side: medium)
1. None of the four agencies publishes a page that excludes Ukraine residents, and none publishes a country list. Adobe Stock and Vecteezy: YES (derived), because both list Ukraine in their withholding tables. Dreamstime: YES (derived, 2022 evidence). 123RF: UNCLEAR (nothing bars Ukraine, but there is no positive sign either).
2. Payout methods and minimums:
   - Adobe: PayPal, Payoneer or Skrill; minimum $25.
   - Dreamstime: bank check, PayPal, Payoneer or Skrill; minimum $100.
   - 123RF: PayPal $50, Payoneer $50, Skrill $100.
   - Vecteezy: PayPal or Payoneer; minimum $25, which the contributor can raise up to $2,000.
   - Only 123RF mentions a payout fee, and it gives no amount.
3. On the payout providers' own pages, only Payoneer confirms service in Ukraine, except the Donetsk and Luhansk regions. PayPal's pages conflict on whether Ukrainian accounts can receive (commercial) payments. Skrill is UNCLEAR.
4. Tax: all four apply US withholding, 30% by default. Adobe, Dreamstime and Vecteezy name Form W-8BEN; 123RF only says "withholding tax document". Adobe and Vecteezy list Ukraine at 10% (Art. 12(2)), which matches the IRS table. The agencies contradict each other on whether a TIN is needed to claim the treaty rate (UX-1).
5. APIs:
   - Google lists Ukraine with no qualifier.
   - OpenAI lists "Ukraine (with certain exceptions)" and does not name the exceptions. Reading them as the US-embargoed Crimea, DNR and LNR regions is interpretation.
   - BFL and Stability publish no country list. Their terms bar only US-sanctioned or embargoed jurisdictions.

**method:** All sources accessed 2026-11-14. Every page was read through the summarising fetch tool, so every row is **read via summary** (AM-0002) and needs A1/cross-check confirmation. Read column: **Q** = the tool also returned quoted fragments; **Σ** = summary only. "n/s" = no date shown. Conf.: H = explicit primary text; M = partial, undated or derived; L = stale, secondary or interpretation. Finding IDs are new (prefix U) to avoid clashing with A-0001 and A-0003 IDs.

### findings

*A. Adobe Stock*

| ID | Claim (paraphrased) | Source URL | Published/upd | Read | Conf. |
|---|---|---|---|---|---|
| UAD-1 | Contributor requirements: 18+, accept the Contributor agreement, tax info and payment method entered in the portal, and name/email/country of residence must match legal documents. No country restriction stated. | https://helpx.adobe.com/stock/contributor/get-started/manage-your-account/account-submission-guidelines.html | 2026-09-03 | Q | M |
| UAD-2 | Pick one provider: PayPal ("available globally"), Payoneer (for contributors outside the US; Indonesia, South Africa, South Korea and Turkey have a required provider), Skrill ("most countries"). Minimum $25. 45-day wait after first sale. Fees not stated. Without a valid form, Adobe withholds the 30% maximum. | https://helpx.adobe.com/stock/contributor/payments-earnings/payment-taxes/payment-requirements.html | 2026-06-11 | Q | H |
| UAD-3 | Payout button is disabled below $25. Email and phone must be verified. Needs a valid tax form "or" acceptance of 30% automatic withholding. Funds usually arrive in 7–10 business days. | https://helpx.adobe.com/stock/contributor/payments-earnings/payment-taxes/request-payment-content.html | 2026-06-11 | Q | H |
| UAD-4 | Region-specific payout limits cover only Russia and Belarus, citing sanctions and banking restrictions. Ukraine is not mentioned. | https://helpx.adobe.com/stock/contributor/payments-earnings/payment-taxes/region-specific-payment-information.html | 2026-09-14 | Q | H |
| UAD-5 | Foreign individuals file W-8BEN (entities W-8BEN-E) in the portal, in English. The maximum rate applies until the form is validated. US-sales income is subject to US withholding. No US or foreign TIN is required for a valid W-8 (Adobe cites a special IRS agreement). A form is needed to request payout. Adobe gives no tax advice. | https://helpx.adobe.com/stock/contributor/payments-earnings/payment-taxes/tax-faq-non-us-citizens.html | 2026-06-11 | Q | H |
| UAD-6 | Form is filed in the Tax Center and must be signed within 2 hours. A validated form applies to future transactions only. The rate and treaty article are picked from Adobe's table; the rate field is unavailable when one rate covers all royalty types. Adobe calls the table a courtesy that may not be current. | https://helpx.adobe.com/stock/contributor/payments-earnings/payment-taxes/general-tax-faq.html | 2026-06-11 | Σ | M |
| UAD-7 | Ukraine row: film/TV 10%, images and other content 10%, article 12(2). | https://helpx.adobe.com/stock/contributor/payments-earnings/payment-taxes/tax-witholding-rates-country.html | 2026-10-09 | Q | H |
| UAD-8 | Contributor Agreement §5.2: foreign persons submit IRS Form W-8, and payments may be subject to withholding. §5.1: processors such as PayPal. No sanctions or eligibility clause. Whether this is the current version is unconfirmed. | https://wwwimages2.adobe.com/content/dam/cc/en/legal/servicetou/Adobe-Stock-Contributor-Agreement-en_US-20240618.pdf | eff. 2024-06-18 | Q | M |
| UAD-9 | General Terms §22: embargoed countries "currently including" Cuba, Iran, North Korea, Sudan, Syria. Stale version; the current terms page was not reachable. | https://www.adobe.com/cc-shared/assets/pdf/legal/licenses-terms/pdf/general-terms-of-use.pdf | 2012-10-16 | Q | L (stale) |

*B. Dreamstime*

| ID | Claim | Source URL | Published/upd | Read | Conf. |
|---|---|---|---|---|---|
| UDT-1 | Registration is free. A full profile (name) is needed to sell. No portfolio screening. No age, country or ID-verification rule published. Payment can be requested once the balance reaches $100: bank check, PayPal, Payoneer ("Dreamstime Prepaid MasterCard") or Skrill. E-wallets take a few days to a week, checks about 2 weeks, nothing at weekends. No fees or country limits stated. | https://www.dreamstime.com/faqs-detail-2 | n/s (© 2000–2026) | Q | M |
| UDT-2 | Same payout answer (corroboration). | https://www.dreamstime.com/faq23-how-do-i-receive-my-payment | n/s | Q | M |
| UDT-3 | Non-US contributors: withholding applies only to sales to US buyers; 30% without a form. A treaty rate needs W-8BEN Parts I and II plus a US TIN (ITIN) "on Line 6 of Part I". Non-treaty residents need no ITIN and pay 30%. Filed online. In force since 2010-09-15. The FAQ's list of in-person ITIN help offices abroad was not checked against current IRS service. | https://www.dreamstime.com/faqs-detail-6 | n/s (cites 2010) | Q | M (UX-1) |
| UDT-4 | 100% royalties paid to Ukrainian contributors from 2022-02-24 to 2023-02-27; about 30,000 Ukrainian contributor portfolios; donation system. | https://www.dreamstime.com/blog/let-s-all-stand-ukraine-57652 ; https://www.dreamstime.com/blog/protect-ukraine-57556 | 2022-03-11 ; 2022-02-26 | Q | M (indicator, aging) |
| UDT-5 | Contributors in the forum cite the $100 minimum; no staff reply. Corroboration only. | https://www.dreamstime.com/boards/forum-3/thread-53466 | 2022-09-29 | Σ | L |

*C. 123RF*

| ID | Claim | Source URL | Published/upd | Read | Conf. |
|---|---|---|---|---|---|
| URF-1 | Agreement with "123RF Limited" (footer says Inmagine Lab Pte Ltd); no version or date.<br>• Eligibility: 18+ (cl. 9.1); at least one valid government ID (cl. 3.1); review only after ID (cl. 3.3(d)); no country-eligibility or sanctions clause (embargo appears only in force majeure, cl. 14).<br>• Payout: USD (cl. 5.1); automatic, no request; paid only if the threshold is met and the withholding tax document is filed through the platform (cl. 5.2); minimums PayPal $50, Skrill $100, Payoneer $50 (cl. 6.1–6.3); no default method (cl. 7.1); may charge a processing fee equal to "Additional Transaction Fees" (cl. 7.2); paid on/after the 15th of the month after the threshold is reached (cl. 7.5).<br>• Withholding: without the document, 30% on the taxable part; commission subject to withholding by "the relevant country(ies)" (cl. 5.2); rates per a linked structure page (cl. 5.3).<br>• Law: Hong Kong, HKIAC arbitration (cl. 15).<br>• Also has a forfeiture clause (cl. 7.3), context not read in full. | https://www.123rf.com/submit/agreement.php | n/s (© 2026) | Q | M |
| URF-2 | No payout request needed; payments arrive by the 17th; PayPal, Payoneer, Skrill. A contributor is official once valid ID is uploaded. | https://www.123rf.com/submit/photographersfaq.php | n/s | Q | M |
| URF-3 | Accepted IDs: passport, national ID card, driving licence, company incorporation documents. Must be of age of majority. | https://www.blog.123rf.com/get-started-as-a-123rf-contributor | 2020-06-22, upd 2022-12-07 | Σ | M |
| URF-4 | PayPal $50 / Skrill $100 / Payoneer $50; paid mid-month. Corroboration only. | https://www.blog.123rf.com/2-royalties-commissions-and-payment | 2014-02-03 | Q | L (stale) |

*D. Vecteezy*

| ID | Claim | Source URL | Published/upd | Read | Conf. |
|---|---|---|---|---|---|
| UVZ-1 | The Payment & Billing section has setup articles for PayPal and for Payoneer. The "What payment methods" article could not be read. | https://eezycontributors.zendesk.com/hc/en-us/sections/360003831652-Payment-Billing | n/s | Σ | M |
| UVZ-2 | PayPal: needs an active PayPal account that can receive payments. Payment eligibility also needs ID verification and tax info. No countries listed. | https://eezycontributors.zendesk.com/hc/en-us/articles/17535089639316-How-do-I-add-my-PayPal-payment-information-to-my-Contributor-account | 2023-07-19 | Q | M |
| UVZ-3 | Payoneer: connection usually approved in 3 business days. Vecteezy cannot control pending or declined Payoneer accounts. ID verification and tax info required. | https://eezycontributors.zendesk.com/hc/en-us/articles/17535251708948-How-do-I-add-my-Payoneer-payment-information-to-my-Contributor-account | 2023-08-17 | Q | M |
| UVZ-4 | Minimum $25 after taxes; automatic; amounts under $25 roll over. No payment without an approved tax form. | https://eezycontributors.zendesk.com/hc/en-us/articles/360029388671-What-is-the-minimum-payout-amount | 2020-04-16 | Q | M |
| UVZ-5 | Contributor sets a threshold between $25 and $2,000. Changes made between the 1st and 15th may apply next cycle. Payment method and tax info required. | https://eezycontributors.zendesk.com/hc/en-us/articles/27469902019988-Minimum-Payment-Threshold | 2024-06-11 | Q | H |
| UVZ-6 | Contributors are paid once a month. | https://www.vecteezy.com/blog/contributor/join-us | 2020-10-14, mod 2025-09-22 | Σ | M |
| UVZ-7 | Forms: W-8BEN (non-US individuals), W-9, W-8BEN-E; signed in the content manager. 30% on certain royalties to non-US persons, reduced via W-8BEN Part II. US TIN "on Line 6 of Part I" (context per summary: non-rights-holders). No approved form by the 10th → earnings roll over. Amounts withheld for missing or wrong forms are not refunded. | https://eezycontributors.zendesk.com/hc/en-us/articles/360039323612-Contributor-Tax-Information | n/s | Q | M (UX-1, UX-4) |
| UVZ-8 | Form 1042-S for non-US contributors covers US-sourced royalties only; see a tax adviser. | https://eezycontributors.zendesk.com/hc/en-us/articles/360057988011-Tax-basics-for-non-US-citizens-or-non-US-taxpayers | 2021-03-05 | Q | M |
| UVZ-9 | Ukraine row: article 12(2), film/TV 10.00%, images and other 10.00%. No treaty → 30%. | https://eezycontributors.zendesk.com/hc/en-us/articles/360040283911-What-is-the-Withholding-Rate-For-My-Country | 2021-06-11 | Q | M (aging) |
| UVZ-10 | General Terms (Eezy LLC, Bowling Green KY; Kentucky law) have no export or sanctions clause. This is not the contributor agreement, which could not be read (UG-3). | https://vecteezy.com/terms | 2025-10-06 | Q | M |

*E. Payout providers (their own pages)*

| ID | Claim | Source URL | Published/upd | Read | Conf. |
|---|---|---|---|---|---|
| UPP-1 | Ukrainian accounts were enabled to send and receive friends-and-family P2P payments and withdraw to Visa/Mastercard cards, with fee waivers; an update extended this through 2023-12-31. | https://newsroom.paypal-corp.com/2022-03-Expanding-PayPals-Money-Services-To-Help-Ukraine-Humanitarian-Efforts | 2022-03-17, upd 2023-08-22 | Q | M (P2P only; aging) |
| UPP-2 | PayPal is waiving some fees for sending to or receiving into Ukrainian accounts "until further notice". The commercial receiving rate is not listed. Conversion fees 3.0–4.0%. "Personal transactions are limited in availability." Withdrawals may not be possible in all markets. A linked Ukraine fees PDF has 31-Dec-2026 in its filename. | https://www.paypal.com/ua/digital-wallet/paypal-consumer-fees ; https://www.paypal.com/ua/webapps/mpp/paypal-fees | 2026-09-28 ; 2026-10-28 | Q | M |
| UPP-3 | PayPal legal page (Russia locale) lists Ukraine as send-only ("do not have the ability to receive payments"). | https://www.paypal.com/ru/legalhub/paypal/residence-full?locale.x=en_RU | 2013-06-20 | Q | L (stale; UX-6) |
| UPP-4 | Payoneer: most Ukrainian customers keep all services, including receiving from marketplaces and withdrawing to a bank. Services ceased in the Donetsk and Luhansk regions "as defined by the sanctions" by 2022-03-21. | https://payoneer.custhelp.com/app/answers/detail/a_id/40041/~/update:-ukraine | n/s | Q | M |
| UPP-5 | Payoneer: Donetsk and Luhansk accounts blocked from 2022-03-21; applies to the whole of both regions. Crimea not mentioned. | https://payoneer.custhelp.com/app/answers/detail/a_id/40109/~/ofac-sanctions-%E2%80%93-donetsk-and-luhansk---faq | n/s | Q | M |
| UPP-6 | Payoneer: withdraw in UAH, USD or EUR to your own bank (SWIFT for foreign-currency accounts). The fee is "usually fixed" and shown before confirming; minimum withdrawal "usually $50"; ID verification required. Marketing page. | https://www.payoneer.com/resources/how-to-withdraw-money-from-payoneer/ | 2025-08-22, mod 2025-12-19 | Q | M |
| UPP-7 | Skrill: serviced countries are those in the sign-up dropdown (not checked). Ukraine is not on the restricted list in §11.3 of the undated terms. | https://www.skrill.com/en/support/question/11/ ; https://www.skrill.com/fileadmin/content/pdf/legal/generalterms/EN.pdf | n/s | Σ / Q | L |

*F. US tax and sanctions (official sources)*

| ID | Claim | Source URL | Published/upd | Read | Conf. |
|---|---|---|---|---|---|
| UTX-1 | US–Ukraine Convention (signed 1994-03-04; general effective date 2001-01-01). Art. 12(2): source-state tax on royalties capped at 10% of gross. Art. 12(3): royalties include copyright of literary, artistic or scientific work (photographs not expressly named). Art. 22: limitation on benefits. | https://www.irs.gov/pub/irs-trty/ukrain.pdf | 1994 | Q | H |
| UTX-2 | IRS Treaty Table 1 (Rev. May 2023): Ukraine copyrights 10% (income code 12), article 12(2). The table page warns rates may not be bilateral and to check the treaty. | https://www.irs.gov/pub/irs-lbi/tax-treaty-table-1.pdf ; https://www.irs.gov/individuals/international-taxpayers/tax-treaty-tables | Rev. May 2023 ; page 2026-02-23 | Q | H |
| UTX-3 | Withhold 30% or the lower treaty rate on US-source royalties paid to nonresident aliens. A treaty reduction is claimed on W-8BEN. Payments are reported on 1042/1042-S even when exempt. | https://www.irs.gov/individuals/international-taxpayers/federal-income-tax-withholding-and-reporting-on-other-kinds-of-us-source-income-paid-to-nonresident-aliens | 2026-07-23 | Q | H |
| UTX-4 | W-8BEN instructions: line 5 SSN/ITIN for certain treaty claims (an ITIN is generally needed if no foreign TIN is given); line 6a foreign TIN, with exceptions and a 6b "not legally required" box; line 9 treaty country; line 10 required for royalty treaty claims; valid to the end of the third following calendar year. | https://www.irs.gov/instructions/iw8ben | Rev. 10/2021; page 2026-04-30 | Q | H |
| UTX-5 | In the 2006 W-8BEN, line 6 was the US TIN and line 7 the foreign TIN. | https://www.irs.gov/pub/irs-prior/fw8ben--2006.pdf | Rev. Feb 2006 | Q | H |
| USN-1 | OFAC programme page lists EO 13685 ("…Crimea Region of Ukraine", 2014-12-19) and EO 14065. Geographic scope is not described. | https://ofac.treasury.gov/sanctions-programs-and-country-information/ukraine-russia-related-sanctions | latest action 2026-10-09 | Σ | M |
| USN-2 | OFAC FAQ 1008 refers to "the comprehensive nature of the sanctions" on the so-called DNR and LNR regions of Ukraine (EO 14065). | https://ofac.treasury.gov/faqs/1008 | 2022-03-02 | Q | H |

*Derived:* the OFAC pages read name Crimea, DNR and LNR, not Ukraine as a whole. So "US-embargoed country/territory" clauses (UOA-2, UBF-1, UST-1) appear to reach those regions only. The cross-check should confirm this.

*Interpretation, not tax advice; the Principal should confirm with a tax adviser:*
- The 10% that Adobe and Vecteezy list for Ukraine matches Art. 12(2) and IRS Table 1.
- Whether stock licensing royalties count as "copyright of artistic work" is the agencies' classification.
- Dreamstime's and Vecteezy's "Line 6 of Part I = US TIN" matches the 2006 form layout (UTX-5), not the current one (UTX-4). This suggests those FAQ texts predate the current form.

*G. Generation APIs*

| ID | Claim | Source URL | Published/upd | Read | Conf. |
|---|---|---|---|---|---|
| UOA-1 | OpenAI lists "Ukraine (with certain exceptions)", with no footnote or explanation. Access outside listed countries can get an account blocked or suspended. | https://developers.openai.com/api/docs/supported-countries | n/s | Q | H (wording) |
| UOA-2 | OpenAI Services Agreement §16.11: no use in or for the benefit of US-embargoed countries or Restricted Party List persons; the customer warrants it and its end users are not located there. §6.5: prepaid Service Credits. §6.3: fees exclude taxes. | https://cdn.openai.com/osa/openai-services-agreement.pdf | v.010126 | Q | M |
| UOA-3 | Prepaid billing: minimum purchase $5 (default $10); credits expire after 1 year; non-refundable except listed cases. | https://help.openai.com/en/articles/8264778 | "9 days ago" ≈ 2026-11-05 (derived) | Q | H |
| UOA-4 | API credits can be bought with a credit or debit card. Prepaid and gift cards are not supported. The page refers to the supported-countries list. | https://help.openai.com/en/articles/7232916-why-was-my-credit-card-declined | n/s | Q | H |
| UOA-5 | GPT Image models may require API Organization Verification. Identity verification needs an original, physical government-issued ID from a supported country. One person can verify one organisation. | https://developers.openai.com/api/docs/guides/image-generation ; https://help.openai.com/en/articles/10910291 | n/s ; "7 days ago" ≈ 2026-11-07 | Q | H |
| UOA-6 | Secondary press: OpenAI's 2023 ChatGPT block in Ukraine was explained by sanctions on Crimea and the "LDNR", via a ministry letter that was not published. Report, not an OpenAI statement. | https://sundries.com.ua/en/openai-blocked-chatgpt-in-ukraine-in-order-not-to-violate-the-sanctions-that-have-been-applied-to-the-annexed-crimea-since-2014-ldnr/ | n/s | Σ | L |
| UGG-1 | Gemini API / AI Studio available regions list Ukraine with no qualifier. | https://ai.google.dev/gemini-api/docs/available-regions | 2026-10-22 | Q | H |
| UGG-2 | Gemini terms: use only within an available region; 18+; professional or business use; paid services billed through Cloud Billing under Google Cloud ToS §2, §14 and parts of §15. | https://ai.google.dev/gemini-api/terms | eff. 2026-03-23, upd 2026-04-28 | Q | H |
| UGG-3 | Cloud Billing: the billing-address country is permanent. Google restricts some regions, naming China, Crimea, Cuba, Iran, North Korea and Syria. Country decides payment methods. Individual vs business account type is permanent. Extra tax info may be needed. | https://docs.cloud.google.com/billing/docs/how-to/create-billing-account | 2026-11-10 | Q | H |
| UGG-4 | The Cloud Billing currency table has no Ukraine row; unlisted countries may be charged in USD. | https://docs.cloud.google.com/billing/docs/resources/currency | 2026-11-10 | Q | M |
| UGG-5 | Google Pay lists Ukraine for paying online and in apps; not specific to Cloud. | https://support.google.com/googlepay/answer/12429287 | n/s | Σ | L |
| UBF-1 | BFL non-EU Developer Terms apply if you live outside the EU.<br>• §2(a): not on the SDN list and not located or organised in a US-sanctioned jurisdiction.<br>• §6(l)–(m): export laws apply.<br>• Contract with Black Forest Labs Inc. under Delaware law.<br>• §7: payment processor such as Stripe; USD; prepaid credits expire after 12 months and are non-refundable; sales tax/VAT on the customer. | https://bfl.ai/legal/developer-terms-of-service | rev. 2026-08-04 | Q | H |
| UBF-2 | FLUX API Service Terms §3: prepaid credits at published prices; non-refundable. | https://bfl.ai/legal/flux-api-service-terms | 2026-08-04 | Q | H |
| UBF-3 | Credits are bought through Stripe with "all major credit cards". Auto top-up threshold minimum $5. No country restrictions stated. | https://docs.bfl.ml/account_management/credits_billing | n/s | Q | M |
| UST-1 | Stability ToS:<br>• §1: outside the UK/EU/CH, the contract is with Stability AI US Services Corporation (Delaware).<br>• §2(b): 18+.<br>• §12(j): no access in US-embargoed countries or territories; not on SDN/Denied/Entity lists.<br>• §7: third-party processors; non-refundable; credits expire after 1 year.<br>• California law. | https://stability.ai/terms-of-service | eff. 2026-09-30 | Q | H |
| UST-2 | Stability FAQ covers account, key and credits on the billing page, and invoicing via sales for large purchases. No country or payment-method info. | https://docs.stability.ai/faq | n/s | Σ | M |

### Neutral comparison: agencies

Agencies in alphabetical order. **Rows marked "carried" are copied from the A-0001 r2 comparison and were not re-researched.** FACTS status (F-ID V = VERIFIED, U = UNVERIFIED) is as of 2026-11-14. T-0006 is re-checking Adobe, Dreamstime and Vecteezy.

| | 123RF | Adobe Stock | Dreamstime | Vecteezy |
|---|---|---|---|---|
| AI labelling (carried) | AI category only [F-0018 V] | Gen-AI checkbox + fictional checkbox [F-0008 V] | Statement in description/title + AI category [F-0013 V] | Checkbox + dropdown; 2023 blog phrase [F-0028 U; A2 critical → T-0006] |
| Generator-licence statement (carried) | Explicit | Explicit | Explicit | Not found; general terms only. A "Vecteezy Contributor Agreement" article now exists, unread (UG-3) |
| Approved-tool list (carried) | None | None; examples | None | Dropdown, not public |
| AI people (carried) | Releases for identifiable people | Fictional with flag; real needs release | Conflicting (A-0001 C5) | Release if a real person is used |
| Editorial for AI (carried) | Not stated | Not allowed | Not stated | Not stated; A2 says excluded [F-0028 → T-0006] |
| Min resolution (carried) | 6 MP | 4 MP | 3 MP (2020) | 4 MP |
| Max size (carried) | 30 MB | 100 MP / 45 MB; route limits [F-0009 U] | Not a constraint (2020) | 50 MP / 50 MB |
| Format / colour (carried) | JPEG ≥80% | JPEG, sRGB | JPEG, sRGB (2020) | JPEG, sRGB, no resizing |
| Metadata limits (carried) | Not found | Title 70; keywords 49/50 [F-0010 V] | Not found | Title <100; 20–30 keywords [F-0030 U] |
| Metadata content rules (carried) | No copyrighted keywords or camera brand | No artist/person/IP names | English (2020) | English; no brand keywords |
| Upload methods (carried) | Web, FTP | Browser, FTP, CC apps [F-0011 U; A2: SFTP] | Web, app, FTP | Web dropzone |
| Quotas / entry gate (carried) | Not found | Weekly/queue caps unpublished; max 3 similar | Not found | 10-file application; block after 2 rejected batches |
| Review time (carried) | Not found | 2–5 business days | No figure | ≤20 business days |
| Royalty (carried) | 30–60%; $0.216–0.432 per subscription download | 33% / 35% video | 25–50% / 60% exclusive | Pro 50% / Free $5 per 1,000 |
| Exclusivity (carried) | Not stated | Not stated | Exclusive option | Non-exclusive |
| **Registration / verification for Ukraine** | **UNCLEAR**: no bar, no Ukraine signal (URF-1–3) | **YES (derived)**: no bar; Ukraine row in tax table; payout limits only RU/BY (UAD-1, -4, -7) | **YES (derived, 2022)**: paid Ukrainian contributors 2022–23; no bar found (UDT-1, -4) | **YES (derived)**: Ukraine row in tax table; no bar found (UVZ-9, -10) |
| **Identity verification** | Government ID required before review (URF-1, -3) | Name/country must match legal documents; email + phone verified to get paid (UAD-1, -3) | Full profile; no ID process published (UDT-1) | ID verification required for payouts (UVZ-2, -3) |
| **Payout methods** | PayPal, Payoneer, Skrill (URF-1, -2) | PayPal, Payoneer, Skrill (UAD-2) | Check, PayPal, Payoneer, Skrill (UDT-1) | PayPal, Payoneer (UVZ-1–3) |
| **Minimum payout** | PayPal $50 / Payoneer $50 / Skrill $100 (URF-1) | $25 (UAD-2, -3) | $100 (UDT-1) | $25 after tax; settable $25–$2,000 (UVZ-4, -5) |
| **Payout trigger / timing** | Automatic; on/after the 15th of the following month (URF-1, -2) | On request; 45 days after first sale; 7–10 business days (UAD-2, -3) | On request; a few days to 1 week (UDT-1) | Automatic, monthly (UVZ-4–6) |
| **Payout fees (agency)** | Possible processing fee, amount not stated (URF-1) | Not published | Not published | Not published |
| **Provider status in Ukraine** | Same for all four agencies (provider pages): Payoneer YES except Donetsk and Luhansk regions (UPP-4–6); PayPal UNCLEAR for commercial payouts (UPP-1–3, UX-6); Skrill UNCLEAR (UPP-7) | | | |
| **Tax form** | "Withholding tax document" on the platform; form not named (URF-1) | W-8BEN in Tax Center (UAD-5, -6) | W-8BEN online (UDT-3) | W-8BEN in content manager (UVZ-7) |
| **Ukraine rate / treaty field** | Structure page not readable (UG-2) | 10% / 10%, art. 12(2); rate field (UAD-6, -7) | Part II required; treaty list not readable (UDT-3, UG-1) | 10% / 10%, art. 12(2); Part II (UVZ-7, -9) |
| **TIN for treaty claim** | Not stated | Not required (UAD-5) | US TIN (ITIN) required (UDT-3) | US TIN, "line 6" (UVZ-7); see UX-1 |
| **Withholding default / scope** | 30%; "relevant country(ies)", not limited to US (URF-1) | 30% maximum; US sales (UAD-2, -5) | 30%; US buyers only (UDT-3) | 30%; US downloads (UVZ-7–9) |
| **Sanctions / region notes** | None in agreement (URF-1) | Payout limits RU/BY only; 2012 embargo list (UAD-4, -9) | None found (UG-1) | None in general terms (UVZ-10) |

### Neutral comparison: APIs

| API | Ukraine availability | Region notes | Account and payment requirements (where published) |
|---|---|---|---|
| OpenAI | **YES, with unnamed exceptions** (UOA-1) | §16.11 US-embargo bar (UOA-2). Exceptions not named by OpenAI; Crimea/DNR/LNR is interpretation (USN-1, -2; UOA-6, secondary) | Prepaid credits, $5 minimum, expire after 1 year; credit/debit card; no prepaid or gift cards; Organization Verification with government ID may be needed for GPT Image (UOA-3–5) |
| Google Gemini | **YES** (UGG-1) | Cloud Billing names Crimea as restricted (UGG-3) | 18+, business use; Cloud Billing account with permanent country; no Ukraine currency row, USD possible; payment methods for Ukraine not read (UGG-2–4, UG-7) |
| BFL | **NOT BARRED by terms; UNCLEAR in practice** (no country list) (UBF-1) | Bars US-sanctioned jurisdictions; non-EU terms apply to a Ukraine resident (derived) | Stripe, major credit cards; credits non-refundable, expire after 12 months; USD (UBF-1–3) |
| Stability AI | **NOT BARRED by terms; UNCLEAR in practice** (no country list) (UST-1) | §12(j) US-embargoed countries/territories | 18+; credits non-refundable, expire after 1 year; processor not named; contract with Stability AI US Services Corp (UST-1, -2) |

### contradictions (reported, not resolved)
- **UX-1** TIN for a treaty claim: Adobe says no US or foreign TIN is needed (UAD-5). Dreamstime says a US TIN/ITIN is required (UDT-3). Vecteezy puts a US TIN on "line 6" (UVZ-7). The IRS says SSN/ITIN on line 5 for certain claims, foreign TIN on line 6a with exceptions, and line 10 for royalties (UTX-4).
- **UX-2** Withholding scope: Dreamstime says US buyers only (UDT-3), Vecteezy US downloads (UVZ-8), Adobe US sales (UAD-5). 123RF's agreement is not limited to the US (URF-1).
- **UX-3** Vecteezy minimum: fixed $25 (2020, UVZ-4) vs a settable $25–$2,000 (2024, UVZ-5).
- **UX-4** Vecteezy without a form: "no payment" (UVZ-4) vs "rolls over" and "withheld amounts not refunded" (UVZ-7).
- **UX-5** Adobe without a form: payout allowed if you accept 30% (UAD-3) vs "you still need" a form to request payout (UAD-5).
- **UX-6** PayPal in Ukraine: send-only (2013, UPP-3) vs P2P receive and withdraw (2022–23, UPP-1) vs a fee waiver for receiving "until further notice" (2026, UPP-2). Commercial receiving is not stated anywhere.
- **UX-7** 123RF contracting party: "123RF Limited" (preamble) vs "Inmagine Lab Pte Ltd" (footer) (URF-1).
- **UX-8** Google: Gemini lists Ukraine with no qualifier (UGG-1), while Cloud Billing names Crimea as restricted (UGG-3).
- **UX-9** Dreamstime labels Payoneer "Dreamstime Prepaid MasterCard" (UDT-1), which looks like legacy wording; whether payouts go to a Payoneer account is unclear.
- **UX-10** Adobe's tax FAQ column instruction, as summarised, differs from the rate-table headings (UAD-6 vs UAD-7). It makes no difference for Ukraine (both rates 10%) and may be a summary artefact.

### gaps (pages checked)
- **UG-1 Dreamstime:** /terms and /termcond_popup.php returned client errors; tax_countries.php and faq_search (earnings) blocked by robots.txt. No country or sanctions text found.
- **UG-2 123RF:** https://www.123rf.com/tax/taxtreaty.php not on the allowlist. FAQ, contribute page and sign-up blog (2025-11-10, video only) checked; no Ukraine signal.
- **UG-3 Vecteezy:** Contributor Agreement (article 20574579753236) failed twice; "What payment methods" (360029388311) failed twice; "How do I become" and "Submission Quotas" failed. Side note for T-0006: an agreement article now exists, whereas A-0001 G4 said none was public.
- **UG-4 Adobe:** current General Terms (adobe.com/legal/terms.html) not on the allowlist; only the 2012 PDF was read.
- **UG-5 Skrill:** the Ukraine entry in the sign-up dropdown was not checked (needs account creation, out of scope).
- **UG-6 PayPal:** no official statement found on receiving commercial or mass payouts into Ukrainian accounts; the body of the HELP1003 article did not load (JavaScript).
- **UG-7 Google:** the payment-options tool redirected to a host not on the allowlist; the Gemini billing doc redirected to aistudio.google.com, also not on the allowlist.
- **UG-8 OpenAI:** exceptions not named on the developer page; the help-centre version failed; the ID-country list for Organization Verification is not published.
- **UG-9 BFL and Stability:** no country lists. Stability's payment processor is not named; its knowledge-base billing page shows titles only.
- **UG-10 Fees:** no agency publishes payout fees except 123RF's unquantified clause. Payoneer's fee is unstated.
- **UG-11 Ukrainian-side rules** (currency control, martial-law limits, domestic tax) not researched; out of scope and an adviser topic.
- **UG-12** Agencies' sign-up country dropdowns not checked (account creation out of scope).
- **UG-13** Every page was read through the summarising tool (AM-0002).

### implications (options; predicted impact)
1. **Agency choice (S):** the payout floor ranges from $25 (Adobe, Vecteezy) through $50 (123RF via PayPal or Payoneer) to $100 (Dreamstime). 123RF and Vecteezy pay automatically; Adobe and Dreamstime pay on request. Any subset is open; each still needs VERIFIED facts (DC-PS§3.3).
2. **Payout route (S):** Payoneer is the only provider whose own pages confirm Ukraine service, and all four agencies offer it. PayPal and Skrill stay UNCLEAR until confirmed with the provider or by the account holder.
3. **Tax step (S; adviser):** every agency needs tax info before payout or to avoid 30% withholding. The treaty rate is 10% where published. UX-1 (TIN) should be settled with a tax adviser and/or agency tax support before filing.
4. **Occupied-territory dependency (S):** Payoneer's block covers the whole of Donetsk and Luhansk regions, and API embargo clauses likely reach Crimea, DNR and LNR (interpretation). Which facts apply depends on Q-?3.
5. **API choice (S):** Google is unqualified. OpenAI adds unnamed exceptions and possible ID verification. Whether BFL and Stability accept a Ukrainian-issued card is undocumented. A small test purchase would settle it, but that is a payment, R3 under K§6.1, so it needs the Principal's approval.
6. **Register classification (S, possibly I):** TTL class for agency tax-procedure facts (Q-?1); keys for provider, treaty and sanctions facts outside the brief's scheme (Q-?2).
7. **T-0006 input (S):** the Vecteezy agreement article (UG-3) may close A-0001 G4 for Vecteezy.

### facts for register
All rows UNVERIFIED and read via summary (AM-0002). F-IDs are assigned by the orchestrator. Accessed 2026-11-14. Proposed TTL basis (L6§5.2): eligibility, payout and availability are platform policy (90 d), by analogy with DR-0009 Q1. Agency tax-procedure rows are proposed at 90 d (Q-?1). IRS, treaty and OFAC rows are laws/tax (180 d). PayPal fee rows are price data (30 d). Keys marked † are proposed outside the brief (Q-?2).

| F-? | Key | Statement | Scope | Source | Published | TTL |
|---|---|---|---|---|---|---|
| F-? | PS-AGENCY-ELIG-adobestock-UA | Contributor must be 18+, accept the agreement, and have name/email/country of residence matching legal documents; no country restriction stated | Adobe Stock | https://helpx.adobe.com/stock/contributor/get-started/manage-your-account/account-submission-guidelines.html | 2026-09-03 | 90 d |
| F-? | PS-AGENCY-ELIG-adobestock-UA | Payout-provider restrictions published only for Russia and Belarus; Ukraine not mentioned | Adobe Stock | https://helpx.adobe.com/stock/contributor/payments-earnings/payment-taxes/region-specific-payment-information.html | 2026-09-14 | 90 d |
| F-? | PS-AGENCY-ELIG-adobestock-UA | Payout requires verified email and phone and a first sale at least 45 days earlier | Adobe Stock | https://helpx.adobe.com/stock/contributor/payments-earnings/payment-taxes/request-payment-content.html | 2026-06-11 | 90 d |
| F-? | PS-AGENCY-ELIG-dreamstime-UA | Registration free; full profile (name) required to sell; no country, age or ID-verification rule published | Dreamstime | https://www.dreamstime.com/faqs-detail-2 | n/s | 90 d |
| F-? | PS-AGENCY-ELIG-dreamstime-UA | Dreamstime paid Ukrainian contributors 100% royalties 2022-02-24 to 2023-02-27 and hosted about 30,000 Ukrainian portfolios (historical indicator) | Dreamstime | https://www.dreamstime.com/blog/let-s-all-stand-ukraine-57652 | 2022-03-11 | 90 d |
| F-? | PS-AGENCY-ELIG-123rf-UA | Contributor must be 18+ and submit at least one valid government-issued ID; content reviewed only after ID | 123RF | https://www.123rf.com/submit/agreement.php | n/s | 90 d |
| F-? | PS-AGENCY-ELIG-123rf-UA | Accepted IDs: passport, national ID card, driving licence, company incorporation documents | 123RF | https://www.blog.123rf.com/get-started-as-a-123rf-contributor | upd 2022-12-07 | 90 d |
| F-? | PS-AGENCY-ELIG-123rf-UA | Contributor agreement has no country-eligibility or sanctions clause | 123RF | https://www.123rf.com/submit/agreement.php | n/s | 90 d |
| F-? | PS-AGENCY-ELIG-vecteezy-UA | ID verification and tax information required to receive payments | Vecteezy | https://eezycontributors.zendesk.com/hc/en-us/articles/17535089639316-How-do-I-add-my-PayPal-payment-information-to-my-Contributor-account | 2023-07-19 | 90 d |
| F-? | PS-AGENCY-ELIG-vecteezy-UA | Site Terms of Use (Eezy LLC, Kentucky law) contain no export or sanctions clause; contributor agreement unread | Vecteezy | https://vecteezy.com/terms | 2025-10-06 | 90 d |
| F-? | PS-AGENCY-PAYOUT-adobestock-UA | Payout providers PayPal, Payoneer (contributors outside US) or Skrill; one selected | Adobe Stock | https://helpx.adobe.com/stock/contributor/payments-earnings/payment-taxes/payment-requirements.html | 2026-06-11 | 90 d |
| F-? | PS-AGENCY-PAYOUT-adobestock-UA | Minimum payout US$25 | Adobe Stock | same | 2026-06-11 | 90 d |
| F-? | PS-AGENCY-PAYOUT-adobestock-UA | Funds typically deposited 7–10 business days after request | Adobe Stock | https://helpx.adobe.com/stock/contributor/payments-earnings/payment-taxes/request-payment-content.html | 2026-06-11 | 90 d |
| F-? | PS-AGENCY-PAYOUT-dreamstime-UA | Payment request possible at a balance of $100 or more | Dreamstime | https://www.dreamstime.com/faqs-detail-2 | n/s | 90 d |
| F-? | PS-AGENCY-PAYOUT-dreamstime-UA | Methods: bank check, PayPal, Payoneer (Dreamstime Prepaid MasterCard), Skrill | Dreamstime | same | n/s | 90 d |
| F-? | PS-AGENCY-PAYOUT-123rf-UA | Minimums: PayPal US$50, Skrill US$100, Payoneer US$50 | 123RF | https://www.123rf.com/submit/agreement.php | n/s | 90 d |
| F-? | PS-AGENCY-PAYOUT-123rf-UA | Payments automatic, on/after the 15th of the month after the threshold is reached; no default method | 123RF | same | n/s | 90 d |
| F-? | PS-AGENCY-PAYOUT-123rf-UA | 123RF may charge a processing fee equal to "Additional Transaction Fees" (amount unpublished) | 123RF | same | n/s | 90 d |
| F-? | PS-AGENCY-PAYOUT-vecteezy-UA | Payout via PayPal or Payoneer | Vecteezy | https://eezycontributors.zendesk.com/hc/en-us/articles/17535251708948-How-do-I-add-my-Payoneer-payment-information-to-my-Contributor-account | 2023-08-17 | 90 d |
| F-? | PS-AGENCY-PAYOUT-vecteezy-UA | Payment threshold set by the contributor between $25 and $2,000 | Vecteezy | https://eezycontributors.zendesk.com/hc/en-us/articles/27469902019988-Minimum-Payment-Threshold | 2024-06-11 | 90 d |
| F-? | PS-AGENCY-PAYOUT-vecteezy-UA | Payouts automatic, once a month | Vecteezy | https://eezycontributors.zendesk.com/hc/en-us/articles/360029388671-What-is-the-minimum-payout-amount | 2020-04-16 | 90 d |
| F-? | PS-AGENCY-TAX-adobestock-UA | Non-US individuals submit W-8BEN in the Tax Center; maximum rate withheld until validated | Adobe Stock | https://helpx.adobe.com/stock/contributor/payments-earnings/payment-taxes/tax-faq-non-us-citizens.html | 2026-06-11 | 90 d |
| F-? | PS-AGENCY-TAX-adobestock-UA | Ukraine withholding 10% (images/other) and 10% (film/TV), treaty article 12(2) | Adobe Stock | https://helpx.adobe.com/stock/contributor/payments-earnings/payment-taxes/tax-witholding-rates-country.html | 2026-10-09 | 90 d |
| F-? | PS-AGENCY-TAX-adobestock-UA | No US or foreign TIN required for a valid W-8 (UX-1) | Adobe Stock | https://helpx.adobe.com/stock/contributor/payments-earnings/payment-taxes/tax-faq-non-us-citizens.html | 2026-06-11 | 90 d |
| F-? | PS-AGENCY-TAX-dreamstime-UA | Non-US contributors: withholding only on sales to US buyers; 30% without a W-8BEN | Dreamstime | https://www.dreamstime.com/faqs-detail-6 | n/s | 90 d |
| F-? | PS-AGENCY-TAX-dreamstime-UA | Treaty rate requires W-8BEN Parts I and II and a US TIN (ITIN) (UX-1) | Dreamstime | same | n/s | 90 d |
| F-? | PS-AGENCY-TAX-123rf-UA | Withholding tax document must be filed on the platform before payment; otherwise 30% on the taxable part | 123RF | https://www.123rf.com/submit/agreement.php | n/s | 90 d |
| F-? | PS-AGENCY-TAX-123rf-UA | Withholding rates follow the structure at https://www.123rf.com/tax/taxtreaty.php (unread) | 123RF | same | n/s | 90 d |
| F-? | PS-AGENCY-TAX-vecteezy-UA | Non-US individuals sign W-8BEN in the content manager; treaty reduction via Part II | Vecteezy | https://eezycontributors.zendesk.com/hc/en-us/articles/360039323612-Contributor-Tax-Information | n/s | 90 d |
| F-? | PS-AGENCY-TAX-vecteezy-UA | Ukraine withholding 10% (images/other) and 10% (film/TV), article 12(2); no treaty 30% | Vecteezy | https://eezycontributors.zendesk.com/hc/en-us/articles/360040283911-What-is-the-Withholding-Rate-For-My-Country | 2021-06-11 | 90 d |
| F-? | PS-AGENCY-TAX-vecteezy-UA | Without an approved form by the 10th, earnings roll over; amounts withheld for missing or wrong forms are not refunded | Vecteezy | https://eezycontributors.zendesk.com/hc/en-us/articles/360039323612-Contributor-Tax-Information | n/s | 90 d |
| F-? | PS-TAX-US-UA † | US–Ukraine treaty Art. 12(2) caps source-state tax on royalties at 10% of gross | US/Ukraine | https://www.irs.gov/pub/irs-trty/ukrain.pdf | 1994 | 180 d |
| F-? | PS-TAX-US-UA † | IRS Table 1: Ukraine copyright royalties 10%, article 12(2) | US/Ukraine | https://www.irs.gov/pub/irs-lbi/tax-treaty-table-1.pdf | Rev. May 2023 | 180 d |
| F-? | PS-TAX-US-UA † | W-8BEN: SSN/ITIN on line 5 for certain treaty claims; foreign TIN on line 6a (exceptions; 6b); line 10 required for royalty claims; valid to the end of the third following calendar year | US | https://www.irs.gov/instructions/iw8ben | Rev. 10/2021 | 180 d |
| F-? | PS-SANCT-US-UA † | US sanctions comprehensively cover the so-called DNR and LNR regions of Ukraine (EO 14065) | US/Ukraine | https://ofac.treasury.gov/faqs/1008 | 2022-03-02 | 180 d |
| F-? | PS-SANCT-US-UA † | EO 13685 prohibits certain transactions with respect to the Crimea region of Ukraine | US/Ukraine | https://ofac.treasury.gov/sanctions-programs-and-country-information/ukraine-russia-related-sanctions | n/s | 180 d |
| F-? | PS-PAYPROV-payoneer-UA † | Ukrainian customers can receive marketplace payments and withdraw to a bank; service ceased in Donetsk and Luhansk regions from 2022-03-21 | Payoneer | https://payoneer.custhelp.com/app/answers/detail/a_id/40041/~/update:-ukraine | n/s | 90 d |
| F-? | PS-PAYPROV-paypal-UA † | PayPal waives some fees on sending to or receiving into Ukrainian accounts until further notice | PayPal | https://www.paypal.com/ua/webapps/mpp/paypal-fees | 2026-10-28 | 30 d |
| F-? | PS-PAYPROV-paypal-UA † | Ukrainian accounts enabled for P2P receive and withdrawal to Visa/Mastercard (2022; extended through 2023-12-31); commercial receiving not stated | PayPal | https://newsroom.paypal-corp.com/2022-03-Expanding-PayPals-Money-Services-To-Help-Ukraine-Humanitarian-Efforts | 2022-03-17 | 90 d |
| F-? | PS-PAYPROV-skrill-UA † | Ukraine not on Skrill's restricted list; serviced countries defined by the sign-up dropdown (unchecked) | Skrill | https://www.skrill.com/fileadmin/content/pdf/legal/generalterms/EN.pdf | n/s | 90 d |
| F-? | PS-TOOL-AVAIL-openai-UA | OpenAI API lists "Ukraine (with certain exceptions)"; exceptions not named | OpenAI API | https://developers.openai.com/api/docs/supported-countries | n/s | 90 d |
| F-? | PS-TOOL-AVAIL-openai-UA | Services Agreement §16.11 bars use in or for US-embargoed countries | OpenAI API | https://cdn.openai.com/osa/openai-services-agreement.pdf | v.010126 | 90 d |
| F-? | PS-TOOL-AVAIL-openai-UA | Prepaid credits: $5 minimum, expire after 1 year, non-refundable | OpenAI API | https://help.openai.com/en/articles/8264778 | ≈2026-11-05 | 90 d |
| F-? | PS-TOOL-AVAIL-openai-UA | Credits payable by credit or debit card; prepaid and gift cards not supported | OpenAI API | https://help.openai.com/en/articles/7232916-why-was-my-credit-card-declined | n/s | 90 d |
| F-? | PS-TOOL-AVAIL-openai-UA | GPT Image may require Organization Verification with an original government ID from a supported country | OpenAI API | https://help.openai.com/en/articles/10910291 | ≈2026-11-07 | 90 d |
| F-? | PS-TOOL-AVAIL-gemini-UA | Gemini API available regions list Ukraine with no qualifier | Gemini API | https://ai.google.dev/gemini-api/docs/available-regions | 2026-10-22 | 90 d |
| F-? | PS-TOOL-AVAIL-gemini-UA | Paid services billed via Cloud Billing; 18+; business use only | Gemini API | https://ai.google.dev/gemini-api/terms | 2026-04-28 | 90 d |
| F-? | PS-TOOL-AVAIL-gemini-UA | Cloud Billing restricts certain regions including Crimea; billing country permanent and determines payment methods | Google Cloud | https://docs.cloud.google.com/billing/docs/how-to/create-billing-account | 2026-11-10 | 90 d |
| F-? | PS-TOOL-AVAIL-gemini-UA | No Ukraine row in the Cloud Billing currency table; unlisted countries may be charged in USD | Google Cloud | https://docs.cloud.google.com/billing/docs/resources/currency | 2026-11-10 | 90 d |
| F-? | PS-TOOL-AVAIL-bfl-UA | No country list; Developer Terms bar users located or organised in a US-sanctioned jurisdiction | BFL API | https://bfl.ai/legal/developer-terms-of-service | 2026-08-04 | 90 d |
| F-? | PS-TOOL-AVAIL-bfl-UA | Credits bought via Stripe with major credit cards; non-refundable; expire after 12 months; USD | BFL API | https://docs.bfl.ml/account_management/credits_billing ; https://bfl.ai/legal/developer-terms-of-service | n/s ; 2026-08-04 | 90 d |
| F-? | PS-TOOL-AVAIL-stability-UA | No country list; ToS §12(j) bars access in US-embargoed countries or territories | Stability API | https://stability.ai/terms-of-service | 2026-09-30 | 90 d |
| F-? | PS-TOOL-AVAIL-stability-UA | Outside UK/EU/CH the contract is with Stability AI US Services Corp; 18+; credits non-refundable, expire after 1 year | Stability API | same | 2026-09-30 | 90 d |

### open questions
- OQ1: Does the Principal reside in Crimea or in Donetsk or Luhansk oblast? (raised as Q-?3)
- OQ2: Can a Ukrainian PayPal account receive agency (commercial or mass) payouts? (UX-6, UG-6)
- OQ3: Is Ukraine in Skrill's sign-up dropdown? (UG-5)
- OQ4: What rate does 123RF apply for Ukraine, and does it withhold on non-US sales? (UG-2, UX-2)
- OQ5: What are Dreamstime's treaty list and terms? (UG-1)
- OQ6: What does the Vecteezy Contributor Agreement say? (UG-3)
- OQ7: Which TIN does the Principal need for a treaty claim at each agency? Adviser topic. (UX-1)
- OQ8: Do BFL's and Stability's payment processors accept Ukrainian-issued cards? (UG-9)
- OQ9: What exactly are OpenAI's Ukraine exceptions? Confirm with OpenAI support. (UG-8)

criteria:
1 ✓ evidence: a YES / NO / UNCLEAR verdict with sources for all 4 in-scope agencies (comparison row; UAD-1/4/7, UDT-1/4, URF-1–3, UVZ-2/9/10); Magnific excluded per DR-0018 (scope note)
2 ✓ evidence: methods and minimums for all 4 (UAD-2/3, UDT-1, URF-1/2, UVZ-1–5); fees where published (123RF only; others marked not published); provider pages UPP-1–7
3 ✓ evidence: form names (W-8BEN for 3 agencies; 123RF's unnamed document), treaty fields (Adobe rate field; Part II at Dreamstime and Vecteezy), Ukraine 10% where published, IRS UTX-1–5; interpretation flagged for adviser
4 ✓ evidence: USN-1/2, UAD-4/9, UPP-4/5/7, UGG-3, UOA-1/2, UBF-1, UST-1
5 ✓ evidence: agency comparison table (T-0001 rows carried with F-ID status + 13 new rows) and API table
6 ✓ evidence: facts rows under PS-AGENCY-ELIG/PAYOUT/TAX-<agency>-UA with TTLs; extra keys marked † (Q-?2)
7 ✓ evidence: four APIs: availability verdicts, OpenAI exceptions investigated (UOA-1/2/6, USN-1/2; unnamed by OpenAI, interpretation flagged), payment requirements, PS-TOOL-AVAIL-*-UA rows
8 ✓ evidence: UX-1–UX-10, UG-1–UG-13, OQ1–OQ9
self-check: P-RES§3 ✓ · L6 ✓ · scope ✓

```
=== END RESEARCH ===
```

```
=== QBATCH PS-MAIN-T-0003 ===
from: RES (task PS-MAIN-T-0003)   to: ORCH-PS-MAIN
project: PS-MAIN   risk: R1
refs: RESEARCH PS-MAIN-T-0003 · L6§5.2 · DR-0009 · DR-0006
Q-?1 [impact: S (I if made a standing rule) | blocks: none — only the TTL of filed rows]
Context: L6§5.2 has "platform policies 90 d" and "laws and tax rules 180 d". An agency's tax-form procedure is agency policy, but it restates US tax rules.
Question: Which TTL class applies to PS-AGENCY-TAX-<agency>-UA rows?
A) 90 d (agency policy)   B) 180 d (tax rules)   C) split: agency-procedure rows 90 d, IRS/treaty rows 180 d
Recommended: C — the agency procedure changes like policy; the treaty and IRS text change like law.
Source: L6§5.2; DR-0009 Q1 (royalty terms classed as policy)
Q-?2 [impact: S | blocks: none — register filing only]
Context: Some facts fall outside the brief's key scheme: payout-provider status, US treaty and W-8BEN rules, and OFAC region sanctions.
Question: How should these rows be keyed?
A) adopt PS-PAYPROV-<provider>-UA, PS-TAX-US-UA, PS-SANCT-US-UA   B) duplicate them into each agency's PAYOUT/TAX key   C) keep them as report notes only, not filed
Recommended: A — one fact, one row, no duplication across four agencies (DR-0022).
Source: BRIEF criterion 6; DR-0009; DR-0022
Q-?3 [impact: S | blocks: none for this report — decides which sanctions-related facts apply at agency/API selection]
Context: Payoneer blocks the whole of the Donetsk and Luhansk regions. OFAC comprehensively sanctions Crimea, DNR and LNR, and the API terms bar US-embargoed territories.
Question: Does the Principal reside in Crimea or in Donetsk or Luhansk oblast? (yes/no only; no further detail needed)
A) No — region notes do not apply   B) Yes — re-assess Payoneer and API eligibility before selection
Recommended: ask the Principal for a yes/no answer — it is a personal fact governance cannot settle (L2§3.3).
Source: UPP-4/5, USN-1/2, UOA-2, UBF-1, UST-1; DR-0006
=== END QBATCH ===
```

Files (read only, none written):
- /tmp/pack_T-0003.md
- /home/claude/ai-sys/projects/PS-MAIN/research/PS-MAIN-A-0001__agency-landscape-research__r2.md
- /home/claude/ai-sys/projects/PS-MAIN/research/PS-MAIN-A-0003__generation-api-options-research__r2.md
- /home/claude/ai-sys/registers/DECISIONS.md
- /home/claude/ai-sys/registers/FACTS.md (read to tag the carried T-0001 rows with their F-ID status)

The packet's filing location under /home/claude/ai-sys/projects/PS-MAIN/research/ is yours to choose (L3§8).