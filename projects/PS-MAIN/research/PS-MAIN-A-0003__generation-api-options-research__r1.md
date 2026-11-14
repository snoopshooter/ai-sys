<!-- artifact: PS-MAIN-A-0003 · task: PS-MAIN-T-0004 · revision: r1 · status: SUBMITTED (in A1 audit) · stamp: K@1.0.0 DC-PS@1.0.0 L6@1.0.0 P-RES@1.0.0 · filed by ORCH-PS-MAIN 2026-11-14 · producer: researcher (Claude Opus) -->

RECEIPT (P-RES§2.1) for PS-MAIN-T-0004

- **Research question:** For OpenAI's image-generation API and up to three other image APIs, what do the providers' own terms say about rights in outputs and commercial or stock use (PS-TOOL-LIC)? What are the specs: sizes, aspect ratios, formats and rate limits (PS-TOOL-SPEC)? What is the price per image by size and quality (PS-TOOL-PRICE)? What provenance metadata or watermarks are embedded (PS-TOOL-PROV)? And how many images per month does USD 100 buy (derived)?
- **Decision informed:** The Principal's choice of an API for automated generation (DR-0008), within USD 100/month (DR-0007), under L6§3.3 and DC-PS§3.7. Inputs to RS-PS-04 and RS-PS-06.
- **Scope:** API terms, usage policies, pricing and docs pages of each provider only. Time window is the current state at 2026-11-14. Out of scope: agency policies (T-0001), runtime design, aesthetics. Ukraine residency (DR-0006) is touched only where an API's own availability page bears on it.
- **Required confidence:** The brief doesn't state a numeric level. I take it from R1 plus the audit plan. Facts are proposed as UNVERIFIED until A1 and the OpenAI cross-check are done (P-RES§5). See QBATCH Q-1.
- **Budget:** one session; web search and web fetch only.
- **Questions:** The task was released to start immediately, so the QBATCH is at the end and none of it blocks.

```
=== RESEARCH PS-MAIN-T-0004 ===
```

**Question:** What are the licence, spec, price and provenance facts for OpenAI's image API and three other image APIs, and how many images per month does USD 100 buy?
**Decision informed:** The Principal's choice of provider for automated generation (DR-0007, DR-0008). Nothing here is a recommendation.

**Answer (≤ 10 lines)** · confidence: **medium**
1. All four providers' API terms give the customer the outputs. OpenAI and Stability assign their rights, "if any". Black Forest Labs (BFL) says the developer owns them. Google says it won't claim ownership. None of the terms mentions stock licensing either way, so whether stock licensing is allowed is *interpretation*.
2. Conditions that matter here:
   - BFL's API terms give BFL a perpetual, non-exclusive licence to use your inputs and outputs, including for training.
   - BFL and Stability forbid removing provenance marks or Content Credentials.
   - OpenAI's IP indemnity excludes outputs that have been modified.
   - Google limits the API to professional or business use.
3. Native output size:
   - OpenAI: up to about 8.3 MP; above 2560×1440 is experimental.
   - Google (current models) and BFL FLUX 3: up to about 16.8 MP (4K).
   - Stability: about 1 MP.
4. OpenAI's current models are priced per token, at USD 30 per million image output tokens. **No per-image table is published for them.** The other three publish per-image prices.
5. USD 100/month (derived, standard rates) buys roughly 164 to 12,500 images, depending on provider, model and resolution (table in §6). Batch modes roughly double that for OpenAI and Google.
6. Provenance marks:
   - OpenAI: documents C2PA and SynthID, but doesn't say which generation models embed them.
   - Google: SynthID on every image.
   - BFL: C2PA on every API image.
   - Stability: C2PA via the API, but the only source is a 2024–25 report.

---

### Findings

Method notes:
- All sources were accessed on **2026-11-14**.
- "pub/upd" is the date shown on the page. "n/s" means no date is shown.
- Pages were read through a fetch tool that summarises them. Long pages were read in parts, as noted under gaps.
- **Confidence**: H means the primary text is explicit. M means the text was partial or undated, or the figure is derived. L means interpretation.

