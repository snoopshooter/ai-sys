<!-- PS-MAIN-A-0018 r1 · task PS-MAIN-T-0021 · producer: RES (Claude, Deep Research subagent) · status: SUBMITTED (awaiting A1; facts VERIFIED only after the cross-provider check, AM-0014) -->

=== RESEARCH PS-MAIN-T-0021 r1 ===
from: RES (Claude researcher, PS-MAIN-T-0021)   to: ORCH-PS-MAIN
project: PS-MAIN   risk: R1
stamp: K@1.0.0 DC-PS@1.0.0 L2@1.0.0 L3@1.0.0 L6@1.1.0 P-RES@1.1.0 + AM-0015, AM-0016
refs: BRIEF PS-MAIN-T-0021 · DR-0088 · F-0010, F-0011, F-0015, F-0016, F-0019, F-0021 · PS-MAIN-A-0001 r2 · PS-MAIN-A-0005 r2
access date: 2026-11-21 (all pages)

**question:** For Dreamstime, 123RF and Adobe Stock (contributors): (1) upload quotas, review-queue limits and new-contributor limits, or a clear statement that none is published; (2) metadata limits (title/description length, keyword min/max, required fields, language); (3) how a contributor deletes an upload before submission and withdraws/deletes a file after submission or acceptance.

**decision informed:** Whether manifests M-0003 (Dreamstime) and M-0004 (123RF) can become approvable under DR-0088 / DC-PS§3.3, how M-0002 (Adobe) handles quota stops, and which submit steps are reversible.

**scope:** Contributor-side rules of the three agencies; public pages only; no sign-in, no form submitted. Time window: current pages as served on 2026-11-21.

**method and read mode:** Every page was read through the WebFetch tool, which returns a model summary with short extracts. **All rows are therefore `read via summary`** (P-RES§3.2). A raw read was attempted with curl for helpx.adobe.com and refused by the session's egress proxy (HTTP 403); no browser tool was used because the only one available acts in the Principal's signed-in Chrome, which the brief excludes. Consequence: no row in this packet can be marked VERIFIED until the A1 or the Codex cross-check reads the original page. Quotes are under 15 words and reproduce the tool's extracts. Page dates are as the page displays them; `n/s` = not shown. Forum posts by non-staff are listed as context only and never as the basis of a fact.

## answer · confidence: medium (all reads via summary)

1. **Adobe Stock — quota exists, numbers not published.** Adobe staff (2025-05-20) announced a weekly submission limit and a cap on content pending moderation; reaching either causes a temporary pause. No figure, reset rule or new-contributor rule is published on helpx or by staff; community experts say limits are per-contributor and dynamic.
2. **Dreamstime — quota exists, structure published, absolute number not published.** The contributor FAQ states a weekly limit that resets every Sunday, scaled by approval rate (80%+ full; 50–80% half; 30–50% third; 10–30% quarter; 0–10% sixth). New contributors get the full tier for their first 50 submissions; exclusives +50%. No pending-queue cap. The base number is not stated (a 2010 admin post gave daily numbers — stale).
3. **123RF — "no limit" published.** The contributor FAQ says there is no limit to the number of images submitted. New contributors must pass an initial review of about 10 images after ID upload.
4. **Metadata:** Adobe CSV: title ≤ 70 chars, ≤ 50 keywords (help page says up to 49); title, keywords and category required; one language matching the account. Dreamstime: English only; AI category + AI statement in title or description; **no numeric limits found** on the pages that could be read. 123RF: description and keywords required for review; minimum 7 keywords; English; no maximum found.
5. **Withdrawal:** Adobe — delete freely in Uploaded Files (before submission); no edit/withdraw during review; after approval delete from My Portfolio, but the agreement caps removals at 100 items or 10% per 90 days without 90 days' notice; prior licences survive. Dreamstime — pending files can be edited/deleted until assigned to a reviewer; approved files can be "disabled", 70% of recent approvals must stay online 6 months; disabled files kept offline 12 months. 123RF — delete via Upload History / Manage Content (2022 blog; a 2026 reader says the path changed); removal terms in the agreement could not be read (URL redirects to homepage).

