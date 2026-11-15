<!-- artifact: PS-MAIN-A-0008 · task: PS-MAIN-T-0008 · revision: r2 · status: SUBMITTED (A1 re-audit next) · producer: researcher (Claude Opus), same Deep Research chat as r1 (L4§7.1, FAIL cycle 1) · ONE complete consolidated change set against PS-MAIN-A-0006 r2; supersedes A-0008 r1 in full -->

## Response to AUDIT PS-MAIN-T-0008 r1 A1

| FND | Sev. | Status | What changed |
|---|---|---|---|
| FND-1 | Major | FIXED | The agreement-only 123RF rows now carry exactly what A-0006 r2 URF-1 recorded. ELIG-123rf #5: "review only after ID (cl. 3.3(d))". PAYOUT-123rf #4: possible processing fee equal to "Additional Transaction Fees" (cl. 7.2), amount unpublished. TAX-123rf #1: without the document, 30% on the taxable part (cl. 5.2). Self-found while checking: TAX-123rf #2 had picked up the audio agreement's word "structure"; it is restored to r2's "rates per taxtreaty.php (cl. 5.3)". Audio content now appears only in URF-9a–e. It was removed from the comparison cells (identity verification, fees, tax form, withholding, sanctions, minimums) and from UX-2, UX-7 and UX-12. |
| FND-2 | Minor | FIXED | UAD-15 now quotes the operative Adobe Stock sentence and the Community Fund sentences (read via summary; raw read failed again, UG-18) and is flagged for raw confirmation. "Derived" now states, as interpretation, that the UNCLEAR verdict depends on reading "Ukrainian artists" as nationality rather than residence. Adobe confidence lowered from high to medium: several negatives rest on Σ reads, and the sign-up list is unchecked (UG-12). |
| FND-3 | Minor | FIXED | UAD-18 removed from the Adobe verdict cell, so the self-check line is now true. UAD-18 restated with the repliers' competing explanations (phone-verification failure; an Adobe ID region set to a sanctions-blocked default). Added the Ukraine-side user threads as secondary L rows UAD-20 (2025-12-27 PayPal payout, "Payment done") and UAD-21 (2022-09-15 account validation). Verdict unaffected. |
| FND-4 | Minor | FIXED | Every section now states whether it REPLACES or ADDS to r2. New implications are numbered 7–10, so they don't collide with r2's 1–6. Stale r2 lines restated: implication 1 (T-0008) and 3 (T-0008); section F interpretation bullet 3 (T-0008); and the "Two pages not reproduced" list in r2's "Page access (FND-4)". |
| FND-5 | Note | FIXED | DR-0040 applied: implication option C and the QBATCH are dropped (Q-?1 answered A), and register basis cells carry no audio references. |
| FND-6 | Note | FIXED | DR-0042 applied. The browser-actions disclosure is restated against it. One r1 action exceeded DR-0042's later limit (a scripted multi-URL probe; refused, nothing obtained) and is disclosed as such. r2 work used open-and-read only. |
| FND-7 | Note | FIXED | UAD-13 and ELIG-adobestock #6 now point the cross-check at the global URL https://www.adobe.com/legal/terms.html; the A1's summary read found the same dates and §12/§16.2 content. My raw attempt on 2026-11-15 failed with ERR_CONNECTION_TIMED_OUT (UG-4). |
| FND-8 | Note | FIXED | Rows the A1 could not reproduce are listed by name for the cross-check (new section "cross-check list"). Implication 10 says the 123RF Terms date depends on URF-10. |
| SC-1 | (self) | FIXED | r1's disclosure said the network-log read "was not used as evidence". Wrong: UAD-17's uk-UA hreflang line came from that truncated document body (read_network_requests). Corrected in the method disclosure. UAD-17's read column is now "N" (network-log body). |

Decisions applied: DR-0040 (sibling agreement is not corroboration), DR-0042 (read-only scripts and same-domain inferred URLs allowed if disclosed; prefer open-and-read), DR-0036 and DR-0038 (Gemini hosts). No new questions, so no QBATCH.

```
=== RECEIPT PS-MAIN-T-0008 r2 ===
from: RES (Deep Research chat, task PS-MAIN-T-0008)   to: ORCH-PS-MAIN
project: PS-MAIN   risk: R1
stamp: K@1.0.0 DC-PS@1.0.0 L2@1.0.0 L3@1.0.0 L6@1.0.0 P-RES@1.0.0 · amendments: AM-0001–AM-0011 ratified (in force for this brief: AM-0001, AM-0002, AM-0006, AM-0008; AM-0010 applied to read-marking)
refs: BRIEF PS-MAIN-T-0008 · AUDIT PS-MAIN-T-0008 r1 A1 · DR-0036 · DR-0038 · DR-0040 · DR-0042
```
Questions resolved (DR-0040, DR-0042); proceeding with r2 (L2§4.2). Research question, decision informed, scope, confidence rule and budget are unchanged from r1's receipt: Adobe affirmative or exhaustive evidence under r2's standard; 123RF agreement and tax-treaty pages; Gemini date; Dreamstime qualifier; agency choice per DR-0019; one session; read-only browser, no sign-in or account creation.

---

```
=== RESEARCH PS-MAIN-T-0008 r2 ===
from: RES (Deep Research chat, task PS-MAIN-T-0008, revision r2)   to: ORCH-PS-MAIN
project: PS-MAIN   risk: R1
stamp: K@1.0.0 DC-PS@1.0.0 L2@1.0.0 L3@1.0.0 L6@1.0.0 P-RES@1.0.0 (+ AM-0001, AM-0002, AM-0006, AM-0008; AM-0010)
refs: BRIEF PS-MAIN-T-0008 · PS-MAIN-A-0006 r2 · AUDIT PS-MAIN-T-0003 r2 A2 (FND-1–4) · AUDIT PS-MAIN-T-0008 r1 A1 (FND-1–8) · DR-0019 · DR-0022 · DR-0027 · DR-0029 · DR-0034 · DR-0036 · DR-0038 · DR-0040 · DR-0042
```

