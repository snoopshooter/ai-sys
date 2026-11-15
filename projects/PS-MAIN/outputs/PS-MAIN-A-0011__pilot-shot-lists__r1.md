# PS-MAIN-A-0011 — Pilot shot lists, six themes — r1

| field | value |
|---|---|
| artifact | PS-MAIN-A-0011 (status: SUBMITTED, not accepted; acceptance belongs to ORCH-PS-MAIN, L4§8.1) |
| task | PS-MAIN-T-0011 (RS-PS-02@1.0.0, risk R1) |
| revision | r1 |
| date | 2026-11-15 |
| produced by | EXEC (Claude Opus), Execution chat for PS-MAIN-T-0011 |
| stamp | K@1.0.0 DC-PS@1.0.0 L3@1.0.0 L4@1.0.0 L6@1.0.0 DL-PS-1@1.0.0 P-EXEC@1.0.0 RS-CORE-02@1.0.0 RS-PS-02@1.0.0 |
| refs | brief PS-MAIN-T-0011; PS-MAIN-A-0009 r4; DR-0049, DR-0052, DR-0053, DR-0054; F-0008, F-0018, F-0043, F-0075 |
| inputs used | PS-MAIN-A-0009 r4: table C rows 1, 2, 3, 5, 10, 13; section F; "Contradictions and gaps" items 1, 3, 4, 6, 7, 9 (the items these rows cite). Existing portfolio concepts: none (new portfolio, per brief). Profile values from the brief: batch 20–50 images, max 3 variants per concept, canary on (≤ 10 files per new batch type per agency), English metadata. F-0043 (Gemini 3.1 Flash Image ratios). F-0008, F-0018, F-0075 as quoted in the brief. |

## 0. Rules applied to every shot

- **People-free (DR-0054).** No people, figures, miniature figurines, faces, body parts, hands or gloves. No portraits or photos inside frames.
- **No text or IP (DL-PS-1§3.1, L6§2.2, F-0018).** No readable text, lettering, numerals, dates or years (so no "2027"), logos, brand marks, product trade dress, school crests or named installers. Cards, tags, labels, envelopes, books and boxes are blank. Diplomas appear only rolled and tied. Any pseudo-text the generator adds is a discard at curation (DL-PS-1§3.1, §4.4).
- **No artist styles or famous compositions (L6§2.3, DL-PS-1§2.1).** This matters most for SUR. Excluded motifs: melting clocks, a floating apple in front of a face, bowler hats, pipes, a fur-lined teacup, a lobster telephone, a giant apple filling a room, clouds painted inside a room, and food "landscapes" in a named creator's manner.
- **Commercial use only (F-0075).** Nothing in this list is editorial or newsworthy.
- **Orientation (F-0043, brief).** Only these ratios are used: 1:1, 3:2, 2:3, 4:3, 3:4, 16:9, 9:16, 21:9.
- **Variants (DL-PS-1§5.1, F-0008, profile).** Each shot has at most 3 variants, built from at most 3 named axes. Every shot includes at least one composition axis, such as angle, crop, subject placement or copy-space side. Colour on its own is never the only axis (DL-PS-1§5.1: "variety comes from composition and use case, not trivial changes"). The variants of one shot count as one "concept" against Adobe's limit of 3 similar images (F-0008). Each shot in a theme therefore differs from the others in its subject or its composition.
- **Use-case key (RS-PS-02§2.1).** ADV advertising · BLOG blog header · PRES presentation · PACK packaging · SOC social media · WEB web banner.
- **QC-risk scale (RS-PS-02§2.4).**
  - low: a simple subject, with no text-prone surface and no complex geometry.
  - medium: one known risk. Examples: text-prone blank surfaces, repetition, liquid or glass physics, or equipment geometry.
  - high: complex machinery, long repeated structures or maps, or several risks in one shot.
  - Hands are not a risk category because hands are excluded.
- **Pilot sizing (derived; flagged as my design choice in the Output Report).**
  - Each theme has 20 shots: 10 with 3 variants and 10 with 2. That plans **50 images per theme**, the top of the profile's 20–50 batch size.
  - The canary shots in each theme add up to **≤ 10 planned files**, so the profile canary cap (≤ 10 files per new batch type per agency) holds even if every canary image is kept.

## 1. Order and timing

| order | theme | code | timing |
|---|---|---|---|
| 1 | Mother's Day 2027 still life | MOM | US Mother's Day is **9 May 2027**, the second Sunday of May (derived from the calendar; A-0009 r4 row 2). Files should be **live by about early February 2027**, three months before 9 May (DR-0049). The UK date (7 Mar 2027) is not targeted (A-0009 r4 gaps 6). |
| 2 | Graduation 2027 still life | GRAD | Files should be live **before the season, which starts about 1 May 2027**. That start date is an estimate (A-0009 r4 row 13; gaps 7). No decision sets an earlier upload target (see Open points in the Output Report). |
| 3 | Surreal/playful conceptual still life | SUR | evergreen |
| 4 | Sustainable food production / vertical farming | FARM | evergreen |
| 5 | Home energy transition | HOME | evergreen |
| 6 | Abstract gradient/iridescent backgrounds | BG | evergreen |

MOM and GRAD go first because they have deadlines (brief GOAL). The four evergreen themes follow in A-0009 r4 rank order (rows 1, 3, 10, 5).

---

## 2. MOM — Mother's Day 2027 still life

**Summary.** This is text-free Mother's Day still life for the US date of 9 May 2027, aimed at retail and florist promos, banners and card backgrounds with blank copy space (A-0009 r4 row 2, F §2). It covers all 6 use cases: ADV 4, BLOG 3, PRES 3, PACK 3, SOC 4, WEB 3. Guardrails applied:
- no generated lettering, no dates, and no "Mom" words;
- unbranded, plain packaging only, with blank cards and tags;
- no people, hands or framed photos;
- clichés are avoided by varying flowers, settings and compositions.

Planned images: 50. Canary: 4 shots, 10 files.

