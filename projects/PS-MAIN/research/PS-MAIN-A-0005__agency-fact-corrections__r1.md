<!-- artifact: PS-MAIN-A-0005 · task: PS-MAIN-T-0006 · revision: r1 · status: SUBMITTED (A1 audit next) · filed by ORCH-PS-MAIN 2026-11-14 · producer: researcher (Claude Opus) · copied from the agent hand-back (no transcript on disk); content unchanged -->

RECEIPT, the RESEARCH packet and a separate QBATCH follow. In short: all six findings are answered FIXED. Two of them (the Vecteezy Editorial exclusion and the Vecteezy page dates) depend on the OpenAI cross-check's reading of the page, which my tools could not reproduce. That conflict is stated plainly below and not resolved.

=== RECEIPT PS-MAIN-T-0006 ===
from: RES (Deep Research chat, task PS-MAIN-T-0006)   to: ORCH-PS-MAIN
project: PS-MAIN   risk: R1
stamp: K@1.0.0 DC-PS@1.0.0 L2@1.0.0 L3@1.0.0 L6@1.0.0 P-RES@1.0.0 · ratified amendments: AM-0001, AM-0002, AM-0006, AM-0008 (DR-0020)
refs: BRIEF PS-MAIN-T-0006; PS-MAIN-A-0001 r2; PS-MAIN-T-0001__A2-audit__r2; DR-0017..DR-0023

- **Loaded:** /tmp/pack_T-0006.md (generated 2026-11-14T09:05): K, DC-PS, L2, L3, L6 and P-RES, all at 1.0.0; AMENDMENTS_PENDING AM-0001..AM-0009, all RATIFIED; profile PS-MAIN and the brief.
- **Inputs read:** A-0001 r2 (FR-001..FR-109 are facts rows 1–109; mapping checks out against A2: FR-064 is the Magnific Prompt/Model row and FR-084 is the Vecteezy 2023 blog row); the A2 cross-check r2, registers/FACTS.md and registers/DECISIONS.md.
- **Question:** Are the six A2 findings for the candidate agencies correct? What are the corrected, dated, canonically sourced facts for the affected keys?
- **Decision informed:** which keys can reach VERIFIED after the next cross-check (DC-PS§3.3), and later the Principal's agency choice (DR-0019). No recommendation.
- **Scope:** Adobe Stock, Dreamstime and Vecteezy, plus Getty/iStock for the date only. Keys: F-0009, F-0011, F-0015..F-0017, F-0028, F-0030. Date-only rows: FR-091, FR-092, FR-100, FR-101, FR-102, FR-106. Official agency pages, as of 2026-11-14.
- **Required confidence:** not set by the brief. Derived: primary-source evidence good enough for a P-RES§5 cross-check, because these facts will gate R2/R3 submissions.
- **Budget:** one session, web search and web fetch only. The fetch tool summarises pages, so every read is `read via summary` (AM-0002).
- **Questions:** none that block this work. One non-blocking question is in the QBATCH after the report.

=== END RECEIPT ===

=== RESEARCH PS-MAIN-T-0006 ===
from: RES (Deep Research chat, task PS-MAIN-T-0006)   to: ORCH-PS-MAIN
project: PS-MAIN   risk: R1
stamp: K@1.0.0 DC-PS@1.0.0 L2@1.0.0 L3@1.0.0 L6@1.0.0 P-RES@1.0.0 · AM-0001, AM-0002, AM-0006, AM-0008
refs: PS-MAIN-A-0001 r2; PS-MAIN-T-0001__A2-audit__r2 (FND-A2-001..003, 005..007); DR-0013, DR-0017..DR-0023; F-0009, F-0011, F-0015..F-0017, F-0028, F-0030 (corrected); F-0029, F-0031, F-0032, F-0034 (date only)

**Question:** For Adobe Stock, Dreamstime and Vecteezy (plus the Getty/iStock date), is each of the six cross-check findings right, and what are the corrected facts for the affected keys?
**Decision informed:** VERIFIED status of the affected keys (DC-PS§3.3), which then feeds the Principal's agency choice (DR-0019). No recommendation.