## findings

Columns: ID | claim | operative quote (< 15 words) | URL | page date | accessed | read mode | confidence

### Adobe Stock (AD)

| ID | Claim | Quote | URL | Page date | Accessed | Read | Conf. |
|---|---|---|---|---|---|---|---|
| AD-Q1 | Adobe (account badged "Adobe Employee") announced updated submission limits for contributors | "We're introducing updated submission limits for Adobe Stock Contributors" | https://community.adobe.com/announcements-37/new-submission-limits-for-adobe-stock-contributors-315961 | 2025-05-20 | 2026-11-21 | summary | high |
| AD-Q2 | Two limits: weekly submission limit and maximum content pending moderation; hitting one pauses submission | "your weekly submission limit or the maximum amount of allowed content pending moderation" | same | 2025-05-20 | 2026-11-21 | summary | high |
| AD-Q3 | The announcement gives no numbers, no reset rule, no pause length, no new-contributor rule; no staff reply adds numbers on the visible page | (negative finding; page shows "Show more replies", so hidden replies not checked) | same | 2025-05-20 | 2026-11-21 | summary | medium |
| AD-Q4 | Official help page mentions upload limits only generically | "Upload limits help manage this volume" | https://helpx.adobe.com/stock/contributor/help/the-review-process.html | 2026-08-18 | 2026-11-21 | summary | high |
| AD-Q5 | No limits or quotas stated on the upload-guidelines and submission-requirements pages | (negative finding) | https://helpx.adobe.com/stock/contributor/content-policies-guidelines/content-policies/content-upload-guidelines.html ; https://helpx.adobe.com/stock/contributor/content-policies-guidelines/content-policies/content-submission-requirements.html | 2026-06-11 ; 2026-06-12 | 2026-11-21 | summary | medium |
| AD-Q6 (context, not a fact) | Community Experts (not Adobe staff): limits are per-contributor, dynamic, reset when pending files are reviewed or the weekly period resets; "reset in 8 days" | "not a fixed number for all contributors" | https://community.adobe.com/questions-38/how-do-dynamic-submission-limits-work-for-new-accounts-1654290 ; https://community.adobe.com/questions-38/weekly-submission-limit-hit-at-500-files-previously-1-000-week-in-review-queue-is-empty-1650916 | 2026-11-04 ; 2026-10-12 | 2026-11-21 | summary | low |
| AD-Q7 (context) | Contributor reports: weekly limit changed from 1000 to 500 (Oct 2026); some new accounts report limits after 1–4 files | "set to 500 (it was 1000 previously)" | 1650916 thread (above) | 2026-10-22 | 2026-11-21 | summary | low |
| AD-M1 | CSV: Title max 70 characters | "70 characters maximum." | https://helpx.adobe.com/stock/contributor/manage-your-portfolio/csv-requirements-content.html | 2026-06-11 | 2026-11-21 | summary | high |
| AD-M2 | CSV: Keywords max 50, comma-separated, ordered by importance | "50 keywords maximum." | same | 2026-06-11 | 2026-11-21 | summary | high |
| AD-M3 | CSV: Filename required, max 30 chars incl. extension; Category optional (number); Releases optional, max 30 chars | "30 characters maximum," | same | 2026-06-11 | 2026-11-21 | summary | medium |
| AD-M4 | CSV: UTF-8, max 5,000 rows, max 1 MB; no AI column | "5,000 rows per file" | same | 2026-06-11 | 2026-11-21 | summary | high |
| AD-M5 | Help page: up to 49 keywords; first 10 most important; title ideally under 70 chars (guideline) | "up to 49 per content submission" | https://helpx.adobe.com/stock/contributor/help/titles-and-keyword.html | 2026-08-18 | 2026-11-21 | summary | high |
| AD-M6 | Titles and keywords in one language, matching the account language | "Titles and keywords must match the language set in your Contributor Account." | same | 2026-08-18 | 2026-11-21 | summary | high |
| AD-M7 | Required at upload: title, keywords, category | "When uploading your content, you have to add:" | content-upload-guidelines (AD-Q5 URL) ; https://helpx.adobe.com/stock/contributor/content-policies-guidelines/metadata/keywords-metadata-submitting-vectors.html | 2026-06-11 | 2026-11-21 | summary | high |
| AD-M8 | No minimum keyword count found on the pages read; no description field documented; AI disclosure is covered by F-0008 (not re-read here) | (negative finding) | AD-M5, AD-M7 URLs | 2026-06-11 / 2026-08-18 | 2026-11-21 | summary | medium |
| AD-W1 | Before submission: delete from Uploaded Files (trash icon); deletion is permanent; file must be re-uploaded | "Select the Delete 🗑 icon to permanently remove the content." | https://helpx.adobe.com/stock/contributor/manage-your-portfolio/delete-content-uploaded-files-area.html | 2026-06-11 | 2026-11-21 | summary | high |
| AD-W2 | Uploaded-Files deletion applies only before submission; afterwards use My Portfolio | "Content can be deleted from uploaded files only before submission." | same | 2026-06-11 | 2026-11-21 | summary | high |
| AD-W3 | During moderation no changes are possible; no withdraw-from-review path is documented on the pages read | "but not during moderation." | https://helpx.adobe.com/stock/contributor/manage-your-portfolio/edit-content.html | 2026-06-11 | 2026-11-21 | summary | high (rule) / medium (negative) |
| AD-W4 | After approval: delete from My Portfolio with confirmation; changes shown immediately in the portal | "Changes are reflected immediately in the My Portfolio section" | same | 2026-06-11 | 2026-11-21 | summary | high |
| AD-W5 | Agreement: contributor may remove Work at any time if not more than 100 items or 10% (whichever greater) per 90 days; otherwise 90 days' written notice | "you do not remove more than 100 items of Work or 10% of the Work" | https://wwwimages2.adobe.com/content/dam/cc/en/legal/servicetou/Adobe-Stock-Contributor-Agreement-en_US-20240618.pdf (current target of https://www.adobe.com/go/contributorterms, 302) | effective 2024-06-18 | 2026-11-21 | summary | high |
| AD-W6 | Licences granted before removal survive; Adobe aims to remove withdrawn Work from affiliate sites within 60 days | "within 60 days after removal of the Work from the Website" | same (§8.1, §8.2) | 2024-06-18 | 2026-11-21 | summary | high |

