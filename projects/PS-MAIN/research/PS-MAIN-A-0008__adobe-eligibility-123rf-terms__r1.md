<!-- artifact: PS-MAIN-A-0008 · task: PS-MAIN-T-0008 · revision: r1 · status: SUBMITTED (self-check done; A1 next) · producer: researcher (Claude Opus), Deep Research chat · written by the producer per the brief's OUTPUT FORMAT · change packet against PS-MAIN-A-0006 r2 -->

```
=== RECEIPT PS-MAIN-T-0008 ===
from: RES (Deep Research chat, task PS-MAIN-T-0008)   to: ORCH-PS-MAIN
project: PS-MAIN   risk: R1
stamp: K@1.0.0 DC-PS@1.0.0 L2@1.0.0 L3@1.0.0 L6@1.0.0 P-RES@1.0.0 · amendments loaded: AM-0001–AM-0009 (in force for this brief: AM-0001, AM-0002, AM-0006, AM-0008)
refs: BRIEF PS-MAIN-T-0008 · PS-MAIN-A-0006 r2 · AUDIT PS-MAIN-T-0003 r2 A2 · F-0054 · F-0056 · F-0060 · F-0064 · F-0072 · DR-0019 · DR-0027 · DR-0029 · DR-0034 · DR-0036 · DR-0038 (added mid-task by ORCH message)
```
- **Research question:** (1) Is there official Adobe evidence that affirmatively establishes or excludes registration or payout for a Ukraine-resident Adobe Stock contributor, judged under r2's standard (a) affirmative statement/record or (b) exhaustive restriction list? (2) What do the current 123RF contributor agreement and tax-treaty pages say, read in a real browser, or why could they not be read? (3) Correct the Gemini terms date (A2 FND-2). (4) Remove the "not reproduced" qualification for Dreamstime (A2 FND-3).
- **Decision informed:** the Principal's choice of agencies from 123RF, Adobe Stock, Dreamstime and Vecteezy (DR-0019). Options only, no recommendation (P-RES§1.1).
- **Scope:** A2 findings FND-1 to FND-4 against A-0006 r2. Keys PS-AGENCY-ELIG-adobestock-UA, PS-AGENCY-ELIG/PAYOUT/TAX-123rf-UA, PS-AGENCY-TAX-dreamstime-UA, PS-TOOL-AVAIL-gemini-UA #2. Out of scope: rows the cross-check confirmed, agency choice, Magnific.
- **Required confidence:** primary sources (P-RES§3.1), read raw in the browser where possible. Reads that went through a summarising tool are marked `read via summary` (AM-0002).
- **Budget:** one session. Tools: web search, web fetch, built-in browser (read-only). No sign-in, no account creation, no purchases.
- **Questions at check-in:** none. The brief was clear, so work went ahead in automated mode. One evidence-standard question came up during the work and is raised in a separate QBATCH at the end. It does not block this packet.
- **Mid-task instruction:** ORCH message applying DR-0038 (read both hosts when a provider serves a page on two documentation hosts; report differences as contradictions). Applied to UGG-2. DR-0036 applied to its source cell.

---

```
=== RESEARCH PS-MAIN-T-0008 r1 ===
from: RES (Deep Research chat, task PS-MAIN-T-0008, revision r1)   to: ORCH-PS-MAIN
project: PS-MAIN   risk: R1
stamp: K@1.0.0 DC-PS@1.0.0 L2@1.0.0 L3@1.0.0 L6@1.0.0 P-RES@1.0.0 (+ AM-0001, AM-0002, AM-0006, AM-0008)
refs: BRIEF PS-MAIN-T-0008 · PS-MAIN-A-0006 r2 · AUDIT PS-MAIN-T-0003 r2 A2 (FND-1, FND-2, FND-3, FND-4) · DR-0019 · DR-0022 · DR-0027 · DR-0029 · DR-0034 · DR-0036 · DR-0038
```

**Change-packet rule:** This packet replaces only the A-0006 r2 rows and sections listed below. Each one is restated in full. Every other r2 row, cell and section stands unchanged. New rows continue r2's ID series (UAD-10+, URF-5+, UX-12+, UG-17+, OQ11+). A row restated here carries the suffix "(T-0008)".

**question:** see RECEIPT. **decision informed:** agency choice (DR-0019). Options only.

**answer** (restated in full; replaces r2 answer items 1–5) · confidence: medium overall (Adobe verdict: high that neither (a) nor (b) was found; 123RF split: medium–high; corrections: high)
1. Eligibility, judged on evidence about registration or service only: **Adobe Stock UNCLEAR** (was YES (derived)). No Adobe statement or record of registering or paying Ukraine residents was found. No exhaustive restriction list was found either: the region page covers only Russia and Belarus, the General Terms allow blocking "in certain countries" without naming them, and payout-provider availability "varies by region". Nothing found excludes Ukraine, so the verdict is not NO. Dreamstime YES: it paid Ukrainian contributors in 2022–23 (aging evidence). 123RF and Vecteezy UNCLEAR.
2. Payout methods and minimums: Adobe PayPal, Payoneer or Skrill, min $25. Dreamstime check, PayPal, Payoneer or Skrill, min $100. 123RF PayPal, Payoneer or Skrill (its contributor page adds Alipay for China only), min PayPal $50 (current contributor-page example plus 2014 blog). Skrill $100 and Payoneer $50 appear only in the 2014 blog, because the current image agreement could not be read. Vecteezy PayPal or Payoneer, min $25, settable up to $2,000. 123RF's payout fee clause is agreement-only. 123RF payout dates conflict: by the 17th, or the 15th or later (UX-12).
3. Payout providers: unchanged from r2. Payoneer's 2025 guide describes withdrawals to Ukrainian banks; its region-exclusion pages date from about 2022. PayPal's pages conflict on commercial receipt. Skrill UNCLEAR.
4. Tax: all four use US withholding, 30% by default. Adobe and Vecteezy list Ukraine at 10%, article 12(2). A rights holder needs no TIN at Adobe or Vecteezy. Dreamstime's undated tax FAQ asks for a US TIN; it was read raw on 2026-11-14 and confirmed by the A2. 123RF's tax document, 30% default and rate page come from the agreement only; the rate page is behind sign-in. The IRS accepts an SSN/ITIN or a foreign TIN.
5. APIs: unchanged from r2, except that the Gemini terms are effective 2026-03-23 on both hosts.