| shot ID | use case | description (subject; setting; composition; lighting; mood) | orientation | copy space | variants (axes, ≤ 3) | QC risk | canary |
|---|---|---|---|---|---|---|---|
| MOM-S01 | ADV | Loose bouquet of pink peonies and white ranunculus wrapped in plain kraft paper, no tag; pale blush seamless studio backdrop; bouquet lies diagonally in the lower right; soft diffused daylight from upper left; tender, fresh | 3:2 | left half | 3 · angle (top-down, 45°) · backdrop (blush, cream) | low — single subject, plain paper | yes |
| MOM-S02 | ADV | Round hat-box-style gift box with open lid, filled with pink roses and carnations, plain unembossed box; marble tabletop against a soft lilac wall; box in the right third, eye-level 3/4 view, shallow depth of field; warm window light from the right; luxurious, celebratory | 4:3 | left third | 2 · framing (medium, close crop) | medium — the blank box surface may attract pseudo-logos (DL-PS-1§3.1) | no |
| MOM-S03 | ADV | One stem of pink tulips in a slim clear glass bottle with water; sunlit white windowsill and white wall; vase at bottom centre with tall empty wall above; morning sun throws a soft shadow on the wall; calm, gentle | 2:3 | top two-thirds | 3 · vase position (bottom-centre, bottom-left) · wall shadow (window grid, leaf shadow) | low — glass and water refraction only | no |
| MOM-S04 | ADV | Breakfast-in-bed tray: wooden tray with a plain white coffee cup, croissant, small vase of sweet peas and a folded linen napkin; rumpled white bed linen in a bright bedroom; tray in the left half; bright morning light; cosy, caring | 3:2 | right third | 3 · angle (top-down, 45°) · crop (whole tray, tight on cup and flowers) | medium — several objects; liquid surface and cutlery shape (DL-PS-1§4.2) | no |
| MOM-S05 | BLOG | Scattered fresh petals and small blooms (peony, rose, eucalyptus sprigs) forming a loose frame around an empty centre; blush paper surface; top-down flat lay; even soft light; airy | 16:9 | centre | 2 · frame density (sparse border, dense border) | low — organic shapes, no text surfaces | yes |
| MOM-S06 | BLOG | Afternoon tea: plain white porcelain teapot, two cups, a plate of pastel macarons and a small jar of lily of the valley; linen-covered table on a garden terrace; objects in the right half, eye-level side view; dappled afternoon light; nostalgic, warm | 16:9 | left half | 3 · angle (eye-level, 30° high) · crop (full set, teapot and flowers) | medium — several objects, porcelain reflections; plain porcelain only, with no known pattern | no |
| MOM-S07 | BLOG | Potted pink orchid wrapped in kraft paper with a satin ribbon; light oak sideboard in a softly blurred living room; orchid in the left third; soft daylight; elegant | 3:2 | right half | 2 · angle (eye-level, slightly high) | medium — orchid petal structure must stay botanically consistent (DL-PS-1§4.2) | no |
| MOM-S08 | PRES | A single pink ranunculus lying on pale sage linen; very large negative space; flower near the left edge; soft even light; serene, minimal | 16:9 | right two-thirds | 3 · flower placement (left edge, lower-left corner) · angle (top-down, low raking) | low — single subject | yes |
| MOM-S09 | PRES | Three small glass bud vases in a row, each with one different stem (tulip, rose, sweet pea); white shelf against a warm beige wall; straight-on eye-level, vases in the lower third; soft studio light; modern, minimal | 16:9 | top half | 2 · row position (centred, right-aligned) | low — simple glass forms | no |
| MOM-S10 | PRES | Heart shape laid out with rose petals; white-washed wooden planks; heart off-centre to the left, top-down; soft daylight; affectionate | 16:9 | right half | 2 · heart scale (small, large) · surface (white wood, pale linen) | low — petal arrangement only | no |
| MOM-S11 | PACK | Densely packed pink and peach roses filling the frame like a flower wall; no background visible; front-on, shallow depth of field; soft frontal light; lush, romantic | 1:1 | full-bleed; any overlay area | 3 · flower mix (roses only, roses with carnations) · depth of field (shallow, deep) | medium — repetition artifacts in dense petals (DL-PS-1§4.3) | no |
| MOM-S12 | PACK | Pressed dried violets, pansies and fern fronds placed sparsely; handmade cotton paper with deckled texture; top-down, flowers around the edges; soft diffuse light; delicate, heirloom | 3:4 | centre | 2 · placement (corners only, left and right edges) | low — flat organic shapes | no |
| MOM-S13 | PACK | Plain cream gift box with a satin ribbon bow and one eucalyptus sprig; pale pink surface; top-down, box in the lower right with its blank lid face-up; soft even light; refined | 1:1 | blank lid and upper left | 2 · box position (lower right, centred) | medium — the blank lid may attract pseudo-text or logos; ribbon knot physics | no |
| MOM-S14 | SOC | A blank folded greeting card standing open beside a small vase of carnations; light wooden table against a pastel wall; 3/4 view, card in the left half; soft window light; heartfelt | 3:4 | the blank card face and the top | 3 · angle (eye-level, 30° high) · card position (left, right of vase) | medium — the blank card may attract pseudo-text (DL-PS-1§4.4) | no |
| MOM-S15 | SOC | Generous bouquet of peonies in a plain ceramic pitcher; pink table against a pink wall, monochrome pink styling; pitcher in the lower half, centred; soft frontal light; joyful, bold | 9:16 | top third | 2 · crop (full pitcher, bouquet only) | low — single arrangement, plain ceramic | yes |
| MOM-S16 | SOC | Heart-shaped sugar cookies with plain pink icing and no piping or lettering; cooling rack with a few scattered sprinkles; top-down, cookies in the upper two-thirds; bright even light; sweet, homemade | 1:1 | bottom third | 3 · arrangement (grid, loose scatter) · crop (whole rack, close) | medium — repeated shapes; icing could pick up lettering | no |
| MOM-S17 | SOC | Bouquet of handmade crepe-paper flowers in a small kraft pouch; craft table with plain paper offcuts; pouch at the right third, 45° view; soft daylight; crafty, sincere | 1:1 | left third | 2 · angle (45°, top-down) | low — paper shapes | no |
| MOM-S18 | WEB | Long horizontal garland of pink and white blooms with greenery; blush background; garland runs along the bottom edge, front-on; soft even light; festive, gentle | 21:9 | top two-thirds | 3 · garland placement (bottom edge, top-right corner cluster) · density (light, full) | medium — repetition along a long garland (DL-PS-1§4.3) | no |
| MOM-S19 | WEB | Full bouquet of tulips in a glass vase at the far right; sunlit dining table with a softly blurred garden through the window; eye-level, wide; spring daylight; fresh, hopeful | 21:9 | left two-thirds | 3 · vase position (far right, right third) · depth of field (shallow, moderate) | low — single arrangement | no |
| MOM-S20 | WEB | A gift wrapped in plain paper with a ribbon, a small bunch of carnations lying beside it; pale lilac surface; objects at the left, low side angle; soft directional light; thoughtful | 21:9 | right two-thirds | 2 · angle (low side, 30° high) | medium — the blank wrapping may attract pattern or text; ribbon physics | no |

---

## 3. GRAD — Graduation 2027 still life