### Dreamstime (DT)

| ID | Claim | Quote | URL | Page date | Accessed | Read | Conf. |
|---|---|---|---|---|---|---|---|
| DT-Q1 | Weekly submission limit; resets every Sunday | "the limit resets every Sunday" | https://www.dreamstime.com/faqs-detail-2 | n/s | 2026-11-21 | summary | high |
| DT-Q2 | Tiers by approval percentage: >80% full; 50–80% 1/2; 30–50% 1/3; 10–30% 1/4; 0–10% 1/6 | "Users with an approval percentage of between 50-80% can upload half (1/2)" | same | n/s | 2026-11-21 | summary | high (top, 50–80, 0–10 quoted) / medium (30–50, 10–30 from summary only) |
| DT-Q3 | New contributors: full tier for the first 50 submissions | "This applies for the first 50 submissions if you're a new photographer." | same | n/s | 2026-11-21 | summary | high |
| DT-Q4 | Exclusives +50%; >500 online and >85% approval may apply for a higher limit | "All exclusive contributors enjoy 50% extra submissions" | same | n/s | 2026-11-21 | summary | high |
| DT-Q5 | The base (maximum) weekly number is not stated on the FAQ; no cap on files waiting for review; no AI-specific limit | "Feel free to submit more images while the first submissions wait" | same | n/s | 2026-11-21 | summary | medium |
| DT-Q6 (stale context) | 2010 admin post gave **daily** limits 20/10/6/5/3 per tier, "subject to potential further adjustments" | "Subject to potential further adjustments" | https://www.dreamstime.com/boards/forum-1/thread-21188 | 2010-03-12 | 2026-11-21 | summary | low (stale) |
| DT-Q7 | Files reviewed in chronological order; ETR approximate | "they will be reviewed in a chronological order." | faqs-detail-2 | n/s | 2026-11-21 | summary | high |
| DT-M1 | Media info filled in English only | "in English only" | faqs-detail-2 | n/s | 2026-11-21 | summary | high |
| DT-M2 | AI content: category Illustrations & Clipart/Generative AI mandatory; title or description must state AI generation (re-confirms F-0013) | "must clearly state that the image is generated using AI." | faqs-detail-2 | n/s | 2026-11-21 | summary | high |
| DT-M3 | All keywords must apply to the image (no spam) | "Spam is not allowed so make sure all keywords apply to your image." | faqs-detail-2 | n/s | 2026-11-21 | summary | high |
| DT-M4 | No numeric limit (title length, description length, keyword min/max, categories count) found on: faqs-detail-2, faqs-detail-1, staff blog 53391, staff blog 54361; the pages most likely to carry them could not be read (see gaps) | (negative finding) | https://www.dreamstime.com/faqs-detail-1 ; https://www.dreamstime.com/blog/tip-week-how-to-make-your-descriptions-work-you-53391 ; https://www.dreamstime.com/blog/how-to-sell-stock-photography-dreamstime-54361 | n/s ; 2020-02-12 ; 2020-07-30 | 2026-11-21 | summary | low |
| DT-M5 (guidance) | Staff blog: aim for 40–100 words in the description (advice, not a limit) | "Aim to have between 40 and 100 words in your description." | blog 53391 (Ioana Grecu, Dreamstime content manager) | 2020-02-12 | 2026-11-21 | summary | medium |
| DT-W1 | Pending (submitted) files can be edited or deleted until assigned to a reviewer | "You can edit or delete your pending images, as long as they are not being reviewed by admin." | faqs-detail-2 | n/s | 2026-11-21 | summary | high |
| DT-W2 | Once assigned to review, edit buttons disappear | "Once they are allocated to admin for review, the edit buttons will not be available." | same | n/s | 2026-11-21 | summary | high |
| DT-W3 | FTP files under 3 MP, non-JPG or non-RGB are auto-deleted from Unfinished without notice; deleting Unfinished files manually is not described on the pages read | "automatically deleted without a notification." | same | n/s | 2026-11-21 | summary | high (auto-delete) / low (manual) |
| DT-W4 | Approved files older than six months can be disabled at any time | "You can disable all files approved more than six months ago at any time." | https://www.dreamstime.com/faq207-i-am-a-contributor-how-do-i-close-my-account | n/s | 2026-11-21 | summary | high |
| DT-W5 | Of recent files, 30% may be disabled; 70% stay online six months from approval | "70% must be kept online for six months from their approval date." | same | n/s | 2026-11-21 | summary | high |
| DT-W6 | Disabled files: visible only to the contributor; kept offline 12 months, then deleted automatically | "The files will remain in our offline database for 12 months" | same | n/s | 2026-11-21 | summary | high |
| DT-W7 | Accounts with licence/download activity cannot be deleted, only blocked from public access; closure only after contract requirements expire | "Accounts with activity (license/download) cannot be deleted" | same | n/s | 2026-11-21 | summary | high |
| DT-W8 | Admin (2016): files can only be disabled one by one | "They can only be disabled one by one." | https://www.dreamstime.com/boards/forum-1/thread-44743 | 2016-04-26 | 2026-11-21 | summary | low (stale) |
| DT-W9 | Full deletion from the database (vs disable) requires contacting support (FAQ "How do I replace an image?") | "contact support to delete it from the database." | faqs-detail-2 | n/s | 2026-11-21 | summary | medium |

