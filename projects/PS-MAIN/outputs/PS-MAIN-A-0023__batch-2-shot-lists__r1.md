# PS-MAIN-A-0023 — Batch 2 shot lists, six themes, 50 shots — r1

| field | value |
|---|---|
| artifact | PS-MAIN-A-0023 r1. Status: SUBMITTED, not accepted. Acceptance belongs to ORCH-PS-MAIN (L4 clause 8.1). |
| task | PS-MAIN-T-0027 (RS-PS-02@1.0.0, risk R1) |
| revision | r1 |
| date | 2026-11-27 |
| produced by | EXEC (Claude Opus, executor subagent), task PS-MAIN-T-0027 |
| stamp | K@1.0.0 DC-PS@1.0.0 L3@1.0.0 L4@1.1.0 L6@1.1.0 DL-PS-1@1.1.0 P-EXEC@1.0.0 RS-CORE-02@1.0.0 RS-PS-02@1.0.0 (+ ratified pending AM-0015..AM-0018 as listed in the load-set) |
| refs | BRIEF PS-MAIN-T-0027; A-0021 r2 (sections C, E, F, G); A-0017 r17 section 2; A-0011 r3; DR-0054, DR-0155, DR-0156, DR-0157; AM-0018; F-0008, F-0018, F-0043 |
| inputs used | A-0021 r2 concept tables G1–G6 (allocation MOM 10 · GRAD 10 · SUR 9 · FATHER 8 · PODIUM 6 · FARM 7; cuts and reserves); A-0017 r17 section 2 (the 10 canary files); A-0011 r3 (all 120 pilot shot rows); DR-0156 (peony constraint); AM-0018 (metadata specificity); profile parameters; F-0043 ratio list |

## 0. Rules applied to every shot

- **People-free (DR-0054).** No people, figures, faces, body parts, hands or gloves (empty gloves are treated as hand forms and removed). Where a scene invites people (party table, porch, campfire), the frame is kept empty and the intrusion is named as a QC risk.
- **No text or IP (DL-PS-1 clause 3.1; L6 clause 2.2; F-0018).** No readable text, numerals, dates, logos, brand marks, trade dress, crests, flags, monograms or engravings. Diplomas appear only rolled and tied. Jars, bottles, bags, boxes, lids, crates and devices are blank. Glassware has no measurement scale. Any pseudo-text the generator adds is a discard at curation.
- **No artist styles or famous compositions (L6 clause 2.3; DL-PS-1 clause 2.1).** The A-0011 r3 excluded-motif list still applies (melting clocks, bowler hats, pipes, fur-lined teacup, lobster telephone, giant apple in a room, clouds painted inside a room, food landscapes, prism-and-beam on dark ground).
- **Backgrounds** are plain, seamless or generic and defocused; no landmarks, skylines, street signs or identifiable buildings.
- **Ratios (F-0043, brief):** only 1:1, 3:2, 2:3, 4:3, 3:4, 16:9, 9:16, 21:9 are used.
- **One image per shot.** "Variant axes" name up to 3 primary axes (viewpoint, scale, arrangement/count, form, focal design) for later batches only (DL-PS-1 clause 5.1; profile max 3). The batch-2 prompt uses the description as written (V1). Rotation, mirroring, small shifts and colour changes are never an axis.
- **Use-case key (RS-PS-02 clause 2.1):** ADV advertising · BLOG blog header · PRES presentation · PACK packaging · SOC social media · WEB web banner.
- **QC-risk scale (RS-PS-02 clause 2.4; same scale as A-0011 r3 section 0):** low = simple subject, no text-prone surface, no refraction, repetition or complex geometry; medium = one named risk; high = repeated structures, people-intrusion invitation, or several risks together. Repetition-prone rows carry a mitigation.
- **Canary (brief criterion 5):** exactly 2 for the whole batch, both rated low: MOM-B2-S02 and GRAD-B2-S02.
- **Nameable subject (AM-0018):** each row names the specific visible subject (species, variety, material, object, use) that metadata can lead with. This is a note for RS-PS-07, not metadata.
- **Duplicate check basis (brief criterion 4; DL-PS-1 clause 5.1, 5.2; F-0008).** Every shot was compared with (a) the 10 canary subjects: SUR-S02 orange with kiwi interior, SUR-S09 pear in a knitted scarf, HOME-S06 house model with solar panels, HOME-S13 frosted LED bulb on a cord, GRAD-S04 mortarboard on a piggy bank, GRAD-S11 gold tassel, FARM-S14 water droplets on a lettuce leaf, MOM-S15 peonies in a ceramic pitcher (Adobe rejected, similar content, DR-0156), MOM-S08 single pink ranunculus on linen, BG-S13 bokeh on plum; (b) for caution, the three KEEP files left in the agency upload areas (A-1012 GRAD-S08 single mortarboard on grey, A-1017 FARM-S05 microgreen tray, A-1025 BG-S11 soap-bubble film; A-0017 r17 section 1); and (c) all 120 A-0011 r3 pilot rows. "Repeat" means the same subject and the same composition idea, i.e. a shot a reviewer would consider the same (DC-PS clause 8.1). Each theme section ends with its check table.

## 1. Order and timing

| order | theme | code | shots | live-by note |
|---|---|---|---|---|
| 1 | Mother's Day 2027 still life | MOM | 10 | US Mother's Day Sun 9 May 2027 (K10, derived). Files live at Adobe by about 9 Feb 2027 (DR-0049; A-0021 r2 section D). Generate first. |
| 2 | Graduation 2027 still life | GRAD | 10 | Season from about 1 May 2027 (estimate, A-0021 r2 section D). Files live at Adobe by about 1 Feb 2027 (DR-0056). Generate first, with MOM. |
| 3 | Surreal/playful still life | SUR | 9 | evergreen |
| 4 | Father's Day 2027 still life | FATH | 8 | Sun 20 Jun 2027 (derived, A-0021 r2). Adobe live-by about 20 Mar 2027. |
| 5 | Product podium / display backgrounds | POD | 6 | evergreen. Dreamstime: only nameable-subject items, after the DR-0149(3) hold lifts (A-0021 r2 section G5). |
| 6 | Sustainable food / vertical farming | FARM | 7 | evergreen |
| | **total** | | **50** | allocation per A-0021 r2 and DR-0155, DR-0157 |

Dreamstime is on hold for all themes (DR-0149(3)); nothing here changes that.

## 2. Changes from the A-0021 r2 concept tables

The shot list follows A-0021 r2 G1–G6 in its listed order. These concepts were replaced or re-specified; every change is required by DR-0156, by the brief's constraints, or by the duplicate check (RS-PS-02 clause 4.1, "no duplicates of existing portfolio concepts").

