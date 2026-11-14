<!-- artifact: PS-MAIN-A-0003 · task: PS-MAIN-T-0004 · revision: r2 (responds to AUDIT PS-MAIN-T-0004 r1 A1) · status: SUBMITTED (A1 re-audit) · filed by ORCH-PS-MAIN 2026-11-14 · producer: researcher (Claude Opus), same task chat -->

## Response to AUDIT PS-MAIN-T-0004 r1 A1 (all FIXED, none contested)

| FND | Sev. | Status | What changed |
|---|---|---|---|
| FND-1 | Major | FIXED | Endpoint-level references checked for output format. Stability Ultra/Core/SD3.5: png (default), jpeg, webp (Fast/Conservative upscalers too). BFL FLUX 3 Image: no format parameter (schema rejects extra fields), result type undocumented — 7 pages listed in G-6; FLUX 3 Klein jpeg (default)/png; FLUX.2 [pro] and FLUX 1.1 [pro] jpeg (default)/png/webp. Google: both API references list only image/jpeg, `imageConfig` has no format field, guide's REST example asks for image/png → C-7. New rows S9, S13, S16, S17; G-6/G-7 narrowed. |
| FND-2 | Minor | FIXED | L12, answer item 2, PS-TOOL-LIC-bfl give full §2(b) scope and purposes. |
| FND-3 | Minor | FIXED | L3 and PS-TOOL-LIC-openai list all six exclusions (incl. fine-tuning files in (iv), Third Party Offering content in (vi)) plus documented-use condition. |
| FND-4 | Minor | FIXED | Batch turnaround removed from A3; now in S10 citing the image-generation guide (re-read). |
| FND-5 | Minor | FIXED | Comparison row and P1 labelled 2.6 only; no 2.5 example; calculator doesn't estimate 2.5; HTML/Markdown discrepancy = C-8; example downgraded to L as per-image basis. |
| FND-6 | Minor | FIXED | Answer item 6: 164–20,000 incl. deprecated, 164–12,500 without; hypothetical rows excluded. Native-resolution table rebuilt with basis: OpenAI 0.66–8.29; Google 0.26–18.87; BFL 0.59–16.82; Stability 0.97–1.5 MP. |
| FND-7 | Minor | FIXED | L3§2.2 header; self-contained facts rows with URLs, dates, status; QBATCH separate. |
| FND-8 | Note | FIXED | Google pricing (2 segments) and image-generation guide (3 segments) re-opened; P3–P5, S7, S8, V2 confirmed; read markers (Q/Σ) on every row; OpenAI cross-check still required. |
| FND-9 | Note | FIXED | Google APIs Terms checked → new row L9: no Google indemnity; §9(c) business users indemnify Google; §5(b) licence to submitted content. |
| FND-10 | Note | FIXED | C-2 reclassified as observation O-1. |

New issues found while re-checking: Stability Core 1.5 MP vs ≈1 MP (C-6); OpenAI 823-token example only in the HTML guide (C-8); Google gives no indemnity and users indemnify Google (L9).

```
=== RESEARCH PS-MAIN-T-0004 ===
from: RES (Deep Research chat, task PS-MAIN-T-0004, revision r2)   to: ORCH-PS-MAIN
project: PS-MAIN   risk: R1
stamp: K@1.0.0 DC-PS@1.0.0 L2@1.0.0 L3@1.0.0 L4@1.0.0 L6@1.0.0 P-RES@1.0.0
refs: BRIEF PS-MAIN-T-0004 · PS-MAIN-A-0003 r1 · AUDIT PS-MAIN-T-0004 r1 A1 · DR-0003 · DR-0007 · DR-0008 · DR-0010 · DR-0011 · DR-0012
```

**Question:** Licence, spec, price and provenance facts for OpenAI's image API and three alternatives (Google Gemini API, Black Forest Labs (BFL) FLUX API, Stability AI API); images per month for USD 100.
**Decision informed:** the Principal's choice of generation API (DR-0007, DR-0008). Not a recommendation.

**Answer** · confidence: medium
1. Rights: all four leave outputs with the customer — OpenAI and Stability assign rights "if any"; BFL: developer owns; Google won't claim ownership. None mentions stock licensing; permission for stock is interpretation (escalated, DR-0010).
2. Conditions: BFL takes a perpetual, irrevocable, non-exclusive, sublicensable, royalty-free licence to inputs and outputs (reproduce, distribute, modify, adapt, publicly display/perform, train). BFL and Stability forbid removing provenance marks. OpenAI indemnity has six exclusions incl. modified output. Google: no indemnity; business use only.
3. Native size: OpenAI 0.66–8.29 MP (experimental above 3.69); Google 0.26–18.87 MP (16.8–17.2 at 4K for 1:1–16:9); BFL FLUX 3 0.59–16.82; Stability 0.97–1.5 (sources disagree on Core).
4. Formats: OpenAI png/jpeg/webp (+svg, gif); Stability png/jpeg/webp; BFL FLUX.2 [pro] jpeg/png/webp, FLUX 3 Klein jpeg/png, FLUX 3 Image none published; Google references list only image/jpeg but an example asks for png.
5. Price basis: OpenAI current models per token (USD 30 per 1M image output tokens), no per-image table; Google and BFL per image by resolution; Stability flat credits per image.
6. Images per USD 100 (derived, standard): 164 (FLUX 3 Image 4K) to 20,000 (gpt-image-2 low non-square; shutdown 2027-02-10); without deprecated/legacy 164–12,500 (FLUX 3 Klein 768²). OpenAI 2.6: only figure 4,050 from a calculator example with no size/quality. Batch roughly doubles OpenAI and Google.
7. Provenance: OpenAI documents C2PA + SynthID but not per model; Google SynthID always; BFL C2PA always; Stability C2PA per 2024–25 report only.