**Change-set rule:** This is one complete change set against A-0006 r2, and it supersedes A-0008 r1. Each section heading says **REPLACES** (the named r2 rows, cells or text are void and replaced by what follows) or **ADDS** (appended to r2, with r2's text in that section standing). r2 rows, cells and sections not named here stand unchanged. Restated rows carry "(T-0008)". New IDs continue r2's series: UAD-10+, URF-5+, UX-12+, UG-17+, implications 7+, OQ11+.

**question:** (1) Official Adobe evidence that affirmatively establishes or excludes registration or payout for a Ukraine-resident Adobe Stock contributor, under r2's standard: (a) an affirmative statement or record, or (b) an exhaustive restriction list. (2) The current 123RF contributor agreement and tax-treaty pages, or a documented failure to obtain them. (3) Gemini terms date. (4) Dreamstime qualifier. **decision informed:** agency choice (DR-0019). Options only (P-RES§1.1).

#### answer — REPLACES r2 "answer" (items 1–5)
confidence: medium overall (Adobe verdict: medium, because several negatives rest on summary reads and the sign-up list is unchecked; 123RF split: medium–high; corrections: high)
1. Eligibility, judged on evidence about registration or service only: **Adobe Stock UNCLEAR** (was YES (derived)). No Adobe statement or record of registering or paying Ukraine *residents* was found. Adobe's 2022 blog features "Ukrainian artists" on the Stock homepage but states neither residence nor payment (UAD-15, interpretation flagged). No exhaustive restriction list was found either: the region page covers only Russia and Belarus, the General Terms allow blocking "in certain countries" without naming them, and provider availability "varies by region". Nothing found excludes Ukraine, so the verdict is not NO. Dreamstime YES: it paid Ukrainian contributors in 2022–23 (aging). 123RF and Vecteezy UNCLEAR.
2. Payout methods and minimums: Adobe PayPal, Payoneer or Skrill, min $25. Dreamstime check, PayPal, Payoneer or Skrill, min $100. 123RF PayPal, Payoneer or Skrill (its contributor page adds Alipay for China only), min PayPal $50 (current contributor-page example plus 2014 blog). Skrill $100 and Payoneer $50 rest on the 2014 blog and the unreproduced r1 agreement read. Vecteezy PayPal or Payoneer, min $25, settable up to $2,000. 123RF's fee clause is agreement-only. 123RF payout dates conflict: by the 17th, or the 15th or later (UX-12).
3. Payout providers: unchanged from r2. Payoneer's 2025 guide describes withdrawals to Ukrainian banks; its region-exclusion pages date from about 2022. PayPal's pages conflict on commercial receipt. Skrill UNCLEAR.
4. Tax: all four use US withholding, 30% by default. Adobe and Vecteezy list Ukraine at 10%, article 12(2). A rights holder needs no TIN at Adobe or Vecteezy. Dreamstime's undated tax FAQ (read raw; A2 confirmed) asks for a US TIN. 123RF's tax document, 30% default and rate link come only from the unread agreement, and the rate page is behind sign-in. The IRS accepts an SSN/ITIN or a foreign TIN.
5. APIs: unchanged from r2, except that the Gemini terms are effective 2026-03-23 (both hosts, DR-0038).

#### method — ADDS (r2's method stands for r2 rows)
Built-in browser in a tab of its own; other jobs' tabs were left untouched. Access times are UTC; "≈" means the time is bracketed by neighbouring timestamped reads. Read column: **B** = raw browser read of page text; **Bm** = page markup read by a read-only script; **N** = document body from the browser's network log; **Σ** = **read via summary** (AM-0002, AM-0010: never the sole basis for VERIFIED; the cross-check must read the original). Quotes are short operative fragments; everything else is paraphrase. Conf.: H explicit primary; M partial, undated, regional copy or derived; L stale, secondary or interpretation.

**Browser actions under DR-0042 (disclosed).** Every page was opened by URL (preview_start/navigate). No text was typed, no form was touched, nothing was submitted, and no sign-in wall was passed. Read-only page scripts (javascript_tool) were used to:
- (i) capture the final URL, title, canonical and a timestamp after redirects. The canonical and timestamp are not available otherwise; the URL and title also appear in the tab context.
- (ii) read collapsed FAQ and terms text (123RF FAQ, Adobe payment-providers FAQ, 123RF Terms of Use body). The text is in the page but outside get_page_text's visible text.
- (iii) read meta dates (123RF blog) and the help-index link list, including the "Україна" region entry.
- (iv) read helpx body text while get_page_text answered "still loading".
- (v) locate keywords and link targets in long pages. This was a convenience; open-and-read with manual scanning would have sufficed.

Other actions:
- One network-log read of the Adobe sign-up page gave a truncated document body; its uk-UA hreflang line is the basis of UAD-17 (**correction SC-1**: r1 wrongly said it was not used).
- One inferred same-domain URL was opened by navigation (https://www.123rf.com/contributor/agreement/; DR-0042-compliant).
- One click sequence failed before acting (pane hidden), so nothing was clicked.
- **One r1 script went beyond DR-0042's later limit.** It tried to fetch several other same-site paths, was refused by the session's permission layer, obtained nothing, and was not retried.
- r2 work (2026-11-15) used open-and-read only. www.adobe.com/legal/terms.html failed with ERR_CONNECTION_TIMED_OUT (≈08:00Z), and the blog.adobe.com post was still loading at 50 s (≈08:02Z). Neither was retried by script.

**Page access — ADDS** (raw browser, 2026-11-14 unless stated)

| Requested | Final URL · title | Result | Accessed (UTC) |
|---|---|---|---|
| https://www.123rf.com/submit/agreement.php | https://www.123rf.com/ · "Stock Photos, Vectors and Royalty Free Images from 123RF" · canonical https://www.123rf.com/ | Homepage; no agreement | 19:21:38 |
| https://www.123rf.com/tax/taxtreaty.php | https://www.123rf.com/login/?redirect=%2Ftax%2Ftaxtreaty.php · "Sign In to your 123RF account - 123RF" | Sign-in wall; not signed in | 19:22:52 |
| https://www.123rf.com/submit/photographersfaq.php | same · FAQ | Read; its "Photographer Submission Terms & Conditions" link = https://www.123rf.com/submit/agreement.php | ≈19:22 |
| https://www.123rf.com/contributors/ | same · contributor landing page | Read | ≈19:22 |
| https://www.123rf.com/sellimages/ | same · "Sign up as a 123RF Content Contributor" | Step 1 of 3 sign-up form; no agreement link; not continued | ≈19:23 |
| https://www.123rf.com/terms/ | same · "Terms Of Use - 123RF" | Read (body collapsed; script read) | ≈19:24 |
| https://www.blog.123rf.com/get-started-as-a-123rf-contributor | same | Read; links to agreement.php and agreement_audio.php | ≈19:24 |
| https://blog.123rf.com/sign-up-contributor | https://www.blog.123rf.com/heres-how-to-sign-up-as-a-contributor-on-123rf | Read; no agreement link | ≈19:25 |
| https://www.123rf.com/submit/agreement_audio.php (blog link) | https://www.123rf.com/contrib/agreement-audio/ · "123RF.COM Audio Contributor Agreement" · canonical https://www.123rf.com/contributor/agreement-audio/ | Read (audio contributors only) | 19:25:34 |
| https://www.123rf.com/contributor/agreement/ (inferred from the audio canonical) | https://www.123rf.com/ | Homepage | 19:26:07 |
| https://www.123rf.com/contributor/agreement-audio/ (the audio canonical itself) | https://www.123rf.com/ | Homepage | ≈19:26 |
| helpx.adobe.com: sign-up · payment providers FAQ · region page · verify email/phone · account management · account guidelines · payment requirements · contributor overview | same URLs | Read (first stalled on a www.adobe.com script; loaded after site approval) | 19:32:06 · 19:32:15 · 19:32:44 · 19:41:39 · 19:42:44 · 19:42:54 · 19:44:08 · 19:44:20 |
| https://ai.google.dev/gemini-api/terms | https://aistudio.google.com/docs/terms · "Gemini API Additional Terms of Service - Gemini API \| Google AI Studio" | Cross-host redirect; target read | 19:50:46 |
| https://www.dreamstime.com/faqs-detail-6 | same · "Tax center & withholding taxes - Frequently Asked Questions - Dreamstime" | Read; full FAQ text | 19:53:45 |
| blog.adobe.com, community.adobe.com, www.adobe.com | — | Hung in "loading" (50 s), 2026-11-14 ≈19:27–19:40; on 2026-11-15, www.adobe.com ERR_CONNECTION_TIMED_OUT and blog.adobe.com still loading → Σ | as stated |

**r2 "Page access (FND-4)", the "Two pages not reproduced" list — REPLACES:** Two pages were not reproduced in r2. (1) https://www.dreamstime.com/faqs-detail-6 has since been reproduced: the A2 read the original page and T-0008 read it raw (UDT-3 (T-0008)). (2) https://www.123rf.com/submit/agreement.php is still not reproduced: a real browser lands on the homepage (URF-1 (T-0008)).

### findings

*A. Adobe Stock — UAD-4 REPLACES r2 UAD-4; UAD-10 to UAD-21 ADD*

| ID | Claim | Source URL | Published/upd | Accessed | Read | Conf. |
|---|---|---|---|---|---|---|
| UAD-4 (T-0008) | The page title is "Adobe Stock payment options in Russia and Belarus". The intro limits it to providers operating in Russia and Belarus "due to sanctions and banking restrictions". The tables cover only Russia (PayPal and Payoneer not available; Skrill: existing accounts only) and Belarus (PayPal varies; Payoneer not available; Skrill available). The page says Adobe pays "all eligible contributors" but does not define eligible, and never says other countries are unrestricted. Ukraine is not mentioned. **Not an exhaustive list (b).** A2 FND-1 confirmed; A1 confirmed. | https://helpx.adobe.com/stock/contributor/payments-earnings/payment-taxes/region-specific-payment-information.html | 2026-09-14 | 19:32Z | B | H |
| UAD-10 | Sign-up help: Adobe Stock "welcomes creators from around the world". Conditions: at least 18, an active email address and phone number, and an active payout method. One account per contributor. A residential address is needed for tax information. No country list; Ukraine not named. Neither (a) nor (b). | https://helpx.adobe.com/stock/contributor/get-started/manage-your-account/sign-up-as-a-stock-contributor.html | 2026-06-11 | 19:32Z | B | H |
| UAD-11 | Payment requirements: provider "availability varies by region". PayPal is available globally (premium account in Japan). Payoneer is for contributors outside the US (required provider in Indonesia, South Africa, South Korea and Turkey). Skrill is available in most countries (no new accounts in Russia). This is provider availability, not Adobe registration; no exhaustive list. | https://helpx.adobe.com/stock/contributor/payments-earnings/payment-taxes/payment-requirements.html | 2026-06-11 | 19:44Z | B | H |
| UAD-12 | Contributor Agreement: incorporated by reference into the Adobe General Terms (www.adobe.com/go/terms). Residents outside the US contract with Adobe Canada Services Corporation (§9.1); Germany residents have separate terms. No export, sanctions or country-eligibility clause. A1 confirmed (Σ). | https://wwwimages2.adobe.com/content/dam/cc/en/legal/servicetou/Adobe-Stock-Contributor-Agreement-en_US-20240618.pdf | eff. 2024-06-18 | ≈19:37Z | Σ | M |
| UAD-13 | Adobe General Terms (published and effective 2025-10-03). §12 (trade sanctions and export) requires compliance with US and other laws and a warranty that the user is not barred, with no country list. §16.2 says access to certain Services "may be blocked in certain countries", unnamed, and bars users in China from online services. Open-ended, so **not (b)**. Producer read the MENA-English copy; the A1 read the global page with the same dates and content (both Σ). **Cross-check against the global URL** (FND-7). | https://www.adobe.com/legal/terms.html (global; A1 Σ) ; https://adobe.com/mena_en/legal/terms-2.html (producer Σ) | eff. 2025-10-03 | ≈19:38Z (producer) | Σ | M |
| UAD-14 | Adobe Trade Compliance page: no restricted-country or region list. Stock is classified EAR99. A1 confirmed (Σ). | https://www.adobe.com/legal/compliance/export.html | n/s | ≈19:38Z | Σ | M |
| UAD-15 (revised) | Adobe blog. Operative sentence (opening, verbatim): "We are also featuring artwork from Ukrainian artists on our Adobe Stock homepage". The rest, as quoted by the A1, adds that this is to raise visibility for "their collections" and support their work. Separately, the Adobe Creative Residency Community Fund shifted to "providing monetary support to creators" directly affected by the conflict, with "Select creators will receive US$10,000". Other items: a 90-day billing waiver for Creative Cloud/Document Cloud customers in Ukraine and a halt of new sales in Russia. No statement of residence in Ukraine, and no statement of Stock royalty payment. **Flag: raw confirmation needed** (raw read failed twice, UG-18). | https://blog.adobe.com/en/publish/2022/04/08/adobes-continuing-efforts-to-support-ukraine | 2022-04-08 | 2026-11-14 ≈19:36Z; 2026-11-15 ≈08:03Z | Σ | L (aging; interpretation, see Derived) |
| UAD-16 | Adobe Stock "Contributor Spotlight" posts. 2017: the contributor is Ukraine-born and lives in Houston, Texas. 2019: the contributor began his career in Ukraine; current residence not stated. Not (a). A1 confirmed (Σ). | https://blog.adobe.com/en/publish/2017/01/09/contributor-spotlight-natalia-hubbert ; https://blog.adobe.com/en/publish/2019/01/08/contributor-spotlight-aleksey-teksomolika | 2017-01-09 ; 2019-01-08 | ≈19:36Z | Σ | L |
| UAD-17 | Adobe localises contributor help for Ukraine. The sign-up page's document head declares a uk-UA alternate (helpx.adobe.com/ua/stock/contributor/get-started/manage-your-account/sign-up-as-a-stock-contributor.html), seen in the network-log document body. The help index's region selector lists "Україна" (link list via script; the A1 saw it as visible text). Localisation only; not counted. | https://helpx.adobe.com/stock/contributor/get-started/manage-your-account/sign-up-as-a-stock-contributor.html ; https://helpx.adobe.com/stock/contributor.html | 2026-06-11 | 19:32Z | N / Bm | M (fact) · not evidence |
| UAD-18 (revised) | Community threads from non-staff users; no Adobe staff reply and no official list. **Bangladesh** (2025-11-05): the poster says Bangladesh is missing from the contributor sign-up country list. The Community Expert answer (marked correct) attributes this to a technical failure of mandatory phone verification and to unnamed "regional service limitations and updated account vetting policies". **Georgia** (2026-09-23): the poster gets "New account creation is not available at this time". A Community Expert suggests the Adobe ID's region may default to a sanctions-blocked (Russia) setting and advises changing it to Georgia. A later participant (2026-10-08) says Georgia is missing from the region list and that adding a +995 number fails. Competing explanations: a country-list exclusion, a phone-verification fault, or a mis-set region. Ukraine not mentioned. User reports only; not (a) or (b); not used for the verdict. | https://community.adobe.com/questions-38/please-add-bangladesh-to-adobe-stock-contributor-country-list-317448 ; https://community.adobe.com/questions-38/cannot-create-adobe-stock-contributor-account-from-georgia-1643423 | 2025-11-05 ; 2026-09-23/10-08 | ≈19:39Z | Σ | L (secondary) |
| UAD-19 | Community thread: a Community Expert believes Adobe has always offered Stock to Ukraine, and the poster says Stock "was and is available for Ukraine". No staff reply; some replies collapsed. Not (a). A1 confirmed (Σ). | https://community.adobe.com/questions-38/help-ukrainian-photographers-work-with-stock-323174 | 2022-04-26 | ≈19:40Z | Σ | L (secondary) |
| UAD-20 (new) | Community thread: a user (no badge) says "I am a contributor from Ukraine" and requested a PayPal payout. The dashboard shows "Payment done", but the funds had not arrived. The only reply (Community Expert, not staff) explains that "Payment done" means Adobe released the funds and that failed payouts are re-credited. No outcome posted. "From Ukraine" does not establish residence; user report, not (a). | https://community.adobe.com/t5/stock-contributors-discussions/payout-status-quot-done-quot-but-not-received-paypal-ukraine/td-p/15645070 | 2025-12-27 | 2026-11-15 ≈08:01Z | Σ | L (secondary) |
| UAD-21 (new) | Community thread: a Participant, "a citizen of Ukraine" writing during the war, reports an account "validation status issue" and calls Adobe Stock practically their only income. Two Community Experts (not staff) refer the user to Contributor Support. No outcome. User report, not (a). | https://community.adobe.com/questions-38/please-help-me-regain-access-to-my-adobestock-account-i-am-a-citizen-of-ukraine-323976 | 2022-09-15 | 2026-11-15 ≈08:01Z | Σ | L (secondary) |

Also checked, with no country, region or residence wording beyond UAD-1 (all B, 2026-11-14): verify email and phone (upd 2026-09-28), account management (2026-06-11), payment providers FAQ (2026-06-11), contributor overview (2026-06-11; "worldwide"/"global" marketing only). UAD-1 was re-read raw at 19:42Z and is unchanged (A2 and A1 confirmed).

**Derived — ADDS (Adobe verdict under r2's standard):**
- (a) None found. UAD-15 is the closest candidate: Adobe featured "Ukrainian artists" and, per the A1's quote, "their collections" on the Stock homepage. *Interpretation (flagged):* "Ukrainian artists" states nationality or identity, not residence, and the post states no Stock payment; in April 2022 many Ukrainian creators were displaced abroad. So this is not read as (a). The verdict depends on that reading. A decision-maker who reads "Ukrainian artists" as Ukraine residents would treat UAD-15 as aging (a) evidence from 2022. UAD-16 and UAD-17 do not qualify, and UAD-19 to UAD-21 are non-staff user reports.
- (b) None found. UAD-4 is scoped to RU/BY, and UAD-11 and UAD-13 state open-ended regional limits.
- Not NO: nothing found excludes Ukraine.
- Result: **UNCLEAR**, confidence medium. UAD-12 to UAD-16 are Σ, and the sign-up list is unchecked (UG-12).

*B. Dreamstime — UDT-3 REPLACES r2 UDT-3*

| ID | Claim | Source URL | Published/upd | Accessed | Read | Conf. |
|---|---|---|---|---|---|---|
| UDT-3 (T-0008) | Withholding applies to each sale to US buyers. Non-treaty residents pay 30% and need no ITIN, but still file a W-8BEN. Treaty claimants "MUST complete Part II" and give a US TIN on "Line 6 of Part I" (2006-form line numbering, UTX-5). Applied since 2010-09-15. Read raw in the browser; the A2 and A1 also read the original. **No publication or update date shown: undated, aging.** | https://www.dreamstime.com/faqs-detail-6 | n/s | 19:53Z | B | M (undated) |

*C. 123RF — URF-1 REPLACES r2 URF-1; URF-5 to URF-11 ADD*

| ID | Claim | Source URL | Published/upd | Accessed | Read | Conf. |
|---|---|---|---|---|---|---|
| URF-1 (T-0008) | **The image Contributor Agreement was not obtained.** In a real browser the URL lands on the homepage (see Page access). The FAQ's and the blog's agreement links both point to this URL, and the inferred new-scheme path also lands on the homepage. What r1 recorded, kept verbatim from A-0006 r2 and **agreement-only, single unreproduced read, UNVERIFIED**: agreement with "123RF Limited" (footer: Inmagine Lab Pte Ltd); no version or date. Eligibility: 18+ (cl. 9.1); at least one government ID (cl. 3.1); review only after ID (cl. 3.3(d)); no country or sanctions clause. Payout: automatic once the threshold is met and the withholding tax document is filed (cl. 5.2); minimums PayPal $50, Skrill $100, Payoneer $50 (cl. 6.1–6.3); possible processing fee equal to "Additional Transaction Fees" (cl. 7.2); forfeiture clause (cl. 7.3, trigger not read). Withholding: without the document, 30% on the taxable part; "relevant country(ies)" (cl. 5.2); rates per https://www.123rf.com/tax/taxtreaty.php (cl. 5.3). Law: Hong Kong (cl. 15). | https://www.123rf.com/submit/agreement.php → https://www.123rf.com/ | n/s | 19:21Z | B (access) | L (content) |
| URF-5 | The tax-treaty page is login-gated: it redirects to the 123RF sign-in page. Not signed in (brief; DR-0042). | https://www.123rf.com/tax/taxtreaty.php → https://www.123rf.com/login/?redirect=%2Ftax%2Ftaxtreaty.php | n/s | 19:22Z | B | H (access) |
| URF-6 | Contributor page: payouts go to the chosen method, one of PayPal, Skrill, Payoneer or Alipay (China only). The contributor must be registered with that provider. A1 confirmed (Σ). | https://www.123rf.com/contributors/ | n/s | ≈19:22Z | B | M |
| URF-7 | Same page: payments are automatic "on the 15th of every month or later", depending on when the minimum threshold is reached. Example: US$50 reached by the end of February with PayPal is paid by the third week of March. Commission 30–60%. A1 confirmed (Σ). | https://www.123rf.com/contributors/ | n/s | ≈19:22Z | B | M |
| URF-8 | Blog "Get Started" (markup: published 2020-06-22, modified 2022-12-07). Contributors must be over 18 to contract with "123RF Limited". A government ID verifies age and is used for payment (passport, national ID, driving licence or company incorporation documents). Contributors must agree to the 123RF Contributor Agreement (link = agreement.php) and, for audio, the Audio Contributor Agreement. About 10 items go to initial review. Confirms URF-3 raw; A1 confirmed (Σ). | https://www.blog.123rf.com/get-started-as-a-123rf-contributor | 2020-06-22, upd 2022-12-07 | ≈19:24Z | B | M |
| URF-9a | *Adjacent document, audio contributors only. Per DR-0040 it is not corroboration and is not used in any image-agreement row, register cell or comparison cell:* the Audio Contributor Agreement, party "123RF LIMITED", no version or date shown. Eligibility: the contributor warrants 18+ and legal capacity, and must submit at least one government ID at account creation (passport, ID card, driver's licence or certificate of incorporation). 123RF may refuse uploads, payment processing or review until a valid ID is provided. | https://www.123rf.com/contrib/agreement-audio/ (via https://www.123rf.com/submit/agreement_audio.php) | n/s | 19:25Z | B | M (adjacent) |
| URF-9b | Same, payout: paid only when the Minimum Payout Threshold is met and the withholding tax document is completed on the platform. Amounts below the threshold carry forward. Payment is automatic, with none until a method is selected. Minimums: PayPal US$50, Skrill US$100, Payoneer US$50. Payments on or after the 15th. The balance is forfeited if the account is cancelled before the threshold. | same | n/s | 19:25Z | B | M (adjacent) |
| URF-9c | Same, fee: if a change of payment preference or address causes extra processing or bank charges through no fault of 123RF, 123RF may net an equal processing fee ("Additional Transaction Fees"). | same | n/s | 19:25Z | B | M (adjacent) |
| URF-9d | Same, tax: without the completed withholding tax document, commission that is subject to tax is withheld at 30%, with the amount based on the structure at taxtreaty.php. The contributor is responsible for tax declarations in the country of residence. | same | n/s | 19:25Z | B | M (adjacent) |
| URF-9e | Same, law and country: Hong Kong law, with arbitration in Hong Kong. No country-eligibility, sanctions, embargo or export clause found (text searched for country, sanction, embargo, export, Russia, Ukraine, Belarus). | same | n/s | 19:25Z | B | M (adjacent) |
| URF-10 | 123RF Terms of Use (site and buyer terms, "Last Updated: 23 October 2026"). Site owned and operated by Inmagine Lab Pte. Ltd. No sanctions, embargo or export clause. Not the contributor agreement. The body is collapsed, so it was read by script (DR-0042). The A1 saw only the table of contents and footer (FND-8). | https://www.123rf.com/terms/ | 2026-10-23 | ≈19:24Z | B (script) | M |
| URF-11 | FAQ, raw. To register, tick the contributor box, then agree to the "123RF.com Photo Contributor Agreement" on the upload page. A contributor is official once a valid ID is uploaded and the initial 10 images pass. Payment needs no request: 123RF pays "If you are eligible" (eligibility undefined) via the selected method, by the 17th. Methods are PayPal, Payoneer and Moneybookers/Skrill. No country wording. A1 confirmed (Σ). | https://www.123rf.com/submit/photographersfaq.php | n/s | ≈19:22Z | B (script for collapsed answers) | M |

*F. US tax — interpretation bullet 3 REPLACES r2 section F "Interpretation" bullet 3*
- The IRS accepts either a US TIN (line 5) or a foreign TIN (line 6) for certain treaty claims. Adobe (any contributor) and Vecteezy (rights holders) say no TIN is needed. Dreamstime's undated tax FAQ (read raw in T-0008; A2-confirmed) asks for a US TIN, and its "Line 6 = US TIN" matches the 2006 form layout (UTX-5).

*G. Generation APIs — UGG-2 REPLACES r2 UGG-2*

| ID | Claim | Source URL | Published/upd | Accessed | Read | Conf. |
|---|---|---|---|---|---|---|
| UGG-2 (T-0008) | Gemini API Additional Terms: "Effective March 23, 2026". Use requires age 18+, is for professional or business use rather than consumer use, and is allowed only within an available region. Paid services are billed via Cloud Billing. **Hosts (DR-0036, DR-0038):** in the browser, ai.google.dev/gemini-api/terms redirected to aistudio.google.com/docs/terms, which was read raw (2026-11-14 19:50Z). The summary fetch of ai.google.dev (2026-11-15 ≈07:48Z) returned canonical ai.google.dev/gemini-api/terms with the same date and the same four sentences; the A1 confirmed ai.google.dev (Σ). No difference, so no contradiction. The aistudio host and the redirect are not A1-reproduced (FND-8). | https://aistudio.google.com/docs/terms (old host https://ai.google.dev/gemini-api/terms redirects) | eff. 2026-03-23 | 2026-11-14 19:50Z | B (+Σ old host) | H |

### Neutral comparison: agencies — rows below REPLACE the r2 rows of the same name (each complete; eligibility standard unchanged)

| | 123RF | Adobe Stock | Dreamstime | Vecteezy |
|---|---|---|---|---|
| **Registration / verification for Ukraine** | **UNCLEAR**: no (a), no (b) (URF-1–3, URF-11) | **UNCLEAR**: no (a), no (b). Region page covers RU/BY only, not exhaustive (UAD-4); sign-up conditions have no country list (UAD-10); General Terms allow unnamed country blocks (UAD-13); closest candidate for (a) does not state residence (UAD-15, interpretation) | **YES**: (a) paid Ukrainian contributors 2022–23 (UDT-4); aging | **UNCLEAR**: no (a), no (b) (UVZ-2, -10; UG-3) |
| **Identity verification** | Government ID; approved after valid ID plus the initial 10 images (URF-2, URF-11; URF-3, URF-8). "Review only after ID" (cl. 3.3(d)) is agreement-only (URF-1, r1 single read) | Name/country match legal documents; email + phone for payout (UAD-1, -3) | Full profile; no ID process published (UDT-1) | ID verification for payouts (UVZ-2, -3) |
| **Payout methods** | PayPal, Payoneer, Skrill (URF-2, URF-11); contributor page adds Alipay for China only (URF-6; UX-13) | PayPal, Payoneer, Skrill (UAD-2) | Check, PayPal, Payoneer, Skrill (UDT-1) | PayPal, Payoneer (UVZ-1–3) |
| **Minimum payout** | PayPal $50 (URF-7 current example; URF-4 2014). Skrill $100 / Payoneer $50: URF-4 (2014, stale) and the unreproduced r1 agreement read (URF-1) | $25 (UAD-2, -3) | $100 (UDT-1) | $25 after tax; settable $25–$2,000 (UVZ-4, -5) |
| **Payout trigger / timing** | Automatic. "By the 17th" (URF-2, URF-11) vs "15th … or later", by the 3rd week of the following month (URF-7): UX-12 | On request; 45 days after first sale; 7–10 business days (UAD-2, -3) | On request; days to 1 week (UDT-1) | Automatic, monthly (UVZ-4–6) |
| **Payout fees (agency)** | Possible processing fee equal to "Additional Transaction Fees" (cl. 7.2), amount not stated: agreement-only (URF-1, r1 single read) | Not published | Not published | Not published |
| **Tax form** | "Withholding tax document", unnamed (cl. 5.2): agreement-only (URF-1, r1 single read) | W-8BEN in Tax Center (UAD-5, -6) | W-8BEN online (UDT-3; undated) | W-8BEN in content manager (UVZ-7) |
| **Ukraine rate / treaty field** | Rate page behind sign-in (URF-5; UG-2) | 10% / 10%, art. 12(2); rate field (UAD-6, -7) | Part II required (UDT-3; undated) | 10% / 10%, art. 12(2); Part II (UVZ-7, -9) |
| **TIN for treaty claim** | Not stated | Not required (UAD-5) | US TIN (ITIN) required (UDT-3; undated, 2006-form line numbering) | Not required for a rights holder; US TIN only for non-rights-holders (UVZ-7) |
| **Withholding default / scope** | 30% on the taxable part without the document; "relevant country(ies)" (cl. 5.2): agreement-only (URF-1, r1 single read) | 30% maximum; US sales (UAD-2, -5) | 30%; US buyers only (UDT-3; undated) | 30%; US downloads (UVZ-7, -8) |
| **Sanctions / region notes** | None in the Terms of Use (URF-10). Image agreement unreadable; the r1 read recorded no country or sanctions clause (URF-1, agreement-only) | Payout limits RU/BY (UAD-4); General Terms: unnamed country blocks, China online services barred (UAD-13); 2012 embargo list stale (UAD-9) | None found (UG-1) | None in site terms (UVZ-10) |

### contradictions — UX-1, UX-2, UX-7 REPLACE r2's; UX-12, UX-13 ADD
- **UX-1 (T-0008):** For a rights holder, Adobe (no US or foreign TIN, UAD-5) and Vecteezy (no ITIN, UVZ-7) agree. Dreamstime requires a US TIN/ITIN for any treaty claim (UDT-3; undated). The IRS requires an SSN/ITIN on line 5 or a foreign TIN on line 6 for certain treaty claims (UTX-4), which is in tension with Adobe's "no TIN" (Adobe cites a special IRS agreement).
- **UX-2 (T-0008):** Withholding scope: Dreamstime US buyers only (undated), Vecteezy US downloads, Adobe US sales. 123RF's scope is recorded only from the unread image agreement: "relevant country(ies)" (cl. 5.2), with no US-only limit (URF-1, agreement-only).
- **UX-7 (T-0008):** 123RF contracting party: "123RF Limited" (blog URF-8, read raw; r1 agreement read URF-1) vs Inmagine Lab Pte. Ltd. (site owner per Terms of Use URF-10; all page footers).
- **UX-12 (new):** 123RF payout timing: "by the 17th" (FAQ, URF-11) vs "on the 15th of every month or later", by the 3rd week of the following month (contributor page, URF-7). The 2014 blog said around the 13th–17th (URF-4).
- **UX-13 (new):** 123RF payout methods: the FAQ names PayPal, Payoneer and Moneybookers/Skrill (URF-11); the contributor page adds Alipay for China only (URF-6).
- *DR-0038 check:* Gemini terms appear on two hosts with the same date and wording, so there is no contradiction (UGG-2). No other in-scope provider serves one page on two documentation hosts. 123RF's audio agreement is served at /contrib/agreement-audio/ while its declared canonical /contributor/agreement-audio/ redirects home; this path inconsistency is recorded in Page access.

### gaps — UG-2, UG-4, UG-12, UG-13, UG-14 REPLACE r2's; UG-17 to UG-20 ADD
- **UG-2 (T-0008) 123RF:** The tax-treaty page is behind sign-in (URF-5); not read (no sign-in, DR-0042).
- **UG-4 (T-0008) Adobe:** The global General Terms page was not read raw. On 2026-11-14 the pane hung, and on 2026-11-15 it failed with ERR_CONNECTION_TIMED_OUT; the producer's fetch tool refused the URL as not allowlisted. The producer read the MENA copy and the A1 the global page, both Σ, with the same dates and content (UAD-13). The cross-check should read https://www.adobe.com/legal/terms.html. The 2012 PDF (UAD-9) is still the only dated embargo list read.
- **UG-12 (T-0008):** Neither Adobe nor 123RF documents its sign-up country list. Inspecting either list means starting account creation, which is outside the brief. Adobe's list is known only from non-staff reports with competing explanations (UAD-18).
- **UG-13 (T-0008):** In this change set, B/Bm/N rows are browser reads and Σ rows are summary reads (AM-0002, AM-0010). r2's rows keep r2's marking.
- **UG-14 (T-0008):** Dreamstime half closed (UDT-3 (T-0008)). The 123RF half stays open: the agreement URL lands on the homepage in a real browser (URF-1 (T-0008)).
- **UG-17 (new) Adobe:** No official list of supported contributor countries and no Adobe statement on Ukraine-resident contributors found. Checked (B): sign-up, verify email/phone, account management, account and submission guidelines, contributor overview, payment requirements, payment providers FAQ, region page, help index. Checked (Σ): Contributor Agreement 2024-06-18, General Terms (MENA copy; global per A1), Trade Compliance page, Adobe blog 2022-04-08, two Contributor Spotlights, five community threads. Web searches for an Adobe Stock contributor country list returned only community threads.
- **UG-18 (new):** blog.adobe.com, community.adobe.com and www.adobe.com did not load in the browser pane (2026-11-14 timeouts; 2026-11-15: www.adobe.com connection timed out, blog.adobe.com still loading). These were read via summary.
- **UG-19 (new) 123RF:** No current public copy of the image Contributor Agreement was found by navigation (FAQ, contributor page, sign-up page step 1, two blog posts, one inferred same-domain path) or by web search.
- **UG-20 (new):** The A1 had no browser, so the rows in the cross-check list below are not A1-reproduced.

### implications — 1 (T-0008) and 3 (T-0008) REPLACE r2 implications 1 and 3; 7–10 ADD (r2 2, 4, 5, 6 stand)
1. (T-0008) **Agency choice (S):** Payout floors are $25 (Adobe, Vecteezy), $50 (123RF PayPal; Skrill $100 and Payoneer $50 rest on the 2014 blog plus the unreproduced agreement read) and $100 (Dreamstime). Eligibility: only Dreamstime has (a) evidence; Adobe, 123RF and Vecteezy are UNCLEAR. Any subset is open; each needs VERIFIED facts (DC-PS§3.3).
3. (T-0008) **Tax step (S; adviser):** At Adobe, and at Vecteezy as rights holder, no TIN is needed for the 10% rate. Dreamstime asks for a US TIN for the treaty rate (UDT-3, undated). 123RF's tax structure needs confirmation (UG-2, URF-5). The adviser should settle line 5/6 and line 10 (UTX-4).
7. **Adobe follow-up (S):** Options: A) proceed with Adobe flagged UNCLEAR. B) Obtain a written Adobe statement through the Contributor Relations contact page; this is an external message, so Operator/Principal handling applies (L5). C) The Principal checks the sign-up region list with his own Adobe ID; the System may not create accounts. Separately, the decision-maker may weigh UAD-15 under the interpretation stated in "Derived".
8. **123RF agreement-only facts (S):** Per DR-0040, ELIG #3 and #5, PAYOUT #4 and TAX #1–#2 stay agreement-only and UNVERIFIED unless the image agreement itself is read. Options: A) keep them UNVERIFIED. B) The Principal, if he registers, reads the agreement and the rate page while signed in and supplies the text for a re-read.
9. **Register housekeeping (S):** F-0054 statement #2 restated and #4–#6 added. F-0063 (VERIFIED per FACTS, DR-0034): drop the "single read" note. F-0072: date correction only; per DR-0036 the source cell becomes the aistudio URL with the old host noted.
10. **Watch item (S):** Adobe updated the relied-on pages Jun–Sep 2026; 123RF's Terms show 2026-10-23, but that date rests on URF-10, which the A1 did not reproduce. The 90-day TTLs per DR-0027 apply.

### facts for register — rows below REPLACE the r2 row with the same key and #, or ADD a new # (all others stand)
All rows UNVERIFIED until the cross-check (AM-0006, AM-0010). Basis cells name only the source for the statement's own contract or page (DR-0040). Keys and TTLs per DR-0027. Accessed 2026-11-14 (UTC) unless noted.

| Key | # | Statement | Source (URL read) | Basis | Published | TTL |
|---|---|---|---|---|---|---|
| PS-AGENCY-ELIG-adobestock-UA | 2 (replaces) | Adobe's region-specific payment page covers payment-provider limits in Russia and Belarus only; it does not say other countries are unrestricted | https://helpx.adobe.com/stock/contributor/payments-earnings/payment-taxes/region-specific-payment-information.html | Adobe help (B) | 2026-09-14 | 90 d |
| PS-AGENCY-ELIG-adobestock-UA | 4 (adds) | Sign-up conditions: 18+, active email and phone number, active payout method; no country list | https://helpx.adobe.com/stock/contributor/get-started/manage-your-account/sign-up-as-a-stock-contributor.html | Adobe help (B) | 2026-06-11 | 90 d |
| PS-AGENCY-ELIG-adobestock-UA | 5 (adds) | The Contributor Agreement is incorporated by reference into the Adobe General Terms | https://wwwimages2.adobe.com/content/dam/cc/en/legal/servicetou/Adobe-Stock-Contributor-Agreement-en_US-20240618.pdf | agreement (Σ) | eff. 2024-06-18 | 90 d |
| PS-AGENCY-ELIG-adobestock-UA | 6 (adds) | General Terms §16.2: access to certain Services may be blocked in certain countries, which are not named; §12 has no embargo list | https://www.adobe.com/legal/terms.html (A1 Σ) ; https://adobe.com/mena_en/legal/terms-2.html (producer Σ) | General Terms (Σ); cross-check the global URL | eff. 2025-10-03 | 90 d |
| PS-AGENCY-ELIG-123rf-UA | 1 (replaces) | Contributor must be over 18 | https://www.blog.123rf.com/get-started-as-a-123rf-contributor | blog (B) | upd 2022-12-07 | 90 d |
| PS-AGENCY-ELIG-123rf-UA | 3 (replaces) | Contributor agreement has no country-eligibility or sanctions clause | https://www.123rf.com/submit/agreement.php (redirects to homepage) | **agreement-only**: r1 single read; UNREACHABLE 2026-11-14 | n/s | 90 d |
| PS-AGENCY-ELIG-123rf-UA | 4 (adds) | Approved as a contributor once a valid ID is uploaded and the initial 10 images pass | https://www.123rf.com/submit/photographersfaq.php | FAQ (B) | n/s | 90 d |
| PS-AGENCY-ELIG-123rf-UA | 5 (adds) | Review only after ID is submitted (cl. 3.3(d)) | https://www.123rf.com/submit/agreement.php (redirects to homepage) | **agreement-only**: r1 single read; UNREACHABLE | n/s | 90 d |
| PS-AGENCY-PAYOUT-123rf-UA | 2 (replaces) | PayPal minimum payout US$50 | https://www.123rf.com/contributors/ ; https://www.blog.123rf.com/2-royalties-commissions-and-payment | contributor page example (B) + 2014 blog; r1 agreement read recorded the same (cl. 6.1–6.3, unreproduced) | n/s ; 2014-02-03 | 90 d |
| PS-AGENCY-PAYOUT-123rf-UA | 4 (replaces) | Possible processing fee equal to "Additional Transaction Fees" (cl. 7.2); amount unpublished | https://www.123rf.com/submit/agreement.php (redirects to homepage) | **agreement-only**: r1 single read; UNREACHABLE | n/s | 90 d |
| PS-AGENCY-PAYOUT-123rf-UA | 5 (adds) | Skrill minimum payout US$100 | https://www.blog.123rf.com/2-royalties-commissions-and-payment | 2014 blog (stale); r1 agreement read recorded the same (cl. 6.1–6.3, unreproduced) | 2014-02-03 | 90 d |
| PS-AGENCY-PAYOUT-123rf-UA | 6 (adds) | Payoneer minimum payout US$50 | https://www.blog.123rf.com/2-royalties-commissions-and-payment | 2014 blog (stale); r1 agreement read recorded the same (cl. 6.1–6.3, unreproduced) | 2014-02-03 | 90 d |
| PS-AGENCY-PAYOUT-123rf-UA | 7 (adds) | Alipay offered for China only, in addition to PayPal, Skrill and Payoneer | https://www.123rf.com/contributors/ | contributor page (B) | n/s | 90 d |
| PS-AGENCY-PAYOUT-123rf-UA | 8 (adds) | Payments made automatically on the 15th or later, depending on when the threshold is reached; example paid by the 3rd week of the following month (conflicts with #3, UX-12) | https://www.123rf.com/contributors/ | contributor page (B) | n/s | 90 d |
| PS-AGENCY-TAX-123rf-UA | 1 (replaces) | Withholding tax document must be filed on the platform; otherwise 30% on the taxable part (cl. 5.2) | https://www.123rf.com/submit/agreement.php (redirects to homepage) | **agreement-only**: r1 single read; UNREACHABLE | n/s | 90 d |
| PS-AGENCY-TAX-123rf-UA | 2 (replaces) | Rates follow https://www.123rf.com/tax/taxtreaty.php (cl. 5.3) | https://www.123rf.com/submit/agreement.php (redirects to homepage) | **agreement-only**: r1 single read; UNREACHABLE; the rate page itself is behind sign-in (URF-5) | n/s | 90 d |
| PS-AGENCY-TAX-dreamstime-UA | 1 (replaces) | Withholding only on sales to US buyers; 30% without treaty relief claimed on a W-8BEN (undated page) | https://www.dreamstime.com/faqs-detail-6 | Dreamstime FAQ (B; A2 and A1 read the original) | n/s | 90 d |
| PS-AGENCY-TAX-dreamstime-UA | 2 (replaces) | Treaty rate requires W-8BEN Parts I and II and a US TIN (ITIN) on Line 6 of Part I (2006-form line numbering; undated page) | https://www.dreamstime.com/faqs-detail-6 | Dreamstime FAQ (B; A2 and A1 read the original) | n/s | 90 d |
| PS-TOOL-AVAIL-gemini-UA | 2 (replaces) | Paid services via Cloud Billing; 18+; business use only | https://aistudio.google.com/docs/terms (old host https://ai.google.dev/gemini-api/terms redirects there in the browser; same content via fetch 2026-11-15) | Google terms (B) | eff. 2026-03-23 | 90 d |

### open questions — OQ4, OQ5 REPLACE r2's; OQ11, OQ12 ADD
- **OQ4 (T-0008):** What rate and scope does 123RF apply for Ukraine? The rate page is behind sign-in (URF-5, UG-2).
- **OQ5 (T-0008):** Dreamstime half closed (UDT-3). Still open: what does the current 123RF image Contributor Agreement say (URF-1, UG-19)?
- **OQ11 (new):** Is Ukraine in Adobe's contributor sign-up/region list, and would Adobe confirm that in writing? (UG-12, UG-17, implication 7)
- **OQ12 (new):** Which 123RF payout date applies: by the 17th, or the 15th or later? (UX-12)

### cross-check list (FND-8) — ADDS
Rows the A1 could not reproduce, which the cross-check (P-RES§5, AM-0010) should read from the original page:
- URF-5: taxtreaty.php sign-in redirect.
- URF-9a–e: audio agreement content. Adjacent only, but it supports the "Page access" record.
- URF-10: 123RF Terms body, the 2026-10-23 date, the owner clause and the absence of a sanctions clause.
- UGG-2: aistudio.google.com host and the redirect from ai.google.dev.
- UAD-17: uk-UA hreflang in the sign-up page head.
- UAD-15: operative sentence; raw read failed.
- UAD-13 and ELIG-adobestock #6: global URL https://www.adobe.com/legal/terms.html.
- UAD-12, UAD-14, UAD-16.
- The "also checked" Adobe pages (no country wording).
- All browser access times.

criteria:
1 ✓ Adobe restated **UNCLEAR** under r2's standard, with neither (a) nor (b) found. Operative wording given for UAD-4, UAD-10, UAD-11, UAD-13 and UAD-15 (UAD-15 quoted; Σ, flagged for raw confirmation). The interpretation behind "not (a)" is stated in Derived. Confidence is medium. Pages checked are listed in UG-17. The verdict cell no longer cites secondary items (FND-2, FND-3).
2 ✓ The agreement (→ https://www.123rf.com/) and tax-treaty (→ https://www.123rf.com/login/?redirect=%2Ftax%2Ftaxtreaty.php) failures are documented with final URLs (URF-1, URF-5, Page access). Rows are split by source: FAQ/blog/contributor page (ELIG #1 and #4; PAYOUT #2, #5–#8) vs agreement-only with exactly r2 URF-1's recorded wording (ELIG #3 and #5; PAYOUT #4; TAX #1–#2). Audio content appears only in URF-9a–e (FND-1, FND-5, DR-0040).
3 ✓ Item 3: UGG-2 and gemini #2 effective 2026-03-23 (both hosts; DR-0036, DR-0038). Item 4: "single read"/"not reproduced" removed for Dreamstime in UDT-3, the tax rows, UX-1, UX-2, the comparison cells, the r2 Page access list, the r2 F interpretation bullet 3 and r2 implication 3; the undated warning is kept (FND-4).
4 ✓ Criteria and self-check present (AM-0001). No QBATCH: DR-0040 answered Q-?1, and there are no new questions.
self-check: P-RES§3 ✓ (primary sources first; secondary community rows labelled L, kept out of all verdict cells, competing explanations reported; contradictions UX-12/UX-13 reported unresolved; Σ rows flagged per AM-0002/AM-0010) · L6 ✓ · scope ✓ (no recommendation; confirmed rows, agency choice and Magnific untouched; no sign-in, account creation or form input; browser actions disclosed per DR-0042, including one r1 script beyond its limit)

```
=== END RESEARCH ===
```

No QBATCH.