| A-0021 concept | new shot | change | reason |
|---|---|---|---|
| G1 #1 ranunculus and sweet peas in a ceramic vase | MOM-B2-S01 | Vessel changed to a wide, low stoneware bowl (low centrepiece); sage linen, off-white wall | Distance from MOM-S15 (bouquet in a tall ceramic pitcher, rejected as similar, DR-0156). |
| G1 #4 peony border | MOM-B2-S04 | Re-specified: header band of white anemones and grape hyacinth, top-down, pale-blue paper | DR-0156 (peony replaced; distinct named species). Header-band form keeps it apart from pilot MOM-S05 (loose frame around an empty centre) and MOM-S18 (garland). |
| G1 #5 lavender tea | MOM-B2-S05 | Setting changed from window light on a sill to a stone countertop | Distance from pilot MOM-S03 (stem in glass on a sunlit windowsill). |
| G1 #6 macarons and lilac | MOM-B2-S06 | No teapot or cups; indoor counter | Distance from pilot MOM-S06 (afternoon tea with macarons). |
| G1 #7 basil, thyme, blank seed packets, empty garden gloves | MOM-B2-S07 | Gloves and seed packets removed; trowel and twine added | Gloves read as hands (DR-0054; A-0011 r3 rule); packets are pseudo-text prone (DL-PS-1 clause 3.1). |
| G1 #8 spa set with petals | MOM-B2-S08 | Petals named as dried calendula | Distinct named species (DR-0156 (2)); avoids rose petals (pilot MOM-S10). |
| G1 #9 gift bag with tulips | MOM-B2-S09 | Tulips changed to freesias | Distinct species: tulips are in pilot MOM-S03, S09, S19. |
| G2 #3 diploma, key, small plant | GRAD-B2-S03 | Plant named as Pilea | Nameable subject (AM-0018); avoids the succulent of pilot GRAD-S03. |
| G2 #5 preschool cap, crayons | GRAD-B2-S05 | Crayons unwrapped (no paper sleeves) | Sleeve text risk (DL-PS-1 clause 4.4). |
| G2 #6 STEM: goggles and breadboard | GRAD-B2-S06 | Breadboard replaced by a plain Erlenmeyer flask with no scale | Breadboards carry printed row and column labels (DL-PS-1 clause 3.1). |
| G2 #7 cap on laptop with a mug | GRAD-B2-S07 | Mug removed; evening desk-lamp scene | Distance from pilot GRAD-S15 (cap on notebooks with a mug and plant). |
| G2 #8 gold confetti border on navy | GRAD-B2-S08 | Re-specified: white and silver curled streamers on pale sage | Too close to pilot GRAD-S06 (cap, gold confetti, navy) and GRAD-S17. |
| G2 #9 balloon arch over an empty dessert table | GRAD-B2-S09 | Plain two-tier cake with a fondant mortarboard added; re-rated high | Graduation signal; balloon repetition plus foil-numeral risk counts as several risks (scale in section 0). |
| G3 #2 monstera from a teacup | SUR-B2-S02 | Re-specified: monstera leaf from a cracked eggshell in an egg cup | Plant-in-cup repeats pilot SUR-S16 (cactus in a cappuccino cup). |
| G3 #3 viola and pansy ice pop | SUR-B2-S03 | Petals changed to nasturtium and cornflower; re-rated medium (ice translucency) | Violas are used in MOM-B2-S03; refraction is a named risk on the scale. |
| G3 #6 pineapple in a striped scarf | SUR-B2-S06 = reserve G3 #10 | Replaced by the watermelon-pool reserve | Fruit in a knitted scarf repeats canary SUR-S09 (pear in a knitted scarf, accepted at Adobe as A-1016). |
| G3 #8 toast lifted by balloons | SUR-B2-S08 | Re-specified: toast descending under a napkin parachute | Balloon-lift gag repeats pilot SUR-S10 (strawberry lifted by balloons). Reserve G3 #11 (paper boat in tea) repeats pilot SUR-S03, so it could not be used. |
| G3 #9 donut as a pool ring | SUR-B2-S09 | Re-specified: cactus carved from ice, melting in hard sun | Exact repeat of pilot SUR-S04 (glazed doughnut as a swim ring). No usable reserve left. |
| G4 #1 golf ball with ribbon | FATH-B2-S01 | Re-rated low → medium | Golf balls commonly carry printed marks (same basis as pilot SUR-S11's tennis ball). |
| G4 #4 pour-over kit | FATH-B2-S04 | Generic cone dripper and plain carafe; no hourglass flask | Avoids a distinctive branded brewer shape (trade dress, L6 clause 2.2). |
| G5 #4 peony-framed podium | POD-B2-S04 | Re-specified: pink cylinder framed by white cherry-blossom branches; rated medium | DR-0156 (peony replaced with a different named species); blossom repetition named. |
| G6 #2 basil and mint crates top-down | FARM-B2-S02 | Re-specified: low side view of a short stack of crates with spearmint and flat-leaf parsley; rated medium (crate grid) | Top-down crate of greens on a stainless table repeats pilot FARM-S04 V2. |
| G6 #3 microgreen trays | FARM-B2-S03 | Re-specified as a top-down three-species comparison | Single-tray microgreens repeat pilot FARM-S05 (and KEEP file A-1017). |
| G6 #4 butterhead in a net cup in a channel | FARM-B2-S04 | Re-specified: root-zone close-up of red oak-leaf lettuce through a clear channel wall | Repeats pilot FARM-S01 and FARM-S11. |
| G6 #5 strawberries in grow towers | FARM-B2-S05 | Re-specified: bumblebee pollinating a strawberry flower indoors | Repeats pilot FARM-S15 (tower garden with strawberries) and FARM-S16. Reserves G6 #8 (rooftop beds) and #9 (container farm) repeat pilot FARM-S10 and FARM-S09, so they could not be used. |
| G6 #6 bean jars with blank lids and labels | FARM-B2-S06 | Labels removed entirely | Pseudo-text risk (DL-PS-1 clause 3.1). |

All other A-0021 concepts are used as specified, with copy space and composition adapted to the allowed ratios.

---

## 3. MOM — Mother's Day 2027 still life (live by about 9 Feb 2027 at Adobe)

**Summary.** Ten text-free Mother's Day still lifes for florists, garden centres, brunch, spa and jewellery promos, with blank copy space. Every floral shot names a distinct species; none uses peonies (DR-0156). Use cases: ADV 3, WEB 2, SOC 2, BLOG 1, PACK 1, PRES 1 (6 of 6).