### Findings
Method: all sources accessed 2026-11-14; "pub/upd" as shown, "n/s" none shown. Read: every page via summarising fetch tool — **Q** = quoted fragments/cell text also returned and matching; **Σ** = summary only. Conf.: H explicit primary text; M partial/undated/derived; L interpretation/weak basis. Alternatives chosen by terms → native resolution → published per-image price; no further candidate (DR-0011 Q-3).

#### 1. PS-TOOL-LIC

| # | Claim (paraphrased) | Source | pub/upd | Read | Conf. |
|---|---|---|---|---|---|
| L1 | OpenAI Services Agreement (organisations using the API): customer owns Output where law allows; OpenAI assigns its rights "if any" (§4.1); customer solely responsible for use (§4.3). | https://cdn.openai.com/osa/openai-services-agreement.pdf | v.010126 | Q | M (HTML page didn't load; currency unconfirmed) |
| L2 | OpenAI: Output may not be unique (§4.4); no competing models except narrow exceptions (§3.3(e)); Usage Policies, Service Terms, Sharing & Publication Policy incorporated (§16.1); as-is, non-infringement disclaimed (§12.2). | same | v.010126 | Q | M |
| L3 | OpenAI Service Terms §1(a): indemnity against third-party IP claims over use/distribution of Output. Exclusions: (i) knew or should have known Output was/likely infringing; (ii) disabled, ignored or didn't use citation, filtering or safety features/restrictions; (iii) Output modified, transformed or combined with non-OpenAI products/services; (iv) lacked rights to Input or fine-tuning files; (v) trademark/related claims from use in trade or commerce; (vi) Output from Third Party Offering content. Condition: API used as documented. | https://openai.com/policies/service-terms/ | upd 2026-10-16 | Σ | H |
| L4 | OpenAI Usage Policies ban likeness without consent where authenticity could be confused, IP infringement, deception/impersonation. Effective 2026-11-20 (changelog 2026-10-21); 2025-10-29 version applies until then (DR-0010; not re-read). | https://openai.com/policies/usage-policies/ | eff. 2026-11-20 | Q | H |
| L5 | OpenAI Sharing & Publication Policy: unmistakable AI disclosure for social media, livestreams, demos; nothing on images or stock. | https://openai.com/policies/sharing-publication-policy/ | n/s | Q | M |
| L6 | OpenAI: customer content not used to develop/improve services without explicit agreement (§4.2). | PDF as L1 | v.010126 | Σ | M |
| L7 | Google Gemini API Additional Terms: won't claim ownership; may generate same/similar for others; no competing models; professional/business use only; 18+; available regions; Prohibited Use Policy; no indemnity either way. | https://ai.google.dev/gemini-api/terms | eff. 2026-03-23; upd 2026-04-28 | Q | H |
| L8 | Google: paid services — prompts/responses not used to improve products, logged for a limited time; unpaid — may be used for development, human review. Google Cloud terms apply only to payment/billing. | same | same | Σ | H |
| L9 | Google APIs Terms (incorporated): no Google indemnity; business users indemnify Google for misuse, breach and content used with the APIs (§9(c)); as-is (§9(a)); §5(b) no ownership of submitted content, but user grants Google a perpetual, irrevocable, worldwide, sublicensable, royalty-free, non-exclusive licence limited to providing, securing and improving the APIs. | https://developers.google.com/terms | last mod. 2021-11-09 | Q | H |
| L10 | BFL Developer Terms (non-EU; EU residents have separate terms): developer owns Output (§3(b), §4(b)); personal or commercial use within terms and law (§4(b)); may not be unique (§3(b)(i)); ownership disclaimer is not IP clearance (§3(b)(iii)). | https://bfl.ai/legal/developer-terms-of-service | rev. 2026-08-04 | Q | H |
| L11 | BFL: no training/distilling/fine-tuning other models on Output (§6(c)); no deepfakes or false attribution (§3(b)); no images of individuals without consent (§6(j)); no removing/altering Content Credentials; no presenting Output as human-made (§6(i)); non-infringement disclaimed (§11(a)); developer indemnifies BFL incl. use/distribution of Output (§12(a)). | same | same | Q | H |
| L12 | BFL FLUX API Service Terms §2(b): fully paid, royalty-free, perpetual, irrevocable, worldwide, non-exclusive, fully sublicensable licence to Inputs and Outputs — use, sublicense, distribute, reproduce, modify, adapt, publicly perform, publicly display — for operating FLUX services, improving BFL products and developing new products, incl. training BFL's models. No opt-out on page. Prepaid credits non-refundable (§3). | https://bfl.ai/legal/flux-api-service-terms | 2026-08-04 | Q | H |
| L13 | Stability Terms (cover API): user keeps content ownership; Stability assigns rights in Outputs "if any", subject to compliance (§4(a)); similar outputs possible (§4(a)). | https://stability.ai/terms-of-service | eff. 2026-09-30 | Q | H |
| L14 | Stability: no competing models (§3(b)(2)); no reselling/sublicensing the Services or API (§3(b)(3)); no presenting AI Outputs as human-made; no removing AI watermarks/provenance (§3(b)(9)–(10)); content may improve services, opt-out (§4(c)); as-is (§11). | same | same | Σ | H |
| L15 | Stability FAQ: outputs may be used commercially if they don't infringe copyright. | https://docs.stability.ai/faq.md | n/s | Σ | M |
| L16 | Stability Community licence USD 1M threshold framed for self-hosting; not applied to the API on the page. | https://stability.ai/license | n/s | Σ | L (interpretation) |

*Interpretation (not legal advice):* no API terms name stock licensing; ownership/assignment + commercial-use wording (explicit for BFL, Stability) suggests generators don't prohibit it — with the Principal (DR-0010). Stability §3(b)(3) concerns reselling the API, not images. BFL licence-back (L12), non-unique-output clauses (all four) and Google §5(b) may matter for agency warranties — check vs T-0001; whether §5(b) reaches outputs or is narrowed by L8 is unclear. BFL EU terms are for EU residents, so non-EU terms appear to apply to a Ukraine resident. API side adds output indemnity (L3) vs consumer (deferred, DR-0010).

