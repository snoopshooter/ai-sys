=== AUDIT PS-MAIN-T-0021 r2 A2 (cross-check) ===
auditor model: GPT-5.6 Sol (OpenAI)   independent: yes
scope / sample: 100% of facts-for-register rows F-?1..F-?17, including a/b splits. Public source pages only; no sign-in and no form submission. Each cited page was opened through the browser’s raw page view. Direct `curl` attempts were also made, but the environment proxy returned `CONNECT tunnel failed, response 403` for every domain. Page access date: 2026-11-21.

criteria:
 1 MET — All three agencies are covered for upload quotas, pending/review caps, and new-contributor treatment. Evidence: facts-for-register rows F-?1, F-?2, F-?8, F-?9, F-?14, and F-?14b.
 2 NOT MET — Metadata is covered, but the Dreamstime negative finding is materially incomplete: a previously reported “unreachable” page was reachable and an official dated page states that the submission page has three image categories. Evidence: F-?11 versus https://www.dreamstime.com/upload-csv-tutorial and https://www.dreamstime.com/blog/how-to-become-contributor-dreamstime-53779 (2020-04-10).
 3 MET — Pre-submission deletion and post-submission/acceptance withdrawal paths are addressed for all three agencies, with unknown or inaccessible terms explicitly scoped. Evidence: F-?6, F-?7, F-?12, F-?13, and F-?16.
 4 MET — Register rows contain URLs, a page date or n/s, access date, TTL, read mode, and supporting operative text in the findings section. The quoted extracts are within the required length.
 5 MET — Official agency help, FAQ, agreement, and official-blog pages are primary; community material is identified and non-staff material is treated only as context.
 6 MET — Register keys follow PS-AGENCY-QUOTA-, PS-AGENCY-META-, and PS-AGENCY-WITHDRAW- naming, and TTLs follow the stated 90/180-day policy.

raw-read notes:
 - Adobe’s quota announcement is dated 2025-05-20 and says: “When you reach your weekly submission limit” and “maximum amount of allowed content pending moderation.”
 - Adobe Help pages currently display the claimed 2026 dates. Several legacy URLs redirect to successor pages; `editing-and-deleting-files.html` now returns 404.
 - Dreamstime `upload-csv-tutorial`, `upload/help-instructions`, and blog 53779 were reachable in the browser. The `/jp/` mirror and `faq_search.php?faq_field=keywords` were unreachable.
 - Dreamstime’s CSV tutorial exposes an XLS template link, but the browser reader could not inspect the spreadsheet because its MIME type is unsupported. No numeric title/description/keyword limits were visible in the tutorial HTML.
 - 123RF’s photographer FAQ has no article date; only the current site footer is dated. No dated official page was found that repeats its unlimited-submission statement.
 - The 123RF contributor-agreement URL redirects to the public homepage, so contributor removal terms remain unreadable without signing in.

per-row cross-check:

| Row | Result | Exact operative wording seen (<15 words) | Page date seen | Recommended register status |
|---|---|---|---|---|
| F-?1 | CONFIRMED | “your weekly submission limit or the maximum amount of allowed content pending moderation” | 2025-05-20 | VERIFIED |
| F-?2 | CONFIRMED | “Upload limits help manage this volume” | Announcement 2025-05-20; Help pages 2026-08-18, 2026-06-11, 2026-06-12 | VERIFIED as a scoped negative; note current successor-page redirects |
| F-?3 | CONFIRMED | “Title 70 characters maximum” / “Keywords 50 keywords maximum” | 2026-06-11 | VERIFIED, retaining the category conflict |
| F-?4a | CONFIRMED | “Including keywords (up to 49 per content submission)” | 2026-08-18 | VERIFIED, retaining 49-versus-50 contradiction |
| F-?4b | CONFIRMED | “Titles and keywords must match the language set in your Contributor Account.” | 2026-08-18 | VERIFIED |
| F-?5 | CONFIRMED | “When uploading your content, you have to add” | 2026-06-11 | VERIFIED, retaining the category-required/CSV-optional contradiction |
| F-?6 | CONFIRMED | “Content can be deleted from uploaded files only before submission.” | 2026-06-11 | VERIFIED; record legacy editing/deleting URL as 404 |
| F-?7 | CONFIRMED | “remove more than 100 items of Work or 10% of the Work” | Help 2026-06-11; agreement effective 2024-06-18 | VERIFIED |
| F-?8 | CONFIRMED | “There may be a limit to the number of images you can submit/week” | n/s | VERIFIED exactly as hedged; no base number inferred |
| F-?9 | CONFIRMED | “Feel free to submit more images while the first submissions wait” | n/s | VERIFIED as a scoped negative |
| F-?17 | CONFIRMED | “You can upload files up to a total of 1GB.” | n/s | VERIFIED with FTP-only and ambiguous-total qualifications |
| F-?10 | CONFIRMED | “media file info, in English only” / “must clearly state” | n/s | VERIFIED |
| F-?11 | CONTRADICTED | “next to it are three image categories” | 2020-04-10 | DO NOT VERIFY; revise and re-check |
| F-?12 | CONFIRMED | “You can edit or delete your pending images” | n/s | VERIFIED |
| F-?13 | CONFIRMED | “70% must be kept online for six months” | n/s | VERIFIED, retaining upload-date/approval-date ambiguity |
| F-?14 | CONFIRMED | “There’s no limit to the amount of images that you can submit.” | n/s | VERIFIED with undated-source qualification; no dated corroboration found |
| F-?14b | CONFIRMED | “send us some sample content (about 10 will do)” | FAQ n/s; blogs updated 2022-12-07, 2022-08-10, 2025-04-07 | VERIFIED as a scoped negative |
| F-?15a | PARTLY | “Enter a minimum of 7 keywords for each image.” | FAQ n/s; guide updated 2025-04-07 | DO NOT VERIFY as written; split or narrow the Commercial-license clause |
| F-?15b | CONFIRMED | “Kindly provide description and keywords in English.” | updated 2025-04-07 | VERIFIED |
| F-?16 | CONFIRMED | “go to your ‘Upload History’” / “Click on ‘Manage Content’” | FAQ n/s; blog updated 2022-08-12 | VERIFIED with C-8 and unreadable-agreement qualifications |