**Why these three alternatives** (criteria in brief order: terms → native resolution → published per-image price):
- **Google Gemini API:** Google doesn't claim ownership of outputs. Current models go up to 4K. Per-image prices are published by resolution.
- **BFL FLUX API:** Commercial use of outputs is stated outright. Up to 4K. Per-image prices are published by resolution tier.
- **Stability AI API:** Output rights are assigned, and the FAQ confirms commercial use. Credits have a fixed USD value. Native resolution is the lowest of the four, which is why it ranked third.
- **Not taken:** Ideogram's public pricing page didn't show API per-image prices when I accessed it. I didn't assess any other candidates (gap G-9).

#### 1. PS-TOOL-LIC (rights in outputs, commercial and stock use)

| # | Claim (paraphrased) | Source | pub/upd | Conf. |
|---|---|---|---|---|
| L1 | **OpenAI.** The Services Agreement covers organisations using the API. Customer owns its Output where law allows, and OpenAI assigns its rights, "if any" (§4.1). Customer is solely responsible for how Output is used (§4.3). | https://cdn.openai.com/osa/openai-services-agreement.pdf | v.010126 | M: the HTML page failed to load, so I can't confirm the PDF is current |
| L2 | **OpenAI.** Output may not be unique (§4.4). Output must not be used to build competing models (§3.3(e)). Usage Policies and Service Terms are incorporated (§16.1). The Agreement disclaims non-infringement (§12.2). | same | v.010126 | M |
| L3 | **OpenAI.** Service Terms §1(a): OpenAI indemnifies API customers against third-party IP claims over Output. Exclusions: customer knew or should have known; safety features disabled or ignored; Output **modified, transformed or combined** with non-OpenAI products; trademark claims arising from use in commerce; no rights in the Input. | https://openai.com/policies/service-terms/ | upd 2026-10-16 | H |
| L4 | **OpenAI.** Usage Policies ban using someone's likeness without consent where it could confuse authenticity, IP infringement, and deception. The page shows **effective 2026-11-20**, with the last changelog entry on 2026-10-21. | https://openai.com/policies/usage-policies/ | eff. 2026-11-20 | H |
| L5 | **OpenAI.** The Sharing & Publication Policy requires obvious AI disclosure for social media, livestreams and demos. It says nothing specific about images or stock. | https://openai.com/policies/sharing-publication-policy/ | n/s | M |
| L6 | **OpenAI.** Customer content isn't used to improve the services without the customer's explicit agreement (Agreement §4.2). | PDF as L1 | v.010126 | M |
| L7 | **Google.** Google won't claim ownership of generated content, and may generate the same or similar content for others. Users must not develop competing models. Professional or business use only, not consumer use. Users must be 18 or older and in an available region. The Prohibited Use Policy applies. No indemnity clause appears in these terms. | https://ai.google.dev/gemini-api/terms | eff. 2026-03-23; upd 2026-04-28 | H |
| L8 | **Google.** On paid services, prompts and responses aren't used to improve products; they are logged for a limited time for abuse detection. On unpaid services, humans may review content and it may be used for development. | same | same | H |
| L9 | **BFL.** The non-EU Developer Terms say the developer owns the Output (§3(b), §4(b)). Output may be used for personal or commercial purposes, subject to the terms and the law (§4(b)). Output may not be unique (§3(b)(i)). BFL's disclaimer of ownership is not IP clearance (§3(b)(iii)). | https://bfl.ai/legal/developer-terms-of-service | rev. 2026-08-04 | H |
| L10 | **BFL.** No using Output to train, distil or fine-tune other models (§6(c)). No deepfakes or images of individuals without consent (§3(b), §6(j)). No removing Content Credentials, and no presenting Output as human-made (§6(i)). Non-infringement is disclaimed (§11(a)). The developer indemnifies BFL, including for use or distribution of Output (§12(a)). EU residents have separate EU terms. | same | same | H |
| L11 | **BFL.** The FLUX API Service Terms §2(b) give BFL a perpetual, irrevocable, worldwide, **non-exclusive**, sublicensable licence to developer Inputs and Outputs, including for training its models. No opt-out appears on the page. Prepaid credits are non-refundable (§3). | https://bfl.ai/legal/flux-api-service-terms | 2026-08-04 | H |
| L12 | **Stability.** The Terms cover the API. The user keeps ownership of submitted content, and Stability assigns its rights in Outputs, "if any", subject to compliance (§4(a)). Outputs may be similar across users (§4(a)). | https://stability.ai/terms-of-service | eff. 2026-09-30 | H |
| L13 | **Stability.** No using Outputs for competing models (§3(b)(2)). No reselling or sublicensing the *Services or API* (§3(b)(3)). No presenting AI Outputs as human-made, and no removing AI watermarks or provenance (§3(b)(9)–(10)). Stability may use content to improve its services, with an opt-out (§4(c)). Provided "as is" (§11). | same | same | H |
| L14 | **Stability.** The FAQ says outputs may be used commercially provided they don't infringe anyone's copyright. | https://docs.stability.ai/faq.md | n/s | M |
| L15 | **Stability.** The Community licence's USD 1M revenue threshold is framed around self-hosted models. The page doesn't say it applies to API use. | https://stability.ai/license | n/s | L (interpretation) |