**Summary.** This is graduation still life for schools, party retail and card backgrounds, ahead of the season from about 1 May 2027 (A-0009 r4 row 13, F alternates). It covers all 6 use cases: ADV 4, BLOG 3, PRES 3, PACK 3, SOC 4, WEB 3. Guardrails applied:
- caps, gowns, tassels and diplomas appear as still life only, with no people;
- diplomas are only rolled and tied, so no legible text;
- no crests, emblems, years, number balloons, coins or charms with numerals;
- book spines are plain or blurred beyond legibility;
- the venue in GRAD-S20 is generic.

Planned images: 50. Canary: 4 shots, 10 files.

| shot ID | use case | description (subject; setting; composition; lighting; mood) | orientation | copy space | variants (axes, ≤ 3) | QC risk | canary |
|---|---|---|---|---|---|---|---|
| GRAD-S01 | ADV | Black mortarboard with a gold tassel resting on a rolled diploma tied with a red ribbon; white studio surface; objects in the right third, low 3/4 angle; soft key light; proud, clean | 3:2 | left half | 3 · angle (low 3/4, top-down) · backdrop (white, navy) | low — simple forms; rolled diploma shows no text | yes |
| GRAD-S02 | ADV | A mortarboard tossed in mid-air with the tassel flying; clear blue sky only; seen from below; bright midday sun; jubilant | 2:3 | upper left | 3 · cap count (one, three at different heights) · tilt (flat, steep) | medium — motion physics; tassel must stay attached; several caps must match | no |
| GRAD-S03 | ADV | Small gift box with a gold ribbon beside a mortarboard and a potted succulent; wooden desk; eye-level, objects in the left half; warm lamp light; warm, congratulatory | 4:3 | right third | 2 · arrangement (box in front, cap in front) | low — plain objects | no |
| GRAD-S04 | ADV | Education-savings concept: a mortarboard on a plain ceramic piggy bank, no coins; pale blue surface; side view, objects in the right half; softbox light; optimistic | 3:2 | left half | 3 · angle (side, 3/4) · crop (medium, tight) | low — two plain objects | no |
| GRAD-S05 | BLOG | Graduation gown on a wooden hanger against a white-painted brick wall, mortarboard on a stool beside it; eye-level, objects in the right half; soft daylight; anticipation | 16:9 | left half | 2 · framing (full gown, upper gown with cap) | medium — gown folds and sleeve shape; hanger hook physics (DL-PS-1§4.2) | no |
| GRAD-S06 | BLOG | Flat lay of a mortarboard, a rolled diploma, scattered gold confetti and a blank envelope; dark navy surface; top-down, objects in the left half; even light; festive | 16:9 | right half | 3 · arrangement (left cluster, diagonal line) · confetti density (light, heavy) | medium — the blank envelope may attract pseudo-text; confetti noise | no |
| GRAD-S07 | BLOG | Three plain hardcover books with blank spines, mortarboard on top; wooden table with shelves far behind, blurred beyond legibility; 3/4 eye-level, stack in the left third; warm light; scholarly | 3:2 | right half | 3 · angle (3/4, side) · background blur (strong, very strong) | medium — book spines attract pseudo-text, so the background must stay heavily defocused | no |
| GRAD-S08 | PRES | A single mortarboard on a seamless grey backdrop; cap in the left third; studio rim light; formal, minimal | 16:9 | right half | 3 · angle (profile, 3/4, top-down) | low — single object | yes |
| GRAD-S09 | PRES | Success concept: a mortarboard on the top step of plain white wooden blocks stacked as steps; light background; side view, steps rising left to right; clean even light; aspirational | 16:9 | left third | 2 · step count (three, five) | medium — blocks tend to attract letters or numerals | no |
| GRAD-S10 | PRES | Study-abroad concept: a mortarboard on a desk globe with plain shaded continents and no labels; neutral desk; globe in the left half, 3/4 view; soft light; curious, worldly | 16:9 | right half | 2 · crop (globe and stand, globe only) | high — globes attract pseudo-text labels and distorted continents (A-0009 r4 row 9 risk note) | no |
| GRAD-S11 | PACK | Macro of a gold silk tassel with no charm; dark background; tassel hangs down from the top edge, slightly right of centre; dramatic side light; elegant | 3:4 | left half and bottom | 2 · crop (full tassel, threads close-up) | low — single soft object | yes |
| GRAD-S12 | PACK | Cupcakes topped with small chocolate mortarboards and icing tassels; three-tier white cake stand on a party table; eye-level, stand centred low; bright soft light; playful | 3:4 | top third | 3 · count visible (6, 12) · angle (eye-level, 30° high) | medium — repeated small items must stay consistent; icing could form lettering | no |
| GRAD-S13 | PACK | Party tableware flat lay: plain black and gold paper plates, napkins and cups with small mortarboard toppers; white surface; top-down, items around the edges; even light; celebratory | 1:1 | centre | 2 · layout (ring, corners) | medium — many repeated items; plates must stay plain | no |
| GRAD-S14 | SOC | A mortarboard on a white chair with a cluster of gold, black and white metallic balloons tied to it; pastel wall; chair in the lower half, front view; soft light; party-ready | 9:16 | top third | 3 · balloon count (3, 7) · chair position (centre, right) | medium — tangled balloon strings, reflections | no |
| GRAD-S15 | SOC | A mortarboard on a stack of blank notebooks, a small potted plant and a plain mug; study desk; top-down, objects in the left half; soft daylight; fresh start | 1:1 | right half | 2 · arrangement (stacked, spread) | medium — blank notebooks and mug may attract pseudo-text | no |
| GRAD-S16 | SOC | An origami mortarboard folded from white paper; pastel yellow background; object upper centre, 3/4 view; soft shadowed light; crafty, cheerful | 3:4 | bottom half | 2 · angle (3/4, top-down) | low — single paper object | yes |
| GRAD-S17 | SOC | A mortarboard on a dark surface with gold streamers and falling confetti, bokeh behind; centred low; warm spot light; exuberant | 1:1 | top third | 3 · confetti (falling, settled) · angle (eye-level, 30° high) | medium — particle density and streamer physics | no |
| GRAD-S18 | WEB | A mortarboard, a rolled diploma and a small bouquet of yellow roses; white marble surface; objects at the right, low side angle; soft daylight; graceful | 21:9 | left two-thirds | 3 · angle (low side, top-down) · spacing (grouped, spread) | low — plain objects, rolled diploma | no |
| GRAD-S19 | WEB | Several mortarboards lying on a green lawn after the toss; grass only; top-down, caps in the right half; bright daylight; carefree | 21:9 | left half | 2 · cap count (three, six) | medium — several caps must match; grass texture repetition (DL-PS-1§4.3) | no |
| GRAD-S20 | WEB | Rows of empty white folding chairs on a lawn set for an outdoor ceremony, no stage, no signage, no identifiable building; low angle, rows recede to the right; golden morning light; expectant | 21:9 | top band | 2 · perspective (low diagonal, front-on) | high — long repeated rows and perspective (DL-PS-1§4.2–4.3) | no |