#### 2. PS-TOOL-SPEC

| # | Claim | Source | pub/upd | Read | Conf. |
|---|---|---|---|---|---|
| S1 | OpenAI current models: gpt-image-2.6-sunburst/-flare (2026-11-04, alias only), gpt-image-2.5-sunburst/-flare (2026-09-08, snapshot …-2026-09-08); Image API (generations, edits) and Responses image tool. | https://developers.openai.com/api/docs/changelog ; https://developers.openai.com/api/docs/models/gpt-image-2.5-flare ; https://developers.openai.com/api/docs/models/gpt-image-2.6-flare | 2026-11-04 / 2026-09-08 | Σ | H |
| S2 | OpenAI 2.5/2.6 sizes: recommended 1024², 1536×1024, 1024×1536; custom multiples of 16, aspect 1:3–3:1, edges ≤3840, 655,360–8,294,400 px; experimental above 2560×1440. | https://developers.openai.com/api/docs/guides/image-generation | n/s | Σ (2 reads agree) | H |
| S3 | OpenAI formats: png (default), jpeg, webp; compression 0–100 (jpeg/webp); transparency png/webp; svg generations n=1; gif 2–16 frames; quality low/medium/high/xhigh/max/auto. | same | n/s | Σ | H |
| S4 | OpenAI IPM for 2.5 and gpt-image-2: Build 20, Launch 150, Grow 250; not on Free; 2.6 none published. | https://developers.openai.com/api/docs/models/gpt-image-2.5-flare ; https://developers.openai.com/api/docs/models/gpt-image-2 | n/s | Σ | H (2.5) / gap (2.6) |
| S5 | OpenAI tiers by credit purchases: Build $5 (USD 500/month cap), Launch $100, Grow $500; automatic. | https://developers.openai.com/api/docs/guides/rate-limits | n/s | Σ | H |
| S6 | OpenAI retirements: gpt-image-2 notice 2026-11-10, shutdown 2027-02-10; gpt-image-1.5, -1-mini shutdown 2026-12-01; gpt-image-1 shut 2026-10-23; dall-e-2/-3 shut 2026-05-12. | https://developers.openai.com/api/docs/deprecations | as listed | Σ | H |
| S7 | Google models: gemini-nano-banana-2.1 (primary; stable), gemini-3.1-flash-lite-image (1K only), gemini-3.1-flash-image (previous gen), gemini-3-pro-image, gemini-2.5-flash-image (legacy). Imagen shut down in Gemini API. | https://ai.google.dev/gemini-api/docs/image-generation ; https://ai.google.dev/gemini-api/docs/models/gemini-nano-banana-2.1 ; https://ai.google.dev/gemini-api/docs/imagen | 2026-10-26 / 2026-10-29 / 2026-09-17 | Σ (re-read) | H |
| S8 | Google sizes: 2.1 and 3.1 Flash Image 14 ratios 1:8–8:1; 1:1 = 1024²/2048²/4096²; 3:2 at 4K 5056×3392; 4:3 at 4K 4800×3584; 1:8 at 4K 1536×12288; 3.1 Flash adds 512 px (1:1 = 512²). 3 Pro Image 10 ratios, 1:1 up to 4096² (other 4K not read). 2.5 Flash ≈1 MP. `imageConfig`: same 14 ratios, sizes 512/1K/2K/4K, default 1K. | image-generation guide ; https://ai.google.dev/api/generate-content | 2026-10-26 / n/s | Σ | H |
| S9 | Google output format: Interactions API reference image output `mime_type` lists only image/jpeg, no default; generateContent reference lists only JPEG with unused "unspecified" default; `imageConfig` has no format field; guide REST example asks image/png; examples without format save .png or .jpg. | https://ai.google.dev/api/interactions-api ; https://ai.google.dev/api/generate-content ; image-generation guide | 2026-10-28 / n/s / 2026-10-26 | Q | M (C-7) |
| S10 | Google: requested counts may not be followed exactly; Gemini 3 image models always think, up to 2 interim images, thinking tokens billed; Batch API turnaround up to 24 h. | image-generation guide | 2026-10-26 | Σ | H |
| S11 | Google limits per project (RPM, TPM, RPD, IPM); model values only in AI Studio; Tier 1 billing linked (USD 250 cap); Tier 2 USD 100 paid + 3 days; Batch 100 concurrent; not guaranteed. | https://ai.google.dev/gemini-api/docs/rate-limits | 2026-10-28 | Σ | H |
| S12 | BFL FLUX 3 Image (2026-10-01): tiers 768sq, 1k (default), 1.5k, 2k, 4k; custom 256–6256 px, ≤16,822,272 px (≤4,194,304 with references); ratios 21:9–9:21. FLUX 3 Klein (2026-10-15) up to 4K. | https://docs.bfl.ai/api-reference/utility/generate-an-image-with-flux-3 ; https://docs.bfl.ml/release-notes | 2026-10-01/10-22/10-15 | Σ | H |
| S13 | BFL formats: FLUX 3 Image no format parameter, schema rejects extra fields, result type undocumented (G-6); Klein jpeg (default)/png; FLUX.2 [pro] jpeg (default)/png/webp, min 64 px, no max stated; FLUX 1.1 [pro] jpeg/png/webp, 256–1440 px multiples of 32 (≤2.07 MP). | https://docs.bfl.ai/api-reference/utility/generate-an-image-with-flux-3 ; https://docs.bfl.ai/api-reference/utility/generate-an-image-with-flux-3-klein ; https://docs.bfl.ai/api-reference/models/generate-or-edit-an-image-with-flux2-%5Bpro%5D ; https://docs.bfl.ml/api-reference/models/generate-an-image-with-flux11-[pro] | n/s | Q (Klein) / Σ | H |
| S14 | BFL: ≤24 concurrent on most endpoints; back off on 429; delivery URLs expire 10 min; global/EU/US endpoints. | https://docs.bfl.ml/api_integration/integration_guidelines | n/s | Q | H |
| S15 | Stability resolution: Ultra 1 MP; Core 1.5 MP; SD3.5 1 MP; default 1024²; ratios 21:9, 16:9, 3:2, 5:4, 1:1, 4:5, 2:3, 9:16, 9:21 (default 1:1). Help-centre table ≈1 MP for all (e.g. 1216×832, 896×1088). | https://docs.stability.ai/api-reference/generate/stable-image-ultra ; https://docs.stability.ai/api-reference/generate/stable-image-core ; https://docs.stability.ai/api-reference/generate/stable-diffusion-35 ; https://kb.stability.ai/knowledge-base/understanding-aspect-ratios-in-our-apis | n/s | Q / Σ | M (C-6) |
| S16 | Stability formats: Ultra, Core, SD3.5 png (default)/jpeg/webp; raw bytes or base64 JSON. SD3.5 model list: large, large-turbo, medium (flash described but missing). | as S15 | n/s | Q | H |
| S17 | Stability Fast Upscaler: "4×"; input 32–1536 px per side, ≤1,048,576 px; output up to 16 MP; png/jpeg/webp; 2 credits. | https://docs.stability.ai/api-reference/upscale/fast | n/s | Q | H (4× per side or area unclear, G-7) |
| S18 | Stability: 150 requests/10 s; 429 then 60 s block; async results 24 h; moderated outputs blurred. | https://docs.stability.ai/api-reference ; FAQ as L15 | n/s | Q | H |