*Interpretation (not legal advice; professional review may be needed):*
- No provider's API terms names stock-agency licensing or resale of outputs. The assignment or ownership wording plus the general commercial-use wording (explicit for BFL and Stability) *suggests* stock licensing is not prohibited by the generators.
- A stock contributor licenses images to an agency. It does not resell the API, so Stability §3(b)(3) seems unlikely to apply. This is interpretation only.
- BFL's non-exclusive licence back (L11) and the "outputs may not be unique" clauses in all four terms may matter for agency warranties about rights or exclusivity. Check against T-0001's agency terms.
- Difference from consumer terms (asked for in the brief): the API side has an output IP indemnity (L3) and incorporates the Sharing & Publication Policy. I couldn't load OpenAI's consumer Terms of Use, so the side-by-side comparison is left to T-0002.

#### 2. PS-TOOL-SPEC (sizes, formats, rate limits)

| # | Claim | Source | pub/upd | Conf. |
|---|---|---|---|---|
| S1 | **OpenAI.** Current models are `gpt-image-2.6-sunburst` and `-flare` (released 2026-11-04), and `gpt-image-2.5-sunburst` and `-flare` (2026-09-08; pinned snapshot `…-2026-09-08`). Access is through the Image API (generations and edits) and the image tool in the Responses API. | https://developers.openai.com/api/docs/changelog ; https://developers.openai.com/api/docs/models/gpt-image-2.5-flare | 2026-11-04 / 2026-09-08 | H |
| S2 | **OpenAI.** Sizes for 2.5 and 2.6: recommended 1024², 1536×1024 and 1024×1536. Custom sizes must have sides in multiples of 16, aspect between 1:3 and 3:1, an edge of at most 3840 px, and 655,360 to 8,294,400 total pixels. Above 2560×1440 is **experimental**. | https://developers.openai.com/api/docs/guides/image-generation | n/s | H |
| S3 | **OpenAI.** Formats are png (default), jpeg and webp, with compression 0–100 for jpeg and webp. Transparent backgrounds need png or webp. SVG works on generations only, with n=1 (2.6 models). GIF has 2–16 frames. Quality settings: low, medium, high, xhigh, max, auto. Complex prompts can take up to about 2 minutes. | same | n/s | H |
| S4 | **OpenAI.** Images per minute (IPM) for 2.5 and gpt-image-2: Build tier 20, Launch 150, Grow 250. The Free tier is not supported. The 2.6 model pages give no numbers and point to the organisation's limits page. | model pages, as S1 ; https://developers.openai.com/api/docs/models/gpt-image-2.6-flare | n/s | H (2.5) / gap (2.6) |
| S5 | **OpenAI.** Tiers are set by total credit purchases: Build $5 (USD 500/month usage cap), Launch $100, Grow $500. Upgrades are automatic. | https://developers.openai.com/api/docs/guides/rate-limits | n/s | H |
| S6 | **OpenAI.** Retirements: `gpt-image-2` deprecation notice 2026-11-10, shutdown **2027-02-10**. `gpt-image-1.5` and `-1-mini` shut down **2026-12-01**. `gpt-image-1` was shut down 2026-10-23. dall-e-2 and dall-e-3 were shut down 2026-05-12. | https://developers.openai.com/api/docs/deprecations | notices as listed | H |
| S7 | **Google.** Current models: Nano Banana 2.1 (`gemini-nano-banana-2.1`, stable), `gemini-3.1-flash-image`, `gemini-3-pro-image`, `gemini-3.1-flash-lite-image` (1K only), and `gemini-2.5-flash-image` (legacy). **Imagen has been shut down** in the Gemini API. | https://ai.google.dev/gemini-api/docs/image-generation ; https://ai.google.dev/gemini-api/docs/imagen | upd 2026-10-26 / 2026-09-17 | H |
| S8 | **Google.** Nano Banana 2.1 and 3.1 Flash Image support 14 aspect ratios from 1:8 to 8:1. Examples: 1:1 is 1024² at 1K, 2048² at 2K and 4096² at 4K. 3:2 is 5056×3392 at 4K. 16:9 is 5504×3072 at 4K. 3.1 Flash Image adds a 512 px tier. Gemini 3 Pro Image: 10 ratios, 1K, 2K and 4K. 2.5 Flash Image: about 1 MP only (for example 1248×832). | same (image-generation) | upd 2026-10-26 | H |
| S9 | **Google.** The examples show image/png and image/jpeg; no full format list is given. The model may not return the exact number of images requested. Gemini 3 image models always use thinking, may produce up to 2 interim images, and **thinking tokens are billed**. | same | same | M |
| S10 | **Google.** Limits apply per project (RPM, TPM, RPD, plus IPM for image models). Per-model values appear only in AI Studio. Tier 1 needs linked billing (USD 250 cap). Tier 2 needs USD 100 paid and 3 days. Batch API: 100 concurrent batch requests. The page says limits aren't guaranteed. | https://ai.google.dev/gemini-api/docs/rate-limits | upd 2026-10-28 | H |
| S11 | **BFL.** FLUX 3 Image (launched 2026-10-01) has resolution tiers `768sq`, `1k` (default), `1.5k`, `2k` and `4k`. Width and height can be set from 256 to 6256 px, up to 16,822,272 pixels (4,194,304 with reference images). Aspect ratios run from 21:9 to 9:21. FLUX 3 Image Klein (2026-10-15) also outputs up to 4K. | https://docs.bfl.ai/api-reference/utility/generate-an-image-with-flux-3 ; https://docs.bfl.ml/release-notes | 2026-10-01 / 10-22 / 10-15 | H |
| S12 | **BFL.** Most endpoints allow at most 24 concurrent requests. On 429, back off exponentially. Result delivery URLs **expire after 10 minutes**. Regional endpoints: api.bfl.ai (global), api.eu.bfl.ai, api.us.bfl.ai. | https://docs.bfl.ml/api_integration/integration_guidelines | n/s | H |
| S13 | **Stability.** Ultra, Core and SD3 (aspect_ratio parameter) output about 1 MP. Examples: 1024×1024, 1216×832 (3:2), 1344×768 (16:9), 832×1216 (2:3). Nine ratios from 21:9 to 9:21. | https://kb.stability.ai/knowledge-base/understanding-aspect-ratios-in-our-apis | n/s (© 2025) | M |
| S14 | **Stability.** 150 requests per 10 seconds. Exceeding that returns 429 and blocks requests for 60 s. Async results are stored for 24 h. Moderated outputs come back blurred with finish_reason CONTENT_FILTERED. | https://docs.stability.ai/api-reference ; FAQ, as L14 | n/s | H |