### 123RF (RF)

| ID | Claim | Quote | URL | Page date | Accessed | Read | Conf. |
|---|---|---|---|---|---|---|---|
| RF-Q1 | No limit on the number of images submitted | "There's no limit to the amount of images that you can submit." | https://www.123rf.com/submit/photographersfaq.php | n/s (footer © 2026) | 2026-11-21 | summary | high |
| RF-Q2 | New contributor: approved after valid ID and passing the initial 10 images (re-confirms F-0076) | "have passed the initial 10 images which you've submitted." | same | n/s | 2026-11-21 | summary | high |
| RF-Q3 | Initial sample about 10 items | "please send us some sample content (about 10 will do)" | https://www.blog.123rf.com/get-started-as-a-123rf-contributor | upd. 2022-12-07 | 2026-11-21 | summary | high |
| RF-Q4 | Method guidance: web form for fewer than 10 files, FTP for many (method, not quota; re-confirms F-0021) | "best for a small number of files (below 10 files)" | https://www.blog.123rf.com/how-to-upload-photos-or-illustrations | upd. 2022-08-10 | 2026-11-21 | summary | high |
| RF-Q5 | Review averages 3 working days, up to 5 in peaks; accepted files live in ~24 h | "approved within 3 working days after submission" | photographersfaq.php | n/s | 2026-11-21 | summary | medium |
| RF-M1 | Minimum 7 keywords per image | "Enter a minimum of 7 keywords for each image." | photographersfaq.php ; https://www.blog.123rf.com/complete-guide-to-describing-keywording-photos-vectors | n/s ; upd. 2025-04-07 | 2026-11-21 | summary | high (two pages) |
| RF-M2 | About 30–50 keywords ideal (guidance); no maximum stated | "About 30 – 50 relevant keywords would be ideal." | keywording guide (RF-M1) | upd. 2025-04-07 | 2026-11-21 | summary | medium |
| RF-M3 | Images without description and/or keywords are not reviewed | "We will not review images without a description and/or keywords." | photographersfaq.php | n/s | 2026-11-21 | summary | high |
| RF-M4 | Description and keywords in English | "Kindly provide description and keywords in English." | keywording guide (RF-M1) | upd. 2025-04-07 | 2026-11-21 | summary | high |
| RF-M5 | License Type "Commercial" must be selected (for RF content) | "make sure 'Commercial' is selected for the 'License Type'." | keywording guide (RF-M1) | upd. 2025-04-07 | 2026-11-21 | summary | medium |
| RF-M6 | No title field or character limits documented on the pages read | (negative finding) | RF-M1 URLs ; how-to-upload blog | — | 2026-11-21 | summary | medium |
| RF-M7 | Keywords editable only while pending; accepted images not editable unless rejected for keywords/description | "You can edit keywords of your pending images" | photographersfaq.php | n/s | 2026-11-21 | summary | medium |
| RF-W1 | Removal from portfolio: sign in, Upload History, tick the image checkbox, save | "click on the checkbox of the selected image" | photographersfaq.php | n/s | 2026-11-21 | summary | medium |
| RF-W2 | Blog procedure: Manage Content → select (multiple allowed) → bin icon → confirm | "Click on “Manage Content” on the left sidebar." | https://www.blog.123rf.com/procedure-for-removing-uploaded-content | upd. 2022-08-12 | 2026-11-21 | summary | medium |
| RF-W3 (context) | Reader comment (Jan 31, year from context 2026) says Manage Content no longer appears | "doesn't work in 2026" | same | comment | 2026-11-21 | summary | low |
| RF-W4 | Rejected files stay in "Rejected" until the contributor deletes them | "Rejected images will remain in your 'Rejected' folder until you delete them." | photographersfaq.php | n/s | 2026-11-21 | summary | high |
| RF-W5 | 123RF may remove accepted content at any time (2014 agreement summary); no contributor withdrawal terms on that page | "remove any previously accepted Content for any reason whatsoever." | https://www.blog.123rf.com/2-4-studying-the-various-contributor-agreements | 2014-02-03 | 2026-11-21 | summary | low (stale) |
| RF-W6 | Agreement URL serves the homepage; removal notice, minimum period and licence-survival terms not readable | (access finding) | https://www.123rf.com/submit/agreement.php | — | 2026-11-21 | summary | high (access) |

