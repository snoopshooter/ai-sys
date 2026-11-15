<!-- artifact: PS-MAIN-A-0007 · task: PS-MAIN-T-0007 · revision: r2 (responds to AUDIT PS-MAIN-T-0007 r1 A1, FAIL cycle 1; DR-0038) · consolidated: replaces r1 in full; still a change set against PS-MAIN-A-0003 r2 · written by the producer (researcher, Claude Opus), same task chat, 2026-11-15 -->

## Response to AUDIT PS-MAIN-T-0007 r1 A1 (all FIXED or accepted; none contested)

| FND | Sev. | Status | What changed |
|---|---|---|---|
| FND-1 | Major | FIXED | Old-host copies read raw. The old host (ai.google.dev) now redirects in the browser, so I read the archived copies on web.archive.org. Old-host pricing versions marked "Last updated" 2026-10-19, -26 and -27 UTC give "October 2, 2026" (migrate to 3.1 Flash Image or 3.1 Flash Lite Image). From the 2026-10-28 version onward, and on the new host, the date is "March 15, 2027" (Flash Lite only). Both dates are recorded as contradiction C-11, and the 2.5 Flash rows are flagged "shutdown date unresolved". "Not on any current page" is withdrawn. The preface's host-move explanation is now marked as interpretation. |
| FND-2 | Major | FIXED | Batch prices recorded per host (C-12). The last old-host copy (2026-10-30 version) shows 3.1 Flash Image batch 0.022/0.034/0.050/0.076 (N 4,545/2,941/2,000/1,315) and 3 Pro Image batch 0.067/0.12 (N 1,492/833). It also shows Flex and Priority tabs for 3 Pro. The new host (live 2026-11-14 and 2026-11-15) shows a Standard tab only. The comparison shows the displayed old-host N beside the 50% derived N. T7-26 is no longer marked "corrected"; it is now "host-dependent". |
| FND-3 | Minor | FIXED | Date recorded per URL. https://openai.com/en-US/policies/service-terms/ lands on /policies/service-terms/ and shows "Updated: November 13, 2026" (2026-11-15). The en-GB redirect showed "13 November 2026" (2026-11-14). The A1's "October 16, 2026" matches the archived pre-2026-11-10 version (C-15). F-0038's source cell changes only after the cross-check confirms. |
| FND-4 | Minor | FIXED | Quotes now name the host. New host (live 2026-11-15): "The legacy model of the Nano Banana series". Old host (archived 2026-10-31, "Last updated 2026-10-26 UTC"): "The legacy pioneer of the Nano Banana series". Migration targets in the pricing warning are recorded per version. |
| FND-5 | Minor | FIXED | Two-host table added. Each page's old-host "Last updated" date comes from its last archived old-host copy; the new host shows no dates (n/s). "Every ai.google.dev URL redirected" is narrowed to the URLs I tested in the built-in browser; the A1's tool received content (C-14). |
| FND-6 | Minor | FIXED | T7-11, T7-12 and T7-14 now carry URLs and per-host dates. T7-12 is now raw-read (pricing "text and thinking" rate; guide on interim thought images). |
| FND-7 | Note | FIXED | r2's "Tier 1 billing linked" carried over as T7-46 (U). T7-13 relabelled: the Batch API page has both "target turnaround time is 24 hours" and "up to 24 hours" (for images), on both hosts. |
| FND-8 | Note | FIXED | T7-02, T7-07, T7-26, T7-28 and T7-44 split into a/b rows. |
| FND-9 | Note | Accepted | T7-36 (Stability §4(a) licence) is kept, labelled "new", for the orchestrator to confirm under F-0050. |
| FND-10 | Note | FIXED (my part) | Every access time carries date and UTC. The time zone on pack stamps is for the orchestrator. |
| FND-11 | Note | Accepted | Rows where my read differs from the A1's are listed in the two-host table and C-14/C-15. Pages raw-read by me but not by the A1 are marked so the cross-check opens them first: model pages, Batch API page, Stability §3(b), licence page. Third-party articles cited by the A1 (digitalapplied, mixed-news) are not used as sources. |

=== RECEIPT PS-MAIN-T-0007 r2 ===
from: RES (Deep Research chat, task PS-MAIN-T-0007, revision r2)   to: ORCH-PS-MAIN
project: PS-MAIN   risk: R1
stamp: K@1.0.0 DC-PS@1.0.0 L2@1.0.0 L3@1.0.0 L6@1.0.0 P-RES@1.0.0 · AM-0001, AM-0002, AM-0006, AM-0008 (DR-0020)
refs: BRIEF PS-MAIN-T-0007 · PS-MAIN-A-0007 r1 · AUDIT PS-MAIN-T-0007 r1 A1 · DR-0036, DR-0038
- **Loaded:** same load-set as r1 (/tmp/pack_T-0007.md, generated 2026-11-14T15:02). New inputs: the A1 audit r1, DR-0036 and DR-0038 (two-host rule).
- **Revision scope:** the Google 2.5 Flash status, the Google batch figures and the source dates (A1 verdict); the Minors and Notes as listed above. Everything else is carried from r1.
- **Browser steps (per ORCH note 2026-11-15):** new-host and OpenAI pages were opened by URL and read with get_page_text. Page scripts were used only where a page could not be read otherwise:
  - (a) Old host: every ai.google.dev URL redirects in the browser. Its content could only be read from web.archive.org copies. That site needs approval for each load or action, so each script did several reads under one approval. The scripts queried the archive index and fetched and parsed the archived HTML.
  - (b) A same-origin fetch on ai.google.dev with redirect:'manual' recorded that each old-host URL answers with a redirect.
  - r1 rows not re-read in r2 keep r1's method: page text, page scripts, and clicks on the Batch tabs of the pricing page.
- **Questions:** none (no QBATCH).
=== END RECEIPT ===

=== RESEARCH PS-MAIN-T-0007 ===
from: RES (Deep Research chat, task PS-MAIN-T-0007, revision r2)   to: ORCH-PS-MAIN
project: PS-MAIN   risk: R1
stamp: K@1.0.0 DC-PS@1.0.0 L2@1.0.0 L3@1.0.0 L6@1.0.0 P-RES@1.0.0 · AM-0001, AM-0002, AM-0006, AM-0008
refs: PS-MAIN-A-0003 r2 (change set against it); AUDIT PS-MAIN-T-0004 r2 A2 (FND-1..FND-5) and A1 (FND-11..FND-14); AUDIT PS-MAIN-T-0007 r1 A1 (FND-1..FND-11); F-0038 (report only), F-0043, F-0044, F-0050 (corrected); DR-0008, DR-0017, DR-0032, DR-0036, DR-0038

**Question:** Are the A2 and A1 findings on the Google, OpenAI and Stability facts correct? What are the corrected, dated, primary-source facts for the affected keys?
**Decision informed:** whether F-0043, F-0044 and F-0050 can reach VERIFIED after the cross-check, and a reliable Google row for DR-0008. No recommendation.

