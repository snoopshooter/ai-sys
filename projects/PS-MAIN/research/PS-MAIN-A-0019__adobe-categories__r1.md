=== RESEARCH PS-MAIN-T-0022 r1 ===
from: RES (researcher subagent, Claude Opus)   to: ORCH-PS-MAIN
project: PS-MAIN   risk: R1
stamp: K@1.0.0 DC-PS@1.0.0 L6@1.1.0 P-RES@1.1.0
refs: DR-0093, M-0002, F-0009; filed by ORCH-PS-MAIN from the producer's final message (producer has no write tool)

READ MODE: every page read through WebFetch (summary). No raw read. No claim may be the sole basis for VERIFIED until the cross-provider raw read (P-RES§3.2).

QUESTION: Adobe Stock contributor category list (names and numeric codes); whether Category is required; guidance for AI/conceptual images.
DECISION INFORMED: whether M-0002 can assign each image a category from a VERIFIED list (DR-0093).

ANSWER:
1. Names [medium-high, summary]: official helpx category page (updated 11 Jun 2026) lists 21 categories (table below).
2. Numeric codes [LOW]: CSV page asks for "the number of the category" but links to a page with no numbers. Only numbered list found: 2018 Community Expert post (not staff); its 1–21 order matches the current official table order. Codes = derived + one secondary source.
3. Required [CONTRADICTORY, summary]: Submit photos page puts Category under "Specify the required metadata"; CSV page lists Category as optional; Adobe Sensei suggests a category on upload.
4. AI/conceptual [medium, summary]: no AI-specific guidance. General: choose by core subject or message, mood, intent; closest match; abstract concepts → "States of mind"; backgrounds/textures → "Graphic resources"; by theme, not popularity.

FINDINGS (claim | source | page date | accessed | read mode | confidence)
F1 | 21 categories, names only | https://helpx.adobe.com/stock/contributor/help/categories.html | 2026-06-11 | 2026-11-21 | summary | medium-high
F2 | Same 21 with descriptions, no IDs | https://helpx.adobe.com/stock/contributor/content-policies-guidelines/metadata/choose-right-category-content.html | 2026-06-11 | 2026-11-21 | summary | medium-high
F3 | AU locale table Category / Description / Best for; no numbers | https://helpx.adobe.com/au/stock/contributor/help/categories.html | 2026-09-02 | 2026-11-21 | summary | medium
F4 | CSV: "Enter the number of the category that best describes the content." Optional column; required = Filename, Title, Keywords | https://helpx.adobe.com/stock/contributor/manage-your-portfolio/csv-requirements-content.html | 2026-06-11 | 2026-11-21 | summary | medium
F5 | "Category: Choose the category that best describes the subject of the photo." under "Specify the required metadata" | https://helpx.adobe.com/stock/contributor/submit-your-content/submit-photos/submit-photos.html | 2026-06-11 | 2026-11-21 | summary | medium
F6 | Sensei suggests a category on upload; review and pick another from the drop-down if better | F1, F2 | 2026-06-11 | 2026-11-21 | summary | medium
F7 | Numbered list 1–21; "Abambo", Community Expert, 2018-11-29 | https://community.adobe.com/questions-38/what-are-the-category-numbers-for-csv-329049 | 2018-11-29 | 2026-11-21 | summary | low
F8 | Guidance (context, mood, intent; closest match; States of mind = abstract; Graphic resources = backgrounds, textures, symbols, patterns) | F1, F2 | 2026-06-11 | 2026-11-21 | summary | medium
F9 | Gen-AI guideline and submit pages: no category guidance | https://helpx.adobe.com/stock/contributor/submit-your-content/submit-generative-ai-content/generative-ai-content-guidelines.html ; https://helpx.adobe.com/stock/contributor/submit-your-content/submit-generative-ai-content/submit-generative-ai-content.html | 2026-06-11 | 2026-11-21 | summary | medium
F10 | Content submission requirements page: no mention of category | https://helpx.adobe.com/stock/contributor/content-policies-guidelines/content-policies/content-submission-requirements.html | 2026-06-12 | 2026-11-21 | summary | medium
F11 | Stock Search API CategoryTree IDs (e.g. 261, 289, 444) are buyer-side, NOT CSV codes | https://developer.adobe.com/stock/docs/api/17-categorytree | n/s | 2026-11-21 | summary | medium

