=== MANIFEST PS-MAIN-M-0006 r2 ===
from: EXEC (executor subagent, task PS-MAIN-T-0020, delta ordered by DR-0138)   to: ORCH-PS-MAIN → OPS
project: PS-MAIN   risk: R1
stamp: K@1.0.0 DC-PS@1.0.0 DL-PS-2@1.0.0 L3@1.0.0 L4@1.1.0 L5@1.0.0 L6@1.1.0 P-EXEC@1.0.0 P-OPS@1.0.0 RS-CORE-02@1.0.0 RS-CORE-08@1.0.0 RS-PS-08@1.0.0 + AM-0015, AM-0016, AM-0017
refs: brief PS-MAIN-T-0020; DR-0138 (this read-only reconnaissance manifest; its RUNLOG feeds M-0004 r11); DR-0142 (risk raised to R1 under K§6.2; gate stays ORCH-PS-MAIN; A1 before approval); A1 audit PS-MAIN-T-0020 M-0006 r1 (PASS-WITH-MINORS; projects/PS-MAIN/audits/PS-MAIN-T-0020__A1-audit__M6-r1.md; FND-1 to FND-10 fixed in r2); RUNLOG PS-MAIN-M-0004 run 2 (projects/PS-MAIN/runs/PS-MAIN-M-0004__run-2-20261122T132024Z-runlog__r1.md; halted at action 1 / action 3: the AI Images upload page holds no files; the 13 files are in Manage content → AI Images → DRAFT; names not shown in the grid; item editing panel unseen); RUNLOG PS-MAIN-M-0004 run 1 (projects/PS-MAIN/runs/PS-MAIN-M-0004__run-1-20261121T212715Z-runlog__r1.md); M-0004 r10 (projects/PS-MAIN/manifests/PS-MAIN-M-0004__canary-upload-123rf__r10.md; header, credentials, portal-language and label rules modelled on it); DR-0119 (label rule); DR-0124 (123RF route, AI Images); DR-0128 (E9 record: the Principal re-uploaded the 13 files through the 'AI Images' tile, not submitted); DR-0131 (exactly one copy of each of the 13 files); DR-0114 (U1–U3); DR-0130(3) (transient header rule); DR-0130(5) (self-filled fields on opening a panel are not a change by the Operator; precedent for the action 5 baseline); DR-0137(1) (opening a file's panel only to read it, with no field change, no tick and no save, is a read action; ruling for M-0002, cited here as the pattern); package PS-MAIN-A-0017 r17 (the 10 canary files); metadata PS-MAIN-A-0016 r4 §3 (titles used here only to recognise thumbnails); K§6, L5§3.1, P-OPS§4.1
status: DRAFT (for Orchestrator approval at gate ORCH-PS-MAIN, L5§3.1). r2 supersedes r1; r1 must not be approved or run. r1 passed A1 with Minors (A1 audit PS-MAIN-T-0020 M-0006 r1, PASS-WITH-MINORS); r2 makes only the fixes for FND-1 to FND-10, following the audit's fix directions and the Orchestrator's choices for FND-1, FND-3, FND-4, FND-5 and FND-8. Nothing in this manifest writes to 123RF.

project / target / environment: PS-MAIN / 123RF contributor web portal, Manage content → AI Images → DRAFT tab and the editing panel of ONE draft item / production: the Principal's own Chrome on his Mac, his signed-in 123RF contributor account (Claude in Chrome connector). No staging copy exists. Route derived from M-0004 run 1 and run 2 (RUNLOGs 20261121T212715Z, 20261122T132024Z; DR-0124, DR-0138); not a VERIFIED fact.   risk: R1   gate: ORCH-PS-MAIN
credentials: none handled. The Operator uses the Principal's existing signed-in Chrome session and never sees, types or stores a password, token, code or ID document (L5§6.1–6.2). The Operator does not sign in. Any sign-in form or page, password prompt, 2FA prompt or CAPTCHA → STOP and report (L5§4.3; stop (c)).
risk basis:
- R1 per DR-0142, raised from the R0 of DR-0138 under K§6.2 ("when in doubt, take the higher class"): K§6.1 defines R0 as internal, and L5§3.1 lists read-only export as an R1 action. A1 is required before approval (L4§2.1; DR-0142). The work itself is observation only (DR-0138): No field change, no tick or untick, no save, no submit, no upload, no delete, no move. The external state is meant to be identical before and after the run (DR-0138).
- Gate ORCH-PS-MAIN: L5§3.1 places read-only actions (e.g. read-only export) at Project Orchestrator approval; nothing in this manifest needs a higher gate (no R2/R3 action, L5§3.2–3.3).
- Residual risk: opening an item's editing panel could start an edit state, autosave or "unsaved changes" prompt. That is why the panel is opened for ONE item only, no field is focused or typed into, and any save/leave prompt is a STOP (actions 4–6).
- Stops follow P-OPS§4.1: any unexpected state or response, any action not literally in this manifest, any doubt → STOP.
untouched files (DR-0114): the DRAFT tab also holds the project's 3 KEEP files outside the canary:
- U1 PS-MAIN-A-1025_bg-s11-vv1-i1.jpg
- U2 PS-MAIN-A-1012_grad-s08-vv1-i1.jpg
- U3 PS-MAIN-A-1017_farm-s05-vv1-i1.jpg
Their editing panels are never opened under this manifest (DR-0138: "not U1–U3 if identifiable"). Nothing about any item is changed.
portal language (DR-0114): every label this manifest names (navigation labels, tab names, control names) must be shown in English and match under the label rule (below). This manifest names no locale path and no language control, so the Operator does not change the site language. Any named label shown in a language other than English, or not matching under the label rule → STOP (stop (k)). Labels this manifest does not name are recorded exactly as shown, in whatever language they appear; that is not a stop.
label rule (DR-0119): a portal label matches a label this manifest names when the two are equal after ignoring letter case and collapsing whitespace (each run of spaces counts as one space). Spelling, words, punctuation and singular/plural must still be identical (e.g. 'Draft' ≠ 'Drafts'); anything else → STOP. A count shown next to a tab name (e.g. "DRAFT 13") is a count, not part of the label. A 'New' / '(New)' badge is a badge, not part of the label (DR-0124).

objective: Record, without changing anything, what the 123RF AI Images draft area and its per-item editing panel look like, so that M-0004 r11 can be written from observation instead of assumption (DR-0138). Specifically:
- the DRAFT grid: items, how (if at all) each item's file name can be read read-only, and every grid-level and per-item control;
- the editing panel of ONE canary item: every field and control (label, type, pre-filled value, required markers, counters and limits, help text, category / licence / AI / people / property fields, save and submit controls, warnings);
- how the panel closes without saving.

source artifacts:
- Canary file list: PS-MAIN-A-0017 r17 (file table; the 10 canary files of DR-0087). Titles from PS-MAIN-A-0016 r4 §3, used here ONLY to recognise thumbnails; nothing is entered.
- No payload. Nothing is uploaded or entered.

recognition table (derived from PS-MAIN-A-0016 r4 §3 titles and the M-0004 run 2 RUNLOG; a thumbnail match is a visual judgement, not a VERIFIED identification):

| ref | asset / file | thumbnail shows (A-0016 r4 §3 title) | role in this manifest |
|---|---|---|---|
| T1 | PS-MAIN-A-1020_home-s06-vv1-i1.jpg | White model house with a solar panel on a wooden desk | 1st choice for action 4 (seen in the first grid row in run 2) |
| T2 | PS-MAIN-A-1014_sur-s02-vv1-i1.jpg | Surreal orange half with a kiwi interior on a teal background | 2nd choice |
| T3 | PS-MAIN-A-1016_sur-s09-vv1-i1.jpg | Green pear wearing a knitted scarf on a concrete plinth | 3rd choice |
| T4 | PS-MAIN-A-1009_mom-s15-vv1-i1.jpg | Pink peonies in a pink ceramic pitcher against a pink wall | 4th choice |
| T5 | PS-MAIN-A-1022_home-s13-vv1-i1.jpg | Glowing frosted globe light bulb hanging on a black cord | 5th choice |
| — | PS-MAIN-A-1008_mom-s08-vv1-i1.jpg | Single pink ranunculus flower on sage green linen | canary; not a choice (record only) |
| — | PS-MAIN-A-1026_bg-s13-vv1-i1.jpg | Warm bokeh lights on a dark plum background | canary; not a choice (could be confused with U1) |
| — | PS-MAIN-A-1019_farm-s14-vv1-i1.jpg | Lettuce leaf with water droplets under pink grow lights | canary; not a choice (could be confused with U3) |
| — | PS-MAIN-A-1011_grad-s04-vv1-i1.jpg | Graduation cap on a white piggy bank | canary; not a choice (could be confused with U2) |
| — | PS-MAIN-A-1013_grad-s11-vv1-i1.jpg | Gold tassel hanging on a twisted cord against a dark brown background | canary; not a choice (could be confused with U2) |
| U1 | PS-MAIN-A-1025_bg-s11-vv1-i1.jpg | Soap bubble with swirling iridescent colors on a black background | never opened |
| U2 | PS-MAIN-A-1012_grad-s08-vv1-i1.jpg | Black graduation cap floating against a dark grey background | never opened |
| U3 | PS-MAIN-A-1017_farm-s05-vv1-i1.jpg | Microgreens growing in a dark tray on a wooden shelf | never opened |

"Possibly U1–U3" (used in action 4): any item whose name is read as U1, U2 or U3; or, when no name is readable, any thumbnail that shows a soap bubble or iridescent swirl, round lights or bokeh on a dark background (the U1 motif, shared with A-1026), a graduation cap, mortarboard or tassel, or green sprouts, seedlings or leafy greens. In addition, every recognition-table row marked "could be confused with U…" (A-1026, A-1019, A-1011, A-1013) is excluded under action 4 rule c, even where the thumbnail is recognised as that canary file.

backup / export: no write is made, so no backup is needed. The RUNLOG record of actions 1–3 (counts, grid contents, internal image IDs, thumbnail subjects) is the before-state, and action 7 is the after-state check.

expected before:
- E1: status APPROVED by ORCH-PS-MAIN (gate L5§3.1), the approval is less than 72 h old (L5§3.4), and `python3 tools/kit.py checksum <this file>` equals the checksum line (P-OPS§2.1).
- E2: Chrome is open and already signed in to the Principal's 123RF contributor account. The Operator does not sign in.
- E3: no other manifest is running on 123RF at the same time (M-0004 not running), and no other Operator run of any manifest (any agency) is active in the Principal's Chrome during this run.
- E4 (from the M-0004 run 2 RUNLOG, 2026-11-22T13:19Z; checked in action 2): Manage content → AI Images shows tabs DRAFT 13, PENDING 0, REJECTED 0, APPROVED 0; 13 thumbnails in DRAFT, all unticked; "0 AI images selected".

names (matched under the label rule; derived from the M-0004 run 2 RUNLOG, not VERIFIED facts):
- dashboard URL: https://www.123rf.com/contributor/dashboard (opened directly);
- sidebar link: 'Manage content';
- page heading: 'Manage Content';
- content type: 'AI Images' (shown as "Types of content: AI Images"); expected URL after opening the tab: https://www.123rf.com/contributor/manage-content?tab=draft (query parameters may differ; record the URL);
- tabs: 'DRAFT', 'PENDING', 'REJECTED', 'APPROVED'.
Any named control absent, or not matching under the label rule → STOP (stop (k)). The Operator never searches (no use of the "Search AI images" box).

allowed interactions (the only ones; everything else is forbidden):
- opening a URL named in this manifest in a new tab; clicking the named sidebar link 'Manage content' and the named tab 'DRAFT'; the content-type selector is the sole named exception to the dropdown ban: it may be opened only if 'AI Images' is not already selected, and only to select 'AI Images' (nothing else in it is clicked);
- clicking ONE grid item (thumbnail or its name area; never its checkbox) to open its editing panel, as action 4 defines, and reopening that same item once, read-only, in action 6b;
- inside the panel only: scrolling; hovering; clicking a control that only shows or hides content and is clearly labelled as such (a section tab, an accordion header, 'Show more' / 'More'), recording its label first; if it is unclear whether a control only shows content → do not click it and record "not expanded";
- closing the panel by its close control (an '×' / 'Close' / 'Cancel' control) or the Escape key (action 6);
- scrolling the grid; hovering over a tile or an info icon to read a tooltip;
- taking screenshots; reading the accessibility tree, page text and the DOM read-only, limited to the grid and panel elements and the grid-level controls (attributes such as alt, title, aria-label, data-*; select options present in the DOM). A page script may only read; it never clicks, types, focuses, changes a value or attribute, submits, or sends a network request. It never reads cookies, local storage or session storage, hidden inputs, or authentication / CSRF fields; any token-like value met anyway (a long random string, a value named or labelled token, key, csrf, session or auth) is recorded as [REDACTED] and never copied into the report (L5§6.1).
forbidden (explicit; doing any of these is an accidental state change, see "rollback plan"):
- typing into, focusing, clearing, editing or pasting into any field; opening any dropdown, select, date picker or tag editor (sole exception: the content-type selector, as under "allowed interactions"); adding or removing any tag or keyword; clicking any suggestion chip or "auto-generate" / "AI suggest" control;
- ticking or unticking any checkbox, radio button or toggle (in the grid or in the panel), including the per-item selection checkboxes, 'Select all on this page' and 'Clear all';
- clicking any save, apply, update, submit, 'submit for review', next/previous-item, copy-to-all, duplicate, delete, bin, move, download, replace, crop or edit-image control, or 'Upload CSV', 'Upload content', 'FILTER', sort or date-range controls ('Last 30 days');
- answering any dialog or prompt (unsaved changes, leave page, confirm, agreement, cookie choices beyond what is already set, survey); opening the notification bell;
- uploading, deleting or moving anything; changing the site language, locale path or any account setting; opening the PENDING, REJECTED or APPROVED tabs (their counts are read from the tab labels);
- opening the editing panel of more than ONE item, or of U1–U3; opening the same item more than twice (action 4 and the one read-only reopen of action 6b);
- reloading or navigating away while the panel is open; touching any other browser tab (e.g. the Adobe tab).

actions:
 1. Chrome → open a new tab with https://www.123rf.com/contributor/dashboard in the Principal's signed-in session. Record the URL reached, the page heading, the account name shown in the header, and any banner or notice text (exactly). Do not open the notification bell.
    - expected: the Contributor Dashboard ("Dashboard Overview"), signed in (username shown, as in run 2: "artkd"); English labels.
    - Transient header (DR-0130(3)): a 'Login' / 'Sign up' header or a sign-in redirect that resolves to the signed-in state by itself within 10 s, with no action by the Operator, is not a sign-in screen; record it. Otherwise, or any sign-in form or page, password prompt, 2FA prompt or CAPTCHA → STOP.
    - STOP if: not signed in; the page is not the Contributor Dashboard; any error, or any account, ID-verification, agreement, quota or compliance notice that needs an answer (record its text; do not answer).   reversible: yes (read-only)
 2. Click the sidebar link 'Manage content'; make sure the content type 'AI Images' is shown as selected. If it is not, open the content-type selector (the sole named exception to the dropdown ban) and select 'AI Images', nothing else; if 'AI Images' is not offered there → STOP (stop (k)). Record the URL, the page heading, the content-type label, every tab label with its count, the date-range label, and the labels of every grid-level control shown (e.g. 'Upload CSV', 'FILTER', the "Search AI images" box, selection counter, 'Clear all', 'Select all on this page', any sort control) without clicking any of them. Also record, from the DOM / accessibility tree read-only, any grid-level control that is hidden or disabled while nothing is selected (e.g. bulk submit, bulk delete, bulk edit), by label and state; if none can be seen this way, record "selection-dependent controls: not observed".
    - expected: heading 'Manage Content', "Types of content: AI Images", tabs DRAFT 13, PENDING 0, REJECTED 0, APPROVED 0 (E4).
    - STOP if: any named label is absent or does not match under the label rule; DRAFT is not 13, or PENDING, REJECTED or APPROVED is not 0 (record all counts first); "AI images selected" is not 0; any error or warning.   reversible: yes (read-only)
 3. Open (or stay on) the 'DRAFT' tab. Record the grid without clicking any checkbox or bulk control:
    - number of items and of thumbnails shown; whether there is paging or lazy loading (scroll to the end; record the total);
    - for each item, in grid order (row, position): the thumbnail subject in a few words, matched to the recognition table where the match is clear ("unclear" otherwise); the internal image ID if shown or readable from the DOM (run 2 saw IDs artkd261100014 to artkd261100026); any text shown on or under the tile (name, title, date, status badge, size, dimensions, "incomplete" / "missing info" markers);
    - how file names can be read read-only: hover one tile (T1 if recognisable, else the first tile) and record any tooltip; read the tiles' DOM attributes (alt, title, aria-label, data-*) read-only and record whether any of them contains a file name or "PS-MAIN" (run 2 found no "PS-MAIN" string in the page HTML); state the result as "names readable read-only: yes (how) / no";
    - every per-item control visible on a tile or on hover (checkbox, icons, menus), by label or tooltip, not clicked; the selection state of every checkbox (expected: all unticked);
    - the instruction text shown (run 2: "Click on any item to begin editing.").
    Take a screenshot of the grid and record its description.
    - STOP if: the item count is not 13; any checkbox is ticked or the selection counter is not 0; any item is shown as submitted or pending; any error or warning.   reversible: yes (read-only)
 4. Choose ONE item and open its editing panel by clicking that item's thumbnail (never its checkbox). Choose in this order:
    a) if names are readable read-only (action 3): the item named PS-MAIN-A-1020_home-s06-vv1-i1.jpg (T1); if absent, the first of T2–T5 by name; never U1–U3;
    b) otherwise, by thumbnail: the first of T1, T2, T3, T4, T5 (recognition table) whose thumbnail clearly matches;
    c) otherwise (no clear T1–T5 match): the first item in grid order that is not "possibly U1–U3" and is not recognised as a recognition-table row marked "could be confused with U…" (definition under the recognition table). If no item qualifies → open nothing, record, and STOP (stop (l)); then close the Operator's tab as in action 7.
    Record which rule (a, b or c) was used, the item's grid position, internal ID and thumbnail subject.
    - expected: an editing panel (drawer, modal or page) for that one item opens; no field is filled or changed by the Operator. Fields the portal fills by itself while the panel loads are recorded as observations, not stops (DR-0130(5) precedent; baseline in action 5).
    - After it opens, if the panel shows a file name: record it exactly. If that name is U1, U2 or U3 → record nothing else from the panel, go to action 6 at once (close without saving), then action 7, and STOP after action 7 (stop (h)). A shown name that is not U1–U3 but differs from the expected T-file → record both; not a stop.
    - STOP if:
      - opening the item shows any prompt → record its exact text and buttons; do not answer it; leave the tab as it is for the Principal and STOP (stop (f));
      - opening the item ticks a checkbox, changes the selection counter, or shows an error or warning, with no prompt → record; go to action 6 (close without saving), then action 7, and end with that stop recorded (stop (g) / (a));
      - the click opens anything other than an editing view of that one item (e.g. a submit, delete or upload dialog) → do not interact, record, close by its close control or Escape if one is offered without any other choice, then action 7, and STOP.   reversible: yes (read-only; DR-0137(1) pattern)
 5. Record the panel completely, read-only (scroll; expand content-only sections as allowed; read the DOM and accessibility tree). For every field, in display order:
    - label exactly as shown; field type (text input, text area, select/dropdown, checkbox, radio group, toggle, tag/keyword input, file/attachment, other);
    - pre-filled value exactly as shown (for a select: the shown value, and the options list if it is present in the DOM without opening it; else "options not read"); for tags/keywords: every pre-filled tag in order and their count;
    - required markers (asterisk, "required", "compulsory"); character or keyword counters and limits shown (e.g. "0/200", "min 7 keywords"); placeholder text; help or info text (including tooltips read by hover);
    - specifically look for and record (present / absent, label, type, value): file name; title; description; keywords; category; licence / License Type (e.g. 'Commercial', 'Editorial'); any AI-generated declaration or AI tool field; people / model release; property release; editorial; exclusivity; price; contributor-agreement or terms acknowledgement; any "AI suggest" / auto-keyword control;
    - every button and link in the panel by exact label, its position, and whether it looks enabled or disabled: save control(s) (e.g. 'Save', 'Save draft', 'Update'), submit control(s) (e.g. 'Submit', 'Submit for review'), next/previous-item, apply-to-all / copy controls, delete/bin, close/cancel — none of them clicked;
    - any status, autosave indicator ("Saved", "Draft saved", timestamps), warning, error or notice text, exactly;
    - image details shown (file name, size, dimensions, upload date, internal ID).
    Baseline first: wait until the panel has finished loading (no spinner or loading indicator) and its values are stable across two reads about 2 s apart. That second read is the baseline. Any value the portal filled by itself before the baseline (e.g. suggested keywords, a pre-set category or licence) is recorded as an observation, with a note that it was self-filled, and is not a stop. Then record the panel against the baseline.
    Take a screenshot (or several, while scrolling) and record a description of each.
    - STOP if: any value changes after the baseline; any autosave or saved indicator ('Saved', 'Draft saved', 'Auto-saved', a changed save timestamp) appears or changes at any time; or any prompt, warning or error appears → record exactly what was seen; for a prompt, act as in action 6 (do not answer; leave the tab; stop (f)); otherwise go to action 6 (close without saving) and action 7, skip action 6b, and end with that stop recorded (stop (g)).   reversible: yes (read-only)
 6. Close the panel WITHOUT saving: use its close control ('×', 'Close' or 'Cancel', recording the exact label used) or press Escape. Never use a save, update, apply or submit control to close.
    - expected: the panel closes and the DRAFT grid is shown again, with no prompt.
    - If an 'unsaved changes', 'leave page', 'discard' or any other prompt appears → do not answer it, do not press any of its buttons, do not press Escape again, do not reload or navigate away; record its exact text and buttons, take a screenshot, and STOP, leaving the tab as it is for the Principal (stop (f)).
    - If no close/cancel control exists and Escape does not close the panel → do not navigate away or reload; record, and STOP, leaving the tab as it is (stop (f)).   reversible: yes (read-only)
 6b. One read-only reopen (only if actions 5 and 6 ended without any stop): click the same item again (same grid position and internal ID as in action 4; never its checkbox; no other item). Apply the action 5 baseline rule (finished loading, values stable across two reads about 2 s apart). Compare every value recorded in action 5 (all fields, tags in order, selects, status and autosave texts) with the reopened panel and record "same" or each difference exactly. Then close it again exactly as in action 6, under the same rules.
    - expected: every value is the same as in action 5; no prompt on close.
    - STOP if: any value differs from action 5 → record it as a possible accidental state change (stop (i); rollback plan), close as in action 6, then action 7; any autosave or saved indicator, any prompt, error or warning → as in action 5.   reversible: yes (read-only)
 7. Re-check the DRAFT tab (read-only): tab counts (expected DRAFT 13, PENDING 0, REJECTED 0, APPROVED 0), item count 13, all checkboxes unticked, selection counter 0, and whether the opened item's tile now shows any changed text or badge compared with action 3. Record. Then close the Operator's tab (only if no prompt is open; never touch other tabs) and end. If closing the tab raises a 'leave' / 'unsaved changes' prompt → do not answer it; record its exact text and buttons, leave the tab as it is for the Principal and STOP (stop (f)). Write the RUNLOG report (P-OPS§5).
    - Any count or tile that differs from action 3 → record exactly and report it as a possible accidental state change (rollback plan); do not try to fix it.   reversible: yes (read-only)

