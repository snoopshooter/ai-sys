---
id: PS-MAIN-A-0016
title: Metadata — M-0001 final images (13) — Adobe Stock, Dreamstime, 123RF
task: PS-MAIN-T-0023 (r1–r2: PS-MAIN-T-0019)
revision: r4
rule set: RS-PS-07@1.0.0
risk: R2
stamp: K@1.0.0 DC-PS@1.0.0 L3@1.0.0 L4@1.1.0 L5@1.0.0 L6@1.1.0 DL-PS-2@1.0.0 P-EXEC@1.0.0 RS-CORE-02@1.0.0 RS-PS-07@1.0.0 + AM-0015, AM-0016
refs: r4: DR-0098 (Principal category decisions, A2 for T-0023); A1 audit projects/PS-MAIN/audits/PS-MAIN-T-0023__A1-audit__r1.md (PASS-WITH-MINORS); PS-MAIN-T-0023 brief; ANSWERS DR-0095, DR-0097; DR-0093, DR-0094; F-0125, F-0128 (VERIFIED); F-0126 (UNVERIFIED, not used); F-0127; r1–r2 refs: PS-MAIN-T-0019 brief; A1 audit projects/PS-MAIN/audits/PS-MAIN-T-0019__A1-audit__r1.md (PASS-WITH-MINORS); DR-0053, DR-0054, DR-0076, DR-0083, DR-0084, DR-0085; A-0011 r3; A-0014 r1; F-0008, F-0010, F-0013, F-0015, F-0016, F-0018, F-0019, F-0021, F-0104
status: SUBMITTED (not accepted; executor does not accept own work, K§2.4)
---

# PS-MAIN-A-0016 r4 — Metadata for M-0001 (13 final images)

> **WARNING — Adobe CSV is not ready to use as-is (DR-0085 Q-?4).** A-0001 r2 AD-10 gives Adobe's CSV **Filename limit as 30 characters**. All 13 real file names are **32–34 characters**; the Filename column keeps them unchanged (DL-PS-1§6.3, DR-0085). **The manifest must verify the limit before the CSV is used.** The keyword delimiter inside the Keywords cell is also unverified (see §2).

## 0 Change log