**Answer** · confidence: high (standard prices, auth, Stability, OpenAI wording); medium (Google batch for 3.1 Flash/3 Pro and the 2.5 Flash shutdown date, where Google's two hosts or versions disagree)
1. Nano Banana 2.1 (both hosts agree), USD standard / batch: 1K 0.0336 / 0.0168, 2K 0.0504 / 0.0252, 4K 0.113 / 0.0567. N = 2,976 / 1,984 / 884; batch 5,952 / 3,968 / 1,763. Flash Lite Image (1K only): 0.0336 / 0.0168, N = 2,976 / 5,952.
2. Batch for 3.1 Flash Image and 3 Pro Image depends on the host (C-12). The old host (last copy, 2026-10-30 version) shows 3.1 Flash 0.022/0.034/0.050/0.076 (N 4,545/2,941/2,000/1,315) and 3 Pro 0.067/0.12 (N 1,492/833). The new host shows Standard only. 50% derived values are shown beside them.
3. Gemini 2.5 Flash Image is deprecated on every Google page and version read. The shutdown date conflicts (C-11): March 15, 2027 on all current pages of both hosts, but October 2, 2026 on old-host pricing versions up to "Last updated 2026-10-27 UTC". Not resolved; rows are flagged.
4. Dates: the new host shows none (n/s). Old-host copies show a "Last updated" date per page (two-host table). The old host redirects in the built-in browser.
5. Gemini keys (both hosts agree): standard keys vs service-account-bound authorization keys. New keys are auth keys from 2026-05-28. Unrestricted standard keys are rejected.
6. OpenAI Service Terms: "November 13, 2026". §1 (six exclusions plus documented use) is identical to the 2026-10-16 and 2026-11-10 versions.
7. Stability: the FAQ allows commercial use if the output doesn't infringe copyright. Terms §11 has the user indemnify Stability, including for Inputs and Outputs.
8. GPT-Image-2.5 SVG/GIF: not stated. Native-resolution basis stated per provider row.

**Method.** Read markers:
- **R** = raw read in the built-in browser: page text by get_page_text, or the page's own same-origin Markdown view. r1-only rows also used page scripts or tab clicks (see the RECEIPT).
- **A** = raw read of an archived copy of the provider's own page on web.archive.org, fetched and parsed by page script.
- **U** = unchanged from A-0003 r2 and not re-read. These were read via summary in r2 and CONFIRMED by the A2 (AM-0002).

Reads: r1 on 2026-11-14, 19:08–19:35 UTC; r2 on 2026-11-15, 07:47–07:56 UTC. "vis." is the date shown on the page; n/s means none shown.

**Two-host table (DR-0038).**
- New host = https://aistudio.google.com/docs/<page>.
- Old host = https://ai.google.dev/gemini-api/docs/<page>.
- Archive copies = https://web.archive.org/web/<timestamp>id_/https://ai.google.dev/gemini-api/docs/<page>. "Archive 301" is the first redirect the archive captured after 2026-10-25.
- In the browser on 2026-11-15 (≈07:48–07:49 UTC), every old-host URL below returned a redirect. Opening https://ai.google.dev/pricing?authuser=4 landed on https://aistudio.google.com/docs/pricing.

| Page | New host: vis. date · read | Old host: last archived 200 copy → "Last updated" | Archive 301 from | A1 read 2026-11-14 (summarising tool) | Content difference between hosts |
|---|---|---|---|---|---|
| pricing | n/s · 2026-11-14 ≈19:10 and 2026-11-15 ≈07:53 (R) | 20261102112127 → 2026-10-30 UTC | 2026-11-03 14:11 | content, "2026-10-27 UTC" | Old host has a Batch tab for 3.1 Flash Image and Batch/Flex/Priority for 3 Pro Image; new host has Standard only for both (C-12). The 2.5 Flash warning is the same on both now (March 15, 2027); old versions ≤ 2026-10-27 said October 2, 2026 (C-11). 2.1, Lite and standard prices are identical; no Imagen on either. |
| deprecations | n/s · 2026-11-14 ≈19:14 and 2026-11-15 ≈07:54 (R) | 20261029183647 → 2026-10-22 UTC | none captured | content, "2026-10-22 UTC" | none found for the image rows. 2.5 Flash Image shows shutdown March 15, 2027 on both hosts, and in old-host copies of 2026-10-14 ("2026-10-12") and 2026-10-24 ("2026-10-22"). |
| image-generation | n/s · 2026-11-14 ≈19:17 and 2026-11-15 ≈07:54 (R) | 20261031163411 → 2026-10-26 UTC | 2026-11-04 10:10 | content, "2026-10-26 UTC" | The 2.5 Flash line reads "legacy pioneer" (old) vs "legacy model" (new). |
| api-key | n/s · 2026-11-14 ≈19:20 (R) | 20261030201846 → 2026-10-27 UTC | none captured | content, no redirect, "2026-10-27 UTC" | none found in the key-transition text. |
| changelog | n/s · 2026-11-14 ≈19:18 (R) | 20261101192039 → 2026-10-30 UTC | 2026-11-12 06:20 | content, "2026-10-28 UTC" | none checked beyond the image entries |
| rate-limits | n/s · 2026-11-14 ≈19:30 (R) | 20261028145416 → 2026-10-26 UTC | none captured | content, "2026-10-28 UTC" | not compared |
| batch-api | n/s · 2026-11-14 ≈19:31 and 2026-11-15 ≈07:55 (R) | 20261101085642 → 2026-09-17 UTC | 2026-11-11 14:38 | unreachable | none: same 50% and 24-hour sentences |
| models/gemini-2.5-flash-image | n/s · 2026-11-14 ≈19:15 and 2026-11-15 ≈07:55 (R) | 20261028084502 → 2026-09-03 UTC | 2026-11-10 14:12 | blocked | none: "Stable: gemini-2.5-flash-image" and latest update October 2025 on both |

The new host existed in parallel before the move; the archive has 200 copies of aistudio.google.com/docs/pricing from 2026-09-02. Whether the two hosts differed before 2026-11-03 was not checked (G-13).

### Findings: response to the six scope items

| # | Finding | Answer | Evidence (key wording quoted, rest paraphrased) | Source URL | vis. date | Accessed (UTC) | Read |
|---|---|---|---|---|---|---|---|
| 1 | A2 FND-1 (Major): Google pricing | FIXED; batch for 3.1 Flash and 3 Pro depends on the host (C-12) | **Both hosts:** Nano Banana 2.1 image output USD 30 per 1M tokens (Standard), 15 (Batch); 1K = 1,120 tokens = 0.0336, 2K = 1,680 = 0.0504, 4K = 3,780 = 0.113; batch 0.0168 / 0.0252 / 0.0567. Flash Lite: USD 30 per 1M (Standard), 15 (Batch); 1K only, 0.0336 / 0.0168. 3.1 Flash Image standard 0.045/0.067/0.101/0.151 (USD 60 per 1M); 3 Pro Image standard 0.134 (1K–2K) / 0.24 (4K) (USD 120 per 1M). No Imagen. Free tier "Not available" for all image models. **Old host only (last copy):** 3.1 Flash Image Batch: USD 30 per 1M image tokens, 0.022 / 0.034 / 0.050 / 0.076; 3 Pro Image Batch and Flex 0.067 (1K/2K) / 0.12 (4K); Priority USD 216 per 1M image tokens. **New host:** a Standard tab only for 3.1 Flash and 3 Pro (Markdown source lists tab "Standard" only). | new: https://aistudio.google.com/docs/pricing (+ …/pricing.md) ; old: https://web.archive.org/web/20261102112127id_/https://ai.google.dev/gemini-api/docs/pricing | new n/s; old "Last updated 2026-10-30 UTC" | new 2026-11-14 ≈19:10, 2026-11-15 ≈07:53; old copy ≈07:51 | R / A |
| 2a | A2 FND-4 (Minor): pricing-page date | FIXED (per host) | New host: no update date in the page, its Markdown or meta tags (n/s). Old host: last copy "Last updated 2026-10-30 UTC"; the A1 saw "2026-10-27 UTC" (C-14). r2's "2026-06-02" is withdrawn. | as #1 | as stated | as #1 | R / A |
| 2b | A1 FND-11 (Minor): Gemini 2.5 Flash Image status | FIXED: deprecated; shutdown date unresolved (C-11) | **Old-host pricing, versions "Last updated" 2026-10-19/-26/-27 UTC** (archived 20261020110559, 20261026205500, 20261027161452, 20261028215334): the model "is deprecated and will be shut down on October 2, 2026", migrate to 3.1 Flash Image or 3.1 Flash Lite Image. **Old-host pricing from "Last updated 2026-10-28 UTC"** (archived 20261029194256, 20261030105734; 2026-10-30 version archived 20261031090914 and 20261102112127) **and new-host pricing (live):** "deprecated and will be shut down on March 15, 2027", migrate to 3.1 Flash Lite Image. **Deprecations (both hosts; old copies "2026-10-12" and "2026-10-22"):** released October 2, 2025, shutdown March 15, 2027, replacement Flash Lite; listed dates are the "earliest possible dates". **Model page (both hosts):** "Stable: gemini-2.5-flash-image", latest update October 2025, no notice. **Guide:** new "The legacy model of the Nano Banana series"; old "The legacy pioneer of the Nano Banana series". **Release notes (new host):** 2025-10-02 GA; no deprecation entry for the stable model. | new: …/docs/pricing ; …/docs/deprecations(.md) ; …/docs/models/gemini-2.5-flash-image(.md) ; …/docs/image-generation ; …/docs/changelog — old: archive URLs as listed (…/gemini-api/docs/pricing, …/deprecations, …/image-generation) | new n/s; old as stated | new 2026-11-14 ≈19:12–19:18 and 2026-11-15 ≈07:53–07:55; old copies 2026-11-15 ≈07:50–07:53 | R / A |
| 3 | A2 FND-3 (Minor): Gemini authentication | FIXED (both hosts agree) | Standard keys tie requests to a Cloud project for billing and quota and don't identify the caller. Authorization keys are bound to a Google Cloud service account, run under its identity, are restricted to the Gemini API by default, and get fast leaked-key enforcement. "Starting May 28, 2026" new AI Studio keys are auth keys. "The Gemini API rejects requests from unrestricted standard keys"; restricted standard keys keep working. Dormant unrestricted keys are blocked from May 7, 2026. Cloud-console keys must be bound to a service account. | new: https://aistudio.google.com/docs/api-key ; old: https://web.archive.org/web/20261030201846id_/https://ai.google.dev/gemini-api/docs/api-key | new n/s; old "Last updated 2026-10-27 UTC" | new 2026-11-14 ≈19:20; old copy 2026-11-15 ≈07:52 | R / A |
| 4 | A2 FND-2 (Minor): OpenAI Service Terms date | FIXED; wording unchanged (date confirmed by cross-check before F-0038 changes) | https://openai.com/en-US/policies/service-terms/ lands on https://openai.com/policies/service-terms/: "Updated: November 13, 2026". The en-GB redirect (2026-11-14) showed "13 November 2026". §1(a) (indemnity, exclusions (i)–(vi), documented-use sentence) and §1(b) Prompt-to-Voice (indemnity excluded) are identical in the archived copies of 2026-10-21 ("Updated: October 16, 2026") and 2026-11-11 ("Updated: November 10, 2026"). The A1's "October 16, 2026" read matches the earlier version (C-15). | https://openai.com/policies/service-terms/ ; https://openai.com/en-GB/policies/service-terms/ ; https://web.archive.org/web/20261021154355/https://openai.com/policies/service-terms/ ; https://web.archive.org/web/20261111102539/https://openai.com/policies/service-terms/ | 2026-11-13 (current); 2026-10-16 and 2026-11-10 (archived) | 2026-11-15 ≈07:55; 2026-11-14 ≈19:21–19:25 | R / A |
| 5 | A2 FND-5 (Note) + A1 FND-12 (Minor): Stability licence | FIXED | **FAQ:** commercial use of API outputs allowed "as long as the output doesn't violate anyone's copyright"; see the Terms. faq.md returns the same text (HTTP 200, text/markdown). **Terms §11:** the user indemnifies, defends and holds harmless the "Stability Parties" for (A) use of the Services, (B) breach of the Terms or AUP, (C) products or services made available with them, and (D) "Inputs, Outputs, or other data provided or generated by you". The Terms never use "stock" or "commercial". | https://docs.stability.ai/faq ; https://docs.stability.ai/faq.md ; https://stability.ai/terms-of-service | FAQ n/s; Terms "Effective: September 30, 2026" | 2026-11-14 ≈19:26–19:33 | R |
| 6a | A1 FND-13 (Minor): GPT-Image-2.5 SVG/GIF | FIXED | The guide says both GPT-Image-2.6 models support SVG and animated GIF output through the Image API. Neither the 2.5 Flare page nor the guide states 2.5 support either way. Comparison cell: "svg/gif not stated for 2.5". | https://developers.openai.com/api/docs/guides/image-generation ; https://developers.openai.com/api/docs/models/gpt-image-2.5-flare | n/s | 2026-11-14 ≈19:29 | R |
| 6b | A1 FND-14 (Minor): native-resolution basis | FIXED | Basis stated per row (native-resolution table). Google figures come from the guide's preset tables (the old-host copy has the same cells, per the A1). OpenAI, BFL and Stability bounds are from r2 S2/S12/S15 (A2 CONFIRMED); BFL's custom minimum is derived. | https://aistudio.google.com/docs/image-generation ; S2, S12, S15 sources | n/s | 2026-11-14 ≈19:17 | R (Google) / U + derived |

### Replacement text for A-0003 r2 (changed items only; everything not listed is unchanged from r2)

**Answer item 2 (replaces):** Conditions: BFL takes a perpetual, irrevocable, non-exclusive, sublicensable, royalty-free licence to inputs and outputs (reproduce, distribute, modify, adapt, publicly display or perform, train). BFL and Stability forbid removing provenance marks. OpenAI's indemnity has six exclusions, including modified output. Google gives no indemnity and is for business use only. Stability: the user indemnifies Stability, including for Inputs and Outputs (Terms §11), and grants Stability a licence to Content to run the Services (§4(a)).

**Answer item 3 (replaces):** Native size, with basis: OpenAI 2.5/2.6 0.66–8.29 MP, the custom-size range (presets 1.05/1.57; experimental above 3.69). Google, preset tables only: Nano Banana 2.1 1.05–18.87; 3.1 Flash Image 0.13 or 0.26–18.87 (C-10); 3 Pro Image 1.05–17.20; Flash Lite 1K only; 2.5 Flash Image 1.02–1.05. BFL FLUX 3: 0.59 (smallest preset) to 16.82 (custom cap); custom minimum about 0.07, derived. Stability 0.97–1.5, fixed outputs (C-6).

**Answer item 6 (replaces):** Images per USD 100 (derived, standard): 164 (FLUX 3 Image 4K) to 20,000 (gpt-image-2 low non-square; shutdown 2027-02-10). Excluding deprecated models (gpt-image-2, Gemini 2.5 Flash Image, Gemini 3.1 Flash Image): 164–12,500 (FLUX 3 Klein 768²). Google standard: 416 (3 Pro 4K) to 2,976 (Nano Banana 2.1 1K, Flash Lite 1K). Google batch: 833 to 5,952 on displayed prices. 3.1 Flash and 3 Pro batch were displayed only on the old host; the 50% derived values sit within the same range (C-12). OpenAI 2.6: the only figure is 4,050 (calculator example, no size or quality). Batch roughly doubles OpenAI and Google.

**L3 (replaces):** OpenAI Service Terms §1(a): indemnity against third-party IP claims over use or distribution of Output. Exclusions: (i) knew or should have known the Output was or was likely infringing; (ii) disabled, ignored or didn't use citation, filtering or safety features or restrictions; (iii) Output modified, transformed or combined with non-OpenAI products or services; (iv) lacked rights to the Input or fine-tuning files; (v) trademark or related claims from use in trade or commerce; (vi) Output from Third Party Offering content. Condition: API used as documented. §1(b) Prompt-to-Voice is outside the indemnity. | https://openai.com/policies/service-terms/ | upd 2026-11-13 (§1 identical in the 2026-10-16 and 2026-11-10 versions, archived; C-15) | R / A | H

**L14 (replaces):** Stability Terms §3(b): no using the Services or Outputs to build models that compete with Stability's; no selling, reselling, sublicensing or distributing the Services, Software or API (end users may use functionality through your own product); no representing an Output as human-generated; no knowingly removing watermarks, content credentials or provenance information. §4(c): Content may be used to improve and develop the Services, with an opt-out from training on Inputs and Outputs. §11: "AS IS", warranties disclaimed. §11: the user indemnifies the Stability Parties, including for "(D) Inputs, Outputs, or other data provided or generated by you". | https://stability.ai/terms-of-service | eff. 2026-09-30 | R | H

**L15 (replaces):** Stability FAQ: API outputs may be used commercially "as long as the output doesn't violate anyone's copyright". | https://docs.stability.ai/faq (also …/faq.md) | n/s | R | H

**L17 (new; orchestrator to confirm under F-0050, A1 FND-9):** Stability Terms §4(a): the user keeps ownership of submitted Content and grants Stability a non-exclusive, worldwide, royalty-free licence to host, use, reproduce, process, transmit, display and adapt it as needed to provide, maintain, secure and support the Services and to comply with law. | https://stability.ai/terms-of-service | eff. 2026-09-30 | R | H

**S7 (replaces):** Google image models and status:
- gemini-nano-banana-2.1: GA 2026-10-06, "Stable", no shutdown date.
- gemini-3.1-flash-lite-image: GA 2026-06-30, stable, no shutdown date.
- gemini-3.1-flash-image: released 2026-05-28. Release notes of 2026-10-06 call it deprecated (no shutdown date; migrate to 2.1). The new-host guide calls it "previous-generation" and recommends 2.1 for new projects. The model page still says "Stable" (C-13).
- gemini-3-pro-image: released 2026-05-28, stable, no shutdown date.
- gemini-2.5-flash-image: deprecated; shutdown date unresolved, March 15, 2027 vs October 2, 2026 (C-11).
- Imagen GA models: shut down 2026-08-17.

Sources: https://aistudio.google.com/docs/deprecations(.md) ; …/docs/changelog ; …/docs/models/<id>(.md) ; …/docs/image-generation ; old-host copies per the two-host table | new n/s | R / A | H (dates) / M (status)

**S8 (replaces):** Google sizes (preset tables; no custom sizes documented):
- Nano Banana 2.1: 14 ratios from 1:8 to 8:1 at 1K, 2K and 4K (1:1 = 1024², 2048², 4096²; 3:2 at 4K 5056×3392; 1:8 at 4K 1536×12288).
- 3.1 Flash Image: the same plus a 512 px tier (1:1 = 512²); its 21:9 cell is printed 792×168 (C-10).
- 3 Pro Image: 10 ratios, 1K–4K; largest 4800×3584 (17.20 MP).
- 2.5 Flash Image: 10 ratios at about 1 MP (864×1184 to 1024²), 1,290 tokens.
- Flash Lite: 1K; no per-ratio table.

| https://aistudio.google.com/docs/image-generation (the old-host copy "Last updated 2026-10-26 UTC" has the same cells per the A1) | n/s | R | H

**A3 (replaces):** Google auth: key in the x-goog-api-key header or the GEMINI_API_KEY / GOOGLE_API_KEY variables (GOOGLE_API_KEY wins if both are set); keep keys server-side; restrict by API and IP. Two key types: standard keys (project-bound, no caller identity) and authorization keys (bound to a service account, Gemini API only by default). New AI Studio keys are auth keys from 2026-05-28. Unrestricted standard keys are rejected; restricted standard keys still work. Dormant unrestricted keys are blocked from 2026-05-07. Cloud-console keys must be bound to a service account. | https://aistudio.google.com/docs/api-key (old host https://ai.google.dev/gemini-api/docs/api-key now redirects; last copy "Last updated 2026-10-27 UTC", same text) | new n/s | R / A | H

**P3 (replaces):** Google 3.1 Flash Image, standard (both hosts): USD 60 per 1M image tokens; per image 0.5K (747 tokens) 0.045, 1K (1,120) 0.067, 2K (1,680) 0.101, 4K (2,520) 0.151. Batch is host-dependent (C-12): the old host (last copy, 2026-10-30 version) shows USD 30 per 1M image tokens, per image 0.022 / 0.034 / 0.050 / 0.076. The new host shows no Batch tab. The model page marks Batch API "supported". | new …/docs/pricing ; old archive 20261102112127 | new n/s; old 2026-10-30 | R / A | H (standard) / M (batch)

**P4 (replaces):** Google 3 Pro Image, standard (both hosts): USD 120 per 1M image tokens; 1K–2K (1,120 tokens) 0.134, 4K (2,000) 0.24; image input 560 tokens = 0.0011. Batch and Flex on the old host only: 0.067 (1K/2K) / 0.12 (4K); Priority USD 216 per 1M image tokens. The new host shows a Standard tab only (C-12). 2.5 Flash Image: standard 0.039 (1,290 tokens at USD 30 per 1M), batch and flex 0.0195, priority 0.0702 (both hosts); deprecated, shutdown date unresolved (C-11). Free tier "Not available" for every image model. | as P3 | as P3 | R / A | H / M

**P5 (replaces):** Google Nano Banana 2.1 (both hosts): image output USD 30 per 1M tokens (Standard), 15 (Batch); standard 1K 0.0336, 2K 0.0504, 4K 0.113 (1,120 / 1,680 / 3,780 tokens); batch 0.0168 / 0.0252 / 0.0567. 3.1 Flash Lite Image (both hosts): USD 30 / 15 per 1M; 1K only, 0.0336 / 0.0168. Imagen is not listed on either host. | as P3 | as P3 | R / A | H

**P9 (new):** Google Batch API: "50% of the standard cost" (pricing bullet: "priced at 50% of the standard interactive API cost for the equivalent model"); target turnaround 24 hours; for images "up to 24 hours". Same on both hosts. | https://aistudio.google.com/docs/batch-api ; old copy 20261101085642 ("Last updated 2026-09-17 UTC") | new n/s | R / A | H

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
| Stability Ultra / Core / SD3.5 | 0.97 | 1.5 | fixed outputs per ratio: endpoint pages vs help-centre table (C-6) |

Fit to agency minimums is still open (T-0001).

**§6 Neutral comparison table (replaces in full; unchanged rows copied from r2 with the basis label added):**
Derived: N = floor(100 ÷ p), where p is the published per-image USD. Exclusions as in r2. OpenAI 2.6: p = T_out × 30 ÷ 10⁶. Google batch where a host shows no price: p = 0.5 × the displayed standard p (P9), labelled "derived". Stability with upscaling: p = (generation credits + 2) × 0.01.

| API / model | Native MP (basis) | Formats | Size / quality | p (USD) | N | Batch N (batch p) | Licence notes | Provenance |
|---|---|---|---|---|---|---|---|---|
| OpenAI gpt-image-2.6 | 0.66–8.29 (custom range) | png, jpeg, webp, svg, gif | calculator example (823 tokens; size/quality not shown) | 0.02469 | 4,050 | 8,100 | owned/assigned; indemnity, 6 exclusions | C2PA + SynthID documented; not per model |
| ″ hypothetical T_out | | | 1,000 / 5,000 / 10,000 tokens | 0.03 / 0.15 / 0.30 | 3,333 / 666 / 333 | ×2 | | |
| OpenAI gpt-image-2.5 | 0.66–8.29 (custom range) | png, jpeg, webp; svg/gif not stated for 2.5 | no published example | n/a | n/a | n/a | as above | as above |
| OpenAI gpt-image-2 (shutdown 2027-02-10) | flexible | png, jpeg, webp | 1024² low/med/high | 0.006 / 0.053 / 0.211 | 16,666 / 1,886 / 473 | ≈×2 | as above | as above |
| ″ | | | 1536×1024 low/med/high | 0.005 / 0.041 / 0.165 | 20,000 / 2,439 / 606 | ≈×2 | | |
| Google Nano Banana 2.1 (stable) | 1.05–18.87 (presets) | jpeg listed; png in example (C-7) | 1K / 2K / 4K | 0.0336 / 0.0504 / 0.113 | 2,976 / 1,984 / 884 | 5,952 / 3,968 / 1,763 (0.0168 / 0.0252 / 0.0567; both hosts) | no ownership claim; business use; no indemnity | SynthID always |
| Google 3.1 Flash Lite Image (stable) | ≈1.05 (1K only) | as above | 1K | 0.0336 | 2,976 | 5,952 (0.0168; both hosts) | as above | SynthID |
| Google 3.1 Flash Image (deprecated, no shutdown date; C-13) | 0.13 or 0.26–18.87 (presets; C-10) | as above | 0.5K / 1K / 2K / 4K | 0.045 / 0.067 / 0.101 / 0.151 | 2,222 / 1,492 / 990 / 662 | old host: 4,545 / 2,941 / 2,000 / 1,315 (0.022 / 0.034 / 0.050 / 0.076); new host: none displayed; derived 50%: 4,444 / 2,985 / 1,980 / 1,324 (C-12) | as above | SynthID |
| Google 3 Pro Image (stable) | 1.05–17.20 (presets) | as above | 1K–2K / 4K | 0.134 / 0.24 | 746 / 416 | old host: 1,492 / 833 (0.067 / 0.12); new host: none displayed; derived 50%: same (C-12) | as above | SynthID |
| Google 2.5 Flash Image (deprecated; shutdown date unresolved: 2027-03-15 vs 2026-10-02, C-11) | 1.02–1.05 (presets) | as above | 1K | 0.039 | 2,564 | 5,128 (0.0195; both hosts) | as above | SynthID |
| BFL FLUX 3 Image | 0.59 smallest preset (custom ≈0.07, derived) – 16.82 custom cap | none published | 768² / 1K / 1.5K / 2K / 4K | 0.041 / 0.048 / 0.07 / 0.10 / 0.607 | 2,439 / 2,083 / 1,428 / 1,000 / 164 | n/a | developer owns; commercial use; broad licence-back | C2PA always; removal banned |
| BFL FLUX 3 Klein | as FLUX 3 Image (r2) | jpeg, png | same tiers | 0.008 / 0.009 / 0.011 / 0.014 / 0.036 | 12,500 / 11,111 / 9,090 / 7,142 / 2,777 | n/a | as above | as above |
| BFL FLUX.2 [pro] | max not stated (min 64 px per side) | jpeg, png, webp | 1 MP / 4 MP | 0.03 / 0.075 | 3,333 / 1,333 | n/a | as above | as above |
| Stability Ultra / Core | 1.0 / 1.5 (fixed; C-6) | png, jpeg, webp | fixed | 0.08 / 0.03 | 1,250 / 3,333 | n/a | assigned; commercial use per FAQ; training opt-out; user indemnifies incl. Inputs/Outputs | C2PA (2024–25 source); removal banned |
| Stability SD3.5 Large / Turbo / Medium / Flash | 1.0 (fixed) | png, jpeg, webp | fixed | 0.065 / 0.04 / 0.035 / 0.025 | 1,538 / 2,500 / 2,857 / 4,000 | n/a | as above | as above |
| Stability Ultra or SD3.5 Flash + Fast Upscaler (illustrative; upscaling modifies output) | up to 16 | png, jpeg, webp | 1 MP input | 0.10 / 0.045 | 1,000 / 2,222 | n/a | as above | see implication 2 |

Core's 1.5 MP exceeds the upscaler's 1,048,576 px input limit (derived), so Core isn't combined. Rate limits: S4–S5, S11, S14, S18. Auth: A1–A6, with A3 replaced above.

**Arithmetic check.** Token × rate reproduces the Google figures: 1,120 × 30 = 0.0336; 1,680 × 30 = 0.0504; 3,780 × 30 = 0.1134 (0.113); × 15 = 0.0168 / 0.0252 / 0.0567; 747 × 60 = 0.0448 (0.045); 2,520 × 60 = 0.1512 (0.151); old-host 3.1 Flash batch at 30 per 1M: 747 → 0.0224 (0.022), 1,120 → 0.0336 (0.034), 1,680 → 0.0504 (0.050), 2,520 → 0.0756 (0.076); 1,120 × 120 = 0.1344 (0.134); 2,000 × 120 = 0.24; 1,290 × 30 = 0.0387 (0.039). Every N was recomputed with exact decimal floor(100 ÷ p). The old-host and derived 3.1 Flash batch N differ only because the old host rounds p to three decimals.

### Contradictions and gaps (changed or new; C-3 to C-8, O-1, G-1 to G-4 and G-6 to G-10 unchanged from r2)
- **C-1 (restated, Google pricing page).** The old host https://ai.google.dev/gemini-api/docs/pricing served the page until at least 2026-11-02 (last archive 200; "Last updated 2026-10-30 UTC"). The archive captured a 301 from 2026-11-03. In the built-in browser every old-host URL redirects to https://aistudio.google.com/docs/pricing, which shows no date. Earlier reads saw different versions: r2 ("upd 2026-06-02", Imagen listed, no 2.1 or Lite); A1 r2 and A1 r1 ("Last updated 2026-10-27 UTC", October 2, 2026); A2 (no date). That these differences come from versions and the host move is interpretation. The rate-limits page (both hosts) still names "Gemini 3.1 Flash Image Preview", "Gemini 3 Pro Image Preview" and "Gemini 2.5 Flash Image Preview" in its Batch enqueued-tokens table, models the deprecations page lists as shut down, and omits Nano Banana 2.1.
- **C-9 (Nano Banana 2.1 at 4K).** Pricing: 3,780 tokens = 0.113. Guide resolution table: 2,520 tokens (0.0756 at USD 30 per 1M, derived). The comparison uses the pricing figure.
- **C-10 (guide table).** The 3.1 Flash Image 512-tier 21:9 cell is printed 792×168, an aspect of about 4.7:1 (derived). Google minimum is 0.13 MP as printed or 0.26 MP otherwise.
- **C-11 (2.5 Flash Image shutdown date; restated per A1 FND-1).** Two dates published by Google:
  - October 2, 2026: old-host pricing versions "Last updated" 2026-10-19, -26 and -27 UTC, migrating to 3.1 Flash Image or Flash Lite. This is the date the A1 read on 2026-11-14 via its tool. It has already passed.
  - March 15, 2027: old-host pricing from the 2026-10-28 version; old-host deprecations versions of 2026-10-12 and 2026-10-22; new-host pricing and deprecations live on 2026-11-14 and 2026-11-15, migrating to Flash Lite only.
  - The deprecations page calls listed dates "earliest possible". Model pages on both hosts say "Stable" with no notice; the guide says "legacy model" (new) or "legacy pioneer" (old); release notes carry no deprecation entry for the stable model.
  - Not resolved. Rows are flagged "shutdown date unresolved".
- **C-12 (Google batch, by host; restated per A1 FND-2).**
  - 3.1 Flash Image: old host Standard + Batch (0.022/0.034/0.050/0.076); new host Standard only.
  - 3 Pro Image: old host Standard + Batch + Flex (0.067/0.12) + Priority (USD 216 per 1M); new host Standard only.
  - Model pages (new host) mark Batch "supported" and Flex/Priority "not-supported" for 3.1 Flash, 3 Pro and 2.5 Flash. Yet the pricing pages show Flex/Priority for 2.5 Flash (both hosts) and for 3 Pro (old host).
  - The Batch API page says batch is billed at 50% of standard.
- **C-13 (3.1 Flash Image status).** Release notes 2026-10-06: deprecated, no shutdown date. Deprecations page: among current models, "No shutdown date announced", replacement 2.1. Model page: "Stable", no notice. New-host guide: "previous-generation", recommends 2.1. Pricing: no warning.
- **C-14 (new, old host by client).** On 2026-11-14 the A1's summarising tool received old-host content (dates 2026-10-27 for pricing, 2026-10-28 for changelog and rate limits). The built-in browser was redirected for every old-host URL on 2026-11-14 and 2026-11-15. The archive's last old-host copies carry other dates (pricing 2026-10-30, changelog 2026-10-30, rate limits 2026-10-26). A cached copy on the tool side is a possible explanation (interpretation).
- **C-15 (new, OpenAI date by client).** Browser, all locales tried: "November 13, 2026". A1 tool: "October 16, 2026", which matches the archived version before 2026-11-10. §1 is the same in all three versions.
- **G-5 (restated).** Google IPM is only in AI Studio. Closed: 2.1/Lite prices; 3 Pro 4K sizes. Open: Flash Lite per-ratio table; batch for 3.1 Flash and 3 Pro on the new host (C-12).
- **G-11.** OpenAI Service Terms changed on 2026-11-10 and 2026-11-13 without touching §1; other changes not established (out of scope).
- **G-12 (restated).** New-host Google pages show no dates. Old-host dates come only from archived copies (two-host table).
- **G-13 (new).** The two hosts ran in parallel from at least 2026-09-02. Whether their content differed before 2026-11-03 was not checked.

### Implications (options; impact level)
- **3 (replaces), indemnity (S).** OpenAI indemnifies, with exclusions. Google, BFL and Stability make the user indemnify the provider; Stability's §11 covers Inputs and Outputs.
- **7 (new), deprecated Google models (S).** 2.5 Flash Image (shutdown date unresolved, one of the two dates already past) and 3.1 Flash Image (deprecated, no date) are priced but on their way out. The Principal can read the Google rows with or without them.
- **8 (new), runtime auth design (I, possibly; DR-0021).** If Google is chosen, the repository secret must be an authorization key or a restricted standard key; an unrestricted standard key is rejected. Whether L5§6 or the manifest needs a rule is for the orchestrator.
- **9 (new), Google batch cost (S).** For 3.1 Flash and 3 Pro, batch cost can only be confirmed on the first billed run (C-12).
- **10 (new), docs on two hosts (I, possibly).** Google's docs move left dated old-host copies and undated new-host pages. Price facts (TTL 30 d) on the new host carry access time only. DR-0038 covers reading; whether L6§5.1 needs a rule for undated sources is for the orchestrator.

### Facts for register (affected keys only, one fact per row)
All rows UNVERIFIED pending the OpenAI cross-check (P-RES§5, AM-0006). Verified by RES on 2026-11-14 and 2026-11-15 in the built-in browser. TTL per L6§5.2. Per DR-0036/DR-0038, each row cites the URL read, notes the other host and gives the date per host.

Host shorthand used in the source cells:
- **NH** = https://aistudio.google.com/docs/…, no date shown.
- **OH** = https://ai.google.dev/gemini-api/docs/…. It now redirects to NH; the date given is from the last archived copy listed in the two-host table.

**F-0043 · PS-TOOL-SPEC-gemini (scope: Gemini API · TTL 180 d)**

| F-? | Statement | Source (URL read · other host · dates · accessed UTC) | Read | Change |
|---|---|---|---|---|
| T7-01 | gemini-nano-banana-2.1 is GA (2026-10-06), "Stable", no shutdown date announced. | NH deprecations(.md), changelog, models/gemini-nano-banana-2.1(.md) · 2026-11-14 ≈19:14–19:19, 2026-11-15 ≈07:54 · OH deprecations 2026-10-22 | R | detail added |
| T7-02a | gemini-3.1-flash-lite-image is GA (2026-06-30), stable, no shutdown date. | NH deprecations, changelog, model page · as T7-01 | R | split (A1 FND-8) |
| T7-02b | gemini-3.1-flash-lite-image is priced at 1K only. | NH pricing(.md) · 2026-11-15 ≈07:53 · OH pricing (2026-10-30 copy) same | R / A | split |
| T7-03 | gemini-3.1-flash-image (released 2026-05-28) was declared deprecated in the release notes of 2026-10-06 (no shutdown date; replacement 2.1). The deprecations page shows "No shutdown date announced"; the model page says "Stable" (C-13). | NH changelog, deprecations, models/gemini-3.1-flash-image.md · 2026-11-14 ≈19:18, 2026-11-15 ≈07:54 · OH deprecations 2026-10-22 (same row) | R / A | corrected (r2: "previous generation") |
| T7-04 | gemini-3-pro-image (released 2026-05-28) is stable, no shutdown date. | NH deprecations ; models/gemini-3-pro-image · as T7-01 | R | detail added |
| T7-05 | gemini-2.5-flash-image is deprecated; replacement gemini-3.1-flash-lite-image. **Shutdown date unresolved (C-11):** March 15, 2027 (NH pricing and deprecations; OH pricing from the 2026-10-28 version; OH deprecations) vs October 2, 2026 (OH pricing versions 2026-10-19 to 2026-10-27). | NH pricing, deprecations · 2026-11-15 ≈07:53–07:54 · OH pricing archives 20261027161452 ("2026-10-27") and 20261029194256 ("2026-10-28"), OH deprecations 2026-10-22 · read ≈07:50–07:53 | R / A | corrected (flagged unresolved) |
| T7-05b | The gemini-2.5-flash-image model page lists "Stable: gemini-2.5-flash-image" with no deprecation notice; the guide calls it "The legacy model of the Nano Banana series" (NH) or "The legacy pioneer of the Nano Banana series" (OH). | NH models/gemini-2.5-flash-image.md, image-generation · 2026-11-15 ≈07:54–07:55 · OH model page 2026-09-03, OH guide 2026-10-26 | R / A | new (A1 FND-4) |
| T7-06 | Imagen GA models (imagen-4.0 generate, ultra, fast) were shut down 2026-08-17; replacement gemini-nano-banana-2.1. | NH deprecations.md · 2026-11-15 ≈07:54 | R | detail added |
| T7-07a | Nano Banana 2.1: 14 aspect ratios from 1:8 to 8:1 at 1K, 2K and 4K (1:1 = 1024², 2048², 4096²; 3:2 at 4K 5056×3392; 1:8 at 4K 1536×12288); preset sizes only. | NH image-generation · 2026-11-14 ≈19:17 · OH guide 2026-10-26 (same cells per the A1) | R | split |
| T7-07b | 3.1 Flash Image: the same 14 ratios at 1K, 2K and 4K. | same | R | split |
| T7-08 | 3.1 Flash Image adds a 512 px tier (1:1 = 512², 747 tokens); its 21:9 cell is printed 792×168 (C-10). | same | R | detail added |
| T7-09 | 3 Pro Image: 10 aspect ratios at 1K–4K; largest 4800×3584 / 3584×4800 (17.20 MP). | same | R | corrected (r2: 4K non-square not read) |
| T7-10 | 2.5 Flash Image: 10 aspect ratios at about 1 MP (864×1184 to 1024×1024), 1,290 tokens per image. | same | R | detail added |
| T7-11 | Output format: API references list only image/jpeg; the guide's REST example asks for image/png (C-7). | https://ai.google.dev/api/interactions-api (upd 2026-10-28 when read in r2) ; https://ai.google.dev/api/generate-content (n/s) ; https://ai.google.dev/gemini-api/docs/image-generation (2026-10-26) · accessed 2026-11-14 (r2) · current NH equivalents not re-read | U (read via summary; A2 CONFIRMED) | unchanged; URLs added (A1 FND-6) |
| T7-12 | Image models bill thinking at the text-output rate shown as "text and thinking" (e.g. 2.1 USD 7.50 per 1M, 3.1 Flash USD 3 per 1M). The NH guide says interim "thought images" are not charged. | NH pricing.md · 2026-11-15 ≈07:53 ; NH image-generation · ≈07:54 · OH pricing 2026-10-30 (same rates) | R / A | restated and raw-read (A1 FND-6) |
| T7-13 | Batch API: "The target turnaround time is 24 hours"; for image generation "a turnaround of up to 24 hours". | NH batch-api · 2026-11-15 ≈07:55 · OH copy 20261101085642 ("2026-09-17"), same sentences | R / A | relabelled (A1 FND-7) |
| T7-14 | Rate limits apply per project; image models have IPM; active limits are shown in AI Studio. | https://ai.google.dev/gemini-api/docs/rate-limits (upd 2026-10-28 when read in r2; last OH copy "2026-10-26") · NH https://aistudio.google.com/docs/rate-limits (n/s; IPM sentence read 2026-11-14 ≈19:30) | U / R in part | unchanged; URLs added |
| T7-46 | Tier 1 = billing account linked (spend cap USD 250). | https://ai.google.dev/gemini-api/docs/rate-limits (r2 S11) | U (A2 CONFIRMED) | carried over (A1 FND-7) |
| T7-15 | API key goes in the x-goog-api-key header or the GEMINI_API_KEY / GOOGLE_API_KEY variables (GOOGLE_API_KEY wins if both are set). | NH api-key · 2026-11-14 ≈19:20 · OH copy 20261030201846 ("2026-10-27") | R / A | unchanged; detail added |
| T7-16 | Two key types: standard keys (tied to a Cloud project; don't identify the caller) and authorization keys (bound to a Google Cloud service account; Gemini API only by default; fast leaked-key enforcement). | same | R / A | new (A2 FND-3) |
| T7-17 | From 2026-05-28, all new API keys created in Google AI Studio are authorization keys. | same | R / A | new |
| T7-18 | The Gemini API rejects requests from unrestricted standard keys; standard keys with explicit restrictions keep working. | same | R / A | new |
| T7-19 | From 2026-05-07, unrestricted keys that have been dormant for an extended period are blocked. | NH api-key · 2026-11-14 ≈19:20 | R | new |
| T7-20 | A Gemini API key created in the Google Cloud console must be bound to a service account. | same | R | new |

**F-0044 · PS-TOOL-PRICE-gemini (scope: Gemini API, paid tier · TTL 30 d)**. URL read: https://aistudio.google.com/docs/pricing (+ …/pricing.md), n/s, accessed 2026-11-14 ≈19:10 and 2026-11-15 ≈07:53 (R). Other host: https://ai.google.dev/gemini-api/docs/pricing now redirects; last copy https://web.archive.org/web/20261102112127id_/https://ai.google.dev/gemini-api/docs/pricing, "Last updated 2026-10-30 UTC", read 2026-11-15 ≈07:51 (A).

| F-? | Statement | Hosts | Change |
|---|---|---|---|
| T7-21 | Nano Banana 2.1 Standard: image output USD 30 per 1M tokens; per image 1K (1,120 tokens) 0.0336, 2K (1,680) 0.0504, 4K (3,780) 0.113. | both | new (A2 FND-1) |
| T7-22 | Nano Banana 2.1 Batch: image output USD 15 per 1M tokens; per image 1K 0.0168, 2K 0.0252, 4K 0.0567. | both | new |
| T7-23 | 3.1 Flash Lite Image Standard: image output USD 30 per 1M tokens; 1K (1,120 tokens) 0.0336 per image. | both | new |
| T7-24 | 3.1 Flash Lite Image Batch: image output USD 15 per 1M tokens; 1K 0.0168 per image. | both | new |
| T7-25 | 3.1 Flash Image Standard: image output USD 60 per 1M tokens; per image 0.5K (747 tokens) 0.045, 1K (1,120) 0.067, 2K (1,680) 0.101, 4K (2,520) 0.151. | both | unchanged; raw-read |
| T7-26a | 3.1 Flash Image Batch: OH shows image output USD 30 per 1M tokens, per image 0.022 / 0.034 / 0.050 / 0.076 (0.5K/1K/2K/4K); NH shows a Standard tab only (C-12). | host-dependent | split; "host-dependent", not "corrected" (A1 FND-2) |
| T7-26b | 3 Pro Image Batch: OH shows 0.067 per 1K/2K image and 0.12 per 4K image (Flex identical; Priority USD 216 per 1M image tokens); NH shows a Standard tab only (C-12). | host-dependent | split |
| T7-27 | 3 Pro Image Standard: image output USD 120 per 1M tokens; 1K–2K (1,120 tokens) 0.134, 4K (2,000) 0.24; image input 560 tokens = 0.0011. | both | unchanged; detail added |
| T7-28a | 2.5 Flash Image prices: Standard 0.039 per image (1,290 tokens at USD 30 per 1M); Batch 0.0195; Flex 0.0195; Priority 0.0702. | both | split; unchanged prices |
| T7-28b | The 2.5 Flash Image pricing section carries a deprecation warning. Current versions on both hosts say shutdown March 15, 2027; OH versions up to "Last updated 2026-10-27 UTC" said October 2, 2026 (C-11). | version-dependent | split; flagged unresolved |
| T7-29 | None of the five image models has a free tier ("Not available" in the Free Tier column). | both | unchanged |
| T7-30 | The pricing page no longer lists Imagen. | both (OH from at least the 2026-10-30 version) | corrected (r2: "Imagen 4 still listed") |
| T7-31 | Pricing page date: NH shows none; OH last copy "Last updated 2026-10-30 UTC" (the A1 saw "2026-10-27 UTC" via its tool, C-14). | host-dependent | corrected (r2's "2026-06-02" withdrawn) |
| T7-32 | Batch API usage is billed at 50% of the standard interactive cost for the equivalent model. Source: NH https://aistudio.google.com/docs/batch-api (n/s, 2026-11-15 ≈07:55, R); OH copy 20261101085642 ("2026-09-17", A). | both | new |

**F-0050 · PS-TOOL-LIC-stability (scope: Stability AI API · TTL 90 d)**. Source for T7-33 to T7-42 and T7-45: https://stability.ai/terms-of-service · "Effective: September 30, 2026" · accessed 2026-11-14 ≈19:26–19:33 UTC · R.

| F-? | Statement | Change |
|---|---|---|
| T7-33 | As between user and Stability, the user keeps ownership of Content they submit (§4(a)). | unchanged; raw-read |
| T7-34 | Subject to compliance with the Terms, Stability assigns the user all its right, title and interest "(if any)" in the Outputs; as between them, the user owns the Output where law permits (§4(a)). | unchanged; raw-read |
| T7-35 | Different users may get similar results; the assignment covers only the user's own Outputs (§4(a)). | unchanged |
| T7-36 | The user grants Stability a non-exclusive, worldwide, royalty-free licence to host, use, reproduce, process, transmit, display and adapt Content as needed to provide, maintain, secure and support the Services and to comply with law (§4(a)). | new (orchestrator to confirm, A1 FND-9) |
| T7-37 | Stability may use Content to improve and develop the Services; the user can opt out of training on Inputs and Outputs (§4(c)). | unchanged |
| T7-38 | No using the Services or Outputs to develop, train or improve a model that competes with Stability's, unless approved in writing (§3(b)). | unchanged (raw-read by RES; not by A1) |
| T7-39 | No selling, reselling, sublicensing or distributing the Services, Software or API; end users may use functionality through the user's own product (§3(b)). | unchanged; detail added (raw-read by RES; not by A1) |
| T7-40 | No representing an Output as human-generated, and no knowingly removing, obscuring, disabling or circumventing Stability's watermarks, content credentials or provenance information (§3(b)). | unchanged (raw-read by RES; not by A1) |
| T7-41 | Services and Inputs/Outputs are provided "AS IS"; warranties, including non-infringement, are disclaimed (§11). | unchanged |
| T7-42 | The user indemnifies, defends and holds harmless the Stability Parties against liabilities from (A) use of the Services, (B) breach of the Terms or AUP, (C) products or services made available with the Services, and (D) Inputs, Outputs or other data provided or generated by the user. Stability may control the defence (§11). | new (A1 r2 FND-12) |
| T7-43 | API outputs may be used commercially "as long as the output doesn't violate anyone's copyright". Source: https://docs.stability.ai/faq (also …/faq.md) · n/s · 2026-11-14 ≈19:27 · R. | source corrected (A2 FND-5) |
| T7-44a | The licence page offers the Community licence to those with under USD 1M annual revenue, to deploy models "in your environment". Source: https://stability.ai/license · n/s · 2026-11-14 ≈19:28 · R. | split (A1 FND-8) |
| T7-44b | The licence page offers the Enterprise licence to "API providers" and businesses above USD 1M. Reading the Community threshold as not applying to the hosted API is interpretation. Source as T7-44a. | split |
| T7-45 | The Terms do not mention stock licensing (no occurrence of "stock" or "commercial"). | unchanged |

**F-0038 · PS-TOOL-LIC-openai (VERIFIED; report only, per the brief).** The current page shows "Updated: November 13, 2026" (default and en-US URLs, 2026-11-15; en-GB, 2026-11-14). §1(a) is unchanged against the archived 2026-10-16 and 2026-11-10 versions. Proposed register change, after the cross-check confirms the date (A1 FND-3): source date only. The statement is unchanged.

**F-0039 (VERIFIED; no change proposed).** The statement already reads "svg (n=1) and gif (2.6)". The note [A1 r2 FND-13] can be closed by the comparison-row fix.

### Open questions
1. Is Nano Banana 2.1 4K billed at 3,780 or 2,520 tokens (C-9)? Measure on the first run.
2. Batch billing for 3.1 Flash and 3 Pro (C-12): measure on the first billed run, or watch both hosts.
3. Which 2.5 Flash Image shutdown date holds (C-11)? Watch the release notes and deprecations page.
4. Questions 1–5 from r2 remain open (see r2).

**criteria:**
1. Met. All six scope items answered FIXED, none CONTESTED. Each has source URLs, key wording quoted, visible date per host (or n/s) and access date and time in UTC (findings table, rows 1–6b; two-host table). Item 2b records both shutdown dates.
2. Met. Standard and batch prices with N for every listed Google image model and resolution: 2.1 (3), Lite (1), 3.1 Flash (4), 3 Pro (2), 2.5 Flash (1). Batch for 3.1 Flash and 3 Pro is shown per host (old host displayed, new host none) with derived 50% figures beside them (C-12).
3. Met. F-0043 rows T7-01 to T7-20 plus T7-05b and T7-46; F-0044 rows T7-21 to T7-32; F-0050 rows T7-33 to T7-45. One fact per row (FND-8 splits done). Raw-read except T7-11 and T7-46 (U) and part of T7-14.
4. Met. C-1 and C-9 to C-15; G-5 and G-11 to G-13; open questions.
5. Met. This block and the self-check below (AM-0001); no QBATCH needed.

self-check: P-RES§3 ✓ · L6 ✓ · scope ✓.
- Only providers' own pages are fact sources; web.archive.org is used only for archived copies of Google's and OpenAI's own pages.
- Both Google hosts are recorded per DR-0038. Contradictions are reported, not resolved. Interpretation is labelled.
- Derived figures are labelled. No provider is recommended. F-0038 is reported, not rewritten.
- Quotes are kept to short key phrases. Browser steps are as stated in the RECEIPT.

=== END RESEARCH ===

No QBATCH: every point above can be settled from governance (DR-0036, DR-0038, P-RES§3.3) or is a reported contradiction for the cross-check.