| shot ID | use case | description (subject; setting; composition; lighting; mood) | orientation | copy space | variant axes (≤ 3, later batches) | QC risk | canary | nameable subject (AM-0018) |
|---|---|---|---|---|---|---|---|---|
| MOM-B2-S01 | ADV | Low centrepiece of coral ranunculus and white sweet peas, roughly equal in mass, in a wide, low matte-white stoneware bowl (not a pitcher or tall vase); pale sage linen tablecloth against a warm off-white wall; eye-level 3/4 view, bowl in the right third; soft window light from the left; fresh, tender | 3:2 | left two-thirds | viewpoint (eye-level 3/4 ↔ 30° high); scale (whole bowl ↔ close on blooms); arrangement (low dome ↔ loose trailing) | low — single arrangement, plain matte bowl; petal structure checked at curation | no | coral ranunculus (Ranunculus asiaticus), white sweet pea (Lathyrus odoratus), low stoneware bowl centrepiece |
| MOM-B2-S02 | WEB | Potted pink mophead hydrangea, its pot wrapped in plain kraft paper tied with a cream satin ribbon, no tag; painted white wooden porch step, plain siding softly out of focus behind, no door, number, mailbox or house front in frame; low side view, pot in the right half; soft morning daylight; welcoming | 16:9 | left half | viewpoint (low side ↔ 3/4 from above); scale (pot and step ↔ close on blooms and bow) | low — single potted plant on a plain step; nothing text-prone in frame | **yes (MOM canary)** | pink mophead hydrangea (Hydrangea macrophylla) gift plant, kraft-wrapped pot |
| MOM-B2-S03 | BLOG | Short stack of buttermilk pancakes topped with blueberries, raspberries and a few edible violas, on a plain white plate; light linen on a pale wood table; 45° view, plate in the lower right; bright morning light; homemade, caring | 4:3 | upper left | viewpoint (45° ↔ top-down); scale (plate and table ↔ close on stack top) | low — simple food on a plain plate | no | pancakes, blueberries, raspberries, edible viola (Viola tricolor) flowers |
| MOM-B2-S04 | WEB | Header-band floral: a loose spray of white anemones with dark centres and a few blue grape-hyacinth stems laid across the top edge, stems pointing down; plain pale-blue paper below; top-down; even soft light; fresh spring | 21:9 | lower two-thirds | arrangement (sparse spray ↔ fuller band); scale (whole stems ↔ blooms-only close crop) | medium — repeated muscari florets (DL-PS-1 clause 4.3); mitigation: anemones dominant, only a few muscari stems | no | white anemone (Anemone coronaria), grape hyacinth (Muscari) |
| MOM-B2-S05 | SOC | Lavender herbal tea in a clear glass cup and saucer beside a small bundle of dried lavender tied with twine; pale stone countertop against a soft lilac wall; eye-level, cup in the lower left; soft diffuse light from the left; calm self-care | 3:4 | top half and right | viewpoint (eye-level ↔ top-down); scale (cup and bundle ↔ close on cup rim) | medium — glass and liquid refraction (DL-PS-1 clause 4.2) | no | lavender tea, dried English lavender (Lavandula angustifolia) bundle |
| MOM-B2-S06 | PACK | Pastel macarons (pink, pistachio, lemon) on a two-tier white cake stand, a sprig of purple lilac lying beside it; white marble counter against a soft lilac wall; eye-level, stand in the right half; soft daylight; sweet, festive | 1:1 | left half | viewpoint (eye-level ↔ 30° high); arrangement (full stand ↔ a few macarons and the sprig in close-up) | medium — repeated round shapes (DL-PS-1 clause 4.3); mitigation: a few macarons per tier, shallow depth of field | no | French macarons, common lilac (Syringa vulgaris), cake stand |
| MOM-B2-S07 | ADV | Garden gift: sweet basil and common thyme in two plain terracotta pots tied with jute twine, a small wooden-handled trowel beside them; weathered wooden potting bench; top-down, objects in the left two-thirds; soft overcast daylight; earthy, thoughtful | 3:2 | right third | viewpoint (top-down ↔ eye-level); scale (bench ↔ close on pots) | low — plain pots and tool; no packets, no gloves | no | sweet basil (Ocimum basilicum), common thyme (Thymus vulgaris), terracotta pots, garden trowel |
| MOM-B2-S08 | PRES | Unbranded spa set: two plain white unlabelled jars, rolled white cotton towels, a bar of plain soap, scattered dried calendula petals and a rosemary sprig; light travertine surface; top-down, objects along the edges; soft diffuse light; relaxing | 16:9 | centre | arrangement (edge frame ↔ cluster on one side); scale (full set ↔ close on jar and petals) | medium — blank jars and soap may attract pseudo-text or logos (DL-PS-1 clause 3.1) | no | spa gift set, dried calendula (Calendula officinalis) petals, rolled cotton towels, plain soap bar |
| MOM-B2-S09 | SOC | Plain kraft paper gift bag (no print, twisted paper handles) with white tissue paper and a bunch of yellow freesias rising from it; pale pink seamless backdrop; eye-level, bag in the left third; soft daylight; cheerful | 4:3 | right half | viewpoint (eye-level ↔ 3/4 from above); scale (whole bag ↔ close on freesias and tissue) | medium — bag surface may attract printed text or a logo (DL-PS-1 clause 3.1) | no | yellow freesia (Freesia) bouquet, kraft gift bag |
| MOM-B2-S10 | ADV | Freshwater pearl necklace spilling from an open, blank dusty-pink velvet box onto blush silk; close 3/4 view, objects in the lower half; soft studio light with a gentle sheen; elegant | 3:4 | top half | viewpoint (3/4 ↔ top-down); arrangement (in box ↔ strand draped across silk) | medium — strand continuity and pearl uniformity (DL-PS-1 clause 4.2) | no | freshwater pearl necklace, velvet jewellery box, blush silk |

**Duplicate and DR-0156 check (MOM).**

| shot | compared with | result |
|---|---|---|
| S01 | MOM-S15 (peonies, tall pitcher, all-pink, 9:16); MOM-S08 (single pink ranunculus flat lay); MOM-S01 (peony and ranunculus bouquet in kraft, lying) | Not a repeat. No peony; low bowl, not a pitcher; mixed arrangement at eye level, not a single flat-lay bloom. It shares the ranunculus species with accepted canary A-1008, but not the composition. |
| S02 | MOM-S07 (potted orchid in kraft on an indoor sideboard) | Not a repeat: different species, outdoor porch, low side view. |
| S03 | MOM-S04 (breakfast tray in bed) | Not a repeat: plated pancakes on a table, no bed or tray. |
| S04 | MOM-S05 (petals framing an empty centre on blush); MOM-S18 (pink and white garland along the bottom edge) | Not a repeat: whole stems as a top header band, blue and white palette, anemone and muscari. No peony. |
| S05 | MOM-S03 (single tulip in glass on a sunlit windowsill) | Not a repeat: tea in glass on a stone counter, lavender. |
| S06 | MOM-S06 (afternoon tea with macarons, teapot, cups, lily of the valley, terrace); SUR-S14 (macaron tower) | Not a repeat: cake stand only, indoors, lilac. |
| S07 | FARM-S12 (isolated basil on white) | Not a repeat: gift potting-bench scene, two herbs in pots. |
| S08 | MOM-S13 (blank gift box); MOM-S10 (rose-petal heart) | Not a repeat. |
| S09 | MOM-S02 (hat box of roses), MOM-S20 (wrapped gift and carnations) | Not a repeat: gift bag with freesias. |
| S10 | none similar | Not a repeat. |

Species per floral shot: S01 ranunculus and sweet pea · S02 hydrangea · S03 viola · S04 anemone and grape hyacinth · S05 lavender · S06 lilac · S08 calendula · S09 freesia. All distinct; none peony-dominant; no peony anywhere. S07 (herbs) and S10 (pearls) are not floral. None of the 10 canary subjects or U1–U3 files is repeated.

---