**method:** Built-in browser in a tab of its own (other jobs' tabs were left untouched). Text was read from the rendered page (get_page_text or DOM text). Final URL, title and canonical were captured with each read. Access times are UTC; "≈" means the time is bracketed by neighbouring timestamped reads. Read column: **B** = raw browser read of page text, operative words quoted; **Bm** = browser read of page markup (meta/link tags); **Σ** = **read via summary** (AM-0002; the A1 or the cross-check must confirm against the original). Quotes are kept to short operative fragments; everything else is paraphrased. Conf.: H = explicit primary text; M = partial, undated, regional copy or derived; L = stale, secondary or interpretation.

**Browser actions beyond open-and-read (disclosed per ORCH instruction, received after the browser work was finished):** Pages were opened by URL only (preview_start, navigate). Besides get_page_text, I ran **read-only page scripts** (javascript_tool; nothing on any page was changed) for these purposes:
- (i) Capture the final URL, title, canonical and a timestamp after each redirect. The canonical tag and timestamp aren't available otherwise; the final URL and title are also in the tab context, so the script was a convenience there.
- (ii) Read FAQ answers that were collapsed (123RF FAQ, Adobe payment-providers FAQ, 123RF Terms of Use). That text is in the page but not in get_page_text's visible text, so a script was needed.
- (iii) Read page markup (meta dates on the 123RF blog, hreflang on Adobe pages; read column Bm). A script was needed.
- (iv) Read helpx.adobe.com body text while get_page_text answered "still loading". A script was needed at the time.
- (v) Locate keywords and link targets in long pages (123RF agreements and terms, Adobe pages). This was a convenience; read_page or get_page_text with manual scanning would have worked.

One network-log read (read_network_requests) returned a truncated document body and was not used as evidence. One click sequence on the 123RF FAQ (expand an answer, then follow the terms link) failed before acting because the pane was hidden; nothing was clicked, and the link's target was recorded from its href instead. One scripted same-site URL probe was refused by the session's permission layer and not retried (UG-19). Nothing was typed into any page and no form was touched. Site approvals were requested once per site with scope "site", as the brief allows (123rf.com, blog.123rf.com, community.adobe.com, helpx.adobe.com, adobe.com, blog.adobe.com, ai.google.dev, dreamstime.com). That may explain the repeated approval prompts.

**Page access (raw browser, 2026-11-14 unless stated)**

| Requested | Final URL · title | Result | Accessed (UTC) |
|---|---|---|---|
| https://www.123rf.com/submit/agreement.php | https://www.123rf.com/ · "Stock Photos, Vectors and Royalty Free Images from 123RF" · canonical https://www.123rf.com/ | Homepage; no agreement | 19:21:38 |
| https://www.123rf.com/tax/taxtreaty.php | https://www.123rf.com/login/?redirect=%2Ftax%2Ftaxtreaty.php · "Sign In to your 123RF account - 123RF" | Sign-in wall; not signed in | 19:22:52 |
| https://www.123rf.com/submit/photographersfaq.php | same · FAQ | Read; its "Photographer Submission Terms & Conditions" link = https://www.123rf.com/submit/agreement.php | ≈19:22 |
| https://www.123rf.com/contributors/ | same · contributor landing page | Read | ≈19:22 |
| https://www.123rf.com/sellimages/ | same · "Sign up as a 123RF Content Contributor" | Step 1 of 3 sign-up form; no agreement link; not continued (account creation) | ≈19:23 |
| https://www.123rf.com/terms/ | same · "Terms Of Use - 123RF" | Read | ≈19:24 |
| https://www.blog.123rf.com/get-started-as-a-123rf-contributor | same | Read; links to agreement.php and agreement_audio.php | ≈19:24 |
| https://blog.123rf.com/sign-up-contributor | https://www.blog.123rf.com/heres-how-to-sign-up-as-a-contributor-on-123rf | Read; no agreement link | ≈19:25 |
| https://www.123rf.com/submit/agreement_audio.php (blog link) | https://www.123rf.com/contrib/agreement-audio/ · "123RF.COM Audio Contributor Agreement" · canonical https://www.123rf.com/contributor/agreement-audio/ | Read (audio contributors only) | 19:25:34 |
| https://www.123rf.com/contributor/agreement/ (path inferred from the audio agreement's canonical) | https://www.123rf.com/ | Homepage | 19:26:07 |
| https://www.123rf.com/contributor/agreement-audio/ (the audio canonical itself) | https://www.123rf.com/ | Homepage | ≈19:26 |
| helpx.adobe.com: sign-up · payment providers FAQ · region page · verify email/phone · account management · account guidelines · payment requirements · contributor overview | same URLs | Read (pages first stalled on a www.adobe.com script; loaded after site approval) | 19:32:06 · 19:32:15 · 19:32:44 · 19:41:39 · 19:42:44 · 19:42:54 · 19:44:08 · 19:44:20 |
| https://ai.google.dev/gemini-api/terms | https://aistudio.google.com/docs/terms · "Gemini API Additional Terms of Service - Gemini API \| Google AI Studio" | Cross-host redirect; target read | 19:50:46 |
| https://www.dreamstime.com/faqs-detail-6 | same · "Tax center & withholding taxes - Frequently Asked Questions - Dreamstime" | Read; full FAQ text present | 19:53:45 |
| blog.adobe.com, community.adobe.com, www.adobe.com pages | — | Hung in "loading" in the pane (50 s timeouts) → summarising fetch (Σ) | ≈19:27–19:40 |

### findings (changed and new rows only)

*A. Adobe Stock*

| ID | Claim | Source URL | Published/upd | Accessed | Read | Conf. |
|---|---|---|---|---|---|---|
| UAD-4 (T-0008) | The page title is "Adobe Stock payment options in Russia and Belarus". The intro limits it to payment providers operating in Russia and Belarus "due to sanctions and banking restrictions". The status tables cover only Russia (PayPal and Payoneer not available; Skrill no new accounts) and Belarus (PayPal varies; Payoneer not available; Skrill available). The page says Adobe pays "all eligible contributors" but does not define eligible, and it never says other countries are unrestricted. Ukraine is not mentioned. **Not an exhaustive list (b).** A2 FND-1 confirmed. | https://helpx.adobe.com/stock/contributor/payments-earnings/payment-taxes/region-specific-payment-information.html | 2026-09-14 | 19:32Z | B | H |
| UAD-10 | Sign-up help: Adobe Stock "welcomes creators from around the world". Conditions to become a contributor: at least 18, an active email address and phone number, and an active payout method. One account per contributor. A residential address is required for tax information. No country list; Ukraine not named. Neither (a) nor (b). | https://helpx.adobe.com/stock/contributor/get-started/manage-your-account/sign-up-as-a-stock-contributor.html | 2026-06-11 | 19:32Z | B | H |
| UAD-11 | Payment requirements: provider "availability varies by region". PayPal is available globally (premium account required in Japan). Payoneer is for contributors outside the US (required provider in Indonesia, South Africa, South Korea and Turkey). Skrill is available in most countries (no new accounts in Russia). This describes provider availability, not Adobe registration. No exhaustive list. | https://helpx.adobe.com/stock/contributor/payments-earnings/payment-taxes/payment-requirements.html | 2026-06-11 | 19:44Z | B | H |
| UAD-12 | Contributor Agreement: incorporated by reference into the Adobe General Terms (www.adobe.com/go/terms). Residents outside the US contract with Adobe Canada Services Corporation; Germany residents have separate terms. No export, sanctions or country-eligibility clause. | https://wwwimages2.adobe.com/content/dam/cc/en/legal/servicetou/Adobe-Stock-Contributor-Agreement-en_US-20240618.pdf | eff. 2024-06-18 | ≈19:37Z | Σ | M |
| UAD-13 | Adobe General Terms, MENA-English copy on adobe.com (published and effective 2025-10-03). §12 (trade sanctions and export control) requires compliance with US and other laws and a warranty that the user is not barred from receiving the Services; it has no country list. §16.2 says access to certain Services "may be blocked in certain countries" without naming them, and bars users in China from online services. Open-ended, so **not (b)**. The global page was not read (UG-4). | https://adobe.com/mena_en/legal/terms-2.html | eff. 2025-10-03 | ≈19:38Z | Σ | M (regional copy) |
| UAD-14 | Adobe Trade Compliance page: no list of restricted countries or regions. Stock is classified EAR99. | https://www.adobe.com/legal/compliance/export.html | n/s | ≈19:38Z | Σ | M |
| UAD-15 | Adobe blog: Adobe featured artwork by Ukrainian artists on the Adobe Stock homepage, waived 90 days of billing for Creative Cloud/Document Cloud customers in Ukraine, and halted new sales in Russia. Nothing on registering or paying Ukraine-resident contributors. *Interpretation:* not (a), because neither residence nor contributor status is stated. | https://blog.adobe.com/en/publish/2022/04/08/adobes-continuing-efforts-to-support-ukraine | 2022-04-08 | ≈19:36Z | Σ | L (aging; not on point) |
| UAD-16 | Adobe Stock "Contributor Spotlight" posts. 2017: the contributor is Ukraine-born and lives in Houston, Texas. 2019: the contributor began his career in Ukraine; current residence not stated. Not (a). | https://blog.adobe.com/en/publish/2017/01/09/contributor-spotlight-natalia-hubbert ; https://blog.adobe.com/en/publish/2019/01/08/contributor-spotlight-aleksey-teksomolika | 2017-01-09 ; 2019-01-08 | ≈19:36Z | Σ | L |
| UAD-17 | Adobe localises contributor help for Ukraine: the sign-up page's markup declares a uk-UA alternate (helpx.adobe.com/ua/stock/contributor/get-started/manage-your-account/sign-up-as-a-stock-contributor.html), and the help index's region selector offers "Україна". This is localisation only and does not count, for the same reason withholding tables do not. | https://helpx.adobe.com/stock/contributor/get-started/manage-your-account/sign-up-as-a-stock-contributor.html | 2026-06-11 | 19:32Z | Bm | M (fact) · not evidence |
| UAD-18 | Community reports from non-staff users, with no Adobe staff reply and no official list linked. Bangladesh missing from the contributor sign-up country list (2025-11-05). Georgia missing from the region list, with "New account creation is not available at this time" (2026-09-23 and 2026-10-08). Ukraine not mentioned. This suggests the sign-up flow has a country list with exclusions beyond RU/BY. User reports only; not (a) or (b) for either side. | https://community.adobe.com/questions-38/please-add-bangladesh-to-adobe-stock-contributor-country-list-317448 ; https://community.adobe.com/questions-38/cannot-create-adobe-stock-contributor-account-from-georgia-1643423 | 2025-11-05 ; 2026-09-23/10-08 | ≈19:39Z | Σ | L (secondary) |
| UAD-19 | Community thread (non-staff): a Community Expert and the poster say Adobe Stock is and was available for Ukraine. No Adobe staff reply; some replies were collapsed. Not (a). | https://community.adobe.com/questions-38/help-ukrainian-photographers-work-with-stock-323174 | 2022-04-26 | ≈19:40Z | Σ | L (secondary) |

Also checked, with no country, region or residence wording beyond UAD-1 (all B): verify email and phone (upd 2026-09-28), account management (2026-06-11), payment providers FAQ (2026-06-11), contributor overview (2026-06-11; "worldwide" and "global" marketing language only). UAD-1 was re-read raw at 19:42Z and is unchanged: name, email address and country of residence must match legal documents. A2-confirmed row, not restated.

*Derived (Adobe verdict under r2's standard):* (a) none found. UAD-15 to UAD-17 and UAD-19 name Ukraine but not Adobe registering or paying Ukraine residents, or they are non-staff posts. (b) none found. UAD-4 is scoped to RU/BY, and UAD-11 and UAD-13 state open-ended regional limits. Nothing found excludes Ukraine → **UNCLEAR** (not NO).

*B. Dreamstime*

| ID | Claim | Source URL | Published/upd | Accessed | Read | Conf. |
|---|---|---|---|---|---|---|
| UDT-3 (T-0008) | Withholding applies to each sale to US buyers. Non-treaty residents pay 30% and need no ITIN, but still file a W-8BEN. Treaty claimants "MUST complete Part II" and give a US TIN on "Line 6 of Part I" (2006-form line numbering, UTX-5). Applied since 2010-09-15. Read raw in the browser, and the A2 read the original page too, so the "not reproduced" flag is removed. **No publication or update date shown: undated, aging.** | https://www.dreamstime.com/faqs-detail-6 | n/s | 19:53Z | B | M (undated) |

*C. 123RF*

| ID | Claim | Source URL | Published/upd | Accessed | Read | Conf. |
|---|---|---|---|---|---|---|
| URF-1 (T-0008) | **The image Contributor Agreement was not obtained.** In the browser, the URL lands on the homepage (see Page access). The FAQ's terms link and the blog's agreement link both point to this same URL. A path on the site's new scheme also lands on the homepage. The r1 clause content (cl. 3.1, 3.3(d), 5.2, 5.3, 6.1–6.3, 7.2, 7.3, 9.1, 15; "123RF Limited") remains a single unreproduced read: **agreement-only, UNVERIFIED**. | https://www.123rf.com/submit/agreement.php → https://www.123rf.com/ | n/s | 19:21Z | B (access) | L (content) |
| URF-5 | The tax-treaty page is login-gated: it redirects to the 123RF sign-in page. Not signed in (brief). | https://www.123rf.com/tax/taxtreaty.php → https://www.123rf.com/login/?redirect=%2Ftax%2Ftaxtreaty.php | n/s | 19:22Z | B | H (access) |
| URF-6 | Contributor page: payouts go to the chosen method, one of PayPal, Skrill, Payoneer or Alipay (China only). The contributor must be registered with that provider. | https://www.123rf.com/contributors/ | n/s | ≈19:22Z | B | M |
| URF-7 | Same page: all payments are automatic "on the 15th of every month or later", depending on when the minimum threshold is reached. Example: US$50 reached by the end of February with PayPal is paid by the third week of March. Commission 30–60%. | https://www.123rf.com/contributors/ | n/s | ≈19:22Z | B | M |
| URF-8 | Blog "Get Started" (markup: published 2020-06-22, modified 2022-12-07). Contributors must be over 18 to contract with "123RF Limited". A government ID verifies age and is used for payment (passport, national ID, driving licence or company incorporation documents). Contributors must agree to the 123RF Contributor Agreement (links to the agreement.php URL), and audio contributors also to the Audio Contributor Agreement. Initial review of about 10 items. Confirms URF-3 raw. | https://www.blog.123rf.com/get-started-as-a-123rf-contributor | 2020-06-22, upd 2022-12-07 | ≈19:24Z | B | M |
| URF-9a | *Adjacent document, audio contributors only, not used to confirm any image-agreement row:* the Audio Contributor Agreement, with party "123RF LIMITED" and no version or date shown. Eligibility: the contributor warrants being 18+ with legal capacity, and must submit at least one government ID at account creation (passport, ID card, driver's licence or certificate of incorporation). 123RF may refuse uploads, payment processing or review until a valid ID is provided. | https://www.123rf.com/contrib/agreement-audio/ (via https://www.123rf.com/submit/agreement_audio.php) | n/s | 19:25Z | B | M (adjacent) |
| URF-9b | Same, payout: paid only when the Minimum Payout Threshold is met and the withholding tax document has been completed on the platform. Amounts below the threshold carry forward. Payment is automatic, with no payment until a method is selected. Minimums: PayPal US$50, Skrill US$100, Payoneer US$50. Payments on or after the 15th. The balance is forfeited if the account is cancelled before the threshold. | same | n/s | 19:25Z | B | M (adjacent) |
| URF-9c | Same, fee: if a change of payment preference or address causes extra processing or bank charges through no fault of 123RF, 123RF may net an equal processing fee ("Additional Transaction Fees"). | same | n/s | 19:25Z | B | M (adjacent) |
| URF-9d | Same, tax: without the completed withholding tax document, commission that is subject to tax is withheld at 30%, with the amount based on the structure at taxtreaty.php. The contributor is responsible for tax declarations in the country of residence. | same | n/s | 19:25Z | B | M (adjacent) |
| URF-9e | Same, law and country: Hong Kong law, with arbitration in Hong Kong. No country-eligibility, sanctions, embargo or export clause found (text searched for country, sanction, embargo, export, Russia, Ukraine, Belarus). | same | n/s | 19:25Z | B | M (adjacent) |
| URF-10 | 123RF Terms of Use (site and buyer terms, "Last Updated: 23 October 2026"). Site owned and operated by Inmagine Lab Pte. Ltd. No sanctions, embargo or export clause. Not the contributor agreement. | https://www.123rf.com/terms/ | 2026-10-23 | ≈19:24Z | B | M |
| URF-11 | FAQ, raw. To register, tick the contributor box on the registration page, then agree to the "123RF.com Photo Contributor Agreement" on the upload page. A contributor is official once a valid ID is uploaded and the initial 10 images pass. Payment needs no request: 123RF pays "If you are eligible" (eligibility undefined) via the selected method, by the 17th. Methods are PayPal, Payoneer and Moneybookers/Skrill. No country wording. Adds detail to URF-2, which A2 confirmed. | https://www.123rf.com/submit/photographersfaq.php | n/s | ≈19:22Z | B | M |

*G. Generation APIs*

| ID | Claim | Source URL | Published/upd | Accessed | Read | Conf. |
|---|---|---|---|---|---|---|
| UGG-2 (T-0008) | Gemini API Additional Terms: "Effective March 23, 2026". Use requires age 18+, is for professional or business use rather than consumer use, and is allowed only within an available region. Paid services are billed via Cloud Billing. **Hosts (DR-0036, DR-0038):** in the browser, ai.google.dev/gemini-api/terms redirected to aistudio.google.com/docs/terms, which was read raw (2026-11-14 19:50Z). The summarising fetch of ai.google.dev/gemini-api/terms (2026-11-15 ≈07:48Z) returned content with canonical ai.google.dev/gemini-api/terms, the same effective date and the same four sentences. No difference, so no contradiction. | https://aistudio.google.com/docs/terms (old host https://ai.google.dev/gemini-api/terms redirects) | eff. 2026-03-23 | 2026-11-14 19:50Z | B (+Σ old host) | H |

### Neutral comparison: agencies (changed rows only; each complete; eligibility standard unchanged from r2)

| | 123RF | Adobe Stock | Dreamstime | Vecteezy |
|---|---|---|---|---|
| **Registration / verification for Ukraine** | **UNCLEAR**: no (a), no (b) (URF-1–3, URF-11) | **UNCLEAR**: no (a), no (b). Region page covers RU/BY only and is not exhaustive (UAD-4); sign-up conditions have no country list (UAD-10); General Terms allow unnamed country blocks (UAD-13); non-staff reports of other excluded countries (UAD-18) | **YES**: (a) paid Ukrainian contributors 2022–23 (UDT-4); aging | **UNCLEAR**: no (a), no (b) (UVZ-2, -10; UG-3) |
| **Identity verification** | Government ID; approved after valid ID plus the initial 10 images (URF-2, URF-11; URF-3, URF-8). "Review or payment withheld until ID" is agreement-only (URF-1; parallel in audio agreement URF-9a) | Name/country match legal documents; email + phone for payout (UAD-1, -3) | Full profile; no ID process published (UDT-1) | ID verification for payouts (UVZ-2, -3) |
| **Payout methods** | PayPal, Payoneer, Skrill (URF-2, URF-11); contributor page adds Alipay for China only (URF-6; UX-13) | PayPal, Payoneer, Skrill (UAD-2) | Check, PayPal, Payoneer, Skrill (UDT-1) | PayPal, Payoneer (UVZ-1–3) |
| **Minimum payout** | PayPal $50 (URF-7 current example; URF-4 2014). Skrill $100 / Payoneer $50 only in URF-4 (2014, stale); image agreement unreadable (URF-1) | $25 (UAD-2, -3) | $100 (UDT-1) | $25 after tax; settable $25–$2,000 (UVZ-4, -5) |
| **Payout trigger / timing** | Automatic. "By the 17th" (URF-2, URF-11) vs "15th … or later", by the 3rd week of the following month (URF-7): UX-12 | On request; 45 days after first sale; 7–10 business days (UAD-2, -3) | On request; days to 1 week (UDT-1) | Automatic, monthly (UVZ-4–6) |
| **Payout fees (agency)** | Possible processing fee ("Additional Transaction Fees"): agreement-only, image agreement unreadable (URF-1); same clause in audio agreement (URF-9c) | Not published | Not published | Not published |
| **Tax form** | "Withholding tax document", unnamed: agreement-only (URF-1); same in audio agreement (URF-9d) | W-8BEN in Tax Center (UAD-5, -6) | W-8BEN online (UDT-3; undated) | W-8BEN in content manager (UVZ-7) |
| **Ukraine rate / treaty field** | Rate page behind sign-in (URF-5; UG-2) | 10% / 10%, art. 12(2); rate field (UAD-6, -7) | Part II required (UDT-3; undated) | 10% / 10%, art. 12(2); Part II (UVZ-7, -9) |
| **TIN for treaty claim** | Not stated | Not required (UAD-5) | US TIN (ITIN) required (UDT-3; undated, 2006-form line numbering) | Not required for a rights holder; US TIN only for non-rights-holders (UVZ-7) |
| **Withholding default / scope** | 30% when the document is missing: agreement-only (URF-1). Audio agreement the same, on commission "subjected to tax" (URF-9d). No US-only limit in either text read | 30% maximum; US sales (UAD-2, -5) | 30%; US buyers only (UDT-3; undated) | 30%; US downloads (UVZ-7, -8) |
| **Sanctions / region notes** | None in readable 123RF texts: Terms of Use (URF-10) and audio agreement (URF-9e); image agreement unreadable (URF-1) | Payout limits RU/BY (UAD-4); General Terms: unnamed country blocks, China online services barred (UAD-13); 2012 embargo list stale (UAD-9) | None found (UG-1) | None in site terms (UVZ-10) |

### contradictions (reported, not resolved) — changed and new only
- **UX-1 (T-0008):** For a rights holder, Adobe (no US or foreign TIN, UAD-5) and Vecteezy (no ITIN, UVZ-7) agree. Dreamstime requires a US TIN/ITIN for any treaty claim (UDT-3; undated). The IRS requires an SSN/ITIN on line 5 or a foreign TIN on line 6 for certain treaty claims (UTX-4), which is in tension with Adobe's "no TIN" (Adobe cites a special IRS agreement).
- **UX-2 (T-0008):** Withholding scope: Dreamstime US buyers only (undated), Vecteezy US downloads, Adobe US sales. 123RF's scope is stated only in agreements: the image agreement is unreadable, and the audio agreement applies 30% to commission "subjected to tax" with no US-only limit (URF-1, URF-9d).
- **UX-7 (T-0008):** 123RF contracting party: "123RF Limited" (blog URF-8; audio agreement URF-9a) vs Inmagine Lab Pte. Ltd. (site owner per Terms of Use URF-10; all page footers). Both read raw; no longer a single read.
- **UX-12 (new):** 123RF payout timing: "by the 17th" (FAQ, URF-11) vs "on the 15th of every month or later", by the 3rd week of the following month (contributor page, URF-7). The audio agreement says on or after the 15th (URF-9b), and the 2014 blog said around the 13th–17th (URF-4).
- **UX-13 (new):** 123RF payout methods: the FAQ names PayPal, Payoneer and Moneybookers/Skrill (URF-11); the contributor page adds Alipay for China only (URF-6).
- *DR-0038 check:* Gemini terms are served on two hosts with the same date and operative wording, so there is no contradiction (UGG-2). No other in-scope provider served one page on two documentation hosts. 123RF serves the audio agreement at /contrib/agreement-audio/ while its declared canonical /contributor/agreement-audio/ redirects home. This path inconsistency is recorded in the Page access table.

### gaps (pages checked) — changed and new only
- **UG-2 (T-0008) 123RF:** The tax-treaty page is behind sign-in (URF-5); not read, since signing in is outside the brief.
- **UG-4 (T-0008) Adobe:** The global General Terms page was not read raw: www.adobe.com pages hung in the pane, and the fetch tool refused www.adobe.com/legal/terms.html as not allowlisted. The MENA-English copy on adobe.com was read via summary (UAD-13). The 2012 PDF (UAD-9) is still the only dated embargo list read.
- **UG-12 (T-0008):** Neither Adobe nor 123RF documents its sign-up country list. Inspecting either list means starting account creation, which is outside the brief. Adobe's list is known only from non-staff reports (UAD-18).
- **UG-13 (T-0008):** Rows marked B in this packet were read raw in the browser. Rows marked Σ were read via summary (AM-0002) and need confirmation. r2's rows keep r2's marking.
- **UG-14 (T-0008):** Dreamstime half closed: read raw on 2026-11-14 (UDT-3), and the A2 read the original page. The 123RF half stays open: the agreement URL lands on the homepage in a real browser (URF-1).
- **UG-17 (new) Adobe:** No official list of supported contributor countries and no Adobe statement on Ukraine-resident contributors found. Checked (B): sign-up, verify email/phone, account management, account and submission guidelines, contributor overview, payment requirements, payment providers FAQ, region-specific payment page, and the contributor help index (link inventory). Checked (Σ): Contributor Agreement 2024-06-18, General Terms (MENA copy), Trade Compliance page, Adobe blog 2022-04-08 and two Contributor Spotlights, three community threads. Web searches for an Adobe Stock contributor country list returned only community threads.
- **UG-18 (new):** blog.adobe.com, community.adobe.com and www.adobe.com pages did not finish loading in the browser pane (50 s timeouts, repeated). These were read via summary instead.
- **UG-19 (new) 123RF:** No current public copy of the image Contributor Agreement was found by site navigation (FAQ, contributor page, sign-up page step 1, two blog posts) or by web search. One URL probe by script was refused by the session's permission layer and was not retried.

### implications (options; predicted impact)
1. **Adobe eligibility (S):** Adobe now stands with 123RF and Vecteezy at UNCLEAR; only Dreamstime has (a). Options: A) choose agencies with Adobe flagged UNCLEAR. B) Obtain a written Adobe statement through the Contributor Relations contact page. This is an external message, so it needs Operator/Principal handling (L5). C) The Principal checks the sign-up region list with his own Adobe ID; the System may not create accounts.
2. **123RF agreement-only facts (S; I if generalised):** Options: A) keep ELIG #3 and #5, PAYOUT #4 and TAX #1–#2 UNVERIFIED as agreement-only. B) The Principal, if he registers, reads the agreement and the tax-treaty page while signed in and supplies the text. C) Cite the audio agreement as corroboration. This is an evidence-standard choice, raised as QBATCH Q-?1.
3. **Register housekeeping (S):** F-0054 statement #2 restated and #4–#6 added. F-0063: drop the "single read" note; it remains VERIFIED (DR-0034). F-0072: date correction only; per DR-0036 its source cell becomes the aistudio URL with the old host noted.
4. **Watch item (S):** Adobe and 123RF updated the pages relied on here between Jun and Oct 2026 (region page Sep 14, 123RF Terms Oct 23). The 90-day TTLs per DR-0027 apply.

