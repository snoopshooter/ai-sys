<!-- artifact: PS-MAIN-A-0002 · task: PS-MAIN-T-0002 · revision: r1 · status: SUBMITTED (in A1 audit) · stamp: K@1.0.0 DC-PS@1.0.0 L6@1.0.0 P-RES@1.0.0 · filed by ORCH-PS-MAIN 2026-11-14 · producer: researcher (Claude Opus) -->

RECEIPT (P-RES§2.1)

- **Question:** What do OpenAI's own sources establish for PS-TOOL-LIC-chatgpt (rights in, and commercial use of, ChatGPT images, including stock licensing), PS-TOOL-SPEC-chatgpt (sizes, aspect ratios, format and limits on Plus) and PS-TOOL-PROV-chatgpt (C2PA, watermarks and whether they survive editing)? And does automated generation need the separately billed API, and on what price basis?
- **Decision informed:** Whether ChatGPT image generation meets L6§3.3 / DC-PS§3.7. The facts also feed post-processing (RS-PS-06), AI labelling, and the choice between manual Plus use and the API (budget Q-0002).
- **Scope:** OpenAI terms, policies, help centre, announcements, system cards and API docs only. The plan is ChatGPT Plus. Versions are as found on 2026-11-14. Agency policies and other generators are excluded.
- **Required confidence:** One authoritative primary source per key claim. All facts stay UNVERIFIED until the P-RES§5 cross-check.
- **Budget:** one session.
- **Questions:** None blocking. The QBATCH is at the end, as instructed.

```
=== RESEARCH PS-MAIN-T-0002 ===
stamp: K@1.0.0 DC-PS@1.0.0 L6@1.0.0 P-RES@1.0.0 · brief: PS-MAIN-T-0002 · risk R1 · from: RES to: ORCH-PS-MAIN
```

**question** · What rights and commercial-use terms apply to images made in ChatGPT on Plus, including licensing them through stock agencies? What are the output specs and limits on Plus? What provenance signals do the images carry? Does automation need the separately billed API, and how is it priced?
**decision informed** · Whether ChatGPT image generation meets L6§3.3 / DC-PS§3.7. Also inputs to RS-PS-06 (post-processing), DL-PS-2§4 (labelling) and the manual-or-API budget choice (Q-0002).

**answer** · confidence: **medium**. The terms that probably apply to the Principal (ROW) could not be read, the specs are not published, and pages were read through a summarising fetch tool.
1. **Rights:** Under the current Europe Terms of Use, the user owns the output. OpenAI assigns whatever rights it has in it, "if any", to the extent the law allows. The output may not be unique. The ROW Terms (users outside the EEA, Switzerland and UK) failed on six attempts.
2. **Commercial use:** No OpenAI text I read forbids selling or licensing image output, and none mentions stock agencies. Commercial or business use by an individual brings in a Business Use addendum (liability cap, indemnity, California law). The limits that matter are: no passing output off as human-made, no likeness without consent, and no IP infringement.
3. **Specs:** ChatGPT Images 2.5 is on all tiers and supports any aspect ratio. Pixel size, download format and a numeric Plus limit are not published anywhere I checked.
4. **Provenance:** Images from ChatGPT, Codex and the API carry C2PA metadata plus an invisible SynthID watermark. Editing, conversion or sharing can remove the C2PA metadata. SynthID "may survive" some changes. No visible watermark is documented.
5. **Automation:** Plus includes no API access or credits. The API is billed separately and priced per token. Only Pro and Business plans get API credits.

**findings** (all accessed 2026-11-14. Confidence: high = primary page read directly; medium = primary page but an absence finding, a relative date, or a stale page; low = lead only)

*Rights and ownership (AC1)*