## 4. GRAD — Graduation 2027 still life (live by about 1 Feb 2027 at Adobe)

**Summary.** Ten graduation still lifes for schools by discipline (nursing, law, preschool, science), banks and real estate ("next chapter"), online degrees, invitations and party retail. Caps and diplomas appear as objects only; diplomas are rolled and tied; no crests, years, numbers or charms. Use cases: ADV 2, BLOG 2, WEB 2, SOC 2, PRES 1, PACK 1 (6 of 6).

| shot ID | use case | description (subject; setting; composition; lighting; mood) | orientation | copy space | variant axes (≤ 3, later batches) | QC risk | canary | nameable subject (AM-0018) |
|---|---|---|---|---|---|---|---|---|
| GRAD-B2-S01 | PRES | Nursing graduation: a black mortarboard with a black tassel beside a generic stethoscope (plain black tubing, plain silver chest piece, no markings) loosely coiled; light blue surface; top-down, objects in the lower right; even soft light; proud, caring | 16:9 | upper left | viewpoint (top-down ↔ low 3/4); scale (both objects ↔ close on chest piece and tassel) | low — two simple objects; tubing continuity checked at curation | no | nursing graduation, mortarboard, stethoscope |
| GRAD-B2-S02 | ADV | Law graduation: a black mortarboard with a gold tassel beside a wooden gavel resting on its round sound block; dark walnut desk; low 3/4 view, objects in the right half; warm side light; serious, accomplished | 3:2 | left half | viewpoint (low 3/4 ↔ top-down); scale (both objects ↔ close on gavel head and tassel) | low — two plain wooden and fabric objects | **yes (GRAD canary)** | law school graduation, wooden gavel and sound block, mortarboard |
| GRAD-B2-S03 | BLOG | "Next chapter": a rolled diploma tied with a red ribbon, a single brass house key with a plain blade and bow, and a small Chinese money plant in a plain white pot; light oak shelf against a white wall; side view, objects in the right third; soft daylight; hopeful | 16:9 | left two-thirds | viewpoint (side ↔ top-down); arrangement (row ↔ key resting on the diploma) | low — plain objects; the rolled diploma shows no text | no | rolled diploma, house key, Chinese money plant (Pilea peperomioides) |
| GRAD-B2-S04 | WEB | A black mortarboard on a smooth blue gradient backdrop with a white paper plane lifting off from its brim into the space above; side view, cap in the lower left; soft studio light; ambitious | 21:9 | upper right | viewpoint (side ↔ 3/4 high); focal design (plane on brim ↔ plane in flight away from the cap) | low — two simple forms on a plain gradient | no | mortarboard, paper airplane, career-launch concept |
| GRAD-B2-S05 | SOC | Preschool graduation: a small pastel-yellow mortarboard with tassel, a few unwrapped wax crayons (no paper sleeves) and a tiny rolled diploma tied with ribbon; white paper surface; top-down, objects in the left half; bright even light; playful | 1:1 | right half | arrangement (cluster ↔ loose line); scale (all objects ↔ close on cap and crayons) | medium — crayons repeat and may pick up sleeve text (DL-PS-1 clause 4.4); unwrapped only | no | preschool / kindergarten graduation, wax crayons, small mortarboard |
| GRAD-B2-S06 | BLOG | Science graduation: a black mortarboard beside clear safety goggles and a plain glass Erlenmeyer flask of green liquid with no measurement scale, numerals or printing; white lab bench; top-down, objects in the lower two-thirds; cool even light; curious | 3:2 | top third | viewpoint (top-down ↔ eye-level); scale (three objects ↔ close on flask and goggles) | medium — glassware attracts scale lines and numerals (must be plain; DL-PS-1 clause 3.1); liquid refraction | no | STEM / chemistry graduation, Erlenmeyer flask, safety goggles |
| GRAD-B2-S07 | ADV | Online degree: a black mortarboard resting on a closed, plain matte-grey laptop with no logo, on a home desk beside a desk lamp's warm glow; dark window softly behind (evening); 3/4 eye-level, objects in the left half; cosy, focused | 4:3 | right half | viewpoint (3/4 ↔ top-down); scale (desk scene ↔ close on cap and laptop edge) | medium — laptop lids attract logos; any logo is a discard (DL-PS-1 clause 3.1) | no | online degree, closed laptop, desk lamp, mortarboard |
| GRAD-B2-S08 | PACK | Invitation background: white and silver curled paper streamers forming a loose frame around a blank centre, a small black mortarboard in the upper right corner; pale sage surface; top-down; even light; celebratory | 3:4 | centre | arrangement (full frame ↔ two opposite corners only); scale (fine curls ↔ broad ribbons) | medium — streamer-curl continuity and visual noise (DL-PS-1 clause 4.3) | no | graduation invitation background, curled paper streamers |
| GRAD-B2-S09 | SOC | Graduation party: an arch of plain matte black, white and metallic gold balloons (no print, numerals, letters or foil shapes) over a dessert table with a plain white two-tier cake topped by a small fondant mortarboard; pale plain wall, empty room; wide eye-level view, arch across the top, cake centred low; bright soft light; festive | 2:3 | centre, inside the arch above the cake | viewpoint (eye-level wide ↔ low close on the cake); scale (whole arch ↔ partial arch edge) | high — many repeated balloons (DL-PS-1 clause 4.3) plus numeral or letter foil risk (clause 3.1, 4.4) plus people intrusion invited by a party scene (the room must be empty); mitigation: plain matte balloons, far balloons soft, no guests | no | graduation party, balloon arch, two-tier cake with fondant mortarboard |
| GRAD-B2-S10 | WEB | School-to-work: a black mortarboard hanging on a wall-mounted wooden coat hook beside a plain canvas backpack with no logo, patches or tags; plain light-grey wall; eye-level, objects in the right third; soft daylight; transition | 3:2 | left two-thirds | viewpoint (eye-level ↔ low 3/4); scale (hook and bag ↔ close on cap and strap) | medium — backpack trade dress and logo risk (DL-PS-1 clause 3.1) | no | mortarboard on coat hook, canvas backpack |

**Duplicate check (GRAD).**

| shot | compared with | result |
|---|---|---|
| S01, S02 | GRAD-S01 (cap on a rolled diploma); GRAD-S04 canary (cap on a piggy bank) | Not a repeat: new co-subjects (stethoscope, gavel) carry a different concept and use case. |
| S03 | GRAD-S03 (gift box, cap, succulent); GRAD-S15 (cap on notebooks, plant, mug) | Not a repeat: no cap; key and diploma "next chapter" concept, Pilea. |
| S04 | GRAD-S08 / A-1012 (single cap on grey) | Not a repeat: paper plane and blue gradient make a different concept (career launch); 21:9. |
| S05 | GRAD-S12 (cupcakes with chocolate caps) | Not a repeat. |
| S06 | GRAD-S10 (cap on a globe) | Not a repeat. |
| S07 | GRAD-S15 (cap on notebooks with a mug) | Not a repeat: closed laptop, evening lamp light, no mug. |
| S08 | GRAD-S06 (cap, diploma, gold confetti on navy); GRAD-S17 (cap with gold confetti on dark) | Not a repeat: streamer frame on pale sage, small corner cap, silver and white. |
| S09 | GRAD-S14 (cap on a chair with balloons); GRAD-S12 (cupcakes) | Not a repeat: balloon arch and cake table. |
| S10 | GRAD-S05 (gown on a hanger with a cap on a stool) | Not a repeat: coat hook and backpack, no gown. |