CATEGORY LIST (names F1/F2 in official order; codes F7, UNVERIFIED)
| code | name |
|---|---|
| 1 | Animals |
| 2 | Buildings and architecture |
| 3 | Business |
| 4 | Drinks |
| 5 | The environment |
| 6 | States of mind |
| 7 | Food |
| 8 | Graphic resources |
| 9 | Hobbies and leisure |
| 10 | Industry |
| 11 | Landscape (F7: "Landscapes") |
| 12 | Lifestyle |
| 13 | People |
| 14 | Plants and flowers |
| 15 | Culture and religion |
| 16 | Science |
| 17 | Social issues |
| 18 | Sports |
| 19 | Technology |
| 20 | Transport |
| 21 | Travel |

CONTRADICTIONS AND GAPS
- C1: portal "required metadata" (F5) vs CSV optional column (F4); not resolved.
- G1: no official page publishes numeric codes. Checked: categories.html (US, AU), choose-right-category-content, csv-requirements-content, submit-photos, content-submission-requirements, two gen-AI pages, the community thread. Not checked: portal drop-down (sign-in), archived helpx.
- G2: "Landscape" vs "Landscapes".
- G3: no AI-specific category guidance after checking F9 pages.
- F7 is from 2018.

IMPLICATIONS
- O1: names → VERIFIED after raw-read check; codes stay UNVERIFIED until portal confirmation.
- O2: pick the category in the portal UI by name (or keep reviewed Sensei suggestion) — no code dependency.
- O3: leave CSV Category blank; meet the portal requirement at submit.
- O4 [I]: rule clarification if a rule set makes CSV Category mandatory.
- Mapping suggestion (opinion, not Adobe guidance): gradient/iridescent backgrounds → Graphic resources; surreal still life → States of mind or subject category; vertical farming → Industry or The environment; home energy → The environment or Technology; Mother's Day / Graduation (people-free) → Culture and religion or Lifestyle.

FACTS FOR REGISTER
F-?1 | PS-AGENCY-META-adobestock-CATEGORIES | 21 contributor categories named as above (helpx, updated 2026-06-11); codes 1–21 from a 2018 Community Expert post, matching the official order | F1, F2, F7 URLs | 180 d | UNVERIFIED (names pending raw read; codes pending portal confirmation)
F-?2 | PS-AGENCY-META-adobestock-CATEGORY-REQUIRED | Portal lists Category under required metadata for photos; Sensei pre-suggests; CSV column optional, takes a number | F5, F4 URLs | 90 d | UNVERIFIED (C1)
F-?3 | PS-AGENCY-META-adobestock-CATEGORY-GUIDANCE | No AI-specific guidance; choose by core subject/message; States of mind = abstract; Graphic resources = backgrounds/textures | F1, F2, F9 URLs | 90 d | UNVERIFIED

CRITERIA: 1 names ✓, codes partial · 2 ✓ (contradiction reported) · 3 ✓ (general guidance; AI-specific not found) · 4 ✓ (summary mode stated)
SELF-CHECK: P-RES§3 ✓ · L6 ✓ · scope ✓
=== END RESEARCH ===

=== QBATCH PS-MAIN-T-0022 ===
Q-?1 [S] How to confirm numeric codes before M-0002 relies on them? A) Principal reads portal drop-down; B) set category by name in the portal UI / reviewed Sensei suggestion; C) accept codes on raw read of the community post. Recommended A.
ANSWERED by ORCH-PS-MAIN (DR-0094): B — M-0002 uses Route W (web form) only (DR-0089 FND-6, DR-0091), so no CSV code is used; category is selected by name in the portal drop-down. Codes stay UNVERIFIED and are not relied on.
=== END QBATCH ===