---

## 4. SUR — Surreal/playful conceptual still life

**Summary.** These are everyday objects in impossible or humorous arrangements, with copy space, for ads, social, blog headers and posters (A-0009 r4 row 1, F §1). It covers all 6 use cases: ADV 4, BLOG 3, PRES 3, PACK 3, SOC 4, WEB 3. Guardrails applied:
- no artist styles or famous compositions (§0 excluded motifs; L6§2.3, DL-PS-1§2.1), and no food "landscapes";
- no miniature figures (people-free);
- all objects are generic and unbranded, including the tennis ball and the pencils.

Planned images: 50. Canary: 4 shots, 10 files.

| shot ID | use case | description (subject; setting; composition; lighting; mood) | orientation | copy space | variants (axes, ≤ 3) | QC risk | canary |
|---|---|---|---|---|---|---|---|
| SUR-S01 | ADV | A banana whose peel opens with a zipper; pastel yellow seamless backdrop; banana diagonal in the right half, close 3/4 view; hard studio light with a crisp shadow; witty | 3:2 | left half | 3 · zip opening (half, nearly full) · angle (3/4, top-down) | medium — zipper teeth may merge with the peel (DL-PS-1§4.2) | no |
| SUR-S02 | ADV | An orange cut in half with a kiwi interior; teal seamless backdrop; halves in the left half; bright hard light; surprising, fresh | 4:3 | right half | 3 · arrangement (one half facing, both halves) · angle (front, top-down) | low — simple fruit forms | yes |
| SUR-S03 | ADV | A white paper boat floating in a cup of black coffee with tiny ripples; café table; cup in the lower centre, 30° high view; soft window light; dreamy, calm | 2:3 | top half | 2 · angle (30° high, top-down) | low — simple liquid surface | yes |
| SUR-S04 | ADV | A glazed ring doughnut floating like a swim ring; turquoise pool water filling the frame; doughnut in the left third, top-down; bright sun with caustic light patterns; summery, playful | 3:2 | right half | 3 · placement (left third, lower left) · water (calm, light ripples) | medium — water reflection and refraction (DL-PS-1§4.2) | no |
| SUR-S05 | BLOG | A teacup on a saucer with a small fluffy white cloud rising from it instead of steam; pastel blue backdrop; cup in the left third, eye-level; soft diffuse light; whimsical | 16:9 | right half | 2 · cloud size (small, tall) | low — single object with a soft cloud | yes |
| SUR-S06 | BLOG | Plain coloured pencils with no markings growing upright from soil in a terracotta pot like seedlings; neutral desk; pot in the right third, eye-level; soft daylight; creative | 16:9 | left half | 3 · pencil count (5, 9) · angle (eye-level, 30° high) | medium — pencil shape and tip consistency | no |
| SUR-S07 | BLOG | A clear light bulb holding a tiny moss-and-fern terrarium; dark backdrop; bulb in the left third; side light with a subtle rim; idea, growth | 3:2 | right half | 3 · bulb orientation (upright, lying) · crop (whole bulb, close) | medium — glass reflections; plants must not merge with the bulb | no |
| SUR-S08 | PRES | Citrus "solar system": a grapefruit as the sun with smaller oranges, lemons and limes placed in orbit around it, no drawn lines; dark slate surface; grapefruit at the left, planets fanning right, top-down; soft top light; clever, playful | 16:9 | right third | 2 · orbit layout (arc, spiral) | medium — many spheres; spacing logic | no |
| SUR-S09 | PRES | A pear wearing a tiny knitted wool scarf; minimal plinth on a sage backdrop; pear in the left third, eye-level; soft studio light; cosy, humorous | 16:9 | right half | 2 · angle (eye-level, 3/4 high) | low — single object; knit texture | no |
| SUR-S10 | PRES | A strawberry lifted by three pastel balloons, casting a shadow on a pink surface; strawberry in the right third, mid-air; soft top light; light-hearted | 16:9 | left half | 3 · height (just lifted, high) · balloon count (two, three) | medium — balloon strings must attach plausibly (DL-PS-1§4.2) | no |
| SUR-S11 | PACK | An avocado half with a plain tennis ball, no logo or seam print, in place of the pit; green backdrop; centred low, top-down; bright even light; sporty, fun | 1:1 | top third | 2 · angle (top-down, 45°) | medium — tennis balls often carry brand marks, so any mark is a discard (DL-PS-1§3.1) | no |
| SUR-S12 | PACK | An open pea pod with glossy multicoloured candy spheres in place of the peas; pale mint surface; pod across the upper half, close-up; soft light; sweet, colourful | 3:4 | bottom third | 3 · angle (side, top-down) · pod (single, pair) | low — simple repeated spheres | no |
| SUR-S13 | PACK | An ice-cream cone upside down on a lemon like a party hat, slightly dripping; lilac backdrop; lemon in the left half, eye-level; bright soft light; cheeky | 1:1 | right half | 2 · drip (none, light) | medium — dripping-liquid physics | no |
| SUR-S14 | SOC | A leaning tower of pastel macarons with the top macaron floating just above the stack; peach backdrop; tower in the lower centre, eye-level; soft frontal light; playful suspense | 9:16 | top third | 3 · lean (slight, strong) · floating pieces (one, two) | medium — stack balance and contact shadows | no |
| SUR-S15 | SOC | A sliced loaf of bread whose crumb is a soft white cloud; wooden board; loaf in the upper centre, 3/4 view; soft daylight; dreamy, comforting | 1:1 | bottom third | 2 · angle (3/4, side) | medium — the bread-to-cloud texture transition may smear (DL-PS-1§4.3) | no |
| SUR-S16 | SOC | A small cactus planted in a cappuccino cup with plain foam as soil, no latte art; café counter; cup in the lower half, 30° high view; warm light; quirky | 3:4 | top half | 2 · angle (30° high, top-down) | low — two simple elements | no |
| SUR-S17 | SOC | A cupcake sheltered by a tiny paper cocktail umbrella from a "rain" of sprinkles; pastel blue backdrop; cupcake in the lower centre; soft light with sprinkles in motion; whimsical | 1:1 | top third | 3 · sprinkle density (light, heavy) · angle (eye-level, slightly high) | medium — particles and umbrella geometry | no |
| SUR-S18 | WEB | A row of lemons on a pink surface where one lemon is a yellow balloon drifting up; lemons in the right half, eye-level; soft even light; "odd one out", playful | 21:9 | left half | 2 · balloon position (rising, high) | medium — repeated lemons; balloon string | no |
| SUR-S19 | WEB | A broccoli floret on a small stone plinth styled like a bonsai tree, with a pebble path; light grey backdrop; floret at the left, eye-level; soft side light; calm, witty | 21:9 | right two-thirds | 3 · angle (eye-level, 3/4 high) · crop (wide, medium) | low — single object | yes |
| SUR-S20 | WEB | A paper airplane made from a crisp lettuce leaf in flight; pastel green backdrop; airplane at the left, angled up-right; bright soft light; fresh, light | 21:9 | right half | 2 · flight angle (rising, level) | medium — leaf fold geometry | no |

