<!-- artifact: PS-MAIN-A-0006 · task: PS-MAIN-T-0003 · revision: r2 · status: SUBMITTED (A1 re-audit next) · filed by ORCH-PS-MAIN 2026-11-14 · producer: researcher (Claude Opus), same chat as r1 · copied from the agent hand-back (no transcript on disk); content unchanged -->

Nine audit findings answered: eight FIXED, and FND-7 FIXED with a note (the full §7(f) text supports the phrase A1 questioned). DR-0027 and DR-0029 applied. No new questions, so no QBATCH.

## Response to AUDIT PS-MAIN-T-0003 r1 A1

| FND | Sev. | Status | What changed |
|---|---|---|---|
| FND-1 | Major | FIXED | Vecteezy tax article re-read 2026-11-14. UVZ-7 now quotes it: an ITIN is not required for the treaty rate "as long as you are the rights holder for all submitted content"; only non-rights-holders need a US TIN on Line 6. Updated: Vecteezy cell, UX-1 (a rights holder at Adobe or Vecteezy needs no TIN, so the two agree), answer item 4, implication 3, OQ7. |
| FND-2 | Major | FIXED | W-8BEN instructions re-read. UTX-4 quotes them: line 10 used only for conditions not covered by line 9 and Part III; royalty claimants complete it "if the treaty contains different withholding rates for different types of royalties". Line 5 quoted with its alternative: SSN/ITIN on line 5 "or" a foreign TIN on line 6. PS-TAX-US-UA row split and corrected. Whether line 10 applies to Ukraine flagged as interpretation for the adviser. |
| FND-3 | Major | FIXED | One evidence standard for all four agencies (stated before the comparison table). Withholding tables no longer count. Vecteezy YES → UNCLEAR. Adobe stays YES (derived), only on UAD-1 + UAD-4; UAD-7 removed from its basis. Dreamstime YES on its 2022–23 record of paying Ukrainian contributors. 123RF UNCLEAR. |
| FND-4 | Minor | FIXED | Page access recorded (see "Page access"). In r1 both pages were fetched at the cited URL, no redirect reported, and returned real content. In r2 the same URLs returned what A1 saw: Dreamstime title only, 123RF the homepage (canonical https://www.123rf.com). UDT-3, URF-1 and dependent rows now confidence L, flagged "single read, not reproduced" (UG-14); the cross-check must confirm them before they leave UNVERIFIED. |
| FND-5 | Minor | FIXED | UPP-4 dated ≈ March 2022 (derived: "will cease", OFAC deadline 2022-03-21, blank date placeholders). Confidence L, flagged stale. "Most" customers now quoted. r2 re-read did return "marketplaces and clients" (A1's did not), kept and flagged for the cross-check. Payoneer verdict now rests mainly on UPP-6 (2025). Added UX-11 and UG-15. |
| FND-6 | Minor | FIXED | UPP-2: both URLs return the same page, "Last Updated: 28, October 2026" (r1's 2026-09-28 was wrong). 4.0% sending / 3.0% converting labelled as the South East Europe values covering Ukraine; page-wide range 2.5–4.5%. |
| FND-7 | Note | FIXED (with note) | UBF-1 now quotes §7(f) in full. Its second sentence (not seen by A1) says BFL may charge, and the customer pays, sales, use, VAT and similar taxes on use of FLUX. That supports the r1 phrase; kept, flagged for the cross-check. |
| FND-8 | Note | FIXED (aid) | Added a "#" statement number per key so the orchestrator can merge or suffix at filing. |
| FND-9 | Note | FIXED | Current OFAC scope checked. EO 14065 §1(a)(i) covers the so-called DNR/LNR regions "or such other regions of Ukraine as may be determined" by Treasury in consultation with State; GL 18 repeats this. Crimea under EO 13685 and 31 CFR 589.306. No determination naming any further region found (pages in UG-16), so no extra regions to put to the Principal. The open "such other regions" clause noted for the cross-check. |

Answers applied: Q-?1 → C and Q-?2 → A (DR-0027): † marks gone, TTLs split. Q-?3 → the Principal does not live in Crimea, Donetsk or Luhansk (DR-0029); implication 4 and OQ1 updated. Everything A1 confirmed is unchanged.

```
=== RESEARCH PS-MAIN-T-0003 r2 ===
from: RES (Deep Research chat, task PS-MAIN-T-0003, revision r2)   to: ORCH-PS-MAIN
project: PS-MAIN   risk: R1
stamp: K@1.0.0 DC-PS@1.0.0 L2@1.0.0 L3@1.0.0 L6@1.0.0 P-RES@1.0.0 (+ AM-0001, AM-0002, AM-0008)
refs: BRIEF PS-MAIN-T-0003 · PS-MAIN-A-0006 r1 · AUDIT PS-MAIN-T-0003 r1 A1 · L4§7.1 · PS-MAIN-A-0001 r2 · PS-MAIN-A-0003 r2 · DR-0006 · DR-0011 · DR-0015 · DR-0018 · DR-0019 · DR-0023 · DR-0027 · DR-0029
```

**question:** For each in-scope ACCEPTS agency: can a Ukraine-resident contributor register and verify? Which payout methods and minimums apply? Which tax steps apply? For the four APIs: can a Ukraine-resident customer sign up and pay?
**decision informed:** the Principal's choice of agencies (DR-0003, DR-0019) and API (DR-0008). Options only, no recommendation (P-RES§1.1).
**scope note:** Magnific skipped (DR-0018). In scope: 123RF, Adobe Stock, Dreamstime, Vecteezy, plus OpenAI, Google Gemini, BFL and Stability AI.

**answer** · confidence: medium (payout: medium–high; tax: medium; eligibility: medium–low; payout-provider side: medium–low)
1. Eligibility, judged on evidence about registration or service only: Adobe Stock YES (derived) — its region page restricts payouts only in Russia and Belarus. Dreamstime YES — it paid Ukrainian contributors in 2022–23 (aging evidence). 123RF and Vecteezy UNCLEAR — nothing bars Ukraine, but no service evidence either.
2. Payout methods and minimums: Adobe PayPal, Payoneer or Skrill, min $25. Dreamstime bank check, PayPal, Payoneer or Skrill, min $100. 123RF PayPal, Payoneer or Skrill, min $50 / $50 / $100 (agreement read once and not reproduced, plus a 2014 blog). Vecteezy PayPal or Payoneer, min $25, settable up to $2,000. Only 123RF mentions a payout fee, no amount.
3. Payout providers: Payoneer's 2025 guide describes withdrawals to Ukrainian banks; its region-exclusion page (Donetsk, Luhansk) dates from about 2022. PayPal's pages conflict on whether Ukrainian accounts can receive (commercial) payments. Skrill UNCLEAR.
4. Tax: all four use US withholding, 30% by default. Adobe and Vecteezy list Ukraine at 10%, article 12(2), matching the IRS table. A rights holder needs no TIN at Adobe or Vecteezy. Dreamstime's FAQ (one read, not reproduced) asks for a US TIN. The IRS accepts an SSN/ITIN or a foreign TIN.
5. APIs: Google lists Ukraine with no qualifier. OpenAI lists "Ukraine (with certain exceptions)" without naming them. BFL and Stability publish no country list; their terms bar only US-sanctioned or embargoed areas. US sanctions name Crimea and the so-called DNR/LNR and allow "such other regions" to be added; none found. Per DR-0029 none of these applies to the Principal.

**method:** All sources accessed 2026-11-14; rows marked "re-read" were opened again for r2 the same day. Every page went through the summarising fetch tool, so every row is **read via summary** (AM-0002) and needs cross-check confirmation. Read column: **Q** = quoted fragments returned; **Σ** = summary only. "n/s" = no date shown. Conf.: H = explicit primary text; M = partial, undated or derived; L = stale, secondary, single unreproduced read, or interpretation.

**Page access (FND-4):** Each page was requested at the URL cited in its row; the tool reported no redirect (it only reports redirects to another host, so a silent same-host redirect can't be ruled out). Two cross-host redirects seen, targets not fetched: ai.google.dev/gemini-api/docs/billing → aistudio.google.com/docs/billing; support.google.com/cloudidentity/answer/2380700 → knowledge.workspace.google.com/…. Two pages not reproduced:
- https://www.dreamstime.com/faqs-detail-6 — r1 read returned 16 tax FAQ entries; r2 re-read returned only the title "Tax center & withholding taxes - Frequently Asked Questions - Dreamstime" and a script tag.
- https://www.123rf.com/submit/agreement.php — URL from a site-restricted search result titled "123RF.COM Content Contributor Agreement". Two r1 reads returned agreement clauses (the second also gave the clause 5.3 link). r2 re-read returned the homepage (title "Stock Photos, Vectors and Royalty Free Images from 123RF", canonical https://www.123rf.com).
Both flagged UG-14.

### findings

*A. Adobe Stock*

| ID | Claim (paraphrased) | Source URL | Published/upd | Read | Conf. |
|---|---|---|---|---|---|
| UAD-1 | Contributor must be 18+, accept the Contributor agreement, enter tax info and a payment method, and have name/email/country of residence matching legal documents. No country restriction stated. A1 confirmed. | https://helpx.adobe.com/stock/contributor/get-started/manage-your-account/account-submission-guidelines.html | 2026-09-03 | Q | M |
| UAD-2 | Pick one provider: PayPal ("available globally"), Payoneer (outside the US; required provider in Indonesia, South Africa, South Korea, Turkey), Skrill ("most countries"). Minimum $25. 45-day wait after first sale. Fees not stated. 30% maximum withholding without a valid form. A1 confirmed. | https://helpx.adobe.com/stock/contributor/payments-earnings/payment-taxes/payment-requirements.html | 2026-06-11 | Q | H |
| UAD-3 | Payout disabled below $25. Email and phone must be verified. Needs a valid tax form "or" acceptance of 30% withholding. Funds in 7–10 business days. A1 confirmed. | https://helpx.adobe.com/stock/contributor/payments-earnings/payment-taxes/request-payment-content.html | 2026-06-11 | Q | H |
| UAD-4 | Region-specific payout limits cover only Russia and Belarus (sanctions and banking restrictions). Ukraine not mentioned. A1 confirmed. | https://helpx.adobe.com/stock/contributor/payments-earnings/payment-taxes/region-specific-payment-information.html | 2026-09-14 | Q | H |
| UAD-5 | W-8BEN (W-8BEN-E for entities) filed in the portal, in English. Maximum rate until validated. US sales subject to US withholding. "A US or foreign TIN is not required to file a valid W-8" (special IRS agreement). A form is needed to request payout. No tax advice. A1 confirmed. | https://helpx.adobe.com/stock/contributor/payments-earnings/payment-taxes/tax-faq-non-us-citizens.html | 2026-06-11 | Q | H |
| UAD-6 | Tax Center: sign within 2 hours. A validated form applies to future transactions. Rate and article picked from the table; the rate field is unavailable when one rate covers all royalty types. Table "provided as a courtesy". | https://helpx.adobe.com/stock/contributor/payments-earnings/payment-taxes/general-tax-faq.html | 2026-06-11 | Σ | M |
| UAD-7 | Ukraine row: film/TV 10%, images and other content 10%, article 12(2). Tax-rate information only; not used as eligibility evidence (FND-3). A1 confirmed. | https://helpx.adobe.com/stock/contributor/payments-earnings/payment-taxes/tax-witholding-rates-country.html | 2026-10-09 | Q | H |
| UAD-8 | Agreement §5.2: foreign persons submit IRS Form W-8; payments may be subject to withholding. §5.1: processors such as PayPal. No sanctions or eligibility clause. Whether this is the current version is unconfirmed. | https://wwwimages2.adobe.com/content/dam/cc/en/legal/servicetou/Adobe-Stock-Contributor-Agreement-en_US-20240618.pdf | eff. 2024-06-18 | Q | M |
| UAD-9 | General Terms §22: embargoed countries "currently including" Cuba, Iran, North Korea, Sudan, Syria. Stale version. | https://www.adobe.com/cc-shared/assets/pdf/legal/licenses-terms/pdf/general-terms-of-use.pdf | 2012-10-16 | Q | L |

*B. Dreamstime*

| ID | Claim | Source URL | Published/upd | Read | Conf. |
|---|---|---|---|---|---|
| UDT-1 | Registration free; full profile (name) needed to sell; no screening; no age, country or ID rule published. Payment request at $100+: check, PayPal, Payoneer ("Dreamstime Prepaid MasterCard"), Skrill. E-wallets days to a week, checks about 2 weeks. No fees or country limits. A1 confirmed. | https://www.dreamstime.com/faqs-detail-2 | n/s | Q | M |
| UDT-2 | Same payout answer (corroboration). | https://www.dreamstime.com/faq23-how-do-i-receive-my-payment | n/s | Q | M |
| UDT-3 | Withholding only on sales to US buyers; 30% without a form. A treaty rate needs W-8BEN Parts I and II plus a US TIN (ITIN) "on Line 6 of Part I". Non-treaty residents need no ITIN and pay 30%. In force since 2010-09-15. **Single r1 read, not reproduced (UG-14).** | https://www.dreamstime.com/faqs-detail-6 | n/s | Q (r1 only) | L |
| UDT-4 | 100% royalties paid to Ukrainian contributors 2022-02-24 to 2023-02-27; about 30,000 Ukrainian portfolios; donation system. A1 confirmed. | https://www.dreamstime.com/blog/let-s-all-stand-ukraine-57652 ; https://www.dreamstime.com/blog/protect-ukraine-57556 | 2022-03-11 ; 2022-02-26 | Q | M (aging) |
| UDT-5 | Contributors in the forum cite the $100 minimum. Corroboration only. | https://www.dreamstime.com/boards/forum-3/thread-53466 | 2022-09-29 | Σ | L |

*C. 123RF*

| ID | Claim | Source URL | Published/upd | Read | Conf. |
|---|---|---|---|---|---|
| URF-1 | Agreement with "123RF Limited" (footer: Inmagine Lab Pte Ltd); no version or date. Eligibility: 18+ (cl. 9.1); at least one government ID (cl. 3.1); review only after ID (cl. 3.3(d)); no country or sanctions clause. Payout: automatic once the threshold is met and the withholding tax document is filed (cl. 5.2); minimums PayPal $50, Skrill $100, Payoneer $50 (cl. 6.1–6.3); possible processing fee equal to "Additional Transaction Fees" (cl. 7.2); forfeiture clause (cl. 7.3, trigger not read). Withholding: without the document, 30% on the taxable part; "relevant country(ies)" (cl. 5.2); rates per https://www.123rf.com/tax/taxtreaty.php (cl. 5.3). Law: Hong Kong (cl. 15). **Two r1 reads, not reproduced in r2 (homepage returned; UG-14).** | https://www.123rf.com/submit/agreement.php | n/s | Q (r1 only) | L |
| URF-2 | Payment automatic, arrives by the 17th; PayPal, Payoneer, Skrill. Contributor once a valid ID is uploaded. A1 confirmed. | https://www.123rf.com/submit/photographersfaq.php | n/s | Q | M |
| URF-3 | Accepted IDs: passport, national ID card, driving licence, company incorporation documents. Age of majority. | https://www.blog.123rf.com/get-started-as-a-123rf-contributor | 2020-06-22, upd 2022-12-07 | Σ | M |
| URF-4 | PayPal $50, Skrill $100, Payoneer $50; mid-month. A1 confirmed. | https://www.blog.123rf.com/2-royalties-commissions-and-payment | 2014-02-03 | Q | L (stale) |

*D. Vecteezy*

| ID | Claim | Source URL | Published/upd | Read | Conf. |
|---|---|---|---|---|---|
| UVZ-1 | The Payment & Billing section has PayPal and Payoneer setup articles. "What payment methods" article could not be read. | https://eezycontributors.zendesk.com/hc/en-us/sections/360003831652-Payment-Billing | n/s | Σ | M |
| UVZ-2 | PayPal account must be able to receive payments. Payments also need ID verification and tax info. No countries listed. | https://eezycontributors.zendesk.com/hc/en-us/articles/17535089639316-How-do-I-add-my-PayPal-payment-information-to-my-Contributor-account | 2023-07-19 | Q | M |
| UVZ-3 | Payoneer connection usually approved in 3 business days. Vecteezy cannot control pending or declined Payoneer accounts. ID and tax info required. A1 confirmed. | https://eezycontributors.zendesk.com/hc/en-us/articles/17535251708948-How-do-I-add-my-Payoneer-payment-information-to-my-Contributor-account | 2023-08-17 | Q | M |
| UVZ-4 | Minimum $25 after taxes; automatic; amounts below roll over. No payment without an approved tax form. A1 confirmed. | https://eezycontributors.zendesk.com/hc/en-us/articles/360029388671-What-is-the-minimum-payout-amount | 2020-04-16 | Q | M |
| UVZ-5 | Threshold set by the contributor between $25 and $2,000. A1 confirmed. | https://eezycontributors.zendesk.com/hc/en-us/articles/27469902019988-Minimum-Payment-Threshold | 2024-06-11 | Q | H |
| UVZ-6 | Contributors paid once a month. | https://www.vecteezy.com/blog/contributor/join-us | 2020-10-14, mod 2025-09-22 | Σ | M |
| UVZ-7 (r2) | Forms: W-8BEN (non-US individuals), W-9, W-8BEN-E; signed in the content manager. 30% on certain royalties, reduced via Part II. **"To receive the treaty rate, a U.S. ITIN number is not required on the W8-BEN form as long as you are the rights holder for all submitted content."** Only "those who are not the rights holder" must give a US TIN on Line 6 of Part I. No approved form by the 10th → earnings roll over. Amounts withheld for missing forms not refunded. Re-read in r2. | https://eezycontributors.zendesk.com/hc/en-us/articles/360039323612-Contributor-Tax-Information | n/s | Q | M |
| UVZ-8 | 1042-S covers US-sourced royalties only; see a tax adviser. | https://eezycontributors.zendesk.com/hc/en-us/articles/360057988011-Tax-basics-for-non-US-citizens-or-non-US-taxpayers | 2021-03-05 | Q | M |
| UVZ-9 | Ukraine row: article 12(2), film/TV 10.00%, images and other 10.00%; no treaty → 30%. Tax-rate information only, not eligibility evidence. The 2021-06-11 date was shown to the producer but not to A1; cross-check it. | https://eezycontributors.zendesk.com/hc/en-us/articles/360040283911-What-is-the-Withholding-Rate-For-My-Country | 2021-06-11 (producer read) | Q | M |
| UVZ-10 | Site Terms (Eezy LLC, Kentucky law) have no export or sanctions clause; contributor agreement unread (UG-3). | https://vecteezy.com/terms | 2025-10-06 | Q | M |

*E. Payout providers*

| ID | Claim | Source URL | Published/upd | Read | Conf. |
|---|---|---|---|---|---|
| UPP-1 | Ukrainian accounts enabled for friends-and-family P2P receive and withdrawal to Visa/Mastercard, with fee waivers; extended through 2023-12-31. | https://newsroom.paypal-corp.com/2022-03-Expanding-PayPals-Money-Services-To-Help-Ukraine-Humanitarian-Efforts | 2022-03-17, upd 2023-08-22 | Q | M (P2P only; aging) |
| UPP-2 (r2) | Both URLs return the same page, "Last Updated: 28, October 2026". Some fees waived for sending to or receiving into Ukrainian accounts "until further notice". Commercial receiving rate not listed. Ukraine conversion rates (South East Europe group): 4.0% sending/refunds, 3.0% converting balances and received payments; page-wide range 2.5–4.5%. "Personal transactions are limited in availability." Re-read in r2. | https://www.paypal.com/ua/digital-wallet/paypal-consumer-fees ; https://www.paypal.com/ua/webapps/mpp/paypal-fees | 2026-10-28 | Q | M |
| UPP-3 | PayPal legal page (Russia locale) lists Ukraine as send-only. | https://www.paypal.com/ru/legalhub/paypal/residence-full?locale.x=en_RU | 2013-06-20 | Q | L (stale) |
| UPP-4 (r2) | "Currently, most Payoneer customers can continue to use all Payoneer services as usual." Customers can keep receiving payments "from marketplaces and clients" ("marketplaces" in the r2 re-read but not A1's; cross-check) and keep withdrawing to a bank. Payoneer "will cease services to the impacted Donetsk and Luhansk regions" by the OFAC deadline of 2022-03-21. **Stale:** future tense and blank date placeholders date it to about March 2022. Re-read in r2. | https://payoneer.custhelp.com/app/answers/detail/a_id/40041/~/update:-ukraine | ≈2022-03 (derived) | Q | L |
| UPP-5 | Donetsk and Luhansk accounts blocked from 2022-03-21, across the whole of both regions. Crimea not mentioned. Same era as UPP-4. | https://payoneer.custhelp.com/app/answers/detail/a_id/40109/~/ofac-sanctions-%E2%80%93-donetsk-and-luhansk---faq | ≈2022-03 (derived) | Q | L |
| UPP-6 | Withdraw from Payoneer to your own Ukrainian bank account in UAH, USD or EUR. Fee "usually fixed", shown before confirming; minimum "usually $50"; ID verification required. Marketing page. Current main basis for the Payoneer verdict. | https://www.payoneer.com/resources/how-to-withdraw-money-from-payoneer/ | 2025-08-22, mod 2025-12-19 | Q | M |
| UPP-7 | Skrill serves the countries in its sign-up dropdown (not checked). Ukraine not on the restricted list in §11.3 of the undated terms. A1 confirmed. | https://www.skrill.com/en/support/question/11/ ; https://www.skrill.com/fileadmin/content/pdf/legal/generalterms/EN.pdf | n/s | Σ / Q | L |

*F. US tax and sanctions*

| ID | Claim | Source URL | Published/upd | Read | Conf. |
|---|---|---|---|---|---|
| UTX-1 | Treaty signed 1994-03-04; general effective date 2001-01-01. Art. 12(2): royalties taxed at most 10% of gross. Art. 12(3) covers copyright of literary, artistic or scientific work (photographs not named). Art. 22: limitation on benefits. A1 confirmed. | https://www.irs.gov/pub/irs-trty/ukrain.pdf | 1994 | Q | H |
| UTX-2 | IRS Table 1 (Rev. May 2023), Ukraine row: industrial equipment "n/a"; know-how/other industrial royalties, patents, film & TV and copyrights all 10%; article 12(2). Table page cautions to check the treaty. A1 confirmed. | https://www.irs.gov/pub/irs-lbi/tax-treaty-table-1.pdf ; https://www.irs.gov/individuals/international-taxpayers/tax-treaty-tables | Rev. May 2023 ; 2026-02-23 | Q | H |
| UTX-3 | Withhold 30% or the lower treaty rate on US-source royalties to nonresident aliens. Treaty reduction claimed on W-8BEN. Reported on 1042-S. | https://www.irs.gov/individuals/international-taxpayers/federal-income-tax-withholding-and-reporting-on-other-kinds-of-us-source-income-paid-to-nonresident-aliens | 2026-07-23 | Q | H |
| UTX-4 (r2) | **Line 5:** "To claim certain treaty benefits, you must complete line 5 by submitting an SSN or ITIN, or line 6 by providing a foreign tax identification number (foreign TIN)." A claimant generally needs an ITIN if no foreign TIN is on line 6. The ITIN exceptions cover listed securities income, not royalties in general. **Line 10:** used "only if you are claiming treaty benefits that require that you meet conditions not covered by the representations you make on line 9 and Part III". Royalty claimants must complete it "if the treaty contains different withholding rates for different types of royalties". Form valid to the end of the third following calendar year. Re-read in r2. | https://www.irs.gov/instructions/iw8ben | Rev. 10/2021; page 2026-04-30 | Q | H |
| UTX-5 | In the 2006 W-8BEN, line 6 was the US TIN and line 7 the foreign TIN. | https://www.irs.gov/pub/irs-prior/fw8ben--2006.pdf | Rev. Feb 2006 | Q | H |
| USN-1 | OFAC programme page lists EO 13685 (Crimea region, 2014-12-19) and EO 14065. A1 says the page also mentions "certain regions of Ukraine" in General Licenses 18 and 25. | https://ofac.treasury.gov/sanctions-programs-and-country-information/ukraine-russia-related-sanctions | latest action 2026-10-09 | Σ | M |
| USN-2 | FAQ 1008 refers to "the comprehensive nature of the sanctions" on the so-called DNR and LNR regions. A1 confirmed. | https://ofac.treasury.gov/faqs/1008 | 2022-03-02 | Q | H |
| USN-3 (new) | EO 14065 §1(a)(i) covers "the so-called DNR or LNR regions of Ukraine or such other regions of Ukraine as may be determined by the Secretary of the Treasury, in consultation with the Secretary of State". §8(e): a region includes its land territory and maritime area. | https://www.federalregister.gov/documents/2022/02/23/2022-04020/blocking-property-of-certain-persons-and-prohibiting-certain-transactions-with-respect-to-continued | signed 2022-02-21; 87 FR 10293 (2022-02-23) | Q | H |
| USN-4 (new) | GL 18(a) repeats the same "Covered Regions" wording. | https://ofac.treasury.gov/system/files/126/fr87_47621.pdf | 87 FR 47621 (2022-08-04) | Q | H |
| USN-5 (new) | 31 CFR 589.306: "Crimea region of Ukraine" includes its land territory and claimed maritime areas. Read via Cornell LII's reproduction of the CFR; no amendment history shown. | https://www.law.cornell.edu/cfr/text/31/589.306 | n/s | Σ | M (secondary reproduction) |

*Derived:* The official sources read name Crimea, the so-called DNR and the so-called LNR. EO 14065 lets Treasury add "such other regions"; no such determination found in the pages listed under UG-16. "US-embargoed territory" clauses (UOA-2, UBF-1, UST-1) therefore appear to reach those regions, not Ukraine as a whole. Per DR-0029, they don't apply to the Principal. The cross-check should confirm that no determination exists.

*Interpretation, not tax advice; the Principal should confirm with a tax adviser:*
- The 10% that Adobe and Vecteezy list matches Art. 12(2) and IRS Table 1.
- Line 10's royalty condition is about treaties with different rates for different royalty types. Table 1 shows 10% for every Ukraine royalty column it rates (industrial equipment "n/a"). Whether line 10 still applies is for the adviser. Adobe disabling the rate field when one rate covers all royalty types (UAD-6) is consistent with that condition.
- The IRS accepts either a US TIN (line 5) or a foreign TIN (line 6) for certain treaty claims. Adobe (any contributor) and Vecteezy (rights holders) say no TIN is needed. Dreamstime (one read, not reproduced) asks for a US TIN, and its "Line 6 = US TIN" matches the 2006 form layout (UTX-5).

*G. Generation APIs (unchanged except where noted)*

| ID | Claim | Source URL | Published/upd | Read | Conf. |
|---|---|---|---|---|---|
| UOA-1 | "Ukraine (with certain exceptions)", no explanation. Access outside the list → block or suspension. A1 confirmed. | https://developers.openai.com/api/docs/supported-countries | n/s | Q | H (wording) |
| UOA-2 | Services Agreement §16.11: no use in or for US-embargoed countries or Restricted Party List persons. §6.5: prepaid credits. §6.3: fees exclude taxes. A1 confirmed. | https://cdn.openai.com/osa/openai-services-agreement.pdf | v.010126 | Q | M |
| UOA-3 | Prepaid credits: $5 minimum (default $10); expire after 1 year; non-refundable except listed cases. A1 confirmed. | https://help.openai.com/en/articles/8264778 | ≈2026-11-05 (derived) | Q | H |
| UOA-4 | Credit or debit cards; no prepaid or gift cards. | https://help.openai.com/en/articles/7232916-why-was-my-credit-card-declined | n/s | Q | H |
| UOA-5 | Image guide says GPT Image models may need Organization Verification. Help article requires an original physical government ID from a supported country (names no models); one person verifies one organisation. A1 did not open the guide. | https://developers.openai.com/api/docs/guides/image-generation ; https://help.openai.com/en/articles/10910291 | n/s ; ≈2026-11-07 | Q | H |
| UOA-6 | Secondary press attributes the 2023 ChatGPT block in Ukraine to sanctions on Crimea and the "LDNR". | https://sundries.com.ua/en/openai-blocked-chatgpt-in-ukraine-in-order-not-to-violate-the-sanctions-that-have-been-applied-to-the-annexed-crimea-since-2014-ldnr/ | n/s | Σ | L |
| UGG-1 | Gemini available regions list Ukraine with no qualifier. A1 confirmed. | https://ai.google.dev/gemini-api/docs/available-regions | 2026-10-22 | Q | H |
| UGG-2 | Gemini terms: only within an available region; 18+; business use; paid services billed via Cloud Billing. | https://ai.google.dev/gemini-api/terms | 2026-04-28 | Q | H |
| UGG-3 | Cloud Billing: billing country is permanent and decides payment methods. Restricted regions named include China, Crimea, Cuba, Iran, North Korea, Syria. A1 confirmed. | https://docs.cloud.google.com/billing/docs/how-to/create-billing-account | 2026-11-10 | Q | H |
| UGG-4 | No Ukraine row in the currency table; unlisted countries may be charged in USD. | https://docs.cloud.google.com/billing/docs/resources/currency | 2026-11-10 | Q | M |
| UGG-5 | Google Pay lists Ukraine for paying online and in apps (not Cloud-specific). | https://support.google.com/googlepay/answer/12429287 | n/s | Σ | L |
| UBF-1 (r2) | BFL non-EU terms apply outside the EU. §2(a): not on the SDN list; not located or organised in a US-sanctioned jurisdiction. Contract with Black Forest Labs Inc., Delaware law. §7: Stripe possible; USD; credits expire after 12 months and are non-refundable. §7(f) in full: "Each party will be responsible for any taxes based on its income and receipts." "We may charge, and you will be responsible for paying, any national, state, and local sales, use, excise, ad valorem, value-added, consumption, and other taxes and duties imposed on your use of the FLUX Services, but not including any taxes based on our payroll or income." Re-read in r2. | https://bfl.ai/legal/developer-terms-of-service | rev. 2026-08-04 | Q | H |
| UBF-2 | Prepaid credits at published prices; non-refundable. | https://bfl.ai/legal/flux-api-service-terms | 2026-08-04 | Q | H |
| UBF-3 | Credits via Stripe, "all major credit cards". Auto top-up minimum $5. No country restrictions stated. A1 confirmed. | https://docs.bfl.ml/account_management/credits_billing | n/s | Q | M |
| UST-1 | Stability: contract with Stability AI US Services Corp outside the UK/EU/CH; 18+; §12(j) US-embargo bar; credits non-refundable, expire after 1 year; California law. A1 confirmed. | https://stability.ai/terms-of-service | eff. 2026-09-30 | Q | H |
| UST-2 | Stability FAQ: account, key, billing page, invoices via sales. No country or payment-method info. | https://docs.stability.ai/faq | n/s | Σ | M |

### Neutral comparison: agencies

**Eligibility standard (FND-3), same for all four agencies.** Only evidence about registration or service availability counts: (a) an agency statement or record that it registers or pays Ukraine residents; (b) an agency list of countries or regions where registration or payouts are restricted. Withholding tables do not count (they show rates by residence; Adobe's lists Belarus although Belarus payouts are restricted). Silence does not count. Verdicts: **YES** — (a) exists. **YES (derived)** — only (b) exists and Ukraine is not restricted. **NO** — (a) or (b) excludes Ukraine. **UNCLEAR** — neither found.

Rows marked "carried" are copied from A-0001 r2 and were not re-researched; F-ID status as of 2026-11-14. T-0006 is re-checking Adobe, Dreamstime and Vecteezy. "Single read" marks UG-14.

| | 123RF | Adobe Stock | Dreamstime | Vecteezy |
|---|---|---|---|---|
| AI labelling (carried) | AI category only [F-0018 V] | Gen-AI + fictional checkboxes [F-0008 V] | Statement + AI category [F-0013 V] | Checkbox + dropdown [F-0028 U → T-0006] |
| Generator-licence statement (carried) | Explicit | Explicit | Explicit | Not found; agreement article exists, unread (UG-3) |
| Approved-tool list (carried) | None | None; examples | None | Dropdown, not public |
| AI people (carried) | Releases for identifiable people | Fictional with flag; real needs release | Conflicting (A-0001 C5) | Release if a real person is used |
| Editorial for AI (carried) | Not stated | Not allowed | Not stated | Not stated; A2 says excluded [F-0028 → T-0006] |
| Min resolution (carried) | 6 MP | 4 MP | 3 MP (2020) | 4 MP |
| Max size (carried) | 30 MB | 100 MP / 45 MB [F-0009 U] | Not a constraint (2020) | 50 MP / 50 MB |
| Format / colour (carried) | JPEG ≥80% | JPEG, sRGB | JPEG, sRGB (2020) | JPEG, sRGB, no resizing |
| Metadata limits (carried) | Not found | Title 70; keywords 49/50 [F-0010 V] | Not found | Title <100; 20–30 keywords [F-0030 U] |
| Metadata content rules (carried) | No copyrighted keywords or camera brand | No artist/person/IP names | English (2020) | English; no brand keywords |
| Upload methods (carried) | Web, FTP | Browser, FTP, CC apps [F-0011 U; A2: SFTP] | Web, app, FTP | Web dropzone |
| Quotas / entry gate (carried) | Not found | Caps unpublished; max 3 similar | Not found | 10-file application; block after 2 rejected batches |
| Review time (carried) | Not found | 2–5 business days | No figure | ≤20 business days |
| Royalty (carried) | 30–60%; $0.216–0.432 | 33% / 35% video | 25–50% / 60% exclusive | Pro 50% / Free $5 per 1,000 |
| Exclusivity (carried) | Not stated | Not stated | Exclusive option | Non-exclusive |
| **Registration / verification for Ukraine** | **UNCLEAR**: no (a), no (b) (URF-1–3) | **YES (derived)**: (b) limits payouts only in RU/BY (UAD-4); no country rule (UAD-1) | **YES**: (a) paid Ukrainian contributors 2022–23 (UDT-4); aging | **UNCLEAR**: no (a), no (b) (UVZ-2, -10; UG-3) |
| **Identity verification** | Government ID before review (URF-2, -3; URF-1 single read) | Name/country match legal documents; email + phone for payout (UAD-1, -3) | Full profile; no ID process published (UDT-1) | ID verification for payouts (UVZ-2, -3) |
| **Payout methods** | PayPal, Payoneer, Skrill (URF-2) | PayPal, Payoneer, Skrill (UAD-2) | Check, PayPal, Payoneer, Skrill (UDT-1) | PayPal, Payoneer (UVZ-1–3) |
| **Minimum payout** | PayPal $50 / Payoneer $50 / Skrill $100 (URF-1 single read; URF-4 2014) | $25 (UAD-2, -3) | $100 (UDT-1) | $25 after tax; settable $25–$2,000 (UVZ-4, -5) |
| **Payout trigger / timing** | Automatic; arrives by the 17th (URF-2) | On request; 45 days after first sale; 7–10 business days (UAD-2, -3) | On request; days to 1 week (UDT-1) | Automatic, monthly (UVZ-4–6) |
| **Payout fees (agency)** | Possible processing fee, amount not stated (URF-1 single read) | Not published | Not published | Not published |
| **Provider status in Ukraine** | Same for all: Payoneer YES per 2025 guide (UPP-6), with the Donetsk/Luhansk exclusion per stale 2022 pages (UPP-4, -5); PayPal UNCLEAR for commercial payouts (UPP-1–3); Skrill UNCLEAR (UPP-7) | | | |
| **Tax form** | "Withholding tax document", unnamed (URF-1 single read) | W-8BEN in Tax Center (UAD-5, -6) | W-8BEN online (UDT-3 single read) | W-8BEN in content manager (UVZ-7) |
| **Ukraine rate / treaty field** | Structure page not readable (UG-2) | 10% / 10%, art. 12(2); rate field (UAD-6, -7) | Part II required (UDT-3 single read) | 10% / 10%, art. 12(2); Part II (UVZ-7, -9) |
| **TIN for treaty claim** | Not stated | Not required (UAD-5) | US TIN (ITIN) required (UDT-3 single read) | Not required for a rights holder; US TIN only for non-rights-holders (UVZ-7) |
| **Withholding default / scope** | 30%; "relevant country(ies)" (URF-1 single read) | 30% maximum; US sales (UAD-2, -5) | 30%; US buyers only (UDT-3 single read) | 30%; US downloads (UVZ-7, -8) |
| **Sanctions / region notes** | None found (URF-1 single read) | Payout limits RU/BY; 2012 embargo list (UAD-4, -9) | None found (UG-1) | None in site terms (UVZ-10) |

### Neutral comparison: APIs (unchanged)

| API | Ukraine availability | Region notes | Account and payment requirements |
|---|---|---|---|
| OpenAI | YES, with unnamed exceptions (UOA-1) | §16.11 US-embargo bar; exceptions as Crimea/DNR/LNR is interpretation (USN-1–5, UOA-6) | Prepaid credits, $5 minimum, expire after 1 year; credit/debit card; possible ID verification (UOA-3–5) |
| Google Gemini | YES (UGG-1) | Cloud Billing restricts Crimea (UGG-3) | 18+, business use; Cloud Billing with permanent country; USD possible (UGG-2–4) |
| BFL | NOT BARRED by terms; UNCLEAR in practice (UBF-1) | US-sanctioned jurisdictions barred | Stripe, major cards; credits non-refundable, 12 months; customer pays use taxes per §7(f) (UBF-1–3) |
| Stability AI | NOT BARRED by terms; UNCLEAR in practice (UST-1) | §12(j) US-embargoed territories | 18+; credits non-refundable, 1 year; processor not named (UST-1, -2) |

### contradictions (reported, not resolved)
- **UX-1 (re-scoped):** For a rights holder, Adobe (no US or foreign TIN, UAD-5) and Vecteezy (no ITIN, UVZ-7) agree. Dreamstime requires a US TIN/ITIN for any treaty claim (UDT-3, single read). The IRS requires an SSN/ITIN on line 5 or a foreign TIN on line 6 for certain treaty claims (UTX-4), in tension with Adobe's "no TIN" (Adobe cites a special IRS agreement).
- **UX-2:** Withholding scope: Dreamstime US buyers only, Vecteezy US downloads, Adobe US sales; 123RF not limited to the US (single read).
- **UX-3:** Vecteezy minimum: fixed $25 (2020) vs settable $25–$2,000 (2024).
- **UX-4:** Vecteezy without a form: "no payment" vs "rolls over" and "not refunded".
- **UX-5:** Adobe without a form: payout allowed if you accept 30% vs "you still need" a form.
- **UX-6:** PayPal in Ukraine: send-only (2013) vs P2P receive (2022–23) vs fee waiver "until further notice" (2026); commercial receiving never stated.
- **UX-7:** 123RF contracting party: "123RF Limited" vs "Inmagine Lab Pte Ltd" (single read).
- **UX-8:** Gemini lists Ukraine with no qualifier; Cloud Billing names Crimea as restricted.
- **UX-9:** Dreamstime labels Payoneer "Dreamstime Prepaid MasterCard" (legacy wording?).
- **UX-10:** Adobe's tax FAQ column instruction vs its table headings; no effect for Ukraine.
- **UX-11 (new):** Payoneer's undated help pages are still online and say it "will cease" services in Donetsk/Luhansk by 2022-03-21 (UPP-4, -5). No dated current Payoneer page states the region rule; current Ukraine service rests on a 2025 marketing guide (UPP-6).

### gaps (pages checked)
- **UG-1 Dreamstime:** /terms and /termcond_popup.php client errors; tax_countries.php and faq_search blocked by robots.txt.
- **UG-2 123RF:** taxtreaty.php not on the allowlist.
- **UG-3 Vecteezy:** contributor agreement, payment-methods, how-to-become and submission-quota articles failed (client errors).
- **UG-4 Adobe:** current General Terms not reachable; only the 2012 PDF read.
- **UG-5 Skrill:** Ukraine entry in the sign-up dropdown not checked.
- **UG-6 PayPal:** no official statement on commercial or mass payouts into Ukrainian accounts.
- **UG-7 Google:** payment-options tool and Gemini billing doc redirected to hosts not on the allowlist.
- **UG-8 OpenAI:** exceptions not named; Organization Verification ID-country list not published.
- **UG-9 BFL and Stability:** no country lists; Stability's processor not named.
- **UG-10 Fees:** not published, except 123RF's unquantified clause.
- **UG-11:** Ukrainian-side rules (currency control, domestic tax) out of scope.
- **UG-12:** Agencies' sign-up dropdowns not checked.
- **UG-13:** Everything read via summary (AM-0002).
- **UG-14 (new):** Single reads, not reproduced (FND-4): https://www.dreamstime.com/faqs-detail-6 (r2 and A1: title only) and https://www.123rf.com/submit/agreement.php (r2 and A1: homepage). UDT-3, URF-1 and dependent rows stay L until the cross-check reads the original pages.
- **UG-15 (new):** No dated, current Payoneer help page on Ukraine service or the region exclusion. Checked UPP-4, UPP-5, UPP-6.
- **UG-16 (new):** No OFAC determination adding Ukrainian regions beyond DNR and LNR (EO 14065) or Crimea (EO 13685) found. Checked: OFAC programme page, FAQ 1008, 87 FR 47621 (GL 17–25), EO 14065 Federal Register text, 31 CFR 589.306 (LII), and an OFAC/Treasury/State/Federal Register/eCFR domain search for Kherson and Zaporizhzhia.

### implications (options; predicted impact)
1. **Agency choice (S):** payout floors from $25 (Adobe, Vecteezy) through $50 (123RF, single read plus 2014 blog) to $100 (Dreamstime). Eligibility stronger for Adobe and Dreamstime than for 123RF and Vecteezy (UNCLEAR). Any subset open; each needs VERIFIED facts (DC-PS§3.3).
2. **Payout route (S):** Payoneer offered by all four agencies; its 2025 guide describes withdrawals to Ukrainian banks. Its region-exclusion pages are stale (UX-11). PayPal and Skrill UNCLEAR.
3. **Tax step (S; adviser):** at Adobe, and at Vecteezy as rights holder, no TIN needed for the 10% rate. Dreamstime's TIN rule and 123RF's tax structure need confirmation (UG-2, UG-14). The adviser should settle line 5/6 and line 10 (UTX-4).
4. **Region dependency (S):** per DR-0029 the Principal is outside Crimea, Donetsk and Luhansk, so the Payoneer block and embargo clauses do not apply as known. Watch items: EO 14065's "such other regions" clause (UG-16), and any change of residence.
5. **API choice (S):** Google unqualified. OpenAI has unnamed exceptions and possible ID verification. Card acceptance at BFL and Stability undocumented. A test purchase is a payment, R3 under K§6.1, so it needs the Principal's approval.
6. **T-0006 input (S):** the Vecteezy agreement article (UG-3).

### facts for register
All rows UNVERIFIED and read via summary (AM-0002). F-IDs assigned by the orchestrator. Keys and TTLs per DR-0027: agency tax-form procedure 90 d; IRS, treaty and sanctions text 180 d; eligibility, payout and availability 90 d; PayPal fee data 30 d. "#" numbers statements within a key (FND-8). "SR" = single read, not reproduced (UG-14). Accessed 2026-11-14.

| Key | # | Statement | Source | Published | TTL |
|---|---|---|---|---|---|
| PS-AGENCY-ELIG-adobestock-UA | 1 | Contributor must be 18+, accept the agreement, and have name/email/country of residence matching legal documents; no country restriction stated | https://helpx.adobe.com/stock/contributor/get-started/manage-your-account/account-submission-guidelines.html | 2026-09-03 | 90 d |
| PS-AGENCY-ELIG-adobestock-UA | 2 | Payout restrictions published only for Russia and Belarus; Ukraine not mentioned | https://helpx.adobe.com/stock/contributor/payments-earnings/payment-taxes/region-specific-payment-information.html | 2026-09-14 | 90 d |
| PS-AGENCY-ELIG-adobestock-UA | 3 | Payout requires verified email and phone and a first sale at least 45 days earlier | https://helpx.adobe.com/stock/contributor/payments-earnings/payment-taxes/request-payment-content.html | 2026-06-11 | 90 d |
| PS-AGENCY-ELIG-dreamstime-UA | 1 | Registration free; full profile required to sell; no country, age or ID rule published | https://www.dreamstime.com/faqs-detail-2 | n/s | 90 d |
| PS-AGENCY-ELIG-dreamstime-UA | 2 | Paid Ukrainian contributors 100% royalties 2022-02-24 to 2023-02-27; about 30,000 Ukrainian portfolios | https://www.dreamstime.com/blog/let-s-all-stand-ukraine-57652 | 2022-03-11 | 90 d |
| PS-AGENCY-ELIG-123rf-UA | 1 | Contributor must be 18+ and submit at least one government-issued ID; review only after ID (SR) | https://www.123rf.com/submit/agreement.php | n/s | 90 d |
| PS-AGENCY-ELIG-123rf-UA | 2 | Accepted IDs: passport, national ID card, driving licence, company incorporation documents | https://www.blog.123rf.com/get-started-as-a-123rf-contributor | upd 2022-12-07 | 90 d |
| PS-AGENCY-ELIG-123rf-UA | 3 | Contributor agreement has no country-eligibility or sanctions clause (SR) | https://www.123rf.com/submit/agreement.php | n/s | 90 d |
| PS-AGENCY-ELIG-vecteezy-UA | 1 | ID verification and tax information required to receive payments | https://eezycontributors.zendesk.com/hc/en-us/articles/17535089639316-How-do-I-add-my-PayPal-payment-information-to-my-Contributor-account | 2023-07-19 | 90 d |
| PS-AGENCY-ELIG-vecteezy-UA | 2 | Site Terms (Eezy LLC, Kentucky law) contain no export or sanctions clause; contributor agreement unread | https://vecteezy.com/terms | 2025-10-06 | 90 d |
| PS-AGENCY-PAYOUT-adobestock-UA | 1 | Providers PayPal, Payoneer (outside US) or Skrill; one selected | https://helpx.adobe.com/stock/contributor/payments-earnings/payment-taxes/payment-requirements.html | 2026-06-11 | 90 d |
| PS-AGENCY-PAYOUT-adobestock-UA | 2 | Minimum payout US$25 | same | 2026-06-11 | 90 d |
| PS-AGENCY-PAYOUT-adobestock-UA | 3 | Funds typically 7–10 business days after request | https://helpx.adobe.com/stock/contributor/payments-earnings/payment-taxes/request-payment-content.html | 2026-06-11 | 90 d |
| PS-AGENCY-PAYOUT-dreamstime-UA | 1 | Payment request at a balance of $100 or more | https://www.dreamstime.com/faqs-detail-2 | n/s | 90 d |
| PS-AGENCY-PAYOUT-dreamstime-UA | 2 | Methods: bank check, PayPal, Payoneer (Dreamstime Prepaid MasterCard), Skrill | same | n/s | 90 d |
| PS-AGENCY-PAYOUT-123rf-UA | 1 | Methods: PayPal, Payoneer, Skrill | https://www.123rf.com/submit/photographersfaq.php | n/s | 90 d |
| PS-AGENCY-PAYOUT-123rf-UA | 2 | Minimums: PayPal $50, Skrill $100, Payoneer $50 (SR; corroborated by 2014 blog) | https://www.123rf.com/submit/agreement.php ; https://www.blog.123rf.com/2-royalties-commissions-and-payment | n/s ; 2014-02-03 | 90 d |
| PS-AGENCY-PAYOUT-123rf-UA | 3 | Payments automatic; arrive by the 17th of the month | https://www.123rf.com/submit/photographersfaq.php | n/s | 90 d |
| PS-AGENCY-PAYOUT-123rf-UA | 4 | Possible processing fee equal to "Additional Transaction Fees", amount unpublished (SR) | https://www.123rf.com/submit/agreement.php | n/s | 90 d |
| PS-AGENCY-PAYOUT-vecteezy-UA | 1 | Payout via PayPal or Payoneer | https://eezycontributors.zendesk.com/hc/en-us/articles/17535251708948-How-do-I-add-my-Payoneer-payment-information-to-my-Contributor-account | 2023-08-17 | 90 d |
| PS-AGENCY-PAYOUT-vecteezy-UA | 2 | Threshold set by contributor between $25 and $2,000 | https://eezycontributors.zendesk.com/hc/en-us/articles/27469902019988-Minimum-Payment-Threshold | 2024-06-11 | 90 d |
| PS-AGENCY-PAYOUT-vecteezy-UA | 3 | Payouts automatic, once a month | https://eezycontributors.zendesk.com/hc/en-us/articles/360029388671-What-is-the-minimum-payout-amount | 2020-04-16 | 90 d |
| PS-AGENCY-TAX-adobestock-UA | 1 | Non-US individuals submit W-8BEN in the Tax Center; maximum rate until validated | https://helpx.adobe.com/stock/contributor/payments-earnings/payment-taxes/tax-faq-non-us-citizens.html | 2026-06-11 | 90 d |
| PS-AGENCY-TAX-adobestock-UA | 2 | Ukraine withholding 10% (images/other), 10% (film/TV), article 12(2) | https://helpx.adobe.com/stock/contributor/payments-earnings/payment-taxes/tax-witholding-rates-country.html | 2026-10-09 | 90 d |
| PS-AGENCY-TAX-adobestock-UA | 3 | No US or foreign TIN required for a valid W-8 | https://helpx.adobe.com/stock/contributor/payments-earnings/payment-taxes/tax-faq-non-us-citizens.html | 2026-06-11 | 90 d |
| PS-AGENCY-TAX-dreamstime-UA | 1 | Withholding only on sales to US buyers; 30% without a W-8BEN (SR) | https://www.dreamstime.com/faqs-detail-6 | n/s | 90 d |
| PS-AGENCY-TAX-dreamstime-UA | 2 | Treaty rate requires W-8BEN Parts I and II and a US TIN (ITIN) (SR) | same | n/s | 90 d |
| PS-AGENCY-TAX-123rf-UA | 1 | Withholding tax document must be filed on the platform; otherwise 30% on the taxable part (SR) | https://www.123rf.com/submit/agreement.php | n/s | 90 d |
| PS-AGENCY-TAX-123rf-UA | 2 | Rates follow https://www.123rf.com/tax/taxtreaty.php (unread) (SR) | same | n/s | 90 d |
| PS-AGENCY-TAX-vecteezy-UA | 1 | Non-US individuals sign W-8BEN in the content manager; treaty reduction via Part II | https://eezycontributors.zendesk.com/hc/en-us/articles/360039323612-Contributor-Tax-Information | n/s | 90 d |
| PS-AGENCY-TAX-vecteezy-UA | 2 | No US ITIN needed for the treaty rate if the contributor is the rights holder for all submitted content; non-rights-holders need a US TIN | same | n/s | 90 d |
| PS-AGENCY-TAX-vecteezy-UA | 3 | Ukraine withholding 10% / 10%, article 12(2); no treaty 30% | https://eezycontributors.zendesk.com/hc/en-us/articles/360040283911-What-is-the-Withholding-Rate-For-My-Country | 2021-06-11 | 90 d |
| PS-AGENCY-TAX-vecteezy-UA | 4 | Without an approved form by the 10th, earnings roll over; withheld amounts not refunded | https://eezycontributors.zendesk.com/hc/en-us/articles/360039323612-Contributor-Tax-Information | n/s | 90 d |
| PS-TAX-US-UA | 1 | Treaty Art. 12(2) caps source-state tax on royalties at 10% of gross | https://www.irs.gov/pub/irs-trty/ukrain.pdf | 1994 | 180 d |
| PS-TAX-US-UA | 2 | IRS Table 1: Ukraine know-how, patents, film & TV and copyright royalties 10%, article 12(2) | https://www.irs.gov/pub/irs-lbi/tax-treaty-table-1.pdf | Rev. May 2023 | 180 d |
| PS-TAX-US-UA | 3 | W-8BEN: certain treaty claims need an SSN/ITIN (line 5) or a foreign TIN (line 6); ITIN generally required if no foreign TIN | https://www.irs.gov/instructions/iw8ben | Rev. 10/2021 | 180 d |
| PS-TAX-US-UA | 4 | W-8BEN line 10: royalty claimants complete it if the treaty has different rates for different types of royalties | same | Rev. 10/2021 | 180 d |
| PS-TAX-US-UA | 5 | W-8BEN valid to the end of the third following calendar year | same | Rev. 10/2021 | 180 d |
| PS-SANCT-US-UA | 1 | EO 14065 covers the so-called DNR/LNR regions "or such other regions of Ukraine as may be determined" by Treasury with State | https://www.federalregister.gov/documents/2022/02/23/2022-04020/blocking-property-of-certain-persons-and-prohibiting-certain-transactions-with-respect-to-continued | 2022-02-23 | 180 d |
| PS-SANCT-US-UA | 2 | OFAC describes the DNR/LNR sanctions as comprehensive | https://ofac.treasury.gov/faqs/1008 | 2022-03-02 | 180 d |
| PS-SANCT-US-UA | 3 | EO 13685 prohibits certain transactions with respect to the Crimea region of Ukraine | https://ofac.treasury.gov/sanctions-programs-and-country-information/ukraine-russia-related-sanctions | n/s | 180 d |
| PS-PAYPROV-payoneer-UA | 1 | Payoneer describes withdrawals to the customer's own Ukrainian bank account in UAH, USD or EUR; minimum "usually $50" | https://www.payoneer.com/resources/how-to-withdraw-money-from-payoneer/ | mod 2025-12-19 | 90 d |
| PS-PAYPROV-payoneer-UA | 2 | Payoneer said it would cease services to Donetsk and Luhansk regions by 2022-03-21 (stale page) | https://payoneer.custhelp.com/app/answers/detail/a_id/40041/~/update:-ukraine | ≈2022-03 | 90 d |
| PS-PAYPROV-paypal-UA | 1 | Some fees waived for sending to or receiving into Ukrainian accounts until further notice | https://www.paypal.com/ua/webapps/mpp/paypal-fees | 2026-10-28 | 30 d |
| PS-PAYPROV-paypal-UA | 2 | Ukraine conversion fees: 4.0% sending/refunds, 3.0% converting balances and received payments | https://www.paypal.com/ua/digital-wallet/paypal-consumer-fees | 2026-10-28 | 30 d |
| PS-PAYPROV-paypal-UA | 3 | 2022: Ukrainian accounts enabled for P2P receive and card withdrawal (through 2023-12-31); commercial receiving not stated | https://newsroom.paypal-corp.com/2022-03-Expanding-PayPals-Money-Services-To-Help-Ukraine-Humanitarian-Efforts | 2022-03-17 | 90 d |
| PS-PAYPROV-skrill-UA | 1 | Ukraine not on the restricted list; serviced countries defined by the sign-up dropdown (unchecked) | https://www.skrill.com/fileadmin/content/pdf/legal/generalterms/EN.pdf | n/s | 90 d |
| PS-TOOL-AVAIL-openai-UA | 1 | Lists "Ukraine (with certain exceptions)"; exceptions not named | https://developers.openai.com/api/docs/supported-countries | n/s | 90 d |
| PS-TOOL-AVAIL-openai-UA | 2 | §16.11 bars use in or for US-embargoed countries | https://cdn.openai.com/osa/openai-services-agreement.pdf | v.010126 | 90 d |
| PS-TOOL-AVAIL-openai-UA | 3 | Prepaid credits: $5 minimum, expire after 1 year, non-refundable | https://help.openai.com/en/articles/8264778 | ≈2026-11-05 | 90 d |
| PS-TOOL-AVAIL-openai-UA | 4 | Credit or debit cards; no prepaid or gift cards | https://help.openai.com/en/articles/7232916-why-was-my-credit-card-declined | n/s | 90 d |
| PS-TOOL-AVAIL-openai-UA | 5 | GPT Image may require Organization Verification with an original government ID from a supported country | https://developers.openai.com/api/docs/guides/image-generation ; https://help.openai.com/en/articles/10910291 | n/s | 90 d |
| PS-TOOL-AVAIL-gemini-UA | 1 | Available regions list Ukraine with no qualifier | https://ai.google.dev/gemini-api/docs/available-regions | 2026-10-22 | 90 d |
| PS-TOOL-AVAIL-gemini-UA | 2 | Paid services via Cloud Billing; 18+; business use only | https://ai.google.dev/gemini-api/terms | 2026-04-28 | 90 d |
| PS-TOOL-AVAIL-gemini-UA | 3 | Cloud Billing restricts regions including Crimea; billing country permanent and decides payment methods | https://docs.cloud.google.com/billing/docs/how-to/create-billing-account | 2026-11-10 | 90 d |
| PS-TOOL-AVAIL-gemini-UA | 4 | No Ukraine row in the currency table; USD charges possible | https://docs.cloud.google.com/billing/docs/resources/currency | 2026-11-10 | 90 d |
| PS-TOOL-AVAIL-bfl-UA | 1 | No country list; terms bar users located or organised in a US-sanctioned jurisdiction | https://bfl.ai/legal/developer-terms-of-service | 2026-08-04 | 90 d |
| PS-TOOL-AVAIL-bfl-UA | 2 | Credits via Stripe, major credit cards; non-refundable; expire after 12 months; USD; customer pays use taxes (§7(f)) | https://docs.bfl.ml/account_management/credits_billing ; https://bfl.ai/legal/developer-terms-of-service | n/s ; 2026-08-04 | 90 d |
| PS-TOOL-AVAIL-stability-UA | 1 | No country list; §12(j) bars US-embargoed countries or territories | https://stability.ai/terms-of-service | 2026-09-30 | 90 d |
| PS-TOOL-AVAIL-stability-UA | 2 | Outside UK/EU/CH: Stability AI US Services Corp; 18+; credits non-refundable, expire after 1 year | same | 2026-09-30 | 90 d |

### open questions
- OQ1: Closed by DR-0029. Watch item: EO 14065 "such other regions" (UG-16).
- OQ2: Can a Ukrainian PayPal account receive agency payouts? (UX-6)
- OQ3: Is Ukraine in Skrill's sign-up dropdown? (UG-5)
- OQ4: What rate and scope does 123RF apply for Ukraine? (UG-2)
- OQ5: What do Dreamstime's tax FAQ and the 123RF agreement say when read from the original pages? (UG-14)
- OQ6: What does the Vecteezy contributor agreement say? (UG-3)
- OQ7: Line 5/6 and line 10 for the Principal, and Dreamstime's TIN rule. Adviser topic. (UX-1, UTX-4)
- OQ8: Do BFL's and Stability's processors accept Ukrainian-issued cards?
- OQ9: What exactly are OpenAI's exceptions? Confirm with OpenAI support.
- OQ10: What is Payoneer's current region rule? (UX-11)

criteria:
1 ✓ verdicts for all 4 agencies under one declared standard (FND-3): Adobe YES (derived) on UAD-1/UAD-4; Dreamstime YES on UDT-4; 123RF and Vecteezy UNCLEAR. Magnific excluded per DR-0018.
2 ✓ methods and minimums for all 4 (UAD-2/3, UDT-1, URF-2/4 + URF-1 SR, UVZ-1–5); fees where published; providers UPP-1–7 with staleness flags (FND-5, FND-6).
3 ✓ form names; treaty fields; Ukraine 10% (UAD-7, UVZ-9); Vecteezy rights-holder rule (FND-1); IRS line 5/6 and line 10 quoted exactly (FND-2); Dreamstime and 123RF tax rows flagged SR (FND-4); interpretation flagged for the adviser.
4 ✓ USN-1–5 (current OFAC scope; no further regions found, FND-9), UAD-4/9, UPP-4/5/7, UGG-3, UOA-1/2, UBF-1, UST-1.
5 ✓ agency table (carried rows with F-ID status, eligibility standard, corrected cells) and API table.
6 ✓ rows under DR-0027 keys and split TTLs, numbered per key (FND-8); PS-TAX-US-UA corrected.
7 ✓ four APIs with verdicts, OpenAI exceptions investigated, payment requirements, PS-TOOL-AVAIL-*-UA rows.
8 ✓ UX-1 re-scoped to UX-11; UG-1 to UG-16; OQ1–OQ10.
self-check: P-RES§3 ✓ · L6 ✓ · scope ✓

```
=== END RESEARCH ===
```

No QBATCH: no open question needs an orchestrator answer for r2.