*Derived batch fit:* OpenAI Build: 200 ÷ 20 IPM ≥ 10 min; Stability ≈14 s at cap; BFL/Google depend on latency/AI Studio values.

*Native resolution (MP = px ÷ 10⁶):* OpenAI 2.5/2.6 0.66–8.29 (>3.69 experimental; presets 1.05/1.57) · Google current 0.26–18.87 (512 tier up to 1:8/8:1 at 4K; 1:1–16:9 at 4K 16.8–17.2) · Google 2.5 Flash legacy ≈1.02–1.05 · BFL FLUX 3/Klein 0.59–16.82 · Stability 0.97–1.5 (C-6). Fit to agency minimums is open (T-0001).

#### 3. PS-TOOL-PRICE (USD)

| # | Claim | Source | pub/upd | Read | Conf. |
|---|---|---|---|---|---|
| P1 | OpenAI 2.5/2.6 per 1M tokens: image out 30, image in 8, text in 5 (cached 2 / 1.25); Batch out 15. No per-image table. HTML guide calculator set to 2.6: 823 tokens ≈ 0.02469, no size/quality (excl. input and partials). No 2.5 example; 2.5 pages say the GPT Image 2 calculator doesn't estimate 2.5. | https://developers.openai.com/api/docs/pricing ; guide as S2 | n/s | Q | H (rates) / L (example, C-8) |
| P2 | gpt-image-2 (shutdown 2027-02-10) low/med/high: 1024² 0.006/0.053/0.211; 1024×1536 and 1536×1024 0.005/0.041/0.165; larger not priced; Batch −50% (changelog 2026-04-21). | guide ; changelog | 2026-04-21 | Σ (2 reads agree) | H |
| P3 | Google 3.1 Flash Image: USD 60 per 1M image tokens (batch 30); per image std/batch: 0.5K 0.045/0.022; 1K 0.067/0.034; 2K 0.101/0.050; 4K 0.151/0.076. | https://ai.google.dev/gemini-api/docs/pricing | upd 2026-06-02 | Q (re-read) | H |
| P4 | Google 3 Pro Image: USD 120 per 1M image tokens; 1K/2K 0.134 (batch 0.067); 4K 0.24 (batch 0.12). 2.5 Flash Image 0.039 (batch 0.0195). No free tier. | same | same | Q | H |
| P5 | Google page still lists Imagen 4 (0.02 Fast, 0.04 Standard, 0.06 Ultra); no rows for Nano Banana 2.1 or Flash Lite Image. | same | same | Q | H (as stated; C-1) |
| P6 | BFL FLUX 3 Image 768²/1K/1.5K/2K/4K: 0.041/0.048/0.07/0.10/0.607; Klein 0.008/0.009/0.011/0.014/0.036; same price across ratios in a tier; custom sizes bill at smallest covering tier; >≈4 MP bills at 4K; failed/moderated free. | https://bfl.ai/pricing ; https://docs.bfl.ai/quick_start/pricing ; release notes | n/s | Σ | H |
| P7 | BFL FLUX.2 [pro] 0.03 first MP + 0.015 per additional MP; FLUX 1.1 [pro] 0.04; 1 credit = USD 0.01. | same | n/s | Σ | H |
| P8 | Stability: 1 credit = USD 0.01; Ultra 8, Core 3, SD3.5 Large 6.5, Large Turbo 4, Medium 3.5, Flash 2.5, Fast Upscaler 2; failed generations free; subject to change. | https://docs.stability.ai/pricing ; endpoint pages S15, S17 | n/s | Q (2 sources agree) | H |

#### 4. PS-TOOL-PROV