## contradictions

- **C-1 (Adobe keywords, known C1):** CSV allows 50 keywords (AD-M2), help page says up to 49 (AD-M5); vector page says the portal auto-suggests up to 25 (not a cap). Not resolved; 49 meets both.
- **C-2 (Adobe CSV page date):** canonical CSV page now shows "Last updated on Jun 11, 2026"; A-0001 r2 recorded the il_en mirror as 2026-09-02. Content (70 chars, 50 keywords, 5,000 rows, 1 MB) unchanged.
- **C-3 (Adobe removal):** help pages describe deletion from My Portfolio as immediate and unconditional (AD-W4); the agreement caps removals at 100 items / 10% per 90 days without 90 days' notice and gives 60 days for affiliate takedown (AD-W5, AD-W6). The portal may allow what the contract restricts.
- **C-4 (Adobe quota figures):** staff publish no numbers; contributors report 1000 → 500 per week (AD-Q7) and caps after 1–4 files for new accounts. User reports only.
- **C-5 (Dreamstime quota form):** current FAQ = weekly limit, fractions by approval tier; 2010 admin post = daily numbers per tier (DT-Q6). Treated as stale, not as the current base number.
- **C-6 (Dreamstime disable basis):** the FAQ says 30% "of files uploaded in the recent six months" but 70% "six months from their approval date" — upload date vs approval date. Not resolved.
- **C-7 (Dreamstime disable vs delete):** "disable" (offline 12 months then auto-deleted, DT-W6) vs support-assisted deletion from the database (DT-W9).
- **C-8 (123RF removal path):** FAQ = Upload History checkbox (RF-W1); blog 2022 = Manage Content bin (RF-W2); a 2026 reader says the blog path no longer exists (RF-W3).