*Derived (batch fit, for AC4):*
- OpenAI Build tier: a 200-image batch takes at least 200 ÷ 20 IPM = 10 minutes. Launch tier: about 1.3 minutes.
- Stability: 200 requests fit within limits in about 14 s at the cap (200 ÷ 150 per 10 s).
- BFL and Google throughput depends on latency or AI Studio values that aren't published here.

*Native resolution (MP):*

| Provider | Range |
|---|---|
| OpenAI | 1.05 to 8.29 |
| Google | 1.05 to about 17.1 |
| BFL | about 0.6 to 16.8 |
| Stability | about 1.0 |

**Whether any of these meets an agency's minimum is open and depends on T-0001's specs.** I haven't assumed it does.

#### 3. PS-TOOL-PRICE (per-image price; USD)

| # | Claim | Source | pub/upd | Conf. |
|---|---|---|---|---|
| P1 | **OpenAI 2.5 and 2.6.** Image output USD 30 per million tokens, image input 8, text input 5. Batch output is 15 (stated on the 2.5 pages; shown in the pricing page's Batch tab). **No per-image table for size or quality.** The page notes token use varies by model and quality. The calculator's only example: 823 output tokens ≈ USD 0.02469, with size and quality not stated. | https://developers.openai.com/api/docs/pricing ; guide, as S2 | n/s | H (rates) / M (example) |
| P2 | **OpenAI gpt-image-2** (deprecated, shutdown 2027-02-10), per image, low / medium / high. 1024²: 0.006 / 0.053 / 0.211. 1024×1536 and 1536×1024: 0.005 / 0.041 / 0.165, as written. Larger sizes have no published price. Batch is 50% off (changelog 2026-04-21). | guide, as S2 ; changelog | 2026-04-21 | H |
| P3 | **Google 3.1 Flash Image**, standard / batch: 0.5K 0.045 / 0.022; 1K 0.067 / 0.034; 2K 0.101 / 0.050; 4K 0.151 / 0.076. | https://ai.google.dev/gemini-api/docs/pricing | upd 2026-06-02 | H |
| P4 | **Google 3 Pro Image**, standard / batch: 1K and 2K 0.134 / 0.067; 4K 0.24 / 0.12. **2.5 Flash Image**: 0.039 / 0.0195 (1K only). There's no free tier for image models. | same | same | H |
| P5 | **Google.** The pricing page still lists Imagen 4 at 0.02 (Fast), 0.04 (Standard) and 0.06 (Ultra), but Imagen is shut down (S7). No price is listed for Nano Banana 2.1 or Flash Lite Image. | same | same | H (as stated) |
| P6 | **BFL FLUX 3 Image**, per image: 768² 0.041, 1K 0.048, 1.5K 0.07, 2K 0.10, 4K 0.607. **Klein**: 0.008, 0.009, 0.011, 0.014, 0.036. Every aspect ratio within a tier costs the same. Custom sizes bill at the smallest tier that covers them; anything above about 4 MP bills at the 4K price. Failed or moderated outputs aren't charged. | https://bfl.ai/pricing ; https://docs.bfl.ai/quick_start/pricing | n/s (© 2026) | H (Klein confirmed by release notes) |
| P7 | **BFL FLUX.2 [pro]**: 0.03 for the first MP plus 0.015 per additional MP. 1 credit = USD 0.01. | same | n/s | H (price) / gap (max size) |
| P8 | **Stability**, 1 credit = USD 0.01. Ultra 8 credits (0.08); Core 3 (0.03); SD3.5 Large 6.5; Large Turbo 4; Medium 3.5; Flash 2.5. Fast Upscaler 2 credits. The page notes prices are subject to change. | https://docs.stability.ai/pricing | n/s | H |

#### 4. PS-TOOL-PROV (embedded provenance and watermarks)

| # | Claim | Source | pub/upd | Conf. |
|---|---|---|---|---|
| V1 | **OpenAI.** Documents C2PA Content Credentials (signed metadata) and SynthID (embedded in the pixels) as provenance signals. Provides a verification endpoint, `POST /v1/content_provenance_checks`, and openai.com/verify. Editing or conversion can remove C2PA. **The page doesn't say which generation models or endpoints embed which signal.** | https://developers.openai.com/api/docs/guides/content-provenance | n/s | M |
| V2 | **Google.** All generated images carry a SynthID watermark. C2PA isn't mentioned. | image-generation guide, as S7 | upd 2026-10-26 | H |
| V3 | **BFL.** C2PA is attached to images from every API endpoint that returns a final image. The manifest records the AI-generation assertion, model and version, timestamp and a pixel hash, but not the prompt. A soft-binding watermark is optionally embedded. Editing, cropping or compression breaks the hash binding. The terms allow BFL to embed credentials (§3(b)(iv)) and forbid removing them (§6(i)). | https://help.bfl.ai/articles/3705384267-c2pa-in-flux-generated-images ; Developer Terms | "updated 3 months ago" (≈ Aug 2026, derived) | H |
| V4 | **Stability.** Images from the API get C2PA metadata (generative-AI tool, model and version), sealed with a Stability certificate. No invisible watermark is described. The terms forbid removing watermarks or provenance (§3(b)(10)). | https://stability.ai/news/stability-ais-annual-integrity-transparency-report ; ToS | "Sep 17", year not shown; covers Apr 2024–Apr 2025 | M (stale) |

#### 5. Access and authentication (facts bearing on where automation runs; no design here)

| # | Claim | Source | pub/upd | Conf. |
|---|---|---|---|---|
| A1 | **OpenAI.** Bearer API key (`OPENAI_API_KEY`). API Organization Verification may be required before using GPT Image models. | guide, as S2 | n/s | H |
| A2 | **OpenAI.** Ukraine is listed as supported "with certain exceptions"; the exceptions aren't named. | https://developers.openai.com/api/docs/supported-countries | n/s | H |
| A3 | **Google.** Key goes in the `x-goog-api-key` header or the `GEMINI_API_KEY`/`GOOGLE_API_KEY` environment variables. Keep keys server-side. Keys can be restricted to the API and to IP addresses. Batch turnaround is up to 24 h. | https://ai.google.dev/gemini-api/docs/api-key | upd 2026-10-27 | H |
| A4 | **Google.** Ukraine is on the list of available regions. | https://ai.google.dev/gemini-api/docs/available-regions | upd 2026-10-22 | H |
| A5 | **BFL.** `x-key` header. Asynchronous: you poll `polling_url` or use webhooks. Results must be downloaded within 10 minutes (S12). | as S11, S12 | n/s | H |
| A6 | **Stability.** Bearer key. 401 means a bad key; 402 means the account is out of credits. Prepaid credits. | API reference ; FAQ | n/s | H |

#### 6. Neutral comparison table

**Derived figures.** Images per month is N = floor(100 ÷ p), where p is the published per-image price in USD.
- Excluded: text/image input tokens, Gemini thinking tokens and interim images, OpenAI streaming partials, taxes and FX, retries.
- For OpenAI 2.5 and 2.6: p = T_out × 30 ÷ 1,000,000, so N = floor(3,333,333 ÷ T_out), or floor(6,666,666 ÷ T_out) in batch. T_out is the output token count, which isn't published per size and quality.

| API / model | Native max (MP) | Size or quality | p (USD) | N per USD 100 (derived) | Batch N | Licence notes (see §1) | Provenance |
|---|---|---|---|---|---|---|---|
| OpenAI gpt-image-2.6 / 2.5 | 8.29 (>3.7 MP experimental) | Calculator example, 823 tokens | 0.02469 | 4,050 | 8,100 | Ownership assigned; IP indemnity excludes modified output | C2PA and SynthID documented; per-model use not stated |
| ″ (hypothetical T_out, arithmetic only) | | 1,000 / 5,000 / 10,000 tokens | 0.03 / 0.15 / 0.30 | 3,333 / 666 / 333 | ×2 | | |
| OpenAI gpt-image-2 (shutdown 2027-02-10) | flexible | 1024² low / med / high | 0.006 / 0.053 / 0.211 | 16,666 / 1,886 / 473 | about ×2 | as above | as above |
| ″ | | 1536×1024 low / med / high | 0.005 / 0.041 / 0.165 | 20,000 / 2,439 / 606 | about ×2 | | |
| Google 3.1 Flash Image | ~17.1 | 0.5K / 1K / 2K / 4K | 0.045 / 0.067 / 0.101 / 0.151 | 2,222 / 1,492 / 990 / 662 | 4,545 / 2,941 / 2,000 / 1,315 | No ownership claim; business use only; no indemnity in these terms | SynthID always |
| Google 3 Pro Image | ~16.8 | 1K or 2K / 4K | 0.134 / 0.24 | 746 / 416 | 1,492 / 833 | as above | SynthID |
| Google 2.5 Flash Image (legacy) | ~1.05 | 1K | 0.039 | 2,564 | 5,128 | as above | SynthID |
| BFL FLUX 3 Image | 16.8 | 768² / 1K / 1.5K / 2K / 4K | 0.041 / 0.048 / 0.07 / 0.10 / 0.607 | 2,439 / 2,083 / 1,428 / 1,000 / 164 | n/a | Developer owns; commercial use stated; licence back to BFL incl. training | C2PA always; removal banned |
| BFL FLUX 3 Image Klein | 16.8 | same tiers | 0.008 / 0.009 / 0.011 / 0.014 / 0.036 | 12,500 / 11,111 / 9,090 / 7,142 / 2,777 | n/a | as above | as above |
| BFL FLUX.2 [pro] | max not verified | 1 MP / 4 MP | 0.03 / 0.075 | 3,333 / 1,333 | n/a | as above | as above |
| Stability Ultra / Core | ~1.0 | fixed | 0.08 / 0.03 | 1,250 / 3,333 | n/a | Rights assigned; commercial use per FAQ; training opt-out | C2PA (2024–25 source); removal banned |
| Stability SD3.5 Large / Turbo / Medium / Flash | ~1.0 | fixed | 0.065 / 0.04 / 0.035 / 0.025 | 1,538 / 2,500 / 2,857 / 4,000 | n/a | as above | as above |

Rate limits are in S4/S5 (OpenAI), S10 (Google), S12 (BFL) and S14 (Stability). Authentication is in A1–A6.

---

### Contradictions and gaps

**Contradictions:**
- **C-1 (Google):** The pricing page (updated 2026-06-02) still prices Imagen 4 and has no price for Nano Banana 2.1. The docs (2026-09-17 and 2026-10-26) say Imagen is shut down and Nano Banana 2.1 is stable. The rate-limit page calls 3.1 Flash Image and 3 Pro Image "Preview"; the other pages use non-preview IDs.
- **C-2 (OpenAI):** In the gpt-image-2 table, portrait and landscape sizes cost less than square (P2). It's reported as written.
- **C-3 (OpenAI):** The model pages list endpoints unrelated to images, such as embeddings and audio. This is probably a page template. The guide only names the Image API and the Responses tool.
- **C-4 (OpenAI):** The Usage Policies page shows an effective date of 2026-11-20, which is after the access date.
- **C-5 (BFL):** The Developer Terms give ownership and commercial use to the developer (L9). The Service Terms give BFL a broad licence back, including training, with no opt-out (L11). This isn't strictly a conflict, but it is a tension.

**Gaps:**
- **G-1:** No published OpenAI per-image price or token count for 2.5 or 2.6 at any size or quality. This needs measuring from the API's usage field.
- **G-2:** No rate limits on the OpenAI 2.6 model pages.
- **G-3:** Which provenance signals OpenAI 2.6 actually embeds isn't confirmed. The help article failed to load.
- **G-4:** The OpenAI Services Agreement and consumer Terms web pages didn't load. I used the PDF (v.010126); the consumer comparison is left to T-0002.
- **G-5:** Google per-model IPM appears only in AI Studio, and no price is published for Nano Banana 2.1 or Flash Lite.
- **G-6:** BFL FLUX 3 output format isn't documented in the pages I read, and the FLUX.2 maximum size wasn't verified.
- **G-7:** Stability output formats and current provenance practice aren't documented in pages I could reach. The resolution page is undated.
- **G-8:** Availability in Ukraine wasn't checked for BFL or Stability. OpenAI's "exceptions" aren't named.
- **G-9:** Candidate survey isn't exhaustive (Ideogram's price didn't render; no others assessed).
- **G-10:** Parts of long pages were read in segments. The OpenAI deprecations page was read up to 100k of 111k characters, and the changelog up to 100k of 132k.

### Implications

These are options for the decision-maker, each with a predicted impact level:
1. **Choose a provider and model from §6 (S).** It's the Principal's choice under DR-0007 and DR-0008.
2. **Post-processing vs provenance (I, possibly Lw):**
   - Resizing, upscaling or converting can break or strip C2PA (V1, V3).
   - BFL and Stability forbid removing or altering credentials (L10, L13).
   - OpenAI's indemnity excludes modified output (L3).
   - RS-PS-06 may need a rule on keeping original files and credentials. If an existing rule conflicts, send it to Arbitration under L2§6.
3. **Model churn (I, or Lw if the L6§5.2 default changes):** gpt-image-2 was deprecated about 7 months after release. Shorter refresh briefs work within current rules; changing the default TTL is a law change.
4. **Pinning versions for provenance records (I):** OpenAI 2.5 offers dated snapshots, 2.6 only an alias, and BFL `version: latest`. This affects how RS-PS-04 records model and version under L6§3.2.
5. **Licence back, non-unique outputs and agency warranties (S; legal review advised):** Check against T-0001's contributor agreements.
6. **Eligibility from Ukraine (S):** Close G-8 before selecting.

### Facts for register

Status for every row: UNVERIFIED. All proposed TTLs follow L6§5.2.

| F-? | Statement | Scope | Source | TTL |
|---|---|---|---|---|
| F-? PS-TOOL-LIC-openai | Customer owns Output and OpenAI assigns its rights (if any); Output may not be unique; no competing models; Policies incorporated; IP indemnity with exclusions, including modified output; no express stock clause | OpenAI API | OSA PDF v.010126 ; service-terms (2026-10-16) ; usage-policies (eff. 2026-11-20) | 90 d |
| F-? PS-TOOL-SPEC-openai | 2.5/2.6 sizes: multiples of 16, 1:3–3:1, ≤3840 px edge, 0.66–8.29 MP, >2560×1440 experimental; png/jpeg/webp (+svg/gif); IPM 20/150/250 by tier (2.5); gpt-image-2 shutdown 2027-02-10 | OpenAI API | image-generation guide ; model pages ; deprecations | 180 d |
| F-? PS-TOOL-PRICE-openai | 2.5/2.6: USD 30 per 1M image output tokens (15 batch); no per-image table; gpt-image-2 table as P2 | OpenAI API | pricing ; guide | 30 d |
| F-? PS-TOOL-PROV-openai | C2PA and SynthID documented; per-model embedding not stated; verification endpoint exists | OpenAI API | content-provenance guide | 180 d |
| F-? PS-TOOL-LIC-gemini | Google won't claim ownership; similar outputs possible; business use only; 18+; available regions; no competing models; no indemnity in these terms | Gemini API (paid) | gemini-api/terms (2026-04-28) | 90 d |
| F-? PS-TOOL-SPEC-gemini | Models and resolutions as S7/S8; Imagen shut down; per-project limits, IPM in AI Studio | Gemini API | image-generation (2026-10-26) ; rate-limits (2026-10-28) | 180 d |
| F-? PS-TOOL-PRICE-gemini | Per-image prices as P3/P4; batch 50%; thinking tokens billed | Gemini API | pricing (2026-06-02) | 30 d |
| F-? PS-TOOL-PROV-gemini | SynthID on all generated images | Gemini API | image-generation | 180 d |
| F-? PS-TOOL-LIC-bfl | Developer owns Output; commercial use permitted; non-unique; no training other models; no removing credentials; BFL non-exclusive licence incl. training; user indemnifies BFL | BFL API, non-EU | developer-terms ; flux-api-service-terms (2026-08-04) | 90 d |
| F-? PS-TOOL-SPEC-bfl | FLUX 3 Image tiers up to 4K, ≤16.82 MP, 21:9–9:21; 24 concurrent; 10-min result URLs; output format not documented | BFL API | API ref ; integration guide ; release notes | 180 d |
| F-? PS-TOOL-PRICE-bfl | Per-image tier prices as P6/P7 | BFL API | bfl.ai/pricing | 30 d |
| F-? PS-TOOL-PROV-bfl | C2PA on all API image outputs; optional soft-binding watermark | BFL API | help.bfl.ai C2PA article | 180 d |
| F-? PS-TOOL-LIC-stability | Rights in Outputs assigned (if any); commercial use per FAQ; no presenting as human-made or removing provenance; training opt-out | Stability API | terms-of-service (eff. 2026-09-30) ; FAQ | 90 d |
| F-? PS-TOOL-SPEC-stability | About 1 MP, 9 ratios; 150 requests per 10 s; 24 h result storage | Stability API | KB aspect ratios ; API reference | 180 d |
| F-? PS-TOOL-PRICE-stability | 1 credit = USD 0.01; credit costs as P8 | Stability API | docs.stability.ai/pricing | 30 d |
| F-? PS-TOOL-PROV-stability | C2PA via API (source covers 2024–25; flag stale) | Stability API | transparency report | 180 d (refresh first) |

### Open questions
1. What are the real output token counts for OpenAI 2.6 at each candidate size and quality? (G-1)
2. Does each candidate's native resolution meet the agency minimums from T-0001?
3. Is each API available, and payable, from Ukraine? (G-8)
4. Should post-processing preserve or re-sign C2PA, and how does that sit with L10, L13 and L3?
5. What is BFL's FLUX 3 output format, and Google's IPM per project? (G-5, G-6)

```
=== END RESEARCH ===
```

### QBATCH (non-blocking; for the orchestrator before acceptance)
- **Q-1:** The brief doesn't state a required confidence level. Is it right to treat all facts as UNVERIFIED pending A1 and the OpenAI cross-check (P-RES§5)?
- **Q-2:** Should models that are deprecated but still running stay in the comparison? These are gpt-image-2 (shutdown 2027-02-10) and Gemini 2.5 Flash Image (legacy). I included them with flags.
- **Q-3:** Stability ranks low on native resolution. Should a follow-up brief look at one more higher-resolution candidate (G-9)?
- **Q-4:** Ukraine availability for BFL and Stability is outside this brief's stated scope, but it bears on the choice. Should it go to T-0003 or a new task?