| # | Claim | Source | pub/upd | Read | Conf. |
|---|---|---|---|---|---|
| V1 | OpenAI documents C2PA Content Credentials and SynthID, verification endpoint and openai.com/verify; editing/conversion can strip C2PA; per-model embedding not stated. | https://developers.openai.com/api/docs/guides/content-provenance | n/s | Q | M |
| V2 | Google: every generated image carries SynthID; C2PA not mentioned. | image-generation guide | 2026-10-26 | Q (re-read) | H |
| V3 | BFL: C2PA on images from every API endpoint returning a final image; manifest = AI assertion, model+version, time, pixel hash, no prompt; optional soft-binding watermark; edits break hash binding. | https://help.bfl.ai/articles/3705384267-c2pa-in-flux-generated-images | ≈ Aug 2026 (derived) | Q | H |
| V4 | Stability: API images get C2PA (AI tool, model, version) sealed with Stability certificate; no invisible watermark described; endpoint pages silent on provenance. | https://stability.ai/news/stability-ais-annual-integrity-transparency-report | "Sep 17", year not shown (Apr 2024–Apr 2025) | Q | M (stale) |

#### 5. Access and authentication

| # | Claim | Source | pub/upd | Read | Conf. |
|---|---|---|---|---|---|
| A1 | OpenAI: bearer API key; organisation verification may be required for GPT Image models. | guide as S2 | n/s | Σ | H |
| A2 | OpenAI: Ukraine supported, with unnamed exceptions. | https://developers.openai.com/api/docs/supported-countries | n/s | Q | H |
| A3 | Google: key via x-goog-api-key header or GEMINI_API_KEY/GOOGLE_API_KEY; keep server-side; restrict by API and IP. | https://ai.google.dev/gemini-api/docs/api-key | 2026-10-27 | Q | H |
| A4 | Google: Ukraine is an available region. | https://ai.google.dev/gemini-api/docs/available-regions | 2026-10-22 | Q | H |
| A5 | BFL: x-key header; asynchronous (poll or webhook); download within 10 min. | S12–S14 sources | n/s | Q | H |
| A6 | Stability: bearer key; 401 bad key, 402 out of credits; prepaid credits. | API reference ; FAQ | n/s | Σ | H |

#### 6. Neutral comparison table
Derived: N = floor(100 ÷ p), p = published per-image USD. Excluded: input tokens, Gemini thinking tokens/interim images, OpenAI partials, taxes/FX, retries. OpenAI 2.6: p = T_out × 30 ÷ 10⁶, N = floor(3,333,333 ÷ T_out) (batch floor(6,666,666 ÷ T_out)). Stability with upscaling: p = (generation credits + 2) × 0.01.

| API / model | Native MP | Formats | Size / quality | p (USD) | N | Batch N | Licence notes | Provenance |
|---|---|---|---|---|---|---|---|---|
| OpenAI gpt-image-2.6 | 0.66–8.29 | png, jpeg, webp, svg, gif | calculator example (823 tokens; size/quality not shown) | 0.02469 | 4,050 | 8,100 | owned/assigned; indemnity, 6 exclusions | C2PA + SynthID documented; not per model |
| ″ hypothetical T_out | | | 1,000 / 5,000 / 10,000 tokens | 0.03 / 0.15 / 0.30 | 3,333 / 666 / 333 | ×2 | | |
| OpenAI gpt-image-2.5 | 0.66–8.29 | as 2.6 (no svg/gif) | no published example | n/a | n/a | n/a | as above | as above |
| OpenAI gpt-image-2 (shutdown 2027-02-10) | flexible | png, jpeg, webp | 1024² low/med/high | 0.006 / 0.053 / 0.211 | 16,666 / 1,886 / 473 | ≈×2 | as above | as above |
| ″ | | | 1536×1024 low/med/high | 0.005 / 0.041 / 0.165 | 20,000 / 2,439 / 606 | ≈×2 | | |
| Google 3.1 Flash Image | 0.26–18.87 | jpeg listed; png in example (C-7) | 0.5K / 1K / 2K / 4K | 0.045 / 0.067 / 0.101 / 0.151 | 2,222 / 1,492 / 990 / 662 | 4,545 / 2,941 / 2,000 / 1,315 | no ownership claim; business use; no indemnity | SynthID always |
| Google 3 Pro Image | 1.05–≥16.8 | as above | 1K–2K / 4K | 0.134 / 0.24 | 746 / 416 | 1,492 / 833 | as above | SynthID |
| Google 2.5 Flash Image (legacy) | ~1.0 | as above | 1K | 0.039 | 2,564 | 5,128 | as above | SynthID |
| Google Nano Banana 2.1 | 1.05–18.87 | as above | — | not published | n/a | n/a | as above | SynthID |
| BFL FLUX 3 Image | 0.59–16.82 | none published | 768² / 1K / 1.5K / 2K / 4K | 0.041 / 0.048 / 0.07 / 0.10 / 0.607 | 2,439 / 2,083 / 1,428 / 1,000 / 164 | n/a | developer owns; commercial use; broad licence-back | C2PA always; removal banned |
| BFL FLUX 3 Klein | 0.59–16.82 | jpeg, png | same tiers | 0.008 / 0.009 / 0.011 / 0.014 / 0.036 | 12,500 / 11,111 / 9,090 / 7,142 / 2,777 | n/a | as above | as above |
| BFL FLUX.2 [pro] | max not stated | jpeg, png, webp | 1 MP / 4 MP | 0.03 / 0.075 | 3,333 / 1,333 | n/a | as above | as above |
| Stability Ultra / Core | 1.0 / 1.5 | png, jpeg, webp | fixed | 0.08 / 0.03 | 1,250 / 3,333 | n/a | assigned; commercial per FAQ; training opt-out | C2PA (2024–25 source); removal banned |
| Stability SD3.5 Large / Turbo / Medium / Flash | 1.0 | png, jpeg, webp | fixed | 0.065 / 0.04 / 0.035 / 0.025 | 1,538 / 2,500 / 2,857 / 4,000 | n/a | as above | as above |
| Stability Ultra or SD3.5 Flash + Fast Upscaler (illustrative; upscaling modifies output) | up to 16 | png, jpeg, webp | 1 MP input | 0.10 / 0.045 | 1,000 / 2,222 | n/a | as above | see implication 2 |