## gaps

- **Dreamstime base weekly number:** not published on the FAQ; no current staff statement found. Treat as "structure published, number unpublished".
- **Dreamstime numeric metadata limits:** not found. Pages that could not be read: https://www.dreamstime.com/upload-csv-tutorial (permission request not answered), https://www.dreamstime.com/upload/help-instructions (robots disallow), https://www.dreamstime.com/faq_search.php?faq_field=keywords (robots disallow), https://www.dreamstime.com/blog/how-to-become-contributor-dreamstime-53779 (permission not answered).
- **Dreamstime terms:** https://www.dreamstime.com/terms and /termcond_popup.php (site client error), /terms.php (permission not answered). Licence survival after disabling is only implied ("referenced internally in regards to past licensing").
- **Dreamstime pre-submission deletion:** manual deletion from Unfinished Files not described on pages read.
- **123RF agreement:** removal notice, minimum period and licence survival unreadable (homepage redirect, as in T-0003/T-0008). https://www.blog.123rf.com/123rf-guidelines-for-ai-generated-content (permission not answered) and https://blog-wp.123rf.com/3-7-viewing-your-upload-history/ (robots unreachable) not read.
- **123RF pending deletion / pre-submission (Draft) deletion:** not described on pages read.
- **Adobe:** no numbers, no reset rule, no new-contributor rule; no withdraw-from-review path; no retention period for files left in Uploaded Files.
- **Raw reads:** none possible in this session (proxy refused helpx.adobe.com; no non-signed-in browser). All rows need a raw read by A1 or Codex before VERIFIED.

## implications (options for the decision-maker)

1. **123RF quota (M-0004):** "no limit" is an explicit published statement (RF-Q1). Once cross-checked it satisfies DR-0088 for quota. The 50/day R3 threshold (profile) still applies. Impact S.
2. **Dreamstime quota (M-0003):** options — (a) accept "weekly tiered limit, base number unpublished" as the verified finding (DR-0088 allows "none published") and add a stop-on-quota-message rule as in M-0002; (b) ask the Principal to read the number shown in the signed-in upload page and record it as a Principal observation. Impact S.
3. **Dreamstime metadata limits:** with no numeric limits found, (a) proceed on English-only + AI category + AI statement + no spam, with RS-PS-07's own caps; or (b) commission a narrower follow-up once the blocked pages are allowed (upload-csv-tutorial, help-instructions). Impact S (I if RS-PS-07 needs an agency-specific default).
4. **Reversibility:** Adobe and Dreamstime submissions become irreversible at review assignment; post-acceptance removal is constrained (Adobe 100/10% per 90 days; Dreamstime 70% for six months). This supports keeping first submissions at canary size (profile canary ≤ 10). For 123RF, post-acceptance terms are unknown. Impact S; if the Orchestrator wants this rule system-wide, I (RS-PS-08).
5. **Adobe quota (M-0002):** confirms the existing approach (F-0011 + stop on any quota warning). Impact S.