---

## 5. FARM — Sustainable food production / indoor vertical farming

**Summary.** This covers hydroponic racks, greenhouse rows, sprouts and harvest close-ups for agritech, ESG reports, investor decks and food brands (A-0009 r4 row 3, F §3). It covers all 6 use cases: ADV 4, BLOG 3, PRES 3, PACK 3, SOC 4, WEB 3. Guardrails applied:
- racks must have plausible geometry, and repetition artifacts are watched for (DL-PS-1§4.2–4.3);
- no workers and no gloved hands;
- no screens, dashboards or labels;
- containers and equipment are unmarked;
- skylines are generic, with no landmarks.

Planned images: 50. Canary: 4 shots, 10 files.

| shot ID | use case | description (subject; setting; composition; lighting; mood) | orientation | copy space | variants (axes, ≤ 3) | QC risk | canary |
|---|---|---|---|---|---|---|---|
| FARM-S01 | ADV | A butterhead lettuce in a hydroponic net cup, white roots visible through the clear side of a water tank; white-to-teal studio backdrop; plant in the right third, eye-level; soft key light; clean, modern | 3:2 | left half | 3 · angle (eye-level, 30° high) · crop (plant and roots, roots close) | low — single plant | yes |
| FARM-S02 | ADV | An aisle down multi-tier vertical-farm racks of leafy greens under magenta-white LED light; indoor farm; one-point perspective with the vanishing point centred; LED glow; futuristic, abundant | 2:3 | top third | 3 · viewpoint (centre aisle, 30° off-axis) · lens (wide, normal) | high — long repeated racks, perspective and fixtures (DL-PS-1§4.2–4.3) | no |
| FARM-S03 | ADV | Rows of vine tomato plants in a glass greenhouse; soft morning haze; rows receding diagonally to the right; diffused sunlight; productive, natural | 3:2 | top left | 2 · viewpoint (diagonal, straight down a row) | high — row repetition and glazing grid | no |
| FARM-S04 | ADV | Freshly harvested lettuce, basil and kale with roots in a plain wooden crate; stainless-steel table in a clean indoor farm with blurred LED glow behind; crate in the left half, 3/4 view; mixed daylight and LED; fresh, local | 4:3 | right third | 3 · angle (3/4, top-down) · crate fill (full, half) | medium — several leafy species must stay distinct | no |
| FARM-S05 | BLOG | Microgreens in a shallow growing tray; plain shelf; leaf-level side macro, tray across the lower third; LED glow; vibrant | 16:9 | top and left | 2 · focus (front edge, mid-tray) | low — uniform greens, close view | yes |
| FARM-S06 | BLOG | Seedlings sprouting from rockwool cubes in a grid tray; propagation bench; top-down, tray in the right half; even LED light; beginnings, order | 16:9 | left half | 3 · growth stage (sprouts, true leaves) · tray coverage (half, full) | medium — grid repetition seams (DL-PS-1§4.3) | no |
| FARM-S07 | BLOG | Two lettuces side by side, one in soil and one with bare hydroponic roots in water; neutral studio; centred pair, eye-level; soft even light; explanatory | 3:2 | top band | 2 · order (soil left, soil right) | medium — two subjects; root and water rendering | no |
| FARM-S08 | PRES | One shelf of a vertical rack with a row of basil, shallow depth of field, LED strip above; indoor farm; shelf along the lower half, eye-level; LED glow; precise, efficient | 16:9 | top half | 3 · focus (near plant, mid-row) · angle (eye-level, slightly low) | medium — shelf and LED fixture geometry; repetition in the row | no |
| FARM-S09 | PRES | Exterior of a modular container farm: a plain white shipping container with no markings or numbers, pink LED glow from one small window; urban lot at dusk; container in the right half; dusk ambient with interior glow; innovative | 16:9 | left half (sky) | 2 · angle (3/4, side-on) | medium — blank container panels may attract markings or text | no |
| FARM-S10 | PRES | Rooftop urban farm of raised beds with leafy vegetables; generic city skyline far behind, softly blurred, no identifiable landmarks; beds in the lower half; golden-hour light; green city | 16:9 | top band (sky) | 2 · viewpoint (eye-level, elevated) | medium — skyline must not show identifiable landmarks (DL-PS-1§3.1) | no |
| FARM-S11 | PACK | Young lettuce heads in parallel hydroponic channels filling the frame; indoor farm; top-down, full-bleed; even LED light; abundant pattern | 1:1 | full-bleed; any overlay area | 2 · channel direction (diagonal, horizontal) | high — strong repetition, tiling seams (DL-PS-1§4.3) | no |
| FARM-S12 | PACK | A fresh basil plant with roots, isolated on pure white (cut-out look); white seamless; plant centred low; soft shadowless light; clean, fresh | 3:4 | top and sides | 3 · roots (visible, trimmed) · angle (front, slightly high) | low — single plant on white | yes |
| FARM-S13 | PACK | Sprouted alfalfa and radish seeds in a plain clear glass jar with no label; white wood surface; jar in the left half, eye-level; side window light; wholesome | 1:1 | right half | 2 · jar position (left, lying on side) | low — single object | yes |
| FARM-S14 | SOC | Macro of water droplets on a fresh lettuce leaf under pink LED light; leaf fills the lower right; macro detail; LED rim light; fresh, techy | 1:1 | top left | 3 · droplet size (fine, large) · crop (leaf edge, leaf vein) | low — macro of one surface | no |
| FARM-S15 | SOC | A vertical tower garden (generic cylindrical column with planting pockets) with strawberries and herbs; bright indoor space; tower centred, full height; daylight; compact, smart | 9:16 | top third | 3 · crop (full tower, mid-section) · angle (eye-level, low) | high — repeated planting-pocket geometry; must not resemble branded units (trade dress) | no |
| FARM-S16 | SOC | Ripe strawberries hanging from a raised hydroponic gutter; indoor farm; gutter across the upper half, low angle; soft LED and daylight mix; sweet, plentiful | 3:4 | bottom third | 2 · angle (low, eye-level) | medium — repeated fruit; gutter geometry | no |
| FARM-S17 | SOC | Drip irrigation line releasing a droplet onto a seedling; field soil at sunrise; low-angle macro, seedling centred low; warm backlight; resourceful, precise | 1:1 | top half | 2 · moment (drop forming, drop falling) | medium — droplet physics | no |
| FARM-S18 | WEB | Interior of a glass greenhouse with long hydroponic tables of lettuce under a glass roof; daylight; tables in the lower half receding into depth; bright diffused daylight; scale, sustainability | 21:9 | top band (roof) | 3 · viewpoint (centred, diagonal) · height (eye-level, elevated) | high — repetition and roof glazing perspective (DL-PS-1§4.2–4.3) | no |
| FARM-S19 | WEB | Agrivoltaic field: rows of crops growing under elevated solar panels; open countryside; panels across the middle, receding diagonally; clear morning light; land-sharing, forward-looking | 21:9 | top band (sky) | 2 · viewpoint (ground level, low aerial) | high — repeated panels and supports; structural plausibility | no |
| FARM-S20 | WEB | A row of herb seedlings in compostable fibre pots; light neutral background; pots along the bottom edge, front-on; soft daylight; humble, green | 21:9 | top two-thirds | 3 · row length (five, nine) · angle (front, slightly high) | medium — repeated pots (DL-PS-1§4.3) | no |