**Answer** · confidence: high for Adobe, Dreamstime, iStock and the Vecteezy metadata content; medium for the Vecteezy Editorial row and the Vecteezy dates.
1. All six findings are answered FIXED. FND-A2-001 still has an open read conflict (T6-C1). For FND-A2-002 the dates are the ones the A2 saw, because my tool shows no dates on Zendesk pages (T6-C2).
2. Vecteezy: the A2 quotes the official AI page (updated 2026-06-19) as saying AI files are not eligible for the Editorial collection. My three reads of that URL did not show the sentence. A non-primary guide dated 2026-06-26 repeats the rule. The rule is proposed as row T6-25, still UNVERIFIED.
3. Re-reading the Vecteezy AI page turned up two rules missing from r2's facts list: technical quality (T6-26) and near-duplicates (T6-27). No other new rule in the copy received.
4. Vecteezy titles: punctuation is discouraged, not banned (T6-29).
5. Adobe: browser upload is documented for every account; SFTP is for "qualified accounts" only, criteria not published; the Bridge route takes JPEG at 4–65 MP and up to 30 MB; no review time is published. Withdrawn: "FTP", the 30 MB browser limit and "2–5 business days".
6. Dreamstime: all six statements (FR-040..045) re-confirmed on the canonical pages, which show no dates. iStock shows no visible date.
7. New contradiction: Adobe's AI FAQ says three similar assets at most, while its illustration page says 3 to 5 variations (T6-C4).

Method: every page was read through the summarising fetch tool, so every row below is `read via summary` (AM-0002). Quotes were requested but came back through the summariser. All pages accessed 2026-11-14.

**Findings: response to the cross-check**

| FND | Sev. | Answer | Evidence | Source URL(s) | Published/updated | Accessed | Read | Conf. |
|---|---|---|---|---|---|---|---|---|
| FND-A2-001 | Critical | FIXED, with read conflict T6-C1 open | G7 "not stated" for Vecteezy is withdrawn. The comparison row and T6-25 now carry the exclusion in the A2's wording. My 3 reads returned the article with no "Editorial" in the body. The Editorial FAQ and the Editorial-vs-Commercial post say nothing on AI. A non-primary guide states the rule but cites no source. | https://eezycontributors.zendesk.com/hc/en-us/articles/12280307827476-AI-Generated-Guidelines ; https://eezycontributors.zendesk.com/hc/en-us/articles/4406109231892-Editorial-License-FAQ ; https://www.vecteezy.com/blog/contributor/editorial-vs-commercial | AI page: 2026-06-19 (A2 saw it; not shown to RES). FAQ: not shown. Blog: 2021-09-24 (modified 2025-09-19, from metadata) | 2026-11-14 | summary | medium |
| FND-A2-003 | Major | FIXED | AD-12 replaced by current canonical pages, split into T6-01..T6-11. The AU chromeless page returned legacy text to me (T6-C7) and is superseded either way. | photos, illustrations, vectors, video and upload-guidelines pages (2026-06-11); Bridge publish page and content-moderation page (2026-08-18). Full URLs in the facts rows. | 2026-06-11 / 2026-08-18 | 2026-11-14 | summary | high |
| FND-A2-005 | Major | FIXED | The page says "Refrain from punctuation (. , ! ? ;)" in titles; periods, commas, dashes, spaces and apostrophes allowed if not overused. FR-094 split into T6-28 and T6-29. FR-095..097 re-read: FR-095 split, FR-096 reworded ("should be in English"), FR-097 confirmed. One more rule added (T6-35). | https://eezycontributors.zendesk.com/hc/en-us/articles/360025313292-Titles-Keywords-Descriptions | 2021-07-13 (A2 saw it; not shown to RES) | 2026-11-14 | summary | high (content), medium (date) |
| FND-A2-002 | Major | FIXED, with dates as the A2 saw them (T6-C2) | Dates recorded: VZ-1 2026-06-19, VZ-3 2023-06-13, VZ-5 2026-05-12, VZ-7 2021-07-13. Re-read confirms every statement citing these pages. See the date table. | VZ-1, VZ-3 (…/articles/360037454312), VZ-5 (…/articles/360024753291-PPD-Free-vs-PPD-Pro), VZ-7 | as stated | 2026-11-14 | summary | medium |
| FND-A2-006 | Minor | FIXED | Canonical pages reachable. Every statement in FR-040..045 re-confirmed and split one fact per row (T6-12..T6-24). | https://www.dreamstime.com/upload-csv-tutorial ; https://www.dreamstime.com/ftp_instructions ; https://www.dreamstime.com/upload | not shown (only a "© 2000-2026" footer) | 2026-11-14 | summary | high |
| FND-A2-007 | Minor | FIXED | iStock page shows no visible date; head metadata has modified_time 2026-09-14, not displayed. Ban wording confirmed. Getty corroborators still unreachable or empty. | https://www.istockphoto.com/legal/ai-free-imagery-policy | not visible on page | 2026-11-14 | summary | high |

