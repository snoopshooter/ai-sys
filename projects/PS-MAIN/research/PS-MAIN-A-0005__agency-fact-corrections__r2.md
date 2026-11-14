<!-- artifact: PS-MAIN-A-0005 · task: PS-MAIN-T-0006 · revision: r2 (CHANGE PACKET against r1; read together with ...__r1.md) · status: SUBMITTED (A1 re-audit next) · filed by ORCH-PS-MAIN 2026-11-14 · producer: researcher (Claude Opus), same chat as r1 · copied from the agent hand-back; content unchanged -->

The Adobe evidence for T6-C4 is now complete. Both pages the A1 named exist (both 2026-06-11): one says "three to five illustrations per series", the other "no more than three variations of the same design". The contradiction stands, now with URLs on all four pages.

=== RESEARCH PS-MAIN-T-0006 r2 · CHANGE PACKET against PS-MAIN-A-0005 r1 ===
from: RES (Deep Research chat, task PS-MAIN-T-0006)   to: ORCH-PS-MAIN
project: PS-MAIN   risk: R1
stamp: K@1.0.0 DC-PS@1.0.0 L2@1.0.0 L3@1.0.0 L6@1.0.0 P-RES@1.0.0 · AM-0001, AM-0002, AM-0006, AM-0008
refs: PS-MAIN-A-0005 r1; PS-MAIN-T-0006__A1-audit__r1; DR-0030; RR = projects/PS-MAIN/runs/PS-MAIN-T-0006__vecteezy-raw-read__2026-11-14.md; PS-MAIN-A-0001 r2; PS-MAIN-T-0001__A2-audit__r2

**1. Response to AUDIT PS-MAIN-T-0006 r1 A1**

| FND | Sev. | Response | What changed |
|---|---|---|---|
| FND-1 | Major | FIXED | T6-01 narrowed to photos (submit-photos.html). Illustrations get their own row, T6-40, sourced to submit-illustrations.html ("Select Browse, then choose the illustration to Upload."; "You can also drag and drop your file to the browser window."; 2026-06-11). The upload-guidelines page gets row T6-41 for what it actually says, under its canonical URL. Findings-table URL corrected. |
| FND-2 | Major | FIXED | The A1 is right. The tutorial says "…and upload it in your FTP folder." and "Your FTP submissions will be automatically populated with the info mentioned in the Image spreadsheet." FTP channel restored as T6-38 and T6-39; T6-14 note corrected; answer line 6 and the Dreamstime comparison cell aligned. |
| FND-3 | Major | FIXED: URL and wording added; contradiction kept, not withdrawn | The sentence is on https://helpx.adobe.com/stock/contributor/submit-your-content/submit-illustrations/submit-illustrations.html (2026-06-11), in a Tip under "Illustration submission process": "Submit a maximum of 3 to 5 variations per subject, angle, or concept to avoid similar content flags." Read three times on 2026-11-14, via summary. The A1 checked other pages; both now added to T6-C4. For DR-0028: the "3 to 5" source exists, and T6-C4 lists all four pages. |
| FND-4 | Minor | FIXED | T6-21 marked derived and quotes the page's wording. |
| FND-5 | Minor | FIXED | RR (DR-0030) is now the source for the Editorial sentence (verbatim) and the four Vecteezy dates (`<time>` values). T6-C1 and T6-C2 resolved. RR's headings match the producer's copy (same 8 labels). Two body details added: T6-36 (content-type guidelines also apply; in the producer's copy but missed in r1) and T6-37 ("AI-altered", from RR's paraphrase only). VZ-3 URL now uses its redirect target. |
| FND-6 | Note | FIXED | T6-07 now says "JPEG and raw images". New row T6-42 covers the raw-to-JPEG conversion. New entry T6-C8 records the A1's reading. |
| FND-7 | Note | ACKNOWLEDGED | No change. The A1's "could not verify" items stay labelled as the producer's own observations: iStock metadata, the Adobe how-to 302, the forum opinion, the Getty failures and the legacy AU page. |