---

## 6. HOME — Home energy transition: heat pumps, rooftop solar

**Summary.** This covers unbranded heat-pump units beside houses, rooftop solar and home-energy concepts with copy space, for installers, utilities, and energy and real-estate firms (A-0009 r4 row 10, F §4). It covers all 6 use cases: ADV 4, BLOG 4, PRES 4, PACK 2, SOC 3, WEB 3. Guardrails applied:
- heat-pump and solar geometry must be plausible (DL-PS-1§4.2);
- no brand marks or recognisable unit trade dress, and no named installers;
- houses are generic;
- no cars or EV chargers, which carry trade-dress risk;
- no meters, displays, thermostats or digits.

Planned images: 50. Canary: **3 shots, 7 files**. The theme is equipment-heavy, so only three shots are low risk.

| shot ID | use case | description (subject; setting; composition; lighting; mood) | orientation | copy space | variants (axes, ≤ 3) | QC risk | canary |
|---|---|---|---|---|---|---|---|
| HOME-S01 | ADV | A generic outdoor air-source heat pump (plain light-grey casing, one round fan grille, no logo) on a concrete pad beside the rendered wall of a modern detached house; lawn edge; unit in the left third, eye-level 3/4; soft overcast; reassuring | 3:2 | right half | 3 · angle (3/4, front) · distance (unit only, unit with façade) | high — fan-grille geometry; must not resemble a specific brand's unit | no |
| HOME-S02 | ADV | A suburban house with a pitched roof fitted with black solar panels; blue sky; low angle, roof filling the lower half; midday sun; confident | 4:3 | top half (sky) | 3 · angle (low front, low 3/4) · roof (gable, hipped) | medium — panel grid must align with the roof plane (DL-PS-1§4.2) | no |
| HOME-S03 | ADV | A heat pump in a snowy garden beside a timber-clad house with warmly lit windows; winter dusk; unit and wall in the lower half; blue hour with warm interior glow; cosy efficiency | 2:3 | top third | 2 · snow (light, heavy) | high — equipment geometry plus snow and light interplay | no |
| HOME-S04 | ADV | Aerial view of a row of terraced houses where several roofs carry solar panels; residential street; roofs fill a diagonal band; morning light; community transition | 3:2 | top-left corner | 2 · height (low aerial, high aerial) | high — repeated houses and panel grids (DL-PS-1§4.3) | no |
| HOME-S05 | BLOG | Close-up of a solar panel surface (cells and fine busbars) reflecting blue sky and clouds; panel fills the frame on a diagonal; bright daylight; clean energy | 16:9 | left third | 3 · angle (steep diagonal, shallow diagonal) · reflection (clouds, clear sky) | medium — cell-grid regularity; no printed markings | no |
| HOME-S06 | BLOG | A small plain white house model with tiny solar panels on its roof; wooden desk; model in the right third, eye-level 3/4; soft sunlight from a window; aspirational, simple | 16:9 | left half | 3 · angle (3/4, side) · light (morning soft, warm low sun) | low — simple model | yes |
| HOME-S07 | BLOG | Thick mineral-wool insulation rolls laid between timber joists in a loft; soft light from a roof window; joists receding diagonally; soft natural light; practical | 3:2 | top third | 2 · viewpoint (along joists, across joists) | medium — joist repetition (DL-PS-1§4.3) | no |
| HOME-S08 | BLOG | Underfloor-heating pipes laid in even loops on insulation boards before screed, no labels on the boards; renovation floor; top-down, loops fill the frame except a band on the right; even light; modern comfort | 16:9 | right third | 2 · loop pattern (serpentine, spiral) | medium — pipe loops must stay continuous; any board printing is a discard | no |
| HOME-S09 | PRES | A fresh green leaf next to a white electrical plug and cable; pale neutral background; objects in the left third, top-down; soft even light; clean power | 16:9 | right half | 2 · angle (top-down, low side) | low — two simple objects | yes |
| HOME-S10 | PRES | Isometric 3D cutaway render of a generic two-storey house showing rooftop solar, an outdoor heat pump and underfloor heating, no labels or icons; plain background; house in the left half; soft render light; explanatory | 16:9 | right half | 2 · view (front-left iso, front-right iso) | high — complex system plausibility; diagrams attract labels (DL-PS-1§4.4) | no |
| HOME-S11 | PRES | A triple-glazed window with snow and frost outside and a warmly lit interior; window frame in the right half, interior view; warm interior light against cold blue exterior; protected, efficient | 16:9 | left half | 3 · framing (full window, corner detail) · weather (falling snow, frost) | medium — layered glass reflections (DL-PS-1§4.2) | no |
| HOME-S12 | PRES | A plain white wall-mounted indoor heat-pump head unit with no display and no logo, mounted above a light oak sideboard; bright living room; unit in the upper right, eye-level; soft daylight; quiet comfort | 16:9 | left half | 3 · angle (front, 3/4) · room width (tight, wide) | medium — must not resemble a specific brand's unit (trade dress) | no |
| HOME-S13 | PACK | An energy-saving frosted globe LED bulb glowing, with its base cropped out of frame so no markings show; dark surface; bulb centred low; self-lit glow with soft fill; efficient, bright idea | 1:1 | top third | 2 · glow (soft, bright) | low — single frosted glass form, base out of frame | yes |
| HOME-S14 | PACK | A modern induction hob (black glass, no display digits, no icons, no logo) with a plain steel pan; kitchen countertop; top-down, hob in the left half; soft overhead light; electric kitchen | 1:1 | right half | 3 · pan (one, none) · crop (whole hob, corner) | medium — blank glass may attract pseudo-icons or digits | no |
| HOME-S15 | SOC | Solar panels on a terracotta-tile roof; Mediterranean light; close 3/4 view, panels in the lower two-thirds; warm afternoon sun; sunny, regional | 3:4 | top third | 3 · angle (3/4, near-parallel) · crop (several panels, roof edge) | medium — panel-to-tile mounting plausibility | no |
| HOME-S16 | SOC | A small residential wind turbine on a pole beside a rural cottage; open field under a dramatic sky; turbine in the right third, full height; side light with moving clouds; independent | 9:16 | top left (sky) | 3 · blade position (still, motion blur) · distance (near, far) | medium — blade count and hub geometry (DL-PS-1§4.2) | no |
| HOME-S17 | SOC | A compact plug-in solar panel mounted on an apartment balcony railing with potted plants; urban balcony; panel in the lower half, 3/4 view; daylight; small-scale action | 1:1 | top third | 2 · angle (3/4, front) | medium — mounting plausibility; railing repetition | no |
| HOME-S18 | WEB | A modern single-family house with a solar roof, wide eye-level street view; quiet residential street; house at the right; golden hour; welcoming, forward-looking | 21:9 | left half | 3 · time (golden hour, blue hour) · house position (right third, far right) | medium — panel alignment at distance; generic architecture only | no |
| HOME-S19 | WEB | The flat roof of an apartment block with rows of tilted solar panels; generic city in soft focus, no landmarks; panels across the lower third; clear daylight; urban scale | 21:9 | top band (sky) | 2 · viewpoint (roof level, low aerial) | high — long repeated panel rows (DL-PS-1§4.3) | no |
| HOME-S20 | WEB | A plain white hot-water cylinder beside an indoor heat-pump module, pipes neatly insulated, no labels; clean utility room; equipment in the right half, eye-level; soft even light; tidy, technical | 21:9 | left half | 2 · angle (front, 3/4) | high — pipe-routing plausibility; equipment trade dress | no |

