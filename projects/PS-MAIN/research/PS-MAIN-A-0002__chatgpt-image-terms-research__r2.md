<!-- artifact: PS-MAIN-A-0002 · task: PS-MAIN-T-0002 · revision: r2 (responds to AUDIT PS-MAIN-T-0002 r1 A1) · status: SUBMITTED (A1 re-audit) · filed by ORCH-PS-MAIN 2026-11-14 · producer: researcher (Claude Opus), same task chat -->

## Response to AUDIT PS-MAIN-T-0002 r1 A1

| FND | Status | What changed |
|---|---|---|
| FND-1 [Major] | FIXED | Service Terms (upd 2026-10-16) re-opened. §6 "Image and Video Capabilities": Visual Capabilities = images/videos given as Input; must not be used to reproduce anyone's likeness without express consent and necessary rights, nor to identify a person or infer private information; images shared publicly on the Services carry a rights warranty and licence to OpenAI. Row #9 rewritten; §6 limit added to register row 3; answer line 2 and implication 6 updated. Root cause: r1 read surfaced §6 only as Sora sharing terms and "no terms specific to image generation" was wrongly widened to "no image-specific terms". |
| FND-2 | FIXED | Likeness ban restated with both conditions (no consent; "confuse authenticity") in #10, answer, register row 3. |
| FND-3 | FIXED | #8 adds: no infringing/disregarding others' rights; no getting around rate limits, restrictions, protective measures or safety mitigations. #22 notes the contrary reading as interpretation; implication 4 cites both. |
| FND-4 | FIXED | #26 names the page behind each price; 823-token example labelled GPT-Image-2.6; Standard tab lists 2.6 only; 2.5 Standard prices from the model page; 2.5 page says the GPT Image 2 calculator does not estimate 2.5 tokens. C3 updated. |
| FND-5 | FIXED | GPT Image 1 dropped (shut down 2026-10-23); live upper bound USD 0.211; derived volumes recomputed on USD 100 (DR-0007). |
| FND-6 | FIXED | #17: Plus = more complex and accurate image creation; "faster" in the plan list for Pro only. |
| FND-7 | FIXED | #20: SynthID complements C2PA; watermarking makes provenance more resilient; C2PA removability credited only to #19/#21. #7 "no plan named" marked as absence finding. |
| FND-8 | FIXED | QBATCH now a separate L2§2.2 packet with recommendation; earlier questions removed (answered in DR-0010). |
| FND-9 | FIXED, one point CONTESTED | Enterprise added (explicitly ineligible). Contested: the guide names Plus, Go and Free as examples of ineligible plans in its downgrade sentence — stated in text (as examples), not derived. #24 says so. |
| FND-10 | FIXED | EEA/CH/UK scope label leads answer line 1, row #1 and register row 1: not the Principal's contract; does not satisfy DC-PS§3.7 (DR-0006, DR-0010). |
| FND-11 | FIXED (note added) | Thread re-opened: no "OpenAI_Support" or staff-marked post in returned content (posters yai, PaulBellow, LarisaHaster, _j); may be on a page not returned. Stays a lead; logged as G8. |

Other alignments: keys per DR-0010 (PS-TOOL-PRICE-openai replaces PS-TOOL-API-openai); Usage Policies version note per DR-0010; budget/automation per DR-0007, DR-0008; criteria + self-check block per DR-0012.

```
=== RESEARCH PS-MAIN-T-0002 ===
from: RES (Deep Research chat, task PS-MAIN-T-0002)   to: ORCH-PS-MAIN
project: PS-MAIN   risk: R1
stamp: K@1.0.0 DC-PS@1.0.0 L2@1.0.0 L3@1.0.0 L6@1.0.0 P-RES@1.0.0
refs: BRIEF PS-MAIN-T-0002 · PS-MAIN-A-0002 r1 → r2 · AUDIT PS-MAIN-T-0002 r1 A1 · DR-0003 · DR-0006 · DR-0007 · DR-0008 · DR-0010 · DR-0011 · DR-0012
```