**2. Revised sections.** Anything not listed here is unchanged from r1.

**Question / decision informed:** unchanged from r1.

**Answer:** confidence line and lines 1, 2, 3, 5, 6 and 7 replaced; line 4 unchanged from r1.
- confidence: high, except medium for T6-37 (paraphrase only) and T6-21 (derived).
1. All six cross-check findings FIXED. A raw browser read of the original pages (RR, DR-0030) confirms the Vecteezy Editorial sentence and all four Vecteezy dates, resolving T6-C1 and T6-C2.
2. Vecteezy: "AI-generated files are not eligible for our Editorial collection." It sits under "Appropriately released:" on the AI page, updated 2026-06-19 (T6-25). The summarising tool serves an older copy of that page.
3. Comparing the Vecteezy AI page against RR adds four rules missing from r2's facts list: technical quality (T6-26), near-duplicates (T6-27), content-type guidelines also apply (T6-36), and the checkbox also covers AI-altered content (T6-37, paraphrase only).
5. Adobe: Browse or drag-and-drop upload documented for photos (T6-01) and illustrations (T6-40). SFTP for "qualified accounts" only; criteria not published. Bridge route takes JPEG, and raw files converted to JPEG, at 4–65 MP and up to 30 MB. No review time published. Withdrawn: FTP, the 30 MB browser limit and "2–5 business days".
6. Dreamstime: all six statements (FR-040..045) re-confirmed on the canonical pages, including that the Image CSV goes into the FTP folder (T6-38). "Upload via the website" is derived (T6-21). Pages undated. iStock shows no visible date.
7. T6-C4 now fully sourced. Two Adobe pages say three at most (the AI FAQ and the vector/illustration best-practice page). Two say 3 to 5 (the illustration submission page and the illustration editing page).

**Method (replaced):**
- Pages read through the summarising fetch tool (`read via summary`, AM-0002), except where a row's Read column says RR.
- RR is a raw browser read of the four Vecteezy articles by a data-collection agent, taken 2026-11-14, approx. 16:39–16:42 +02:00, not signed in.
- RR quotes only the Editorial sentence verbatim. It paraphrases the rest of the body and records the dates from each page's `<time>` element and hover title (the visible text is relative).
- All other pages accessed 2026-11-14.

**Findings table:** rows FND-A2-001, 002, 003, 005 and 006 replaced; FND-A2-007 unchanged from r1.