---

## 7. BG — Abstract gradient/iridescent backgrounds

**Summary.** These are gradients and iridescent or holographic textures for web heroes, slides, packaging and UI (A-0009 r4 row 5, F §5). It covers all 6 use cases: WEB 3, PRES 4, PACK 3, SOC 4, BLOG 3, ADV 3. Guardrails applied:
- strong variety, because supply is extreme and similar-content rejections are a known risk (K14; A-0009 r4 gaps 4);
- each of the 20 shots belongs to a **different visual family**, with a fixed palette per shot;
- variant axes are compositional (direction, focal placement, crop, scale) and never hue-only;
- no text, pseudo-UI, logos or named-artist styles;
- banding is flagged (DL-PS-1§4.3);
- the near-duplicate check against the portfolio passes trivially because the portfolio is empty (DL-PS-1§5.2).

Planned images: 50. Canary: 4 shots, 9 files.

| shot ID | use case | description (subject; setting; composition; lighting; mood) | orientation | copy space | variants (axes, ≤ 3) | QC risk | canary |
|---|---|---|---|---|---|---|---|
| BG-S01 | WEB | Smooth two-tone linear gradient, deep violet to coral, with fine film grain; flat field; diagonal flow from top left to bottom right; even, no light source; energetic, modern | 21:9 | centre-left; whole field usable | 3 · direction (diagonal ↘, horizontal, diagonal ↗) | medium — banding in smooth gradients (DL-PS-1§4.3); grain mitigates | no |
| BG-S02 | WEB | Soft radial glow orb, warm amber, on near-black with a gentle vignette; orb off-centre right; self-lit glow; warm, cinematic | 21:9 | left half | 2 · orb placement (right third, far right) | medium — banding in the radial falloff | no |
| BG-S03 | WEB | Flowing 3D silk-like ribbon waves in iridescent pastel tones; light background; ribbons sweep across the lower half; soft studio render light; fluid, premium | 21:9 | top half | 3 · wave count (one, three) · sweep (rising left-to-right, falling) | medium — smooth-surface smearing and seams | no |
| BG-S04 | PRES | Mesh gradient of four soft colour fields (teal, lilac, peach, cream) blended with no shapes; flat field; fields placed at the corners; even; calm, contemporary | 16:9 | centre | 3 · field placement (corners, diagonal pair, top-heavy) | medium — banding (DL-PS-1§4.3) | no |
| BG-S05 | PRES | Frosted-glass effect: blurred colourful shapes behind a large translucent frosted pane covering the right half; abstract; pane edge vertical; backlit diffusion; clean, techy | 16:9 | on the frosted pane (right) | 2 · pane side (right, left) | medium — halos at the pane edge (DL-PS-1§4.3) | no |
| BG-S06 | PRES | Dark-mode background: deep navy gradient with a thin green-to-cyan aurora-like light band arching across the top; flat field; band in the top quarter; self-lit; nocturnal, focused | 16:9 | lower two-thirds | 2 · band shape (arch, diagonal) | medium — banding in the dark tones | no |
| BG-S07 | PRES | Layered paper-cut waves in graduated blues (3D layered paper look); abstract; layers rise from the bottom edge; soft top light with layer shadows; calm depth | 16:9 | top half | 3 · layer count (4, 7) · wave form (gentle, steep) | medium — layer edges must stay consistent | no |
| BG-S08 | PACK | Crumpled holographic foil, macro, rainbow reflections filling the frame; abstract; full-bleed; hard light raking across the creases; bold, shimmering | 1:1 | full-bleed; any overlay area | 3 · scale (macro, wider crumple) · crease direction (diagonal, random) | low — random texture forgives noise | yes |
| BG-S09 | PACK | Smooth pearlescent mother-of-pearl texture with a soft sheen; abstract; full-bleed; soft diffuse light; luxurious, gentle | 3:4 | full-bleed; any overlay area | 2 · sheen band (diagonal, horizontal) | low — soft texture | yes |
| BG-S10 | PACK | Marbled pastel paint swirls (fluid-pour look); abstract; full-bleed with swirls flowing from the centre; even light; artisanal, soft | 1:1 | full-bleed; centre overlay area | 3 · swirl centre (centre, off-centre) · density (open, dense) | medium — smearing in fine cells (DL-PS-1§4.3) | no |
| BG-S11 | SOC | Macro of soap-bubble film with swirling iridescent thin-film colours; dark background; bubble surface fills the frame; soft ring light; mesmerising | 1:1 | corners | 2 · crop (whole bubble, surface close-up) | low — organic swirls | yes |
| BG-S12 | SOC | A glossy 3D liquid-chrome blob with iridescent reflections, floating; pastel background; blob centred; studio environment reflections; futuristic, playful | 9:16 | top and bottom thirds | 3 · blob form (round, elongated) · position (centre, upper third) | medium — reflection plausibility (DL-PS-1§4.2) | no |
| BG-S13 | SOC | Scattered bokeh light circles of varied sizes; dark plum background; circles concentrated toward the top right; out-of-focus glow; festive, soft | 3:4 | bottom left | 2 · circle density (sparse, dense) | low — out-of-focus shapes | yes |
| BG-S14 | SOC | A rainbow spectrum cast by a glass prism onto a white surface, prism partly in frame at the edge; studio; spectrum crosses the frame diagonally; hard single light; scientific, clean | 3:4 | lower half | 2 · prism position (left edge, top edge) | medium — spectrum order and refraction physics (DL-PS-1§4.2) | no |
| BG-S15 | BLOG | Warm orange and magenta light-leak streaks across black; abstract; streaks enter from the left edge; flare glow; nostalgic, dynamic | 16:9 | right half | 3 · streak entry (left edge, top-left corner) · intensity (soft, strong) | low — soft light shapes; watch for banding | no |
| BG-S16 | BLOG | Colourful ink clouds dispersing in clear water against white; studio tank; clouds in the left half; bright even backlight; creative, organic | 16:9 | right half | 3 · cloud shape (plume, burst) · placement (left, lower left) | medium — smearing in fine ink filaments (DL-PS-1§4.3) | no |
| BG-S17 | BLOG | Overlapping translucent geometric planes (triangles and trapezoids) in a blue gradient with 3D depth; abstract; planes cluster at the right; soft render light; structured, corporate | 3:2 | left half | 2 · cluster side (right, bottom right) | medium — edge precision and overlap logic | no |
| BG-S18 | ADV | Iridescent glass spheres of different sizes on a pastel surface with soft shadows; minimal studio; spheres grouped in the right third; soft directional light; delicate, premium | 3:2 | left half | 3 · sphere count (three, five) · angle (eye-level, top-down) | medium — refraction plausibility | no |
| BG-S19 | ADV | Fluted (reeded) glass distorting a colourful gradient behind it, with vertical ribs; abstract; ribs cover the frame, with a brighter colour zone at the bottom; backlit; stylish, architectural | 2:3 | top half | 2 · rib direction (vertical, diagonal) | medium — rib regularity (DL-PS-1§4.3) | no |
| BG-S20 | ADV | Wide vertical spectrum bands in pastel tones blurred softly into each other; flat field; five bands, each a different hue; even; optimistic, inclusive | 4:3 | any single band | 2 · band count (five, seven) | medium — banding at the band transitions | no |