priority-row conclusions:
 - F-?8 CONFIRMED. Dreamstime’s source expressly preserves the hedge “may be,” resets the limit Sunday, gives all five approval tiers, grants new contributors the full tier for their first 50 submissions, and gives exclusive contributors 50% extra. The base maximum is not published on that page.
 - F-?11 CONTRADICTED as written. Numeric title, description, and keyword limits were not visible, but the category-count negative is false/incomplete because Dreamstime’s dated contributor article says the submission page presents three image categories. Moreover, `upload-csv-tutorial`, `upload/help-instructions`, and blog 53779 were reachable, contrary to the row’s access statement.
 - F-?14 CONFIRMED, but only by an undated FAQ. No dated official Dreamstime/123RF-style corroborating page for 123RF’s “no limit” statement was found among the permitted official pages.
 - F-?14b CONFIRMED as a carefully scoped negative. The four named public pages describe the initial sample and upload methods but publish no review-queue or pending-file cap.
 - F-?15a PARTLY. The minimum seven keywords, 30–50 ideal guidance, required description/keywords, and absence of a visible maximum/title character limit are supported. The instruction to select Commercial appears inside a commercial-license walkthrough and must not be generalized to all 123RF submissions because the agency separately supports editorial submissions.

findings:
 FND-1 [Major] F-?11 / Dreamstime metadata limits · acceptance criterion 2; L4§5.1 · The row says numeric “title/description/keyword/category limits” were not found and says three relevant pages were unreachable. Raw browser reads reached `upload-csv-tutorial`, `upload/help-instructions`, and blog 53779; the dated 2020-04-10 article states “next to it are three image categories.” The category-count negative is therefore contradicted, and the access report is inaccurate. · Fix direction: revise F-?11 to separate title/description/keyword negatives from the published three-category submission rule and correct page accessibility.

 FND-2 [Major] F-?15a / 123RF License Type · acceptance criterion 2; P-RES§3; K§2.2 · The keywording guide says Commercial should be selected specifically because its worked example is “for commercial license images”; the same agency FAQ separately says editorial submissions are accepted. “License Type ‘Commercial’” is therefore overbroad when stated as a general 123RF metadata rule. · Fix direction: scope the Commercial selection to commercial/RF submissions or split it into a separately scoped fact.

 FND-3 [Minor] F-?6 / Adobe source accessibility · P-RES§3; L4§5.1 · `https://helpx.adobe.com/stock/contributor/help/editing-and-deleting-files.html` now returns 404, although its successor pages support the operative deletion/moderation claims. · Fix direction: replace the obsolete URL with the current successor pages and record the redirect/404 history.

 FND-4 [Minor] F-?11 / Dreamstime CSV template · P-RES§3; K§2.2 · The public CSV tutorial links an official XLS image template, but the browser reader could not inspect that MIME type and direct curl was blocked by the environment proxy. Numeric metadata limits inside the spreadsheet, if any, remain unverifiable. · Fix direction: mark the XLS template specifically UNREACHABLE/UNINSPECTED rather than treating the tutorial itself as unreachable.

questions:
 - Does the “three image categories” wording mean exactly three categories are mandatory, or merely that three category selectors are displayed? The public text confirms three category fields but does not independently establish whether all three must be populated.
 - Does Dreamstime’s “1GB total” apply per FTP session, concurrent queue, batch, account, or another period? The FAQ does not define the denominator.
 - Does 123RF have a current public contributor agreement or dated help page outside the supplied URLs that preserves or supersedes the undated “no limit” FAQ? None was found on the permitted pages.

verdict: FAIL

rule-set feedback:
 - Negative research rows should distinguish page HTML from linked binary templates; successfully opening a tutorial does not establish that its linked XLS was inspected.
 - Mixed metadata facts should separate universal requirements from workflow-specific requirements such as commercial versus editorial licensing.
 - Accessibility statements should be re-tested by the cross-provider before being copied into a register row.

=== END AUDIT ===

 [View task →](https://chatgpt.com/s/cd_6b01556aedd08191931a7dbd212d91eb)