| FND | Sev. | Answer | Evidence | Source URL(s) | Published/updated | Accessed | Read | Conf. |
|---|---|---|---|---|---|---|---|---|
| FND-A2-001 | Critical | FIXED | G7 "not stated" withdrawn for Vecteezy; comparison row now Not allowed. RR shows the sentence verbatim under "Appropriately released:", as the A2 quoted it. The producer's and the A1's copies lacked it because the tool serves an older copy (T6-C1, resolved). The Editorial FAQ and the Editorial-vs-Commercial post say nothing on AI (unchanged). | https://eezycontributors.zendesk.com/hc/en-us/articles/12280307827476-AI-Generated-Guidelines ; RR | 2026-06-19 (`<time>` 2026-06-19T15:42:29Z; visible "4 months ago Updated") | 2026-11-14 | RR (verbatim) | high |
| FND-A2-002 | Major | FIXED | RR shows `<time>` values matching the A2's four dates (T6-C2, resolved). See the date table. | VZ-1; https://eezycontributors.zendesk.com/hc/en-us/articles/360037454312-Content-Guidelines-Photo (redirect target of …/360037454312); https://eezycontributors.zendesk.com/hc/en-us/articles/360024753291-PPD-Free-vs-PPD-Pro ; https://eezycontributors.zendesk.com/hc/en-us/articles/360025313292-Titles-Keywords-Descriptions ; RR | 2026-06-19 / 2023-06-13 / 2026-05-12 / 2021-07-13 | 2026-11-14 | RR (dates); summary (content) | high |
| FND-A2-003 | Major | FIXED | AD-12 replaced by T6-01..T6-11 and T6-40..T6-42. The AU chromeless page is superseded (T6-C7). | https://helpx.adobe.com/stock/contributor/submit-your-content/submit-photos/submit-photos.html ; …/submit-illustrations/submit-illustrations.html ; …/submit-vectors/submit-vectors-to-adobe-stock.html ; …/submit-videos/submit-videos.html ; https://helpx.adobe.com/stock/contributor/content-policies-guidelines/content-policies/content-upload-guidelines.html (all 2026-06-11); https://helpx.adobe.com/bridge/using/publish-images-adobe-stock-contributor.html ; https://helpx.adobe.com/stock/contributor/content-moderation/content-moderation.html (2026-08-18) | as stated | 2026-11-14 | summary | high |
| FND-A2-005 | Major | FIXED | Content unchanged from r1 (FR-094 split into T6-28 and T6-29; A1 confirmed). Date now from RR. | https://eezycontributors.zendesk.com/hc/en-us/articles/360025313292-Titles-Keywords-Descriptions ; RR | 2021-07-13 (`<time>` 2021-07-13T16:58:12Z) | 2026-11-14 | summary (content); RR (date) | high |
| FND-A2-006 | Minor | FIXED | Canonical pages reachable; every statement in FR-040..045 re-confirmed, including the Image CSV going into the FTP folder (T6-38, T6-39). Rows T6-12..T6-24 and T6-38..T6-39. "Website" is derived (T6-21). | https://www.dreamstime.com/upload-csv-tutorial ; https://www.dreamstime.com/ftp_instructions ; https://www.dreamstime.com/upload | not shown | 2026-11-14 | summary | high |

**Opinion lines:** unchanged from r1.

**Replacement text for A-0001 r2** (items replaced; the rest unchanged from r1)
- **G7:** Editorial use of AI is not stated by 123RF (RF-1, RF-4a) or Dreamstime (DT-1, DT-2a). Magnific unchanged (DR-0018). Vecteezy removed from G7 because it has an explicit exclusion (T6-25).
- **Comparison row "Editorial for AI", Vecteezy cell:** Not allowed (T6-25; AI page updated 2026-06-19).
- **Comparison row "AI labelling", Vecteezy cell:** checkbox plus program dropdown, also required for AI-altered content (FR-083, T6-37); the 2023 blog says to use a phrase (VZ-2, C10).
- **Comparison row "Upload methods", Adobe cell:** browser in the Contributor Portal via Browse or drag-and-drop (photos T6-01, illustrations T6-40); SFTP for "qualified accounts" (vectors and video named; T6-02..T6-06); Bridge Publish panel for JPEG and raw images, raw converted to JPEG (T6-07, T6-42).
- **Comparison row "Upload methods", Dreamstime cell:** web (derived, T6-21), mobile app (T6-22), FTP (T6-16..T6-20); Image CSV into the FTP folder (T6-38), MR CSV into the "modelrelease" subfolder (T6-15).
- **Comparison row "Evidence freshness", Vecteezy cell:** AI page 2026-06-19; photo spec 2023-06-13; PPD 2026-05-12; titles/keywords 2021-07-13 (RR, DR-0030).