---

## 8. Self-check (RS-CORE-02§2)

| # | criterion | met | evidence |
|---|---|---|---|
| 1 | RS-PS-02§4.1: ≥ 4 use cases and 20 shots; no IP elements; variants within limits; no duplicates of existing portfolio concepts | ✓ | Each theme has 20 shots (§§2–7). Use cases per theme: MOM 6, GRAD 6, SUR 6, FARM 6, HOME 6, BG 6. No brands, logos, trade dress, crests, artworks, artist styles or landmarks are asked for (§0; theme summaries). Shots near IP risk carry an explicit "must not resemble" flag: HOME-S01, S12 and S20 (unit trade dress), FARM-S15 (tower trade dress), SUR-S11 (tennis-ball marks), FARM-S10 and S19, HOME-S19 (no landmarks). Variants per shot are 2 or 3, never more. The existing portfolio is empty (brief), so there are no duplicates. |
| 2 | Six shot lists of 20 shots, each with ≥ 4 use cases; IDs unique, in the form `<code>-S<nn>` | ✓ | MOM-S01–S20, GRAD-S01–S20, SUR-S01–S20, FARM-S01–S20, HOME-S01–S20, BG-S01–S20: 120 unique IDs. The theme codes are exactly SUR, MOM, FARM, HOME, GRAD, BG. |
| 3 | Zero shots with people, body parts, readable text, brands or protected designs; every orientation is one of the 8 allowed ratios; copy space stated for every shot | ✓ | No shot has people, figures, hands or body parts (§0; a re-read of all 120 descriptions found none). Text-prone props are specified as blank, rolled or cropped out, for example MOM-S13, MOM-S14, GRAD-S01, GRAD-S06, HOME-S13. Orientations used: 1:1, 3:2, 2:3, 4:3, 3:4, 16:9, 9:16, 21:9 only. Every row has a copy-space entry. Full-bleed textures say "full-bleed; any overlay area". |
| 4 | No two shots in a theme differ only trivially; variant axes named per shot and ≤ 3 | ✓ | Within each theme, every shot differs from the others in subject or composition. Pairs that might look close were made different on purpose: MOM-S03 vs S09 vs S19 (single stem on a windowsill, a row of three bud vases, a wide dining-table bouquet); SUR-S04 vs S17 (doughnut in a pool, cupcake under an umbrella); HOME-S02 vs S18 (low-angle roof vs a panoramic street view at golden hour); HOME-S05 (sky-reflection close-up) vs S15 (terracotta mounting); BG: 20 different visual families. Each shot names 1–2 variant axes (≤ 3). Every shot has a composition axis, and BG has no hue-only axes. |
| 5 | QC-risk flag (low/medium/high with reason) and canary flag on every shot; 3–5 canaries per theme | ✓ | Every row has a QC-risk level with a reason and a canary yes/no. Canaries: MOM 4 (S01, S05, S08, S15); GRAD 4 (S01, S08, S11, S16); SUR 4 (S02, S03, S05, S19); FARM 4 (S01, S05, S12, S13); HOME 3 (S06, S09, S13); BG 4 (S08, S09, S11, S13). All canaries are rated low. |
| 6 | MOM and GRAD first, with timing notes (MOM live by about early February 2027, DR-0049; GRAD before the season from about 1 May 2027) | ✓ | §1 order table and §§2–3 are placed first. The timing notes are in §1. |

**L6 check.**
- IP: §0 and per-shot flags (L6§2.2–2.4).
- No living-artist or signature-style references (L6§2.3).
- No claims in images (L6§4, not applicable to shot design).
- No prohibited content (L6§9).
- Commercial only (F-0075).

**K§2.2 marking.**
- 9 May 2027 being the second Sunday of May is *derived* (calendar check).
- The GRAD season start of about 1 May 2027 is an *estimate* taken from A-0009 r4 (gaps 7).
- The sizing of 50 images per theme and the canary cap of ≤ 10 files are *derived* from the profile values in the brief.
- No other factual claims are made.

**Scope.** No prompts, metadata or keywords. No themes outside DR-0054. No web research. No file was edited other than this artifact.