No shot repeats GRAD-S11 (tassel close-up) or any other canary or U1–U3 file. Note: 9 of 10 GRAD shots include a mortarboard; each differs in co-subject, setting and composition (DL-PS-1 clause 5.1; F-0008), which is the limit named under Known limitations.

---

## 5. SUR — Surreal/playful still life (evergreen)

**Summary.** Nine single-gag surreal still lifes on plain pastel or neutral backdrops, for ads, social, blog headers and presentations. No artist styles, famous compositions, miniature figures or food landscapes. Use cases: ADV 2, BLOG 2, SOC 2, PACK 1, WEB 1, PRES 1 (6 of 6).

| shot ID | use case | description (subject; setting; composition; lighting; mood) | orientation | copy space | variant axes (≤ 3, later batches) | QC risk | canary | nameable subject (AM-0018) |
|---|---|---|---|---|---|---|---|---|
| SUR-B2-S01 | ADV | A crisp waffle cone holding a scoop made of a fluffy white cumulus cloud; pastel blue seamless backdrop; eye-level, cone in the lower left; soft diffuse light; dreamy | 4:3 | right half | viewpoint (eye-level ↔ low); scale (whole cone ↔ close on the cloud scoop) | low — single object with a soft cloud | no | waffle cone, cumulus cloud scoop |
| SUR-B2-S02 | BLOG | A single young monstera leaf unfurling from a cracked white eggshell resting in a plain white egg cup; pale terracotta backdrop; 3/4 view, egg cup in the right third; soft light; new growth | 16:9 | left two-thirds | viewpoint (3/4 ↔ eye-level); scale (egg cup and leaf ↔ close on the shell crack) | low — single simple object; leaf shape checked | no | monstera (Monstera deliciosa) leaf, eggshell, egg cup |
| SUR-B2-S03 | PACK | An ice pop on a plain wooden stick with nasturtium and cornflower petals frozen inside clear ice, lying on a pastel pink surface; top-down, ice pop in the left half; bright soft light; fresh | 1:1 | right half | arrangement (single ↔ a pair crossing); scale (whole pop ↔ close on frozen petals) | medium — ice translucency and refraction (DL-PS-1 clause 4.2) | no | floral ice pop, nasturtium (Tropaeolum majus) and cornflower (Centaurea cyanus) petals |
| SUR-B2-S04 | ADV | A generic wingback armchair upholstered entirely in pink cotton candy; plain pastel lilac walls and floor; eye-level, chair in the left third; soft light; comfy humour | 3:2 | right two-thirds | viewpoint (eye-level ↔ 3/4 high); scale (whole chair ↔ close on the cotton-candy texture) | low — single object, generic chair shape | no | cotton candy armchair |
| SUR-B2-S05 | SOC | A lemon wearing a tiny knitted cream wool turtleneck sweater; pastel yellow backdrop; eye-level, lemon in the lower half; soft studio light; cosy, winter vitamins | 3:4 | top half | viewpoint (eye-level ↔ 3/4 high); scale (whole lemon ↔ close on knit collar) | medium — knit-texture continuity (DL-PS-1 clause 4.3) | no | lemon in a knitted sweater, winter vitamins |
| SUR-B2-S06 | WEB | A hollowed watermelon half filled with clear water as a tiny pool, a plain yellow rubber duck floating in it; pale aqua surface; 45° view, watermelon in the right third; bright summer light | 21:9 | left two-thirds | viewpoint (45° ↔ top-down); scale (whole melon ↔ close on duck and rind edge) | medium — water surface and refraction in the rind bowl (DL-PS-1 clause 4.2) | no | watermelon pool, rubber duck, summer |
| SUR-B2-S07 | BLOG | A small grey rain cloud hovering over a plain white cup of black coffee, raining into it; plain light-grey backdrop and surface, no café setting; side view, cup in the lower third; soft, slightly moody light; Monday burnout | 2:3 | top half | viewpoint (side ↔ 30° high); scale (cloud and cup ↔ close on rain hitting the coffee) | medium — rain streaks and liquid surface (DL-PS-1 clause 4.2) | no | coffee cup, rain cloud, burnout concept |
| SUR-B2-S08 | PRES | A slice of toast drifting down under a small white paper-napkin parachute after popping from a plain chrome toaster (no brand, no dial markings); pale blue backdrop; side view, toaster in the lower right, toast mid-air near the centre; bright soft light; "soft landing" | 16:9 | upper left | viewpoint (side ↔ low); focal design (toast high in the air ↔ toast just landing beside the toaster) | medium — parachute line attachment physics (DL-PS-1 clause 4.2); toaster markings must be absent | no | toast, toaster, paper parachute, soft-landing concept |
| SUR-B2-S09 | SOC | A small cactus carved from clear pale-green ice, melting into a puddle; terracotta-coloured seamless surface and backdrop; eye-level, cactus in the lower centre; hard summer sun with a crisp shadow; heatwave humour | 9:16 | top third | viewpoint (eye-level ↔ low); scale (cactus and puddle ↔ close on drips) | medium — ice translucency and melt-water refraction (DL-PS-1 clause 4.2) | no | ice cactus, heatwave, summer heat |

**Duplicate check (SUR).**

| shot | compared with | result |
|---|---|---|
| S01 | SUR-S05 (cloud rising from a teacup); SUR-S13 (cone on a lemon) | Not a repeat: cloud as an ice-cream scoop, a different object and gag. |
| S02 | SUR-S16 (cactus in a cappuccino cup); SUR-S07 (terrarium in a bulb) | Not a repeat after re-specification (eggshell, not a cup). |
| S03 | none similar | Not a repeat. |
| S04 | none similar | Not a repeat. |
| S05 | **SUR-S09 canary (pear in a knitted scarf; accepted at Adobe as A-1016)** | Same family (fruit in knitwear), not the same shot: different fruit, garment, colour and use. Family count in the portfolio after this batch: 2, within Adobe's 3 similar (F-0008; DL-PS-1 clause 5.1). The pineapple-in-scarf concept (A-0021 G3 #6) was dropped to keep this family at 2. |
| S06 | SUR-S04 (doughnut as a swim ring) | Not a repeat: the fruit is the pool, not the float; duck subject. |
| S07 | SUR-S05 (white cloud as steam from a teacup); SUR-S03 (paper boat in coffee) | Not a repeat: rain cloud raining into the cup, different action and mood. |
| S08 | SUR-S10 (strawberry lifted by balloons) | Not a repeat after re-specification (descending under a parachute, toaster). |
| S09 | SUR-S04; SUR-S16 | Not a repeat after re-specification. |

No shot repeats SUR-S02 (orange with kiwi interior) or any other canary or U1–U3 file.

