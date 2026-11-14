<!-- artifact: PS-MAIN-A-0007 · task: PS-MAIN-T-0007 · revision: r1 · status: SUBMITTED (A1 audit next) · written by the producer (researcher, Claude Opus) 2026-11-14 · change packet against PS-MAIN-A-0003 r2 -->

Below are the RECEIPT, the RESEARCH change packet and a separate QBATCH. In short: all six scope items are FIXED and none is CONTESTED. Every price, licence and date claim was read raw in the built-in browser. The Gemini docs have moved: the cited ai.google.dev URLs now redirect to aistudio.google.com/docs. That move explains why the r2, A1 and A2 reads of the Google pricing page disagree. Quotes are kept to short key phrases with close paraphrase; the full wording is at each URL.

=== RECEIPT PS-MAIN-T-0007 ===
from: RES (Deep Research chat, task PS-MAIN-T-0007)   to: ORCH-PS-MAIN
project: PS-MAIN   risk: R1
stamp: K@1.0.0 DC-PS@1.0.0 L2@1.0.0 L3@1.0.0 L6@1.0.0 P-RES@1.0.0 · ratified amendments: AM-0001, AM-0002, AM-0006, AM-0008 (DR-0020)
refs: BRIEF PS-MAIN-T-0007; PS-MAIN-A-0003 r2; PS-MAIN-T-0004__A2-audit__r2; PS-MAIN-T-0004__A1-audit__r2; F-0038, F-0043, F-0044, F-0050; DR-0008, DR-0017, DR-0024, DR-0026, DR-0032

- **Loaded:** /tmp/pack_T-0007.md (generated 2026-11-14T15:02): K, DC-PS, L2, L3, L6, P-RES, all @1.0.0; AMENDMENTS_PENDING AM-0001..AM-0009, all RATIFIED; profile PS-MAIN; brief T-0007.
- **Inputs read:** A-0003 r2; A2 cross-check r2 (FND-1..FND-5); A1 re-audit r2 (FND-11..FND-17); registers/FACTS.md F-0038..F-0053; DECISIONS DR-0032 (plus DR-0017, DR-0024, DR-0026).
- **Question:** For the five A2 findings and A1 FND-11..FND-14: what do the providers' own pages say now? What are the corrected Google prices and images per USD 100, the Gemini 2.5 Flash Image status, the Gemini key rules, the OpenAI Service Terms date and the Stability licence and indemnity wording?
- **Decision informed:** whether F-0043, F-0044 and F-0050 can go to the OpenAI cross-check (P-RES§5, AM-0006), and then the Principal's API choice (DR-0008). No recommendation.
- **Scope:** Google Gemini API (pricing, models, deprecations, image guide, API keys, Batch API, rate limits), OpenAI Service Terms §1, the OpenAI GPT-Image-2.5 model page and image guide (SVG/GIF only), and the Stability Terms, FAQ and licence page. Basis of the native-resolution figures for all four providers. As of 2026-11-14.
- **Required confidence:** not set by the brief. Derived: good enough for a cross-provider check, because these facts will gate R2 generation runs.
- **Budget / tools:** one session. The built-in browser was reachable; every site needed approval, and web.archive.org needed approval for each load. No summarising tool was used for any claim made in this packet.
- **Questions:** none that block. One non-blocking question is in the QBATCH after the report.

=== END RECEIPT ===

=== RESEARCH PS-MAIN-T-0007 ===
from: RES (Deep Research chat, task PS-MAIN-T-0007, revision r1)   to: ORCH-PS-MAIN
project: PS-MAIN   risk: R1
stamp: K@1.0.0 DC-PS@1.0.0 L2@1.0.0 L3@1.0.0 L6@1.0.0 P-RES@1.0.0 · AM-0001, AM-0002, AM-0006, AM-0008
refs: PS-MAIN-A-0003 r2 (change packet against it); AUDIT PS-MAIN-T-0004 r2 A2 (FND-1..FND-5); AUDIT PS-MAIN-T-0004 r2 A1 (FND-11..FND-14); F-0038 (report only), F-0043, F-0044, F-0050 (corrected); DR-0008, DR-0017, DR-0032

**Question:** Are the A2 and A1 findings on the Google, OpenAI and Stability facts correct? What are the corrected, dated, primary-source facts for the affected keys?
**Decision informed:** whether F-0043, F-0044 and F-0050 can reach VERIFIED after the cross-check, and with them a reliable Google row in the comparison used for DR-0008. No recommendation.