Core's 1.5 MP exceeds the upscaler's 1,048,576 px input limit (derived), so Core isn't combined. Rate limits S4–S5, S11, S14, S18; auth A1–A6.

### Contradictions and gaps
- **C-1 (Google):** pricing page (2026-06-02) still prices Imagen, lacks 2.1/Flash Lite, "Preview" note on 2.5 Flash; docs (2026-09-17, 10-26, 10-29) say Imagen shut and 2.1 stable; rate-limits page labels 3.1 Flash and 3 Pro "Preview".
- **C-3 (OpenAI):** model pages list non-image endpoints (template); guide names only Image API and Responses tool.
- **C-4 (OpenAI):** Usage Policies effective 2026-11-20 (per DR-0010).
- **C-5 (BFL):** developer owns Output (L10) vs broad licence-back without opt-out (L12) — tension.
- **C-6 (Stability):** Core endpoint 1.5 MP vs help-centre ≈1 MP; SD3.5 Flash described but missing from model list.
- **C-7 (Google):** API references list only image/jpeg; guide REST example asks image/png; examples without format save .png.
- **C-8 (OpenAI):** HTML guide calculator set to 2.6 shows 823 tokens; Markdown version set to gpt-image-2, no such figure.
- **O-1** (was C-2): gpt-image-2 non-square cheaper than square; guide says larger non-square can produce fewer tokens.
- **G-1** OpenAI 2.5/2.6 token counts by size/quality unpublished — measure. **G-2** no 2.6 rate limits. **G-3** OpenAI per-model provenance unconfirmed. **G-4** OSA HTML and consumer terms not loaded (consumer deferred, DR-0010). **G-5** Google IPM only in AI Studio; no 2.1/Lite prices; 3 Pro 4K non-square sizes not read. **G-6** FLUX 3 Image output format published nowhere — pages checked: https://docs.bfl.ai/api-reference/utility/generate-an-image-with-flux-3 · https://docs.bfl.ai/api-reference/utility/get-result · https://docs.bfl.ai/flux_3/flux3_image_overview · https://docs.bfl.ml/flux_3/flux3_image_generate · https://docs.bfl.ai/quick_start/generating_images · https://docs.bfl.ml/api_integration/integration_guidelines · https://docs.bfl.ml/release-notes; FLUX.2 [pro] max size not stated. **G-7** Stability provenance undocumented on endpoint pages; "4×" per side or area unclear vs 16 MP cap. **G-8** BFL/Stability Ukraine availability → T-0003 (DR-0011). **G-9** closed (DR-0011). **G-10** pages read in segments (deprecations 100k/111k; changelog 100k/132k); all via summarising tool.

### Implications (options; impact level)
1. Provider and model choice — Principal, DR-0008 (S).
2. Post-processing vs provenance (I, possibly Lw): resizing/upscaling/format conversion can strip or break C2PA (V1, V3) — e.g. PNG→JPEG if agencies require JPEG; BFL and Stability forbid removing/altering credentials (L11, L14); OpenAI indemnity excludes modified Output (L3). RS-PS-06 may need rules on keeping originals and credentials; conflicts → L2§6.
3. Indemnity differences (S): OpenAI indemnifies with exclusions; Google and BFL make the user indemnify the provider; Stability indemnity not read either way.
4. Model churn (I; Lw if L6§5.2 defaults change): gpt-image-2 deprecated ≈7 months after release.
5. Version pinning for L6§3.2 records (I): OpenAI 2.5 snapshots, 2.6 alias only, BFL `version: latest`.
6. Licence-backs and non-unique outputs vs agency warranties (S; legal review advised): check vs T-0001.

### Facts for register
All UNVERIFIED (DR-0011 Q-1). Verified by RES 2026-11-14 via summarising fetch tool. OpenAI cross-check required (P-RES§5). TTL per L6§5.2.

