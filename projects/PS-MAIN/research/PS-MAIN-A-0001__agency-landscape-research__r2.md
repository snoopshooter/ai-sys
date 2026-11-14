<!-- artifact: PS-MAIN-A-0001 · task: PS-MAIN-T-0001 · revision: r2 (responds to AUDIT PS-MAIN-T-0001 r1 A1) · status: SUBMITTED (A1 re-audit) · filed by ORCH-PS-MAIN 2026-11-14 · producer: researcher (Claude Opus), same task chat. No QBATCH sent (producer: no open question needs an orchestrator answer). -->

## 1. Response to AUDIT PS-MAIN-T-0001 r1 A1

| FND | Sev. | Response | What changed |
|---|---|---|---|
| FND-1 | Major | FIXED | Claim narrowed: only Adobe (AD-4), Dreamstime (DT-1), 123RF (RF-1) say the contributor must check the generator's rights. Magnific and Vecteezy AI guidelines re-opened — silent on generator licence; only general terms found (Magnific originality rule MG-11; Magnific Creator's Community terms, contributor coverage unclear, MG-12; Vecteezy general site terms VZ-8); treating them as a generator-licence rule is labelled interpretation. Pages checked in G4. Answer line 3, implication 2, comparison row and facts rows changed. |
| FND-2 | Major | FIXED | 123RF upload page re-opened; rules split: RF-4c image-content rule (photos/illustrations must not show company/product names, brands, dates, trademarked designs); RF-4d metadata rule (descriptions/keywords must not contain copyrighted keywords or camera brand). RF-2 split likewise (RF-2a image, RF-2b AI tags). Table cell and facts rows split. |
| FND-3 | Minor | FIXED | Alamy: breach can lead to immediate termination ("repeated breaches" removed). Shutterstock Contributor Fund now cited to the FAQ page body. DT-2 split into four dated replies; royalty reply date not visible to producer — A1's reading 2023-06-22 recorded as A1's. DT-4: only title and description must be English; three category fields shown, not "must choose three". DT-7: FTP removed (DT-6 only); bulk upload only as a link. |
| FND-4 | Minor | FIXED | C11 URL added, both dates re-confirmed verbatim; G8 (now G10) URL added. |
| FND-5 | Minor | FIXED | Every "not found" cell lists pages checked (G1–G7). New Vecteezy titles/keywords guidance found (VZ-7). |
| FND-6 | Minor | FIXED | One statement per facts row with URL and published date; "(proposed)" removed from royalty keys (DR-0009); MG-9 row added; TTLs per DR-0009 / L6§5.2. |
| FND-7 | Minor | FIXED | L3§2.2 header; answer 7 lines; QBATCH outside report (none needed). |
| FND-8 | Note | ACKNOWLEDGED, partly mitigated | upload-csv-tutorial failed for producer too; same tutorial read via /jp/ mirror; both URLs in DT-5; A2 should confirm. |
| FND-9 | Note | FIXED | MG-8 minimum kept, flagged as payout detail for T-0003; leftover "Freepik's subscribers" noted (MG-8, G12). |
| FND-10 | Note | ACKNOWLEDGED | Implication 4 notes it is with the Principal (DR-0009 Q6). |

Other: C3 now maps limits to upload routes (65 MP / 30 MB for Creative Cloud apps, not general). Open questions follow DR-0008 and DR-0010 (production via API after T-0004; no ChatGPT-made images). Q-0001 answered by DR-0006 (Ukraine) → T-0003.

## 2. Revised packet

=== RESEARCH PS-MAIN-T-0001 r2 ===
from: RES (Deep Research chat, task PS-MAIN-T-0001)   to: ORCH-PS-MAIN
project: PS-MAIN   risk: R1
stamp: K@1.0.0 DC-PS@1.0.0 L6@1.0.0 P-RES@1.0.0
refs: PS-MAIN-A-0001 r1, PS-MAIN-T-0001__A1-audit__r1, DR-0003, DR-0006, DR-0008, DR-0009, DR-0010, DR-0012, Q-0001, PS-MAIN-T-0002, PS-MAIN-T-0003, PS-MAIN-T-0004

**question:** Which major stock agencies accept AI-generated images from contributors, and for each one that does, what are its AI policy and labelling, technical specs, metadata limits and format, upload methods and quotas, and royalty model?
**decision informed:** the Principal's choice of agencies (DR-0003). Options only, no recommendation (P-RES§1.1).

**answer** · confidence: high (screening), medium (per-agency details)
1. 10 screened. ACCEPTS (5): 123RF, Adobe Stock, Dreamstime, Magnific (formerly Freepik), Vecteezy.
2. DOES NOT ACCEPT (5): Alamy, Depositphotos, Getty Images/iStock, Pond5, Shutterstock. Cap of 6 not reached.
3. Adobe, Dreamstime, 123RF explicitly require the contributor to check the generator's rights; Magnific and Vecteezy have no such statement, only general rights/originality terms (G4).
4. No approved-tool lists; Magnific and Vecteezy require naming the model from a non-public dropdown.
5. AI labelling: checkbox (Adobe, Vecteezy); dedicated AI category (123RF, Dreamstime); AI button or CSV tag (Magnific).
6. Royalty: Adobe 33% (video 35%); Dreamstime 25–50% non-exclusive, 60% exclusive; 123RF 30–60% by level; Magnific 50% of subscriber revenue; Vecteezy Pro 50% or $5 per 1,000 Free downloads.
7. Twelve contradictions between an agency's own pages reported, not resolved. Weakest evidence: Dreamstime specs (2020 blogs), 123RF AI guidance (2023).

Context since the brief: DR-0006 (Principal in Ukraine); DR-0008 (generation via API chosen after T-0004); DR-0010 (ChatGPT not production; no ChatGPT-made image may be submitted).
Method: every page read through the summarising fetch tool; none read raw. Read column: **verbatim** = exact quotes requested on re-open; **summary** = read via summary; **A1✓** = number confirmed by A1. All accessed 2026-11-14.

**findings**

*A. Screening*