**Contradictions** (T6-C3, T6-C5 and T6-C7 unchanged from r1)
- **T6-C1, Vecteezy AI page read conflict: RESOLVED by RR.** The original page carries "AI-generated files are not eligible for our Editorial collection." under "Appropriately released:", with `<time>` 2026-06-19T15:42:29Z, exactly as the A2 reported. The copy the tool serves (also seen by the A1) differs: 14 comments vs RR's "45 comments"; no vote widget vs RR's "188 out of 204 found this helpful"; no Editorial sentence; no "AI-altered". Interpretation: the tool serves a cached copy from before the update.
- **T6-C2, Vecteezy dates: RESOLVED by RR.** RR's `<time>` values are 2026-06-19 (VZ-1), 2023-06-13 (VZ-3), 2026-05-12 (VZ-5) and 2021-07-13 (VZ-7), matching the A2. Visible text is relative ("4 months ago Updated", "3 years ago Updated", "6 months ago Updated", "5 years ago Updated"); the absolute date appears only in the `<time>` element and hover title, which the tool drops.
- **T6-C4, Adobe similar-content cap (replaced).** All four pages show "Last updated on Jun 11, 2026"; read via summary 2026-11-14.
  - (a) Gen-AI FAQ, https://helpx.adobe.com/stock/contributor/submit-your-content/submit-generative-ai-content/adobe-stock-generative-ai-faq.html: "Submit a maximum of three iterations of similar assets that could be considered spamming." Excess "may result in account blocking or termination". This is FR-012 in F-0008.
  - (b) https://helpx.adobe.com/stock/contributor/submit-your-content/submit-distinct-content/distinct-vector-and-illustration-submission-best-practices.html: "…no more than three variations of the same design."
  - (c) https://helpx.adobe.com/stock/contributor/submit-your-content/submit-illustrations/submit-illustrations.html (Tip, "Illustration submission process"): "Submit a maximum of 3 to 5 variations per subject, angle, or concept to avoid similar content flags."
  - (d) https://helpx.adobe.com/stock/contributor/submit-your-content/submit-illustrations/illustration-editing-best-practices.html: "Select your strongest three to five illustrations per series…"
  - Not resolved. F-0008 is out of scope.
- **T6-C6, Adobe quotas (replaced; only the canonical URL changed).** The AU-locale page https://helpx.adobe.com/au/stock/contributor/help/uploading-content.html (undated) says "you can upload as many files as you want and there are no data limits". The canonical moderation page (2026-08-18) says "Upload limits help manage this volume", and FR-025 (2025-05-20) agrees. The canonical upload guidelines, https://helpx.adobe.com/stock/contributor/content-policies-guidelines/content-policies/content-upload-guidelines.html (2026-06-11), no longer make the "as many as you want" claim.
- **T6-C8, Adobe Bridge page (new).** The page says "Adobe Bridge allows you to easily upload your JPEG and raw images to Adobe Stock using the Publish panel." and also "Photos must be uploaded in JPEG format." It adds that Bridge converts Camera Raw-supported raw files to JPEG before upload. The A1 reads this as an internal inconsistency. Interpretation: the conversion step may reconcile the two. Reported, not resolved.

**Gaps** (two entries replaced; the rest unchanged from r1)
- **Vecteezy AI page (replaced):** RR lists the same 8 labels as the producer's copy. RR paraphrases the body, so only T6-25 is verbatim from the original page. T6-37 ("AI-altered") needs an exact quote. Wording for T6-26, T6-27 and T6-36 comes from the served copy; RR's paraphrase agrees.
- **Dreamstime (replaced):** none of the three canonical pages shows a date. /upload names no browser route; nearest wording is "You`ll enjoy easy upload and fast review." and a "Start uploading" button (T6-21, derived). /upload links "Mass upload tools" and does not mention FTP; FTP and the CSV route are on ftp_instructions and upload-csv-tutorial. "if you are exclusive and upload bonuses" is ambiguous.

**Implications** (items 1 and 6 replaced; the rest unchanged from r1)
1. **Vecteezy Editorial (S).** Two independent reads of the original page now show the exclusion: the A2's and RR. Options: treat AI files as excluded from Vecteezy Editorial now, or wait for a further cross-check. Whether the A2 quote plus RR count as T6-25's cross-check (P-RES§5, AM-0006, DR-0013) is the orchestrator's call.
6. **Tooling (I).** Strong evidence that the summarising fetch tool serves stale copies of Zendesk pages and drops `<time>` markup (T6-C1, T6-C2). Two reads in this task (producer's and the A1's) missed a Critical rule. For Zendesk-hosted facts, a raw read (as in DR-0030) or the cross-check is needed for content currency and dates.