| F-? | Statement | Scope | Source (URL · pub/upd · accessed 2026-11-14) | TTL |
|---|---|---|---|---|
| PS-TOOL-LIC-openai | Customer owns Output where law allows; OpenAI assigns rights "if any" (OSA §4.1); customer solely responsible (§4.3); may not be unique (§4.4); no competing models (§3.3(e)); Usage Policies, Service Terms, Sharing & Publication Policy incorporated (§16.1); non-infringement disclaimed (§12.2); content not used to improve services without agreement (§4.2). Indemnity for third-party IP claims over Output, excluded where (i) known/likely infringing; (ii) safety/citation/filtering features disabled, ignored or unused; (iii) Output modified, transformed or combined with non-OpenAI products; (iv) no rights to Input or fine-tuning files; (v) trademark claims from use in commerce; (vi) Third Party Offering content; condition: documented use. Usage Policies (eff. 2026-11-20; 2025-10-29 until then, DR-0010) ban non-consensual likeness, IP infringement, deception. No clause names stock licensing. | OpenAI API | https://cdn.openai.com/osa/openai-services-agreement.pdf (v.010126) · https://openai.com/policies/service-terms/ (upd 2026-10-16) · https://openai.com/policies/usage-policies/ (eff. 2026-11-20) · https://openai.com/policies/sharing-publication-policy/ (n/s) | 90 d |
| PS-TOOL-SPEC-openai | Models gpt-image-2.6-sunburst/-flare (2026-11-04), gpt-image-2.5-sunburst/-flare (2026-09-08). Sizes: recommended 1024², 1536×1024, 1024×1536; custom multiples of 16, 1:3–3:1, edges ≤3840, 655,360–8,294,400 px, experimental >2560×1440. Formats png (default), jpeg, webp; svg (n=1) and gif (2.6); transparency png/webp. IPM 2.5: Build 20, Launch 150, Grow 250, not Free; 2.6 unpublished. Tiers $5/$100/$500 by credit purchases. Bearer key; organisation verification may be required. gpt-image-2 shutdown 2027-02-10. | OpenAI API | https://developers.openai.com/api/docs/guides/image-generation (n/s) · https://developers.openai.com/api/docs/models/gpt-image-2.5-flare (n/s) · https://developers.openai.com/api/docs/guides/rate-limits (n/s) · https://developers.openai.com/api/docs/deprecations · https://developers.openai.com/api/docs/changelog | 180 d |
| PS-TOOL-PRICE-openai | 2.5/2.6: USD 30 per 1M image output tokens (batch 15), 8 per 1M image input, 5 per 1M text input; no per-image table; only 2.6 example 823 tokens ≈ USD 0.02469 (no size/quality). gpt-image-2 (until 2027-02-10) low/med/high: 1024² 0.006/0.053/0.211; 1024×1536 and 1536×1024 0.005/0.041/0.165; batch −50%. | OpenAI API | https://developers.openai.com/api/docs/pricing (n/s) · https://developers.openai.com/api/docs/guides/image-generation (n/s) | 30 d |
| PS-TOOL-PROV-openai | C2PA Content Credentials and SynthID documented; verification endpoint POST /v1/content_provenance_checks; which models embed which signal not stated. | OpenAI API | https://developers.openai.com/api/docs/guides/content-provenance (n/s) | 180 d |
| PS-TOOL-LIC-gemini | Google won't claim ownership; may generate similar for others; no competing models; professional/business use only; 18+; available regions; Prohibited Use Policy; Gemini terms silent on indemnity; paid services: prompts/responses not used to improve products. Google APIs Terms: no Google indemnity; business users indemnify Google (§9(c)); as-is (§9(a)); user grants perpetual, irrevocable, worldwide, sublicensable, royalty-free, non-exclusive licence to submitted content limited to providing, securing, improving the APIs (§5(b)). No clause names stock licensing. | Gemini API, paid tier | https://ai.google.dev/gemini-api/terms (eff. 2026-03-23, upd 2026-04-28) · https://developers.google.com/terms (last mod. 2021-11-09) | 90 d |
| PS-TOOL-SPEC-gemini | Models gemini-nano-banana-2.1 (stable), gemini-3.1-flash-lite-image (1K), gemini-3.1-flash-image, gemini-3-pro-image, gemini-2.5-flash-image (legacy); Imagen shut down. 2.1 and 3.1 Flash: 14 ratios 1:8–8:1 at 1K/2K/4K (1:1 up to 4096²; 3:2 at 4K 5056×3392); 3.1 Flash adds 512 px. 3 Pro: 10 ratios, up to 4096² at 1:1. Output format: references list only image/jpeg; guide REST example uses image/png (contradiction). Thinking tokens billed (Gemini 3 image). Batch up to 24 h. Limits per project; IPM in AI Studio; Tier 1 billing linked. Key via x-goog-api-key. | Gemini API | https://ai.google.dev/gemini-api/docs/image-generation (upd 2026-10-26) · https://ai.google.dev/api/interactions-api (upd 2026-10-28) · https://ai.google.dev/api/generate-content (n/s) · https://ai.google.dev/gemini-api/docs/rate-limits (upd 2026-10-28) · https://ai.google.dev/gemini-api/docs/api-key (upd 2026-10-27) | 180 d |
| PS-TOOL-PRICE-gemini | Standard/batch per image: 3.1 Flash 0.5K 0.045/0.022; 1K 0.067/0.034; 2K 0.101/0.050; 4K 0.151/0.076. 3 Pro 1K–2K 0.134/0.067; 4K 0.24/0.12. 2.5 Flash 0.039/0.0195. No free tier. Imagen 4 still listed though shut; no price for Nano Banana 2.1 or Flash Lite. | Gemini API | https://ai.google.dev/gemini-api/docs/pricing (upd 2026-06-02) | 30 d |
| PS-TOOL-PROV-gemini | All generated images include SynthID; C2PA not mentioned. | Gemini API | https://ai.google.dev/gemini-api/docs/image-generation (upd 2026-10-26) | 180 d |
| PS-TOOL-LIC-bfl | Non-EU Developer Terms: developer owns Output; personal or commercial use within terms and law; may not be unique; ownership disclaimer not IP clearance; no training/distilling/fine-tuning other models; no deepfakes or non-consensual images of individuals; no removing/altering Content Credentials; no presenting as human-made; non-infringement disclaimed; developer indemnifies BFL incl. use/distribution of Output. FLUX API Service Terms §2(b): BFL gets fully paid, royalty-free, perpetual, irrevocable, worldwide, non-exclusive, fully sublicensable licence to Inputs and Outputs (use, sublicense, distribute, reproduce, modify, adapt, publicly perform/display) for operating and improving services and developing new products incl. model training; no opt-out on page; credits non-refundable. No clause names stock licensing. | BFL FLUX API, non-EU developers | https://bfl.ai/legal/developer-terms-of-service (rev. 2026-08-04) · https://bfl.ai/legal/flux-api-service-terms (2026-08-04) | 90 d |
| PS-TOOL-SPEC-bfl | FLUX 3 Image: tiers 768sq, 1k (default), 1.5k, 2k, 4k; custom 256–6256 px up to 16,822,272 px (4,194,304 with references); ratios 21:9–9:21; no output-format parameter, result type undocumented. Klein up to 4K, jpeg (default)/png. FLUX.2 [pro] jpeg (default)/png/webp, min 64 px, max not stated. FLUX 1.1 [pro] jpeg/png/webp, 256–1440 px multiples of 32. ≤24 concurrent on most endpoints; delivery URLs expire 10 min; x-key; global/EU/US endpoints. | BFL FLUX API | https://docs.bfl.ai/api-reference/utility/generate-an-image-with-flux-3 · https://docs.bfl.ai/api-reference/utility/generate-an-image-with-flux-3-klein · https://docs.bfl.ai/api-reference/models/generate-or-edit-an-image-with-flux2-%5Bpro%5D · https://docs.bfl.ml/api-reference/models/generate-an-image-with-flux11-[pro] · https://docs.bfl.ml/api_integration/integration_guidelines · https://docs.bfl.ml/release-notes | 180 d |
| PS-TOOL-PRICE-bfl | FLUX 3 Image 768²/1K/1.5K/2K/4K 0.041/0.048/0.07/0.10/0.607; Klein 0.008/0.009/0.011/0.014/0.036; >≈4 MP bills at 4K; FLUX.2 [pro] 0.03 first MP + 0.015 per additional MP; FLUX 1.1 [pro] 0.04; 1 credit = USD 0.01; failed/moderated free. | BFL FLUX API | https://bfl.ai/pricing (n/s, © 2026) · https://docs.bfl.ai/quick_start/pricing (n/s) | 30 d |
| PS-TOOL-PROV-bfl | C2PA on images from every API endpoint returning a final image; manifest: AI assertion, model+version, timestamp, pixel hash, no prompt; optional soft-binding watermark; edits break hash binding. | BFL FLUX API | https://help.bfl.ai/articles/3705384267-c2pa-in-flux-generated-images (≈ Aug 2026) | 180 d |
| PS-TOOL-LIC-stability | User keeps content ownership; Stability assigns rights in Outputs "if any", subject to compliance; similar outputs possible; no competing models; no reselling/sublicensing the Services or API; no presenting AI Outputs as human-made; no removing AI watermarks/provenance; content may improve services (opt-out); as-is. FAQ: commercial use if non-infringing. USD 1M Community threshold framed for self-hosting. No clause names stock licensing. | Stability AI API | https://stability.ai/terms-of-service (eff. 2026-09-30) · https://docs.stability.ai/faq.md (n/s) · https://stability.ai/license (n/s) | 90 d |
| PS-TOOL-SPEC-stability | Ultra 1 MP; Core 1.5 MP (endpoint page; help centre ≈1 MP); SD3.5 1 MP; default 1024²; ratios 21:9, 16:9, 3:2, 5:4, 1:1, 4:5, 2:3, 9:16, 9:21; output png (default)/jpeg/webp. Fast Upscaler 4×, input ≤1,048,576 px, output ≤16 MP. 150 requests/10 s (429 then 60 s block); async results 24 h; bearer key. | Stability AI API | https://docs.stability.ai/api-reference/generate/stable-image-ultra · https://docs.stability.ai/api-reference/generate/stable-image-core · https://docs.stability.ai/api-reference/generate/stable-diffusion-35 · https://docs.stability.ai/api-reference/upscale/fast · https://docs.stability.ai/api-reference · https://kb.stability.ai/knowledge-base/understanding-aspect-ratios-in-our-apis | 180 d |
| PS-TOOL-PRICE-stability | 1 credit = USD 0.01; Ultra 8, Core 3, SD3.5 Large 6.5, Large Turbo 4, Medium 3.5, Flash 2.5, Fast Upscaler 2 per successful result; subject to change. | Stability AI API | https://docs.stability.ai/pricing (n/s) · endpoint pages above | 30 d |
| PS-TOOL-PROV-stability | API images carry C2PA (AI tool, model, version) sealed with Stability certificate; no invisible watermark described; endpoint pages silent; source stale. | Stability AI API | https://stability.ai/news/stability-ais-annual-integrity-transparency-report ("Sep 17", year not shown; Apr 2024–Apr 2025) | 180 d (refresh before R2 use) |