## facts for register

TTL: platform policies 90 d; technical limits 180 d (L6§5.2). Read mode is `summary` for every row. Proposed status UNVERIFIED until the cross-provider check (P-RES§5, AM-0014).

| F-? | Key | Statement | Scope | URL | Page date | Accessed | TTL | Read |
|---|---|---|---|---|---|---|---|---|
| F-?1 | PS-AGENCY-QUOTA-adobestock | Adobe applies a weekly submission limit and a cap on content pending moderation; hitting either pauses submission temporarily (AD-Q1, AD-Q2) | adobestock | https://community.adobe.com/announcements-37/new-submission-limits-for-adobe-stock-contributors-315961 | 2025-05-20 | 2026-11-21 | 90 d | summary |
| F-?2 | PS-AGENCY-QUOTA-adobestock | No numeric limit, reset rule or new-contributor rule is published by Adobe (helpx pages and staff announcement checked) (AD-Q3..Q5) | adobestock | same ; https://helpx.adobe.com/stock/contributor/help/the-review-process.html ; content-upload-guidelines ; content-submission-requirements | 2025-05-20 ; 2026-08-18 ; 2026-06-11 ; 2026-06-12 | 2026-11-21 | 90 d | summary |
| F-?3 | PS-AGENCY-META-adobestock | CSV: Title max 70 chars; Keywords max 50; Filename max 30 chars (required); Category, Releases optional (Releases max 30 chars); UTF-8; max 5,000 rows, 1 MB; no AI column (AD-M1..M4) | adobestock | https://helpx.adobe.com/stock/contributor/manage-your-portfolio/csv-requirements-content.html | 2026-06-11 | 2026-11-21 | 180 d | summary |
| F-?4 | PS-AGENCY-META-adobestock | Up to 49 keywords, first 10 most important; titles ideally under 70 chars; titles/keywords in one language matching the account (AD-M5, AD-M6) | adobestock | https://helpx.adobe.com/stock/contributor/help/titles-and-keyword.html | 2026-08-18 | 2026-11-21 | 90 d | summary |
| F-?5 | PS-AGENCY-META-adobestock | Title, keywords and category are required at upload; no minimum keyword count published (AD-M7, AD-M8) | adobestock | content-upload-guidelines ; keywords-metadata-submitting-vectors | 2026-06-11 | 2026-11-21 | 180 d | summary |
| F-?6 | PS-AGENCY-WITHDRAW-adobestock | Before submission: permanent delete in Uploaded Files; not possible after submission; no change or withdrawal during moderation (AD-W1..W3) | adobestock | https://helpx.adobe.com/stock/contributor/manage-your-portfolio/delete-content-uploaded-files-area.html ; https://helpx.adobe.com/stock/contributor/manage-your-portfolio/edit-content.html | 2026-06-11 | 2026-11-21 | 90 d | summary |
| F-?7 | PS-AGENCY-WITHDRAW-adobestock | After approval: delete in My Portfolio (AD-W4); contract: ≤ 100 items or 10% (greater) per 90 days, else 90 days' notice; prior licences survive; affiliate takedown within 60 days (AD-W5, AD-W6) | adobestock | edit-content (above) ; https://wwwimages2.adobe.com/content/dam/cc/en/legal/servicetou/Adobe-Stock-Contributor-Agreement-en_US-20240618.pdf | 2026-06-11 ; eff. 2024-06-18 | 2026-11-21 | 90 d | summary |
| F-?8 | PS-AGENCY-QUOTA-dreamstime | Weekly submission limit, reset every Sunday, scaled by approval %: >80% full, 50–80% 1/2, 30–50% 1/3, 10–30% 1/4, 0–10% 1/6; new contributors full tier for first 50 submissions; exclusives +50% (DT-Q1..Q4) | dreamstime | https://www.dreamstime.com/faqs-detail-2 | n/s | 2026-11-21 | 90 d | summary |
| F-?9 | PS-AGENCY-QUOTA-dreamstime | The base weekly number is not published on the FAQ; no cap on files waiting for review; no AI-specific limit (DT-Q5) | dreamstime | same | n/s | 2026-11-21 | 90 d | summary |
| F-?10 | PS-AGENCY-META-dreamstime | Media info in English only; AI images need the Generative AI category and an AI statement in title or description; all keywords must apply (DT-M1..M3) | dreamstime | same | n/s | 2026-11-21 | 90 d | summary |
| F-?11 | PS-AGENCY-META-dreamstime | No numeric title/description/keyword/category limits found on the pages readable in this session (DT-M4; pages blocked listed in gaps) | dreamstime | faqs-detail-2 ; faqs-detail-1 ; blog 53391 ; blog 54361 | n/s ; 2020 | 2026-11-21 | 30 d (incomplete check) | summary |
| F-?12 | PS-AGENCY-WITHDRAW-dreamstime | Pending files can be edited or deleted until assigned to a reviewer, then edit buttons disappear (DT-W1, DT-W2) | dreamstime | faqs-detail-2 | n/s | 2026-11-21 | 90 d | summary |
| F-?13 | PS-AGENCY-WITHDRAW-dreamstime | Approved files: disable any time after six months; of recent files 30% may be disabled, 70% stay online six months from approval; disabled files offline 12 months then auto-deleted; accounts with licences cannot be deleted (DT-W4..W7) | dreamstime | https://www.dreamstime.com/faq207-i-am-a-contributor-how-do-i-close-my-account | n/s | 2026-11-21 | 90 d | summary |
| F-?14 | PS-AGENCY-QUOTA-123rf | No limit on the number of images that can be submitted; new contributors approved after ID and passing the initial 10 images (RF-Q1, RF-Q2) | 123rf | https://www.123rf.com/submit/photographersfaq.php | n/s | 2026-11-21 | 90 d | summary |
| F-?15 | PS-AGENCY-META-123rf | Minimum 7 keywords; no maximum stated (30–50 ideal); description and keywords required for review; English; License Type "Commercial"; no title field or character limit documented (RF-M1..M6) | 123rf | photographersfaq.php ; https://www.blog.123rf.com/complete-guide-to-describing-keywording-photos-vectors | n/s ; upd. 2025-04-07 | 2026-11-21 | 90 d | summary |
| F-?16 | PS-AGENCY-WITHDRAW-123rf | Keywords editable only while pending; removal from portfolio via Upload History checkbox (FAQ) or Manage Content bin (2022 blog, path disputed 2026); rejected files stay until deleted; agreement removal terms unreadable (RF-M7, RF-W1..W6) | 123rf | photographersfaq.php ; https://www.blog.123rf.com/procedure-for-removing-uploaded-content | n/s ; upd. 2022-08-12 | 2026-11-21 | 90 d | summary |