**Facts for register** (replacement and new rows, in full). Unchanged from r1: T6-02..T6-06, T6-08..T6-13, T6-15..T6-20, T6-22..T6-24; for those, Accessed 2026-11-14 and Read summary.

| Row | Key (target F-ID) | Statement | Scope | Source URL | Published/updated | Accessed | Read | TTL | Replaces |
|---|---|---|---|---|---|---|---|---|---|
| T6-01 | PS-AGENCY-UPLOAD-adobestock (F-0011) | Photos are uploaded in the Contributor Portal via Browse or drag-and-drop into the browser window | adobestock | https://helpx.adobe.com/stock/contributor/submit-your-content/submit-photos/submit-photos.html | 2026-06-11 | 2026-11-14 | summary | 180 d | FR-023 (browser part, photos) |
| T6-40 | same | Illustrations are uploaded in the Contributor Portal via Browse or drag-and-drop into the browser window | adobestock | https://helpx.adobe.com/stock/contributor/submit-your-content/submit-illustrations/submit-illustrations.html | 2026-06-11 | 2026-11-14 | summary | 180 d | FR-023 (browser part, illustrations) |
| T6-41 | same | Contributors upload content directly through the Contributor Portal | adobestock | https://helpx.adobe.com/stock/contributor/content-policies-guidelines/content-policies/content-upload-guidelines.html (canonical; checked via https://helpx.adobe.com/stock/contributor/help/uploading-content.html) | 2026-06-11 | 2026-11-14 | summary | 180 d | FR-023 (general) |
| T6-07 | same | JPEG and raw images can be published from Adobe Bridge via the Publish panel; titles, categories and keywords are then added and submitted in the Contributor Portal (T6-C8) | adobestock | https://helpx.adobe.com/bridge/using/publish-images-adobe-stock-contributor.html (page's canonical: https://helpx.adobe.com/bridge/desktop/share-and-export/publish-images-to-adobe-stock.html) | 2026-08-18 | 2026-11-14 | summary | 180 d | FR-023 (Creative Cloud part) |
| T6-42 | PS-AGENCY-SPEC-adobestock (F-0009) | Bridge route: photos must be uploaded as JPEG; Bridge converts selected raw images to JPEG with Adobe Camera Raw, only for formats Camera Raw supports (T6-C8) | adobestock | T6-07 URL | 2026-08-18 | 2026-11-14 | summary | 180 d | new (FND-6) |
| T6-14 | PS-AGENCY-UPLOAD-dreamstime (F-0016) | Upload images first, let them be processed (appear in Unfinished), then upload the CSV | dreamstime | https://www.dreamstime.com/upload-csv-tutorial | not shown | 2026-11-14 | summary | 180 d | FR-041 (order part); FTP channel restored as T6-38 |
| T6-38 | same | The Image CSV is uploaded into the contributor's FTP folder | dreamstime | T6-14 URL | not shown | 2026-11-14 | summary | 180 d | FR-041 (channel part; FND-2) |
| T6-39 | same | The CSV auto-fills image and model-release data for FTP-uploaded files | dreamstime | T6-14 URL | not shown | 2026-11-14 | summary | 180 d | new (FND-2) |
| T6-21 | same | Upload via the website. **Derived:** /upload is the site's "Upload Section", heading "Upload your stock photos, videos, illustrations & vectors", line "You`ll enjoy easy upload and fast review.", and a "Start uploading" button; it names no browser route | dreamstime | https://www.dreamstime.com/upload | not shown | 2026-11-14 | summary | 180 d | FR-043 (website part) |
| T6-25 | PS-AGENCY-AI-vecteezy (F-0028) | AI-generated files are not eligible for the Editorial collection | vecteezy | https://eezycontributors.zendesk.com/hc/en-us/articles/12280307827476-AI-Generated-Guidelines ; RR | 2026-06-19 (`<time>` 2026-06-19T15:42:29Z) | 2026-11-14 | RR (verbatim); A2 quote agrees | 90 d | new (FND-A2-001) |
| T6-26 | same | AI files must be technically flawless, with no distortion, pixelation or warping | vecteezy | T6-25 URL ; RR | 2026-06-19 (RR) | 2026-11-14 | summary; RR paraphrase agrees | 90 d | new (AC3) |
| T6-27 | same | Near-duplicates are not accepted; each file must differ noticeably in composition, elements or style | vecteezy | T6-25 URL ; RR | 2026-06-19 (RR) | 2026-11-14 | summary; RR paraphrase agrees | 90 d | new (AC3; was VZ-1c) |
| T6-36 | same | AI-generated content must also meet the guidelines for its specific content type | vecteezy | T6-25 URL ; RR | 2026-06-19 (RR) | 2026-11-14 | summary (verbatim requested: "In addition to the specific content type's guidelines, AI-generated content must also meet the following requirements:"); RR paraphrase agrees | 90 d | new (missed in r1) |
| T6-37 | same | The "AI-generated" checkbox applies to AI-altered as well as AI-generated content | vecteezy | T6-25 URL ; RR | 2026-06-19 (RR) | 2026-11-14 | RR paraphrase only; exact wording not captured; absent from the served copy | 90 d | new; widens FR-083 |
| T6-28 | PS-AGENCY-META-vecteezy (F-0030) | Titles under 100 characters | vecteezy | https://eezycontributors.zendesk.com/hc/en-us/articles/360025313292-Titles-Keywords-Descriptions ; RR | 2021-07-13 (`<time>` 2021-07-13T16:58:12Z) | 2026-11-14 | summary (content); RR (date) | 180 d | FR-094 |
| T6-29 | same | Titles: punctuation discouraged, not banned. "Refrain from punctuation (. , ! ? ;)"; periods, commas, dashes, spaces and apostrophes allowed if not overused (T6-C3) | vecteezy | T6-28 URL ; RR | 2021-07-13 (RR) | 2026-11-14 | summary (content); RR (date) | 90 d | FR-094 |
| T6-30 | same | Use 20–30 keywords | vecteezy | T6-28 URL ; RR | 2021-07-13 (RR) | 2026-11-14 | summary (content); RR (date) | 180 d | FR-095 |
| T6-31 | same | Most relevant keywords first; the first 5 are the most important | vecteezy | T6-28 URL ; RR | 2021-07-13 (RR) | 2026-11-14 | summary (content); RR (date) | 180 d | FR-095 |
| T6-32 | same | Keywords separated by commas | vecteezy | T6-28 URL ; RR | 2021-07-13 (RR) | 2026-11-14 | summary (content); RR (date) | 180 d | FR-095 |
| T6-33 | same | Keywords should be in English; the system treats all keywords as English | vecteezy | T6-28 URL ; RR | 2021-07-13 (RR) | 2026-11-14 | summary (content); RR (date) | 90 d | FR-096 |
| T6-34 | same | Brand names may not be used as keywords; use generic terms | vecteezy | T6-28 URL ; RR | 2021-07-13 (RR) | 2026-11-14 | summary (content); RR (date) | 90 d | FR-097 |
| T6-35 | same | Ethnicity keywords only when supported by a model release | vecteezy | T6-28 URL ; RR | 2021-07-13 (RR) | 2026-11-14 | summary (content); RR (date) | 90 d | new (was in VZ-7) |

