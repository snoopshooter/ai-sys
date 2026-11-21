=== AUDIT PS-MAIN-T-0022 r1 A2 (cross-check) ===
auditor model: GPT-5.6 Sol (OpenAI)   independent: yes
scope / sample: 100% raw-read cross-check of F1–F11 and F-?1–F-?3 against every cited public page; no sign-in. Accessed 2026-11-21. The legacy categories URLs redirect to Adobe’s current “Choose the right category” page.

criteria:
 1 MET — Adobe’s current official page contains exactly 21 category names in the reported order. The exact current names are:
   1. Animals
   2. Buildings and architecture
   3. Business
   4. Drinks
   5. The environment
   6. States of mind
   7. Food
   8. Graphic resources
   9. Hobbies and leisure
   10. Industry
   11. Landscape
   12. Lifestyle
   13. People
   14. Plants and flowers
   15. Culture and religion
   16. Science
   17. Social issues
   18. Sports
   19. Technology
   20. Transport
   21. Travel
   Evidence: the official table headed “Category | Description | Best for,” updated Jun 11, 2026:
   https://helpx.adobe.com/stock/contributor/content-policies-guidelines/metadata/choose-right-category-content.html
   The official page does not display numeric codes. The 1–21 codes remain supported only by the 2018 Community Expert answer, whose order matches the current official table except that it says “Landscapes” rather than current “Landscape.”

 2 MET — the photo-submission page explicitly places Category beneath “Specify the required metadata” and says: “Choose the category that best describes the subject of the photo.” Page date: Jun 11, 2026.
   https://helpx.adobe.com/stock/contributor/submit-your-content/submit-photos/submit-photos.html
   The reported CSV distinction is also correct: Category is an optional CSV column, while Filename, Title, and Keywords are required columns. This is a channel-specific distinction, not evidence that Category is optional at final portal submission.
   https://helpx.adobe.com/stock/contributor/manage-your-portfolio/csv-requirements-content.html

 3 MET — Adobe’s category page supplies general category-selection guidance: consider subject, context, mood, and intent; use the closest category representing the core subject or message; choose by theme rather than popularity. It identifies “Abstract concepts” under States of mind and backgrounds/textures under Graphic resources. The checked generative-AI pages provide labeling and submission instructions but no AI-specific rule for choosing among the 21 categories.

 4 MET — the output clearly discloses summary-only reads, confidence, source URLs, dates, contradictions, and gaps. All substantive claims were suitable for this independent raw-read check.