Opinion, not fact:
- The Vecteezy AI page carries 14 user comments, mostly complaining about bulk AI rejections given without reasons.
- An Adobe forum volunteer (2025-04-03) thinks SFTP access goes to "older, established accounts"; the asker relays that Adobe calls the criteria "private": https://community.adobe.com/questions-38/what-makes-my-account-qualified-315169

**Replacement text for A-0001 r2**
- **G7 (replaces it):** Editorial use of AI is not stated by 123RF (RF-1, RF-4a) or Dreamstime (DT-1, DT-2a). Vecteezy: the A2 quotes the AI page as excluding AI files from the Editorial collection (T6-25), but my read did not reproduce that (T6-C1). Magnific unchanged and out of the pilot (DR-0018).
- **Comparison row "Editorial for AI":** 123RF Not stated (G7) · Adobe Not allowed (AD-6) · Dreamstime Not stated (G7) · Magnific unchanged (DR-0018) · Vecteezy **Not allowed per the A2's verbatim quote, page updated 2026-06-19 (T6-25, T6-C1)**.
- **Comparison, Adobe cells:** Max size 4–100 MP / 45 MB (AD-8, AD-9); Bridge route 4–65 MP / 30 MB (T6-10, T6-11). Upload methods: browser in the Contributor Portal; SFTP for "qualified accounts" (vectors and video named); Bridge Publish panel for JPEG photos (T6-01..T6-07). Review time: no figure published; varies with queue volume (T6-08). Quotas: upload limits exist, numbers not published (FR-025, T6-09); max 3 similar versions per the FAQ vs 3–5 per the illustration page (T6-C4).
- **Comparison, Vecteezy cells:** Metadata limits: title under 100 characters; 20–30 keywords (T6-28, T6-30). Metadata content rules: punctuation discouraged, not banned; keywords in English; no brand names; ethnicity keywords need a model release (T6-29, T6-33..35). Evidence freshness: AI page 2026-06-19, photo spec 2023-06-13, PPD 2026-05-12, titles/keywords 2021-07-13, all as the A2 saw them.
- **Comparison, Dreamstime upload cell:** content unchanged; sources now the canonical pages (T6-14..T6-22).