**Carry-forward map** (replaced in full)

| Key | Carried forward unchanged | Replaced or added |
|---|---|---|
| F-0009 | FR-014, FR-015 | FR-016 → T6-10, T6-11; new T6-42 |
| F-0011 | FR-025 (corroborated by T6-09) | FR-023 → T6-01, T6-40, T6-41, T6-02..T6-07 (FTP and the 30 MB browser limit withdrawn); FR-024 → T6-08 |
| F-0015 | FR-039 | FR-040 → T6-12, T6-13 |
| F-0016 | none | FR-041 → T6-14, T6-15, T6-38, T6-39; FR-042 → T6-16..T6-20; FR-043 → T6-21, T6-22 |
| F-0017 | FR-046 | FR-044 → T6-23; FR-045 → T6-24 |
| F-0028 | FR-082, FR-083, FR-085..FR-090 (date from RR, below); FR-084 | new T6-25..T6-27, T6-36, T6-37 |
| F-0030 | none | FR-094 → T6-28, T6-29; FR-095 → T6-30..T6-32; FR-096 → T6-33; FR-097 → T6-34; new T6-35 |

**Date-only corrections** (replaced in full; statements unchanged)

| FR rows | Key | Source | Published/updated | Read |
|---|---|---|---|---|
| FR-082, 083, 085–090 | F-0028 | https://eezycontributors.zendesk.com/hc/en-us/articles/12280307827476-AI-Generated-Guidelines | 2026-06-19 (`<time>` 2026-06-19T15:42:29Z) | RR |
| FR-091, 092 | F-0029 | https://eezycontributors.zendesk.com/hc/en-us/articles/360037454312-Content-Guidelines-Photo (redirect target of the cited …/360037454312) | 2023-06-13 (`<time>` 2023-06-13T13:29:04Z) | RR |
| FR-100, 101 | F-0031 | same | 2023-06-13 | RR |
| FR-102 | F-0032 | https://eezycontributors.zendesk.com/hc/en-us/articles/360024753291-PPD-Free-vs-PPD-Pro | 2026-05-12 (`<time>` 2026-05-12T14:15:40Z) | RR |
| FR-106 | F-0034 | https://www.istockphoto.com/legal/ai-free-imagery-policy | not visible on page (metadata modified_time 2026-09-14, not displayed) | summary (unchanged) |