canary: not applicable (no write; one item's panel is opened, in action 4).
pacing / quotas: one page sequence in one session; no submission; no quota is used (F-0120, F-0121 not engaged). Respect any rate limit or bot check: any challenge → STOP (L5§4.3).

expected after / verification:
- The 123RF account is unchanged: DRAFT 13, PENDING 0, REJECTED 0, APPROVED 0; 13 items, all unticked; nothing saved, submitted, uploaded, deleted or moved; U1–U3 not opened.
- Field values: verified only for the one opened item, by the action 6b reopen (values same as in action 5). The fields of the other 12 items are not opened and so are not verified; for them the evidence is the unchanged tab counts and tiles in action 7 and the fact that their panels were never opened. If action 6b was skipped (a stop in actions 4–6), no field value is verified and the RUNLOG says so.
- The Operator's tab is closed (unless a stop left it open on purpose); other tabs untouched.
RUNLOG requirements:
- Path: projects/PS-MAIN/runs/PS-MAIN-M-0006__run-1-<UTC>-runlog__r1.md, where <UTC> is the run start in the form YYYYMMDDTHHMMSSZ. The Orchestrator writes and files it from the Operator's report (L3§8.1); the Operator writes nothing to the repository.
- Format: P-OPS§5 (started / ended, environment, operator model, per action: # | target | result | evidence, deviations, halted, rollback performed), plus:
  - every URL reached; page headings; header account name; banner / notice texts; any transient header (DR-0130(3));
  - action 2: content-type label, all tab labels and counts, grid-level control labels;
  - action 3: the full grid record (per item: position, thumbnail subject, recognition-table match or "unclear", internal ID, any tile text); "names readable read-only: yes (how) / no"; per-item controls; checkbox states; grid screenshot description;
  - action 4: selection rule used (a / b / c), the item's position, internal ID, thumbnail subject, and file name if shown;
  - action 5: the complete field list as specified, all panel buttons and links with exact labels and enabled state, status / autosave / warning texts, image details, and the screenshot descriptions;
  - action 2: hidden or disabled selection-dependent grid controls, or "not observed";
  - action 5: the baseline time and which values were self-filled before the baseline;
  - action 6: the exact close control used and the result;
  - action 6b: done / skipped (why); "same" or each difference against action 5; the close result;
  - action 7: the after-state counts and tile comparison;
  - every label observed against the names under the label rule; any label not in English;
  - any accidental or unexplained state change, stated plainly.
- No secrets, no personal data beyond the account name already recorded in run 2 (L5§8.1).

rollback plan: none needed; the manifest is read-only and makes no change. If anything changes by accident (a field edited, a box ticked, a save or autosave, a prompt answered, a count changed), the Operator stops at once, does not try to undo it, and reports it to ORCH-PS-MAIN immediately with exact details. The Orchestrator treats an unintended external change as a possible incident (L5§9.1; RS-CORE-09). Source files in Drive are never touched.

extra stop conditions (beyond P-OPS§4.1: unexpected state or response, errors after two retries, rate-limit / quota / account warnings, captchas or verification challenges, any action not literally in this manifest, any doubt):
- (a) any error;
- (b) any message about AI, IP, similarity, quota, upload limit, review queue, account standing, agreement, ID verification, colour profile, C2PA or content credentials (record its exact text; do not answer);
- (c) any sign-in, password, 2FA or CAPTCHA prompt (any sign-in form or page; a 'Login' / 'Sign up' header or sign-in redirect that does not resolve to the signed-in state by itself within 10 s with no action; one that does is recorded, DR-0130(3));
- (d) counts not as expected in action 2 or 3 (DRAFT ≠ 13, PENDING / REJECTED / APPROVED ≠ 0, 13 items not shown, selection counter ≠ 0, any ticked checkbox);
- (e) the route or the close of the panel would need an interaction that is not in "allowed interactions" → do not do it; STOP. (Reading a single value that would need a forbidden interaction, e.g. focusing a field or opening a dropdown, is not a stop: do not do it, record "not read (would need …)" and continue with the next item of the record.)
- (f) any 'unsaved changes' / 'leave' / 'discard' or other prompt (actions 4–7, including on closing the tab), or no way to close the panel by its close/cancel control or Escape (actions 6, 6b);
- (g) any value changing after the action 5 baseline, any autosave or saved indicator appearing or changing at any time, or any selection state changing after the panel opens (actions 4–6b); values self-filled before the baseline are recorded, not a stop (DR-0130(5) precedent);
- (h) the opened item turns out to be U1, U2 or U3 (action 4);
- (i) any accidental state change (see rollback plan), including any difference found in action 6b;
- (j) the dashboard or Manage Content page is not reachable, redirects to an unrelated page, or shows the session as not signed in (other than the transient header of DR-0130(3));
- (k) a label this manifest names is absent, shown in a language other than English, or does not match under the label rule (DR-0119; DR-0114);
- (l) any doubt.

checksum: sha256:ed02dd9bf770a266f76ee1f7afee34a94a2198d059f3227d81f7e51abe844bc3
approvals: DRAFT — awaiting ORCH-PS-MAIN (gate L5§3.1); format when approved: `approvals: APPROVED ORCH-PS-MAIN <YYYY-MM-DDTHH:MMZ> (<approval DR>)`
=== END MANIFEST ===