## open questions

None raised as a QBATCH: the question is not mis-specified (P-RES§3.4). The choices in implications 2–4 are for the Orchestrator/Principal under DR-0088.

## criteria (brief QUESTIONS and CONSTRAINTS)

1 ✓ Quotas for each agency: Adobe (exists, numbers unpublished), Dreamstime (structure published, base number unpublished), 123RF ("no limit") — F-?1, F-?2, F-?8, F-?9, F-?14.
2 ✓ Metadata limits for each agency — F-?3..F-?5, F-?10, F-?11, F-?15; Dreamstime numeric limits reported as "not found after checking <pages>".
3 ✓ Delete before submission and withdraw after submission/acceptance — F-?6, F-?7, F-?12, F-?13, F-?16; gaps named.
4 ✓ Each claim has URL, page date or n/s, access date, quote < 15 words, read mode (all summary).
5 ✓ Official pages first; forum posts by non-staff marked context; staff posts identified.
6 ✓ Facts-for-register table uses the keys PS-AGENCY-QUOTA-, -META-, -WITHDRAW-<agency>.

self-check: P-RES§3 ✓ (primary sources first; every row marked read via summary; contradictions and stale sources flagged, not resolved) · L6 ✓ (no IP or policy issue raised; no sign-in, nothing submitted) · scope ✓ (three agencies, contributor side only; no file other than this packet written)
=== END RESEARCH ===