**Open questions** (one item replaced; the rest unchanged from r1)
- The exact wording of the "AI-altered" scope (T6-37); RR paraphrased it. Replaces "full current text of the Vecteezy AI page".

**Sources consulted:** the r1 list stands, with these official pages added: Adobe illustration editing best practices (https://helpx.adobe.com/stock/contributor/submit-your-content/submit-illustrations/illustration-editing-best-practices.html) and Adobe distinct vector and illustration submission best practices (https://helpx.adobe.com/stock/contributor/submit-your-content/submit-distinct-content/distinct-vector-and-illustration-submission-best-practices.html). Both used in T6-C4.

criteria:
1 ✓ All six findings FIXED with URLs and dates. The Vecteezy Editorial sentence and dates now come from the original page (RR), not relayed from the A2.
2 ✓ Every affected key has corrected rows, one fact per row: T6-01 narrowed with T6-40 and T6-41 added; T6-14 corrected with T6-38 and T6-39 added; T6-21 marked derived; Vecteezy rows sourced to RR plus the page URL; canonical URLs for the Adobe upload guidelines and the VZ-3 redirect target; every row has a date or "not shown", and an access date.
3 ✓ Vecteezy AI page headings compared with RR (same 8 labels). T6-36 (missed in r1) and T6-37 added. T6-37's wording still to be quoted.
4 ✓ T6-C1 and T6-C2 resolved, T6-C4 fully sourced, T6-C6 re-sourced, T6-C8 added, gaps updated.
5 ✓ This block present. No QBATCH: no open question needs an orchestrator answer.
self-check: P-RES§3 ✓ · L6 ✓ · scope ✓ — official pages only; RR cited as another agent's raw read, labelled per row; T6-C8 interpretation labelled; T6-C4 left unresolved; rows follow L6§5.1 fields; Magnific excluded; no agency recommended; F-0008 not changed.

=== END RESEARCH ===

QBATCH: none.