| # | Claim (paraphrased) | Source | Published / updated | Conf. |
|---|---|---|---|---|
| 1 | Europe Terms: as between the user and OpenAI, and to the extent the law allows, the user keeps rights in Input and owns Output. OpenAI assigns its right, title and interest in Output, "if any". The terms cover EEA and Swiss residents (OpenAI Ireland Ltd) and UK residents (OpenAI OpCo, LLC). | [Europe Terms of Use](https://openai.com/policies/eu-terms-of-use/) | No date on page | high |
| 2 | Conditions: output may not be unique and others may get similar output. The assignment does not cover other users' output or Third Party Output. The user must hold the rights to any Input, such as uploaded reference images. | same | same | high |
| 3 | OpenAI may use Content to provide and improve its services, including training. Users can opt out in settings. | same | same | high |
| 4 | ROW Terms of Use: **not read** (site error on six attempts, including variant URLs and the 2024-12-11 revision). Lead only: a third-party copy of the 11 Dec 2024 ROW version has the same ownership clause and no commercial-use addendum. | [ROW Terms](https://openai.com/policies/row-terms-of-use/) · lead: [ScanCode copy](https://scancode-licensedb.aboutcode.org/openai-tou-20241211.html) | Lead version 2024-12-11 | low |
| 5 | Help centre: OpenAI will not claim copyright in content you generate with the API, and refers readers to the Terms. | [Help 5008634](https://help-lb.openai.com/en/articles/5008634-will-openai-claim-copyright-over-what-outputs-i-generate-with-the-api) | "12 days ago" ≈ 2026-11-02 | medium |

*Commercial use and usage limits (AC2)*

| # | Claim (paraphrased) | Source | Published / updated | Conf. |
|---|---|---|---|---|
| 6 | The Europe Terms do not expressly prohibit selling, licensing or distributing Output. Their ban on selling covers the Services themselves. Stock agencies are not mentioned. | [Europe Terms](https://openai.com/policies/eu-terms-of-use/) | No date | medium (absence) |
| 7 | The scope covers individuals' use, with personal non-commercial use by consumers given as an example. A "Commercial and business use" section applies a Business Use addendum to any commercial use and makes it prevail on conflict. The addendum excludes indirect damages, caps liability at the greater of 12 months' fees or USD 100, requires business users to indemnify OpenAI, and sets California law with San Francisco courts. It does not require a business plan. | same | same | high |
| 8 | Prohibited with Output: presenting it as human-generated, using it to build competing models, and automatically or programmatically extracting data or Output. Use of OpenAI's name and logo must follow the Brand Guidelines. | same | same | high |
| 9 | Service Terms have no image-specific terms. The only explicit non-commercial limit is on ChatGPT Voice output. The rule against removing AI-origin indicators covers voice only. | [Service terms](https://openai.com/policies/service-terms/) | 2026-10-16 | high |
| 10 | Usage Policies: no use of someone's likeness, including a photorealistic image, without consent; no attempts to infringe others' IP; no deceit, fraud, spam or impersonation. Public figures, trademarks and artist styles are not named. | [Usage policies](https://openai.com/policies/usage-policies/) | Page shows the version effective 2026-11-20 (changelog 2026-10-21; previous version 2025-10-29) | high |
| 11 | System cards: realistic deepfakes of real people (political, sexual or other sensitive images) violate policy and are blocked at the prompt and image layers. Characters, brands and artist styles are not addressed. | [Images 2.0 card](https://deploymentsafety.openai.com/chatgpt-images-2-0/chatgpt-images-2-0.pdf) · [Images 2.5 card](https://deploymentsafety.openai.com/chatgpt-images-2-5/chatgpt-images-2-5.pdf) | 2026-04-21 · 2026-09-08 | high |
| 12 | Sharing & publication policy: review content before sharing, attribute it to your name or company, and clearly state that it is AI-generated. The text is API- and written-content-oriented and never mentions images. | [Sharing & publication policy](https://openai.com/policies/sharing-publication-policy/) | No date | medium (applicability unclear) |
| 13 | OpenAI Academy: crediting OpenAI is not required for generated images. Use should follow the usage policies. It suggests asking for generic designs rather than imitating a brand. | [Creating images with ChatGPT](https://openai.com/academy/image-generation/) | 2026-04-10 | high |

*Output specs on Plus (AC3)*

| # | Claim (paraphrased) | Source | Published / updated | Conf. |
|---|---|---|---|---|
| 14 | ChatGPT image generation is ChatGPT Images 2.5, available on all tiers. "Images with thinking" is for Plus, Pro and Business. Images can be made in any aspect ratio, using the picker or the prompt. The Save button downloads the image. | [Images in ChatGPT](https://help-lb.openai.com/en/articles/11084440) · [Release notes](https://help-lb.openai.com/en/articles/6825453-chatgpt-release-notes) | Help "5 h ago" ≈ 2026-11-14 · notes 2026-09-08 | high |
| 15 | **Pixel dimensions or resolution in ChatGPT: NOT FOUND.** Pages checked: #14 sources; announcements for [Images 2.5](https://openai.com/index/introducing-chatgpt-images-2-5/), [Images 2.0](https://openai.com/index/introducing-chatgpt-images-2-0/) (which shows Horizontal, Square and Vertical options), [Dec 2025 Images](https://openai.com/index/new-chatgpt-images-is-here/) and [4o](https://openai.com/index/introducing-4o-image-generation/); both system cards; [capabilities overview](https://help.openai.com/en/articles/9260256-chatgpt-capabilities-overview); [Plus plan page](https://chatgpt.com/plans/plus/); Academy page. Lead only: a [community thread](https://community.openai.com/t/question-regarding-image-generation-size-in-chatgpt/1407407) from Oct 2026 reports about 1.57 MP, e.g. 1024×1536. | — | — | n/a |
| 16 | **Download file format: NOT FOUND** on the same pages. | — | — | n/a |
| 17 | Plus limits: no number is published. The plans page is qualitative only: Free limited, Go more, Plus more complex and faster with Thinking, Pro unlimited. A release note says image limits were unchanged by Images 2.5. | [Plus plan page](https://chatgpt.com/plans/plus/) · [Release notes](https://help-lb.openai.com/en/articles/6825453-chatgpt-release-notes) | No date · 2026-09-08 | medium |
| 18 | For reference, API only (not Plus): standard sizes are 1024², 1536×1024 and 1024×1536. gpt-image-2 and 2.5 accept custom sizes (multiples of 16, ratio between 1:3 and 3:1, max 3840×2160, experimental above 2560×1440). Formats are png (default), jpeg, webp, gif and svg. Transparent backgrounds need png or webp. | [Create image reference](https://developers.openai.com/api/reference/resources/images/methods/generate/) · [Image generation guide](https://developers.openai.com/api/docs/guides/image-generation) | No date | high |

*Provenance (AC4)*

| # | Claim (paraphrased) | Source | Published / updated | Conf. |
|---|---|---|---|---|
| 19 | Images from ChatGPT, Codex and the API carry both C2PA Content Credentials and a SynthID watermark. No visible watermark is mentioned. Verification is at openai.com/verify. A positive result shows OpenAI origin only; a negative result does not rule it out. | [Provenance signals help](https://help-lb.openai.com/en/articles/8912793-c2pa-and-synthid-in-openai-generated-images) | "8 h ago" ≈ 2026-11-14 | high |
| 20 | Images 2.5 card: C2PA is applied under the C2PA Conformance Program. Google DeepMind's SynthID is applied across ChatGPT, Codex and the API as a complement to C2PA, which is easier to strip. The Images 2.0 card (2026-04-21) described an unnamed imperceptible watermark. | [Images 2.5 card](https://deploymentsafety.openai.com/chatgpt-images-2-5/chatgpt-images-2-5.pdf) | 2026-09-08 | high |
| 21 | Survival: editing, converting or sharing can remove C2PA. SynthID may survive some transformations. Compression, cropping, screenshots, metadata removal and format conversion can erase or weaken either signal. The manifest records issuer, model and generation time where available. A provenance-check API exists (`POST /v1/content_provenance_checks`). | [Content provenance guide](https://developers.openai.com/api/docs/guides/content-provenance) | No date | high |
| 22 | No OpenAI term I read prohibits removing C2PA or watermarks from images. | #6, #9 sources | — | medium (absence) |

*Automation and API (AC5)*

| # | Claim (paraphrased) | Source | Published / updated | Conf. |
|---|---|---|---|---|
| 23 | Plus costs USD 20 a month and includes no API access or credits. The API is billed separately. | [What is ChatGPT Plus?](https://help.openai.com/en/articles/6950777-what-is-chatgpt-plus) | "over a week ago" | high |
| 24 | API credits for ChatGPT subscribers: Free, Go and Plus are not eligible. Pro gets USD 100, 200 or 500 a month depending on tier. Business gets USD 20 or 100 per seat, capped at 500 per workspace. Credits cover Images API generation and editing and expire each cycle. | [API credits guide](https://developers.openai.com/api/docs/guides/chatgpt-api-credits) | No date | high |
| 25 | Sign in with ChatGPT lets eligible Plus and Pro users spend plan usage in participating apps (limited trial), but image generation is listed as unsupported. | [SIWC quickstart](https://developers.openai.com/siwc/quickstart) · [Preview limitations](https://developers.openai.com/siwc/token-sharing-open-source/preview-limitations) | No date | high |
| 26 | API pricing is per 1M tokens. For gpt-image-2.5 and 2.6 (Flare and Sunburst): text input USD 5, image input 8, image output 30 at Standard, 15 at Batch. No per-image table for these models; a calculator example shows 823 output tokens ≈ USD 0.025 (other parameters not captured). | [Pricing](https://developers.openai.com/api/docs/pricing) · [2.5 Flare model page](https://developers.openai.com/api/docs/models/gpt-image-2.5-flare) | Snapshot 2026-09-08; 2.6 launched 2026-11-04 | high |
| 27 | Published per-image estimates (1024² / portrait / landscape, low to high quality): GPT Image 1.5 and the deprecated chatgpt-image-latest ("previous image model used in ChatGPT") USD 0.009–0.20; GPT-Image-2 USD 0.005–0.211; GPT Image 1 mini USD 0.005–0.052. gpt-image-1 shut down 2026-10-23; DALL·E 2 and 3 were removed 2026-05-12. | [Guide](https://developers.openai.com/api/docs/guides/image-generation) · [chatgpt-image-latest](https://developers.openai.com/api/docs/models/chatgpt-image-latest) · [Changelog](https://developers.openai.com/api/docs/changelog) | As above | high |
| 28 | Image models are not available on the API free tier; the lowest paid tier allows 20 images a minute. Organization Verification may be required. | Same model pages and guide | No date | high |

**contradictions and gaps**
- **G1 · ROW Terms not read.** Which terms apply depends on the Principal's residence (Q-0001). Only the Europe text was verified. The 2024 lead version had no commercial-use addendum, so the current ROW text may differ.
- **G2 · Europe Terms are undated.** No effective date and no revision link are shown.
- **G3 · Usage Policies version.** The page shows a version effective 2026-11-20, six days after access. The 2025-10-29 version presumably applies until then. I did not compare them.
- **C1 · Attribution.** The Sharing & publication policy asks for attribution and an AI disclosure. The Academy page says crediting OpenAI is not required. Which applies to ChatGPT images is unclear. Not resolved.
- **C2 · Stale page.** The capabilities overview still says ChatGPT uses DALL·E. Release notes say the DALL·E GPT was retired on 2026-08-30.
- **C3 · Pricing table.** The pricing page shows USD 4/15 for 2.5 models; the model page shows USD 8/30 Standard and 15 Batch. Probably a Batch vs Standard tab difference, but the page does not say so.
- **G4 · Model in use.** The API got 2.6 on 2026-11-04. I found no ChatGPT note confirming 2.6, so ChatGPT is documented as Images 2.5.
- **G5 · Missing specs.** No primary source gives ChatGPT pixel size, download format or a numeric Plus limit.
- **G6 · API terms not read.** The OpenAI Services Agreement, which governs ownership of API output, could not be fetched.
- **G7 · Read method.** OpenAI pages were read through a summarising fetch tool, so quotes and absence findings should be re-read in the original during the cross-check. No figures from third parties were used as facts.

**implications** (options only; legal points are interpretation and professional advice may be needed)
1. **Record the licence fact as found.** Interpretation: the terms assign rights and do not forbid sale, but they are silent on stock licensing and only assign rights "if any". Whether that satisfies "licence permits" in L6§3.3 is a governance reading → **S** if settled for this tool, **Lw** if L6 needs clarifying.
2. **Get legal advice before relying on the licence fact.** Covers whether outputs are protected by copyright, whether non-unique output fits agency warranties (to be checked against T-0001 facts), and how the Business Use addendum allocates risk to the Principal → **S**.
3. **Test provenance in practice.** Run sample files through the RS-PS-06 steps and check them at openai.com/verify. Interpretation: SynthID can remain after the metadata is stripped, so AI origin may still be detectable after editing. Under the Europe Terms, presenting output as human-made is prohibited, which fits strict AI labelling → **I** if RS-PS-06 or DL-PS-2 rules need changing, otherwise **S**.
4. **Automation paths.** (a) Manual Plus use, with no numeric limit published. (b) The pay-as-you-go API, priced per token, possibly requiring organization verification. (c) A Pro or Business plan with API credits. Interpretation: scripting the ChatGPT interface would clash with the ban on programmatic extraction. Derived: if USD 80 of the budget is left for the API (depends on Q-0002), the per-image estimates in #27 give roughly 320 to 16,000 images a month depending on model and quality → **S**.
5. **Metadata.** Interpretation: putting "ChatGPT" or "OpenAI" in titles or keywords touches OpenAI's brand rules and DL-PS-2 trademark limits → **S**.

**facts for register** (all UNVERIFIED pending the P-RES§5 cross-check)

| F-? | Key | Statement | Scope | Source | Proposed TTL |
|---|---|---|---|---|---|
| F-? | PS-TOOL-LIC-chatgpt | User owns Output; OpenAI assigns its rights "if any", subject to law; outputs may not be unique; no express ban on selling or licensing; stock agencies not mentioned; commercial use triggers the Business Use addendum (liability cap, indemnity, California law); prohibited: presenting output as human-made, competing models, programmatic extraction. | ChatGPT individual plans, EEA/CH/UK residents | Europe Terms of Use (undated), read 2026-11-14 | 90 d |
| F-? | PS-TOOL-LIC-chatgpt | ROW Terms: NOT READ. Placeholder only. | ChatGPT, users outside EEA/CH/UK | ROW Terms of Use | — (re-research) |
| F-? | PS-TOOL-LIC-chatgpt | Usage limits relevant to stock: no likeness without consent, no IP infringement, no impersonation or deception; deepfakes of real people are blocked. | All OpenAI services | Usage Policies (effective 2026-11-20); system cards 2026-04-21 and 2026-09-08 | 90 d |
| F-? | PS-TOOL-SPEC-chatgpt | ChatGPT Images 2.5 on all tiers; any aspect ratio; pixel size, file format and numeric Plus limit not published. | ChatGPT Plus | Images in ChatGPT help; release notes 2026-09-08 | 180 d |
| F-? | PS-TOOL-PROV-chatgpt | C2PA plus SynthID on ChatGPT, Codex and API images; C2PA is removable by editing, conversion or sharing; SynthID may survive some changes; no visible watermark documented; verify at openai.com/verify. | ChatGPT and API | Provenance help (≈2026-11-14); content provenance guide; Images 2.5 card | 180 d |
| F-? | PS-TOOL-API-openai (proposed new key) | Plus (USD 20/mo) includes no API access or credits; API billed separately; credits only for Pro and Business; Sign in with ChatGPT excludes image generation. | OpenAI plans and API | Plus help; API credits guide; SIWC preview limitations | 90 d |
| F-? | PS-TOOL-API-openai (proposed new key) | Image API is priced per 1M tokens: gpt-image-2.5/2.6 text in 5, image in 8, image out 30 (Batch 15); per-image estimates for older models USD 0.005–0.25. | OpenAI API | Pricing page, model pages, image guide | 30 d |

**open questions**
- Which model does ChatGPT use now, 2.5 or 2.6? What pixel size and file format does a Plus download actually have? This could be observed by inspecting a saved file, but that is not a primary source.
- Do C2PA and SynthID survive the RS-PS-06 steps?
- What does the Services Agreement say about ownership of API output?
- Does the Sharing & publication policy apply to ChatGPT images?
- Are agency contributor warranties compatible with output that is non-unique and assigned only "if any"? This links to T-0001.

**QBATCH**

| Q | Question | Why it matters | Options | Impact |
|---|---|---|---|---|
| Q-? | Which Terms of Use govern the Principal (depends on Q-0001)? If ROW, a fresh fetch of the ROW Terms is needed before VERIFIED. | PS-TOOL-LIC-chatgpt depends on it | Answer Q-0001, then re-run fetch or a manual read | S |
| Q-? | Does an ownership assignment with no restriction on sale count as "permits stock licensing" under L6§3.3 / DC-PS§3.7 when the terms never mention stock? | Decides whether the tool qualifies | Orchestrator cites a rule, or escalate to the Principal | S / Lw |
| Q-? | Create a new FACTS key PS-TOOL-API-openai, or fold these facts into PS-TOOL-SPEC-chatgpt? | Register structure | New key, or merge | S |
| Q-? | Record the Usage Policies version effective 2026-11-20, or the 2025-10-29 version in force at access? | Version accuracy | Record 2026-11-20 with a note, or research the prior text | S |

```
=== END RESEARCH ===
```