### Open questions
1. OpenAI 2.6 real output token counts at candidate sizes/qualities (G-1).
2. Do native resolution and format meet T-0001 agency specs?
3. API availability and payment from Ukraine (→ T-0003).
4. Should post-processing keep originals and preserve/re-sign C2PA, given L3, L11, L14?
5. FLUX 3 Image output file type; Google IPM per project (G-5, G-6).

**criteria:**
1. Met — rights, conditions, stock position for all four with sources and dates (L1–L16; LIC rows ×4); stock permission marked as interpretation.
2. Met — sizes/ratios S2, S8, S12, S15; formats per endpoint S3, S9, S13, S16; FLUX 3 Image publishes none (7 pages, G-6); Google contradiction C-7; native-MP table; fit to minimums = open question 2.
3. Met — price basis P1–P8 with sources; derived N with formulas (§6).
4. Met — limits S4–S5, S11, S14, S18; derived batch fit.
5. Met — provenance V1–V4.
6. Met — neutral comparison table (§6); no recommendation.
7. Met — 16 self-contained rows (LIC/SPEC/PRICE/PROV × 4), URLs, TTLs 90/180/30/180 d.
8. Met — C-1, C-3–C-8; G-1–G-10; open questions; access/auth A1–A6, S14.

self-check: P-RES§3 ✓ · L6 ✓ · scope ✓

```
=== END RESEARCH ===
```

```
=== QBATCH PS-MAIN-T-0004 ===
from: RES (task PS-MAIN-T-0004, r2)   to: ORCH-PS-MAIN
project: PS-MAIN   risk: R1
refs: BRIEF PS-MAIN-T-0004 · AUDIT PS-MAIN-T-0004 r1 A1 · DR-0012
Q-?1 [impact: S | blocks: none — acceptance bookkeeping only]
Context: brief stamp K, DC-PS, L6, P-RES; revision instruction applied L2§2.2, L3§2.2, L4§7.1, so r2's stamp also lists L2, L3, L4 @1.0.0.
Question: Which stamp should the filed r2 carry?  A) extended stamp  B) brief stamp, L2/L3/L4 in refs  C) re-brief (L3§4.2)
Recommended: A — K§5.4 asks for the exact versions the work was produced under.
Source: K§5.4, L3§4.2 vs brief stamp line
→ answered in DR-0014
=== END QBATCH ===
```