---

## 6. FATH — Father's Day 2027 still life (Adobe live-by about 20 Mar 2027)

**Summary.** Eight unbranded gift-and-hobby still lifes tied to NRF's top gift categories (outing, clothing, grilling, hobbies; A-0021 r2 N2) for retail, BBQ, outdoor, café and grooming promos. Plain tools and gear only; no logos or signature handle colours. Use cases: ADV 2, SOC 2, WEB 1, BLOG 1, PACK 1, PRES 1 (6 of 6).

| shot ID | use case | description (subject; setting; composition; lighting; mood) | orientation | copy space | variant axes (≤ 3, later batches) | QC risk | canary | nameable subject (AM-0018) |
|---|---|---|---|---|---|---|---|---|
| FATH-B2-S01 | ADV | A white golf ball (plain dimples, no printed logo, number or line) on a plain wooden tee with a small navy satin bow tied around the tee; close-cut green turf; low macro, ball in the lower centre; morning sun, soft background blur; sporty, celebratory | 3:2 | top half | viewpoint (low macro ↔ 3/4 high); scale (ball and tee ↔ wider turf) | medium — golf balls commonly carry brand marks or numbers; any mark is a discard (DL-PS-1 clause 3.1) | no | golf ball on a tee, gift bow, golf turf |
| FATH-B2-S02 | WEB | Two ribeye steaks with rosemary sprigs on a charcoal grill grate, light smoke rising; no grill lid or branded parts in frame; close 3/4 view, steaks in the lower two-thirds; warm firelight; appetising | 16:9 | top third | viewpoint (3/4 ↔ top-down); scale (steaks ↔ close on sear marks and rosemary) | medium — grate geometry and smoke (DL-PS-1 clause 4.2, 4.3) | no | ribeye steak, rosemary, charcoal grill |
| FATH-B2-S03 | BLOG | A plain unmarked fly-fishing reel and a few dry flies on weathered dock planks; top-down, objects in the right two-thirds; soft lake-morning light; calm | 16:9 | left third | arrangement (reel with flies ↔ flies only in close-up); scale | medium — reels may carry engraving or trade dress; must be plain (DL-PS-1 clause 3.1) | no | fly-fishing reel, dry flies, wooden dock |
| FATH-B2-S04 | SOC | Pour-over coffee set: a generic white ceramic cone dripper on a plain straight-sided glass carafe (not an hourglass-shaped flask), coffee beans scattered on a walnut board; 45° view, objects in the right half; morning window light; slow ritual | 1:1 | left half | viewpoint (45° ↔ eye-level); scale (set ↔ close on dripper and beans) | medium — glass refraction (DL-PS-1 clause 4.2); avoid distinctive branded brewer shapes (L6 clause 2.2) | no | pour-over coffee, ceramic cone dripper, coffee beans, walnut board |
| FATH-B2-S05 | PACK | An open plain grey gift box holding a folded navy silk tie, a plain brown leather wallet with no embossing and plain silver cufflinks with no monogram; top-down, box in the left half; soft even light; refined | 4:3 | right half | arrangement (all in box ↔ items laid out beside the box); scale | medium — logo, embossing or monogram risk (DL-PS-1 clause 3.1) | no | navy silk tie, leather wallet, silver cufflinks, gift box |
| FATH-B2-S06 | PRES | Wooden workbench with plain hand tools (claw hammer, wooden-handled screwdrivers, a block plane; no tape measure, rulers or brand-colour handles) and a gift wrapped in plain kraft paper with twine; 3/4 view, objects in the left half; warm workshop light; handy | 16:9 | right half | viewpoint (3/4 ↔ top-down); scale (bench ↔ close on gift and plane) | medium — tool trade dress (signature handle colours) and markings (DL-PS-1 clause 3.1) | no | woodworking hand tools, workbench, kraft-wrapped gift |
| FATH-B2-S07 | ADV | Unbranded wet-shave kit: a plain chrome safety razor, a shaving brush with a wooden handle and a plain amber glass bottle with no label, on dark slate; top-down, objects in the lower half; soft side light; classic grooming | 3:2 | top half | arrangement (row ↔ loose cluster); scale (kit ↔ close on brush and razor) | medium — engraving or pseudo-text on razor or bottle (DL-PS-1 clause 3.1) | no | safety razor, shaving brush, slate |
| FATH-B2-S08 | SOC | A plain enamel camp mug (no print) and an unbranded metal camp lantern beside a small campfire in a generic forest clearing at dusk; low side view, objects in the lower left; warm firelight against blue dusk; adventurous | 4:3 | upper right | viewpoint (low side ↔ 3/4 high); scale (scene ↔ close on mug with fire glow) | medium — fire and flame rendering plus lantern trade dress (DL-PS-1 clause 4.3, 3.1); no people at the fire | no | enamel camping mug, camp lantern, campfire |

**Duplicate check (FATH).** No Father's Day concept exists in the pilot (A-0011 r3) or among the canary or U1–U3 files. Nearest pilot rows checked: SUR-S11 (tennis ball in an avocado; different subject, sport and gag) for S01; SUR-S03 and SUR-S16 (coffee cups as surreal props) for S04. No repeats.

---

## 7. POD — Product podium / display backgrounds (evergreen)

**Summary.** Six empty product-staging scenes for cosmetics, eco products and e-commerce mockups, each with a nameable material for metadata specificity (A-0021 r2 section F; DR-0155 kept podiums). No products, no text. Use cases: ADV, WEB, SOC, PACK, PRES, BLOG (6 of 6).

| shot ID | use case | description (subject; setting; composition; lighting; mood) | orientation | copy space | variant axes (≤ 3, later batches) | QC risk | canary | nameable subject (AM-0018) |
|---|---|---|---|---|---|---|---|---|
| POD-B2-S01 | ADV | Two travertine cylinder plinths of different heights side by side, a soft generic leaf shadow falling across a warm beige wall; straight-on view, plinths in the lower centre; warm sunlight; calm luxury | 4:3 | top half above the plinths | viewpoint (straight-on ↔ 3/4); arrangement (two plinths ↔ one plinth) | low — simple stone forms, a soft shadow | no | travertine cylinder plinths, leaf shadow |
| POD-B2-S02 | WEB | A round oak log-slice podium on a bed of cushion moss with a few fern fronds; forest-green backdrop; 3/4 view, podium in the right half; soft diffuse light; natural | 16:9 | top and left | viewpoint (3/4 ↔ eye-level); scale (podium and moss ↔ wider scene) | low — organic forms, no text surfaces | no | oak wood-slice podium, cushion moss, fern fronds |
| POD-B2-S03 | SOC | A green terrazzo block with a dried fan-palm leaf leaning behind it; warm sand backdrop; 3/4 view, block in the left half; hard sun with a crisp shadow; summery | 1:1 | right half | viewpoint (3/4 ↔ straight-on); scale (block and leaf ↔ close on terrazzo chips) | low — random terrazzo chips forgive irregularity | no | green terrazzo block, dried fan-palm leaf |
| POD-B2-S04 | PACK | A pale pink cylinder podium framed by arching branches of white cherry blossom entering from both sides; blush backdrop; front view, podium in the lower centre; soft diffuse light; spring | 3:4 | centre top | arrangement (branches both sides ↔ one side only); scale | medium — many small blossoms repeat (DL-PS-1 clause 4.3); mitigation: a few branches, blossoms kept to the frame edges, shallow depth of field | no | white cherry blossom (Prunus serrulata) branches, pink cylinder podium |
| POD-B2-S05 | PRES | A pastel peach matte plaster arch with a sphere and a low plinth in front of it; peach backdrop; front view, set in the centre; soft studio light; playful | 16:9 | left and right thirds and top | arrangement (arch, sphere, plinth ↔ arch and plinth only); viewpoint (front ↔ 3/4) | low — simple geometric forms | no | plaster arch, sphere and plinth display set |
| POD-B2-S06 | BLOG | A round grey basalt stone platform standing in shallow, gently rippled water; aqua backdrop; low eye-level view, platform in the lower centre; soft caustic light; hydrating, fresh | 3:2 | top half | viewpoint (low eye-level ↔ 3/4 high); scale | medium — water refraction and ripples (DL-PS-1 clause 4.2) | no | basalt stone platform in water |