| # | Agency | Status | Basis (paraphrased) | Source URL | Published | Read | Conf. |
|---|---|---|---|---|---|---|---|
| 1 | Adobe Stock | ACCEPTS | Gen-AI images, vectors and video accepted under the gen-AI guidelines | https://helpx.adobe.com/stock/contributor/submit-your-content/submit-generative-ai-content/generative-ai-content-guidelines.html | 2026-06-11 | summary | high |
| 2 | Dreamstime | ACCEPTS | Accepted under defined conditions | https://www.dreamstime.com/ai-generated-images | undated | summary | medium |
| 3 | 123RF | ACCEPTS | Accepted if quality, rights and technical rules are met | https://www.blog.123rf.com/123rf-guidelines-for-ai-generated-content | 2023-02-08, upd. 2023-12-21 | verbatim | medium |
| 4 | Magnific (formerly Freepik) | ACCEPTS | AI content allowed if it follows guidelines, meets quality standards, correctly tagged | https://www.magnific.com/ai/contributors/ai-generated-resources-general-guidelines | undated | verbatim | medium |
| 5 | Vecteezy | ACCEPTS | High-quality AI images and video accepted | https://eezycontributors.zendesk.com/hc/en-us/articles/12280307827476-AI-Generated-Guidelines | undated | summary / verbatim (labels) | medium |
| 6 | Shutterstock | DOES NOT ACCEPT | Contributors may not submit AI content; ownership can't be assigned to one person and not every source artist can be paid | https://submit.shutterstock.com/help/en/articles/10594622-content-policy-updates-ai-generated-content | 2025-07-16 (unlabelled) | verbatim | high |
| 6b | Shutterstock | (same) | FAQ repeats policy; describes Contributor Fund for artists whose work was licensed for AI training | https://submit.shutterstock.com/help/en/articles/10594676-ai-generated-content-on-shutterstock-contributor-faq | 2025-07-17 (unlabelled); "Last updated" 2024-04-18 (C11) | verbatim | high |
| 7 | Getty Images / iStock (one programme, DR-0009) | DOES NOT ACCEPT | Gen-AI visuals not allowed; small AI retouching allowed if nothing new added | https://www.istockphoto.com/legal/ai-free-imagery-policy | 2026-09-14 (metadata) | summary | high |
| 8 | Alamy | DOES NOT ACCEPT | No AI imagery; rejected and removed as Unsuitable Material; uploading breaches guidelines and can lead to immediate contract termination; denoise fine; Generative Fill may fail QC | https://www.alamy.com/blog/capturing-the-real-alamys-commitment-to-championing-authentic-photography | 2025-02-13 | verbatim | high |
| 8b | Alamy | (same) | QC help page: AI imagery not currently accepted | https://www.alamy.com/help/contributor-quality-control/ | undated | summary | high |
| 9 | Depositphotos | DOES NOT ACCEPT | No AI files from contributors; own AI tools built with Bria.ai | https://help.depositphotos.com/hc/en-us/articles/23198060694674-Can-I-upload-AI-generated-files-to-DepositPhotos ; https://help.depositphotos.com/hc/en-us/articles/23974734202514-Why-don-t-you-accept-AI-generated-images-from-contributors | undated | summary | high |
| 10 | Pond5 | DOES NOT ACCEPT | AI content not allowed in the Marketplace | https://www.pond5.com/help/en/articles/10086182-does-pond5-allow-ai-generated-content-for-licensing | 2024-11-05 | summary | high |

*B. Adobe Stock*

| ID | Claim | Source URL | Published | Read | Conf. |
|---|---|---|---|---|---|
| AD-1 | Contributors must hold all rights and check the generator's terms allow submission; violations → removal or termination. | https://helpx.adobe.com/stock/contributor/submit-your-content/submit-generative-ai-content/generative-ai-content-guidelines.html | 2026-06-11 | summary | high |
| AD-2 | "Created using generative AI tools" checkbox required for all gen-AI content; second checkbox for fictional people/property; AI label needed when Photoshop/Illustrator gen-AI adds or changes the main subject, not for background extension or clean-up. | AD-1 URL | 2026-06-11 | summary | high |
| AD-3 | No artist, real-person or fictional-character names, copyrighted works, government agencies or third-party IP in prompts, titles, keywords; not presented as real news. | AD-1 URL | 2026-06-11 | summary | high |
| AD-4 | Titles omit "generative AI" and prompt parameters; Firefly, Midjourney, DALL-E named as examples; tool licence must allow commercial licensing — contributor confirms with provider. | https://helpx.adobe.com/stock/contributor/submit-your-content/submit-generative-ai-content/submit-generative-ai-content.html | 2026-06-11 | summary | high |
| AD-5 | Model release for content depicting or based on an identifiable real person; property release for real property. | AD-1 URL | 2026-06-11 | summary | high |
| AD-6 | AI not allowed in Illustrative Editorial; max three similar versions; photoreal AI under Photos; no guidance on third-party licences; don't raise resolution in quality-degrading ways. | https://helpx.adobe.com/stock/contributor/submit-your-content/submit-generative-ai-content/adobe-stock-generative-ai-faq.html | 2026-06-11 | summary | high |
| AD-7 | AI photos marked as gen-AI; avoid anatomy errors, embedded text, signature watermarks. | https://helpx.adobe.com/stock/contributor/submit-your-content/submit-generative-ai-content/generative-ai-photo-submission-guidelines.html | 2026-06-11 | summary | high |
| AD-8 | Photos: JPEG, sRGB, 4–100 MP, max 45 MB. | https://helpx.adobe.com/stock/contributor/submit-your-content/submit-photos/technical-legal-requirements-photo-submission.html | 2026-06-11 | summary, A1✓ | high |
| AD-9 | Illustrations: JPEG, sRGB, 4–100 MP, max 45 MB. | https://helpx.adobe.com/stock/contributor/submit-your-content/submit-illustrations/technical-legal-requirements-illustration-submission.html | 2026-06-11 | summary, A1✓ | high |
| AD-10 | CSV: UTF-8, ≤5,000 rows, ≤1 MB; Filename ≤30, Title ≤70, Keywords ≤50; Category (number), Releases (≤30) optional; no AI column. | https://helpx.adobe.com/il_en/stock/contributor/manage-your-portfolio/csv-requirements-content.html | 2026-09-02 | summary, A1✓ | medium (C1, C2) |
| AD-11 | Up to 49 keywords, first 10 most important; titles ideally <70; one language matching the account. | https://helpx.adobe.com/stock/contributor/help/titles-and-keyword | 2026-08-18 | summary, A1✓ | medium (C1, C2) |
| AD-12 | Browser drag-and-drop ≤30 MB per file; FTP available; video FTP-only; JPEG photos/illustrations from Creative Cloud apps (Lightroom, Bridge, Photoshop Fix/Mix) limited to 4–65 MP and 30 MB; general specs 4–100 MP and 45 MB; "upload as many files as you wish"; review target 2–5 business days. | https://helpx.adobe.com/au/stock/contributor/help/upload-manage-content.chromeless.html | undated | verbatim | medium (C3, C4) |
| AD-13 | Weekly submission limit and review-queue cap exist; temporary pause when hit; numbers unpublished (Adobe employee account). | https://community.adobe.com/announcements-37/new-submission-limits-for-adobe-stock-contributors-315961 | 2025-05-20 | summary | medium |
| AD-14 | Royalty 33% non-video, 35% video of net price per licence; large-subscription minimums $0.33/$0.36/$0.38 by lifetime licences; no AI-specific rate. | https://helpx.adobe.com/stock/contributor/payments-earnings/royalties-pricing/royalty-rates-assets.html | 2026-10-27 | summary, A1✓ | high |

*C. Dreamstime*

