=== AUDIT PS-MAIN-T-0024 r1 A2 (cross-check) ===
auditor model: GPT-5.6 Sol (OpenAI)   independent: yes
scope / sample: 100% raw-read cross-check of the four proposed register rows F-?1–F-?4 and their cited public Dreamstime/123RF sources. Public pages only; no sign-in. Accessed 2026-11-21.

criteria:
 1 MET — Dreamstime metadata limits and category rules were checked against the public raw pages. The previously unretrieved help page was reached and examined; it contains no numeric title, description, keyword, or category-count limits. The XLS template was attempted separately but returned HTTP 403 and remains UNINSPECTED.
 2 MET — 123RF minimum keywords, keyword guidance, description requirements, and absence of a title field/character limits on the checked pages were confirmed from the raw FAQ and both dated guides.
 3 MET — Read mode and access limitations are stated; operative quotations remain under 15 words; the proposed rows enumerate the pages checked.
 4 MET — The replacement facts are appropriately split into Dreamstime limits/categories and 123RF universal/commercial-license rules.

raw cross-check:

 Dreamstime — https://www.dreamstime.com/upload/help-instructions
 status: CONFIRMED
 page date seen: none stated
 operative wording: “providing metadata (title, keywords etc.)”
 evidence: The public page was reachable without signing in. It names title, keywords, description/subject, and EXIF/IPTC metadata but publishes no numeric title, description, keyword, or category limits. It does not state a required category count.

 Dreamstime — https://www.dreamstime.com/upload-csv-tutorial
 status: CONFIRMED
 page date seen: none stated
 operative wording: “image keywords, title, description, categories”
 evidence: The raw tutorial names the metadata fields and links the Image spreadsheet template but publishes no numeric field or category-count limits.

 Dreamstime Image XLS — https://www.dreamstime.com/uploaded_files/Image_spreadsheet_template.xls
 status: UNREACHABLE
 page date seen: none
 operative wording: none available
 evidence: Direct public retrieval returned HTTP 403. The template remains UNINSPECTED; no claim about its internal limits can be verified.

 Dreamstime blog 53779 — https://www.dreamstime.com/blog/how-to-become-contributor-dreamstime-53779
 status: CONFIRMED
 page date seen: 2020-04-10
 operative wording: “you will see three image categories”
 evidence: The next sentence says, “Choose the ones that best fit your image.” The page shows that the submission interface presents three categories, but it does not say whether one, two, or all three are mandatory. It also requires title and description in English. No numeric title, description, or keyword limits appear on the raw page.

 Dreamstime blog 54767 — https://www.dreamstime.com/blog/how-to-become-dreamstime-contributor-54767
 status: CONFIRMED
 page date seen: 2020-10-02
 operative wording: “eliminate any irrelevant categories and keywords”
 evidence: The raw page states that Dreamstime AI supplies keywords or image categories for checking and correction. It does not publish a mandatory category count or numeric metadata limits.

 Dreamstime FAQ — https://www.dreamstime.com/faqs-detail-2
 status: CONFIRMED
 page date seen: none stated
 operative wording: “select the Illustrations & Clipart/Generative AI category”
 evidence: The AI guidance makes that category mandatory for AI-generated content. The upload guidance separately lists “RF commercial,” “RF no keywords,” and “Editorial” submission tabs. No general numeric title, description, keyword, or category-count limits were found.

 Dreamstime supporting pages:
 - https://www.dreamstime.com/faqs-detail-1 — CONFIRMED; page date not stated; no relevant numeric metadata limits found.
 - https://www.dreamstime.com/blog/how-to-upload-submit-images-dreamstime-31514 — CONFIRMED; page date 2010-02-10; operative wording: “title, description, category, choose relevant keywords”; no numeric metadata limits found.
 - https://www.dreamstime.com/blog/sell-stock-photos-part-2-53391 — UNREACHABLE through the raw-page browser in this run; producer-reported date 2020-02-12 not independently seen.
 - https://www.dreamstime.com/blog/sell-stock-photos-part-3-54361 — UNREACHABLE through the raw-page browser in this run; producer-reported date 2020-07-30 not independently seen.

 123RF FAQ — https://www.123rf.com/submit/photographersfaq.php
 status: CONFIRMED
 page date seen: none stated
 operative wording: “Enter a minimum of 7 keywords”
 evidence: The raw FAQ requires at least seven keywords and says images without a description and/or keywords will not be reviewed. It confirms that editorial submissions are accepted. It publishes no maximum keyword count, title field, or title/description character limit.

 123RF Commercial/RF guide — https://www.blog.123rf.com/complete-guide-to-describing-keywording-photos-vectors
 status: CONFIRMED
 page date seen: published 2020-06-29; updated 2025-04-07
 operative wording: “About 30 – 50 relevant keywords would be ideal.”
 evidence: The raw guide requires at least seven keywords, requires description and keywords in English, and presents 30–50 as ideal guidance rather than a maximum. It instructs users handling commercial-license images to select “Commercial” for License Type. No title field or character limit is stated.

 123RF Editorial guide — https://www.blog.123rf.com/our-guide-to-describing-and-keywording-editorial-images
 status: CONFIRMED
 page date seen: published 2020-06-29; updated 2025-04-08
 operative wording: “Enter a minimum of 7 keywords”
 evidence: The raw guide independently requires at least seven keywords for editorial images and instructs the contributor to select “Editorial” for License Type. It requires venue, date, and a clear description, with examples using “Location, Date: Description.” It does not state a maximum keyword count, title field, or character limit.

register rows:
 F-?1 — CONFIRMED
 evidence: No numeric title, description, or keyword count/length limit was found on the reachable Dreamstime pages enumerated by the row. The help page is now raw-read and likewise contains no numeric limits. The XLS remains correctly marked UNINSPECTED. Two older supporting blog URLs were unreachable in this A2 browser run, so the negative claim remains properly scoped to checked/reachable content rather than the entire platform.

 F-?2 — CONFIRMED
 evidence: Blog 53779 says the interface shows “three image categories” and tells contributors to choose those that best fit. No checked page says how many of those three are mandatory. Blog 54767 confirms AI-suggested categories should be corrected; the FAQ requires the Generative AI category for AI work and confirms the three submission tabs.

 F-?3 — CONFIRMED
 evidence: The FAQ and Commercial/RF guide require at least seven keywords; the editorial guide independently applies the same minimum to editorial images. The Commercial/RF guide says 30–50 are “ideal,” not maximal. The checked pages contain no title field or character limits, and the FAQ says files without description and/or keywords are not reviewed.

 F-?4 — CONFIRMED
 evidence: The Commercial/RF guide explicitly instructs commercial-license contributors to select “Commercial.” The separate editorial guide explicitly instructs editorial contributors to select “Editorial” and supplies the location/date/description format. The proposed row correctly avoids treating “Commercial” as universal.

findings:
 none.

questions:
 none. The number of Dreamstime category fields that must be filled remains unpublished on the checked public pages; this is correctly recorded as a source gap rather than guessed.

verdict: PASS
rule-set feedback: The distinction between a published maximum and nonbinding “30–50 ideal” guidance is important and is handled correctly. Negative claims about absent fields or limits should remain scoped to the specifically enumerated public pages, particularly while the Dreamstime XLS is inaccessible.

=== END AUDIT ===

 [View task →](https://chatgpt.com/s/cd_6b01586dfbd48191a8ed5e0e2094afe3)