**Answer** · confidence: high (prices, auth, Stability wording, OpenAI date); medium (Gemini 2.5 Flash Image and 3.1 Flash Image status, where Google's own pages disagree)
1. Google prices (standard / batch, USD per image): Nano Banana 2.1: 1K 0.0336 / 0.0168, 2K 0.0504 / 0.0252, 4K 0.113 / 0.0567. 3.1 Flash Lite Image: 1K only, 0.0336 / 0.0168. Images per USD 100: 2.1 2,976 / 1,984 / 884 (batch 5,952 / 3,968 / 1,763); Lite 2,976 (batch 5,952).
2. On the current pricing page, 3.1 Flash Image and 3 Pro Image show a Standard tab only. r2's batch prices for them are no longer displayed. The Batch API page says batch costs 50% of standard, so batch N for those two is derived, and labelled as derived (C-12).
3. The pricing page shows no update date ("n/s"). Imagen is no longer listed. The cited URL redirects to https://aistudio.google.com/docs/pricing. r2's "upd 2026-06-02" is withdrawn.
4. Gemini 2.5 Flash Image is **deprecated, not shut down**. The pricing and deprecations pages give shutdown 2027-03-15, which the deprecations page calls the earliest possible date. The model page still says "Stable" and the guide says "legacy" (C-11). The A1's "October 2, 2026" could not be reproduced.
5. Gemini keys: there are standard keys and authorization keys; auth keys are bound to a service account. New AI Studio keys have been auth keys by default since 2026-05-28. Unrestricted standard keys are rejected; restricted standard keys still work.
6. OpenAI Service Terms now show "Updated: 13 November 2026". §1(a) (six exclusions plus the documented-use condition) reads word for word the same as the archived 2026-10-16 and 2026-11-10 versions. F-0038's wording stands; only its source date changes.
7. Stability: the official FAQ (https://docs.stability.ai/faq) allows commercial use of API outputs if they don't infringe copyright. Terms §11: the user indemnifies the Stability Parties, including for Inputs and Outputs.
8. GPT-Image-2.5 SVG/GIF support is not stated. Native-resolution figures now state their basis (custom-size range vs preset tables) for every provider row.

**Method.** All pages were accessed on 2026-11-14 between 19:08 and 19:35 UTC; approximate times are given per row. Read markers:
- **R** = raw read in the built-in browser: rendered page text or DOM, and for tabbed tables also the page's own same-origin "View page in Markdown" file. The Batch tabs were opened by clicking.
- **A** = raw read of an archived copy of the provider's own page on web.archive.org.
- **U** = unchanged from r2 and not re-read here. These were read via summary in r2 and CONFIRMED by the A2 (AM-0002).
"vis." is the date shown on the page; "n/s" means none shown. No summarising tool was used for any R or A claim.

### Findings: response to the six scope items

| # | Finding | Answer | Evidence (key wording quoted, rest paraphrased) | Source URL | vis. date | Accessed (UTC) | Read |
|---|---|---|---|---|---|---|---|
| 1 | A2 FND-1 (Major): Google pricing | FIXED | The page has sections for Nano Banana 2.1 and 3.1 Flash Lite Image. **2.1:** image output USD 30 per 1M tokens (Standard), 15 (Batch); 1K = 1,120 tokens = 0.0336, 2K = 1,680 = 0.0504, 4K = 3,780 = 0.113. Batch tab: 0.0168 / 0.0252 / 0.0567. **Lite:** USD 30 per 1M; 1K = 1,120 tokens = 0.0336, priced "per 1K resolution image" only. Batch tab: 15 per 1M = 0.0168. **3.1 Flash Image and 3 Pro Image:** Standard tab only; the per-image figures match r2 P3/P4. Imagen is not on the page. Free Tier column "Not available" for all five image models. P5, C-1, G-5, the Google comparison rows and F-0044 are rewritten below. | https://ai.google.dev/gemini-api/docs/pricing → redirects to https://aistudio.google.com/docs/pricing (Markdown: …/docs/pricing.md) | n/s | ≈19:10 | R |
| 2a | A2 FND-4 (Minor): pricing-page date | FIXED | No "updated" text in the rendered page, its Markdown file or its meta tags. Recorded as n/s. The page carries the banner "Welcome to the new home for Gemini API documentation in Google AI Studio". | as #1 | n/s | ≈19:12 | R |
| 2b | A1 FND-11 (Minor): Gemini 2.5 Flash Image status | FIXED; Google's pages contradict each other (C-11) | **Pricing:** warning that the model is "deprecated and will be shut down on March 15, 2027", migrate to 3.1 Flash Lite Image. **Deprecations:** row: released October 2, 2025, shutdown March 15, 2027, replacement gemini-3.1-flash-lite-image. The page notes that listed dates are the earliest possible retirement dates. **Model page:** Versions "Stable: gemini-2.5-flash-image"; latest update October 2025; no deprecation notice. **Models overview:** listed under "Generative media models" with no status label. **Image guide:** "The legacy model of the Nano Banana series", migrate to Nano Banana 2 Lite. **Release notes:** 2025-10-02 GA launch; no deprecation announcement for the stable model. The A1's "October 2, 2026" is not on any current page (October 2, 2025 is the GA date). The A2's "legacy" matches the guide. | https://aistudio.google.com/docs/pricing ; https://aistudio.google.com/docs/deprecations ; https://aistudio.google.com/docs/models/gemini-2.5-flash-image ; https://aistudio.google.com/docs/models ; https://aistudio.google.com/docs/image-generation ; https://aistudio.google.com/docs/changelog | all n/s | ≈19:12–19:18 | R |
| 3 | A2 FND-3 (Minor): Gemini authentication | FIXED | The API is "transitioning from standard API keys to authorization keys". Standard keys tie requests to a Cloud project for billing and quota and don't identify the caller. Authorization keys are "bound directly to a Google Cloud service account", run under that account's identity, are restricted to the Gemini API by default, and get fast leaked-key enforcement. "Starting May 28, 2026" new AI Studio keys are auth keys. "The Gemini API rejects requests from unrestricted standard keys"; standard keys with explicit restrictions keep working. From May 7, 2026, unrestricted keys that have been dormant for an extended period are blocked. Creating a key in the Cloud console requires binding it to a service account. Auth-key requests are not recorded in service-account usage metrics. | https://ai.google.dev/gemini-api/docs/api-key → https://aistudio.google.com/docs/api-key | n/s (r2 had 2026-10-27 on the old host) | ≈19:20 | R |
| 4 | A2 FND-2 (Minor): OpenAI Service Terms date | FIXED; wording unchanged | Current page: "Updated: 13 November 2026" (en-GB locale; /policies/service-terms/ redirects to /en-GB/…). §1(a) has the indemnity for third-party IP claims over use or distribution of Output, the six exclusions (i)–(vi) and the documented-use sentence. The text of §1(a), and of §1(b) Prompt-to-Voice (indemnity excluded), is identical in the archived copy of 2026-10-21 (page shows "Updated: October 16, 2026") and of 2026-11-11 (page shows "Updated: November 10, 2026"). That makes two revisions since r2's read, neither touching §1. | https://openai.com/policies/service-terms/ ; https://web.archive.org/web/20261021154355/https://openai.com/policies/service-terms/ ; https://web.archive.org/web/20261111102539/https://openai.com/policies/service-terms/ | 2026-11-13 (current); 2026-10-16 and 2026-11-10 (archived) | ≈19:21–19:25 | R / A |
| 5 | A2 FND-5 (Note) + A1 FND-12 (Minor): Stability licence | FIXED | **FAQ (HTML page):** Q "Can I use the API outputs for commercial purposes?" A: yes, "as long as the output doesn't violate anyone's copyright", see the Terms. The cited faq.md also returns HTTP 200 text/markdown with the same answer when fetched from the browser. The A2's "unreachable" was probably a rendering issue with the content type (interpretation). **Terms §11:** the user agrees to indemnify, defend and hold the "Stability Parties" harmless for liabilities from (A) use of the Services, (B) breach of the Terms or AUP, (C) products or services made available with the Services, and (D) "Inputs, Outputs, or other data provided or generated by you". Stability may take control of the defence. The Terms never use the words "stock" or "commercial". | https://docs.stability.ai/faq ; https://docs.stability.ai/faq.md ; https://stability.ai/terms-of-service | FAQ n/s; Terms "Effective: September 30, 2026" | ≈19:26–19:28 | R |
| 6a | A1 FND-13 (Minor): GPT-Image-2.5 SVG/GIF | FIXED | The guide says both GPT-Image-2.6 models (Sunburst and Flare) support SVG output and animated GIF output through the Image API. Neither the 2.5 Flare model page nor the guide says 2.5 has or lacks SVG/GIF. Comparison cell now reads "svg/gif not stated for 2.5". | https://developers.openai.com/api/docs/guides/image-generation ; https://developers.openai.com/api/docs/models/gpt-image-2.5-flare | n/s | ≈19:29 | R |
| 6b | A1 FND-14 (Minor): native-resolution basis | FIXED | Basis stated per row (see the replacement native-resolution table). Google figures come from the image guide's preset tables (re-read). OpenAI, BFL and Stability bounds are unchanged from r2 rows S2, S12, S15 (A2 CONFIRMED); only the basis label is new, and BFL's custom minimum is derived. | https://aistudio.google.com/docs/image-generation ; S2, S12, S15 sources | n/s | ≈19:17 | R (Google) / U + derived |

### Replacement text for A-0003 r2 (changed items only; everything not listed is unchanged from r2)

**Answer item 2 (replaces):** Conditions: BFL takes a perpetual, irrevocable, non-exclusive, sublicensable, royalty-free licence to inputs and outputs (reproduce, distribute, modify, adapt, publicly display or perform, train). BFL and Stability forbid removing provenance marks. OpenAI's indemnity has six exclusions, including modified output. Google gives no indemnity and is for business use only. Stability: the user indemnifies Stability, including for Inputs and Outputs (Terms §11), and grants Stability a licence to Content to run the Services (§4(a)).

**Answer item 3 (replaces):** Native size, with basis: OpenAI 2.5/2.6 0.66–8.29 MP, the custom-size range (presets 1.05/1.57; experimental above 3.69). Google, preset tables only (no custom sizes): Nano Banana 2.1 1.05–18.87; 3.1 Flash Image 0.13 or 0.26–18.87 (C-10); 3 Pro Image 1.05–17.20; Flash Lite 1K only; 2.5 Flash Image 1.02–1.05. BFL FLUX 3: 0.59 (smallest preset) to 16.82 (custom cap); custom minimum about 0.07, derived. Stability 0.97–1.5, fixed outputs (sources disagree on Core, C-6).

**Answer item 6 (replaces):** Images per USD 100 (derived, standard): 164 (FLUX 3 Image 4K) to 20,000 (gpt-image-2 low non-square; shutdown 2027-02-10). Excluding deprecated models (gpt-image-2, Gemini 2.5 Flash Image, Gemini 3.1 Flash Image): 164–12,500 (FLUX 3 Klein 768²). Google standard: 416 (3 Pro 4K) to 2,976 (Nano Banana 2.1 1K, Flash Lite 1K). Google batch: 833 to 5,952, displayed for 2.1, Lite and 2.5 Flash, derived at 50% for 3.1 Flash and 3 Pro. OpenAI 2.6: the only figure is 4,050, from a calculator example with no size or quality. Batch roughly doubles OpenAI and Google.

**L3 (replaces):** OpenAI Service Terms §1(a): indemnity against third-party IP claims over use or distribution of Output. Exclusions: (i) knew or should have known the Output was or was likely infringing; (ii) disabled, ignored or didn't use citation, filtering or safety features or restrictions; (iii) Output modified, transformed or combined with non-OpenAI products or services; (iv) lacked rights to the Input or fine-tuning files; (v) trademark or related claims from use in trade or commerce; (vi) Output from Third Party Offering content. Condition: API used as documented. §1(b) Prompt-to-Voice is outside the indemnity. | https://openai.com/policies/service-terms/ | upd 2026-11-13 (§1 identical in the 2026-10-16 and 2026-11-10 versions, archived) | R / A | H

**L14 (replaces):** Stability Terms §3(b): no using the Services or Outputs to build models that compete with Stability's; no selling, reselling, sublicensing or distributing the Services, Software or API (end users may use functionality through your own product); no representing an Output as human-generated; no knowingly removing watermarks, content credentials or provenance information. §4(c): Content may be used to improve and develop the Services; the user can opt out of training on Inputs and Outputs. §11: services "AS IS", warranties disclaimed. §11: the user indemnifies the Stability Parties, including for "(D) Inputs, Outputs, or other data provided or generated by you". | https://stability.ai/terms-of-service | eff. 2026-09-30 | R | H

**L15 (replaces):** Stability FAQ: API outputs may be used commercially "as long as the output doesn't violate anyone's copyright". | https://docs.stability.ai/faq (also …/faq.md) | n/s | R | H

**L17 (new):** Stability Terms §4(a): the user keeps ownership of submitted Content and grants Stability a non-exclusive, worldwide, royalty-free licence to host, use, reproduce, process, transmit, display and adapt it as needed to provide, maintain, secure and support the Services and to comply with law. | https://stability.ai/terms-of-service | eff. 2026-09-30 | R | H

**S7 (replaces):** Google image models and status:
- gemini-nano-banana-2.1: GA 2026-10-06, "Stable", no shutdown date.
- gemini-3.1-flash-lite-image: GA 2026-06-30, stable, no shutdown date; 1K only.
- gemini-3.1-flash-image: released 2026-05-28; the release notes of 2026-10-06 call it deprecated with no shutdown date (replacement 2.1); the model page still says "Stable" (C-13).
- gemini-3-pro-image: released 2026-05-28, stable, no shutdown date.
- gemini-2.5-flash-image: deprecated, shutdown 2027-03-15 (earliest possible); "legacy" in the guide, "Stable" on the model page (C-11).
- Imagen: the GA models (imagen-4.0 generate, ultra, fast) were shut down 2026-08-17.

Sources: https://aistudio.google.com/docs/deprecations ; https://aistudio.google.com/docs/changelog ; the model pages https://aistudio.google.com/docs/models/<id> ; https://aistudio.google.com/docs/image-generation | n/s | R | H (dates) / M (status, C-11, C-13)

**S8 (replaces):** Google sizes (preset tables; no custom sizes documented):
- Nano Banana 2.1: 14 ratios from 1:8 to 8:1 at 1K, 2K and 4K. 1:1 = 1024², 2048², 4096²; 3:2 at 4K = 5056×3392; 1:8 at 4K = 1536×12288.
- 3.1 Flash Image: the same plus a 512 px tier (1:1 = 512²). The 21:9 cell of that tier is printed 792×168 (C-10).
- 3 Pro Image: 10 ratios, 1K–4K; largest is 4:3/3:4 at 4K, 4800×3584 (17.20 MP).
- 2.5 Flash Image: 10 ratios at about 1 MP (864×1184 to 1024²), 1,290 tokens each.
- Flash Lite: 1K; no per-ratio table published.

| https://aistudio.google.com/docs/image-generation | n/s | R | H

**A3 (replaces):** Google auth: key in the x-goog-api-key header or the GEMINI_API_KEY / GOOGLE_API_KEY variables (GOOGLE_API_KEY wins if both are set); keep keys server-side; restrict by API and IP. Two key types: standard keys (project-bound, no caller identity) and authorization keys (bound to a service account, Gemini API only by default). New AI Studio keys are auth keys from 2026-05-28. Unrestricted standard keys are rejected; restricted standard keys still work. Dormant unrestricted keys are blocked from 2026-05-07. Cloud-console keys must be bound to a service account. | https://aistudio.google.com/docs/api-key (redirect from https://ai.google.dev/gemini-api/docs/api-key) | n/s | R | H

**P3 (replaces):** Google 3.1 Flash Image, standard: USD 60 per 1M image tokens; per image 0.5K (747 tokens) 0.045, 1K (1,120) 0.067, 2K (1,680) 0.101, 4K (2,520) 0.151. **No Batch tab or batch price on the current page** (r2's 0.022/0.034/0.050/0.076 are no longer displayed). The model page marks Batch API "supported" (C-12). | https://aistudio.google.com/docs/pricing | n/s | R | H

**P4 (replaces):** Google 3 Pro Image, standard: USD 120 per 1M image tokens; 1K–2K (1,120 tokens) 0.134, 4K (2,000 tokens) 0.24; image input 560 tokens = 0.0011. No Batch tab or batch price on the page (C-12). 2.5 Flash Image: standard 0.039 (1,290 tokens at USD 30 per 1M), batch 0.0195; the page shows the deprecation warning. Free Tier "Not available" for every image model. | same | n/s | R | H

**P5 (replaces):** Google Nano Banana 2.1: image output USD 30 per 1M tokens (Standard), 15 (Batch). Standard: 1K 0.0336, 2K 0.0504, 4K 0.113 (1,120 / 1,680 / 3,780 tokens). Batch: 0.0168 / 0.0252 / 0.0567. 3.1 Flash Lite Image: USD 30 per 1M (Standard) and 15 (Batch); 1K only, 0.0336 standard and 0.0168 batch. Imagen is no longer listed. | same | n/s | R | H

**P9 (new):** Google Batch API: "priced at 50% of the standard interactive API cost for the equivalent model"; target turnaround 24 hours. | https://aistudio.google.com/docs/batch-api | n/s | R | H

**Native resolution (replaces the r2 paragraph; MP = px ÷ 10⁶):**

| Provider / model | Low | High | Basis |
|---|---|---|---|
| OpenAI 2.5 / 2.6 | 0.66 | 8.29 (>3.69 experimental) | custom-size range, 655,360–8,294,400 px (S2); presets 1.05 / 1.57 |
| Google Nano Banana 2.1 | 1.05 | 18.87 | preset table: 1K 1:1 (and 1:4/4:1) up to 4K 1:8/8:1 |
| Google 3.1 Flash Image | 0.13 as printed, or 0.26 | 18.87 | preset table, 512 tier; the 0.13 cell is doubtful (C-10) |
| Google 3 Pro Image | 1.05 | 17.20 | preset table, 1K 1:1 up to 4K 4:3/3:4 |
| Google 3.1 Flash Lite Image | ≈1.05 (1:1) | ≈1.05 | 1K only; no per-ratio table published |
| Google 2.5 Flash Image (deprecated) | 1.02 | 1.05 | preset table, 10 ratios |
| BFL FLUX 3 Image / Klein | 0.59 smallest preset (768²); custom minimum ≈0.07 (256 px per side, derived) | 16.82 | preset tiers plus custom cap of 16,822,272 px (S12) |
| Stability Ultra / Core / SD3.5 | 0.97 | 1.5 | fixed outputs per ratio: endpoint pages (Ultra 1, Core 1.5, SD3.5 1 MP) vs help-centre table ≈1 MP (C-6) |

Fit to agency minimums is still open (T-0001).

**§6 Neutral comparison table (replaces in full; unchanged rows copied from r2 with only the basis label added):**
Derived: N = floor(100 ÷ p), where p is the published per-image USD. Exclusions as in r2: input tokens, Gemini thinking tokens and interim images, OpenAI partials, taxes and FX, retries. OpenAI 2.6: p = T_out × 30 ÷ 10⁶. Google batch, where no price is displayed: p = 0.5 × the displayed standard p, per the Batch API page (P9). It is labelled "derived" (C-12). Stability with upscaling: p = (generation credits + 2) × 0.01.

| API / model | Native MP (basis) | Formats | Size / quality | p (USD) | N | Batch N (batch p) | Licence notes | Provenance |
|---|---|---|---|---|---|---|---|---|
| OpenAI gpt-image-2.6 | 0.66–8.29 (custom range) | png, jpeg, webp, svg, gif | calculator example (823 tokens; size/quality not shown) | 0.02469 | 4,050 | 8,100 | owned/assigned; indemnity, 6 exclusions | C2PA + SynthID documented; not per model |
| ″ hypothetical T_out | | | 1,000 / 5,000 / 10,000 tokens | 0.03 / 0.15 / 0.30 | 3,333 / 666 / 333 | ×2 | | |
| OpenAI gpt-image-2.5 | 0.66–8.29 (custom range) | png, jpeg, webp; svg/gif not stated for 2.5 | no published example | n/a | n/a | n/a | as above | as above |
| OpenAI gpt-image-2 (shutdown 2027-02-10) | flexible | png, jpeg, webp | 1024² low/med/high | 0.006 / 0.053 / 0.211 | 16,666 / 1,886 / 473 | ≈×2 | as above | as above |
| ″ | | | 1536×1024 low/med/high | 0.005 / 0.041 / 0.165 | 20,000 / 2,439 / 606 | ≈×2 | | |
| Google Nano Banana 2.1 (stable) | 1.05–18.87 (presets) | jpeg listed; png in example (C-7) | 1K / 2K / 4K | 0.0336 / 0.0504 / 0.113 | 2,976 / 1,984 / 884 | 5,952 / 3,968 / 1,763 (0.0168 / 0.0252 / 0.0567, displayed) | no ownership claim; business use; no indemnity | SynthID always |
| Google 3.1 Flash Lite Image (stable) | ≈1.05 (1K only) | as above | 1K | 0.0336 | 2,976 | 5,952 (0.0168, displayed) | as above | SynthID |
| Google 3.1 Flash Image (deprecated, no shutdown date; C-13) | 0.13 or 0.26–18.87 (presets; C-10) | as above | 0.5K / 1K / 2K / 4K | 0.045 / 0.067 / 0.101 / 0.151 | 2,222 / 1,492 / 990 / 662 | derived: 4,444 / 2,985 / 1,980 / 1,324 (0.0225 / 0.0335 / 0.0505 / 0.0755); none displayed | as above | SynthID |
| Google 3 Pro Image (stable) | 1.05–17.20 (presets) | as above | 1K–2K / 4K | 0.134 / 0.24 | 746 / 416 | derived: 1,492 / 833 (0.067 / 0.12); none displayed | as above | SynthID |
| Google 2.5 Flash Image (deprecated; shutdown 2027-03-15) | 1.02–1.05 (presets) | as above | 1K | 0.039 | 2,564 | 5,128 (0.0195, displayed) | as above | SynthID |
| BFL FLUX 3 Image | 0.59 smallest preset (custom ≈0.07, derived) – 16.82 custom cap | none published | 768² / 1K / 1.5K / 2K / 4K | 0.041 / 0.048 / 0.07 / 0.10 / 0.607 | 2,439 / 2,083 / 1,428 / 1,000 / 164 | n/a | developer owns; commercial use; broad licence-back | C2PA always; removal banned |
| BFL FLUX 3 Klein | as FLUX 3 Image (r2) | jpeg, png | same tiers | 0.008 / 0.009 / 0.011 / 0.014 / 0.036 | 12,500 / 11,111 / 9,090 / 7,142 / 2,777 | n/a | as above | as above |
| BFL FLUX.2 [pro] | max not stated (min 64 px per side) | jpeg, png, webp | 1 MP / 4 MP | 0.03 / 0.075 | 3,333 / 1,333 | n/a | as above | as above |
| Stability Ultra / Core | 1.0 / 1.5 (fixed; C-6) | png, jpeg, webp | fixed | 0.08 / 0.03 | 1,250 / 3,333 | n/a | assigned; commercial use per FAQ; training opt-out; user indemnifies incl. Inputs/Outputs | C2PA (2024–25 source); removal banned |
| Stability SD3.5 Large / Turbo / Medium / Flash | 1.0 (fixed) | png, jpeg, webp | fixed | 0.065 / 0.04 / 0.035 / 0.025 | 1,538 / 2,500 / 2,857 / 4,000 | n/a | as above | as above |
| Stability Ultra or SD3.5 Flash + Fast Upscaler (illustrative; upscaling modifies output) | up to 16 | png, jpeg, webp | 1 MP input | 0.10 / 0.045 | 1,000 / 2,222 | n/a | as above | see implication 2 |

Core's 1.5 MP exceeds the upscaler's 1,048,576 px input limit (derived), so Core isn't combined. Rate limits: S4–S5, S11, S14, S18. Auth: A1–A6, with A3 replaced above.

**Arithmetic check.** Token × rate reproduces every Google figure: 1,120 × 30 = 0.0336; 1,680 × 30 = 0.0504; 3,780 × 30 = 0.1134 (shown 0.113); 1,120 × 15 = 0.0168; 1,680 × 15 = 0.0252; 3,780 × 15 = 0.0567; 747 × 60 = 0.0448 (0.045); 2,520 × 60 = 0.1512 (0.151); 1,120 × 120 = 0.1344 (0.134); 2,000 × 120 = 0.24; 1,290 × 30 = 0.0387 (0.039). Every N above was recomputed with exact decimal floor(100 ÷ p).

### Contradictions and gaps (changed or new; C-3 to C-8, O-1 and G-1 to G-4 and G-6 to G-10 are unchanged from r2)
- **C-1 (restated, Google pricing page).** The cited https://ai.google.dev/gemini-api/docs/pricing now redirects to https://aistudio.google.com/docs/pricing, which has no visible date. It lists 2.1, Lite, 3.1 Flash, 3 Pro and 2.5 Flash Image (with the deprecation warning) and no Imagen. Three earlier reads cannot be reproduced: r2 ("upd 2026-06-02", Imagen listed, no 2.1 or Lite, a "Preview" note on 2.5 Flash), A1 (a different URL showing "Last updated 2026-10-27 UTC" and shutdown "October 2, 2026"), and A2 (no date). The page or its host has changed in between. Separately, the rate-limits page's Batch enqueued-tokens table still names "Gemini 3.1 Flash Image Preview", "Gemini 3 Pro Image Preview" and "Gemini 2.5 Flash Image Preview". The deprecations page lists all three as shut down (2026-06-25, 2026-06-25, 2026-01-15). That table omits Nano Banana 2.1. (https://aistudio.google.com/docs/rate-limits, n/s, R)
- **C-9 (new, Nano Banana 2.1 at 4K).** The pricing page says 3,780 tokens = USD 0.113 per image. The image guide's 2.1 resolution table gives 2,520 tokens at 4K, which at USD 30 per 1M would be 0.0756 (derived). The comparison uses the pricing page's published figure.
- **C-10 (new, guide table).** The 3.1 Flash Image 512 tier prints 21:9 as 792×168. That is an aspect of about 4.7:1, not 21:9 (derived); the 1K cell is 1584×672. So the Google minimum is 0.13 MP as printed, or 0.26 MP (512², 256×1024) if that cell is a typo. Not resolved.
- **C-11 (new, 2.5 Flash Image status).** Pricing page and deprecations table: deprecated, shutdown 2027-03-15, earliest possible date. Model page: "Stable", no notice. Guide: "legacy". Release notes: no deprecation announcement for the stable model, although the deprecations page says announcements are made there.
- **C-12 (new, Google batch).** 3.1 Flash Image and 3 Pro Image: the model pages mark Batch API "supported" and the Batch API page says batch is billed at 50% of standard, but the pricing page shows a Standard tab only. Also, the pricing page has Flex and Priority tabs for 2.5 Flash Image (0.0195 and 0.0702 per image), while its model page marks Flex and Priority "not-supported".
- **C-13 (new, 3.1 Flash Image status).** Release notes of 2026-10-06 say it is deprecated (no shutdown date; migrate to 2.1). The deprecations page lists it among current models, "No shutdown date announced", replacement 2.1. Its model page says "Stable" with no notice, and the pricing page carries no warning.
- **G-5 (restated).** Google IPM values are still only in AI Studio. Closed: 2.1 and Lite prices are now recorded; the 3 Pro 4K non-square sizes have been read (largest 4800×3584). New: no Flash Lite per-ratio resolution table; no batch price displayed for 3.1 Flash or 3 Pro (C-12).
- **G-11 (new).** The OpenAI Service Terms changed on 2026-11-10 and 2026-11-13 without touching §1. Which sections changed was not established; out of scope.
- **G-12 (new).** Each Google docs page shows no date on the new host. Every Google row is therefore n/s plus access time (P-RES§3.2).

### Implications (options; impact level)
- **3 (replaces), indemnity differences (S).** OpenAI indemnifies, with exclusions. Google, BFL and Stability each make the user indemnify the provider; Stability's §11 expressly covers Inputs and Outputs.
- **7 (new), deprecated Google models in the comparison (S).** 2.5 Flash Image (shutdown 2027-03-15 at the earliest) and 3.1 Flash Image (deprecated, no date) are priced but on their way out. The Principal can read the Google rows with or without them. Under AM-0005, a pinned model ID is only as stable as Google's deprecation schedule.
- **8 (new), runtime auth design (I, possibly; for the Operator/GitHub Actions setup, DR-0021).** If Google is chosen, the repository secret would be an authorization key bound to a service account, or a standard key restricted to the Gemini API. An unrestricted standard key would be rejected. Whether L5§6 or the runtime manifest needs a rule on this is a question for the orchestrator, not settled here.
- **9 (new), source URLs (S).** Every Gemini source URL in FACTS (F-0042 to F-0045) now redirects to aistudio.google.com/docs (see the QBATCH).

### Facts for register (affected keys only, one fact per row)
All rows UNVERIFIED pending the OpenAI cross-check (P-RES§5, AM-0006). Verified by RES on 2026-11-14 in the built-in browser. TTL per L6§5.2. "Change" compares with the r2 / FACTS statement.

**F-0043 · PS-TOOL-SPEC-gemini (scope: Gemini API · TTL 180 d)**

| F-? | Statement | Source (URL · vis. date · accessed UTC) | Read | Change |
|---|---|---|---|---|
| T7-01 | gemini-nano-banana-2.1 is GA (2026-10-06), "Stable", no shutdown date announced. | https://aistudio.google.com/docs/deprecations · n/s · ≈19:14 ; https://aistudio.google.com/docs/changelog · n/s · ≈19:18 ; https://aistudio.google.com/docs/models/gemini-nano-banana-2.1 · n/s · ≈19:19 | R | detail added |
| T7-02 | gemini-3.1-flash-lite-image is GA (2026-06-30), stable, no shutdown date; priced at 1K only. | same three pages (model id gemini-3.1-flash-lite-image) ; https://aistudio.google.com/docs/pricing · n/s · ≈19:10 | R | detail added |
| T7-03 | gemini-3.1-flash-image (released 2026-05-28) was declared deprecated in the release notes of 2026-10-06 (no shutdown date; replacement gemini-nano-banana-2.1). The deprecations page lists "No shutdown date announced"; the model page still says "Stable" (C-13). | changelog, deprecations, https://aistudio.google.com/docs/models/gemini-3.1-flash-image · n/s · ≈19:14–19:19 | R | **corrected** (r2: "previous generation") |
| T7-04 | gemini-3-pro-image (released 2026-05-28) is stable, no shutdown date. | deprecations ; https://aistudio.google.com/docs/models/gemini-3-pro-image · n/s · ≈19:14–19:19 | R | detail added |
| T7-05 | gemini-2.5-flash-image is deprecated with shutdown 2027-03-15 (an earliest possible date per the deprecations page); replacement gemini-3.1-flash-lite-image. The model page says "Stable", the guide says "legacy" (C-11). | https://aistudio.google.com/docs/pricing · n/s · ≈19:12 ; deprecations · ≈19:14 ; https://aistudio.google.com/docs/models/gemini-2.5-flash-image · ≈19:15 ; https://aistudio.google.com/docs/image-generation · ≈19:17 | R | **corrected** (r2: "legacy") |
| T7-06 | Imagen GA models (imagen-4.0 generate, ultra, fast) were shut down 2026-08-17; replacement gemini-nano-banana-2.1. | deprecations · n/s · ≈19:14 | R | detail added |
| T7-07 | Nano Banana 2.1 and 3.1 Flash Image: 14 aspect ratios from 1:8 to 8:1 at 1K, 2K and 4K (1:1 = 1024², 2048², 4096²; 3:2 at 4K 5056×3392; 1:8 at 4K 1536×12288). Preset sizes only. | https://aistudio.google.com/docs/image-generation · n/s · ≈19:17 | R | unchanged content; now raw-read |
| T7-08 | 3.1 Flash Image adds a 512 px tier (1:1 = 512², 747 tokens); its 21:9 cell is printed 792×168 (C-10). | same | R | detail added |
| T7-09 | 3 Pro Image: 10 aspect ratios at 1K–4K; largest 4800×3584 / 3584×4800 (17.20 MP). | same | R | **corrected** (r2: 4K non-square not read) |
| T7-10 | 2.5 Flash Image: 10 aspect ratios at about 1 MP (864×1184 to 1024×1024), 1,290 tokens per image. | same | R | detail added |
| T7-11 | Output format: API references list only image/jpeg; the guide's REST example asks for image/png (contradiction C-7). | r2 S9 sources | U (r2 read via summary; A2 CONFIRMED) | unchanged |
| T7-12 | Gemini 3 image models think by default and thinking tokens are billed. | r2 S10 source | U (A2 CONFIRMED) | unchanged |
| T7-13 | Batch API target turnaround is 24 hours. | https://aistudio.google.com/docs/batch-api · n/s · ≈19:31 | R | unchanged content; source now the Batch API page |
| T7-14 | Rate limits are per project; image models have IPM; active limit values are shown only in AI Studio. | r2 S11 source | U (A2 CONFIRMED) | unchanged |
| T7-15 | API key goes in the x-goog-api-key header or the GEMINI_API_KEY / GOOGLE_API_KEY variables (GOOGLE_API_KEY wins if both are set). | https://aistudio.google.com/docs/api-key · n/s · ≈19:20 | R | unchanged; detail added |
| T7-16 | Two key types: standard keys (tied to a Cloud project; don't identify the caller) and authorization keys (bound to a Google Cloud service account; restricted to the Gemini API by default; fast leaked-key enforcement). | same | R | **new** (A2 FND-3) |
| T7-17 | From 2026-05-28, all new API keys created in Google AI Studio are authorization keys. | same | R | **new** (A2 FND-3) |
| T7-18 | The Gemini API rejects requests from unrestricted standard keys; standard keys with explicit restrictions keep working. | same | R | **new** (A2 FND-3) |
| T7-19 | From 2026-05-07, unrestricted keys that have been dormant for an extended period are blocked. | same | R | **new** |
| T7-20 | A Gemini API key created in the Google Cloud console must be bound to a service account. | same | R | **new** |

**F-0044 · PS-TOOL-PRICE-gemini (scope: Gemini API, paid tier · TTL 30 d)**. Source for T7-21 to T7-31: https://ai.google.dev/gemini-api/docs/pricing → https://aistudio.google.com/docs/pricing (Markdown …/pricing.md) · vis. n/s · accessed ≈19:10–19:14 UTC · R.

| F-? | Statement | Change |
|---|---|---|
| T7-21 | Nano Banana 2.1 Standard: image output USD 30 per 1M tokens; per image 1K (1,120 tokens) 0.0336, 2K (1,680) 0.0504, 4K (3,780) 0.113. | **new** (A2 FND-1) |
| T7-22 | Nano Banana 2.1 Batch: image output USD 15 per 1M tokens; per image 1K 0.0168, 2K 0.0252, 4K 0.0567. | **new** |
| T7-23 | 3.1 Flash Lite Image Standard: image output USD 30 per 1M tokens; 1K (1,120 tokens) 0.0336 per image; no other resolution priced. | **new** |
| T7-24 | 3.1 Flash Lite Image Batch: image output USD 15 per 1M tokens; 1K 0.0168 per image. | **new** |
| T7-25 | 3.1 Flash Image Standard: image output USD 60 per 1M tokens; per image 0.5K (747 tokens) 0.045, 1K (1,120) 0.067, 2K (1,680) 0.101, 4K (2,520) 0.151. | unchanged prices; now raw-read |
| T7-26 | 3.1 Flash Image and 3 Pro Image: the pricing page shows a Standard tab only, with no batch price (C-12). | **corrected** (r2 listed batch 0.022/0.034/0.050/0.076 and 0.067/0.12) |
| T7-27 | 3 Pro Image Standard: image output USD 120 per 1M tokens; 1K–2K (1,120 tokens) 0.134, 4K (2,000) 0.24; image input 560 tokens = 0.0011. | unchanged; detail added |
| T7-28 | 2.5 Flash Image: Standard 0.039 per image (1,290 tokens at USD 30 per 1M); Batch 0.0195. The section carries a deprecation warning (shutdown 2027-03-15). | prices unchanged; status **corrected** |
| T7-29 | None of the five image models has a free tier ("Not available" in the Free Tier column). | unchanged |
| T7-30 | The pricing page no longer lists Imagen. | **corrected** (r2: "Imagen 4 still listed") |
| T7-31 | The pricing page displays no update date. | **corrected** (r2: "upd 2026-06-02", withdrawn) |
| T7-32 | Batch API usage is billed at 50% of the standard interactive cost for the equivalent model. Source: https://aistudio.google.com/docs/batch-api · n/s · ≈19:31 · R. | **new** |

**F-0050 · PS-TOOL-LIC-stability (scope: Stability AI API · TTL 90 d)**. Source for T7-33 to T7-42: https://stability.ai/terms-of-service · "Effective: September 30, 2026" · accessed ≈19:26–19:33 UTC · R.

| F-? | Statement | Change |
|---|---|---|
| T7-33 | As between user and Stability, the user keeps ownership of Content they submit (§4(a)). | unchanged; now raw-read |
| T7-34 | Subject to compliance with the Terms, Stability assigns the user all its right, title and interest "(if any)" in the Outputs; as between them, the user owns the Output where law permits (§4(a)). | unchanged; now raw-read |
| T7-35 | Different users may get similar results; the assignment covers only the user's own Outputs (§4(a)). | unchanged |
| T7-36 | The user grants Stability a non-exclusive, worldwide, royalty-free licence to host, use, reproduce, process, transmit, display and adapt Content as needed to provide, maintain, secure and support the Services and to comply with law (§4(a)). | **new** (not flagged by the audits) |
| T7-37 | Stability may use Content to improve and develop the Services; the user can opt out of training on Inputs and Outputs (§4(c)). | unchanged |
| T7-38 | No using the Services or Outputs to develop, train or improve a model that competes with Stability's, unless approved in writing (§3(b)). | unchanged |
| T7-39 | No selling, reselling, sublicensing or distributing the Services, Software or API; end users may use functionality through the user's own product (§3(b)). | unchanged; detail added |
| T7-40 | No representing an Output as human-generated, and no knowingly removing, obscuring, disabling or circumventing Stability's watermarks, content credentials or provenance information (§3(b)). | unchanged |
| T7-41 | Services and Inputs/Outputs are provided "AS IS"; warranties, including non-infringement, are disclaimed (§11). | unchanged |
| T7-42 | The user indemnifies, defends and holds harmless the Stability Parties against liabilities from (A) use of the Services, (B) breach of the Terms or AUP, (C) products or services made available with the Services, and (D) Inputs, Outputs or other data provided or generated by the user. Stability may control the defence (§11). | **new** (A1 FND-12) |
| T7-43 | API outputs may be used commercially "as long as the output doesn't violate anyone's copyright". Source: https://docs.stability.ai/faq (also …/faq.md) · n/s · ≈19:27 · R. | source **corrected** (A2 FND-5) |
| T7-44 | The licence page offers the Community licence for those under USD 1M annual revenue to deploy models "in your environment"; Enterprise covers API providers and those above USD 1M. Reading it as not applying to the hosted API is interpretation. Source: https://stability.ai/license · n/s · ≈19:28 · R. | unchanged; now raw-read |
| T7-45 | The Terms do not mention stock licensing (no occurrence of "stock" or "commercial"). | unchanged |

**F-0038 · PS-TOOL-LIC-openai (VERIFIED; report only, per the brief).** The Service Terms page now shows "Updated: 13 November 2026". §1(a) is unchanged against the archived 2026-10-16 and 2026-11-10 versions (A). Proposed register change: source date only (2026-11-13). The statement is unchanged.

**F-0039 (VERIFIED; no change proposed).** The statement already reads "svg (n=1) and gif (2.6)". The note [A1 r2 FND-13] can be closed by the comparison-row fix above.

### Open questions
1. Does Google really bill Nano Banana 2.1 4K at 3,780 tokens or at 2,520 (C-9)? Measure on the first run.
2. Batch pricing for 3.1 Flash and 3 Pro (C-12): measure, or watch the page.
3. Questions 1–5 from r2 remain open (see r2).

**criteria:**
1. Met. All six scope items answered FIXED, none CONTESTED. Each has source URLs, key wording quoted, visible date or n/s, and access time (findings table, rows 1–6b).
2. Met. Standard and batch prices with recomputed N for Nano Banana 2.1 (3 resolutions), Flash Lite (1K), 3.1 Flash (4), 3 Pro (2) and 2.5 Flash (1). Batch is displayed for 2.1, Lite and 2.5; derived and labelled for 3.1 Flash and 3 Pro (C-12). See P3–P5, P9, T7-21 to T7-32 and the §6 table.
3. Met. F-0043 split into T7-01 to T7-20, F-0044 into T7-21 to T7-32, F-0050 into T7-33 to T7-45, one fact per row. All raw-read except T7-11, T7-12 and T7-14, which are marked U.
4. Met. C-1 restated; C-9 to C-13, G-5 restated, G-11 and G-12 new; open questions listed.
5. Met. This block and the self-check below (AM-0001); the question is in a separate QBATCH.

self-check: P-RES§3 ✓ · L6 ✓ · scope ✓. Only providers' own pages are used as fact sources (web.archive.org only for archived copies of OpenAI's own page). Every price, licence and date claim is raw-read, with visible date or n/s and access time. Contradictions are reported, not resolved. Derived figures are labelled. Confirmed rows are untouched except where AC2 required restating them. F-0038 is reported, not rewritten. No provider is recommended. Quotes are kept to short key phrases.

=== END RESEARCH ===

=== QBATCH PS-MAIN-T-0007 ===
from: RES (task PS-MAIN-T-0007, r1)   to: ORCH-PS-MAIN
project: PS-MAIN   risk: R1
refs: BRIEF PS-MAIN-T-0007 · F-0042..F-0045 · L6§5.1
Q-?1 [impact: S | blocks: none (filing only)]
Context: Every https://ai.google.dev/gemini-api/docs/* URL I opened redirected to https://aistudio.google.com/docs/*. The new site calls itself "the new home for Gemini API documentation". F-0042 to F-0045, two of them VERIFIED, cite the old URLs. The OpenAI cross-check will land on the new pages.
Question: Which URL should the FACTS source cells cite for Gemini pages?
A) the new aistudio.google.com/docs URL, with the old URL noted as a redirect   B) keep the ai.google.dev URL   C) both, as equals
Recommended: A. L6§5.1 asks for the source URL, and the redirect target is the page that is actually read; noting the old URL keeps earlier audits traceable.
Source: L6§5.1; source cells of F-0042..F-0045; this packet's findings 1–3
=== END QBATCH ===
