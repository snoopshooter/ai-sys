=== RESEARCH PS-MAIN-T-0024 r1 ===
from: RES (Claude researcher)   to: ORCH-PS-MAIN
project: PS-MAIN   risk: R1
stamp: K@1.0.0 DC-PS@1.0.0 L2@1.0.0 L3@1.0.0 L6@1.1.0 P-RES@1.1.0 + AM-0015, AM-0016
refs: BRIEF PS-MAIN-T-0024 · DR-0096 · DR-0088 · DR-0009 Q2 · F-0117 · F-0122 · A-0018 r2 (F-?11, F-?15a) · T-0021 A2 r2 (FND-1, FND-2, FND-4) · F-0013, F-0015, F-0019
access date: 2026-11-21. Filed by ORCH-PS-MAIN from the producer's final message (producer has no write tool).

## receipt
question: (1) Dreamstime submission page requirements — category fields, mandatory status, numeric title/description/keyword limits; (2) 123RF metadata — min/max keywords, title, description, License Type scoped to commercial/RF.
decision informed: VERIFIED metadata-limit statements for M-0003/M-0004 (DR-0088, DC-PS§3.3, DR-0096); replaces F-0117, F-0122.
scope: contributor side, public pages only, as served 2026-11-21. No QBATCH.

## method and read mode
All pages via WebFetch (summary). Every row is read via summary (P-RES§3.2); none VERIFIED before the cross-provider raw read.
Access re-tests: upload-csv-tutorial reachable (corrects r2); blog 53779 reachable (second attempt via search result); upload/help-instructions not retrieved (robots_disallowed for this tool; A2 browser reached it); Image_spreadsheet_template.xls UNINSPECTED (robots for this tool; unsupported MIME for A2).

## answer (confidence medium)
1. Dreamstime: 2020-04-10 blog — submission page shows "three image categories" under the text fields; "Choose the ones that best fit your image." Mandatory count not published on pages checked. Blog 54767 (2020-10-02): AI pre-fills categories; remove irrelevant ones. AI images must include Illustrations & Clipart/Generative AI (faqs-detail-2).
2. Dreamstime numeric limits: none found on CSV tutorial, faqs-detail-2, blogs 53779, 54767, 31514, or r2 pages (faqs-detail-1, blogs 53391, 54361). XLS and help-instructions unchecked.
3. 123RF universal: min 7 keywords (FAQ, RF guide; editorial guide same); no maximum (30–50 ideal); no review without description and/or keywords; no title field or character limits found; English.
4. 123RF License Type: "Commercial" for commercial-licence images (RF guide); "Editorial" for editorial (editorial guide); FAQ confirms editorial accepted. Commercial applies to commercial/RF only.

## findings (ID | claim | quote | URL | page date | read | conf.)
DT-C1 | three category fields under the text fields | "Under the text fields you will see three image categories." | https://www.dreamstime.com/blog/how-to-become-contributor-dreamstime-53779 | 2020-04-10 | summary | high (matches A2 raw read)
DT-C2 | choose those that fit; mandatory count not stated | "Choose the ones that best fit your image." | same | 2020-04-10 | summary | medium
DT-C3 | AI pre-suggests categories/keywords; remove irrelevant | "Make sure to eliminate any irrelevant categories and keywords." | https://www.dreamstime.com/blog/how-to-become-dreamstime-contributor-54767 | 2020-10-02 | summary | medium
DT-C4 | AI images need Generative AI category (F-0013) | "You must select the Illustrations & Clipart/Generative AI category." | https://www.dreamstime.com/faqs-detail-2 | n/s | summary | high
DT-C5 | three submission tabs: RF commercial, RF no keywords, Editorial | "Select one of these three tabs and proceed." | faqs-detail-2 | n/s | summary | medium
DT-C6 | submission step edits title, description, category, keywords, licence type | "title, description, category, choose relevant keywords, type of license." | https://www.dreamstime.com/blog/how-to-upload-submit-images-dreamstime-31514 | 2010-02-10 | summary | low (stale)
DT-M1 | title and description in English | "Title and description must also be written in English." | blog 53779 | 2020-04-10 | summary | high
DT-M2 | CSV fields named; coded options; no counts/limits | "image keywords, title, description, categories." | https://www.dreamstime.com/upload-csv-tutorial | n/s | summary | medium
DT-M3 | no numeric title/description/keyword limit on pages checked | (scoped negative) | as listed in F-?1 | — | summary | medium
DT-M4 | XLS template uninspected; help-instructions not retrieved by producer | (access) | https://www.dreamstime.com/uploaded_files/Image_spreadsheet_template.xls ; https://www.dreamstime.com/upload/help-instructions | — | — | high
RF-M1 | min 7 keywords | "Enter a minimum of 7 keywords for each image." | https://www.123rf.com/submit/photographersfaq.php ; https://www.blog.123rf.com/complete-guide-to-describing-keywording-photos-vectors | n/s ; upd. 2025-04-07 | summary | high
RF-M1e | same for editorial | "Enter a minimum of 7 keywords for each editorial image." | https://www.blog.123rf.com/our-guide-to-describing-and-keywording-editorial-images | upd. 2025-04-08 | summary | high
RF-M2 | no maximum; 30–50 guidance | "About 30 – 50 relevant keywords would be ideal." | RF guide | 2025-04-07 | summary | medium
RF-M3 | not reviewed without description/keywords | "We will not review images without a description and/or keywords." | photographersfaq.php | n/s | summary | high
RF-M4 | no title field or character limits found | (scoped negative) | FAQ, RF guide, editorial guide | — | summary | medium
RF-M5 | description and keywords in English | "Kindly provide description and keywords in English." | RF guide ; editorial guide | 2025-04-07 ; 2025-04-08 | summary | high
RF-L1 | commercial images: License Type "Commercial" | "As we are attributing for commercial license images" | RF guide | 2025-04-07 | summary | high
RF-L2 | editorial images: "Editorial" | "do make sure 'Editorial' is selected for the 'License Type'." | editorial guide | 2025-04-08 | summary | high
RF-L3 | editorial accepted | "Yes, we are now accepting editorial submissions." | photographersfaq.php | n/s | summary | high
RF-L4 | editorial description format | "Format : Location, Date: Description of Event" | editorial guide | 2025-04-08 | summary | medium