| ID | Claim | Source URL | Published | Read | Conf. |
|---|---|---|---|---|---|
| DT-1 | AI accepted if contributor holds all rights; warns some tools grant full ownership only on paid plans; description must state AI-generated; category "Illustrations and Clip Art/AI-generated" mandatory; generated faces only if a model release can be obtained. | https://www.dreamstime.com/ai-generated-images | undated | summary | medium (C5, C6) |
| DT-2a | Admin opening post: title or description must state clearly the image was made with AI. | https://www.dreamstime.com/boards/forum-10/thread-53554 | edited 2024-09-26 | verbatim | medium (C6) |
| DT-2b | Admin: images from any AI tool accepted if conditions met and quality good. | DT-2a URL | 2023-10-06 | verbatim | medium |
| DT-2c | Admin: no AI-generated people (2023-08-16); no AI people of any kind, fictional or not, clearly cartoonish characters acceptable (2024-01-03). | DT-2a URL | 2023-08-16; 2024-01-03 | verbatim | medium (C5) |
| DT-2d | Admin: AI uploads earn the same royalties as regular uploads. | DT-2a URL | no date in producer's read (A1: 2023-06-22) | verbatim | medium |
| DT-3 | Images must be over 3 MP; file size no longer a constraint. | https://www.dreamstime.com/blog/how-to-become-dreamstime-contributor-54767 | 2020-10-02 | summary, A1✓ | low (stale) |
| DT-4 | JPEG highest quality, 300 DPI, sRGB (second profile name garbled), min 3 MP; title and description in English (keywords not mentioned); form shows three category fields. | https://www.dreamstime.com/blog/how-to-become-contributor-dreamstime-53779 | 2020-04-10 | verbatim | low (stale) |
| DT-5 | CSV templates "Image data" + legends and "MR data" + legends; upload images first, wait for Unfinished, then CSV; MR spreadsheet first in FTP modelrelease subfolder; no AI field, no numeric limits. | https://www.dreamstime.com/upload-csv-tutorial (failed) ; https://www.dreamstime.com/jp/upload-csv-tutorial | undated | verbatim (mirror) | medium |
| DT-6 | FTP upload.dreamstime.com, plain FTP, passive, numeric account ID; files appear in Unfinished; no quota stated. | https://ar.dreamstime.com/ftp_instructions | undated | summary | medium |
| DT-7 | Non-exclusive 25–50%; exclusive 60% (with upload bonuses); on net sales; upload via site or mobile app (offline sync); bulk tools only as a link; no FTP mention on this page. | https://www.dreamstime.com/dk/upload | undated | verbatim | medium |

*D. 123RF*

| ID | Claim | Source URL | Published | Read | Conf. |
|---|---|---|---|---|---|
| RF-1 | AI content only in "AI Generated Images" category; contributor must ensure tools/models grant the right to license content to others. | https://www.blog.123rf.com/123rf-guidelines-for-ai-generated-content | 2023-02-08, upd. 2023-12-21 | verbatim | medium (aging) |
| RF-2a | AI image rule: no watermarks, nudity, anatomy errors, hard-to-understand concepts; no near-duplicate spam; no infringing third-party rights via real people, places, brands/trademarks; releases for any identifiable person, brand, trademark, place or property. | RF-1 URL | same | verbatim | medium |
| RF-2b | AI tag rule: tags must not name real places/property, real people, brands/trademarked property; titles/descriptions not addressed. | RF-1 URL | same | verbatim | medium |
| RF-3 | AI images ≥6 MP (≈2000×3000); upscaling tools suggested for blur. | RF-1 URL | same | verbatim (6 MP) / summary (tip) | medium |
| RF-4a | Photos: JPEG ≥80% quality, ≥6 MP, ≤30 MB. | https://blog.123rf.com/how-to-upload-photos-or-illustrations | 2020-06-26, upd. 2022-08-10 | verbatim, A1✓ | medium |
| RF-4b | Vectors: JPG ≥1600×1600 plus Illustrator 8 EPS with same filename. | RF-4a URL | same | summary | medium |
| RF-4c | Image-content rule: photos/illustrations must not show company names, product names, recognisable brands, dates, trademarked designs. | RF-4a URL | same | verbatim | medium |
| RF-4d | Metadata rule: descriptions and keywords must not contain copyrighted keywords (photos, vectors) or camera brand (photos, editorial). | RF-4a URL | same | verbatim | medium |
| RF-4e | Web form best for <10 files; FTP for large numbers. | RF-4a URL | same | verbatim | medium |
| RF-5 | 8 levels on last 12 months' downloads; credit sales 30%→60%; subscription $0.216→$0.432. | https://www.123rf.com/contrib_structure/ | undated | summary, A1✓ | medium |
| RF-6 | Older page: 30–60% by level (corroboration only). | https://www.blog.123rf.com/2-royalties-commissions-and-payment | 2014-02-03 | summary | low (stale) |

*E. Magnific (formerly Freepik)*

| ID | Claim | Source URL | Published | Read | Conf. |
|---|---|---|---|---|---|
| MG-1 | Freepik now Magnific; freepik.com redirects; earnings, payout schedule, author pages kept. | https://www.magnific.com/ai/docs/freepik-is-now-magnific | undated | summary | medium |
| MG-2a | Tag AI with AI button or `_ai_generated` CSV keyword; EPS/PSD with any AI elements must be tagged; wrongly tagged may be rejected. | https://www.magnific.com/ai/contributors/ai-generated-resources-general-guidelines | undated | verbatim | medium (C9) |
| MG-2b | Malformations, flat/low-detail texture, excessive similarity, duplicates declined. | MG-2a URL | undated | verbatim | medium |
| MG-3 | CSV: File name; Title; Keywords; Prompt; Model (semicolons); Prompt/Model only for AI; Model must match dropdown; keywords comma-separated; no limits. | https://www.magnific.com/ai/contributors/how-to-create-a-csv-file | undated | summary | medium (C9) |
| MG-4 | Photos JPEG, RGB, sRGB/Adobe RGB/ProPhoto/P3, >0.5 MB, 2,000–10,000 px any side, title/keywords embedded; vectors EPS in CC; model release for identifiable person, property release for identifiable property. | https://www.magnific.com/ai/contributors/content-submission-requirements | undated | verbatim | medium (C7, C8) |
| MG-5 | Photos 2,000–8,000 px, <1.5 MB; EPS CS6; FTP only with ≥500 published. | https://www.magnific.com/in/ai/contributors/ftp-upload-method | undated | verbatim, A1✓ | low (C7, C8) |
| MG-6 | Level 1 test 150–200 assets by web; Level 2 1–200 (no time unit), 500 published to progress; Level 3 ≤200/month, FTP or web; review ≤25 working days. | https://www.magnific.com/ai/contributors/contributor-level-upload | undated | verbatim, A1✓ | medium |
| MG-7 | First test one format; retry after a month if not accepted; files not sent for review within 180 days removed. | https://www.magnific.com/ai/contributors/first-upload | undated | summary | medium |
| MG-8 | Pay per download: 50% of net subscriber revenue by weighted downloads (icons 1; photos, vectors, PSDs 3; video 12); page still says "Freepik's subscribers"; minimum 25 USD / 50 EUR a month (payout detail → T-0003). | https://www.magnific.com/ai/contributors/payment-information | undated | verbatim, A1✓ | medium |
| MG-9 | All contributor images Premium (subscribers only); review ≤25 working days, sometimes longer. | https://www.magnific.com/ai/docs/faqs-for-contributors | undated | verbatim | medium |
| MG-10 | Non-exclusive licence for distribution/sublicensing; contributor keeps rights, may sell elsewhere; share always 50% of net revenue incl. distribution partners. | https://www.magnific.com/ai/contributors/content-distribution | undated | verbatim | medium |
| MG-11 | FAQ: assets must be "100% original and created by you"; no AI mention. | MG-9 URL | undated | verbatim | medium (C12) |
| MG-12 | Creator's Community terms (June 2026): user warrants ownership or all licences/rights/consents for submitted content; coverage of stock contributor programme not stated. | https://www.magnific.com/legal/creators-community-terms | June 2026 | verbatim | low |

