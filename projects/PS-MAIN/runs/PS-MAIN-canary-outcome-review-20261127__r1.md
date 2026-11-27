=== REVIEW PS-MAIN canary outcome (ORCH-PS-MAIN, read-only portal checks 2026-11-27 ~18:05Z) ===
Principal report (2026-11-27 20:01 Kyiv): "files are loaded manually to Adobe and 123, Dreamstime are rejected".
Context: the Principal submitted manually, outside the Operator manifests. M-0002 r13 (Adobe) A2 PASS and M-0003 r12 (Dreamstime) A2 FAIL (FND-2 Major: stop (f) conflicts with the expected post-submit state) on issue #41. M-0004 r11 (123RF) was never written: the executor hit the weekly usage limit.

Observed (read-only):
- 123RF, Manage content → AI Images: DRAFT 0 · PENDING 0 · REJECTED 0 · APPROVED 10. All canary files approved. Item names not read; what happened to U1–U3 (3 drafts) is not shown.
- Adobe Stock: the portal redirected to the Adobe sign-in page (session expired). Not signed in, per policy, so status is unknown.
- Dreamstime, Submit files → Refused files: 12 refusals. Uploads tab shows 12.
  - 11/23/2026: all 10 canary files (A-1008, 1009, 1011, 1013, 1014, 1016, 1019, 1020, 1022, 1026).
  - 11/24/2026: A-1026 resubmitted with new title/description ("This image was generated using artificial intelligence.") and auto-suggested keywords ("yellow text screenshot … organ number …").
  - 11/26/2026: A-1009 resubmitted (RESUBMIT_487598387) with auto-suggested keywords ("violet rose … lilac lavender … AI Illustration").
  - Same reason text on all 12: Dreamstime's generic "info issues" refusal. It lists possible causes: irrelevant/incomplete title; description/keywords/categories issues; similar or identical title and description; CAPS; MR with no persons; irrelevant keywords; misspellings or non-English text; info too general. It ends: "If your image is AI generated description must state clearly that the image is generated with the use of an AI and one of the categories selected for the image must be Illustrations and Clip Art/AI generated".

Analysis (ranked hypotheses):
H1 Category (most likely): the refusal names the required category "Illustrations and Clip Art / AI generated", which is also A-0016 r4 / F-0013 #4. DR-0136(e) replaced it with 'Illustrations & Clipart' + 'Generative AI' because run 2 did not show the original parent. The Principal's manual category choice is unknown, and the categories as submitted are not visible on the Refused page.
H2 Title ≈ description: every description restates the title almost word for word plus "AI-generated image." That matches "similar/identical title and description".
H3 Keywords: 30–40 keywords per file, including generic concept terms (e.g. mortgage, investment, greeting card, mother's day, celebration). That matches "use only keywords that are the most relevant and specific". The resubmits also carried irrelevant auto-suggested keywords (screenshot, organ, number, font, brand), which DR-0136(d) required removing.
H4 Too general: no species or specific detail (e.g. 'ranunculus' is good; 'lettuce' could name a variety; nothing makes the shot "stand out").
None of the refusals are technical-quality refusals (no noise, focus or artefact reason), so the image files themselves are not indicated.

Risk: F-0113 — Dreamstime may scale the weekly upload limit by approval %; 0/12 lowers it. Resubmissions should be few and deliberate.
=== END REVIEW ===