cross-check findings:
 F1 CONFIRMED — source: https://helpx.adobe.com/stock/contributor/help/categories.html (redirects to current category-guidance page) · page date: Jun 11, 2026 · operative wording: “Use the table below to find the right category” · raw table contains exactly the 21 names and order reproduced above.

 F2 CONFIRMED — source: https://helpx.adobe.com/stock/contributor/content-policies-guidelines/metadata/choose-right-category-content.html · page date: Jun 11, 2026 · operative wording: “Category | Description | Best for” · the table contains the same 21 names, descriptions, and no numeric IDs. F1 and F2 now resolve to the same current page.

 F3 CONFIRMED — source: https://helpx.adobe.com/au/stock/contributor/help/categories.html (redirects to AU current category-guidance page) · page date: 2 September 2026 · operative wording: “Category | Description | Best for” · the AU page has the same category names/order and no numeric IDs.

 F4 CONFIRMED — source: https://helpx.adobe.com/stock/contributor/manage-your-portfolio/csv-requirements-content.html · page date: Jun 11, 2026 · operative wording: “Enter the number of the category” · Category appears under “Optional columns”; required columns are Filename, Title, and Keywords.

 F5 CONFIRMED — source: https://helpx.adobe.com/stock/contributor/submit-your-content/submit-photos/submit-photos.html · page date: Jun 11, 2026 · operative wording: “Specify the required metadata” · the immediately following first bullet is Category and instructs the contributor to choose the best-described subject category.

 F6 CONFIRMED — source: https://helpx.adobe.com/stock/contributor/content-policies-guidelines/metadata/choose-right-category-content.html · page date: Jun 11, 2026 · operative wording: “automatically suggests a category based on your content” · Adobe recommends reviewing the suggestion and selecting another category from the drop-down when it fits better.

 F7 CONFIRMED — source: https://community.adobe.com/questions-38/what-are-the-category-numbers-for-csv-329049 · page date: Nov 29, 2018 · operative wording: “1. Animals” through “21. Travel” · the answer is visibly attributed to Abambo, labeled Community Expert, and marked Correct answer. It is not Adobe staff or current official documentation. Its “Landscapes” differs from the current official singular “Landscape.”

 F8 CONFIRMED — source: https://helpx.adobe.com/stock/contributor/content-policies-guidelines/metadata/choose-right-category-content.html · page date: Jun 11, 2026 · operative wording: “context, mood, and intent” · the page says to select the closest match for the core subject/message, lists “Abstract concepts” for States of mind, and describes Graphic resources as “Backgrounds, textures, and symbols.”

 F9 CONFIRMED — sources:
   https://helpx.adobe.com/stock/contributor/submit-your-content/submit-generative-ai-content/generative-ai-content-guidelines.html · page date: Jun 11, 2026
   https://helpx.adobe.com/stock/contributor/submit-your-content/submit-generative-ai-content/submit-generative-ai-content.html · page date: Jun 11, 2026
   Operative wording: “Label and categorize your content” · despite that heading, the operative instructions address AI checkboxes, fictional people/property, releases, titles, keywords, and labeling; they give no AI-specific instruction for selecting one of the 21 categories. The claim “no category guidance” is therefore confirmed in the intended sense of no category-selection guidance.

 F10 CONFIRMED — source: https://helpx.adobe.com/stock/contributor/content-policies-guidelines/content-policies/content-submission-requirements.html · page date: Jun 12, 2026 · operative wording: “Contributor account requirements” · the substantive page body covers age, agreement, tax/payment setup, and Adobe ID, with no category requirement or category-selection guidance.

 F11 PARTLY — source: https://developer.adobe.com/stock/docs/api/17-categorytree · page date: n/s · operative wording: “returns category information for selected category IDs” · the page documents Stock Search CategoryTree IDs and examples 261, 289, and 444. It does not identify those IDs as Contributor CSV values, while the CSV page asks for a category number and the historical contributor list uses 1–21. Thus “not CSV codes” is strongly supported by the incompatible values and distinct API context, but “buyer-side” is an inference rather than explicit wording on the API page.

register-row cross-check:
 F-?1 CONFIRMED — the current official Adobe page verifies the 21 category names and exact order, updated Jun 11, 2026. The official page does not verify codes. Codes 1–21 remain UNVERIFIED because their only located support is the 2018 Community Expert answer. Current official name 11 is singular “Landscape.”

 F-?2 CONFIRMED — the portal photo workflow lists Category under required metadata; Adobe Sensei suggests a category; the CSV page classifies Category as optional and says it takes a number. The apparent conflict is properly reported, but the raw wording supports a narrower resolution: optional in the CSV import channel does not negate required metadata at the portal submission stage.

 F-?3 CONFIRMED — no AI-specific category-selection rule was found on the two checked generative-AI pages. The official general guidance supports choosing by core subject/message, including States of mind for abstract concepts and Graphic resources for backgrounds/textures.

findings:
 FND-1 [Note] F11 and ANSWER item 2 · acceptance criterion 1 / P-RES factual-verification requirement · the API page proves CategoryTree uses IDs such as 261, 289, and 444, but does not literally call them “buyer-side” or expressly say “not CSV codes”; that conclusion is a sound cross-source inference and should remain labeled as inference rather than direct wording · preserve the distinction and do not promote either API IDs or historical 1–21 values to VERIFIED Contributor CSV codes.

 FND-2 [Note] CONTRADICTIONS AND GAPS C1 / IMPLICATION O3 · acceptance criterion 2 · the raw pages distinguish two stages: Category is optional as a CSV column, while Category is included in required portal metadata before photo submission · describe this as a channel/stage distinction rather than an unresolved logical contradiction; retaining the portal-by-name workflow is supported.

questions:
 none.

verdict: PASS

rule-set feedback:
 The required per-claim status taxonomy includes PARTLY, while the standard audit verdict format does not explain whether a PARTLY raw-source finding automatically affects the artifact verdict. Here it does not: F11 was already qualified as medium confidence and is not used for the operational decision.

=== END AUDIT ===

 [View task →](https://chatgpt.com/s/cd_6b0156cd73f881918ef332852aeec5d0)