**Contradictions** (reported, not resolved)
- **T6-C1, Vecteezy AI page read conflict.** The A2 quotes "AI-generated files are not eligible for our Editorial collection" and an update date of 2026-06-19. I fetched the same URL three times on 2026-11-14: 8 headings, body ends with "AI-generated content must not include trademarked or copyrighted entities." No "Editorial" and no date. Non-primary corroboration: https://blog.photokeyworder.ai/?p=246 (published 2026-06-26, no citation). Interpretation: my tool may have served a copy from before 2026-06-19.
- **T6-C2, Vecteezy dates.** The A2 saw visible dates on VZ-1, 3, 5 and 7. My tool got no date from any Zendesk article, not even comment timestamps. Interpretation: my tool strips Zendesk date markup.
- **T6-C3, Vecteezy titles page, internal.** The "refrain from" list includes the period and comma, yet the same section allows periods and commas in moderation (T6-29).
- **T6-C4, Adobe similar-content cap.** The gen-AI FAQ (2026-06-11): "Submit a maximum of three iterations of similar assets…", excess may lead to account blocking or termination — FR-012, part of the VERIFIED key F-0008. The illustration page (2026-06-11): "Submit a maximum of 3 to 5 variations per subject, angle, or concept…". F-0008 is outside scope; flagged in the QBATCH.
- **T6-C5 (revises C3), Adobe size by route.** Spec pages give 4–100 MP and 45 MB; the Bridge route gives 4–65 MP and 30 MB (2026-08-18). Both current. The 30 MB browser limit now appears only on the legacy AU page.
- **T6-C6 (revises C4), Adobe quotas.** The AU-locale page (https://helpx.adobe.com/au/stock/contributor/help/uploading-content.html, undated) says "you can upload as many files as you want and there are no data limits". The canonical moderation page (2026-08-18) says "Upload limits help manage this volume", and FR-025 (2025-05-20) agrees. The canonical upload-guidelines page (2026-06-11) no longer makes the "as many as you want" claim.
- **T6-C7, Adobe AU chromeless page.** The A2 found it unreachable; my tool got legacy text naming FTP, Photoshop Fix/Mix and Internet Explorer. Superseded either way.

**Gaps** (pages checked)
- Adobe "qualified account" criteria not published (vectors and video pages, canonical upload guidelines, AU-locale upload page checked).
- Adobe SFTP file types: no official page names photos or illustrations; pages say SFTP covers "additional" or "other file types".
- Adobe Lightroom Classic route appears only on the AU-locale page (undated); no canonical current page found; not carried as a fact. https://helpx.adobe.com/stock/how-to/upload-content-to-adobe-stock.html now redirects (302) to adobe.com/learn.
- Adobe weekly-limit numbers still not published. Interpretation: plain FTP appears on no current Adobe page.
- Vecteezy AI page: if revised on 2026-06-19 and I saw an older copy, other new rules may be missing; the cross-check must re-read the whole page.
- Vecteezy pages that failed with client errors: Contributor Success Guide (https://eezycontributors.zendesk.com/hc/en-us/articles/39311975624212-Contributor-Success-Guide); Content Guidelines section and category pages; Help Center JSON API and a slug-less article URL blocked by the allowlist.
- Dreamstime: none of the three canonical pages shows a date; /upload links "Mass upload tools" and does not mention FTP; "if you are exclusive and upload bonuses" is ambiguous.
- Getty corroborators: https://www.gettyimages.com/company/ai-free-imagery-policy fails with a client error; https://contributors.gettyimages.com/article/10847 has no body text.

**Implications** (options for the decision-maker; predicted impact)
1. Vecteezy Editorial (S): treat AI files as excluded from Vecteezy Editorial now (conservative, matching Adobe's AD-6), or hold any Vecteezy editorial use until T6-25 is re-quoted. T6-25 stays UNVERIFIED either way.
2. Adobe automation route (S, or I if a rule set or manifest assumes FTP): browser is the only route documented for every account; SFTP depends on an undisclosed status; Bridge is a desktop route.
3. Adobe review monitoring (S): cannot assume 2–5 business days; no figure published.
4. Adobe variants (S): the profile's "Max variants per concept: 3" satisfies both readings in T6-C4.
5. Vecteezy titles (S): sparing periods, commas, dashes and apostrophes allowed.
6. Tooling (I): the fetch tool cannot see Zendesk dates and may serve stale copies; for Zendesk-hosted facts, dates and recent changes need the cross-check or a raw read.
7. TTL (S): the A2's "recalculate TTL from that date" not applied; the register computes expiry from the verification date (L6§5.1, §5.2).

**Facts for register.** All UNVERIFIED until the P-RES§5 cross-check. F-IDs left to the orchestrator; grouped key in the Key column. Accessed 2026-11-14 for every row; read via summary for every row. TTL per L6§5.2 and DR-0009.

| Row | Key (target F-ID) | Statement | Scope | Source URL | Published/updated | TTL | Replaces |
|---|---|---|---|---|---|---|---|
| T6-01 | PS-AGENCY-UPLOAD-adobestock (F-0011) | Photos and illustrations are uploaded in the Contributor Portal via Browse or drag-and-drop into the browser window | adobestock | https://helpx.adobe.com/stock/contributor/submit-your-content/submit-photos/submit-photos.html ; https://helpx.adobe.com/stock/contributor/help/uploading-content.html | 2026-06-11 (both) | 180 d | FR-023 (browser part) |
| T6-02 | same | Qualified accounts may upload vectors via SFTP as an alternative to drag-and-drop | adobestock | https://helpx.adobe.com/stock/contributor/submit-your-content/submit-vectors/submit-vectors-to-adobe-stock.html | 2026-06-11 | 180 d | FR-023 (FTP part) |
| T6-03 | same | Qualified accounts may upload videos via SFTP as an alternative to drag-and-drop | adobestock | https://helpx.adobe.com/stock/contributor/submit-your-content/submit-videos/submit-videos.html | 2026-06-11 | 180 d | FR-023 (FTP part) |
| T6-04 | same | SFTP is limited to "qualified accounts"; official pages do not state the criteria | adobestock | T6-02 URL ; T6-03 URL | 2026-06-11 | 90 d | new |
| T6-05 | same | An existing FTP client can be used by switching its connection type to SFTP | adobestock | T6-02 URL ; T6-03 URL | 2026-06-11 | 180 d | FR-023 ("FTP available") |
| T6-06 | same | SFTP uploads must be standalone files; files inside folders or archives are not supported | adobestock | T6-02 URL ; T6-03 URL | 2026-06-11 | 180 d | new |
| T6-07 | same | JPEG photos can be published from Adobe Bridge via the Publish panel; titles, categories and keywords are then added and submitted in the Contributor Portal | adobestock | https://helpx.adobe.com/bridge/using/publish-images-adobe-stock-contributor.html (page's canonical: https://helpx.adobe.com/bridge/desktop/share-and-export/publish-images-to-adobe-stock.html) | 2026-08-18 | 180 d | FR-023 (Creative Cloud part) |
| T6-08 | same | No review-time figure is published; moderation times vary with review-queue volume and by content type | adobestock | https://helpx.adobe.com/stock/contributor/content-moderation/content-moderation.html (…/help/the-review-process.html returns the same page) | 2026-08-18 | 90 d | FR-024 (2–5 days withdrawn) |
| T6-09 | same | Adobe applies upload limits to manage review-queue volume; no numbers stated (corroborates FR-025) | adobestock | T6-08 URL | 2026-08-18 | 90 d | new |
| T6-10 | PS-AGENCY-SPEC-adobestock (F-0009) | Bridge Publish-panel route: photo resolution 4 MP minimum, 65 MP maximum | adobestock | T6-07 URL | 2026-08-18 | 180 d | FR-016 |
| T6-11 | same | Bridge Publish-panel route: files must not be larger than 30 MB | adobestock | T6-07 URL | 2026-08-18 | 180 d | FR-016 |
| T6-12 | PS-AGENCY-META-dreamstime (F-0015) | CSV workflow uses an Image template (sheets "Image data", "Image legend") and an MR template (sheets "MR data", "Model release Legend"); Video and Audio templates also linked | dreamstime | https://www.dreamstime.com/upload-csv-tutorial | not shown | 180 d | FR-040 |
| T6-13 | same | The CSV tutorial and templates described contain no AI field | dreamstime | T6-12 URL | not shown | 180 d | FR-040 |
| T6-14 | PS-AGENCY-UPLOAD-dreamstime (F-0016) | Upload images first, let them be processed (appear in Unfinished), then upload the CSV | dreamstime | T6-12 URL | not shown | 180 d | FR-041 ("by FTP" dropped: channel not stated) |
| T6-15 | same | The model-release spreadsheet must be uploaded before the Image spreadsheet, into the FTP "modelrelease" subfolder | dreamstime | T6-12 URL | not shown | 180 d | FR-041 |
| T6-16 | same | FTP host upload.dreamstime.com, server type FTP (SFTP/FTPS not mentioned) | dreamstime | https://www.dreamstime.com/ftp_instructions | not shown | 180 d | FR-042 |
| T6-17 | same | FTP user name is the numeric Dreamstime account ID | dreamstime | T6-16 URL | not shown | 180 d | FR-042 |
| T6-18 | same | FTP transfer mode: Passive | dreamstime | T6-16 URL | not shown | 180 d | FR-042 |
| T6-19 | same | FTP-uploaded files move automatically to Unfinished, where the submission is completed | dreamstime | T6-16 URL | not shown | 180 d | FR-042 (new detail) |
| T6-20 | same | FTP image files must be placed outside the "additional" and "modelrelease" subfolders | dreamstime | T6-16 URL | not shown | 180 d | new |
| T6-21 | same | Upload via the website | dreamstime | https://www.dreamstime.com/upload | not shown | 180 d | FR-043 |
| T6-22 | same | Upload via the mobile app, including offline submission synced when back online | dreamstime | T6-21 URL | not shown | 180 d | FR-043 |
| T6-23 | PS-AGENCY-ROYALTY-dreamstime (F-0017) | Non-exclusive contributors: royalties 25–50%, calculated on net sales | dreamstime | T6-21 URL | not shown | 90 d | FR-044 |
| T6-24 | same | Exclusive contributors: 60% revenue share on all sales, on net sales (page: "if you are exclusive and upload bonuses") | dreamstime | T6-21 URL | not shown | 90 d | FR-045 |
| T6-25 | PS-AGENCY-AI-vecteezy (F-0028) | AI-generated files are not eligible for the Editorial collection. Wording is the A2's verbatim quote; my read did not reproduce it (T6-C1) | vecteezy | https://eezycontributors.zendesk.com/hc/en-us/articles/12280307827476-AI-Generated-Guidelines | 2026-06-19 (A2 saw it; not shown to RES) | 90 d | new (FND-A2-001) |
| T6-26 | same | AI files must be technically flawless, with no distortion, pixelation or warping | vecteezy | T6-25 URL | 2026-06-19 (A2 saw it) | 90 d | new (AC3) |
| T6-27 | same | Near-duplicates are not accepted; each file must differ noticeably in composition, elements or style | vecteezy | T6-25 URL | 2026-06-19 (A2 saw it) | 90 d | new (AC3; was VZ-1c, had no FR row) |
| T6-28 | PS-AGENCY-META-vecteezy (F-0030) | Titles under 100 characters | vecteezy | https://eezycontributors.zendesk.com/hc/en-us/articles/360025313292-Titles-Keywords-Descriptions | 2021-07-13 (A2 saw it; not shown to RES) | 180 d | FR-094 |
| T6-29 | same | Titles: punctuation discouraged, not banned. "Refrain from punctuation (. , ! ? ;)"; periods, commas, dashes, spaces and apostrophes allowed if not overused (T6-C3) | vecteezy | T6-28 URL | 2021-07-13 (A2 saw it) | 90 d | FR-094 |
| T6-30 | same | Use 20–30 keywords | vecteezy | T6-28 URL | 2021-07-13 (A2 saw it) | 180 d | FR-095 |
| T6-31 | same | Most relevant keywords first; the first 5 are the most important | vecteezy | T6-28 URL | 2021-07-13 (A2 saw it) | 180 d | FR-095 |
| T6-32 | same | Keywords separated by commas | vecteezy | T6-28 URL | 2021-07-13 (A2 saw it) | 180 d | FR-095 |
| T6-33 | same | Keywords should be in English; the system treats all keywords as English | vecteezy | T6-28 URL | 2021-07-13 (A2 saw it) | 90 d | FR-096 |
| T6-34 | same | Brand names may not be used as keywords; use generic terms | vecteezy | T6-28 URL | 2021-07-13 (A2 saw it) | 90 d | FR-097 (re-confirmed, date added) |
| T6-35 | same | Ethnicity keywords only when supported by a model release | vecteezy | T6-28 URL | 2021-07-13 (A2 saw it) | 90 d | new (was in VZ-7, had no FR row) |

**Carry-forward map** (statements in each key that A2 confirmed and that stay as in r2)

| Key | Carried forward unchanged | Replaced or withdrawn |
|---|---|---|
| F-0009 | FR-014, FR-015 | FR-016 → T6-10, T6-11 |
| F-0011 | FR-025 (corroborated by T6-09) | FR-023 → T6-01..T6-07 (FTP and the 30 MB browser limit withdrawn); FR-024 → T6-08 |
| F-0015 | FR-039 | FR-040 → T6-12, T6-13 |
| F-0016 | none | FR-041 → T6-14, T6-15; FR-042 → T6-16..T6-20; FR-043 → T6-21, T6-22 |
| F-0017 | FR-046 | FR-044 → T6-23; FR-045 → T6-24 |
| F-0028 | FR-082, FR-083, FR-085..FR-090 (date added); FR-084 | new T6-25..T6-27 |
| F-0030 | none | FR-094 → T6-28, T6-29; FR-095 → T6-30..T6-32; FR-096 → T6-33; FR-097 → T6-34; new T6-35 |

**Date-only corrections** (statements unchanged; re-read on 2026-11-14 confirms the content)

| FR rows | Key | Source | Published/updated |
|---|---|---|---|
| FR-082, 083, 085–090 | F-0028 | VZ-1 AI page | 2026-06-19 (A2 saw it; not shown to RES) |
| FR-091, 092 | F-0029 | https://eezycontributors.zendesk.com/hc/en-us/articles/360037454312 | 2023-06-13 (A2 saw it; not shown to RES) |
| FR-100, 101 | F-0031 | same | 2023-06-13 (A2 saw it; not shown to RES) |
| FR-102 | F-0032 | https://eezycontributors.zendesk.com/hc/en-us/articles/360024753291-PPD-Free-vs-PPD-Pro | 2026-05-12 (A2 saw it; not shown to RES) |
| FR-106 | F-0034 | https://www.istockphoto.com/legal/ai-free-imagery-policy | not visible on page (metadata modified_time 2026-09-14, not displayed) |

**Open questions** (research unknowns)
- What qualifies an Adobe account for SFTP, whether photos and illustrations may go by SFTP, and the weekly-limit numbers — likely visible only from inside an account.
- Whether Adobe still supports the Lightroom Classic route.
- The full current text of the Vecteezy AI page, beyond the copy received (T6-C1).
- Dates for the Dreamstime canonical pages.

Non-primary pages consulted, not used as fact sources: photokeyworder Vecteezy guide (https://blog.photokeyworder.ai/?p=246) · Adobe community "what makes my account qualified" (https://community.adobe.com/questions-38/what-makes-my-account-qualified-315169) · Adobe community "Adobe Stock missing in Lightroom publish services" (2018; https://community.adobe.com/questions-628/adobe-stock-missing-in-lightroom-publish-services-685314) · Vecteezy blog p=7974 (2023-05-09; https://www.vecteezy.com/blog/?p=7974) and p=6941 (https://www.vecteezy.com/blog/?p=6941) (official, no AI/Editorial rule) · Vecteezy "Why was my content rejected?" (https://eezycontributors.zendesk.com/hc/en-us/articles/360054985432-Why-was-my-content-rejected) (no AI mention).

criteria:
1 ✓ All six findings answered FIXED, each with source URLs, published/updated dates and access date 2026-11-14 (findings table).
2 ✓ Corrected rows cover all seven affected keys, one fact per row: T6-01..T6-35, plus the carry-forward map and the date-only table. Canonical URLs used; the Bridge row records both the fetched URL and the page's canonical URL (DR-0022). Dates given, or marked "not shown" or "A2 saw it".
3 ✓ (qualified) The Vecteezy AI page re-read in full (8 headings, every rule compared with r2); T6-26 and T6-27 added. The copy received may predate 2026-06-19 (T6-C1, gaps).
4 ✓ Contradictions T6-C1..T6-C7 and gaps listed.
5 ✓ This block present; the question is in a separate QBATCH (AM-0001).
self-check: P-RES§3 ✓ · L6 ✓ · scope ✓ — only official agency pages used as fact sources; fact, interpretation and opinion labelled; conflicts reported, not resolved; rows follow L6§5.1 fields, all marked read via summary; Magnific and FND-A2-004 excluded; no agency recommended; VERIFIED keys untouched except date-only rows; T6-C4 flagged, not changed.

=== END RESEARCH ===

=== QBATCH PS-MAIN-T-0006 ===
Q-?1 [impact: S | blocks: nothing in this report; affects the status of F-0008]
Context: F-0008 (PS-AGENCY-AI-adobestock) is VERIFIED and includes FR-012, "max three versions of similar assets", from the gen-AI FAQ (2026-06-11). Adobe's illustration submission page, also dated 2026-06-11, says "a maximum of 3 to 5 variations per subject, angle, or concept" (T6-C4). F-0008 is outside T-0006's scope.
Question: How should the register handle this contradiction?
A) Keep F-0008 VERIFIED and note T6-C4 on the row.   B) Set F-0008 to UNVERIFIED until a cross-check settles it.   C) Brief a separate research task.
Recommended: A. The profile's "Max variants per concept: 3" already meets the stricter reading, so no downstream work depends on the answer, and the FAQ is the AI-specific page.
Source: P-RES§3.3; L6§5.1; DR-0022; profile PS-MAIN parameter "Max variants per concept"
=== END QBATCH ===