**question** · What rights and commercial-use terms apply to images made in ChatGPT on Plus, including licensing them through stock agencies? What are the output specs and limits on Plus? What provenance signals do the images carry? Does automation need the separately billed API, and how is it priced?
**decision informed** · Whether ChatGPT image generation meets L6§3.3 / DC-PS§3.7 (DR-0010 has deferred this and bars submitting ChatGPT-made images). Provenance and API facts also feed RS-PS-06, DL-PS-2§4 and the API provider choice (DR-0008, T-0004).

**answer** · confidence: **medium** (ROW Terms — the Principal's contract — unread; ChatGPT specs unpublished; every page read via summary).
1. **Rights.** *Scope: Europe Terms, EEA/CH/UK residents only — not the Principal's contract; ROW Terms govern and remain unread (DR-0006, DR-0010).* User owns Output; OpenAI assigns its rights "if any", to the extent the law allows; Output may not be unique.
2. **Commercial use.** No OpenAI text read bars selling or licensing image output; none mentions stock agencies. Europe Terms attach a Business Use addendum to commercial use. Limits relevant to stock: no presenting output as human-made; no likeness without consent in ways that could confuse authenticity (Usage Policies); no reproducing a person's likeness from image/video inputs without express consent and rights (Service Terms §6); no IP infringement.
3. **Specs.** ChatGPT Images 2.5 on all tiers, any aspect ratio; pixel size, download format and numeric Plus limit not published.
4. **Provenance.** ChatGPT, Codex and API images carry C2PA + SynthID; editing/conversion/sharing can remove C2PA; SynthID "may survive" some changes; no visible watermark documented.
5. **Automation.** Plus includes no API access or credits; API billed separately per 1M tokens (gpt-image-2.6 Standard: USD 5 text in, 8 image in, 30 image out); credits only with Pro and Business.

**findings** — all pages accessed 2026-11-14. Read: sum = read via summary (WebFetch summarising tool; no raw-text access); +ex = verbatim excerpt also returned; r2 = re-opened for r2. Confidence: high = positive statement on a primary page, consistent across reads; medium = absence finding, relative date, stale page or unclear applicability; low = lead only.

*Rights and ownership (AC1)*

| # | Claim (paraphrased) | Source | Published / updated | Read | Conf. |
|---|---|---|---|---|---|
| 1 | **Scope: EEA/CH/UK only, not the Principal's contract.** Europe Terms: user keeps rights in Input and owns Output to the extent the law allows; OpenAI assigns its right, title and interest in Output, "if any". Entities: OpenAI Ireland Ltd (EEA, Switzerland), OpenAI OpCo, LLC (UK). | [Europe Terms](https://openai.com/policies/eu-terms-of-use/) | No date | sum+ex, r2 | high |
| 2 | Output may not be unique; assignment excludes other users' output and Third Party Output; user must hold rights to any Input. | same | same | sum | high |
| 3 | OpenAI may use Content to provide and improve services, including training; opt-out in settings. | same | same | sum | high |
| 4 | **ROW Terms: not read** — govern the Principal (DR-0006, DR-0010); research deferred (DR-0010); six fetch failures across variant URLs. Lead only: third-party copy of 2024-12-11 ROW version has the same ownership clause and no commercial-use addendum. | [ROW Terms](https://openai.com/policies/row-terms-of-use/) · lead: [ScanCode copy](https://scancode-licensedb.aboutcode.org/openai-tou-20241211.html) | Lead version 2024-12-11 | not read · lead sum | low |
| 5 | Help centre: OpenAI will not claim copyright in content generated with the API; refers to the Terms. | [Help 5008634](https://help-lb.openai.com/en/articles/5008634-will-openai-claim-copyright-over-what-outputs-i-generate-with-the-api) | "12 days ago" ≈ 2026-11-02 | sum | medium |

*Commercial use and usage limits (AC2)*

| # | Claim (paraphrased) | Source | Published / updated | Read | Conf. |
|---|---|---|---|---|---|
| 6 | Europe Terms do not expressly bar selling, licensing or distributing Output; the selling ban covers the Services; stock agencies not mentioned. | [Europe Terms](https://openai.com/policies/eu-terms-of-use/) | No date | sum, r2 | medium (absence) |
| 7 | Scope covers individuals' use (personal non-commercial use as an example). "Commercial and business use" section applies a Business Use addendum to commercial/business use; addendum prevails on conflict; excludes indirect damages; caps liability at the greater of 12 months' fees or USD 100; business/organisation users indemnify OpenAI; California law, San Francisco courts. *Absence:* no plan named as required for commercial use. | same | same | sum, r2 | high (absence part medium) |
| 8 | "What you cannot do": infringe or disregard others' rights; alter, copy, rent, sell or distribute the Services; extract data or Output by automated/programmatic means; present Output as human-made; disrupt the Services, including getting around rate limits or restrictions or protective measures or safety mitigations; use Output to build competing models. OpenAI name/logo per Brand Guidelines. | same | same | sum+ex, r2 | high |
| 9 | **Service Terms §6 "Image and Video Capabilities".** Images/videos given as Input = "Visual Capabilities"; must not be used to reproduce any person's likeness without express consent and all necessary rights, nor to identify a person or seek/infer private or sensitive information. Images/videos shared publicly on the Services (Sora feed, cameos): warranty of necessary rights + licence to OpenAI to operate and promote the Services; other users get a remix right on the Services only. Elsewhere: no clause expressly covers commercial use or licensing of image output; the only stated non-commercial limit is on ChatGPT Voice Output (§8); the rule against removing AI-origin indicators is in §1(b) and covers voice only; C2PA and watermarks not mentioned. | [Service terms](https://openai.com/policies/service-terms/) | 2026-10-16 | sum+ex, r2 | high |
| 10 | Usage Policies, "Respect privacy": no use of someone's likeness (including photorealistic image or voice) without consent "in ways that could confuse authenticity"; no attempts to infringe IP; no deceit, fraud, spam or impersonation. Public figures, trademarks and artist styles not named. | [Usage policies](https://openai.com/policies/usage-policies/) | Version effective 2026-11-20 (changelog 2026-10-21); 2025-10-29 version applies until then (DR-0010) | sum+ex, r2 | high |
| 11 | System cards: realistic deepfakes of real people (political, sexual or other sensitive) violate policy and are blocked at prompt and image layers; characters, brands, artist styles not addressed. | [Images 2.0 card](https://deploymentsafety.openai.com/chatgpt-images-2-0/chatgpt-images-2-0.pdf) · [Images 2.5 card](https://deploymentsafety.openai.com/chatgpt-images-2-5/chatgpt-images-2-5.pdf) | 2026-04-21 · 2026-09-08 | sum | high |
| 12 | Sharing & publication policy: review before sharing, attribute to your name or company, clearly state AI-generated; oriented to API and written content; never mentions images. | [Sharing & publication policy](https://openai.com/policies/sharing-publication-policy/) | No date | sum | medium (applicability unclear) |
| 13 | OpenAI Academy: crediting OpenAI not required for generated images; follow usage policies; suggests generic or ownable designs rather than imitating a brand. | [Creating images with ChatGPT](https://openai.com/academy/image-generation/) | 2026-04-10 | sum+ex | high |

*Output specs on Plus (AC3)*

| # | Claim (paraphrased) | Source | Published / updated | Read | Conf. |
|---|---|---|---|---|---|
| 14 | ChatGPT image generation = ChatGPT Images 2.5 on all tiers; "Images with thinking" for Plus, Pro, Business; any aspect ratio via picker or prompt; Save downloads the image. | [Images in ChatGPT](https://help-lb.openai.com/en/articles/11084440) · [Release notes](https://help-lb.openai.com/en/articles/6825453-chatgpt-release-notes) | Help "5 h ago" ≈ 2026-11-14 · notes 2026-09-08 | sum | high |
| 15 | **Pixel size/resolution in ChatGPT: NOT FOUND.** Pages checked: #14 sources; announcements for [Images 2.5](https://openai.com/index/introducing-chatgpt-images-2-5/), [Images 2.0](https://openai.com/index/introducing-chatgpt-images-2-0/) (Horizontal/Square/Vertical options), [Dec 2025 Images](https://openai.com/index/new-chatgpt-images-is-here/), [4o](https://openai.com/index/introducing-4o-image-generation/); both system cards; [capabilities overview](https://help.openai.com/en/articles/9260256-chatgpt-capabilities-overview); [Plus plan page](https://chatgpt.com/plans/plus/); Academy page. Lead only: [community thread](https://community.openai.com/t/question-regarding-image-generation-size-in-chatgpt/1407407) (Oct 2026) reports ≈1.57 MP (e.g. 1024×1536); no staff-marked poster in fetch (G8). | — | — | sum, r2 (lead) | n/a |
| 16 | **Download file format: NOT FOUND** on the same pages. | — | — | sum | n/a |
| 17 | Plus limits: no number published. Plan list: Free limited; Go more; Plus more complex and accurate; Pro unlimited and faster ("faster" in plan list for Pro only; page meta description and an unlabelled heading also use it). Release note: image limits unchanged by Images 2.5. | [Plus plan page](https://chatgpt.com/plans/plus/) · [Release notes](https://help-lb.openai.com/en/articles/6825453-chatgpt-release-notes) | No date · 2026-09-08 | sum+ex, r2 | medium |
| 18 | Reference, API only: standard sizes 1024², 1536×1024, 1024×1536; gpt-image-2/2.5 custom sizes (multiples of 16, 1:3–3:1, max 3840×2160, experimental above 2560×1440); formats png (default), jpeg, webp, gif, svg; transparency needs png or webp. | [Create image reference](https://developers.openai.com/api/reference/resources/images/methods/generate/) · [Image guide](https://developers.openai.com/api/docs/guides/image-generation) | No date | sum | high |

*Provenance (AC4)*

| # | Claim (paraphrased) | Source | Published / updated | Read | Conf. |
|---|---|---|---|---|---|
| 19 | ChatGPT, Codex and API images carry C2PA Content Credentials and a SynthID watermark; no visible watermark mentioned; watermarks hold up better than metadata through changes such as screenshots; verify at openai.com/verify; positive = OpenAI origin only; negative does not rule it out. | [Provenance signals help](https://help-lb.openai.com/en/articles/8912793-c2pa-and-synthid-in-openai-generated-images) | "8 h ago" ≈ 2026-11-14 | sum | high |
| 20 | Images 2.5 card: C2PA metadata continued (Conformance Program); SynthID adds an invisible watermark complementing C2PA; layered approach incl. watermarking meant to make provenance more resilient; card does not discuss C2PA removability. Images 2.0 card described an unnamed imperceptible watermark. | [Images 2.5 card](https://deploymentsafety.openai.com/chatgpt-images-2-5/chatgpt-images-2-5.pdf) | 2026-09-08 | sum+ex, r2 | high |
| 21 | Editing, converting or sharing can remove C2PA; SynthID "may survive" some transformations; compression, cropping, screenshots, metadata removal and format conversion can erase or weaken either; manifest records issuer, model, generation time where available; check endpoint `POST /v1/content_provenance_checks`. | [Content provenance guide](https://developers.openai.com/api/docs/guides/content-provenance) | No date | sum | high |
| 22 | *Absence:* no OpenAI term read expressly bars removing C2PA or watermarks from images; Service Terms §1(b) covers voice only. *Contrary reading (interpretation):* the Europe Terms' ban on getting around protective measures or safety mitigations (#8) could be read to cover stripping provenance. Not resolved; Europe Terms are not the Principal's contract. | #8, #9 sources | — | sum, r2 | medium (absence) |

*Automation and API (AC5)*

| # | Claim (paraphrased) | Source | Published / updated | Read | Conf. |
|---|---|---|---|---|---|
| 23 | Plus USD 20/month, no API access or credits; API billed separately. | [What is ChatGPT Plus?](https://help.openai.com/en/articles/6950777-what-is-chatgpt-plus) | "over a week ago" | sum | high |
| 24 | API credits: eligible — active paid Pro (USD 100/200/500 a month by tier) and Business (USD 20 per Standard seat, USD 100 per Premium seat, cap USD 500 per workspace). Enterprise explicitly ineligible. Plus, Go, Free named as examples of ineligible plans. Credits cover Images API generation and editing; expire each cycle. | [API credits guide](https://developers.openai.com/api/docs/guides/chatgpt-api-credits) | No date | sum+ex, r2 | high |
| 25 | Sign in with ChatGPT lets eligible Plus/Pro users spend plan usage in participating apps (limited trial); image generation listed as unsupported. | [SIWC quickstart](https://developers.openai.com/siwc/quickstart) · [Preview limitations](https://developers.openai.com/siwc/token-sharing-open-source/preview-limitations) | No date | sum | high |
| 26 | Per 1M tokens. **Pricing page:** Standard tab lists only gpt-image-2.6 (Flare, Sunburst): text in 5, image in 8, image out 30; second table (read as Batch) lists 2.6 and 2.5 at 2.50 / 4 / 15. **2.5 Flare model page** (snapshot 2026-09-08): 5 / 8 / 30 Standard, image out 15 Batch; says the GPT Image 2 calculator does not estimate 2.5 token use. **Image guide:** example labelled GPT-Image-2.6, 823 output tokens ≈ USD 0.02469; quality/size not stated. No per-image table for 2.5 or 2.6. | [Pricing](https://developers.openai.com/api/docs/pricing) · [2.5 Flare page](https://developers.openai.com/api/docs/models/gpt-image-2.5-flare) · [Image guide](https://developers.openai.com/api/docs/guides/image-generation) | 2.6 launched 2026-11-04 (changelog) | sum, r2 | high |
| 27 | Live per-image estimates (1024² / 1024×1536 / 1536×1024, low–high): GPT-Image-2 USD 0.005–0.211; GPT Image 1.5 0.009–0.20; GPT Image 1 mini 0.005–0.052; chatgpt-image-latest (deprecated, "previous image model used in ChatGPT") 0.009–0.20. Live range **USD 0.005–0.211**. Not live: gpt-image-1 (shut down 2026-10-23); DALL·E 2/3 (removed 2026-05-12). | [Image guide](https://developers.openai.com/api/docs/guides/image-generation) · [chatgpt-image-latest](https://developers.openai.com/api/docs/models/chatgpt-image-latest) · [Changelog](https://developers.openai.com/api/docs/changelog) | As above | sum, r2 | high |
| 28 | Image models not on the API free tier; lowest paid tier 20 images/minute; Organization Verification may be required. | Model pages · image guide | No date | sum | high |

**contradictions and gaps**
- **G1** ROW Terms not read; govern the Principal (DR-0006); deferred (DR-0010); PS-TOOL-LIC-chatgpt UNVERIFIED; no ChatGPT-made image may be submitted. 2024 lead version had no commercial-use addendum; current ROW text may differ.
- **G2** Europe Terms undated.
- **G3** Usage Policies: version effective 2026-11-20 recorded; 2025-10-29 applies until then (DR-0010); texts not compared.
- **C1** Attribution: Sharing & publication policy asks attribution + AI disclosure (API/written content); Academy says crediting OpenAI not required for images. Not resolved.
- **C2** Capabilities overview still says DALL·E; release notes say the DALL·E GPT retired 2026-08-30.
- **C3** Pricing tabs largely explained: Standard tab 2.6 only; second table half-price, matching model page Batch; tab label not in extracted text.
- **G4** No ChatGPT note for Images 2.6; documented as 2.5.
- **G5** No primary source for ChatGPT pixel size, download format, numeric Plus limit.
- **G6** Services Agreement not fetched.
- **G7** Every row read via summary; excerpts via the same tool; A1 re-read 26 pages the same way.
- **G8** FND-11 discrepancy: auditor's search showed an "OpenAI_Support" post in the #15 thread; producer's fetch showed none. Lead either way.

**implications** (options only; legal points are interpretation)
1. Licence fact: DR-0010 keeps PS-TOOL-LIC-chatgpt UNVERIFIED; stock-licensing interpretation is with the Principal. If ChatGPT is ever proposed as a production tool, commission ROW research and a legal reading first → **S**.
2. Legal advice: copyright in outputs; whether non-unique output assigned "if any" fits agency warranties (T-0001); Business Use addendum risk allocation → **S**.
3. Provenance: API carries the same signals (#19); feeds T-0004 and RS-PS-06 — test post-processing against openai.com/verify. Interpretation: SynthID can outlast stripped metadata → **I** if RS-PS-06/DL-PS-2 change, else **S**.
4. Automation: DR-0008 chose the API; provider per T-0004. Derived on USD 100 (DR-0007), output cost only: ≈470–20,000 images/month across live range USD 0.005–0.211; ≈4,000/month at the GPT-Image-2.6 example (USD 0.02469, settings unknown). Interpretation: scripting the ChatGPT interface would clash with bans on automated extraction and getting around rate limits (#8); ROW text unchecked → **S**.
5. Metadata: interpretation — "ChatGPT"/"OpenAI" in metadata touches brand rules and DL-PS-2 trademark limits → **S**.
6. People in images: interpretation — Service Terms §6 and Usage Policies make consent and rights a condition for likeness work from uploaded photos; consistent with DC-PS§3.2 and L6§2.4; no rule change appears needed → **S**.

**facts for register** (all UNVERIFIED pending P-RES§5 cross-check; keys per DR-0010)

| F-? | Key | Statement | Scope | Source | Proposed TTL |
|---|---|---|---|---|---|
| F-? | PS-TOOL-LIC-chatgpt | **SCOPE: EEA/CH/UK only (Europe Terms). Not the Principal's contract; does not satisfy DC-PS§3.7 for PS-MAIN (DR-0010).** User owns Output; OpenAI assigns rights "if any", subject to law; may not be unique; no express ban on selling/licensing; stock agencies not mentioned; commercial use → Business Use addendum (liability cap, indemnity, California law; no plan named); prohibited: presenting as human-made, automated extraction, getting around limits/safeguards, infringing rights, competing models. | ChatGPT individual plans, EEA/CH/UK | Europe Terms (undated), read via summary 2026-11-14 | 90 d |
| F-? | PS-TOOL-LIC-chatgpt | ROW Terms: NOT READ; govern the Principal (DR-0006); deferred (DR-0010). Placeholder. | ChatGPT, outside EEA/CH/UK | ROW Terms of Use | — (re-research) |
| F-? | PS-TOOL-LIC-chatgpt | Usage limits relevant to stock — Usage Policies: no likeness without consent in ways that could confuse authenticity; no attempts to infringe IP; no deception/impersonation. Service Terms §6: no reproducing a person's likeness from image/video inputs without express consent and rights; no identifying people from inputs; public sharing grants OpenAI a licence. System cards: realistic deepfakes of real people blocked. | All OpenAI services | Usage Policies (eff. 2026-11-20; 2025-10-29 until then); Service Terms 2026-10-16; system cards 2026-04-21, 2026-09-08 | 90 d |
| F-? | PS-TOOL-SPEC-chatgpt | Images 2.5 on all tiers; any aspect ratio; Images with thinking on Plus; pixel size, format, numeric Plus limit not published. | ChatGPT Plus | Images in ChatGPT help (≈2026-11-14); release notes 2026-09-08; plans page | 180 d |
| F-? | PS-TOOL-PROV-chatgpt | C2PA + SynthID on ChatGPT, Codex, API images; C2PA removable by editing/conversion/sharing; SynthID may survive some transformations; no visible watermark; verify at openai.com/verify. Cross-reference T-0004 PS-TOOL-PROV-openai. | ChatGPT (page also covers API, Codex) | Provenance help (≈2026-11-14); content provenance guide; Images 2.5 card 2026-09-08 | 180 d |
| F-? | PS-TOOL-PRICE-openai | Plan terms: Plus has no API access/credits; API billed separately; credits only Pro and Business; Enterprise, Plus, Go, Free ineligible; Sign in with ChatGPT plan usage excludes image generation. | OpenAI plans and API | Plus help; API credits guide; SIWC preview limitations | 90 d |
| F-? | PS-TOOL-PRICE-openai | Plus USD 20/month. gpt-image-2.6 Standard 5 / 8 / 30 per 1M tokens (text in / image in / image out); Batch 2.50 / 4 / 15. gpt-image-2.5 Standard per model page 5 / 8 / 30, Batch image out 15. Live per-image estimates for older models USD 0.005–0.211. | OpenAI API | Pricing page, model pages, image guide; Plus help | 30 d |

**open questions**
- ChatGPT on Images 2.5 or 2.6? Actual pixel size and format of a saved Plus file? (Observation would not be a primary source.)
- Do C2PA and SynthID survive RS-PS-06 steps?
- Services Agreement wording on ownership of API output?
- Does the Sharing & publication policy apply to images?
- Agency warranties vs non-unique output assigned "if any"? (links to T-0001)

**criteria:**
1. Ownership and rights with conditions, source, date — **MET** (#1–#5; Europe Terms labelled EEA/CH/UK; ROW declared gap #4, G1, DR-0010).
2. Selling/licensing restrictions + usage limits on people, brands, likeness — **MET** (#6–#13; §6 in #9 and register row 3; Usage Policies conditions in #10; brands #13; stock "not mentioned" #6).
3. Plus specs with source or "not found" with pages checked — **MET** (#14, #17 positive; #15, #16 NOT FOUND with pages; #18 API reference).
4. Provenance; labelling as implications only — **MET** (#19–#22; labelling in implication 3).
5. Plus API access and API price basis with source/date — **MET** (#23–#28; each price tied to its page, #26).
6. Register rows with brief keys and L6§5.2 TTLs — **MET** (7 rows; keys per DR-0010; 90/180/30 d; all UNVERIFIED).
7. Contradictions, gaps, open questions — **MET** (C1–C3, G1–G8; QBATCH separate).

self-check: P-RES§3 ✓ · L6 ✓ · scope ✓

```
=== END RESEARCH ===
```

```
=== QBATCH PS-MAIN-T-0002 ===
from: RES (Deep Research chat, task PS-MAIN-T-0002)   to: ORCH-PS-MAIN
project: PS-MAIN   risk: R1
refs: PS-MAIN-A-0002 r2 · AUDIT PS-MAIN-T-0002 r1 A1 (rule-set feedback) · DR-0010 · DR-0011

Q-?1 [impact: I | blocks: VERIFIED marking of T-0002 facts only — not acceptance of r2]
Context: every OpenAI page was read only through a summarising fetch tool; FND-1 shows such reads can lose wording; P-RES§3.2 doesn't say how such reads count; P-RES§5 only adds a cross-provider check.
Question: What read is required before any T-0002 fact can be marked VERIFIED?
A) P-RES§5 OpenAI cross-check alone  B) cross-check + dated manual browser read of Europe Terms, Service Terms §6, Usage Policies (and ROW when researched)  C) hold VERIFIED until P-RES§3.2 is amended
Recommended: B.
Source: P-RES§3.2, P-RES§5.1, L6§5.3; A1 rule-set feedback
→ answered in DR-0013
=== END QBATCH ===
```