### facts for register (changed and new rows only)
All rows are UNVERIFIED until the A1 and the cross-check (AM-0006) confirm them. Σ rows are read via summary. "Basis" separates FAQ/blog-confirmed statements from agreement-only ones (brief scope 2). Keys and TTLs per DR-0027. Statements not listed are unchanged from r2. Accessed 2026-11-14 (UTC) unless noted.

| Key | # | Statement | Source (URL read) | Basis | Published | TTL |
|---|---|---|---|---|---|---|
| PS-AGENCY-ELIG-adobestock-UA | 2 (restated) | Adobe's region-specific payment page covers payment-provider limits in Russia and Belarus only; it does not say other countries are unrestricted | https://helpx.adobe.com/stock/contributor/payments-earnings/payment-taxes/region-specific-payment-information.html | Adobe help (B) | 2026-09-14 | 90 d |
| PS-AGENCY-ELIG-adobestock-UA | 4 (new) | Sign-up conditions: 18+, active email and phone number, active payout method; no country list | https://helpx.adobe.com/stock/contributor/get-started/manage-your-account/sign-up-as-a-stock-contributor.html | Adobe help (B) | 2026-06-11 | 90 d |
| PS-AGENCY-ELIG-adobestock-UA | 5 (new) | The Contributor Agreement is incorporated by reference into the Adobe General Terms | https://wwwimages2.adobe.com/content/dam/cc/en/legal/servicetou/Adobe-Stock-Contributor-Agreement-en_US-20240618.pdf | agreement (Σ) | eff. 2024-06-18 | 90 d |
| PS-AGENCY-ELIG-adobestock-UA | 6 (new) | General Terms §16.2: access to certain Services may be blocked in certain countries, which are not named; §12 has no embargo list | https://adobe.com/mena_en/legal/terms-2.html | General Terms, regional copy (Σ) | eff. 2025-10-03 | 90 d |
| PS-AGENCY-ELIG-123rf-UA | 1 (restated) | Contributor must be over 18 | https://www.blog.123rf.com/get-started-as-a-123rf-contributor | blog (B) | upd 2022-12-07 | 90 d |
| PS-AGENCY-ELIG-123rf-UA | 3 (restated) | The image Contributor Agreement has no country-eligibility or sanctions clause | https://www.123rf.com/submit/agreement.php (redirects to homepage) | **agreement-only**: r1 single read; UNREACHABLE 2026-11-14 | n/s | 90 d |
| PS-AGENCY-ELIG-123rf-UA | 4 (new) | Approved as a contributor once a valid ID is uploaded and the initial 10 images pass | https://www.123rf.com/submit/photographersfaq.php | FAQ (B) | n/s | 90 d |
| PS-AGENCY-ELIG-123rf-UA | 5 (new) | 123RF may withhold review and payments until a valid ID is provided | https://www.123rf.com/submit/agreement.php (redirects to homepage) | **agreement-only**: r1 single read; UNREACHABLE; parallel clause in audio agreement (URF-9a) | n/s | 90 d |
| PS-AGENCY-PAYOUT-123rf-UA | 2 (restated) | PayPal minimum payout US$50 | https://www.123rf.com/contributors/ ; https://www.blog.123rf.com/2-royalties-commissions-and-payment | contributor page example (B) + 2014 blog | n/s ; 2014-02-03 | 90 d |
| PS-AGENCY-PAYOUT-123rf-UA | 4 (restated) | Possible processing fee equal to "Additional Transaction Fees" when changes cause extra charges | https://www.123rf.com/submit/agreement.php (redirects to homepage) | **agreement-only**: UNREACHABLE; parallel clause in audio agreement (URF-9c) | n/s | 90 d |
| PS-AGENCY-PAYOUT-123rf-UA | 5 (new) | Skrill minimum payout US$100 | https://www.blog.123rf.com/2-royalties-commissions-and-payment | 2014 blog only (stale); otherwise agreement-only | 2014-02-03 | 90 d |
| PS-AGENCY-PAYOUT-123rf-UA | 6 (new) | Payoneer minimum payout US$50 | https://www.blog.123rf.com/2-royalties-commissions-and-payment | 2014 blog only (stale); otherwise agreement-only | 2014-02-03 | 90 d |
| PS-AGENCY-PAYOUT-123rf-UA | 7 (new) | Alipay offered for China only, in addition to PayPal, Skrill and Payoneer | https://www.123rf.com/contributors/ | contributor page (B) | n/s | 90 d |
| PS-AGENCY-PAYOUT-123rf-UA | 8 (new) | Payments made automatically on the 15th or later, depending on when the threshold is reached; example paid by the 3rd week of the following month (conflicts with #3, UX-12) | https://www.123rf.com/contributors/ | contributor page (B) | n/s | 90 d |
| PS-AGENCY-TAX-123rf-UA | 1 (restated) | Withholding tax document must be filed on the platform; otherwise 30% on commission subject to tax | https://www.123rf.com/submit/agreement.php (redirects to homepage) | **agreement-only**: UNREACHABLE; no FAQ/blog confirmation; parallel clause in audio agreement (URF-9d) | n/s | 90 d |
| PS-AGENCY-TAX-123rf-UA | 2 (restated) | Withholding amount follows the structure at https://www.123rf.com/tax/taxtreaty.php | https://www.123rf.com/submit/agreement.php (redirects to homepage) | **agreement-only**: UNREACHABLE; the rate page itself is behind sign-in (URF-5) | n/s | 90 d |
| PS-AGENCY-TAX-dreamstime-UA | 1 (restated) | Withholding only on sales to US buyers; 30% without treaty relief claimed on a W-8BEN (undated page) | https://www.dreamstime.com/faqs-detail-6 | Dreamstime FAQ (B; A2 read the original) | n/s | 90 d |
| PS-AGENCY-TAX-dreamstime-UA | 2 (restated) | Treaty rate requires W-8BEN Parts I and II and a US TIN (ITIN) on Line 6 of Part I (2006-form line numbering; undated page) | https://www.dreamstime.com/faqs-detail-6 | Dreamstime FAQ (B; A2 read the original) | n/s | 90 d |
| PS-TOOL-AVAIL-gemini-UA | 2 (restated) | Paid services via Cloud Billing; 18+; business use only | https://aistudio.google.com/docs/terms (old host https://ai.google.dev/gemini-api/terms redirects there in the browser; same content via fetch, 2026-11-15) | Google terms (B) | eff. 2026-03-23 | 90 d |

### open questions (changed and new only)
- **OQ4 (T-0008):** What rate and scope does 123RF apply for Ukraine? The rate page is behind sign-in (URF-5, UG-2).
- **OQ5 (T-0008):** Dreamstime half closed (UDT-3). Still open: what does the current 123RF image Contributor Agreement say (URF-1, UG-19)?
- **OQ11 (new):** Is Ukraine in Adobe's contributor sign-up/region list, and would Adobe confirm that in writing? (UG-12, UG-17, implication 1)
- **OQ12 (new):** Which 123RF payout date applies: by the 17th, or the 15th or later? (UX-12)

criteria:
1 ✓ Adobe restated **UNCLEAR** under r2's standard, with neither (a) nor (b) found. Operative wording given for the region page (UAD-4), sign-up page (UAD-10), payment requirements (UAD-11) and agreement/General Terms (UAD-12, UAD-13). Pages checked are listed in UG-17. Comparison row and ELIG-adobestock #2 restated; #4–#6 added.
2 ✓ The 123RF agreement (→ https://www.123rf.com/) and tax-treaty page (→ https://www.123rf.com/login/?redirect=%2Ftax%2Ftaxtreaty.php) failures are documented with final URLs (URF-1, URF-5, Page access). Rows are split into FAQ/blog-confirmed (ELIG #1, #4; PAYOUT #2, #5–#8) and agreement-only (ELIG #3, #5; PAYOUT #4; TAX #1–#2). The audio agreement is kept as adjacent evidence only (URF-9a–e; QBATCH Q-?1).
3 ✓ Item 3: UGG-2 and gemini #2 effective 2026-03-23, checked on both hosts (DR-0036, DR-0038). Item 4: UDT-3, the Dreamstime tax rows and the UX-1/UX-2 cells no longer say "single read"/"not reproduced"; the undated/aging warning is kept; the Dreamstime half of UG-14 and OQ5 is closed.
4 ✓ This block is present (AM-0001). The question is in a separate QBATCH.
self-check: P-RES§3 ✓ (primary sources first; secondary community items labelled L and not used for any verdict; contradictions UX-12 and UX-13 reported, not resolved; Σ rows flagged per AM-0002) · L6 ✓ · scope ✓ (no recommendation; confirmed rows, agency choice and Magnific untouched; no sign-in, account creation or form submission)

```
=== END RESEARCH ===
```

---

```
=== QBATCH PS-MAIN-T-0008 ===
Q-?1 [impact: S (I if made a general rule) | blocks: only the filing status of PS-AGENCY-ELIG-123rf-UA #5, PS-AGENCY-PAYOUT-123rf-UA #4, PS-AGENCY-TAX-123rf-UA #1–#2; nothing in this packet]
Context: The 123RF image Contributor Agreement cannot be read (its URL redirects to the homepage in a real browser). The 123RF Audio Contributor Agreement is readable and contains the same clause set (ID before review/payment, minimums $50/$100/$50, "Additional Transaction Fees", 30% default without the tax document, taxtreaty.php rate link, Hong Kong law), but it governs audio contributors only.
Question: May the Audio Contributor Agreement be cited as corroboration for the image-agreement statements?
A) No: adjacent context only; those rows stay agreement-only and UNVERIFIED.   B) Yes: as corroboration flagged "sibling agreement", eligible for the cross-check.   C) Yes, but only for payout/tax mechanics (minimums, fee, 30% default, rate link), not for eligibility clauses.
Recommended: A, because it is a different contract and P-RES§3.2 needs the governing primary source. B or C would set an evidence-standard precedent that the orchestrator or Principal should decide.
Source: BRIEF PS-MAIN-T-0008 scope 2 ("splitting statements confirmed by the FAQ/blog from agreement-only statements"); P-RES§3.2; URF-1, URF-9a–e.
=== END QBATCH ===
```