## contradictions and gaps
C-1 three fields shown vs how many required: unpublished (reads as up to three; interpretation).
C-2 2020 source; CEPIC reports a newer Dreamstime upload UI (title seen in search only). Signed-in page would settle.
C-3 "RF no keywords" tab implies keywords may be optional there (interpretation).
G-1 XLS template UNINSPECTED. G-2 help-instructions not retrieved by producer — cross-check to raw-read. G-3 123RF FAQ undated; dated guides corroborate; agreement unreadable.
Correction: r2 F-?11 access statement wrong — CSV tutorial and 53779 reachable.

## implications
1 [S] Dreamstime categories: record 'up to three fields shown; required count unpublished; AI must include Generative AI' and fill all three relevant slots in RS-PS-07 output (meets any reading); or Principal reads the signed-in page.
2 [S/I] Dreamstime limits: scoped negative with XLS UNINSPECTED; RS-PS-07 caps apply.
3 [S] 123RF: split universal vs commercial-licence row; pilot is commercial/RF only, so "Commercial" applies to every M-0004 file.

## facts for register (replacement rows; UNVERIFIED until cross-provider raw read)
| F-? | Key | Statement | Scope | Sources (every page checked) | Page dates | TTL | Replaces |
|---|---|---|---|---|---|---|---|
| F-?1 | PS-AGENCY-META-dreamstime | No numeric limit on title, description or keyword count/length published on the pages checked; Image XLS template UNINSPECTED; help-instructions not retrieved by producer (cross-check to raw-read) | dreamstime web + CSV | upload-csv-tutorial ; faqs-detail-2 ; faqs-detail-1 ; blog 53779 ; blog 54767 ; blog 31514 ; blog 53391 ; blog 54361 ; uninspected XLS ; not retrieved help-instructions | n/s ; n/s ; n/s ; 2020-04-10 ; 2020-10-02 ; 2010-02-10 ; 2020-02-12 ; 2020-07-30 | 180 d | F-0117 (limits) |
| F-?2 | PS-AGENCY-META-dreamstime | Submission page shows three image category fields; contributors choose those that best fit (2020 blog); mandatory count not published on pages checked; AI pre-suggests categories; AI images must include Illustrations & Clipart/Generative AI; tabs RF commercial / RF no keywords / Editorial | dreamstime web | blog 53779 ; blog 54767 ; faqs-detail-2 ; upload-csv-tutorial ; blog 31514 | 2020-04-10 ; 2020-10-02 ; n/s ; n/s ; 2010-02-10 | 180 d (flag C-2) | F-0117 (categories) |
| F-?3 | PS-AGENCY-META-123rf | All image submissions: min 7 keywords; no maximum published (30–50 ideal); not reviewed without description and/or keywords; no title field or character limits found on pages checked | 123rf all licence types | photographersfaq.php ; RF guide ; editorial guide | n/s ; 2025-04-07 ; 2025-04-08 | 180 d | F-0122 (universal) |
| F-?4 | PS-AGENCY-META-123rf | Commercial-licence (RF) submissions: select License Type "Commercial"; not universal — editorial submissions select "Editorial" with "Location, Date: Description" | 123rf commercial/RF | RF guide ; editorial guide ; photographersfaq.php | 2025-04-07 ; 2025-04-08 ; n/s | 90 d | F-0122 (licence) |

## criteria
1 ✓ Q1 (F-?1, F-?2) · 2 ✓ Q2 (F-?3, F-?4) · 3 ✓ constraints (pages per row; quotes <15 words; summary mode; access re-tested) · 4 ✓ splits
self-check: P-RES§3 ✓ · L6 ✓ · scope ✓
=== END RESEARCH ===