*F. Vecteezy*

| ID | Claim | Source URL | Published | Read | Conf. |
|---|---|---|---|---|---|
| VZ-1a | Tick "AI-generated?" in Add Data, then choose program from dropdown. | https://eezycontributors.zendesk.com/hc/en-us/articles/12280307827476-AI-Generated-Guidelines | undated | verbatim | medium (C10) |
| VZ-1b | Model release if a real person included; property release if a reference image used (must own full copyright); no release for text-only prompts; no trademarked/copyrighted entities; content rejected for technical quality may not be resubmitted. | VZ-1a URL | undated | verbatim | medium |
| VZ-1c | AI photos must be photorealistic; illustrated photo content not accepted; no near-duplicates. | VZ-1a URL | undated | summary | medium |
| VZ-2 | "AI generated" phrase required in titles and keywords; no famous people; Midjourney named. | https://www.vecteezy.com/blog/contributor/ai-images-contributors | 2023-05-09 | summary | low (C10) |
| VZ-3 | Photos JPEG lowest compression, sRGB, 4–50 MP, ≤50 MB; no digitally resized images; account blocked if first two batches rejected; review ≤20 business days. | https://eezycontributors.zendesk.com/hc/en-us/articles/360037454312 | undated | summary, A1✓ | medium |
| VZ-4 | Non-exclusive; apply with 10 best files; not accepted: logo templates, 3D renders, JPG illustrations, photos with added text; Pro 50%; Free $5 per 1,000 (photos, vectors), $10 (video). | https://www.vecteezy.com/contributors | undated | summary, A1✓ | medium |
| VZ-5 | Free $5 per 1,000; Pro 50/50 of Pro revenue. | https://eezycontributors.zendesk.com/hc/en-us/articles/360024753291-PPD-Free-vs-PPD-Pro | undated | summary | medium |
| VZ-6 | Web dropzone; batch edits ≤100 files; Vecteezy decides Pro inclusion. | https://www.vecteezy.com/blog/contributor/new-upload-process | 2021-04-28 (mod. 2025-09-19) | summary | low–medium |
| VZ-7 (new) | Titles <100 characters, no punctuation; 20–30 keywords, first 5 most important, comma-separated, English only; no brand names as keywords; ethnicity keywords need a model release. | https://eezycontributors.zendesk.com/hc/en-us/articles/360025313292-Titles-Keywords-Descriptions | undated | verbatim | medium |
| VZ-8 (new) | General site Terms of Use (not a contributor agreement): users warrant they created and own contributions or hold needed licences, rights, consents, releases; no AI clause. | https://vecteezy.com/terms | 2025-10-06 | verbatim | low |

**Neutral comparison** (alphabetical; cells trace to finding IDs)

| | 123RF | Adobe Stock | Dreamstime | Magnific (ex-Freepik) | Vecteezy |
|---|---|---|---|---|---|
| AI labelling | AI category only (RF-1) | Gen-AI checkbox + fictional people/property checkbox (AD-2) | Statement in description (or title per admin) + AI category (DT-1, DT-2a) | AI button or `_ai_generated`; CSV Prompt/Model (MG-2a, MG-3) | Checkbox + program dropdown; 2023 blog says phrase (VZ-1a, VZ-2) |
| Generator-licence statement | Explicit (RF-1) | Explicit (AD-1, AD-4) | Explicit (DT-1) | Not found; general terms only (MG-11, MG-12; G4) | Not found; general terms only (VZ-8; G4) |
| Approved-tool list | None | None; examples named (AD-4) | None; any tool if conditions met (DT-2b) | Dropdown, not public (MG-3) | Dropdown, not public (VZ-1a) |
| AI people | Releases for identifiable people (RF-2a) | Fictional allowed with flag; real need release (AD-2, AD-5) | Conflicting (C5) | Model release for identifiable person (MG-4) | Release if real person used (VZ-1b) |
| Editorial for AI | Not stated (G7) | Not allowed (AD-6) | Not stated (G7) | Not stated (G7) | Not stated (G7) |
| Min resolution | 6 MP (RF-3, RF-4a) | 4 MP (AD-8) | 3 MP, 2020 (DT-3, DT-4) | 2,000 px side (MG-4, MG-5) | 4 MP (VZ-3) |
| Max size | 30 MB (RF-4a) | 100 MP / 45 MB; route limits (AD-8, AD-12, C3) | Not a constraint, 2020 (DT-3) | Conflicting (C7) | 50 MP / 50 MB (VZ-3) |
| Format / colour | JPEG ≥80% (RF-4a) | JPEG, sRGB (AD-8) | JPEG, sRGB, 2020 (DT-4) | JPEG, RGB, 4 profiles (MG-4) | JPEG, sRGB, no resizing (VZ-3) |
| Metadata limits | Not found (G3) | Title 70; keywords 49 or 50 (C1); UTF-8 CSV (AD-10, AD-11) | Not found (G1) | Not found (G6); semicolon CSV (MG-3) | Title <100; 20–30 keywords guidance (VZ-7) |
| Metadata content rules | No copyrighted keywords or camera brand (RF-4d); AI tags no real names (RF-2b) | No artist/person/IP names; no "generative AI" in title (AD-3, AD-4) | Title/description English, 2020 (DT-4) | Title/keywords embedded (MG-4) | English; no brand keywords (VZ-7) |
| Upload methods | Web, FTP (RF-4e) | Browser, FTP, Creative Cloud apps (AD-12) | Web, app, FTP; CSV via FTP (DT-5–7) | Web; FTP with 500+ published (MG-5) | Web dropzone (VZ-6); FTP/CSV not found (G5) |
| Quotas / entry gate | Not found (G3) | Weekly + review-queue caps unpublished; max 3 similar (AD-13, AD-6) | Not found (G1) | 150–200 test; Level 3 ≤200/month (MG-6, MG-7) | 10-file application; block after 2 rejected batches (VZ-3, VZ-4) |
| Review time | Not found (G3) | 2–5 business days (AD-12) | No figure (G1) | ≤25 working days (MG-6, MG-9) | ≤20 business days (VZ-3) |
| Royalty | 30–60% by level; $0.216–0.432/sub download (RF-5) | 33% / 35% video; sub minimums (AD-14) | 25–50% / 60% exclusive (DT-7) | 50% of net, weighted PPD (MG-8, MG-10) | Pro 50% / Free $5 per 1,000 (VZ-4, VZ-5) |
| Exclusivity | Not stated | Not stated | Exclusive option 60% (DT-7) | Non-exclusive (MG-10) | Non-exclusive (VZ-4) |
| Evidence freshness | AI guidance 2023-12 | 2026 | AI page undated; specs 2020 | Undated | Mostly undated |