**Duplicate check (POD).** No podium concept exists in the pilot. Nearest pilot rows checked: BG-S18 (iridescent glass spheres) and BG-S09 (pearlescent surface) for S05 and S06; MOM-S11 and MOM-S18 (rose wall, garland) for S04. No repeats. POD-B2-S04 is not peony-based (DR-0156) and uses a species not used in MOM.

---

## 8. FARM — Sustainable food / vertical farming (evergreen)

**Summary.** Seven agritech and food-production close-ups for alternative-protein, supply-chain, hydroponics, pollination and precision-agriculture buyers. No workers or hands; containers, crates and devices unmarked. Five of the seven A-0021 concepts were re-specified because the pilot already covers lettuce channels, tower gardens, microgreen trays and crate harvests (section 2). Use cases: ADV 2, PRES 1, BLOG 1, SOC 1, WEB 1, PACK 1 (6 of 6).

| shot ID | use case | description (subject; setting; composition; lighting; mood) | orientation | copy space | variant axes (≤ 3, later batches) | QC risk | canary | nameable subject (AM-0018) |
|---|---|---|---|---|---|---|---|---|
| FARM-B2-S01 | ADV | Clusters of grey oyster mushrooms fruiting from plain, unlabelled cultivation substrate blocks on a shelf of an indoor mushroom farm; side view, cluster in the right half; soft cool light; alternative protein | 3:2 | left half | viewpoint (side ↔ 3/4 high); scale (block and cluster ↔ close on gills) | low — organic forms; blocks unlabelled | no | oyster mushroom (Pleurotus ostreatus), substrate blocks |
| FARM-B2-S02 | PRES | Low side view of a short stack of plain grey ventilated harvest crates filled with freshly cut spearmint and flat-leaf parsley bunches, on a stainless packing table in a cool packing room with soft blurred LED glow behind; crates in the right third; cool clean light; supply-chain freshness | 16:9 | left two-thirds | viewpoint (low side ↔ 3/4); scale (stack ↔ close on the top crate) | medium — crate vent-grid repetition (DL-PS-1 clause 4.3); mitigation: short stack, shallow depth of field | no | spearmint, flat-leaf parsley, harvest crates, cold-chain packing |
| FARM-B2-S03 | BLOG | Top-down comparison of three microgreen trays side by side: pea shoots, purple radish microgreens and sunflower shoots; warm LED glow; trays across the lower half, edges cropped; vibrant | 16:9 | top half | viewpoint (top-down ↔ low side across the trays); arrangement (three species ↔ two species) | medium — shoot repetition (DL-PS-1 clause 4.3); mitigation: three visibly different species, partial tray crop | no | pea shoots, purple radish microgreens, sunflower microgreens |
| FARM-B2-S04 | SOC | Root-zone close-up: the long white roots of a red oak-leaf lettuce trailing into nutrient water inside a clear-walled hydroponic channel, seen side-on through the clear wall, leaves cropped at the top edge; soft LED light; technical, clean | 4:3 | right third | viewpoint (side-on ↔ slightly below); scale (roots and channel ↔ close on root tips) | medium — roots in water and refraction through the wall (DL-PS-1 clause 4.2) | no | red oak-leaf lettuce roots, hydroponic channel, nutrient water |
| FARM-B2-S05 | WEB | A bumblebee pollinating a white strawberry flower in an indoor farm, green leaves and small unripe berries soft behind; macro side view, flower in the lower right; soft LED and daylight; natural pollination | 21:9 | left two-thirds | viewpoint (side macro ↔ 3/4 above); focal design (bee on flower ↔ bee approaching) | medium — insect anatomy: legs, wings and antennae count and shape (DL-PS-1 clause 4.1 applied to animals) | no | bumblebee (Bombus terrestris), strawberry flower, biological pollination |
| FARM-B2-S06 | PACK | Plain glass jars with no labels and plain metal lids holding heirloom beans: borlotti, black turtle and cannellini; wooden pantry shelf; eye-level, jars in the lower two-thirds; soft side light; food security | 3:2 | top band | arrangement (row ↔ staggered depth); scale (three jars ↔ close on one jar) | medium — glass refraction; blank lids may attract pseudo-text (DL-PS-1 clause 3.1, 4.2) | no | borlotti, black turtle and cannellini beans in jars |
| FARM-B2-S07 | ADV | A plain grey soil-moisture probe with no display, digits, lights or text inserted in a raised bed of curly kale; low close view, probe in the right third; morning light; precision agriculture | 2:3 | top third | viewpoint (low ↔ 3/4 high); scale (probe and kale ↔ wider bed) | medium — devices attract text, digits or indicator symbols (DL-PS-1 clause 3.1, 4.4) | no | soil-moisture sensor, curly kale, raised bed |

**Duplicate check (FARM).**

| shot | compared with | result |
|---|---|---|
| S01 | none similar | Not a repeat. |
| S02 | FARM-S04 (single wooden crate of lettuce, basil and kale on stainless; V2 top-down) | Not a repeat after re-specification: stacked crates from a low side view, different species. |
| S03 | FARM-S05 / A-1017 (single microgreen tray, side macro or 45° corner) | Not a repeat after re-specification: three-species top-down comparison. |
| S04 | FARM-S01 (butterhead with roots in air); FARM-S11 (channel of lettuce heads); FARM-S14 canary (droplets on a lettuce leaf) | Not a repeat after re-specification: roots in water through a clear wall, red oak-leaf variety, heads cropped. |
| S05 | FARM-S15 (tower garden with strawberries); FARM-S16 (strawberries hanging from a gutter) | Not a repeat after re-specification: flower and bee macro, no fruit display. |
| S06 | FARM-S13 (sprouts in one jar) | Not a repeat. |
| S07 | FARM-S17 (drip irrigation) | Not a repeat. |

No shot repeats FARM-S14 or any other canary or U1–U3 file.

---