| Rev | Date | Change | Reason |
|---|---|---|---|
| r1 | 2026-11-20 | First submission. | T-0019 brief, DR-0085 |
| r2 | 2026-11-20 | A-1020: title "…with solar panels…" → "…with a solar panel…"; keyword #1 "solar panels" → "solar panel". | A1 FND-1 (one panel visible) |
| r2 | 2026-11-20 | Weak keywords dropped, not replaced: A-1014 "tropical", A-1017 "close-up", A-1022 "night", A-1025 "motion". | A1 FND-2 |
| r2 | 2026-11-20 | A-1009: "vertical" moved from #10 to last (#32). No other format or orientation words in that image's first 10 ("copy space" kept as a composition feature, as in every image). | A1 FND-3 |
| r2 | 2026-11-20 | CSV now written as UTF-8 without BOM, with LF line endings (r1 had CRLF). Content otherwise identical; checks re-run, 0 errors. | Orchestrator instruction |
| r3 | 2026-11-21 | **Adobe Stock Category added for all 13 images** (new §3A table; Adobe CSV r3 Category cells filled). One category **name** per image from F-0125 (VERIFIED), chosen per F-0128 (VERIFIED). **Portal drop-down name; not for CSV upload.** Numeric codes (F-0126, UNVERIFIED) are not used anywhere. | DR-0093 (Adobe portal requires Category), DR-0094 (Route W: pick by name), DR-0095, DR-0097; T-0023 brief |
| r3 | 2026-11-21 | Wording updated only where r2 said "Adobe Category blank" (§1 Adobe row, §2 Adobe category rows, §3 "Categories" bullet). §5 kept as the historical T-0019 r2 OUTPUT; new §6 is the T-0023 OUTPUT. | Consistency with the change above |
| r4 | 2026-11-21 | A-1019 Category Industry → **Plants and flowers** (§3A row 9 and CSV r4). Reason: the visible subject is a close-up lettuce leaf. | Principal decision DR-0098 (A1 T-0023 FND-2) |
| r4 | 2026-11-21 | A-1013 Category Culture and religion → **Lifestyle** (§3A row 5 and CSV r4). | Principal decision DR-0098 (A1 T-0023 FND-3) |
| r4 | 2026-11-21 | §2 Adobe CSV size corrected to the measured byte count of the r4 CSV: 5,529 bytes (r3 had kept r2's 5,339). | A1 T-0023 FND-1 |
| r4 | 2026-11-21 | Label section list below corrected (it named only §0, §1, §3A). | A1 T-0023 FND-4 |
| r4 | 2026-11-21 | §3A distribution line updated; §1 file name → r4 CSV; header and title → r4. | Consistency with the changes above |

**r4 note (DR-0098).** The Principal reviewed the T-0023 categories on 2026-11-21 (DR-0098, the A2 for T-0023 under AM-0015/AM-0016): A-1019 → Plants and flowers, A-1013 → Lifestyle; the other 11 names are approved as listed. r4 changes only those two Category values plus the A1 FND-1 and FND-4 corrections in the table above. Titles, descriptions, keywords, flags and every other CSV byte are identical to r3 (checked by script: each r4 CSV line equals its r3 line, apart from the Category cell of the A-1013 and A-1019 rows; 12/14 lines byte-identical, the 2 changed lines differ only in that cell). §6 is kept unchanged as the historical T-0023 r1 OUTPUT; its statements about A-1013 and A-1019 are superseded by §3A r4. **The r4 CSV must not be uploaded as a CSV:** its Category column holds category names, but Adobe's CSV Category column takes a number (F-0127 (b)); A1 T-0023 FND-5. M-0002 uses the portal web form (Route W, DR-0094).

Nothing else changed in r3: titles, descriptions, keywords, flags, limits, the §3 metadata table and every other CSV byte are identical to r2. Checked by script: each r3 CSV row equals its r2 row once the Category cell is emptied again (13/13). r2 → r1 differences are as listed above.
**About the Category label (DR-0095 Q-2):** the CSV Category cells hold only the bare name. The label "portal drop-down name; not for CSV upload" (in full or in part) appears only in this file — §0, §1, §2 (Adobe category-requirement row), §3 ("Categories" bullet), §3A and §6 — never in the CSV (r4 correction, A1 FND-4), because Adobe's CSV column takes a number (F-0127 (b)) and M-0002 uses the web form (Route W, DR-0094).
FND-4 and FND-5 (Notes; Filename limit; BOM, line endings and delimiter at the manifest dry run) stay open as manifest steps. FND-6 and FND-7 (Notes) were not actioned, as out of scope.

## 1 Delivery per agency (DR-0085)

| Agency | Delivery | File |
|---|---|---|
| Adobe Stock | CSV, headers **Filename, Title, Keywords, Category, Releases** — *headers from A-0001 r2 AD-10, not a separate register statement* (DR-0085 Q-?3). Releases left blank. **r3: Category holds the category NAME from §3A — portal drop-down name; not for CSV upload** (DR-0094, DR-0095). Enter it in the portal web form (Route W). | `PS-MAIN-A-0016__metadata-M-0001-adobestock__r4.csv` (r4; same structure as r3) |
| Dreamstime | **No CSV for the canary** (DR-0085 Q-?2). Web entry from the table in §3, including the AI statement in the description and category **"Illustrations and Clip Art / AI-generated"**. The column layout of the official "Image data" template is not in VERIFIED facts (F-0015). | — (this table) |
| 123RF | **No CSV.** *CSV format not verified — web-form entry (canary ≤ 10, F-0021).* Category **"AI Generated Images"** (F-0018). | — (this table) |

## 2 Limits and rules applied, with sources

All the facts below are VERIFIED in registers/FACTS.md (expiry 2027-02-12 for F-0008/0010/0013/0015/0018/0019; 2027-05-13 for F-0021). The statement wording comes from A-0001 r2 'facts for register'.

| Agency | Item | Limit or rule applied | Source | Applied as |
|---|---|---|---|---|
| Adobe | CSV encoding / size | .csv, UTF-8, ≤ 5,000 rows, ≤ 1 MB | F-0010 (PS-AGENCY-META-adobestock #1) | UTF-8 without BOM, LF line endings, 13 rows + header, 5,529 bytes (r4 CSV, measured) |
| Adobe | Title length | ≤ 70 characters | F-0010 #2 (C2) | max 69 (A-1013) |
| Adobe | Keyword count | ≤ 49 (titles page) vs ≤ 50 (CSV page), conflict C1 | F-0010 #3, #5 | ≤ 49, which meets both; actual 28–32 |
| Adobe | Keyword order | first 10 most important | F-0010 #5 | subject, then key concept/use and copy space in the first 10 |
| Adobe | Language | one language, matching the account | F-0010 #6 | English (DL-PS-2§2.4, profile) |
| Adobe | AI flag | "Created using generative AI tools" checkbox required; the CSV template has no AI column | F-0008 #2, F-0010 #4 | **not in CSV — set at upload (manifest step)** |
| Adobe | Titles | omit "generative AI" and prompt parameters | F-0008 #8 | checked by script: no "AI", tool or prompt terms in any title |
| Adobe | Names / IP | no artist, real-person or fictional-character names, copyrighted works, government agencies or third-party IP in titles/keywords | F-0008 #5 | none (script blocklist + manual review) |
| Adobe | Fictional people/property checkbox | only when such content appears | F-0008 #3 | **not set** — no people or property in any image (the A-1020 model house is a generic model, not real property) |
| Adobe | Asset type | photorealistic AI submitted as Photos | F-0008 #13 | **Photos** for all 13 (all photorealistic) — set at upload, not in CSV |
| Adobe | CSV columns | Filename (≤ 30), Title, Keywords, Category (number, optional), Releases (≤ 30, optional) | A-0001 r2 AD-10 — **not a separate register statement** (DR-0085) | used as headers; Releases blank; r3: Category holds a name (see next rows) |
| Adobe | Category names | 21 contributor category names | F-0125 (VERIFIED, expires 2027-05-20) | one name per image, spelled exactly (§3A) |
| Adobe | Category requirement | portal: required metadata; CSV: optional, takes a number | F-0127 (VERIFIED, expires 2027-02-19) | name chosen in the portal drop-down (Route W, DR-0094); **not for CSV upload** |
| Adobe | Category guidance | closest match to the core subject or message; States of mind = abstract concepts; Graphic resources = backgrounds, textures, symbols | F-0128 (VERIFIED, expires 2027-02-19) | applied per image (§3A) |
| Adobe | Category code list | — | F-0126 **UNVERIFIED** — not used (DR-0094) | no codes anywhere |
| Adobe | Filename length | ≤ 30 | AD-10 only — **NOT VERIFIED as a register statement** | **names are 32–34; verify before use (DR-0085 Q-?4)** |
| Adobe | Keyword delimiter inside the Keywords cell | — | **NOT VERIFIED** (not stated in F-0010 or AD-10) | comma + space inside a quoted cell; **verify at the manifest step** |
| Dreamstime | AI statement | description must state the image is AI-generated (title or description per admin, C6) | F-0013 #3, #6 | every description ends with "AI-generated image." (satisfies both readings) |
| Dreamstime | Category | "Illustrations and Clip Art / AI-generated" mandatory | F-0013 #4 | first category field for all 13; the other two category fields (DT-4) are not verified and left blank |
| Dreamstime | AI people | no AI-generated people | F-0013 #7 (C5) | no people, faces or body parts in any image (checked visually) |
| Dreamstime | Language | title and description in English (2020 source) | F-0015 #1 | English |
| Dreamstime | Title length / keyword count | — | **NOT FOUND** (A-0001 r2 G1) | shared title (≤ 70) and keyword set (≤ 49) reused; no Dreamstime-specific limit applied |
| Dreamstime | CSV format | "Image data" and "MR data" templates; no AI field | F-0015 #2 — **column layout NOT VERIFIED** | no CSV (DR-0085) |
| 123RF | AI category | AI content only in "AI Generated Images" | F-0018 #2 | category for all 13 |
| 123RF | Image content | no company or product names, brands, **dates** or trademarked designs | F-0018 #7 | no dates or years in any title, description or keyword (script check for 19xx/20xx) |
| 123RF | Tags | must not name real places/property, real people or brands | F-0019 #1 | none |
| 123RF | Descriptions / keywords | no copyrighted keywords or camera brand | F-0019 #2 | none |
| 123RF | Upload route | web form best for < 10 files; FTP for large numbers | F-0021 | web-form entry for the canary |
| 123RF | Title / description length, keyword count, CSV format | — | **NOT FOUND** (A-0001 r2 G3) | shared title (≤ 70) and keyword set (≤ 49) reused; description = shared description |

## 3 Metadata table (one shared visible-only set per image)

How to use it:
- **Title**: the same for all three agencies.
- **Description** (with the AI statement): Dreamstime and 123RF. Adobe's verified CSV has no description column.
- **Keywords**: the same set for all three, in relevance order.
- **Flags for all 13**: AI-generated = yes (Adobe checkbox at upload; Dreamstime and 123RF via category and description). People = no. Property = no. Editorial = no (DL-PS-2§4.1). Adobe asset type = Photos.
- **Categories**: Adobe per §3A (r3; portal drop-down name); Dreamstime "Illustrations and Clip Art / AI-generated"; 123RF "AI Generated Images".

| # | File (Filename) | Shot | Title (shared; chars) | Description (Dreamstime + 123RF) | Keywords (n; first 10 = most important) |
|---|---|---|---|---|---|
| 1 | PS-MAIN-A-1008_mom-s08-vv1-i1.jpg (33 chars) | MOM-S08 | Single pink ranunculus flower on sage green linen with copy space (65) | Top-down view of a single pink ranunculus flower near the left edge of a wrinkled sage green linen cloth, with a large empty textured area on the right for text. AI-generated image. | (29) ranunculus, pink flower, flat lay, copy space, linen, mother's day, sage green, top view, single flower, minimal, background, textile, fabric, texture, floral, spring, petals, blossom, pastel, soft, delicate, greeting card, empty space, card template, calm, natural, wrinkled, blank, botanical |
| 2 | PS-MAIN-A-1009_mom-s15-vv1-i1.jpg (33 chars) | MOM-S15 | Pink peonies in a pink ceramic pitcher against a pink wall (58) | Bouquet of pink peony flowers and buds in a plain pink ceramic pitcher on a pink table against a pink wall, monochrome styling with empty wall space above. AI-generated image. | (32) peonies, pink, bouquet, pitcher, monochrome, mother's day, flowers, copy space, pink background, peony, floral, blooms, buds, ceramic, jug, vase, table, wall, spring, still life, arrangement, gift, celebration, fresh flowers, petals, interior, pastel, tonal, greeting card, romantic, soft, vertical |
| 3 | PS-MAIN-A-1011_grad-s04-vv1-i1.jpg (34 chars) | GRAD-S04 | Graduation cap on a white piggy bank, education savings concept (63) | Navy blue graduation cap with tassel resting on a plain white ceramic piggy bank on a pale blue surface, with soft light and empty space on the left. AI-generated image. | (32) graduation cap, piggy bank, education savings, college fund, tuition, mortarboard, saving money, graduation, finance, copy space, education, savings, student loan, investment, future, planning, school, university, ceramic, tassel, budget, money box, scholarship, academic, achievement, financial planning, concept, blue, white, cost of education, degree, still life |
| 4 | PS-MAIN-A-1012_grad-s08-vv1-i1.jpg (34 chars) | GRAD-S08 | Black graduation cap floating against a dark grey background (60) | Black graduation cap with a black tassel suspended in the air, front view, on a plain dark grey studio background with empty space on the right. AI-generated image. | (29) graduation cap, mortarboard, graduation, floating, black, grey background, copy space, education, tassel, academic, ceremony, university, college, school, degree, achievement, success, graduate, studio shot, minimal, dark, banner, hat, commencement, levitation, formal, single object, academic cap, milestone |
| 5 | PS-MAIN-A-1013_grad-s11-vv1-i1.jpg (34 chars) | GRAD-S11 | Gold tassel hanging on a twisted cord against a dark brown background (69) | Close-up of a shiny gold tassel with a knotted head hanging from a twisted cord, lit from the side against a mottled dark brown background with empty space on the left. AI-generated image. | (29) tassel, gold, dark background, copy space, graduation, cord, knot, threads, elegant, luxury, golden, brown, decoration, ornament, fringe, textile, hanging, vertical, dramatic lighting, close-up, accessory, academic, celebration, achievement, decor, texture, shiny, minimal, still life |
| 6 | PS-MAIN-A-1014_sur-s02-vv1-i1.jpg (33 chars) | SUR-S02 | Surreal orange half with a kiwi interior on a teal background (61) | Surreal fruit: an orange cut in half showing kiwi flesh with black seeds inside the peel, on a teal backdrop under hard light with a sharp shadow and empty space on the right. AI-generated image. | (31) surreal, orange, kiwi, fruit, hybrid, teal background, copy space, creative, concept, food, citrus, cut in half, fresh, juicy, colorful, imagination, unusual, surprise, healthy eating, vitamins, still life, hard light, shadow, green, vibrant, minimal, cross section, fusion, quirky, playful, summer |
| 7 | PS-MAIN-A-1016_sur-s09-vv1-i1.jpg (33 chars) | SUR-S09 | Green pear wearing a knitted scarf on a concrete plinth (55) | A green pear wearing a small knitted scarf in orange, mustard and cream stripes, standing on a round concrete plinth against a sage green background with empty space on the right. AI-generated image. | (31) pear, scarf, knitted, autumn, cozy, funny, plinth, copy space, sage green, winter, fruit, warm, cold weather, humor, cute, creative, concept, podium, concrete, minimal, still life, playful, whimsical, knitwear, season, comfort, quirky, food, green, pedestal, fall |
| 8 | PS-MAIN-A-1017_farm-s05-vv1-i1.jpg (34 chars) | FARM-S05 | Microgreens growing in a dark tray on a wooden shelf (52) | Side view of fresh green microgreens growing in soil in a plain dark plastic tray on a light wooden shelf, with a cream wall and empty space above. AI-generated image. | (28) microgreens, sprouts, seedlings, growing tray, indoor farming, urban farming, copy space, shelf, fresh, green, soil, sustainable food, home growing, plants, vertical farming, healthy, gardening, cultivation, agriculture, young plants, leaves, nutrition, eco, sustainability, horticulture, growth, banner, wooden shelf |
| 9 | PS-MAIN-A-1019_farm-s14-vv1-i1.jpg (34 chars) | FARM-S14 | Lettuce leaf with water droplets under pink grow lights (55) | Macro of a fresh lettuce leaf edge covered in water droplets, lit by pink grow lights, with a blurred dark blue and pink background and empty space at the top left. AI-generated image. | (30) lettuce, water droplets, grow light, indoor farming, vertical farming, pink light, macro, leaf, fresh, copy space, agriculture, technology, agritech, green, vegetable, salad, sustainable food, urban farming, controlled environment, bokeh, close-up, moisture, wet, plant, greens, futuristic, innovation, cultivation, food production, square |
| 10 | PS-MAIN-A-1020_home-s06-vv1-i1.jpg (34 chars) | HOME-S06 | White model house with a solar panel on a wooden desk (53) | Small white model house with a solar panel on its roof standing on a wooden desk, with potted plants by a bright window in the soft-focus background and empty space on the left. AI-generated image. | (30) solar panel, model house, renewable energy, home energy, solar energy, sustainable home, copy space, desk, green energy, clean energy, house, eco friendly, energy efficiency, real estate, mortgage, home improvement, photovoltaic, sustainability, electricity, power, investment, wooden table, interior, plants, sunlight, window, environment, energy transition, savings, concept |
| 11 | PS-MAIN-A-1022_home-s13-vv1-i1.jpg (34 chars) | HOME-S13 | Glowing frosted globe light bulb hanging on a black cord (56) | A single frosted globe light bulb glowing warm white in a plain matte black holder, hanging from a black cord against a dark background with empty space above. AI-generated image. | (29) light bulb, glowing, pendant light, dark background, idea, copy space, frosted, globe bulb, black cord, minimal, energy efficiency, electricity, lighting, lamp, inspiration, creativity, innovation, warm light, interior design, hanging, square, single, illumination, power, energy, solution, bright, simple, home lighting |
| 12 | PS-MAIN-A-1025_bg-s11-vv1-i1.jpg (32 chars) | BG-S11 | Soap bubble with swirling iridescent colors on a black background (65) | Close-up of a round soap bubble whose thin film shows swirling iridescent blue, purple, orange and yellow colors against a black background. AI-generated image. | (29) soap bubble, iridescent, swirl, abstract, black background, colorful, thin film, background, rainbow, holographic, texture, pattern, sphere, marble, psychedelic, vibrant, macro, round, fluid, liquid, purple, blue, gradient, wallpaper, cosmic, interference, physics, science, square |
| 13 | PS-MAIN-A-1026_bg-s13-vv1-i1.jpg (32 chars) | BG-S13 | Warm bokeh lights on a dark plum background with copy space (59) | Large out-of-focus warm white and peach bokeh circles in the upper right corner of a dark plum background, with empty space at the bottom left. AI-generated image. | (30) bokeh, background, abstract, plum, dark, copy space, lights, defocused, festive, blurred, circles, warm, glow, celebration, holiday, party, purple, night, sparkle, elegant, vertical, wallpaper, soft, golden, light, evening, magical, luxury, backdrop, banner |

## 3A Adobe Stock Category (r3; T-0023 — rows 5 and 9 changed in r4 per DR-0098)

**Category = portal drop-down name; not for CSV upload.** The names are from F-0125 (VERIFIED) and spelled exactly as listed there. Each was chosen under F-0128 (VERIFIED): the closest match to the image's core subject or message (context, mood, intent; theme, not popularity), with States of mind for abstract concepts and Graphic resources for backgrounds, textures and symbols. Every image was viewed by the executor (§6 known limitations).

| # | File | Category (portal drop-down name; not for CSV upload) | Reason (image → guidance) |
|---|---|---|---|
| 1 | PS-MAIN-A-1008_mom-s08-vv1-i1.jpg | Plants and flowers | The core subject is one pink ranunculus flower on linen. The flower is the visible subject (F-0128 core subject); Mother's Day is a use, not the subject. |
| 2 | PS-MAIN-A-1009_mom-s15-vv1-i1.jpg | Plants and flowers | The core subject is a bouquet of pink peonies in a pitcher. The flowers fill the frame (F-0128 core subject). |
| 3 | PS-MAIN-A-1011_grad-s04-vv1-i1.jpg | Business | A graduation cap on a piggy bank: the core message is education savings / finance (title "education savings concept"; F-0128 core message). |
| 4 | PS-MAIN-A-1012_grad-s08-vv1-i1.jpg | Culture and religion | The core subject is a graduation cap, the symbol of the academic graduation ceremony. The message is the ceremonial milestone (F-0128 core message, closest match). |
| 5 | PS-MAIN-A-1013_grad-s11-vv1-i1.jpg | Lifestyle | r4: Principal decision DR-0098 (A1 FND-3: the image shows a generic gold tassel, so a graduation-ceremony reason does not rest on visible content). r3 had Culture and religion. |
| 6 | PS-MAIN-A-1014_sur-s02-vv1-i1.jpg | Food | The core subject is fruit: an orange half with kiwi flesh, fresh and juicy. The surreal twist is styling, but the subject remains food (F-0128 core subject). |
| 7 | PS-MAIN-A-1016_sur-s09-vv1-i1.jpg | States of mind | The pear is only a prop wearing a knitted scarf. The message is an abstract seasonal mood (cozy, cold weather, humour), so it goes under States of mind (F-0128). |
| 8 | PS-MAIN-A-1017_farm-s05-vv1-i1.jpg | Plants and flowers | The core subject is young microgreen plants growing in soil in a home tray. The visible subject is living plants, at home scale rather than industrial (F-0128 core subject). |
| 9 | PS-MAIN-A-1019_farm-s14-vv1-i1.jpg | Plants and flowers | r4: the visible subject is a close-up lettuce leaf (F-0128 core subject; consistent with A-1017). Principal decision DR-0098 (A1 FND-2). r3 had Industry. |
| 10 | PS-MAIN-A-1020_home-s06-vv1-i1.jpg | The environment | A model house with a solar panel: the core message is renewable home energy and sustainability (keywords renewable energy, clean energy, sustainability; F-0128 core message). |
| 11 | PS-MAIN-A-1022_home-s13-vv1-i1.jpg | States of mind | A single glowing bulb on a dark ground, the classic "idea / inspiration" metaphor (keyword #5 "idea"). An abstract concept goes under States of mind (F-0128). |
| 12 | PS-MAIN-A-1025_bg-s11-vv1-i1.jpg | Graphic resources | An abstract iridescent soap-bubble swirl, used as a background, texture or pattern (keywords abstract, background, texture, pattern, wallpaper). Graphic resources per F-0128. |
| 13 | PS-MAIN-A-1026_bg-s13-vv1-i1.jpg | Graphic resources | Defocused bokeh lights on a dark plum backdrop with copy space, i.e. a background (keywords background, backdrop, wallpaper). Graphic resources per F-0128. |

Distribution (r4): Plants and flowers 4 · Graphic resources 2 · States of mind 2 · Business 1 · Culture and religion 1 · Food 1 · Lifestyle 1 · The environment 1.

## 4 Keyword relevance spot check (RS-PS-07§4.1; 10 images)

Executor self-check. It is not a substitute for the A1 check. I compared each keyword list against the image I viewed (view copy; quadrants for A-1017 and A-1020).

| Image | Result | Notes |
|---|---|---|
| A-1008 | pass | All terms visible or concept/use (mother's day, greeting card, card template). |
| A-1009 | pass | "jug", "vase" are synonyms for the visible pitcher. r2: "vertical" moved to last place (A1 FND-3). |
| A-1011 | pass | Finance terms (college fund, tuition, student loan) are the shot's concept (A-0011 GRAD-S04 "education-savings concept"). No coins or currency are shown, and none are claimed. |
| A-1012 | pass | "floating", "levitation" are visible (A-0014: no support). "diploma" dropped (not visible). |
| A-1013 | pass | "graduation", "academic" are concept/use (GRAD-S11). The object is a generic tassel. "silk" dropped (material not verifiable). |
| A-1014 | pass | "hybrid", "surreal" describe the visible impossible fruit. "genetic modification" dropped (implies a claim). |
| A-1016 | pass | "wool" dropped (fibre not verifiable). Season words are concept. |
| A-1017 | pass | "organic" dropped (not verifiable). "vertical farming" is theme concept/use (DR-0054), ranked low. |
| A-1019 | pass | "hydroponic" dropped (not visible). "grow light" is visible (light bar with point sources over the plant). |
| A-1020 | pass | r2: singular "solar panel" (one panel visible, A1 FND-1). Bookshelf spines are blurred with no text (q2 checked). "mortgage", "real estate" are concept/use. |

The other three were reviewed the same way. A-1022: "LED" deliberately not used, because the bulb type is not determinable; "energy efficiency" kept as concept/use only. A-1025: the window reflection is not mentioned. A-1026: no named holiday.

## 5 OUTPUT (historical — T-0019 r2, unchanged)

=== OUTPUT PS-MAIN-T-0019 r2 ===
from: EXEC (executor subagent)   to: ORCH-PS-MAIN
project: PS-MAIN   risk: R2
stamp: K@1.0.0 DC-PS@1.0.0 DL-PS-2@1.0.0 L3@1.0.0 L4@1.1.0 L5@1.0.0 L6@1.1.0 P-EXEC@1.0.0 RS-CORE-02@1.0.0 RS-PS-07@1.0.0 + AM-0015
refs: brief PS-MAIN-T-0019; ANSWERS DR-0085; A1 audit T-0019 r1 (PASS-WITH-MINORS); A-0011 r3; A-0014 r1
deliverable:
 - projects/PS-MAIN/outputs/PS-MAIN-A-0016__metadata-M-0001__r2.md (this file: delivery, limits table, metadata table, spot check, OUTPUT)
 - projects/PS-MAIN/outputs/PS-MAIN-A-0016__metadata-M-0001-adobestock__r2.csv (UTF-8 without BOM, LF line endings, header + 13 rows, 5 columns each, 5,339 bytes)
 - No Dreamstime or 123RF CSV, per DR-0085 Q-?1/Q-?2 (A).
criteria:
 1 ✓ (with the flags below)
   - Complete metadata: all 13 images have title, description, keywords, categories and flags (§3).
   - Limits: titles 52–69 characters (≤ 70, F-0010). Keywords 28–32 (≤ 49, F-0010), checked by script.
   - Zero trademarks or names: script blocklist (years, "AI", tool names, sample brands, named holidays other than the brief's allowed season word) plus manual review. 0 hits.
   - Spot check of 10 passes (§4).
   - AI flag per FACTS (Adobe checkbox at upload, F-0008/F-0010; Dreamstime description + category, F-0013; 123RF category, F-0018).
   - CSV matches the verified elements of the format (UTF-8, row/size limits, title/keyword limits, no AI column; headers from AD-10 per DR-0085). **Unverified elements are flagged in §2: Filename ≤ 30 vs names of 32–34; keyword delimiter.**
 2 ✓ §2 lists every limit applied with its fact/statement. Unverified or not-found items are marked NOT VERIFIED / NOT FOUND: Adobe category codes, Filename limit, keyword delimiter; Dreamstime CSV layout and limits; 123RF CSV and limits.
decisions taken (with citations):
 - One shared title, description and keyword set per image (ANSWERS DR-0085). Titles are within Adobe's 70, the tightest verified limit. Keywords stay ≤ 49, which meets both C1 readings.
 - The AI statement "AI-generated image." goes at the end of every description. This meets Dreamstime under both C6 readings (F-0013 #3, #6) and keeps "AI" out of titles (F-0008 #8). Adobe's verified CSV has no description column, so it is not affected.
 - Common subject names (ranunculus, peony, orange, kiwi, pear, lettuce, microgreens) come from the shot-list subject (A-0011 r3) plus visual consistency confirmed in A-0014 r1 and my own viewing. They are not botanical identifications of a real specimen (DL-PS-2§2.5 — derived; flagged for A1).
 - Concept/use keywords (Mother's Day, graduation, education savings, mortgage, vertical farming, energy efficiency, idea) are allowed by DL-PS-2§2.2 ("concept or use"). They are ranked after visible terms where they are not the main concept. No years or dates anywhere (brief; F-0018 #7).
 - Unverifiable material and technology terms were removed: silk, wool, LED for the bulb, organic, hydroponic (DL-PS-2§2.5, L6§4.1).
 - Adobe asset type Photos for all 13 (F-0008 #13). Fictional people/property checkbox not set (F-0008 #3; none present).
 - The Filename column keeps the real names (DL-PS-1§6.3, DR-0085 Q-?4).
facts used: F-0008 (VERIFIED), F-0010 (VERIFIED), F-0013 (VERIFIED), F-0015 (VERIFIED), F-0016 (VERIFIED; T6-38 context only), F-0018 (VERIFIED), F-0019 (VERIFIED), F-0021 (VERIFIED). F-0104 (UNVERIFIED) not relied on; metadata is not embedded in the files, which stay byte-identical. new facts found: none.
self-check (re-run for r2: lengths, counts, blocklist, duplicates, CSV structure, BOM/line endings): rule set ✓ · L6 ✓ (no IP, names, people or prohibited content; AI disclosed; no unverifiable claims) · scope ✓ (only the two files DR-0085 names were written; images untouched; no network; no commits)
known limitations:
 - **Adobe CSV not usable until the manifest verifies the Filename limit** (AD-10: 30; names: 32–34) **and the Keywords-cell delimiter.**
 - Adobe CSV headers come from AD-10, not a register statement (DR-0085).
 - No Dreamstime or 123RF numeric limits exist in FACTS, so the shared set is used unchanged.
 - Dreamstime's second and third category fields are not set (not verified).
 - I viewed images through the __view copies (same pixels, downscaled) plus quadrants for A-1017 and A-1020; I did not open the full-resolution originals.
 - The spot check is my own; A1 must repeat it independently.
suggestions (out of scope):
 - A P-RES refresh of the Adobe CSV page to put the column set, Filename limit and keyword delimiter into a register statement.
 - Obtain Dreamstime's official "Image data" template for later batches.
 - An upload alias scheme (e.g. A-ID only) if the 30-character limit is confirmed; that would need a decision, because DL-PS-1§6.3 keeps names unchanged.
amendment proposals: none
=== END OUTPUT ===

## 6 OUTPUT (T-0023)

=== OUTPUT PS-MAIN-T-0023 r1 ===
from: EXEC (executor subagent)   to: ORCH-PS-MAIN
project: PS-MAIN   risk: R2
stamp: K@1.0.0 DC-PS@1.0.0 L3@1.0.0 L4@1.1.0 L5@1.0.0 L6@1.1.0 DL-PS-2@1.0.0 P-EXEC@1.0.0 RS-CORE-02@1.0.0 RS-PS-07@1.0.0 + AM-0015, AM-0016
refs: brief PS-MAIN-T-0023; RECEIPT + QBATCH T-0023; ANSWERS DR-0095, DR-0097; DR-0093, DR-0094; F-0125, F-0127, F-0128
deliverable:
 - projects/PS-MAIN/outputs/PS-MAIN-A-0016__metadata-M-0001__r3.md (this file: r2 content, plus §0 r3 notes, §3A Category table and this OUTPUT)
 - projects/PS-MAIN/outputs/PS-MAIN-A-0016__metadata-M-0001-adobestock__r3.csv (UTF-8 without BOM, LF line endings, header plus 13 rows, 5 columns; the Category cell holds the bare name, per DR-0095 Q-2)
criteria:
 1 ✓ All 13 KEEP images have exactly one category name (§3A). A script checked each CSV name against the F-0125 list by exact string match: 13/13 match, 0 outside the list.
 2 ✓ Every §3A row names the image's core subject or message as seen in the image and cites F-0128 (the A-0019 F8 guidance, registered VERIFIED).
 3 ✓ Titles and keywords are byte-identical to r2. Script check: (a) Title and Keywords cells match r2 byte for byte, 13/13; (b) each r3 CSV line, with the Category cell emptied again, equals its r2 line byte for byte, 13/13; header unchanged. The md §3 metadata table is unchanged.
 4 ✓ No numeric category codes: CSV Category cells contain no digits (script); F-0126 codes are not reproduced in either file.
decisions taken (with citations):
 - Facts used are F-0125 and F-0128, not A-0019 directly (DR-0095, DR-0097). Category is chosen by name for the portal drop-down (Route W, DR-0094; F-0127 (a)).
 - The CSV Category holds the bare name; the "portal drop-down name; not for CSV upload" label appears only in this .md (DR-0095 Q-2). F-0127 (b) says the CSV column takes a number, so the r3 CSV is not an upload file for Category.
 - Conceptual shots are classed by core message (A-1011 Business, A-1019 Industry, A-1020 The environment). Abstract-concept shots go to States of mind (A-1016, A-1022) and backgrounds to Graphic resources (A-1025, A-1026). All per F-0128.
 - The surreal fruit A-1014 stays under Food because the fruit is still the visible subject. The anthropomorphic pear A-1016 goes under States of mind because the fruit is a prop for a mood (F-0128 core subject vs message).
 - Wording outside §3A changed only where r2 said "Adobe Category blank" (§0 note).
facts used: F-0125 (VERIFIED), F-0127 (VERIFIED), F-0128 (VERIFIED); F-0126 (UNVERIFIED), not used. The r1–r2 facts are unchanged (see §5).   new facts found: none
self-check: rule set ✓ (RS-PS-07§2.1 categories; §4.1 no names or trademarks added, nothing else changed) · L6 ✓ (no IP, names or claims added) · scope ✓ (only the two brief-named files were written; no governance/registers edits; no commits; no network)
known limitations:
 - These choices are my judgment under F-0128. The registered facts hold category names only, without Adobe's per-category descriptions, so "closest match" was judged from the names. Borderline cases, with the next-best alternative, for A1 and the Principal:
   - A-1012 and A-1013: Culture and religion vs Lifestyle / States of mind. Graduation is a secular ceremony; A-1013 is a generic tassel.
   - A-1014: Food vs States of mind.
   - A-1016: States of mind vs Food.
   - A-1017: Plants and flowers vs Food / Industry.
   - A-1019: Industry vs Technology.
   - A-1020: The environment vs Technology.
   - A-1022: States of mind vs Technology.
 - I viewed the downscaled __view review copies in /tmp/curation/M-0001/ for all 13 images. I did not open the full-resolution 03-final files; category choice does not depend on fine detail.
 - Adobe Sensei may pre-suggest a different category at upload (F-0127 (a)). The manifest decides whether §3A overrides it.
 - F-0127 and F-0128 expire on 2027-02-19 and must still be valid at submission (L6§5.3).
 - The r2 open items remain: the Filename limit and Keywords delimiter (WARNING at top; FND-4/FND-5).
suggestions (out of scope): M-0002 r4 should copy §3A names verbatim into the portal drop-down step and STOP if a name is absent from the drop-down.
amendment proposals: none
=== END OUTPUT ===