**contradictions** (reported, not resolved)
- C1 Adobe keywords: CSV page 50 (AD-10, 2026-09-02) vs titles page 49 (AD-11, 2026-08-18).
- C2 Adobe title: CSV hard max 70 vs titles page guidance.
- C3 Adobe size by route: spec pages 100 MP/45 MB; upload page general 100 MP/45 MB but Creative Cloud apps 65 MP/30 MB and browser 30 MB per file; not reconciled (AD-8, AD-12).
- C4 Adobe quotas: "as many as you wish" vs 2025-05-20 weekly and review-queue limits (AD-12, AD-13).
- C5 Dreamstime AI people: faces with release (DT-1) vs no AI people at all (DT-2c).
- C6 Dreamstime label location: description (DT-1) vs title or description (DT-2a).
- C7 Magnific photo specs: 2,000–10,000 px >0.5 MB (MG-4) vs 2,000–8,000 px <1.5 MB (MG-5).
- C8 Magnific EPS: CC vs CS6 (MG-4, MG-5).
- C9 Magnific CSV AI flag: `_ai_generated` vs Prompt/Model columns; unclear if both (MG-2a, MG-3).
- C10 Vecteezy labelling: checkbox+dropdown vs title/keyword phrase (VZ-1a, VZ-2).
- C11 Shutterstock FAQ dates: unlabelled 2025-07-17 vs "Last updated 2024-04-18" (https://submit.shutterstock.com/help/en/articles/10594676-ai-generated-content-on-shutterstock-contributor-faq); policy same on both pages.
- C12 Magnific (interpretation): FAQ "created by you" without AI mention vs AI guidelines accepting AI (MG-11, MG-2a).

**gaps** (pages checked)
- G1 Dreamstime — numeric metadata limits, quotas, review time, current specs not found. Checked DT-1, DT-3–DT-7 (jp mirror). Failed: https://www.dreamstime.com/faqs-detail-2 (client error), https://www.dreamstime.com/faq_search.php?faq_field=editorial (robots.txt), dreamstime.com/terms (not on allowlist).
- G2 Adobe — weekly limit numbers, SFTP/API, AI flag in CSV not found. Checked AD-10, AD-12, AD-13, https://helpx.adobe.com/stock/contributor/submit-your-content/submit-generative-ai-content/submit-generative-ai-content.html.
- G3 123RF — numeric metadata limits, quotas, review time not found. Checked RF-1, RF-4a, https://www.123rf.com/contrib_structure/, https://blog.123rf.com/thriving-ethically-our-commitment-to-ai-ethics-amidst-the-generative-a-i-wave (2023, no rules); site-restricted search found no limits page.
- G4 Generator-licence statement (Magnific, Vecteezy) not found. Magnific checked MG-2a, MG-3, MG-4, MG-9, MG-10, MG-12, https://www.magnific.com/ai/docs/ai-content-and-copyright (own tools only). Vecteezy checked VZ-1a, VZ-4, VZ-5, VZ-7, VZ-8, https://eezycontributors.zendesk.com/hc/en-us/articles/360058481191 (licence types only). No public contributor agreement; dropdowns not public.
- G5 Vecteezy — FTP, CSV, description length not found (VZ-1a, VZ-3, VZ-4, VZ-6, VZ-7).
- G6 Magnific — title length, keyword count not found (MG-2a, MG-3, MG-4, MG-5, MG-9).
- G7 Editorial use of AI not stated by 123RF (RF-1, RF-4a), Dreamstime (DT-1, DT-2a), Magnific (MG-2a, MG-4), Vecteezy (VZ-1a, VZ-3).
- G8 Getty: https://www.gettyimages.com/company/ai-free-imagery-policy did not load; https://contributors.gettyimages.com/article/10847 no body text; status rests on iStock page.
- G9 Not screened (cap): Canva (pages didn't load), Envato, Stocksy, Pixta, Wirestock — with the Principal (DR-0009 Q5).
- G10 Unconfirmed, not used: contributor post (2025-01-11) that Adobe search hid AI by default; community manager (2025-01-15) mentioned tests, neither confirmed nor denied: https://community.adobe.com/t5/stock-contributors-discussions/attention-starting-today-adobe-stock-hides-ai-images-for-customers-by-default/m-p/15085526
- G11 Locale mirrors: Adobe il_en (AD-10), Dreamstime ar. (DT-6), dk (DT-7), jp (DT-5).
- G12 Magnific payment page still says "Freepik's subscribers" (MG-8).
- G13 No page read raw (see Read column).

**implications** (options; impact)
1. Choose any subset of the five (S); each needs VERIFIED facts first (DC-PS§3.3); settle C1, C5, C7, C9, C10 with the agency or by cross-check before submission.
2. Generator licence gates every option (S): Adobe, Dreamstime, 123RF state the test explicitly; for Magnific and Vecteezy the test is interpretation of general warranties (MG-12, VZ-8) plus dropdown listing. Production generator = API chosen after T-0004 (DR-0008); no ChatGPT-made image (DR-0010).
3. Output resolution vs minimums (S): 123RF 6 MP; Adobe, Vecteezy 4 MP; Magnific 2,000 px. Upscaling: Adobe warns against degrading; 123RF suggests tools; Vecteezy rejects digitally resized images.
4. Magnific 150–200 first test vs canary (≤10) and R3 threshold (50/day) (S, or I via RS-PS-08) — with the Principal (DR-0009 Q6).
5. Dreamstime AI-people rule, either reading, stricter than Adobe's (S); people concepts may need to be agency-specific.
6. Magnific and Vecteezy contributor agreements (shown at sign-up) would close G4 (S); account creation out of scope.
7. Five non-accepting agencies excluded (S); re-screen at fact expiry.

**facts for register** — all UNVERIFIED until A2 / OpenAI cross-check (P-RES§5). F-ID by orchestrator. Accessed 2026-11-14. TTL (L6§5.2, DR-0009): AI/content policy 90 d; SPEC 180 d; META limits/formats 180 d, META content rules 90 d; UPLOAD methods 180 d, quotas/entry gates/review times 90 d; ROYALTY 90 d.

| Key | Statement | Source URL | Published | TTL |
|---|---|---|---|---|
| PS-AGENCY-AI-adobestock | Accepts generative-AI images, vectors and video | https://helpx.adobe.com/stock/contributor/submit-your-content/submit-generative-ai-content/generative-ai-content-guidelines.html | 2026-06-11 | 90 d |
| PS-AGENCY-AI-adobestock | "Created using generative AI tools" checkbox required for all gen-AI content | same | 2026-06-11 | 90 d |
| PS-AGENCY-AI-adobestock | Fictional people/property checkbox required when such content appears | same | 2026-06-11 | 90 d |
| PS-AGENCY-AI-adobestock | AI label required when Photoshop/Illustrator gen-AI adds or changes the main subject; not for background extension or clean-up | same | 2026-06-11 | 90 d |
| PS-AGENCY-AI-adobestock | No artist, real-person or fictional-character names, copyrighted works, government agencies or third-party IP in prompts, titles or keywords | same | 2026-06-11 | 90 d |
| PS-AGENCY-AI-adobestock | AI content must not be described as depicting a real news event | same | 2026-06-11 | 90 d |
| PS-AGENCY-AI-adobestock | Model release for content depicting/based on an identifiable real person; property release for real property | same | 2026-06-11 | 90 d |
| PS-AGENCY-AI-adobestock | Titles omit "generative AI" and prompt parameters | https://helpx.adobe.com/stock/contributor/submit-your-content/submit-generative-ai-content/submit-generative-ai-content.html | 2026-06-11 | 90 d |
| PS-AGENCY-AI-adobestock | Generator licence must allow commercial licensing; contributor confirms with the tool provider | same | 2026-06-11 | 90 d |
| PS-AGENCY-AI-adobestock | No approved-tool list; Firefly, Midjourney, DALL-E named as examples | same | 2026-06-11 | 90 d |
| PS-AGENCY-AI-adobestock | Gen-AI content cannot be submitted to Illustrative Editorial | https://helpx.adobe.com/stock/contributor/submit-your-content/submit-generative-ai-content/adobe-stock-generative-ai-faq.html | 2026-06-11 | 90 d |
| PS-AGENCY-AI-adobestock | Max three versions of similar assets; excess may lead to blocking | same | 2026-06-11 | 90 d |
| PS-AGENCY-AI-adobestock | Photorealistic AI submitted as Photos; other AI as Illustrations | same | 2026-06-11 | 90 d |
| PS-AGENCY-SPEC-adobestock | Photos: JPEG, sRGB, 4–100 MP, max 45 MB | https://helpx.adobe.com/stock/contributor/submit-your-content/submit-photos/technical-legal-requirements-photo-submission.html | 2026-06-11 | 180 d |
| PS-AGENCY-SPEC-adobestock | Illustrations: JPEG, sRGB, 4–100 MP, max 45 MB | https://helpx.adobe.com/stock/contributor/submit-your-content/submit-illustrations/technical-legal-requirements-illustration-submission.html | 2026-06-11 | 180 d |
| PS-AGENCY-SPEC-adobestock | Creative Cloud app uploads: 4–65 MP, max 30 MB (C3) | https://helpx.adobe.com/au/stock/contributor/help/upload-manage-content.chromeless.html | undated | 180 d |
| PS-AGENCY-META-adobestock | CSV: .csv in UTF-8, max 5,000 rows and 1 MB | https://helpx.adobe.com/il_en/stock/contributor/manage-your-portfolio/csv-requirements-content.html | 2026-09-02 | 180 d |
| PS-AGENCY-META-adobestock | CSV Title max 70 characters (C2) | same | 2026-09-02 | 180 d |
| PS-AGENCY-META-adobestock | CSV Keywords max 50 (C1) | same | 2026-09-02 | 180 d |
| PS-AGENCY-META-adobestock | CSV template has no AI column | same | 2026-09-02 | 180 d |
| PS-AGENCY-META-adobestock | Keywords max 49; first 10 most important (C1) | https://helpx.adobe.com/stock/contributor/help/titles-and-keyword | 2026-08-18 | 180 d |
| PS-AGENCY-META-adobestock | Titles and keywords in one language, matching the account | same | 2026-08-18 | 90 d |
| PS-AGENCY-UPLOAD-adobestock | Upload by browser (30 MB per file), FTP, or Creative Cloud apps | https://helpx.adobe.com/au/stock/contributor/help/upload-manage-content.chromeless.html | undated | 180 d |
| PS-AGENCY-UPLOAD-adobestock | Review target 2–5 business days | same | undated | 90 d |
| PS-AGENCY-UPLOAD-adobestock | Weekly submission limit and review-queue cap exist; numbers unpublished (C4) | https://community.adobe.com/announcements-37/new-submission-limits-for-adobe-stock-contributors-315961 | 2025-05-20 | 90 d |
| PS-AGENCY-ROYALTY-adobestock | 33% non-video, 35% video of net per-licence price | https://helpx.adobe.com/stock/contributor/payments-earnings/royalties-pricing/royalty-rates-assets.html | 2026-10-27 | 90 d |
| PS-AGENCY-ROYALTY-adobestock | Large-subscription minimum per licence $0.33 / $0.36 / $0.38 by lifetime licences | same | 2026-10-27 | 90 d |
| PS-AGENCY-AI-dreamstime | Accepts AI images if the contributor holds all rights | https://www.dreamstime.com/ai-generated-images | undated | 90 d |
| PS-AGENCY-AI-dreamstime | Warns some tools give full ownership only on paid plans | same | undated | 90 d |
| PS-AGENCY-AI-dreamstime | Description must state the image is AI-generated (C6) | same | undated | 90 d |
| PS-AGENCY-AI-dreamstime | Category "Illustrations and Clip Art/AI-generated" mandatory | same | undated | 90 d |
| PS-AGENCY-AI-dreamstime | Generated faces only if a model release can be obtained (C5) | same | undated | 90 d |
| PS-AGENCY-AI-dreamstime | Admin: title or description must state AI use (C6) | https://www.dreamstime.com/boards/forum-10/thread-53554 | 2024-09-26 (edit) | 90 d |
| PS-AGENCY-AI-dreamstime | Admin: no AI-generated people, fictional or not; cartoonish characters OK (C5) | same | 2024-01-03 | 90 d |
| PS-AGENCY-AI-dreamstime | Admin: images from any AI tool accepted if conditions are met | same | 2023-10-06 | 90 d |
| PS-AGENCY-SPEC-dreamstime | Minimum 3 MP (stale source; needs fresh primary) | https://www.dreamstime.com/blog/how-to-become-contributor-dreamstime-53779 | 2020-04-10 | 180 d |
| PS-AGENCY-SPEC-dreamstime | JPEG at highest quality, sRGB (stale source) | same | 2020-04-10 | 180 d |
| PS-AGENCY-SPEC-dreamstime | File size not a constraint (stale source) | https://www.dreamstime.com/blog/how-to-become-dreamstime-contributor-54767 | 2020-10-02 | 180 d |
| PS-AGENCY-META-dreamstime | Title and description in English (stale source) | https://www.dreamstime.com/blog/how-to-become-contributor-dreamstime-53779 | 2020-04-10 | 90 d |
| PS-AGENCY-META-dreamstime | CSV uses Image and MR spreadsheet templates; no AI field | https://www.dreamstime.com/jp/upload-csv-tutorial (mirror of https://www.dreamstime.com/upload-csv-tutorial) | undated | 180 d |
| PS-AGENCY-UPLOAD-dreamstime | Images first; CSV by FTP after they appear in Unfinished; MR spreadsheet first in modelrelease folder | https://www.dreamstime.com/jp/upload-csv-tutorial | undated | 180 d |
| PS-AGENCY-UPLOAD-dreamstime | FTP: upload.dreamstime.com, plain FTP, passive, numeric account ID | https://ar.dreamstime.com/ftp_instructions | undated | 180 d |
| PS-AGENCY-UPLOAD-dreamstime | Upload via website and mobile app (offline sync) | https://www.dreamstime.com/dk/upload | undated | 180 d |
| PS-AGENCY-ROYALTY-dreamstime | Non-exclusive royalties 25–50% of net sales | same | undated | 90 d |
| PS-AGENCY-ROYALTY-dreamstime | Exclusive contributors 60% of net sales (with upload bonuses) | same | undated | 90 d |
| PS-AGENCY-ROYALTY-dreamstime | Admin: AI uploads earn the same royalties as regular uploads | https://www.dreamstime.com/boards/forum-10/thread-53554 | not shown to producer (A1: 2023-06-22) | 90 d |
| PS-AGENCY-AI-123rf | Accepts AI content meeting quality, rights and technical standards | https://www.blog.123rf.com/123rf-guidelines-for-ai-generated-content | 2023-02-08, upd. 2023-12-21 | 90 d |
| PS-AGENCY-AI-123rf | AI content only in the "AI Generated Images" category | same | upd. 2023-12-21 | 90 d |
| PS-AGENCY-AI-123rf | Generation tools must grant the right to license output to others | same | upd. 2023-12-21 | 90 d |
| PS-AGENCY-AI-123rf | AI images must not contain watermarks, nudity or anatomy errors | same | upd. 2023-12-21 | 90 d |
| PS-AGENCY-AI-123rf | Near-duplicate AI images with slight changes count as spam | same | upd. 2023-12-21 | 90 d |
| PS-AGENCY-AI-123rf | Releases required when AI content depicts an identifiable person, brand, trademark, place or property | same | upd. 2023-12-21 | 90 d |
| PS-AGENCY-AI-123rf | Images (all types) must not show company names, product names, recognisable brands, dates or trademarked designs | https://blog.123rf.com/how-to-upload-photos-or-illustrations | upd. 2022-08-10 | 90 d |
| PS-AGENCY-META-123rf | AI tags must not name real places/property, real people, or brands | https://www.blog.123rf.com/123rf-guidelines-for-ai-generated-content | upd. 2023-12-21 | 90 d |
| PS-AGENCY-META-123rf | Descriptions and keywords must not contain copyrighted keywords or the camera brand | https://blog.123rf.com/how-to-upload-photos-or-illustrations | upd. 2022-08-10 | 90 d |
| PS-AGENCY-SPEC-123rf | AI images: minimum 6 MP (≈2000×3000) | https://www.blog.123rf.com/123rf-guidelines-for-ai-generated-content | upd. 2023-12-21 | 180 d |
| PS-AGENCY-SPEC-123rf | Photos: JPEG ≥80% quality, ≥6 MP, ≤30 MB | https://blog.123rf.com/how-to-upload-photos-or-illustrations | upd. 2022-08-10 | 180 d |
| PS-AGENCY-UPLOAD-123rf | Web form (<10 files) or FTP (large batches) | same | upd. 2022-08-10 | 180 d |
| PS-AGENCY-ROYALTY-123rf | 8 levels on trailing-12-month downloads; credit commission 30–60% | https://www.123rf.com/contrib_structure/ | undated | 90 d |
| PS-AGENCY-ROYALTY-123rf | Subscription payout $0.216–$0.432 per download, by level | same | undated | 90 d |
| PS-AGENCY-AI-magnific | Magnific (formerly Freepik) accepts AI photos, vectors, PSDs that follow guidelines and are tagged | https://www.magnific.com/ai/contributors/ai-generated-resources-general-guidelines | undated | 90 d |
| PS-AGENCY-AI-magnific | Tag AI with AI button or `_ai_generated` CSV keyword; wrongly tagged may be rejected (C9) | same | undated | 90 d |
| PS-AGENCY-AI-magnific | Malformations, low detail, excessive similarity, duplicates declined | same | undated | 90 d |
| PS-AGENCY-AI-magnific | AI files need Prompt and Model in CSV; Model must match panel dropdown (C9) | https://www.magnific.com/ai/contributors/how-to-create-a-csv-file | undated | 90 d |
| PS-AGENCY-AI-magnific | Model release for identifiable person; property release for identifiable property | https://www.magnific.com/ai/contributors/content-submission-requirements | undated | 90 d |
| PS-AGENCY-SPEC-magnific | Photos: JPEG, RGB, 2,000–10,000 px, >0.5 MB (C7) | same | undated | 180 d |
| PS-AGENCY-SPEC-magnific | Photos: 2,000–8,000 px, <1.5 MB (C7) | https://www.magnific.com/in/ai/contributors/ftp-upload-method | undated | 180 d |
| PS-AGENCY-META-magnific | CSV columns File name, Title, Keywords, Prompt, Model (semicolons); keywords comma-separated | https://www.magnific.com/ai/contributors/how-to-create-a-csv-file | undated | 180 d |
| PS-AGENCY-META-magnific | Title and keywords embedded in file metadata | https://www.magnific.com/ai/contributors/content-submission-requirements | undated | 180 d |
| PS-AGENCY-UPLOAD-magnific | First test: 150–200 assets, one format, by web | https://www.magnific.com/ai/contributors/first-upload | undated | 90 d |
| PS-AGENCY-UPLOAD-magnific | Level 2: 1–200 assets (no time unit stated) | https://www.magnific.com/ai/contributors/contributor-level-upload | undated | 90 d |
| PS-AGENCY-UPLOAD-magnific | Level 3: max 200 assets per month | same | undated | 90 d |
| PS-AGENCY-UPLOAD-magnific | FTP only with ≥500 published files | https://www.magnific.com/in/ai/contributors/ftp-upload-method | undated | 90 d |
| PS-AGENCY-UPLOAD-magnific | Review up to 25 working days | https://www.magnific.com/ai/contributors/contributor-level-upload | undated | 90 d |
| PS-AGENCY-UPLOAD-magnific | Failed first test: retry after one month | https://www.magnific.com/ai/contributors/first-upload | undated | 90 d |
| PS-AGENCY-UPLOAD-magnific | Files not sent for review within 180 days removed | same | undated | 90 d |
| PS-AGENCY-ROYALTY-magnific | Pay per download: 50% of each subscriber's net revenue by weighted downloads (photo, vector, PSD weight 3) | https://www.magnific.com/ai/contributors/payment-information | undated | 90 d |
| PS-AGENCY-ROYALTY-magnific | Minimum 25 USD / 50 EUR a month to be paid (payout detail → T-0003) | same | undated | 90 d |
| PS-AGENCY-ROYALTY-magnific | All contributor content Premium; subscribers only (MG-9) | https://www.magnific.com/ai/docs/faqs-for-contributors | undated | 90 d |
| PS-AGENCY-ROYALTY-magnific | Non-exclusive licence; contributor keeps rights, may sell elsewhere | https://www.magnific.com/ai/contributors/content-distribution | undated | 90 d |
| PS-AGENCY-ROYALTY-magnific | Revenue share 50% of net revenue whatever the source, incl. distribution partners | same | undated | 90 d |
| PS-AGENCY-AI-vecteezy | Accepts high-quality AI images and video | https://eezycontributors.zendesk.com/hc/en-us/articles/12280307827476-AI-Generated-Guidelines | undated | 90 d |
| PS-AGENCY-AI-vecteezy | Label with "AI-generated?" checkbox and program dropdown (C10) | same | undated | 90 d |
| PS-AGENCY-AI-vecteezy | Phrase "AI generated" required in titles and keywords (C10) | https://www.vecteezy.com/blog/contributor/ai-images-contributors | 2023-05-09 | 90 d |
| PS-AGENCY-AI-vecteezy | AI photos must be photorealistic; illustrated photo content not accepted | https://eezycontributors.zendesk.com/hc/en-us/articles/12280307827476-AI-Generated-Guidelines | undated | 90 d |
| PS-AGENCY-AI-vecteezy | Model release if a real person included (photo or name in prompt) | same | undated | 90 d |
| PS-AGENCY-AI-vecteezy | Property release if a reference image is used; must own full copyright to it | same | undated | 90 d |
| PS-AGENCY-AI-vecteezy | No release for AI content from a text prompt only | same | undated | 90 d |
| PS-AGENCY-AI-vecteezy | AI content must not include trademarked or copyrighted entities | same | undated | 90 d |
| PS-AGENCY-AI-vecteezy | Content rejected for technical quality may not be resubmitted | same | undated | 90 d |
| PS-AGENCY-SPEC-vecteezy | Photos: JPEG lowest compression, sRGB, 4–50 MP, ≤50 MB | https://eezycontributors.zendesk.com/hc/en-us/articles/360037454312 | undated | 180 d |
| PS-AGENCY-SPEC-vecteezy | Digitally resized images not accepted | same | undated | 180 d |
| PS-AGENCY-SPEC-vecteezy | Not accepted: logo templates, 3D renders, JPG illustrations, photos with added text | https://www.vecteezy.com/contributors | undated | 90 d |
| PS-AGENCY-META-vecteezy | Titles <100 characters, no punctuation | https://eezycontributors.zendesk.com/hc/en-us/articles/360025313292-Titles-Keywords-Descriptions | undated | 180 d |
| PS-AGENCY-META-vecteezy | 20–30 keywords; first 5 most important; comma-separated | same | undated | 180 d |
| PS-AGENCY-META-vecteezy | Keywords in English only | same | undated | 90 d |
| PS-AGENCY-META-vecteezy | Brand names may not be keywords | same | undated | 90 d |
| PS-AGENCY-UPLOAD-vecteezy | Web dropzone; batch edit up to 100 files | https://www.vecteezy.com/blog/contributor/new-upload-process | 2021-04-28 (mod. 2025-09-19) | 180 d |
| PS-AGENCY-UPLOAD-vecteezy | Application requires 10 best files | https://www.vecteezy.com/contributors | undated | 90 d |
| PS-AGENCY-UPLOAD-vecteezy | Account blocked if first two batches rejected | https://eezycontributors.zendesk.com/hc/en-us/articles/360037454312 | undated | 90 d |
| PS-AGENCY-UPLOAD-vecteezy | Review up to 20 business days | same | undated | 90 d |
| PS-AGENCY-ROYALTY-vecteezy | Pro: 50% revenue share | https://eezycontributors.zendesk.com/hc/en-us/articles/360024753291-PPD-Free-vs-PPD-Pro | undated | 90 d |
| PS-AGENCY-ROYALTY-vecteezy | Free: $5 per 1,000 downloads (photos, vectors); $10 per 1,000 (video) | https://www.vecteezy.com/contributors | undated | 90 d |
| PS-AGENCY-ROYALTY-vecteezy | Programme non-exclusive | same | undated | 90 d |
| PS-AGENCY-AI-shutterstock | Does not accept AI-generated content from contributors | https://submit.shutterstock.com/help/en/articles/10594622-content-policy-updates-ai-generated-content | 2025-07-16 | 90 d |
| PS-AGENCY-AI-istock-getty | Does not accept generative-AI visuals; minor AI retouching allowed | https://www.istockphoto.com/legal/ai-free-imagery-policy | 2026-09-14 | 90 d |
| PS-AGENCY-AI-alamy | Does not accept AI-generated imagery | https://www.alamy.com/blog/capturing-the-real-alamys-commitment-to-championing-authentic-photography | 2025-02-13 | 90 d |
| PS-AGENCY-AI-depositphotos | Does not accept AI-generated files from contributors | https://help.depositphotos.com/hc/en-us/articles/23198060694674-Can-I-upload-AI-generated-files-to-DepositPhotos | undated | 90 d |
| PS-AGENCY-AI-pond5 | Does not accept AI-generated content | https://www.pond5.com/help/en/articles/10086182-does-pond5-allow-ai-generated-content-for-licensing | 2024-11-05 | 90 d |

**open questions**
- OQ1 Does the chosen API's licence pass each agency's test (Adobe commercial licensing; Dreamstime all rights; 123RF right to license to others; Magnific/Vecteezy dropdown + general warranties MG-12, VZ-8)? (T-0004; T-0002 deferred, DR-0010)
- OQ2 API output resolution vs minimums; upscaling treatment (implication 3). (T-0004)
- OQ3 Eligibility, payout methods, tax forms at all five (DR-0006 Ukraine → T-0003); MG-8 minimum passed on.
- OQ4 Magnific/Vecteezy model dropdowns and contributor agreements; Adobe weekly limit numbers (account-only).
- OQ5 Dreamstime current specs and metadata limits (G1).
- OQ6 Resolution of C1–C12 (agency confirmation or A2 cross-check before VERIFIED).

criteria:
1 MET — 10 agencies screened with status, URL, published and accessed dates (A).
2 MET — every key per accepting agency answered or not found with pages checked (B–F, comparison, G1–G7).
3 MET — every finding and facts row has URL, published date (or undated), access date; licence claim narrowed to sourced (FND-1); C11 and G10 have URLs.
4 MET — C1–C12 and G1–G13 listed separately.
5 MET — neutral alphabetical comparison, no recommendation.
6 MET — one statement per facts row; backlog keys + PS-AGENCY-ROYALTY (DR-0009); TTLs per L6§5.2 and DR-0009; MG-9 included.
7 MET — open questions cover generator licence (T-0004; T-0002 per DR-0010) and country (Q-0001 → DR-0006 → T-0003).
self-check: P-RES§3 ✓ · L6 ✓ · scope ✓
=== END RESEARCH ===