## 9. Batch totals

| theme | shots | use cases covered | QC low / medium / high | canary |
|---|---|---|---|---|
| MOM | 10 | 6 | 4 / 6 / 0 | MOM-B2-S02 |
| GRAD | 10 | 6 | 4 / 5 / 1 | GRAD-B2-S02 |
| SUR | 9 | 6 | 3 / 6 / 0 | — |
| FATH | 8 | 6 | 0 / 8 / 0 | — |
| POD | 6 | 6 | 4 / 2 / 0 | — |
| FARM | 7 | 6 | 1 / 6 / 0 | — |
| **total** | **50** | | **16 / 33 / 1** | **2** |

---

=== OUTPUT PS-MAIN-T-0027 r1 ===
stamp: K@1.0.0 DC-PS@1.0.0 L3@1.0.0 L4@1.1.0 L6@1.1.0 DL-PS-1@1.1.0 P-EXEC@1.0.0 RS-CORE-02@1.0.0 RS-PS-02@1.0.0 (+ AM-0015..AM-0018 ratified pending)
deliverable: PS-MAIN-A-0023 r1 — projects/PS-MAIN/outputs/PS-MAIN-A-0023__batch-2-shot-lists__r1.md (this file)
criteria:
 1 ✓ RS-PS-02 clause 4.1: every theme covers all 6 use cases (section 9; per-theme summaries). No IP elements: blank or unmarked props, no logos, crests, flags, monograms, branded shapes or landmarks (section 0; per-row QC notes). Variant axes ≤ 3 per shot, one image per shot (section 0). Duplicate check per theme against the 10 canary subjects, U1–U3 and A-0011 r3, with 26 A-0021 concepts changed, re-specified or re-rated to avoid repeats or meet the brief (section 2); one same-family pair (SUR-B2-S05 vs canary SUR-S09) stated and kept at 2 ≤ 3 (F-0008).
 2 ✓ Exactly 50 shots: MOM 10 · GRAD 10 · SUR 9 · FATH 8 · POD 6 · FARM 7 (section 9), IDs MOM-B2-S01..S10, GRAD-B2-S01..S10, SUR-B2-S01..S09, FATH-B2-S01..S08, POD-B2-S01..S06, FARM-B2-S01..S07.
 3 ✓ No shot asks for people, body parts, hands or gloves; people intrusion named where a scene invites it (GRAD-B2-S09, FATH-B2-S08, MOM-B2-S02 frame limits). No readable text, numbers, brands or protected designs (section 0, per-row). Ratios used: 1:1, 3:2, 2:3, 4:3, 3:4, 16:9, 9:16, 21:9 only. Every row has a copy-space entry.
 4 ✓ DR-0156: no peony in any shot; G1 #4 and G5 #4 re-specified (MOM-B2-S04 anemone and grape hyacinth; POD-B2-S04 cherry blossom); MOM floral species all distinct (section 3 species line). Check against the 10 canaries and A-0011 r3 stated per theme (check tables in sections 3–8).
 5 ✓ Every row has QC level and reason; exactly 2 canaries, both low, one MOM (S02) and one GRAD (S02); every row has a nameable-subject note (AM-0018).
 6 ✓ Order MOM, GRAD, SUR, FATH, POD, FARM with live-by notes (section 1 and section headings).
decisions taken (with citations):
 - Re-specified A-0021 concepts that repeat a pilot shot or canary (RS-PS-02 clause 2.3, 4.1; DL-PS-1 clause 5.1, 5.2). Reserves were used first where usable (SUR reserve #10); SUR reserve #11 and FARM reserves #8 and #9 themselves repeat pilot rows (SUR-S03, FARM-S10, FARM-S09), so new shots were specified within each theme's buyer use. All changes are listed in section 2 for the auditor.
 - Kept the lemon-in-sweater concept (SUR-B2-S05) as the only fruit-in-knitwear shot beside canary SUR-S09; dropped the pineapple-in-scarf concept to keep the family at 2 within F-0008's 3 similar.
 - Removed gloves (DR-0054; A-0011 r3 rule), seed packets, bean labels, the breadboard and laptop-side mug (DL-PS-1 clause 3.1; pilot distance).
 - Canary picks: MOM-B2-S02 (hydrangea) over MOM-B2-S01 because S01 shares the ranunculus species with accepted canary A-1008, so it would test a less novel subject; GRAD-B2-S02 (gavel) as the simplest low-risk GRAD shot.
 - QC levels re-rated against the A-0011 r3 scale where A-0021 differed: FATH-B2-S01 low → medium (golf-ball marks), SUR-B2-S03 low → medium (ice refraction), FARM-B2-S02 low → medium (crate grid), GRAD-B2-S09 medium → high (several risks), POD-B2-S04 low → medium (blossom repetition).
facts used: F-0008 (VERIFIED, Adobe ≤ 3 similar), F-0018 (VERIFIED, 123RF bars names, brands, dates, trademarked designs), F-0043 (VERIFIED, Gemini ratios). Calendar dates and live-by notes are taken from A-0021 r2 (accepted, DR-0157) and DR-0049 / DR-0056. Mother's Day 9 May 2027 and Father's Day 20 Jun 2027 are derived (A-0021 r2); the graduation season start is an estimate. new facts found: none.
self-check: rule set ✓ (RS-PS-02 clause 2.1–2.4, 3.1, 4.1) · L6 ✓ (no IP, artist styles, real people, prohibited or deceptive content; commercial still life only) · scope ✓ (no prompts, metadata, research or other files; only this file written)
known limitations:
 - DR-0156 (2) also asks for a check against the Principal's existing Adobe portfolio (about 30 items). That list is not in the KB, so the check was not done. It remains the Principal's confirmation before submission (DL-PS-1 clause 5.2), as in earlier manifests (E7 precedent).
 - The duplicate check is a text comparison of shot descriptions against pilot rows and canary subject lines; I did not view any image file.
 - 9 of 10 GRAD shots share the mortarboard motif. Each differs in co-subject, setting and composition, but Adobe's similar-content judgement (F-0008, DR-0156) is not published in detail, so motif density is a residual risk.
 - 26 of 50 shots differ from their A-0021 concept (section 2): most are small re-specifications (vessel, species, removed props, re-rated QC). One uses a reserve (SUR-B2-S06). These are substantially new specifications, not reserves: MOM-B2-S04, GRAD-B2-S08, SUR-B2-S02, S08, S09, POD-B2-S04, FARM-B2-S02, S03, S04, S05. Their buyer use follows the theme's A-0021 use cases, but the specific concepts are my judgement, not research-backed.
 - QC ratings are estimates on the A-0011 r3 scale; curation decides.
suggestions (out of scope): RS-PS-03 should keep the per-row "no markings" wording verbatim in prompts. A future RS-PS-01 revision could require concept tables to be checked against existing pilot rows before ranking, since 3 of 4 FARM and SUR reserves duplicated pilot shots. The Orchestrator may wish to record the Principal's Adobe portfolio subjects in the KB so DR-0156-type checks can be done at shot-list stage.
amendment proposals: none
=== END OUTPUT ===
