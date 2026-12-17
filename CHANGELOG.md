# Trace — change log

Changelog format: 2 (stable entry IDs `T-NNN`, newest first). The rules for reading and writing this file are in `AGENTS.md` §11–§12.

In progress: none

## State (as of entry T-227; timer row as of T-221; test row as of T-226)

This summary helps you orient. It **does not prove** that content is unchanged; only a verified commit or content fingerprint does (`AGENTS.md` §12).

| Item | Value |
|---|---|
| Live app (repo root) | **1.4.59** · 17 Dec (T-227: sections other than Critical Care hidden on HT's profile, from test 1.3.173); earlier **1.4.58** · 17 Dec (T-225: study shelf home screen from test 1.3.172; opens on Studies every time, Studies button in the top bar); earlier **1.4.57** · 26 Nov (T-205: voice index found by name; ECG lessons voiced on every device); earlier **1.4.56** · 24 Nov from test 1.3.169 without the ECG P12 (T-196: GT walk paper cards, no sync redraw); earlier 1.4.55 · 24 Nov from test 1.3.166 (T-193: GTs); earlier 1.4.54 · 24 Nov from test 1.3.164 (T-189: NEET cardiology packets P12, all ten; Michael voice with word timings; VT said as V T); earlier 1.4.53 · 22 Nov (T-180 Endocrine Explain; T-179 GI Explain; T-178 Listen after Learn/Revise; T-177 CVS-22 reveal fix; T-176 HT's notes tab; T-175 cardiology Explain, 498 explanations; cardiology table layouts; T-174 PK-09 table; T-173 mouse slides the strip; T-172 Viva Map numbers = question IDs, Paste plan; T-171 flow bar in one row, sliding strip; T-170 3D echo model beside P11 lessons; T-169 viva P11 Echo; T-168 Add to plan from the Viva Map; T-167 metal colours in the opened question; T-166 look-only card taps, Package rows; T-165 walks from marks and card sessions; T-164 Plan reads synced viva walks; T-163 no strip legend; T-162 strip colours); 1.4.34 from test 1.3.127 (T-161: Viva Map, synced viva record, P10, look-back voice); earlier 1.4.33 from test 1.3.122 on 13 Nov (T-156: viva P2, P3, P5, P6 new, P7, P8; Special Topics Explain; 246 card corrections); earlier 1.4.32 from test 1.3.119 on 12 Nov (T-152: obstetrics Explain, card parts i/j); earlier 1.4.31 from test 1.3.117 on 12 Nov (T-149: Desk links by itself); earlier 1.4.30 from test 1.3.115 on 12 Nov (T-147: day-plan timeline fix); earlier 1.4.29 from test 1.3.114 on 12 Nov (T-145: day plan, phone Desk); earlier 1.4.28 from test 1.3.107 on 12 Nov (T-140: viva steps, Back through lessons, question time, viva in the Plan and thread, clock fixes); earlier 1.4.27 from test 1.3.103 on 11 Nov (T-137: lesson zoom, right-click marking menu); earlier 1.4.26 from test 1.3.100 on 11 Nov (T-135: table rows starting with a number); earlier 1.4.25 from test 1.3.99 on 11 Nov (T-133: viva from Drive with P6, lesson size/ink/Back/scroll, card tables, numbered steps, trim fix); earlier 1.4.24 from test 1.3.91 on 11 Nov (T-127: RESP05–RESP07B Explain); earlier 1.4.23 from test 1.3.90 on 10 Nov (T-125: one Viva button, numbered viva questions); earlier 1.4.22 from test 1.3.89 on 10 Nov (T-124: RESP04 Explain, viva P1/P3/P6/P7, P1 lesson voice, Cedar clips play, 115 more card corrections, Top-up explanations); earlier 1.4.21 from test 1.3.86 on 10 Nov (T-120: RESP03 Explain); earlier 1.4.20 from test 1.3.85 on 9 Nov (T-118: RESP02B Explain); earlier 1.4.19 from test 1.3.84 on 9 Nov (T-116: RESP02A Explain); earlier 1.4.18 from test 1.3.83 on 8 Nov (T-114: RESP01B/C Explain, ARDS-42 correction, viva P4 narrated lessons, card voice); earlier 1.4.17 from test 1.3.68 on 7 Nov; earlier 1.4.16 from test 1.3.66 on 7 Nov (T-094: checked card-text corrections, `data/cardfix.json`); earlier 1.4.15 from test 1.3.65 on 6 Nov (T-092: primer/story always on the card, pen tools on them, question-side marks fix); earlier 1.4.14 from test 1.3.63 (T-089: Explain v3, RESP01A, audited Toxicology); earlier 1.4.13 from test 1.3.61 (T-087: room fixes, Move to card, Plan undo kept, intent suggestions); earlier 1.4.12 from test 1.3.59 (T-085: Explain v2 and card corrections for all 7 Toxicology decks); earlier 1.4.11 from test 1.3.57 (T-082: Explain v2 for TOX01, flow v3 layout, ink on Explain, Ask Claude, flexible Plan with undo); earlier 1.4.10 from test 1.3.44 on 4 Nov (T-068: ink on cards, folded Top-up boxes; earlier T-056; earlier T-054, earlier T-051, T-047, T-040, first T-026): The Plan, Pick mode, Flow thread, re-laid Loft; palace home, meditation, visual decks, QBank/GT layer, Top-ups, Flow desk, save/discard on leaving a flow, new Loft, Going out / breaks. Same code as `test/` except the version and the title. |
| Test build (`test/`) | **1.3.173** · T-226 sections other than Critical Care hidden on HT's profile · T-224 opens on the shelf every time · T-223 study shelf home screen (`#/home`, Studies button) · T-204 voice index found by name, not by listing voice-k · T-195 GT walk paper cards, no sync redraw · T-194 ECG packets EC1/EC2 · T-192 all 208 GT cards checked; HT perspective · T-191 GTs (answer sheets, systems, trends, GT card walk) · T-188 Michael clips can carry word timings · T-186 Arrest packet: all ten NEET cardiology packets · T-185 Pericardium/myocarditis/endocarditis, Right heart and Aorta packets · T-184 Rhythm and Cardiac drugs packets; faster Kokoro making · T-183 Shock II, ACS I, ACS II; Kokoro voice; VT said as V T · T-182 Shock I section openings · T-181 NEET packet P12 Shock I · T-180 Endocrine Explain · T-179 GI Explain · T-178 · T-177 · T-176 HT's notes tab · T-175 Cardiology Explain (23 decks + TU-IE, 498 explanations), cardiology table layouts · T-174 PK-09 · T-173 mouse strip · T-172 IDs and Paste plan · T-171 flow bar and strip · T-170 3D echo model · T-169 viva P11 Echo · T-168 Add to plan · T-167 · T-166 · T-165 walk counting · T-164 Plan reads synced walks · T-163 no strip legend · T-162 strip colours · T-160 Viva Map; synced viva walks and marks · T-159 heard lessons from synced study events · T-158 look-back card voice; lesson/spine tiles remembered · T-157 viva P10 Blind zones; 252 card corrections · T-155 Special Topics Explain (SPECIAL01–05B, 93 cards, 21 Top-ups) · T-154 viva P2, P3 lessons, P5, P6 new version, P7 lessons, P8 from Drive; Drive folder names Pn_*; 168 more card corrections (246) · T-153 viva time stored and synced as study time, Listen plays on the first press after a pause, viva tiles blue (covered) / gold (new) · T-151 OBS01, OBS02A, OBS02B Explain (obstetrics complete) · T-150 card parts i and j · T-148 Desk links by itself (no code, no linking), same Wi-Fi only · T-146 day-plan note no longer over the rows · T-144 Desk no longer flickers · T-143 Desk on a wide screen (Mac) side by side · T-142 phone Desk (#/desk; Flow › Phone Desk; direct link, or a relay through Drive when the network keeps the devices apart) · T-141 day plan (#/day: 10/15/30/60-minute rows, study/break/rest/meal/out blocks, earned breaks due between questions, late breaks move what follows) · T-139 viva tiles: repeats light up, spine round, timers Session · Question · Card, Autoplay plays on looked-back lessons · T-138 viva walk steps (lessons and spine as tiles, Back through every step, time per step and per question), viva in the Plan (questions a day) and the viva thread, pause/break clock fixes, Continue keeps a viva walk · T-136 lesson zoom works; mouse right-click marking menu (highlight colours, underline, box, circle, bold, select & move) · T-134 table rows starting with a number or a lower-case word · T-132 lesson trim fix for lines starting "Normal" · T-131 numbered steps and article "a" · T-130 card tables drawn and recognised · T-129 viva opening/closing lessons get size, Fit, ink and Back · T-128 viva packages from Drive (P6 with lessons and voice) · T-126 RESP05, RESP06A, RESP06B, RESP07A, RESP07B Explain (respiratory complete) · T-125 one Viva button, numbered questions · T-123 viva P3, P6, P7 loaded (no lessons yet), P1 lesson voice done and checked, Top-up explanations (14), app plays OpenAI (Cedar) clips · T-122 viva P1 loaded (61 questions, 19 card corrections) · T-121 RESP04 Explain · T-119 RESP03 Explain · T-117 RESP02B Explain · T-115 RESP02A Explain · T-113 ARDS-42 correction, P4 voice checked · T-101–T-112 narrated viva lessons (P4, 49 questions) and RESP01B/C Explain · T-100 voice on the explanations · T-099 card voice (Listen, ▶ per point, speed) · T-096 viva on Naven's profile only · T-095 viva layer (P4) and 12 more card-text corrections (60 cards in `data/cardfix.json`). Carries the 7 Toxicology decks, RESP01A, the corrected decks and the P4, P1, P3, P6 and P7 decks (`CONFIG.onlyDecks`, 117 decks). Live is 1.4.56 (= test 1.3.169; P12 with the ECG packets since T-197). |
| Bridge (Apps Script) | **v9** (Code.gs VERSION 9 + Voice.gs, web app deployment version 15, deployed by Claude through the Deploy bridge workflow on 17 Dec; key from Script Property `TRACE_KEY`; carries v8 voice limits). Naven synced on it the same day. The first try (version 14) and a rollback to 13 earlier that day were caused by a lapsed authorisation, fixed by Naven re-authorising · before that **v7** (deployment version 13, 8 Nov: lessons, word timings, reindex) · earlier **v5** deployed by Naven on 3 Nov (calendar reminders, T-041/T-042) · before that **v4** deployed by Naven on 1 Nov; adds `notifyJournal`, off by default via `JOURNAL_ENABLED`. A lost `readBinary` routing line was restored the same day and redeployed (Naven calls it "v4.1"). Repo source: `backend/Code.gs` (no secrets). |
| Guidance | `AGENTS.md` guidance version **7** · `docs/visual-deck-contract.md` contract version **3.1** (schema unchanged from 3) |
| Visual decks | **GI02B v2** is published by ChatGPT (53 scenes) and was accepted in Naven's Chrome on test 1.3.6 on 1 Nov. Bridge `readBinary` routing was restored by Naven, who deployed it as "v4.1". **Offline acceptance is still outstanding.** GI01A is being prepared by ChatGPT. |
| Meditation | Test build only. Sample scripts are read by the device voice, and **one Journal pilot recording** (`Trace › meditation › …_trace_pilot….mp3`) is loaded through the existing bridge. Real file verified in Naven's Chrome on 31 Oct: found, downloaded (6,381,340 bytes), decoded (531.72 s), and actually played to 0:12. Pause held and resume advanced. Not yet checked: offline playback, and whether the sound was actually heard. Nothing is automated or scheduled, and the producer's capabilities are unverified. |
| Flow message pilot | Test build only. The route `#/pilot` sends **one** request, `req-<id>.json`, to `Trace › flowmsg` on the first Next after Reveal, and shows **one** plain-text reply from Journal, `res-<id>.json`, within 5 minutes. **One real round trip passed on 31 Oct (T-015)**, as an active-session pilot. Journal's watch was started by hand in chat, so that was **not** unattended automation. Since T-016, the test build also asks bridge v4 to wake Journal's webhook routine. **Two automatic wakes passed on 1 Nov with no chat watch** (request/reply pairs `fm-20261101-160706-k5qi7c` and `fm-20261101-161241-a2n8vw` are in Drive). Each took about 37–61 s from request to reply, nearly all of it on Journal's side. Naven then paused Journal work. **The current `JOURNAL_ENABLED` value is unconfirmed.** |
| QBank/GT layer | Test 1.3.8 only. `test/data/qbank.json` (version in the file) holds, per card: bank chips (NEET 25 recall · Marrow · DocT · DocT GT), Top-up lines, Crossfire lines and checked corrections; plus 242 Top-up cards in 94 decks and 5 Top-up decks (80 cards: TU-NEURO 24, TU-IE 15, TU-TX 15, TU-AIR 13, TU-SAFE 13). Built by Claude from the DocT QBank, 20 DocT GTs and the Marrow map; every item was approved by Naven on 2 Nov. Source of truth for its content: the CCM project files `claude/QMap_FINAL_*.csv`. |
| Study timer | **Live** · `timer/` (T-210, same files as `test/timer/`, T-209): shared-laptop wall clock + per-card timer; decks HY Infection (default since T-211), HY Neuro and Revision Resp & MV (T-213), Revision Cardiac (T-215), Revision Renal & CRRT (T-216), Revision Toxicology (T-217), Revision GI & Liver (T-218), Revision Biostats & Epi (T-219), Revision Special Topics (T-220), Revision Sepsis & Shock (T-221). Standalone page; not part of the app shell or its versions. Live and test keep separate saved sessions. |
| Waiting on Naven | Device check of live 1.4.0 · meditation producer, times and input source · sign-off after the visual pilot |

---

## T-227 — 2026-12-17 — Claude — live — 1.4.59
- **Promoted T-226 to the live app** (Naven, 17 Dec, on a call: "Yeah, promote."). On HT's profile the study shelf shows only Critical Care; the Encyclopedia and every later section show only on Naven's profile. Hidden, not locked (the profile is a per-device choice).
- Carried over only `js/home.js` from `test/` (live `js/ink.js` stays newer than test's). Versions bumped to 1.4.59. No Sheet, Drive, sync or bridge change.

## T-226 — 2026-12-17 — Claude — test — 1.3.173
- **Sections other than Critical Care are Naven's alone** (Naven, 17 Dec, by voice: HT, the second profile, uses Critical Care; every section built from now on is private to him). On HT's profile the study shelf and its side panel show only Critical Care; the Encyclopedia card and any later section never appear. Critical Care is unchanged for both profiles.
- `test/js/home.js`: subjects carry `shared: true` only for Critical Care; new subjects are private unless marked. `canOpen(id)` is the one check, for the shelf now and for any future section's own routes.
- The profile is the per-device choice already in `js/config.js` (`IS_HT`); this hides sections on HT's profile, it does not lock them (the profile can be switched under This device, and the code is public). Live unchanged (1.4.58). No Sheet, Drive, sync or bridge change.

## T-225 — 2026-12-17 — Claude — live — 1.4.58
- **Promoted the study shelf to the live app** (Naven, 17 Dec: "Promote", after trying it on Trace Test 1.3.172). The live app now opens on `#/home` (Critical Care ● Open, Encyclopedia of Everything ◇ Coming next) on every new open, and every page with the top bar has a Studies button back to it. Critical Care opens the palace at `#/` with all routes, data, sync and caches as before.
- Carried over only the shelf work from `test/` (T-223, T-224): new `js/home.js`, the shelf lines in `js/app.js` and `css/app.css`, and `js/home.js` in the `sw.js` shell list. Not a whole copy of `test/`: the live `js/ink.js` is newer than the test one (edge stretch handles), so copying `test/` would have taken that away. Name and title stay "Trace". `backend/` unchanged.
- Versions bumped to 1.4.58 (`js/config.js`, `sw.js`).

## T-224 — 2026-12-17 — Claude — test — 1.3.172
- **Trace Test opens on the study shelf every time** (Naven, 17 Dec: it opened on the Critical Care palace and he had to tap Studies; he wants Studies first). A new open of the app now lands on `#/home` also when the address holds `#/` (the browser bringing back the palace from last time). Within the same open (an update reload or refresh) the app stays where it was, using a per-tab `sessionStorage` flag. Deep links such as `#/deck/…` open as before.

## T-223 — 2026-12-17 — Claude — test — 1.3.171
- **Study shelf (home screen)** in the test build only, on a branch with a draft PR (Naven, 17 Dec, by voice: the whole of Trace behind one Critical Care button, room for more subjects such as the DK Encyclopedia of Everything, phone first, wider on the tab). Not promoted; the live app is unchanged.
- New `test/js/home.js` and route `#/home`. A fresh open (no route in the address, as the installed app starts) lands there. Critical Care opens the palace at `#/`, and every route inside it is unchanged, so links, sync, saved data, databases and caches are untouched.
- The DK subject shows as "Coming next" (◇) and does not open yet; Critical Care shows "Open" (●). States carry a symbol and words, never colour alone.
- Every page with the Trace top bar gains a "Studies" button (left of the brand) back to the shelf.
- On screens 420 px wide or less, the top bar hides the brand subtitle and the exam countdown (it now reads "Exam") to make room for the Studies button.
- Phone: one column, subject cards at least 104 px tall and placed low on the screen. 840 px and wider (the tab): a two-column shelf with an "On the shelf" side panel.
- `test/sw.js` caches `js/home.js`; versions bumped to 1.3.171.

## T-222 — 2026-12-17 — Claude — bridge — v9
- **Bridge key out of the code** (Naven, 17 Dec: Claude should change and deploy the bridge end to end after a one-time setup). `Code.gs` VERSION 9 reads the key from the Script Property `TRACE_KEY`; with it unset every request is refused. `doGet` adds `keySet` (yes/no only).
- **Deploy from the repo:** `.github/workflows/deploy-bridge.yml` (deploys by itself on a push to `main` that changes `backend/`, Naven's choice on 17 Dec; also hand-run with modes compare, deploy, rollback; rollback on a push via `backend/ROLLBACK_TO`) with `backend/.claspignore`. Uses clasp 2.4.2 and three repo secrets Naven adds once. Logs show no code.
- **AGENTS.md guidance version 7:** §2, §3 rules 4–5, §4, §5, §7 and §13 now say Claude deploys the bridge through the workflow; Naven no longer pastes it.
- Deployed by the merge of this change. It also carries v8 (OpenAI voice counted apart from the Google voice limit), which was never deployed; live is v7 per the State block.

## T-221 — 2026-12-10 — Claude — live + test — timer (standalone, no app version) + tools
- New deck preset **Revision Sepsis & Shock (25)** in `timer/` and `test/timer/` (same file): sections V1–V6 (3, 4, 3, 5, 7, 3 cards), card IDs V1-01… matching `tools/hy/revision/sepsis/Sepsis and Shock Revision.pdf`.
- Sepsis and shock deck built in `tools/hy/revision/sepsis/` by `SEPSIS_SHOCK_PROMPT.md`: step 1 analysis (`ANALYSIS.md`) from the 2024/2025 recall maps (38 items), the DocT library (187 questions kept by hand) and `attempts.json`; then Naven chose, by voice, one self-contained deck within 25 cards. Haemorrhagic shock, neurogenic shock, anaphylaxis and SOFA/qSOFA are carried in full from Special Topics (skip S3-02 to S3-05, S3-07, S8-01 there); cardio and renal points come back as short recaps with pointers. Current guidance is SSC 2026.
- Independent fact-check (web-verified, SSC 2026 full text): 7 fixes, 0 wrong. Blind replay of all 187 library questions: 159 of 161 answered match the key, 21 gaps; both misses and 14 gaps patched.
- `render.py`: coral and salmon shades V0–V6 (none of the earlier deck colours; kept pinker than cardiac red and tox orange); `SUBJ`/`KIND` gain `V`; V answers run to a second page rather than shrinking, as for C, K, G, B and S.

## T-220 — 2026-12-10 — Claude — live + test — timer (standalone, no app version) + tools
- New deck preset **Revision Special Topics (45)** in `test/timer/` then `timer/` (same file): sections S1–S8 (9, 8, 8, 6, 5, 4, 3, 2 cards), card IDs S1-01… matching `tools/hy/revision/special/Special Topics Revision.pdf` (104 pages).
- Special topics deck built in `tools/hy/revision/special/` by `SPECIAL_TOPICS_PROMPT.md`: gap map first (`GAP_MAP.md`; library and attempts read from Drive via Naven's Mac, counts only kept), then obstetrics, haematology and transfusion, trauma, cancer emergencies, burns/cold/electrical, ethics and Indian end-of-life law, scores, anaphylaxis and ultrasound. Cut as already covered: airway (R6), nutrition (G5), brain death (X1-05), PK (K5), ECMO and monitoring (R1, C4, C5), SCT and CAR-T (X1-03/04). Shock/sepsis and biostats left out at Naven's request.
- Independent fact-check by two agents (28 fixes, all applied; e.g. Common Cause 2023 modification, frostbite iloprost 72 h, CURB-65 BP item, AABB 2025 platelet thresholds, ATLS needle site, observation after anaphylaxis); blind replay of 144 library questions: 106 pass, 0 wrong, 13 gaps, 8 patched (see the deck's README).
- `render.py`: dark magenta S0–S8 (kept darker than the biostats fuchsia; deck name and section number on every page); `SUBJ`/`KIND` gain `S` and `E` (the endocrine cover had printed "hy rapid-fire · neuro"); S uses the "way to hold it" label and the two-page answer like C, K, G, B.

## T-219 — 2026-12-10 — Claude — live + test — timer (standalone, no app version) + tools
- New deck preset **Revision Biostats & Epi (15)** in `timer/` and `test/timer/` (same file): sections B1–B3 (5 cards each), card IDs B1-01… matching `tools/hy/revision/biostat/Biostats Epi Revision.pdf` (40 pages, 12 cut lines).
- Built in `tools/hy/revision/biostat/` for first-time learners: each section is a foundation card, rule cards with worked calculations, then a look-alike-pairs card. Evidence: 3 real-NEET items (2025 NNT, I squared, RCT for causality; 2024 asked none), Marrow GT 0/GT 1 research items, and the DocT library (Biostatistics Parts 1–3 plus 28 GT and mock captures from Drive, 103 items) classified into 12 concept groups (`classify.py`, `classified.json`). Naven cut the proposed 29 cards to 15; low-yield items went to the cut list.
- Independent fact-check with web verification (12 fixes applied, incl. the worked chi-square table's expected count of 4 and the 2 × 2 expected-count rule); blind replay 101/102 (the miss is an image-only overdiagnosis graph). After replay: lines added for the meaning of a 95% confidence interval, control and placebo groups, internal validity, and ranks (not means) in non-parametric tests.
- `render.py`: fuchsia shades B0–B3 (raspberry is already cardiac C3; violet avoided); `SUBJ`/`KIND` gain `B`; B answers run to a second page rather than shrinking, as for C, K and G.
- `timer_preset.py` is idempotent.

## T-218 — 2026-12-09 — Claude — live + test — timer (standalone, no app version) + tools
- New deck preset **Revision GI & Liver (31)** in `timer/` and `test/timer/` (same file): sections G1–G6 (3, 5, 7, 5, 3, 8 cards), card IDs G1-01… matching `tools/hy/revision/gi/GI Liver Pancreas Revision.pdf` (82 pages, 45 cut lines).
- GI revision deck built in `tools/hy/revision/gi/` by the cardiac/renal/toxicology method: the DocT library (3,462 unique questions from 87 files in Naven's Downloads) keyword-netted to 881 and classified into 18 GI topics (285 in; C. difficile left to the infection deck), 11 real-NEET items from the 2024/2025 recall maps as a non-cuttable floor (2 borderline: re-laparotomy, ODS in cirrhosis), recorded results from GT7, GT8, GT9, All India Mock 2 and 3 (2026) for both of them (`gt_all.json`). Naven chose 31 cards; chronic/rare pancreatitis, liver transplant/other liver and mesenteric ischaemia went to the cut list only.
- Every row of the analysis's "wrong options picked" table is a trap on its card (14 traps; G3-06 and G6-08 carry two each — `render.py` now accepts a list of traps). Three keys fact-checked by the lead before writing (fulminant UC >12 cm, pre-emptive vs salvage TIPS per Baveno VII, NUTRIC cut-off and DocT's ">2 comorbidities" misprint); six independent fact-checks with web verification (47 fixes applied, one optional unverified fix dropped); blind replay 234/240 — the misses are four deliberate key overrules (platelets before endoscopy, TIPS as first-line secondary prophylaxis, "all of the above" with a high-fat meal, duplicate ODS options) and one image-only CT severity stem; one further card fix after replay (G4-01 imaging line).
- `render.py`: slate greys G0–G6 (near-neutral, kept clear of resp blue and any violet); `SUBJ`/`KIND` gain `G`; G answers run to a second page rather than shrinking below 8.8 pt, as for cardiac and renal.
- `timer_preset.py` for GI fixes the removal regex the toxicology script copied (it never matched, so re-running duplicated the preset); the GI script is idempotent.

## T-217 — 2026-12-09 — Claude — live + test — timer (standalone, no app version) + tools
- New deck preset **Revision Toxicology (37)** in `timer/` and `test/timer/` (same file): sections T1–T13 (2, 1, 3, 4, 4, 3, 4, 3, 1, 3, 4, 2, 3 cards), card IDs T1-01… matching `tools/hy/revision/tox/Toxicology Revision.pdf` (91 pages, 27 cut lines).
- Toxicology revision deck built in `tools/hy/revision/tox/` by the cardiac/renal method: 386 pre-classified DocT questions in 13 fixed clusters (the 123 MISC questions placed by hand into clusters 6, 10, 12 and 13 via `misc_map.json`), 25 real-NEET items pulled from the 2024 and 2025 recall maps as a non-cuttable floor, writer brief, 13 section drafts, independent fact-checks with web verification of every dose (101 fixes applied), blind replay 358/365 then 362/365 after four card fixes. The three remaining misses are image-only snakebite stems the deck cannot carry.
- Two cards added at Naven's request for real-NEET items that had no card anywhere: lipid emulsion for local-anaesthetic toxicity and calcium gluconate for hydrofluoric acid (both on T3-03).
- `render.py`: shades of orange and rust T0–T13; `SUBJ`/`KIND` gain `T`; cover measures the how-to box first and sizes the section list to the space left above it (13 sections used to collide with it) — renal and cardiac covers re-rendered unchanged.
- Two-page spread version for horizontal viewing: `tools/hy/revision/tox/Toxicology Revision (two-page).pdf` (103 pages), built with `renal/spreads.py`. Card content is untouched; blank pages pad the gaps so every question sits on an odd page with its answer beside it.
- Fixed `renal/spreads.py`: its card-id pattern was `[A-Z]\d-\d\d`, which missed two-digit section codes (T10–T13), so twelve cards fell through as plain pages and five of them ended up with the question on an even page. Now `[A-Z]\d+-\d\d`. The renal two-page PDF is byte-for-byte unaffected (single-digit codes).
- Checked: timer script parses; live and test copies identical; PDF renders without errors; renal (98 pages) and cardiac (125 pages) re-render unchanged after the `render.py` edit; all 37 spreads verified as question-odd / answer-even by text extraction.

## T-216 — 2026-12-09 — Claude — live + test — timer (standalone, no app version) + tools
- New deck preset **Revision Renal & CRRT (32)** in `timer/` and `test/timer/` (same file): sections K1–K6 (6, 9, 4, 5, 5, 3 cards), card IDs K1-01… matching `tools/hy/revision/renal/Renal CRRT Revision.pdf` (98 pages, 13 cut lines; K2-09 and K6-01–03 are "+ plus").
- Renal revision deck built in `tools/hy/revision/renal/` by the cardiac method: DocT library (3,462 unique questions) keyword-filtered and classified (227 renal, 196 acid-base/electrolyte kept out for their own deck), clusters, writer brief, section drafts, independent fact-checks (60 fixes applied), blind replay 216/218 against keys (both misses are DocT keys the cards overrule and name). IDs renumbered sequentially (`id_renumber.json`).
- `render.py`: shades of brown K0–K6, revision cover label and "the way to hold it" for renal, and list items may carry embedded `- ` bullet lines (they were run together before).
- Checked: timer script parses; live and test copies identical; PDF renders without errors.

## T-215 — 2026-12-07 — Claude — live + test — timer (standalone, no app version) + tools
- New deck preset **Revision Cardiac (46)** in `timer/` and `test/timer/` (same file): sections C1–C6 (9, 8, 6, 9, 6, 8 cards), card IDs C1-01… matching `tools/hy/revision/cardio/Cardiac Revision.pdf`.
- Cardiac revision deck built in `tools/hy/revision/cardio/` (writer brief, section briefs, drafts, fact-checks, finals, replay results, cut list). `render.py`: shades of red C0–C6, "the way to hold it" label for cardiac anchors, section foundation box on dividers, cut-list pages at the back, and for cardiac only an answer that would fall below 8.8 pt runs onto a second answer page (why + trap + hook) instead of shrinking. Accepts `a` as a string as well as a list of lines.
- Checked: script parses (`new Function` on the page script); live and test copies identical; 102 → 125-page PDF renders without errors.

## T-214 — 2026-12-07 — Claude — live + test — timer (standalone, no app version)
- Revision Resp & MV preset: section R5 now 7 cards (PE split into four cards in the Part 2 rewrite); button reads "(40)". Card IDs match `tools/hy/revision/resp/Resp MV Revision - Part 2.pdf` for R2-03 onward.

## T-213 — 2026-12-06 — Claude — live + test — timer (standalone, no app version)
- New deck preset **Revision Resp & MV (38)** in `timer/` and `test/timer/` (same file): sections R1–R6 (8, 7, 6, 5, 5, 7 cards), card IDs R1-01… matching `tools/hy/revision/resp/Resp MV Revision.pdf`. Loading it files any running session of another deck under Past sessions (existing behaviour).
- Checked: script parses (`node --check`); live and test copies identical.

## T-212 — 2026-12-04 — Claude — live + test — timer (standalone, no app version)
- **Session breaks.** New **▶ New session** button (main bar, Log, Settings; key N, asks first): files the current session under **Past sessions** and starts the count from zero. Nothing is deleted. Loading a deck with no sections in common (e.g. Neuro ↔ Infection) does this by itself.
- Log shows **Past sessions** (date, deck, done, skipped, average per card, active time) with a CSV per session; JSON export now includes past sessions.
- One-time fix: neuro cards still counted in an infection session (after T-211) are filed as a past "HY Neuro" session, so the infection count starts at 0.
- Checked headless: 132 neuro cards in an infection session → header 0 done, Past sessions shows HY Neuro ✓ 132 · 6.5 min; Space ×2 then N → filed, count 0; no page errors.

## T-211 — 2026-12-04 — Claude — live + test — timer (standalone, no app version)
- **Timer now carries the HY Infection deck** (7 sections, 153 cards) as the default, with card IDs matching the printed PDF (BD-01…, RS-, IU-, PN-, FG-, IM-, SI-). Settings has **Load HY Infection (153)** and **Load HY Neuro (149)** in place of "Restore HY Neuro default".
- A saved session still on the neuro deck switches once to infection at its first card; every logged time is kept (log and CSV/JSON export unchanged). Same file in `timer/` and `test/timer/`.
- Checked headless (1440×900): an old neuro session reloads as BD-01 · "1 Bugs and drugs · card 1 of 25", Space moves to BD-02. App files, `pages/`, `js/ink.js` untouched.

## T-210 — 2026-12-02 — Claude — live — timer (standalone, no app version)
- **Study timer promoted to live** on the user's go-ahead: `timer/index.html` and `timer/sw.js`, identical copies of `test/timer/` (T-209). Served at `/trace/timer/`. Its saved session is separate from the test page's (the storage key includes the path); its service worker covers `timer/` only. App files, `pages/` and `js/ink.js` untouched.

## T-209 — 2026-12-02 — Claude — test — timer (standalone, no app version)
- **New page: study timer** (`test/timer/index.html`, one self-contained file, no libraries, no network calls) for Naven and HT studying the HY Neuro deck together on one laptop. Giant HH:MM clock and date; the current card ID (N1-01…) and its MM:SS timer; side strip with cards done / section total, session average, median of the last 5, projected section finish, cards reached by a planned stop time, and ▲ ahead / ▼ behind a target pace (default 7.5 min/card).
- Controls (big buttons + keys): Done (Space), Skip ↷ (S, listed for later, tap to jump back), Pause ⏸ (P, banner, paused time never counts), Undo (Backspace, restores the card and its timer), Back/Next (←/→), Fullscreen (F), Log (L), Settings (G). Screen Wake Lock keeps the screen on.
- Pace = median of the last 5 done cards (target until 3 are done); skipped cards and paused time are excluded. Section finish = now + this card's remaining estimate + remaining cards × pace.
- Every event is saved to localStorage at once (card, section, start, end, seconds active, paused seconds, status, session date); the key includes the page path, so test and live keep separate sessions. Log table with the 3 slowest cards ⚑; CSV and JSON export (`hy_timer_<date>.csv/.json`); Reset session asks first. No colour alone and no red/green: blue ▲, amber ▼, grey ⏸, with words and symbols.
- Deck (8 sections, 149 cards) and start section/card are editable in Settings.
- Offline: `test/timer/sw.js`, a network-first worker scoped to `timer/` only (fresh when online, cached copy offline). The app's own workers and caches are untouched.
- Checked: keyboard flow (done ×6, skip, pause/resume, undo, back/next), stats by hand (avg 7.0, median 8.0, ▲ 3 min), refresh mid-card keeps the card and timer, CSV opens as plain columns; headless Chrome loaded it, the server was stopped, and a reload still opened it with the state intact. Layout at 1440×900. Not touched: `pages/`, `js/ink.js`, the app.

## T-208 — 2026-11-28 — Claude — live — pages (sw pages-v12)
- **New page: ECG II** (`pages/ecg2.html`, EC2 = P12-1201…1207): 43 cards in 7 sections (blocks; bundles and pacing; short circuits; antiarrhythmics; K⁺, Ca²⁺, Mg²⁺; the QT; poisons), six closing traps from the packet's closing lesson, 33 closing questions. Same build as ECG I (packet pictures inlined, ✦ Hook boxes, the draft's traps on their own cards, trees and verdict tables). Two new computed drawings from one beat model: the five AV blocks on one time scale (first degree, Wenckebach, Mobitz II, 2:1, complete block as two clocks), and eight single beats side by side over a dashed normal (high K⁺ ×3 to sine wave, low K⁺ ×2, low and high Ca²⁺). Icons `icons/ecg2-*.png`, `ecg2.webmanifest`, index card, offline cache entries.
- **Every packet page shows the voice question beside its section** ("Section 1 · P12-1201"), on the home list and the section opening (`packet.py`); ECG I, Shock I and II rebuilt.
- Checked: diagcheck 0 issues; all pages ok at 390/800/1280 (now with ecg2); zoom and scroll ok; opening screens read by eye.

## T-207 — 2026-11-26 — Claude — live — pages (sw pages-v11)
- **New page: ECG I** (`pages/ecg1.html`, EC1 = P12-1101…1105), built on the packet engine like Shock I/II: 27 cards in 5 sections (wiring; two action potentials → waves; leads as cameras; ischaemia; ST–T changes that are not an artery), the six closing traps and the 25 closing questions. Each card: the lesson's own keys and boxes, its packet picture (inlined, ids made unique per use, decimals trimmed) or a new computed drawing (the relay road with artery and back-up rate at each level, the same road shaded for the vagus, calcium vs sodium action potentials on one set of axes, Wenckebach vs Mobitz II strips computed from one beat model), side-by-side splits, a ✦ Hook box of memory tricks, and the draft's traps placed on the card they belong to (each once; only real exam sources are shown as "Asked"). Three labels in `anchor_ap_ecg` moved in the page copy only (they sat on dashed guides); the packet file is untouched. Icons `icons/ecg1-*.png` (new `src/icons.py`), `ecg1.webmanifest`, an index card, offline cache entries.
- **Flowcharts redrawn (all packet pages):** `vis.branch` is now a tree (question on top, lines down to equal boxes, ✓ YES / ✕ NO marks as well as colour); with more than four answers it becomes a verdict table (situation → verdict → why). Naven chose this over the old boxes with a coloured strip. Shock I and II rebuilt with it.
- Engine (`packet.py`): a lesson box is drawn as a table only when its first row is a real header (every cell bold or empty); `Label: a | b | c` lines are shown as lists with dots. Shock I/II tables unchanged.
- Checked: diagcheck 0 issues on ECG I, Shock I and Shock II; all pages ok at 390/800/1280 (now including ecg1); zoom and scroll on ECG I ok; screens read by eye (cards 1–3, the athlete verdict table, the posterior/RV card, the home list).

## T-206 — 2026-11-26 — Claude — live — pages (sw pages-v10)
- Fix: on the tablet, zoomed past about 134%, swiping up stopped working once the page reached the lower part. Cause: the desk's scroll-box rule was written for the class `pane`, and the trauma, GI, endocrine and obstetrics pages use that same class for their own tab panels, so every tab panel got `overscroll-behavior:contain` and swallowed any swipe that started on it instead of passing it to the page. The rule is now `.desk>.pane`, so it reaches only the desk's own two boxes (`pages/css/desk.css`). T-203's test had moved the scroll position directly and so never went through a finger swipe.
- Checked with raw touch swipes (tablet 1462×914 and 914×1462, Notes open and shut, 100–200%): swiping down to the end and back up returns to the top on trauma, GI, obstetrics, Shock I and Shock II; endocrine unchanged by this release; desk 27/28 (local favicon only), pen 3/3, trauma 19/19, all pages ok.

## T-205 — 2026-11-26 — Claude — live — 1.4.57
- Promoted T-204's `js/voice.js` from test 1.3.170 (Naven had allowed live pushes). Checked first on test in the Mac: the index loaded by name in about 7 s with all 3,912 clips and 3,912 word timings (the stored copy had 3,131 timings); every P12 lesson part, 3,910 of them, plays from a Michael clip, ECG 777 of 777. No other file changed.

## T-204 — 2026-11-26 — Claude — test — 1.3.170
- Fix (Naven: ECG packet lessons show "no voice" on live 1.4.56): the Michael voice index `VIVA-P12.kidx.json` was found by listing the whole `voice-k` folder, which now holds about 7,800 files; the bridge listing took more than the 60 s timeout, so the app silently kept its older stored index (without the 781 ECG clips and without the newer word timings). `kIndex` in `js/voice.js` now looks the index up by name (`findFile`, already in bridge v7) and re-reads it only when its Drive modified time changed. Measured on the Mac: listing aborted at 63 s; root listing 3.4 s.
- Also protects `makeKokoro`, which reads the index before making clips and writes it back.

## T-203 — 2026-11-26 — Claude — live — pages (sw pages-v9)
- Fix: zooming the study side (slider, + button or pinch) made the trauma page's Mimics · Traps · Cards · Asked tabs slide further down with every step, and past about 134% the page could no longer be scrolled to its ends. Cause: sticky bars inside a scaled page move by scroll × zoom, so they drift; and the ink layer measured its page's height including itself, so it could grow but never shrink, leaving the scroll box out of step with the page. Now sticky bars sit in place while the study side is zoomed (they still stick at 100%) (`pages/js/desk.js`, `pages/css/desk.css`), the scroll box re-measures whenever the page grows or shrinks (a tab opened, recall on), and the ink layer measures the page without itself while staying tall enough for any writing already below the content (`pages/js/ink-mount.js`).
- Checked: slider and + from 100% to 250% on trauma A1 and B3, Shock I, Shock II, GI, obstetrics: tabs keep their gap, the page scrolls fully to top and bottom, no blank space after switching tabs while zoomed; writing at the bottom of a long tab survives switching to a short one; desk 27/28 (local favicon only), pen 3/3, trauma 19/19, all pages ok.

## T-202 — 2026-11-26 — Claude — live — pages (sw pages-v8)
- **One notebook per person.** HT's tablet uses the same Drive as Naven's, so both tablets would have read and written the same `studynotes-<page>.json`: her page could have opened his notes, and her writing could have saved over his file. Each tablet now asks once who is writing (Naven · HT · someone else; kept in `localStorage['desk.writer']`). Naven keeps the original names (`nb:<page>`, `ink:<page>`, `studynotes-<page>.json`, `studyink-<page>.json`), so nothing of his moves; anyone else gets their own (`nb:<page>:ht`, `studynotes-<page>-ht.json`, …). Settings shows "Notebook of <name>" with **Change who is writing**.
- On the trauma page only, a non-Naven writer takes over the notes this tablet already holds under the old names (HT wrote there before this release).
- Checked: two simulated tablets on one fake Drive (Naven writes → only `studynotes-trauma.json`; HT opens and sees none of his strokes, writes → only `studynotes-trauma-ht.json`; Naven reloads with his strokes intact and is not asked again); old trauma notes adopted for HT; Change who is writing asks again; desk 27/28 (the one miss is `/favicon.ico` on the local test server root), pen 3/3, trauma 19/19, all pages ok.

## T-201 — 2026-11-26 — Claude — live — pages (sw pages-v7)
- New study page **Trauma** (`pages/trauma.html`, icon TR, own manifest, in the library) from SPECIAL05A + SPECIAL05B: 16 concepts in two groups, all 24 cards (17 bank-hit) and all 13 top-ups placed once (the build asserts it), 95 traps, 81 real bank questions, 26 mimic pairs. Card text from Drive (`Trace › decks › SPECIAL05A/05B › cards.jsonl`, copied to `pages/src/trauma/cards.jsonl`); explanations from `data/explain.json`.
- Recall switch with **hand-picked blanks** (104), replacing the GI page's habit of hiding every bold word: equal-width boxes with a gap label, one tap uncovers one, Reveal all / Cover all again, tabs stay shut while recall is on. Rules in new `pages/src/CLOZE.md` (from Wozniak's 20 rules and Matuschak's prompt guide); the build fails on a blank that is too long, too crowded, lacks open words or is printed elsewhere on its screen, and writes `recall-read.txt` for a read-through (done: 8 blanks rewritten).
- New drawings: the eFAST windows and the REBOA zones; diagcheck 0 issues, anatomy read against `DIAGRAMS.md`.
- Fix (GI, endocrine, obstetrics): the desk strip (Pen, Notes, zoom, settings, backup, ← Pages) was white on those pages' white headers and could not be seen. `pages/css/desk.css` now gives the strip its own dark ground.
- Checked: trauma walk 19/19 (all 16 concepts at 390, 800×1280 and 1280×860 with no overflow; recall on/off, single uncover, reveal/cover, tabs, cards, miss list); desk on all six pages at three sizes.

## T-200 — 2026-11-25 — Claude — live — pages (sw pages-v6)
- Fix (Naven: "sometimes the pen doesn't write" after changing page or card): a writing layer created while the pen was already on started switched off, so strokes did nothing until the pen was toggled. That happened on every new notebook card, on each new notebook page and on a study screen opened for the first time. `pages/js/ink-mount.js` now creates each layer in the pen's current state. Reproduced in all three cases in headless Chrome, then fixed and verified; the desk walk is unchanged.

## T-199 — 2026-11-25 — Claude — live — pages (sw pages-v5)
- New study page **Shock II · fixing it** (`pages/shock2.html`, icon S2, own manifest, in the library): P12-201…206 from the live packet, 28 cards in 6 sections, the closing lesson, 6 traps and 25 closing questions. New drawings: the β1/α1 cell pathways (and where each inotrope acts; on a β-blocker), transmural pressure, PV loops for the three machines, the balloon pump's position and trace, Impella / TandemHeart / VA ECMO circuits, Harlequin, and trial bar charts.
- Shared engine: `pages/src/packet.py` now builds every packet page; `shock1/build.py` and `shock2/build.py` are short configs over it. Shock I rebuilt through it is identical apart from the arrowhead fix below.
- Fix (Shock I): the second heart drawing (CS-13) showed its flow arrows without heads, because both hearts defined the same marker id and the first sits in a hidden screen. Arrowhead ids are now unique per drawing; `diagcheck.py` gained an id check that flags duplicates and missing references.
- Checked: Shock II walk 36 screens, 0 errors, 0 overflow, 25 drill reveals; 0 diagram issues on both packet pages; every drawing read against `DIAGRAMS.md`; desk on all five pages at 390, 800×1280 and 1280×860; desk walk 27/28 (the 28th is the root favicon 404).

## T-198 — 2026-11-25 — Claude — live — pages (sw pages-v4)
- Study pages site (`pages/`, separate from the app; Naven: "make it live"). App code, `js/ink.js` and `js/db.js` untouched.
- Desk: backup state shown as a symbol (✓ ↑ ▢ ✕ ⊘, tap to read); notebook pages stack and scroll freely with an "End of <card> · n pages" break; pull past the end and hold to add a page; pinch/slider zoom around the fingers, settled on lift; ⇔ Fit per side; Cut/Copy/Paste through Trace's own clipboard (`trace.ink.clips`); new cards start in the last-used style, "This page" no longer changes new pages; study-side ink backed up to Drive as `studyink-<page>.json`; note when writing exists in the other orientation; Delete asks, then Undo, plus Deleted pages in ⚙; ← Pages in the strip.
- Shock I diagrams corrected: parasternal window to the LEFT sternal edge; subcostal view with the right heart nearest the liver; IVC measured 1–2 cm from the RA; labels off lines, pins and edges.
- New `pages/src/diagcheck.py` (measured label checks, run by `check.py`) and `pages/src/DIAGRAMS.md` (anatomy checklist). `shock1/build.py` now builds from the repo alone and reproduced the previous live page byte for byte.
- Checked in headless Chrome: 27 desk checks pass (the 28th is the root favicon 404); all four pages at 390, 800×1280 and 1280×860; Shock I walk 32 screens, 0 errors, 0 overflow, 0 diagram issues.

## T-197 — 2026-11-25 — Claude — live — 1.4.56 (data)
- Naven: "promote". Live `data/viva/P12.json` = test P12.20261124.1: the ECG foundation packets EC1 and EC2 (12 sections) between Shock II and ACS I; P12 is now 12 packets, 60 sections on live too. Data only (fetched fresh by the app), so no version bump. Michael voice and word timings already complete for every clip (3,912 with `tid`).

## T-196 — 2026-11-24 — Claude — live — 1.4.56
- Promoted test 1.3.169 to live (Naven asked for the GT walk changes live), **except `data/viva/P12.json`**: the ECG packets stay test-only until Naven says "promote" (live P12 stays P12.20261123.7, 48 sections).
- Live gains T-195 (GT walk paper cards, linked cards as Flow's answer side, no sync redraw, tab kept) and the 6 card corrections of T-194. The ECG pictures and section labels are shipped but unused on live until P12 is promoted.

## T-195 — 2026-11-24 — Claude — test — 1.3.168 (1.3.169: pane background fix)
- GT walk (Naven, 24 Nov): the question card and the Explain pane are paper cards like his studied cards (no dark pane); a linked card opens as Flow's answer side (title, question parts, answer, Why, Watch); explanation text uses the card answer typography.
- A sync no longer redraws the GT screens (it flickered every ~2 min and threw the walk back to Explanation); the walk keeps the open tab per question.
- Michael voice for the ECG packets EC1/EC2 and the four changed openings/closes: 781 clips, ~5 h, made 24 Nov (no failures). Word timings for them still to be made (ChatGPT agent task).

## T-194 — 2026-11-24 — Claude — test — 1.3.167
- **ECG foundation packets in P12** (written by a separate writer chat from Naven's prompt; review `tools/viva/p12/EC_review.md`): **EC1** ECG I: the wiring, the waves and the cameras (P12-1101–1105, 27 steps, ~126 min) and **EC2** ECG II: blocks, short circuits, drugs and what changes the waves (P12-1201–1207, 43 steps, ~159 min), placed after Shock II and before ACS I. 32 new cards V12-045–076, 58 drill items, 46 pictures (`data/viva/img/P12/P12_EC_*.svg`). P12 is now 12 packets, 60 sections (P12.20261124.1).
- Links: Shock II's close now leads into the ECG; ACS I opens from it; Rhythm and Cardiac drugs open with one line back to it.
- cardfix +6 from the ECG writer's checks: CVS10B|MI-25 (6 leads, UDMI 2018), ELEC03B|MGP-07 (Mg ladder in mEq/L), TOX01|TOX-07 (sex-specific QTc), HY2|CAR-07 (Fab: K >5, cardiac arrest), HY2|CAR-02 (single 12 mg adenosine). HY2|CAR-24 (Daniel T-depth rows) left for a later edit.
- check_viva: cardfix top-up keys skipped; topic ≤100 and line ≤400 characters.
- Voice: the new sections (and the four changed openings/closes) are not voiced yet.

## T-193 — 2026-11-24 — Claude — live — 1.4.55
- Promoted test 1.3.166 to live (Naven, 24 Nov 4:34 AM: "put it to test and check… if it works, put it to live also"). Same copy rules as T-082.
- Live gains T-191 and T-192: the GTs button (GT 7 and GT 8 answer sheets, systems, trends, 208 checked GT cards, Try/Read walk), recorder v2.9 source in tools/, and 5 card corrections (CCM08|CNS-27, HAEM01|HMT-08, HEMO04|FR-12, OBS02A|OBS-17, CCM02|CLABSI-22).
- Checked before release on test 1.3.165/1.3.166: home, sheet, By system, a system page, All GTs, a walk with every Explain tab (explanation, 3 linked cards, the earlier GT question, DocT text), Naven's and HT's profiles, phone width; no script errors.

## T-192 — 2026-11-24 — Claude — test — 1.3.166
- GT cards complete: all 208 (GT 7: 111, GT 8: 97), every batch independently fact-checked (logs in `tools/gt/review/`). Keys taught as current where the bank lags: GT7-142 (VA, not VP, ECMO for massive PE), GT8-21 (MI types replaced by the 2026 Fifth Universal Definition), GT8-98 (esmolol for theophylline dysrhythmia); each card names the bank's answer too.
- In HT's profile the GT cards' "you / your pick" lines are turned round so "you" is HT and Naven is named.
- cardfix +1: CCM02|CLABSI-22 (CoNS with the catheter kept: systemic antibiotics 10–14 days).
- Writer brief, check brief and assembly script kept in `tools/gt/`.

## T-191 — 2026-11-24 — Claude — test — 1.3.165
- **GTs** (new home button beside Viva, `#/gt`), built to Naven's design (voice + mockup, 23–24 Nov):
  - Papers list; each paper opens as an answer sheet of 150 tiles in sections A–C. Right = white, wrong = black, guessed = pencil stripes, blank = dashed; a folded corner = the other person also wrong; a second sheet behind + ×2 = missed in an earlier GT too. No ✓/✗ on tiles.
  - Filters Wrong · Guessed · Blank · Repeats · Shared; Walk N. Paper order / By system (same tile size). The papers rail folds to a thin strip.
  - "Where the marks went" and every system heading open a single-system page: tiles, trend (one row per GT, lost k of n, other person under), topics inside the system.
  - All GTs: score trend (right/wrong/blank bar per paper, both people) and each system across papers.
  - Walk: Try (answer hidden, tap reveals; nothing stored) or Read; options carry ✓ Key, You ✗, other ✗; card back = Answer · Why · Watch · Hook · Tempted; Explain pane tabs = Explanation | linked cards | the earlier GT question | DocT's text. Right-and-sure questions show DocT's own explanation. ←/→ keys.
  - Each profile sees its own sheet (Naven's in his, HT's in hers); walked questions are kept on the device.
- Data `data/gt/` (always fresh, kept offline in the app): GT 7 and GT 8, both people's results from recorder v2.9 re-captures, picks, guesses; systems/topics for all 300 questions; GT cards for every wrong/guessed/blank question of either person (208), written to Naven's rules and independently fact-checked (decisions taken without flags, per Naven). Question images in `data/gt/img/`.
- cardfix +4 (found by the GT card checkers): CCM08|CNS-27, HAEM01|HMT-08, HEMO04|FR-12, OBS02A|OBS-17.

## T-190 — 2026-11-24 — Claude — recorder — v2.9
- Recorder source now kept in the repo: `tools/recorder/` (v2.8 as installed, v2.9). No secrets in it; the connection stays in Tampermonkey storage.
- **v2.9 fixes** (found in the GT 7 and GT 8 captures):
  - Sectional GTs: DocT leaves finished sections marked `active`, so v2.8 read every section as A; sections B and C overwrote A's 50 records (answers, times, guess flags). Now the last unlocked active tab is the section. Checked on the 17 Nov Section B snapshot: v2.8 → A001, v2.9 → B001 (Q51).
  - Switching Mode relabelled an already-captured review to the new person (how HT's GT 8 review continued Naven's session and kept his wrong marks). Now only an unfinished live attempt is relabelled.
  - A review question showing the key with no wrong mark clears a stale wrong mark.
  - List filters ticked one after another each get their own list (the new one = grid minus the lists already read), so cumulative ticking no longer produces combined lists like "Wrong+Skipped+Guessed Right".
- GT 7 and GT 8 need re-capturing from DocT's review (both people) to recover guesses and HT's own wrong marks.

## T-189 — 2026-11-24 — Claude — live — 1.4.54
- Promoted test 1.3.164 to live on Naven's "promote" (24 Nov). Same copy rules as T-082 (root keeps `index.html` and `manifest.webmanifest`; `CONFIG.onlyDecks` stays `null` on live).
- Live gains T-181 to T-188: viva package **P12, NEET cardiology** (ten packets, 48 sections, drills at the end of each packet); the **Michael (Kokoro) voice** with the Voice: Michael / Iapetus chip; Michael word timings (all 3,131 clips have a `tid`, made by Naven's ChatGPT agent, checked 23 Nov: index read in the test tab, 3,131/3,131); "VT" said as "V T" in cardiac context.
- Checked before release: test tab on 1.3.164 read the Kokoro index with all timings; every root module passes `node --check`.

## T-188 — 2026-11-23 — Claude — test 1.3.164 (test only)
- The Michael (Kokoro) voice is made for all ten P12 packets: 3,131 pieces, about 16 hours.
- Read-along for Michael clips: when a Kokoro index entry has a `tid` (a `<deck>__<key>.t.json` timing file in Drive › Trace › voice-k, same `{"words":[[w,startMs,endMs]],"dur":ms}` format as the Gemini clips), the words light up on the real timings; until then they are spread over the clip. The timings are to be made by Naven's ChatGPT agent from `tools/viva/p12/Kokoro_Word_Timings_Task.md` (also in Drive › Trace).

## T-187 — 2026-11-23 — Claude — data only (test and live: `data/cardfix.json`, no version change)
- **171 card corrections** (Naven, 23 Nov: "you yourself decide and choose"): every flag from the cardiology (19 Nov), endocrine (22 Nov) and NEET-packet (23 Nov) lists decided by Claude. A card was changed when it was wrong, contradictory, missing the tested fact, or out of date against a current guideline (then the current answer goes on the card with an "Older keys" line); it was left when only a bank key or wording was disputed. Every change independently fact-checked; 2 dropped, 20 corrected by the checker (`tools/flagfix/VERIFY.md`, decisions in `decisions_cardio.md`, `decisions_endo.md`). Includes three Top-ups (CVS08C TU-02, CVS10A TU-01, CVS10E TU-01) and four endocrine Top-ups. Cards whose text changed show their card voice as not made.

## T-186 — 2026-11-23 — Claude — test 1.3.163 (test only)
- P12: the tenth and last cardiology packet, **Arrest, from the first minute to prognosis** (7 sections, 51 cards; new V12-035 accidental hypothermia), taught to AHA/ERC 2025 with the older numbers named as traps, written by Fable 5.2 with Claude's opening and closing, independently fact-checked (`tools/viva/p12/AR_review.md`). Package P12.20261123.7 (48 sections, 10 packets). The Michael voice is made for the nine earlier packets (2,548 pieces). Card-text flags from all ten packets (93) are in Drive › Trace › `P12_Card_Flags_23Nov.md` for Naven's approval; none applied.

## T-185 — 2026-11-23 — Claude — test 1.3.161, 1.3.162 (test only)
- 1.3.162: **The right heart and pulmonary hypertension** (4 sections, 26 cards; V12-040 Wells score, not walked), fact-checked (`RV_review.md`), placed before Aorta. Package P12.20261123.6 (41 sections).
- P12: **Pericardium, myocarditis and endocarditis** (4 sections, 32 cards; new V12-025 constriction vs restriction) and **Aorta: dissection** (3 sections, 22 cards; new V12-030 type and complication, V12-031 TEE signs and the effusion trap, V12-032 nitroprusside vs nitroglycerin toxicity, not walked), written by Fable 5.2 with Claude's opening and closing, independently fact-checked (`tools/viva/p12/RH_review.md`, `AO_review.md`). Package P12.20261123.5 (37 sections). The Michael (Kokoro) voice is made for the six earlier packets (1,748 pieces).

## T-184 — 2026-11-23 — Claude — test 1.3.160 (test only)
- P12: two more packets, written by Fable 5.2 with Claude's opening and closing, independently fact-checked (`tools/viva/p12/RY_review.md`, `DR_review.md`): **Rhythm: fast and slow** (5 sections, 27 cards; new V12-015 CHA₂DS₂-VASc, V12-016 vagal manoeuvre and adenosine fine print) and **Cardiac drugs and the poisoned heart** (2 sections, 10 cards; new V12-020 β-blocker and calcium-channel-blocker poisoning). Package P12.20261123.4 (30 sections).
- Kokoro making: the next clip is made while earlier ones upload (up to four at once), so a package is made several times faster.

## T-183 — 2026-11-23 — Claude — test 1.3.158, 1.3.159 (test only)
- 1.3.159: fixes a bracket in `voice.js` that stopped 1.3.158 from loading (syntax checks now run on the files as modules).
- P12 NEET cardiology: three more packets, each written by Fable 5.2 with Claude's opening and closing lessons and independently fact-checked (`tools/viva/p12/<S2|A1|A2>_review.md`): **Shock II: fixing it** (6 sections, 28 cards, new cards V12-002 receptor messengers and V12-003 the patient on a chronic β-blocker), **ACS I: recognising the infarct** (6 sections, 32 cards, V12-004 MINOCA; 2018 types as the exam answer, then the Fifth Universal Definition 2026), **ACS II: treating the infarct** (6 sections, 39 cards, V12-010 anticoagulant renal dosing, V12-011 post-MI VT mechanism by timing). Every section has an opening lesson; each packet ends with its tap-to-reveal check. Package P12.20261123.3 (23 sections).
- Shock I lesson voice made (Gemini Iapetus, 280 clips).
- **Kokoro voice** (Naven chose "Michael"): a free voice made in the browser (kokoro-js on WebGPU, so the Mac), MP3 at 48 kb/s, stored as base64 text in Drive › Trace › voice-k (`<deck>__<key>.b64`, index `<deck>.kidx.json`), keyed by the same part keys as the Gemini clips. The Viva package page has a **Voice: Michael / Voice: Iapetus** chip; lessons play in the chosen voice and fall back to the other where it has no clip; with Michael chosen, Make voice makes Kokoro clips (no voice allowance used). Kokoro clips have no word timings, so the read-along spreads the words over each clip.
- Speech: "VT" is said "V T" (ventricular tachycardia) when the text is cardiac, and "tidal volume" otherwise; before, cardiac cards said "tidal volume". Card clips whose text changes this way show as not made and need making again.

## T-182 — 2026-11-23 — Claude — test 1.3.157 (test only)
- P12 Shock I: sections 2–5 now open with a short lesson (about a minute each) that ties them to the arc; before, only section 1 had an opening lesson and the others showed just the question and the card count (Naven). Package P12.20261123.2.

## T-181 — 2026-11-23 — Claude — test 1.3.156 (test only)
- **NEET packets** (Naven, 23 Nov: viva-style packets built around what NEET asks, starting with cardiology; 9 cardiology packets planned in Drive › Trace › `NEET_Cardio_Packets_Plan_23Nov.md`). Package **P12 NEET cardiology** (`data/viva/P12.json`, `kind: "neet"`), first packet **Shock I: reading the failing heart**: 5 sections, 25 cards, an opening and a closing lesson, a narrated lesson on every card (written by Fable 5.2 to `tools/viva/p12/P12_BRIEF.md`, opening/closing by Claude, independently fact-checked: `tools/viva/p12/S1_review.md`), the 3D echo model on the echo steps, one new card V12-001 (loss of atrial kick in aortic stenosis, GT 8 Q16). About 70 minutes. No voice made yet.
- A NEET packet's walk: the section head drops "say your answer out loud"; each section ends with its chain (no 60-second timer); the packet's last section ends with a **tap-to-reveal check** (25 items; tap to open or close, Reveal all, Close all). Viva Map lists P12 as "NEET cardiology" with its packet names.

## T-180 — 2026-11-22 — Claude — test 1.3.155 + live 1.4.53
- **Endocrine Explain** (Naven: "complete explanation of endocrine section"): 6 decks — CCM01 (glucose, Marrow), ENDO01A (thyroid), ENDO01B (adrenal/pituitary/phaeo/carcinoid/DI), ENDO02A (glycaemic control), ENDO02B (DKA/HHS), HY5 (high-yield haematology and obstetric emergencies) — 125 cards + 10 bank Top-ups, written per BRIEF_v3 + ENDO_BRIEF (ADA 2025/2026 hospital chapter, 2024 hyperglycaemic-crises consensus, ADA 2009, JBDS, ISPAD 2022, ATA 2016/2014, JTA 2016, Endocrine Society 2014/2016, Association of Anaesthetists 2020, SSC 2021/2026, NANETS 2017, AABB 2025, ISBT TACO, NICE NG126, ACOG…) and fact-checked deck by deck (reviews `tools/explain/<deck>_review.md`). CCM01/ENDO02A cross-checked for consistency. Earlier decks unchanged in `explain.json`.
- Endocrine table layouts repaired as cardfix (layout only): ENDO01B ENDO-20, HY5 HEO-04, HY5 HEO-19.
- Question packs include NEET 2024 endocrine recall (`neet2024_endo.csv`).
- Card-text flags from the checkers are listed for Naven's approval (not applied).

## T-179 — 2026-11-20 — Claude — test 1.3.154 + live 1.4.52
- **GI Explain** (Naven: "explanations for the entire GIT section … put it in live app"): 12 decks — GI01A–C (ALF), GI02A–B (pancreatitis), GI03 (gut/AGI), GI04 (mesenteric ischaemia), GI05 (IAH/ACS), GI06 (ACLF), GI07A–B (cirrhosis), HY6 (high-yield GI) — 182 cards + 16 bank Top-ups, each written per BRIEF_v3 + GI_BRIEF (EASL 2017/ACG 2023 ALF, Revised Atlanta/ACG 2024, WSACS 2013, ESICM AGI/ESPEN 2023, ESVS 2025/WSES 2022, EASL 2023 ACLF + 2025 Kyoto + 2026 global ACLF definition, Baveno VII/VIII 2026, ICA–ADQI 2024, ACG 2026 HE…) and fact-checked deck by deck (reviews `tools/explain/<deck>_review.md`). Earlier decks unchanged in `explain.json`.
- GI table layouts repaired as cardfix (11 cards, layout only): ALF-22/27/37/39/40, PANC-25, MES-08/16, IAH-05/13, GIN-14 (pushed to data with this release; the cardfix data went out earlier the same day).
- Question packs now include NEET 2024 GI recall (`neet2024_gi.csv`). Test deck list adds GI04.
- Export for Naven's Gemini work: Drive › Trace › `GI_AnyHit_Export_20Nov.md` (94 any-hit cards + 16 Top-ups with Top-up lines and full explanations).

## T-178 — 2026-11-19 — Claude — test 1.3.153 + live 1.4.51
- **Fix:** the explanation's Listen strip vanished after Learn → Revise → Learn (the depth switch redraws the Explain pane and never re-mounted the strip). `mountVoice(el, c, isQ, xpOnly)` now re-mounts just that strip after the switch.

## T-177 — 2026-11-19 — Claude — test 1.3.152 + live 1.4.50
- **Fix:** CVS01 CVS-22 (clinical signs of tamponade) would not reveal — its explanation table was a bare row list, and `learnHtml` threw. Data fixed (head/rows), `explain.js` now accepts either shape, `build_explain_v2.py` converts row lists. Only this one entry was affected (all decks scanned).
- `data/explain.json` is now always fetched fresh by the service worker (like qbank/cardfix); the app keeps its own offline copy in kv.

## T-176 — 2026-11-19 — Claude — test 1.3.150–1.3.151 + live 1.4.49
- **HT's notes** (Naven: "add HT's deck pdf in cardiology section … it should appear for both"): a new **HT** tab in the Explain pane (beside NEET / Viva / Lesson), in both profiles, shows HT's annotated pages for the card: answer page and her added pages first, question page last. New `js/htnotes.js`; data in Drive › Trace › ht-notes › cards › `<DECK>.json` (WebP pages, matched to cards by the code printed in each page header; pages she inserted go with the card before them), read through the bridge and kept on the device.
- Loaded: CVS01, CVS02, CVS05A, CVS06A, CVS09, CVS10A, CVS10C, CVS10D, CVS10E (212 cards, all matched). Waiting: CVS05B, CVS06B, CVS10B (PDFs over 10 MB; Naven to download them to the Mac).
- Cardiology explanation voice (T-175 explanations): being made in OpenAI Cedar (lesson voice note), hit cards first; run from a browser tab through the bridge.

## T-175 — 2026-11-19 — Claude — test 1.3.149 + live 1.4.48
- **Cardiology Explain** (Naven: "do the entire cardiology just like other prev sections"): all 23 decks of 06 Cardiac Disorders + cardiogenic shock (CVS01–CVS10E, HY2) and the Top-up deck TU-IE — 477 cards + 21 bank Top-ups = 498 explanations, each with SPINE/PRIMER, written per BRIEF_v3 + CARDIO_BRIEF (AHA 2025, ERC 2025, ESC 2023 ACS, AHA/ACC 2025 ACS, ESC 2024 aorta, ESC/ERS 2022 PH, ESC 2025 pericarditis/myocarditis, 2026 UDMI…) and fact-checked deck by deck by an independent second pass (reviews `map/explain/<deck>_review.md`). Old decks unchanged in `explain.json`.
- Question packs now include NEET 2024 cardiology recall (`neet2024_cvs.csv`).
- HY2 Top-up ids: two different cards shared `T_6ad11458`; the fundus/BP-target card is now `T_6ad11458b` (qbank.json).
- Cardiology table layouts repaired as cardfix (21 cards, layout only, characters checked identical): ChatGPT-repaired CVS02/03/05A/06B/07B tables plus CVS09 AD-17/20/21/26, CVS05B ECHO-26, CVS10B MI-29, HY2 CAR-21/23/25/26/27.
- Test deck list adds CVS02, CVS05A, CVS10A–E (they had no Explain to show before).
- `check_learn.py` ignores letters inside the bold question stem (ACLS-54 "…\na durable LVAD").
- Not done: card-text corrections from the reviewers' FLAGS (list for Naven in Drive › Trace `Cardio_Card_Flags_19Nov.md`); they need his approval before entering `cardfix.json`.

## T-174 — 2026-11-15 — Claude — test 1.3.148 + live 1.4.47
- SPECIAL04A PK-09 (time- vs concentration-dependent killing) showed a jumbled table: the stored cards.jsonl keeps the PDF's printed line breaks, so cells that wrapped became separate lines and the renderer couldn't tell rows from wrapped cells. Layout-only cardfix: each row on one line, wording unchanged (cardfix 253 cards, version 1281a06875).
- Root cause is in storage and affects every table card with a long cell, in every deck. A full repair of the stored decks (audit → rebuild rows → new files beside the originals → check against the PDF pages → switch the library) is planned; prompt in `CHANGELOG`-adjacent handoff `Card_Table_Repair_Prompt_15Nov.md` (given to Naven for the ChatGPT agent).

## T-173 — 2026-11-15 — Claude — test 1.3.147 + live 1.4.46
- Naven uses a mouse on the Tab. The flow strip's tiles now slide with a mouse: the **scroll wheel** scrolls it sideways (vertical wheel → horizontal), and **click-and-drag** pulls it; a drag doesn't count as a tap on a tile (the following click is swallowed). Touch is unchanged (native swipe). Grab cursor on the strip.
- Checked in headless Chrome on a mock strip with the same code: wheel 200 → scrollLeft 200; drag 100 px → +100, 0 tile taps; a plain click still taps a tile.

## T-172 — 2026-11-15 — Claude — test 1.3.146 + live 1.4.45
- Naven's planner chats give plans as writer question IDs (P2-072); the Viva Map numbered tiles by position, so the two didn't match.
- The Viva Map tiles, the question header, the flow strip ("Q 72 · card 3/7"), the Desk and the Plan viva rows now show the **ID number** (P2-072 → 72). Ordering inside a package is unchanged (position `i`). `qNumOf` stays positional for the Plan's from/to range fields; `qIdN` is the shown number.
- Search accepts IDs: "P2-072", "P2 72", "p2q72", "P2 · Q72" match that question exactly (several IDs too); other text searches as before.
- **Paste plan** (chip in the Viva Map controls): paste any text; every ID in it, in order and de-duplicated, is found; unknown ones listed as "not in Trace"; then **Walk now** or **Add to plan…** (the T-168 day chooser).
- Checked in headless Chrome at 1280×800 (local server): P1 tiles show 130, 37, 35…; search "P4-011" shows only that tile; pasting "P4-011, P1-143, P7 Q110, P9-001" finds 3 (32 min) and flags P9-001.

## T-171 — 2026-11-14 — Claude — test 1.3.140–1.3.145 + live 1.4.44
- Flow top bar (Naven: Undo, Pause and Going out must not drop to a second line; the break box must not hold a row; nothing crammed):
  - Row 1 always holds close, title, clocks, the day plan, Back/Undo/Pause/Going out, the pen (when folded) and ⚙. Only the open pen tools take a second row.
  - Short of room, in this order: button labels go, the two pace cells (Per card, Vs avg) go, the title narrows to about 130 px and the clock labels go.
  - The day plan is now label-over-value cells (UNTIL 9:30 / 40m left · BREAK / 33m earned) in the same dark box as the clocks.
  - "Break due" moved from the stripe over the card into the bar: its own gold box, BREAK DUE / 34m earned, Take break, One more Q (Take, +1 Q when narrow).
- Strip: slides sideways (no scrollbar); on every card the tile you are on goes to the left edge (the first step of a question brings its "Q n" label too); swipe right to see earlier ones. The window now spans 8 questions back and 12 ahead. The tiles keep at least half the strip; "This walk" gives way with an ellipsis.
- Checked in test at 1280×800, 1138×712 and 800×1280 (all one row with Break due showing).

## T-170 — 2026-11-14 — Claude — test 1.3.139 + live 1.4.43
- 3D echo model (v2 by the study chat, source `echo_model_v2_src.tar.gz` in Drive › Trace) hosted at `echo/index.html`, with a new embed mode (`?embed=1`: no page chrome, 3D chest and echo screen side by side, stacked when taller than wide; state from the URL hash or `postMessage({type:'echo-model', model})`; tells the parent `echo-ready`).
- `js/echo.js`: on the answer face of a viva step whose step has a `model` object, the card pane gets a "3D MODEL" box; one iframe is kept alive for the whole walk and laid over that box (fixed layer, follows it each frame), so each new step only sends its state: no reload. Hidden on the question face, on intermissions and outside a walk. Hide/Show in the box (remembered; toggles in place so the lesson voice keeps playing).
- Checked at 1280×800 and 800×1280 in test: P11 Q1 step 1 (PLAX, left side) → step 2 (camera from the feet), no reload; gone after leaving the walk.
- Open/close lessons carry no `model` objects, so they show no model.

## T-169 — 2026-11-14 — Claude — test 1.3.138 + live 1.4.42
- Viva P11 Echo (E1–E11, 11 questions, version P11.20261114.1) loads from Drive › Trace › viva › P11; section "Echo, IVC & eFAST", short name "Echo".
- Lesson voice (Cedar, 788 parts) made in priority order: E1, E10, E11, E6, E9, E8, then the rest.
- Sync outage 14 Nov ~3:30–6:00 PM: the bridge script asked Google for authorisation again (every call got the "Authorization needed" page, shown in Trace as "Failed to fetch"). Naven re-authorised at 6:02 PM; the Mac synced at 6:03 PM.
- Voice done: 788/788 parts, 0 failed, index reindexed and checked (0 missing).

## T-168 — 2026-11-14 — Claude — test 1.3.136–1.3.137 + live 1.4.41
- Viva Map walk list: new "+ Add to plan" button. It asks which day: Today, Tomorrow, each day to Mon 16 Nov, or Spread over the days left (split evenly, in list order). Adding to a day that already has a list puts the new questions at its end.
- Stored in the Plan as `P.vlists` (synced with plan.json): `vivaLists`, `addVivaList`, `removeVivaList`, `moveVivaList` in plan.js.
- Plan page (both the stretch page and the first-stretch page): a "Viva lists" block per day with walked/total, minutes, Start (walks the ones not yet walked, in order), Move (date) and Remove.
- Viva Map: "Today's viva list" banner with "Walk the N left".
- Checked at 1280×800 in test: add (2 sections, 15 questions) → banner → Plan block → Start opens "Viva list · 15 questions" → Remove.

## T-167 — 2026-11-14 — Claude — test 1.3.135 + live 1.4.40
- **Opened question: the section's other questions (bottom right) and the tier badge were dark.** The metal colours were defined on the Viva Map screen, but the opened question is drawn on top of the page, outside it; only bronze numbers (light text) showed. The colours now live on `:root`. Checked at 1280×800: badge and the six G4 tiles in metal.

## T-166 — 2026-11-14 — Claude — test 1.3.132–1.3.134 + live 1.4.39
- **Package tab rows** stacked the tile, text and mosaic on top of each other: each row was a button holding the tile's button, which the browser splits. Rows are now a plain row with the text as the button (checked at 1280×800).
- **Opened question**: tapping a card now only **looks** at it (a browse: nothing timed, counted or logged; checked: 0 views, 0 study events), and a separate **Start here ›** button starts a real walk from that card (Naven, 3:20 AM). The lesson and spine rows were misaligned (each part was laid out as its own full-width row); fixed.
- Looking at cards (any browse flow) no longer shows the clocks.
- Note (Claude): tonight's screens were checked by script in a narrow window before release, which missed layout faults Naven then saw on the Tab; from here each screen is looked at at 1280×800 before it ships.

## T-165 — 2026-11-14 — Claude — test 1.3.131 + live 1.4.38
- **Viva Map showed 0 walks** (Naven, 3:14 AM). The synced record had Naven's 128 marks (copied from the Tab and the Mac by T-160) but no "reached the spine" events from any device, and the dots counted only those. A walk of a question now counts from any of: reaching the spine, a Fluent/Patchy/Blank mark (marks are given at the spine), or a session in which every card of the question was walked; times within 30 minutes are one walk. On live data this gives 64 questions walked (P1 29, P4 33, P6 2). The Plan and the strip (`syncedDone`) also treat a mark as reaching the spine.
- Still to find: why no spine step has been recorded on the Tab since T-153 although marks are given there.

## T-164 — 2026-11-14 — Claude — test 1.3.130 + live 1.4.37
- **The Plan's viva lanes count walks from every device.** `vDoneAfter` (which marks a planned viva question done and moves the lane on) read only this device's record; it now also reads the synced walks (study events `<q>:done`, T-160). `vivaDoneToday` / `vivaDoneEver` already did. Naven asked (3:09 AM) whether the Viva Map changes reach the Plan.

## T-163 — 2026-11-14 — Claude — test 1.3.129 + live 1.4.36
- The legend in the walk strip (T-162) is removed (Naven, 3:05 AM: no explanations inside the flow). Colours unchanged.

## T-162 — 2026-11-14 — Claude — test 1.3.128 → live 1.4.35
- **The walk strip follows the Viva Map code** (Naven, 3:02 AM). Cards: white = not yet, light blue ×1, blue ×2, deep blue ×3+ (every walk counts, today's included; the gold "new card" colours of T-153 are gone). Opening and closing lessons: round, blue once heard (this walk, before, or on another device). Spine: a bullseye, blue once walked to. The step you are on has a gold outline. A legend shows when the strip is opened.
- Checked in test (P10 Q1 walk): tiles vl1 cur, vb1…, vl1, vs1 as expected. Promoted to live with the same copy rules.

## T-161 — 2026-11-14 — Claude — live — 1.4.34
- Promoted test 1.3.127 to live on Naven's word (14 Nov, 2:53 AM: "build up this one and put it into live", with the data sync). Live gains T-157 (viva P10 Blind zones, voiced), T-158 (looking back at a card plays its lesson voice; lessons and spine keep their colour), T-159 (heard lessons from synced study events), T-160 (Viva Map, synced viva walks and marks, one-time copy of device-only walks and marks).
- Checked in the test tab first (1.3.126): Viva Map 267 tiles in 48 sections over 9 packages; opened P1 Q25 with its 5 cards; "start here" on card 3 started a 3-card walk; picking P1 G5, G6, G4 with one question left out and G6 moved first gave 18 questions in that order (walk began at Q37); Package tab 61 mosaics / 304 card pips; Priority tab 24 gold, both arrangements.

## T-160 — 2026-11-14 — Claude — test — 1.3.126 / 1.3.127
- **Viva Map** (`#/vmap`, new `js/vivamap.js`; from the Viva list and each package page), as designed with Naven on 14 Nov (canvas "Trace — Viva Map views"). Package → Section (the writer's generator, named in `SECTIONS`, drafted from each group's questions) → Question → Cards.
  - **Tiles**: one per question, the whole tile in metal by tier (gold S, silver A, bronze B), its number in the package; **one dot under it per full walk** (reached the spine), up to 3 then +n. Fluent/Patchy/Blank only as a tag in the opened question.
  - **Map** tab: summary (walked per tier, days to 17 Nov, gold+silver not walked per day), search (question, section, package), show Gold/Silver/Bronze, Not walked only; **Pick to walk**: tick sections (numbered in the order ticked), tap a question to leave it out (or add it alone), + All gold, + Gold & silver; the **walk list** tray above the nav with ↑ ↓ × per entry, time estimate, **Start flow** (one walk across the list, in that order; a card under an earlier question in the list shows "seen above").
  - **Opened question** (tap a tile): place in the hierarchy, tier, kind, last mark, walks; the walk as a list: opening lesson, every card (title, deck · code, walked ×n, blue by times walked; tap = start the walk at that card), closing lesson, spine (bullseye); Walk from the start, Spine only · 60 s, + Add to walk list, marks, the other questions of the section.
  - **Package** tab: per section, each question's own mosaic: round lessons (blue once heard), cards white → ×1 → ×2 → ×3+ like the Mosaic, bullseye spine; + Walk list per section.
  - **Priority** tab: arrange "Tier, then system" or "System, then tier"; show tiers; untick rows; Walk the ticked.
- **Synced viva record** (Naven: no data only on one device). A walk reaching the spine and every Fluent/Patchy/Blank mark are now also saved as study events with 0 ms (`<q>:done`, `<q>:mark:<mark>`), which go to TraceEvents like other study and come back on every device. `plan.vivaDoneToday/Ever` and `viva.marks()` read them. **Once per device**, the walks and marks kept only on that device are copied into the synced record with their original times (`migrateViva`, fixed ids, flag `vivaSync1`); nothing is deleted. Naven-only (HT has no viva).
- 1.3.127: search no longer matches spine text; days left counts whole days.

## T-159 — 2026-11-14 — Claude — test — 1.3.125
- **Heard lessons and spines come from synced data.** The strip's "heard before" now also reads every synced study event (TraceEvents kind `study`, code `<q>:vq|vclose|spine`), so a lesson heard on the Tab shows on the Mac and on later days, not only on the device that heard it.
- Data audit (14 Nov, 2:20 AM, live 1.4.33 on the Mac): 371 Trace card views since 3 Nov (Tab 360, Mac 11), none waiting to sync, plus 789 cards from War Map Log history; a card's seen count adds every Trace view and its War Map Log count (e.g. MV01 #10: 3 views + 1 Log = ×4). Viva walks of deck cards are stored as ordinary views, so they count for NEET work. Study events since T-153: 23, all opening lessons and look-backs. A scripted P10 walk in test recorded vq, vclose and spine correctly.
- Correction to what Claude told Naven in chat at 2:08 AM: a card's seen count is **not** once per day; every view counts. "Once per day" applies only to the day's card count.

## T-158 — 2026-11-14 — Claude — test — 1.3.124
- **Looking back at a card now plays its lesson voice** (Naven, 14 Nov 1:56 AM, asked many times). The card face drew the lesson but its player was only connected on the live card (`!flow.peek`). Now it is connected when looking back too; Autoplay and the move-on at the end of the clip still apply only to the live card.
- **Opening and closing lessons and the spine keep their colour.** The strip lit them only when heard in the current sitting, so after Continue or on another day they went grey. Heard lessons and spines are now remembered per profile (`vivaHeard`), and a question already walked to its spine counts as heard (`vivaDoneEver`). Heard before = blue (like a card covered before); heard in this walk = gold.
- Voice: **P10 Blind zones** 414 lesson clips made in Cedar (no failures). **P6:** a re-scan of all 1,720 timed clips found 50 faulty ones (mostly old Iapetus clips reading the style prompt aloud or repeating); remade in Cedar. These 50 need word timings again (local Whisper).

## T-157 — 2026-11-13 — Claude — test — 1.3.123
- **Viva P10 Blind zones** (P10.20261113.1, 6 questions, 20 V-cards, 51 lessons) loads from Drive › Trace › viva › P10_v13Nov with its 5 figures; first two-digit package (`VIVA_PKGS`/`VIVA_DRIVE` gain 'P10'; V-cards number 10001+). Its 6 checked fixes are in `data/cardfix.json` (HY3|EMS-15; ENDO01A ENDO-06, 08, 10, 12, 13), now 252 cards, version b1f21e7a13. Test `onlyDecks` gains ENDO01A and HY3. `check_viva.py`: 0 errors. The writer's held TOX05|SNAKE-15 fix is not included (awaits Naven).
- **Lesson voice made today in Cedar (OpenAI `oa-cedar`), 8,202 clips:** P8 727, P2 1,914, P3 2,030, P5 1,509, P7 2,016, P6 6 changed lessons. Every lesson of P1–P8 now has a clip. Word timings: P2 done by Naven's local-Whisper agent; P3, P5, P6 (6), P7, P8 queued with it. Bridge monthly cap `VOICE_LIMIT_SEC` raised to 500,000 by Naven (Cedar seconds count against it).

## T-156 — 2026-11-13 — Claude — live — 1.4.33
- Promoted test 1.3.122 to live on Naven's word (13 Nov, 5:14 AM: "I allow u to push the app to test and live as well"). Same copy rules as T-082; `CONFIG.onlyDecks` stays `null` on live. Live gains T-153 (viva time stored as study time, Listen first press, tile colours), T-154 (viva P2, P3 lessons, P5, P6 13 Nov version, P7 lessons, P8 from Drive; Drive folder names Pn_*; 168 more card corrections) and T-155 (Special Topics Explain).
- Checked in the test tab before promoting (1.3.122, two reloads): all eight packages present, P2 29 / P3 34 / P5 20 / P6 25 / P7 28 / P8 15 questions from Drive with opening lessons, figures stored for P2, P5, P6, P7, P8 (P3 still downloading at the time); cardfix e38c147358, 246 cards.

## T-155 — 2026-11-13 — Claude — test — 1.3.122
- **Special Topics Explain** (Naven, 13 Nov, 4:29 AM: "explanation for miscellaneous topics that contains brain death"): NEET Explain v3 for SPECIAL01 Brain Dead Organ Donor, SPECIAL02 End of Life Care, SPECIAL03 Nutrition in ICU, SPECIAL04A/04B Pharmacokinetics, SPECIAL05A/05B Polytrauma — 93 cards and 21 bank Top-ups, each built from the real questions linked to it, with a story spine per deck. One writer per deck (BRIEF_v3), each checked by an independent reviewer (REVIEW_BRIEF, online sources); `data/explain.json` version b443eedf9b. SPECIAL02 added to test `onlyDecks`.
  - **SPECIAL01** (18 cards, 1 Top-up): 13 changes, 10 factual (Niemann 2015 hypothermia figures; hydrocortisone "non-inferior" removed; CD4 not proof of HIV; UNOS ECD definition; Maastricht V versions). Card FLAGS: apnoea test needs PaCO₂ ≥60 AND ≥20 rise with pH <7.30 (card "or"); EEG, evoked potentials, CTA/MRA no longer accepted (2023 guideline); Hb 10/Hct 30 dated; routine thyroid hormone unsupported (NEJM 2023); HBsAg/HIV absolute contraindications dated; DONOR-17 table row misplaced.
  - **SPECIAL02** (12 cards, 2 Top-ups): 18 changes, 12 factual. Adds Harish Rana v Union of India (SC, 11 Mar 2026: clinically assisted nutrition and hydration is treatment that may be withdrawn; best interests); EAPC 2024 palliative sedation; Law Commission reports corrected (196th, 210th, 241st); MoHFW 2024 guidelines still a draft. "SEP-59" is the sepsis card. FLAGS: EOL-08, 10, 11.
  - **SPECIAL03** (17 cards, 1 Top-up): 19 changes, 14 factual (ESPEN 2023 gives early, not low-dose, EN in SCI, abdominal trauma, TBI, prone, open abdomen, diarrhoea; erythromycin 24–48 h; Doig refeeding benefit secondary only; ESPEN adjusted weight IBW + 20–25% of excess). FLAGS: NUT-01, 05, 06, 07, 09, 11–16; card NUT-15 says EPaNIC early PN day 1–2 (trial: day 3).
  - **SPECIAL04A** (11 cards, 1 Top-up): 12 changes, 9 factual (metoprolol 5 mg IV ≈ 12.5 mg oral; ARC prevalence Udy 2013; phenytoin feed break). FLAGS: PK-04 daptomycin total weight, PK-05 vancomycin moderately bound, PK-10 targets, PK-11 prolonged β-lactam infusion now favoured (BLING III cure, JAMA 2024 meta-analysis, SSC 2026).
  - **SPECIAL04B** (11 cards, 3 Top-ups): 18 changes, 13 factual. FLAGS: colistin load 9 MU not 12 MU, renal cuts deeper than consensus and label; vancomycin row 2009-era (AUC 400–600, CRRT 7.5–10 mg/kg 12-hourly); gentamicin 10 mg/kg above guideline; azole levels; C. auris UTI key disputed. The deck has no sedative or antiepileptic cards.
  - **SPECIAL05A** (10 cards, 10 Top-ups): 19 changes, 14 factual (ATLS 10th responder bands <15% / 15–40%; hypocalcaemia "lethal diamond" not an ATLS 11 change; anterior cord infarct paraplegia below the level; IO flow ≈150–165 mL/min). FLAGS: POLY-01, 04, 05, 06, 08, 09, 10 and 9 Top-ups.
  - **SPECIAL05B** (14 cards, 3 Top-ups): 14 changes, 8 factual (Cosgriff odds ratios predict coagulopathy, not death; MAP 50 vs 65 final report neutral; PATCH-Trauma secondary outcomes; Geerts UFH 12-hourly, fewer DVT not PE). FLAGS: POLY-11, 13, 15, 16 (UK-REBOA harm), 18, 19, 21–24.
- Files: `tools/explain/special0*` (`_learn.py`, `_topups_learn.py`, `_review.md`), qpacks; `build_explain_v2.py` deck list.

## T-154 — 2026-11-13 — Claude — test — 1.3.121
- Naven (13 Nov, 4:29 AM): put all the finished viva packages into Viva. **Viva now loads P2 Infection (P2.20261111.2, 29 questions), P3 Neuro with lessons (P3.20261110.2, 34), P5 Arrest, ACLS, PE (P5.20261113.1, 20, new), P6 Renal–metabolic, new version (P6.20261113.1, 25), P7 Abdomen with lessons (P7.20261111.1, 28) and P8 Toxicology (P8.20261113.1, 15, new; lessons on G1 and G4 only) from Drive › Trace › viva**, with their figures. P1 and P4 still come from the repo. No lesson voice made for any of these yet (P6's voice from 11 Nov is kept; clips whose text changed in the new version will be silent until remade).
- **Drive folders:** a package folder may now be named `Pn` or `Pn_<anything>` (the writer renamed P6's to `P6_v13Nov`, which the old exact-name match missed, so new devices could not get P6). Folders with "old" in the name are skipped; with several, the exact name wins, else the newest. When the chosen folder has no `img` folder, the figures are read from another folder of the same package (P6's stayed in `P6_old_11Nov`). `P8` added to `VIVA_PKGS`.
- **Card corrections:** the packages' checked fixes were compared with `data/cardfix.json`; 168 not yet applied (P2 70, P3 30, P5 49, P7 9, P8 10) are now in, all P6 fixes were already there. 246 cards; version e38c147358. Every fix's new text was confirmed present afterwards.
- `CONFIG.onlyDecks` (test) gains CCM02, CCM07, CCM09, CVS07C, CVS08A–E, SEP01D, SPECIAL04B, TRIALS01A.
- `tools/viva/check_viva.py` on each joined package: 0 errors apart from the expected "old text not found" for fixes already applied, and P6's figures (in the old folder). Lesson counts: P2 235, P5 162, P8 67.
- To check the joined packages here, one joined copy of each was written to the Trace folder as `scratch-viva-P2.json` … `scratch-viva-P8.json` (not read by the app).

## T-153 — 2026-11-12 — Claude — test — 1.3.120
- Naven (12 Nov, 11:42 PM): viva time was not stored like other study; Listen did not play again after coming back; tile colours. Phone Desk left as it is, on his word.
- **Viva time is study time.** The opening lesson, closing lesson, spine, a "seen above" card and looking back are now stored as events of kind `study` (deck `VIVA-<pkg>`, code `<question>:<step>`, ms; at least 1 s, at most 30 min a step), kept on the device and pushed to `TraceEvents` like views. They count in the day's minutes (`daily`) and the Loft's study hours (`studyIntervals`, which also feed the day plan's earned breaks), never as cards. A card walked for the first time is already stored by its view, so nothing is counted twice. Before this, all of that time was on the Tab only (`vivaTimes`) or lost. War Map Log rows are unchanged (cards only).
- **Listen:** a Listen that was paused, then left behind (other side, Explain, another card), made the next Listen press only stop it, so it seemed not to play. Now a press on a strip plays at once (stopping anything else); on its own paused strip it carries on; on its own playing strip it stops.
- **Viva tile colours:** a card covered before today is blue, darker the more times covered (×1, ×2, ×3+, the app's blue scale); a new card is gold: dark while ahead, gold once done in this walk, pale gold where it comes again. Lessons and spine: gold once done.

## T-152 — 2026-11-12 — Claude — live — 1.4.32
- Promoted test 1.3.119 to live on Naven's "Promote it" (12 Nov). Same copy rules as T-082; `CONFIG.onlyDecks` stays `null` on live. Live gains T-150 (card parts i and j) and T-151 (NEET Explain for OBS01, OBS02A, OBS02B).
- Correction to my chat reply of 12 Nov (not to any entry): the NEET explanations of the respiratory decks have not been voiced; only RESP01A was tried when Explain voice was built (T-100). Voicing of NEET explanations is not done for any deck except that trial.

## T-151 — 2026-11-12 — Claude — test — 1.3.119
- **Obstetrics Explain** (Naven, 12 Nov: "the other aspect of obstetrics, use Fable"): NEET Explain v3 for OBS01, OBS02A and OBS02B — 43 cards and 5 bank Top-ups, each built from the real questions linked to it, with a story spine per deck. Written by three Fable writers (one per deck, BRIEF_v3) and checked by three independent Fable reviewers (REVIEW_BRIEF, online sources); `data/explain.json` version ce17b94eb6.
  - **OBS01** burden, physiology, MEOWS/omqSOFA, airway, ventilation, delivery, radiation (14 cards, 1 Top-up): 11 changes, 3 factual (desaturation time ~5 min vs ~7½ min, McClelland 2009; base excess softened; GINA against SABA-only). FLAGS: OBS-01, 02, 03, 05, 08, 09 (card's MEOWS systolic bands differ from the published chart), 11, 12, 13, T_82a35a02.
  - **OBS02A** hypertensive disorders, eclampsia and magnesium, HELLP, fatty liver (15 cards, 2 Top-ups): 12 changes, 3 factual (CHIPS complications 3.7% vs 2.0%; a misdescribed stem; NO/prostacyclin "less"). CHIPS, HYPITAT-II, CHAP, NICE 80 mL/h, SMFM Doppler timing, ASFA III and Swansea confirmed online. FLAGS: OBS-15–23, 25, 27, 29, both Top-ups (OGTT 4–12 weeks).
  - **OBS02B** haemorrhage, AFE, sepsis, PPCM, maternal arrest, T/F review (14 cards, 2 Top-ups): 13 changes, 7 factual (praevia timing ACOG 36+0–37+6 / RCOG 34+0–36+6 after bleeding; omqSOFA SBP under 90; pyelonephritis 14 days; AWHONN table items; a misdescribed GT stem; iliac ligation 40–60%; ATLS responder bands). OBS-43 now has parts i and j. FLAGS: OBS-30–33, 35–39, 42, both Top-ups.
- Writers' and reviewers' files: `tools/explain/obs01*`, `obs02a*`, `obs02b*` (`_learn.py`, `_topups_learn.py`, `_review.md`).

## T-150 — 2026-11-12 — Claude — test — 1.3.118
- Cards with more than eight lettered statements (25 cards, e.g. OBS-43, ABG-30, CLD-36, FR-17): parts i and j were not recognised and ran into part h. `md.js` now reads parts a–j (and the ink text-select strips i/j labels too). Checked by rendering every card with the old and new code: only those 25 cards change. `tools/explain/check_learn.py` accepts a–j too.

## T-149 — 2026-11-12 — Claude — live — 1.4.31
- Promoted test 1.3.117 to live on Naven's "promote" (12 Nov). Same copy rules as T-082; `CONFIG.onlyDecks` stays `null` on live. Live gains T-148 (Desk links by itself, same Wi-Fi only).

## T-148 — 2026-11-12 — Claude — test — 1.3.116, 1.3.117
- Naven (12 Nov): no linking. Now any device walking a flow offers itself, and any device that opens Phone Desk joins it: open Flow › Phone Desk on the phone or the Mac and it shows whatever the Tab is studying. No code, no "This is the Tab / phone". One offer per profile and channel (`Trace/desk-<l|t><n|h>-o.json` / `-a.json`); the offer is withdrawn when the flow ends; a Desk opened later is picked up within about 10 s; if the Desk closes, the flow offers again.
- Same Wi-Fi (or the phone's hotspot) only: the Drive relay is removed. When the network keeps the two apart, the Desk says so ("Can't reach the Tab on this Wi-Fi") and keeps trying.
- The Flow bar shows "DESK ●" while a Desk is linked.

## T-147 — 2026-11-12 — Claude — live — 1.4.30
- Promoted test 1.3.115 to live on Naven's "Promote" (12 Nov). Same copy rules as T-082; `CONFIG.onlyDecks` stays `null` on live. Live gains T-146.

## T-146 — 2026-11-12 — Claude — test — 1.3.115
- Naven (12 Nov, photo of the live Day plan): text showed over the 7:30–8:00 PM rows. It was the note and "Clear today's plan" from under the timeline: the timeline was squeezed to the screen's height, so they sat over its rows. The timeline now keeps its full height.

## T-145 — 2026-11-12 — Claude — live — 1.4.29
- Promoted test 1.3.114 to live on Naven's instruction (12 Nov: "make it live so that I can check"). Same copy rules as T-082; `CONFIG.onlyDecks` stays `null` on live. Live gains T-141 (day plan), T-142–T-144 (phone Desk, wide-screen layout, no flicker). On live, the Desk's `desk-*` files in the Trace folder are the live app's own (code kept per channel).

## T-144 — 2026-11-12 — Claude — test — 1.3.114
- Naven (12 Nov): the Desk flickered every time Drive refreshed. Each background sync redrew the whole Desk page (and left an extra clock running each time). A sync now never redraws the Desk; the mosaic is redrawn only when a tile changes, and it scrolls only when your place changes.

## T-143 — 2026-11-12 — Claude — test — 1.3.113
- Naven (12 Nov): the Desk can run on the Mac beside the Tab. Any browser works; on a wide screen (900 px and wider) the Desk now lays out side by side, with larger clocks and tiles.

## T-142 — 2026-11-12 — Claude — test — 1.3.109–1.3.112
- New **phone Desk**, from the approved model: the phone beside the Tab shows the time, the study block's ring ("until 2:50 PM · 0:31 left"), the next break and breaks earned, the three clocks (Session · Question · Card, with pace and the expected finish), the day strip (the hour before now and three after), the question in hand, and the mosaic: Questions (one tile per question, with its time and mark) or Cards (by question, or 5 a row), lighting up as the Tab moves. Portrait: clocks above, mosaic below; landscape: side by side. The phone's screen stays on while the Desk is open. Pause and breaks show as a strip. Display only (no controls).
- **Linking:** Flow › Phone Desk. On the Tab, "This is the Tab" shows a 4-digit code; on the phone, "This is the phone" and type it. Both remember it, and the Tab offers the link again when Trace opens.
- **How it travels:** a direct WebRTC link on the same Wi-Fi or hotspot (updates within a second). The Drive bridge only introduces the two (`Trace/desk-<code>-o.json` and `-a.json`, overwritten each time). When the direct link cannot open (some networks keep devices apart), they fall back to a relay through Drive: the Tab writes `desk-<code>-s.json` when something changes (at most every 12 s, and every 2 min regardless; stops after 4 hours), the phone reads it every 15 s and runs the clocks itself in between. The relay carries only the Desk picture (times, positions, tile states, the current question's title), no card text.
- **Test-build note:** these `desk-*` files are a second isolated exception to the test build's "never writes to Drive" rule (the first is the Flow-message pilot, AGENTS §10). Nothing else is written.
- Checked in a test browser: the code, the offer and answer, the relay, and the Desk page drawing live from a viva walk. That browser blocks direct WebRTC links, so the direct link itself is still to be proven on the Tab and the S24.

## T-141 — 2026-11-12 — Claude — test — 1.3.108
- New **Day plan** (`#/day`, "Day plan" on the Plan's top bar), from the model Naven approved on 12 Nov:
  - Rows of 10, 15, 30 or 60 minutes; blocks of Study, Break, Rest, Meal and Out. Tap a row to add a block there, tap a block to change its type, times or note, or remove it. "Fill free time…" puts study with breaks into the empty time between two times (blocks already there are kept).
  - A "now" card: the block you are in, when this session ends and how long is left, the next break, breaks earned, time studied today and time since the last break.
  - **Breaks** (Naven's choice of all three approaches): Meals and Out are fixed; break time is earned while studying (default 1 min for every 5 min, a break is 10 min, due after at least 45 min of study; all three adjustable); a break falls due only at the end of a question in a viva walk, or between sections in other flows, never in the middle of one, with "Take a break" (opens Going out) or "One more question" (asks again a few minutes later). A planned break taken late moves the blocks after it by the same amount, up to the next meal or Out.
  - The Flow bar shows "until 3:30 · 1h 12m left · break 12m earned".
- Kept on this device, per profile (`trace-test.day` in the test build). Study time comes from the cards walked today (the same intervals as the Loft's study hours).
- Next: the phone Desk, reading this and the walk live.

## T-140 — 2026-11-12 — Claude — live — 1.4.28 (test 1.3.107)
- Test 1.3.107: in a viva walk the first clock reads SESSION (Session · Question · Card).
- Promoted test 1.3.107 to live on Naven's instruction (12 Nov: "we have to update it in the live app"). Same copy rules as T-082; `CONFIG.onlyDecks` stays `null` on live. Live gains T-138 and T-139. The live Plan and the live viva data are separate from the test build's: viva rows added in test are not on live.

## T-139 — 2026-11-12 — Claude — test — 1.3.106
- Naven (12 Nov) after trying T-138: a card done once now lights up (gold ring) wherever it comes again later in the walk, so he can see how much is already covered; the spine tile is round like the two lesson tiles; the timers read Session · Question · Card, left to right; on a lesson looked back at, Autoplay plays it (turning Autoplay on starts it straight away), where before it stayed silent.

## T-138 — 2026-11-12 — Claude — test — 1.3.104, 1.3.105
- Naven (12 Nov): lessons had no place in the strip, Back could not reach them, no time per question, the viva could not be planned, and the thread was an old one. An independent review of the code confirmed these and found more; all fixed here.
- **Steps.** A viva walk is now a list of steps per question: opening lesson (O) → cards → closing lesson (C) → spine (S). The strip shows them question by question (Q-numbered as on the package page, a window around where you are); the counter reads "Q n/61 · card k/304". Tapping a tile you have reached shows it.
- **Back** (button, ← key, swipe) looks at the step before, lessons and spine included, without undoing or deleting anything; "Back to now" returns. Before this, Back from a lesson undid the card before it (deleting its logged view and time), ← or swipe on a lesson threw the lesson away, and on the first lesson Back moved forward. Undo is unchanged (the Undo button).
- **Time.** Each step is timed (pause, breaks and time away taken out; at most 30 min a step); the bar shows the step's time (CARD / LESSON / SPINE) and the question's time, both running. Time per question is kept on this device (`vivaTimes`). A lesson's time no longer lands in the next card's time, which had inflated per-card numbers.
- **Plan.** "+ Add viva" on the Plan (or "+ Plan this package" on a package page) adds a viva row in questions: which questions, how many a day (or spread), from which day. It has its own row and never uses the card pace. A question is done when its spine is reached. "Walk today's viva" starts just today's questions.
- **Thread.** In a viva walk the thread is today's viva plan: its questions laid out from the start, each filling in (by your Fluent / Patchy / Blank mark) as you finish it, with questions past the plan after a "beyond plan" mark; with no plan for today, the questions finished today. "Day thread" switches back to the card thread.
- **Clock fixes.** Pause then Going out then I'm back no longer corrupts the clock; nothing moves on while paused or out on a break; a card's time can no longer be negative; Pause also pauses the lesson voice and the spine's 60-second timer; a lesson playing with the screen off counts as study, not time away.
- **Other.** Continue brings a viva walk back as a viva walk (lessons, spine, "seen above"), not as plain cards. An "Again" copy of a question's first card no longer replays the opening lesson. Ordinary flows now show tiles around the current card instead of only the first 60.
- Not changed: viva cards still don't write War Map Log rows, and viva marks, question times and done questions stay on this device.

## T-137 — 2026-11-11 — Claude — live — 1.4.27
- Promoted test 1.3.103 to live on Naven's instruction (11 Nov: "promote it live"). Same copy rules as T-082; `CONFIG.onlyDecks` stays `null` on live. Live gains T-136 (viva lessons zoom with the size control; mouse right-click marking menu with colours, underline, box, circle, bold, select & move; lesson lines markable; player bar keeps its size).

## T-136 — 2026-11-11 — Claude — test — 1.3.101–1.3.103
- Naven (11 Nov, photo of P1-141 closing lesson): size showed 200% but nothing grew. The opening and closing viva lessons lacked the zoom wrapper (`.zw`) that the card size applies to; added.
- Naven uses the Tab in Samsung DeX with a mouse. Selecting words with the mouse and right-clicking on a card, a lesson or the Explain pane now opens Trace's marking menu instead of the browser's: five colours, Highlight, Underline, Box, Circle, Bold (a heavy underline: card text itself can't change weight), Select & move (selects what was just marked and turns on the pen tools with Lasso), Copy text, Ask, and the Explain-only items. The menu stays open so marks can be combined; it closes on ✕, a click outside or scrolling. Highlights, underlines and bold follow their words when the text reflows; boxes and circles are placed where the words are. The same menu opens from the pen's text-select tool. On the question side, mouse text selection is now allowed and a drag-select no longer reveals the answer.
- 1.3.102: lesson lines had no word anchors, so neither the menu nor the pen's text-select could mark them; each lesson paragraph and the question title now carry fixed keys (`ls:n`), leaving card numbering untouched.
- 1.3.103: at 200% the lesson's sticky player bar grew too and covered a third of the screen; it now stays its normal size while the text zooms.

## T-135 — 2026-11-11 — Claude — live — 1.4.26
- Promoted test 1.3.100 to live on Naven's instruction (11 Nov: "Promote only"). Same copy rules as T-082; `CONFIG.onlyDecks` stays `null` on live. Live gains T-134 (table rows that start with a number or a lower-case word stay rows; bold numbered steps keep their lines).

## T-134 — 2026-11-11 — Claude — test — 1.3.100
- Naven (11 Nov, photo of CVS05B ECHO-36): a table whose rows start "**1. …** | …" ran into one paragraph. The line joiner (`reflow`, js/md.js) took any line starting with a digit or a lower-case word as the continuation of the line above, table rows included. A table row right after a table row now always stays its own row; numbered steps written in bold ("**1. Triage-RTS…**") also keep their own line and number. 252 card fields change, 240 of them gaining table rows that had been run together (none lose any). Card text unchanged.

## T-133 — 2026-11-11 — Claude — live — 1.4.25
- Promoted test 1.3.99 to live on Naven's instruction (11 Nov: "Promote the app"). Same copy rules as T-082; `CONFIG.onlyDecks` stays `null` on live. Live gains T-128 to T-132: viva packages from Drive (P6 with lessons, voice and local word timings) and 10 more P6 card corrections; size, Fit, ink, Back and scrolling on opening and closing lessons; card tables recognised and drawn with lines; numbered steps and article "a"; the lesson trim fix for lines starting with a word the voice's note also said. Viva and voice stay on Naven's profile only.
- Known and accepted by Naven: some Google (Iapetus) closing-lesson clips say an extra "smoothly" taken from the style note; left as it is.

## T-132 — 2026-11-11 — Claude — test — 1.3.99
- Naven (11 Nov): when the Google voice reads its style note aloud ("…Normal short pauses at full stops only.") and the lesson line itself starts with "Normal" ("Normal modified shock index is 0.7 to 1.3"), the app's trim kept part of the note. `alignRun` (js/lesson.js) matched the script to Whisper's words from the front, which takes the first place a word is heard, so the line's first word landed on the note's "Normal" and playback started inside the note. It now also matches from the back (last place a word is heard) and moves any word the front match put earlier than that; the clip then starts at the real line. The end-of-clip cut is unchanged.

## T-131 — 2026-11-11 — Claude — test — 1.3.98
- Naven (11 Nov, photo of SPECIAL05A POLY-10): the numbered steps 1–5 ran together as one paragraph, and the last line "a **full paralytic dose**" showed as a part **a**.
  - `js/md.js`: a line starting "1. ", "2) " … keeps its own line and shows its number in a box (`p.sub.num`); before, a line starting with a digit was taken as the continuation of the line above. 38 card fields change this way.
  - A line starting with "a " is the article, not part **a**, when the field has no part **b** and the "a" is followed by bold text or the line above is unfinished; it is joined to the line above. 4 fields change (CVS07C PCA-45, SC-B SC-B-11, SPECIAL01 DONOR-04, SPECIAL05A POLY-10). Card text unchanged.

## T-130 — 2026-11-11 — Claude — test — 1.3.96, 1.3.97
- Naven (11 Nov, photo of HEMO05A PERF-07): tables in cards showed as text with bars, a stray small line appeared mid-card, and a part letter sat above a two-column layout.
  - `js/md.js`: a table row is now any line with a `|` between cells (`a | b`, `a| b`, ` | b` for an empty first cell, `a |`), also when the line starts with a bullet (the bullet stays inside its cell). Before, a bullet line was taken as a list item, so its `|` showed as text, and a following row like ` | • Low VO2…` became a one-row table drawn as a small header line. A row group whose first row starts with a part letter (`b B. LOW | C. HIGH`) shows the letter above the table. The first row is a header only when its cells are short labels (≤45 characters); otherwise every row is data. Across all 2,648 cards, 263 fields render differently; 13 gain a table (e.g. BS01B BS-16/23, CVS10D MI-67/68, RENAL02 AKI-31, CVS07A PCA-19).
  - `css/app.css`: tables have a frame, a shaded header row, row lines, and column lines in the landscape column layout (stacked on phones as before). 1.3.97: two- and three-column tables stay in columns on narrow screens too, since stacking lost which column a line belonged to.
  - Card text unchanged. Ink rooms are keyed by table order, so a note in a later table of the 13 cards above may sit one table off.

## T-129 — 2026-11-11 — Claude — test — 1.3.93–1.3.95
- Naven (11 Nov): the opening and closing lessons of a viva question had no size control and no pen, highlighter or Select text, and from a closing lesson there was no way back.
  - **Size, Fit and ink on the opening and closing lessons**: they now sit in a card face of their own (`.c-q.vi-lesson` with its own tags row), so the size slider, Fit, pinch, pen, highlighter and Select text work as on any card. Their marks are kept per question: `ink|VIVA-<pkg>|<question>-open` and `-close`.
  - **Back**: from a closing lesson or an opening lesson, the left button goes back to the card before (the step is undone, as Back does on a card); from the spine card it returns to that question's closing lesson. Going back before an opening lesson shows the opening lesson again when you come forward.
  - 1.3.94: Back also works on the closing lesson and spine of the last question of a walk (the walk counts as finished there, which had hidden the button). 1.3.95: Back from a lesson now really steps back (it was swallowed while the card animation ran).

## T-128 — 2026-11-11 — Claude — test — 1.3.92
- **Viva packages load from Drive** (Naven, 11 Nov: load the writer's finished packages and voice them). The viva writer now keeps full packages, with lessons and figures, in Drive › Trace › viva › Pn as `Pn_*.json` pieces of 60 KB or less (index: project `claude/viva/Drive_Packages_Index.md`); they are too big for the repo. `js/viva.js` lists that folder through the bridge, joins the pieces (00a/00b give package, cards, lines, explain, fixes; numbered pieces append questions in study order) and re-reads only when a piece's name or date changes. The SVG figures in `Pn/img` are read the same way, kept on the device (kv `vimg`) and shown through blob URLs (`imgSrc`). A repo copy wins only if its version is newer. Switched on per package (`VIVA_DRIVE`) once its card corrections are in `data/cardfix.json` and its decks are on test: **P6 first** (`P6.20261111.1`, 25 questions, lessons on every question, 33 figures).
- **10 more P6 card corrections** applied to `data/cardfix.json` (148 cards): RENAL04 RRT2-12 (PD vs HD sodium and chloride columns swapped), RRT2-01 (SLED Qd), ABG02 ABG-22/24, HY1 ABE-02/06/17 (calcium gluconate 30 mL, UKKA), ENDO02B DKA-15, ELEC03A CAL-13.
- **P6 lesson voice made**: 1,725 clips in `VIVA-P6`; 1,215 in OpenAI `oa-cedar` (until the OpenAI credit ran out), the last 510 in Google Iapetus (Naven's choice). Word timings: 208 clips by OpenAI Whisper; the rest by a local Whisper (small.en) on Naven's Mac, run by his own agent, which writes `<key>.t.json` and links them in the index. Bridge `VOICE_LIMIT_SEC` raised to 300,000 by Naven.
- `VIVA_PKGS` now lists P1–P7 (P2 and P5 appear once loaded).

## T-127 — 2026-11-11 — Claude — live — 1.4.24
- Promoted test 1.3.91 to live on Naven's instruction (11 Nov: "promote"). Same copy rules as T-082; `CONFIG.onlyDecks` stays `null` on live. Live gains T-126: NEET Explain for RESP05, RESP06A, RESP06B, RESP07A, RESP07B and 7 more Top-up explanations.

## T-126 — 2026-11-11 — Claude — test — 1.3.91
- **NEET Explain for the last five respiratory decks** (Naven, 11 Nov: "restart the respiratory leftover chapters"), same v3 method, each written from its real questions and then fact-checked by an independent reviewer with sources (`tools/explain/<deck>_review.md`). Card text unchanged.
  - **RESP05** pulmonary artery catheter (15 cards; 12 questions): 18 changes, 9 factual (PACCS trial named, PA rupture incidence and mortality from verified series, Edwards normal ranges and SVI, thermodilution error directions). FLAGS: SWAN-03, 04, 07, 09, 12, 14.
  - **RESP06A** PE diagnosis (13 cards, 1 Top-up; 33 questions): 14 changes, 6 factual (post-operative DVT risk peaks in week 3, Heit recurrence figures, V/Q diagnostic yield, 2022 PH definition). FLAGS: PE-01, 02, 03, 04, 07, 08, 13; Top-up T_9885f6ac.
  - **RESP06B** PE treatment (13 cards, 2 Top-ups; 31 questions): 20 changes, 11 factual (ICOPER predictors, andexanet scope, extended-treatment wording, rifampicin–anticoagulant timing and NOAC exposure falls, perfusion-scan dose claim removed). HI-PEITHO (NEJM 2026) and the 2026 AHA/ACC PE guideline included after checking. FLAGS: PE-14, 18, 19, 20, 21, 23, 24, 25.
  - **RESP07A** pneumothorax (13 cards, 1 Top-up; 38 questions): 11 changes, 6 factual (card incidence figures are consultation rates for all pneumothorax, BLUE 88% confirmed, needle-site failure from the Laan meta-analysis, OPTICC and Walker 2021 figures). FLAGS: PLEU-03, 04, 06, 10, 11, 12.
  - **RESP07B** pleural effusion, infection, haemothorax (14 cards, 3 Top-ups; 19 questions): 21 changes, 13 factual (Leung CT criteria, ADA pooled accuracy, malignancy commonest eosinophilic cause, Akulian 2022 tPA/DNase bleeding, Lentz 2019 manometry). FLAGS: PLEU-14, 15, 17, 18, 19, 20, 21, 22, 23, 24, 26.
- `explain.json` rebuilt (0222da427f): 19 decks, 266 cards; Top-up explanations now 21 (7 new). RESP06A and RESP06B added to test `CONFIG.onlyDecks` (117).

## T-125 — 2026-11-10 — Claude — test and live — 1.3.90 / 1.4.23
- Naven (10 Nov), straight to live: **one Viva button** on the palace instead of one tile per package. It opens a new Viva page (`#/viva`) listing the packages in order (P1, P3, P4, P6, P7; `VIVA_PKGS` re-ordered), each with its question count; a package page's Back now returns to that list.
- **Viva questions numbered** on the package page: one running number down the left (1 to 61 in P1) across all the G-groups, in place of P4's per-group handles (①, ②…).

## T-124 — 2026-11-10 — Claude — live — 1.4.22
- Promoted test 1.3.89 to live on Naven's instruction (10 Nov: "put it to live"). Same copy rules as T-082 (every file in `test/` except `index.html` and `manifest.webmanifest`); `CONFIG.onlyDecks` stays `null` on live.
- Live gains T-121 to T-123: NEET Explain for RESP04; viva packages P1, P3, P6, P7 (P1 with checked lesson voice; P3/P6/P7 without lessons yet); 115 card corrections from P1/P3/P6/P7 (140 cards in `data/cardfix.json`); Top-up explanations (14); the app plays OpenAI (`oa-`) clips. Voice and viva stay on Naven's profile only.

## T-123 — 2026-11-10 — Claude — test — 1.3.89
- **P1 lesson voice made and checked** (Naven approved 10 Nov): 3,418 clips in deck `VIVA-P1`. Google voice (Iapetus) for all but question P1-133, which was the OpenAI pilot (voice `oa-cedar`, 66 clips; kept, not remade). Google quota raised to 30 requests a minute by Naven's request; monthly cap raised to 165,000 s by Naven (used about 153,700).
- **Quality scan** of every clip against its script (Whisper word timings): 81 flagged, 52 real faults (style instruction read aloud, words lost, long silences), the rest false alarms (numbers and abbreviations heard differently, Whisper dropping a first sentence). The 52 were remade in Iapetus: 37 clean; 15 failed again (mostly the instruction read aloud again; one ended in invented speech), so those 15 were remade in Cedar and all passed the re-scan. P1 now has 81 Cedar clips.
- **App plays OpenAI clips**: `js/voice.js` `hasClip` accepts an index entry whose voice is `oa-…` as well as the Google voice. Bridge v8 source in `backend/` (separate `OA_USED_SEC` / `OA_LIMIT_SEC`; Code.gs VERSION 8) is in the repo but **not yet deployed**; the live bridge is still v7.
- **Viva packages P3 (neuro, 34 questions, 31 V-cards), P6 (renal and metabolic, 25 questions, 20 V-cards) and P7 (abdomen and nutrition, 28 questions, 20 V-cards) loaded** from the viva writer chat (`claude/viva/P3.json`, `P6.json`, `P7.json`, versions `.20261110.1`). They have no narrated lessons yet, so no voice. `VIVA_PKGS` now `['P4', 'P1', 'P3', 'P6', 'P7']`; 36 more decks in test `CONFIG.onlyDecks` (115). Checker: 0 errors, 0 warnings for each (with the cardfix layer).
- **96 checked card corrections from P3, P6, P7** applied to `data/cardfix.json` (P3 39 on 29 cards, P6 36 on 23, P7 21 on 18; 140 cards in the layer now). Sources and the check note on each fix are in the package files.
- **Top-up explanations** for 14 bank Top-ups (RESP01A 1, RESP01B 1, RESP02A 3, RESP02B 1, RESP03 3, TOX03B 1, TOX04 2, TOX05 2), written and fact-checked 10 Nov (`tools/explain/*_topups_learn.py`, `topups_review.md`); `explain.js` uses the Top-up's own source line. `explain.json` rebuilt (b64292b023).

## T-122 — 2026-11-10 — Claude — test — 1.3.88
- **Viva package P1 (haemodynamics and shock) loaded** (Naven, 10 Nov): `P1.20261108.10` from the viva writer chat — 61 questions in G1–G8, 44 new V1 cards, 426 narrated lessons; 24 lesson figures in `data/viva/img/P1/`; card figures cut from the PDF decks for HEMO01B HDM-14, HDM-17, HDM-21 and HEMO04 FR-07. `VIVA_PKGS` now `['P4', 'P1']`; 22 more decks in test `CONFIG.onlyDecks` (79). Checker: 0 errors, 2 warnings (P1-036 and P1-129 opening lessons say "on your screen" with nothing shown).
- **19 checked card corrections from P1** applied to `data/cardfix.json` (16 cards; 76 cards in the layer now; SPECIAL05B POLY-22 corrected on top of its 7 Nov fix). Sources on each card.
- No lesson voice yet for P1 (Naven approved it 10 Nov; made next, in the test tab).

## T-121 — 2026-11-10 — Claude — test — 1.3.87
- **NEET Explain for RESP04 (13 cards: the immunocompromised patient in respiratory failure, the transplant lung by calendar, CT patterns, NIV/high flow evidence and outcome; bronchopleural fistula and air leak; the brain-dead lung donor).** Same v3 method; 12 real questions (`tools/explain/qpack/RESP04.md`). Independent fact-check (`tools/explain/resp04_review.md`: 17 changes, 8 factual — double-lumen tube side for a fistula, IPS onset, acute lung GVHD not an entity, Spitzer criteria and DAH timing, Nocardia duration, EFRAIM odds ratios, donor PaO₂ criterion, Pierson series). Card text unchanged. FLAGS: RSC-19, 21, 25, 26, 28.
- Bridge note (State block was stale): Code.gs VERSION 7, deployed web app version 13.

## T-120 — 2026-11-10 — Claude — live — 1.4.21
- Promoted test 1.3.86 to live on Naven's instruction (10 Nov: "promote"). Same copy rules as T-082; `CONFIG.onlyDecks` stays `null` on live. Live gains T-119: NEET Explain for RESP03.

## T-119 — 2026-11-10 — Claude — test — 1.3.86
- **NEET Explain for RESP03 (16 cards: sepsis hypoxaemia and ARDS, PReVENT, post-operative lung, intra-operative ventilation, intra-abdominal hypertension, obesity).** Same v3 method; 11 real questions (`tools/explain/qpack/RESP03.md`; RSC-12 asked 5 times). Independent fact-check with every trial figure looked up (`tools/explain/resp03_review.md`: 22 changes, about 6 factual — PReVENT sedation claim removed, obesity NIV meta-analysis significance, ARDSNet starting VT, ICOUGH and IMPROVE figures). Card text unchanged. FLAGS: RSC-02, 05, 10, 12, 13.

## T-118 — 2026-11-09 — Claude — live — 1.4.20
- Promoted test 1.3.85 to live on Naven's instruction (9 Nov: "Promote."). Same copy rules as T-082; `CONFIG.onlyDecks` stays `null` on live. Live gains T-117: NEET Explain for RESP02B.

## T-117 — 2026-11-09 — Claude — test — 1.3.85
- **NEET Explain for RESP02B (15 cards: ventilating obstructive disease, auto-PEEP, drugs for the attack, weaning and outcome).** Same v3 method; 33 real questions (`tools/explain/qpack/RESP02B.md`); the deck story continues RESP02A. Independent fact-check (`tools/explain/resp02b_review.md`: 11 changes, 5 factual — GOLD/ICU mortality after ventilation, ERS/ATS 2017 NIV after extubation, Pseudomonas FEV₁ cut-offs, BTS asthma doses, Tuxen Vei). Card text unchanged. FLAGS: DocT keys on COPD-21/22/23; card gaps on COPD-16, 22, 24, 28, 29.

## T-116 — 2026-11-09 — Claude — live — 1.4.19
- Promoted test 1.3.84 to live on Naven's instruction (9 Nov: "Promote"). Same copy rules as T-082; `CONFIG.onlyDecks` stays `null` on live. Live gains T-115: NEET Explain for RESP02A (COPD).

## T-115 — 2026-11-09 — Claude — test — 1.3.84
- **NEET Explain for RESP02A (COPD, 14 cards)** (Naven, 9 Nov: next respiratory part). Same v3 method: built from the 44 real questions linked to the cards (`tools/explain/qpack/RESP02A.md`; COPD-10 asked 13 times), 6-step deck story, independent fact-check with sources (`tools/explain/resp02a_review.md`: 10 changes, 2 factual — BTS NIV pressures and timing of the first gas). Card text unchanged. FLAGS: wrong DocT keys on COPD-10/12 (intubate at pH 7.28 awake: NIV case) and COPD-11 (Haldane over dead space); dated card text on COPD-06 (pre-Rome exacerbation definition) and COPD-08 (PaCO₂ >45 as 'severe').

## T-114 — 2026-11-08 — Claude — live — 1.4.18
- Promoted test 1.3.83 to live on Naven's instruction (8 Nov: "Yes fr both"). Same copy rules as T-082 (every file in `test/` except `index.html` and `manifest.webmanifest`); `CONFIG.onlyDecks` stays `null` on live.
- Live gains T-095 to T-113: NEET Explain for RESP01B and RESP01C (HT starts respiratory), the RESP01C ARDS-42 correction, the viva layer with P4 narrated lessons (read-along, player bar, Autoplay / Tap to play), card voice (Listen, speed) and the Make voice double tap. Voice and viva stay on Naven's profile only.
- Checked before release (demo, live path): modules load, version 1.4.18, `onlyDecks` null, no page errors.

## T-113 — 2026-11-08 — Claude — test — 1.3.83
- **Correction: RESP01C ARDS-42** (Naven, 8 Nov: yes to the correction). `data/cardfix.json` replaces the card's Watch line: early corticosteroids are the one drug exception (DEXA-ARDS, RECOVERY; conditionally recommended by ATS 2024 and SCCM 2024); older grade tables still rate steroids D. Sources on the card. 61 cards in the layer.
- **P4 lesson voice checked.** All 2,727 clips scanned against their scripts with the Whisper word timings. 72 had an audible fault (style instruction read aloud inside the played part, a repeated sentence, or the script not followed) and were remade; 2 key-point clips (P4-009 s2, P4-012 s5) kept reading the instruction and were remade with a shorter key-point instruction. Clips whose extra speech sits before or after the line are trimmed by the app and were left.

## T-112 — 2026-11-08 — Claude — test — 1.3.82
- Package **P4.20261108.6** (writer chat): lessons for all 49 P4 questions (G3–G9 and EV added; 330 lessons). Figures added: `P4_G3_aprv_release`, `P4_G5_eit_crossing`, `P4_G6_lus_grades`, `P4_G6_diaphragm_mmode`, `P4_G7_signal_chain`, `P4_G9_wind_clock`; card figure `card_RESP02B_COPD-17.png`. Checker clean. Voice for the 37 new questions made overnight 8 Nov (2,065 clips).

## T-111 — 2026-11-08 — Claude — test — 1.3.81
- **Fix: lesson index entries lost during long runs.** Two calls saving the index at once could drop each other's entries (Drive hands a stale copy); `voiceReindex` restores them from the clips' own files but ran only at the end, and an app update cut the G1+G2 run short (269 made clips looked missing). It now also runs every 6 calls.

## T-110 — 2026-11-08 — Claude — test — 1.3.80
- **NEET Explain for RESP01B (16 cards) and RESP01C (17 cards)** (Naven, 8 Nov: HT starts respiratory today). Same v3 method as RESP01A: built from the real questions linked to each card (`tools/explain/qpack/`), deck story (spine, primer, step), independent fact-check with sources (`tools/explain/resp01b_review.md`: 10 changes; `resp01c_review.md`: 11 changes). Card text unchanged; FLAGS list where cards or question keys disagree with current evidence (e.g. RESP01C ARDS-42: dexamethasone and the 2024 steroid guidance).

## T-109 — 2026-11-08 — Claude — test — 1.3.79
- Viva page **Make voice** buttons need a second tap within 4 s ("Tap again to start · …"). A stray tap had started all of G1 and G2 (116 min); it was stopped after 4 clips.

## T-108 — 2026-11-07 — Claude — test — 1.3.78
- Package **P4.20261107.10** (writer chat): G2 lessons for 6 more questions (P4-006, 008, 016, 009, 197, 214); new figure `P4_G2_pv_loop.svg`. 78 lessons in all; checker clean. No voice made for G2 yet.

## T-107 — 2026-11-07 — Claude — test — 1.3.77
- **P4-198 lessons remade at the new pace** (72 clips, 12.2 spoken characters a second, about 18 min). 2 clips still carried extra speech after three tries (Gemini read its style note aloud, once before the text): the app now also starts a lesson clip just before the script's first word, as well as stopping just after its last, so neither is heard.

## T-106 — 2026-11-07 — Claude — test — 1.3.76 · bridge (Apps Script version 12)
- **Fix: Gemini rate limit.** Making lessons three calls at a time hit Gemini-TTS's limit of about 10 requests a minute per project (429). The bridge now waits and retries (15, 30, 45, 60 s); the app sends two calls at a time. Clip entries are also kept on each MP3's file description, and `voiceReindex` restores any entry a parallel save overwrote.

## T-105 — 2026-11-07 — Claude — test — 1.3.75 · bridge (Apps Script version 10)
- **Lesson voice pace** (Naven, 7 Nov: "a gap between every word, even at 1.7×"): the style note asked for "unhurried, measured… enunciate every word", and Gemini read word by word at about half normal speed. New note: natural conversational pace, words in smooth connected phrases, clear but not over-articulated; takeaways "a touch slower" with gentle emphasis. Lesson version `L2`, so every lesson clip is made again.
- **Faster making:** the bridge now holds its lock only to save the index (speech and timings run outside it), and the app sends three calls at a time.

## T-104 — 2026-11-07 — Claude — test — 1.3.74 · bridge (Apps Script version 9)
- **Fix: lesson clips that run on.** In the P4-198 pilot, 22 of 72 Gemini clips did not stop at the end of their text: some repeated it, some went on with invented speech (one ran 10 minutes). Whisper's transcript shows it. The bridge now compares Whisper's word count with the script's and makes a clip again (at most 3 tries, best kept) when it runs on by more than 20%; `redo` remakes clips already made. The app also stops every lesson clip just after the script's last word (cut point from the word timings), so a run-on is never heard, and the timeline counts only up to that point.

## T-103 — 2026-11-07 — Claude — test — 1.3.73
- Package **P4.20261107.9** (writer chat, reviewed): pictures and on-screen boxes for the G1 lessons; new figures `P4_G1_autopeep_flow.svg`, `P4_G2_hold_shape.svg`.
- Lessons with `"pic": "card"` / `"card:DECK|CODE"` now show the card's own figure, cut from its PDF deck page into `data/viva/img/P4/card_<DECK>_<CODE>.png` (MV02 MODE-03 scalars A/B, MV03 ASYN-03 panels 1–3). The checker checks those files exist.

## T-102 — 2026-11-07 — Claude — test — 1.3.72 · bridge v7 (Apps Script version 8)
- **Narrated lessons, read-along** (Naven, 7 Nov; spec `docs/Trace_Lesson_Spec_7Nov.md`): a viva question's opening lesson plays on the question page, each card's micro-lesson in a new **Lesson** tab (first, beside NEET | Viva), the closing lesson on its own page before the spine card. The full text shows while it plays; the word being spoken is lit (nothing read is dimmed); the text scrolls to keep it in view, stops when Naven scrolls by hand ("↓ Follow the voice" brings it back); tap a word or a paragraph to jump there. Player bar: pause, ±5/±10 s, seek slider, time, speed. Takeaways (`[[ ]]`) are bold and are their own clips with a slower, stressed style note. `{{ }}` boxes are shown, never spoken; `pic` shows a picture, or a button for the card's own figure.
- **Word timings:** the bridge runs each new lesson clip once through OpenAI Whisper (word timestamps) and saves `<k>.t.json` beside it; the app matches Whisper's words to the script and places any unmatched word between its neighbours. Clips without timings get approximate ones (words spread by length). Timings are in clip seconds, so they hold at any speed.
- **Autoplay / Tap to play** (Viva page and every lesson bar, per session): open → each card's lesson (the card turns itself over) → close → spine run on their own; the spine waits for Naven. Lock-screen play / pause / ±10 s.
- **Viva page:** a LESSONS line (questions, minutes, pieces made) and Make voice buttons, first question only or all. Nothing is made until Naven presses one.
- **Card voice:** American accent, clear and well paced (prompt version `p3`, so card clips are made again when Make voice is pressed).
- Package **P4.20261107.7** (G1 lessons for 6 questions, 49th question P4-002). Bridge v7: `voiceAlign`, `align` on `voice`; deployed as Apps Script version 8 ("trace bridge v7").

## T-101 — 2026-11-07 — Claude — test — 1.3.71
- **Voice player bar** (Naven, 7 Nov): while a Listen plays, a bar opens under the strip: −10, −5, pause/play, +5, +10, a seek slider that can be dragged anywhere, and the time ("0:42 / 3:10"). The timeline covers the whole Listen (all its points, not one clip), so seeking and skipping cross from one point to the next. Speed − / + stays and is remembered.

## T-100 — 2026-11-07 — Claude — test — 1.3.70
- **Fix:** the voice read the style note's pronunciation hints aloud at the end of each clip ("say PEEP as peep, ARDS as A R D S"). The style note now carries no text to be spoken; PEEP → "peep" and ARDS → "A R D S" moved into the pronunciation list. Prompt version `p2`, so every clip is made again.
- **Voice on the Explain side** (Naven, 7 Nov): a Listen strip at the top of the Explain pane reads the explanation shown, NEET (intro, part by part, punchline) or Viva (intro, part by part, picture caption); the NEET | Viva switch changes what it reads. The deck page's Make voice now includes these points (RESP01A: 182 points).
- **Fix:** only one Make voice runs at a time (a second press while one ran made the two queue for the bridge lock and one gave up).

## T-099 — 2026-11-07 — Claude — test — 1.3.69
- **Card voice in the app** (Naven's profile only). New `js/voice.js`: splits a card into points (question; each lettered part, list line or table row, with lines that wrap joined back; WHY; WATCH), turns each into speakable text with a pronunciation list (units, ≥/≤/±/→, minus vs ranges, PEEP, P/F, PBW, FiO2, ECMO…), and keys each clip by a hash of its text, voice and prompt version, so a corrected line is remade and nothing else.
- Voice **Iapetus** (Naven's choice, 7 Nov, from six male samples), Gemini `gemini-2.5-flash-tts`, `en-IN`, brisk "consultant revising with a resident" style.
- On the card: **▶ Listen** plays the side in order; one button per point on the answer side plays from that point; **− / +** speed 0.8–2.0× (kept per device, pitch preserved). Clips are kept on the device after the first play (offline).
- On the deck page: a VOICE box shows how many points have their voice, with **Make voice** (the bridge makes 6 points a call; stops at the monthly limit).
- Checked in demo: MV01 (116 points), TOX01 TOX-13 table, RESP01B ARDS-26 (letters at the line end); no page errors. Audio itself needs the bridge, so it is checked on Naven's device.

## T-098 — 2026-11-07 — Claude — bridge — v6 (in progress)
- **Card voice, bridge side** (Naven, 7 Nov: Gemini voice only, so every device plays the same audio). New `backend/Voice.gs` beside `Code.gs`; `Code.gs` gains ops `voice`, `voiceIndex`, `voiceUsage` and `VERSION = 6`; `backend/appsscript.json` now lists its scopes explicitly and adds `cloud-platform`.
- Speech comes from Google Cloud Text-to-Speech, Gemini model `gemini-2.5-flash-tts`, `en-IN`, MP3, under the owner's own sign-in (no API key). One file per point of a card in `Trace › voice › <DECK>` with an `index.json` (part key → file, text hash, seconds, voice); a changed text is remade, an unchanged one skipped.
- Hard monthly limit in the bridge (`VOICE_LIMIT_SEC`, default 10 h of audio), because Google cannot cap Text-to-Speech spending.
- Google side, set up in Naven's browser on his instruction: Cloud project `trace-voice` linked to his billing account with the Google Developer Program credit (₹3,809 a month); Cloud Text-to-Speech enabled; budget "trace-voice alerts" (₹3,500, emails at 50 / 90 / 100 %, counted before credits); OAuth consent in testing with Naven as the only test user; the Apps Script project moved to this Cloud project.
- Applied to the live Apps Script editor (the private key line untouched). The new Cloud project also needed Google Drive, Sheets, Calendar and Agent Platform (Vertex AI, required by the Gemini voices) APIs enabled. Naven authorised; `authorise` ran clean (Drive + Sheet) and `authoriseVoice` made the first clip (7 s, Kore, `Trace › voice › _samples › hello.mp3`).
- Deployed as Apps Script version 7 of the existing web-app deployment (same URL, description "trace bridge v6 (card voice)"); `doGet` answers `version: 6`. Next: voice samples to choose from, then the app side (Listen and ▶ per point, speed, offline audio) in test.

## T-097 — 2026-11-07 — Claude — live — 1.4.17
- Promoted test 1.3.68 to live on Naven's instruction (7 Nov: "Promote"). Same copy rules as T-082 (every file in `test/` except `index.html` and `manifest.webmanifest`); `CONFIG.onlyDecks` stays `null` on live.
- Live gains T-095 (viva layer P4: Viva page, Mosaic chip, question-ordered walk with bridges and spine card, NEET | Viva explain, 34 viva cards) and T-096 (Naven's profile only), and the 12 further card-text corrections (`data/cardfix.json`, 60 cards).
- Checked before release (demo, live path, every deck): version 1.4.17, 62 decks, 60 corrections, 224 viva steps, a walk through P4-198 to its spine card; HT's profile shows no viva; no page errors.

## T-096 — 2026-11-07 — Claude — test — 1.3.68
- Viva is shown on Naven's profile only (Naven, 7 Nov: "Viva mode only appears for me"). On HT's profile `viva.js` loads no package, so there is no Palace tile, Flow-tab box, Mosaic chip, viva cards or viva explanation. Checked in demo on both profiles.

## T-095 — 2026-11-07 — Claude — test — 1.3.67
- **Viva layer, package P4** (Naven, 7 Nov: a Viva option in the Mosaic that groups the P4 cards in study order, viva mode elsewhere, its own viva explanation). Package file `test/data/viva/P4.json` (version `P4.20261107.4`, written by the content chat to the spec in the CCM project, `claude/Trace_Viva_File_Spec_7Nov.md`) and 6 SVG diagrams in `test/data/viva/img/P4/`. New module `js/viva.js`.
- **34 viva cards** sit at the end of their decks after the Top-ups, with permanent codes `V4-001…` and numbers `4001…` (package × 1000 + card), so seen counts, hooks and ink never shift. VIVA chip, own chunk "Viva", blue corner on the tile. Not in `qbank.json` (that would move the TU positions).
- **Mosaic:** a VIVA chip row (one chip per package). On, it lights the package's 168 cards in place of the pools and walk chips; Flow lit walks them in question order (224 steps).
- **Viva walk:** each of the 48 questions opens with a question card (tier, generator, kind, id), then its cards with the package's bridge under each answer and any viva one-liners, then a **spine card**: 60 s timer, the 4–6 spine lines folded until asked or the time is up, Fluent / Patchy / Blank. A card already walked under an earlier question shows a "seen above" strip and is not counted or logged again. Deck maps and deck closes are skipped in a viva walk. Marks are kept per profile on the device (`kv vivaMarks`), not synced yet.
- **Viva page** `#/viva/P4`: the 48 questions by generator with tier and last mark; Walk all, walk one question, walk patchy + blank, Show in the Mosaic; warns if any step's deck is not on the device. Entry points: a small tile on the Palace, a box on the Flow tab, the Mosaic chip.
- **Explain:** the viva explanation (94 entries) shows in the Explain pane. A card with both NEET and viva explanations gets a **NEET | Viva** switch: Viva in a viva walk, NEET elsewhere.
- **Corrections:** the package's 15 exact edits (12 cards: ARDS-27, VNX-03 ×2, ARDS-40, WEAN-17, PLEU-21, PLEU-26, PADIS-18, PADIS-17 ×2, WEAN-05 ×2, MODE-13, RSC-25, WEAN-15) were checked and added to `test/data/cardfix.json` (now 60 cards, 43 decks).
- Loaded copy differs from the writer's file in one line: V4-021's last line ("RSC-03's endorsement … corrected by its correction box") was dropped, because RSC-03 is now corrected in its own text.
- `tools/viva/check_viva.py` checks a package before loading (spec §9): codes, decks, step cards, spine 4–6, last bridge null, caps, pictures, each `fixes.old` once. P4 v4: 0 errors.
- `sw.js` never caches `data/viva/*.json`; diagrams are cached as they load.
- Checked in demo mode (57 decks): Viva page, walk through P4-198 to its spine and marks, the NEET | Viva switch on RESP01A ARDS-03, the Mosaic (168 of 1,225 lit), the Palace tile, the 12 corrected cards rendered, phone width; no page errors.

## T-094 — 2026-11-07 — Claude — live — 1.4.16
- Promoted test 1.3.66 to live on Naven's instruction (7 Nov: "Make it live"). Same copy rules as T-082 (every file in `test/` except `index.html` and `manifest.webmanifest`); `CONFIG.onlyDecks` stays `null` on live, so live keeps every deck.
- Live gains T-093: `data/cardfix.json` (48 corrected cards in 36 decks shown as the card's own text, with a "Corrected 7 Nov 2026 · source" line), the MDR-12 QBank box removed, `sw.js` not caching cardfix.
- Checked before release (demo, live path): the layer loads (48 cards), HY2 CAR-01 shows the corrected table and source line, no page errors.

## T-093 — 2026-11-07 — Claude — test — 1.3.66
- **Checked text corrections now change the card itself** (Naven, 7 Nov: edit the answer rather than add boxes). New layer `test/data/cardfix.json` (version in the file): 48 cards in 36 decks, each entry replaces whole fields (`q`, `a`, `why`, `watch`) as Trace shows them. Source: the INI error register re-checked by four independent checkers against primary sources (CCM project `claude/Trace_Correction_Check_7Nov.md`, `claude/Trace_Correction_Boxes_patch_v2.json`); 22 of the 52 proposed boxes were rewritten and 4 dropped as not errors.
- Order on a card: Drive `cards.jsonl` → **cardfix** → the profile's in-app edits (`edits.json` / `edits-ht.json`). `store.js withFix()`; the editor's "original" is the corrected text. The Drive deck files are unchanged (the connector cannot rewrite their content cheaply); this layer is the source of truth for the corrected wording until they are rewritten.
- A small "Corrected 7 Nov 2026 · source" line sits under the answer of each corrected card.
- Removed the QBank-layer correction box on CCM06 MDR-12 (now folded into the card text). `qbank.json` version bumped.
- `sw.js` never caches `data/cardfix.json` (same as qbank/qmap).
- Test now also carries the 34 corrected decks (`CONFIG.onlyDecks`). Checked by rendering 20 of the corrected cards in demo mode (tables, bullets, source line).

## T-092 — 2026-11-06 — Claude — live — 1.4.15
- Promoted test 1.3.65 to live on Naven's instruction (6 Nov: "do that and promote"). Same copy rules as T-082. Live gains T-090 and T-091.

## T-091 — 2026-11-06 — Claude — test — 1.3.65
- **Primer and story always on the card** (Naven, 6 Nov: "make it stay there always… open during regular flow, collapsed that can be opened during revision"). Every card of a deck with a spine now shows "WHAT YOU NEED FIRST" and "THE STORY SO FAR · STEPS 1–n" (all steps before the card's own), the same on every walk, so marks on them always have a home. They are open while the card is at Learn depth and folded (tap to open) at Revise depth — the same rule and per-card override as the Explain pane. Replaces T-088's flow-dependent "first in flow" / "steps not yet covered" logic (`arcFor` removed).
- Marks on a folded box are kept as saved and hidden; they come back when it is opened (relayout on each box's `toggle`). Marks made inside a primer/story block are anchored to that block.
- Checked in a demo: open on a new card; folding hides the primer highlight, opening restores it in place; tapping the box header doesn't reveal the card; story ranges per card (ARDS-01 steps 1–3, ARDS-02 1–4). No console errors.

## T-090 — 2026-11-06 — Claude — test — 1.3.64
- **Pen tools on the primer and story boxes** (Naven, 6 Nov: "can't touch, can't highlight, can't ask Claude" there). The boxes now sit inside the question face, so pen, highlighter, Select text (Highlight, Copy, Ask ▸) and lasso all work on them. Tapping a box no longer reveals the card. Their text blocks carry fixed keys (`arc:primer`, `arc:s<step>`, `arc:before`, `arc:bridge`), appended after the card's own anchors, so they never renumber the card's existing marks. A mark on a story box that isn't shown in a later flow is kept as saved and hidden, not drawn over the question.
- **Fix: question-side marks looked lost after Reveal → Question.** The face was measured while the flip animation was still running, so marks were placed off the text. Ink layers are measured again after the animation (260 and 520 ms). The saved ink was never lost.
- Checked in a demo: highlight on the RESP01A primer and on a TOX01 question heading both survive Reveal → Question; Select-text bar (Highlight, Copy text, Ask ▸) opens on the primer; tapping the primer doesn't reveal. No console errors.

## T-089 — 2026-11-06 — Claude — live — 1.4.14
- Promoted test 1.3.63 (= 1.3.62 plus the version bump) to live on Naven's instruction (6 Nov: "Promote"). Same copy rules as T-082. Live gains T-088: the deck-story arc (step line, primer, story so far), RESP01A explanations with its two card corrections, and the audited, re-checked Toxicology explanations.

## T-088 — 2026-11-06 — Claude — test — 1.3.62
- **Explain v3: written from the real questions, with a story arc** (Naven, 5–6 Nov: every addition must change answering capacity; give each deck an arc so any card, even in any-hit flows, makes sense).
  - `tools/explain/qpack.py <DECK>` gathers every real question linked to each card (DocT QBank with cohort % right, DocT GTs, Marrow, NEET 2024/2025 recalls) into `tools/explain/qpack/<DECK>.md`. Writers work from these; "How it is asked" items carry their source tag; traps come from low-cohort distractors.
  - **Deck story:** `SPINE` (4–6 steps), `PRIMER`, and a `step` per card (`BRIEF_v3.md`, `check_learn.py`). The app shows "STEP n OF N · title" on the explanation; on the question face, the primer the first time a deck appears in a flow, and "BEFORE THIS · THE STORY SO FAR" with the takeaways of earlier steps not yet covered in this flow (each summarised once). Code in `explain.js` (`spineOf`, `stepHtml`, `arcHtml`) and `app.js` (`arcFor`).
- **RESP01A** (ARDS I, 13 cards): written v3 from 23 linked questions, independently fact-checked (11 fixes). Card corrections on ARDS-04 (HFNO in Berlin vs 2023) and ARDS-07 (TRALI is indirect).
- **Toxicology audited against the real questions** (all 7 decks, 257 linked questions): about 265 points added where a question needed them, about 355 cut that no question needs; every decode item rewritten from real stems with source tags; every question under 60% right now has its trap. The additions were then fact-checked by two independent agents (9 fixes: e.g. HBO in pregnancy, the osmolal-gap threshold, atenolol dialysability, the labetalol guideline year). Logs: `tools/explain/<deck>_audit.md`, `<deck>_audit_review.md`.
- Test carries RESP01A as well (`CONFIG.onlyDecks`).
- Checked in a demo: RESP01A walk (primer and story-so-far on the first card, step line on every card, corrections box on ARDS-04/07) and TOX04 walk; no console errors.

## T-087 — 2026-11-06 — Claude — live — 1.4.13
- Promoted test 1.3.61 (= 1.3.60 plus the version bump) to live on Naven's instruction (6 Nov: "Ok promote"). Same copy rules as T-082. Live gains T-086: the duplicated-rooms fix, rooms under table rows, ⌃ one space less, Move to card, Plan Undo kept on the device and always visible, quick-intent suggestions.

## T-086 — 2026-11-05 — Claude — test — 1.3.60
- **Fix: writing rooms showed several times over** (Naven's photo, 5 Nov). Mounting ink again on the same answer face (switching Learn/Revise does this) left the old rooms, chevrons and canvases in place, so the same ink appeared once per remount. `mountInk` now clears them first. The saved ink itself was never duplicated.
- **Rooms, more carefully:**
  - Every **table row** of an answer is now its own answer point with its own room (key `row<t>:<r>`). Before, answer tables had no rooms.
  - Boxes without a known name (e.g. the correction box) no longer share one room key.
  - **⌃ One space less** sits beside ⌄ while writing; it never cuts into ink already written.
- **Move to card** in the Select-text bar on Explain: the selected words land on the card as a typed note on a pale sticky, already selected so they drag at once. To add words, tap the note with the Text tool (T). Text notes now measure multi-line size correctly for lasso and moving.
- **Plan Undo** is always visible in the Plan's top bar (greyed when there is nothing to undo) and its history (last 40 changes) is kept on the device, so it survives closing the app.
- **More quick intents**: ⚙ › Claude chats › Quick intents has a "Suggestions · tap to add" row (Pathophysiology, Differential, Steps in order, Doses & why, Guideline now, Clinical case, What was asked, Quiz me 3, Simpler, Table, Check card) besides "+ Write your own".
- Checked in demo runs: rooms through ⌄ ×4 and Learn/Revise switches stay single; table rows have rooms; ⌃ shrinks back to the ink; Move to card; every Flow ⚙ setting (Explain open/tap, depth Auto/Learn/Revise, traps, page colours, pen tools top bar/floating) changes what it should; Plan repair ↑↓, remove + undo, Change today undo. No console errors.

## T-085 — 2026-11-05 — Claude — live — 1.4.12
- Promoted test 1.3.59 to live on Naven's instruction (5 Nov: "Yes, promote them"). Same copy rules as T-082 (root keeps `index.html` and `manifest.webmanifest`; `onlyDecks` is null on live). Live gains T-083 and T-084: Explain v2 for all 7 Toxicology decks and the card corrections.

## T-084 — 2026-11-05 — Claude — test — 1.3.59
- **Corrections to the Toxicology cards, shown on the card and in Explain** (Naven, 5 Nov: "wherever you find corrections, put it there… with a mention in the explanation").
  - 33 corrections on 30 cards (TOX02–TOX06), curated from the writers' and reviewers' flags. Only real errors or outdated guidance; notes like "source-specific" or "card is correct" were left out.
  - On the card's answer side they appear in the existing **CORRECTION · CHECKED** box (with the bank fixes): "Card: <what it says>" struck through, then the right version in bold.
  - In the Explain pane, a **CORRECTION TO YOUR CARD** section follows "What's going on" (Learn) and comes first in Revise.
  - The card text itself stays unchanged (AGENTS.md §3.6); the corrections sit in `explain.json` as `fix`. Source: `tools/explain/tox_corrections.py`, built by `build_explain_v2.py`.
- Checked in a demo (ONC-11): the box on the card and the Explain section both show; no console errors.

## T-083 — 2026-11-05 — Claude — test — 1.3.58
- **Explain v2 for every Toxicology deck** (Naven, 5 Nov: "rewrite all the toxicology decks… keep an agent for secondary checkup"). TOX02, TOX03A, TOX03B, TOX04, TOX05 and TOX06 (81 cards) now have Learn/Revise explanations in the TOX01 style: what's going on, part by part with the why, mimics, traps, how it is asked, punchline last. No hooks or mnemonics. Card text unchanged.
  - Each deck was written by one agent and then fact-checked by a second, independent agent with web sources. The reviewers fixed 80 problems in all; about 40 were factual. Examples: physostigmine contraindications and dantrolene in REC-12; ASV premedication (SNAKE-11); the pralidoxime evidence (PEST-11); trastuzumab vs 5-FU/bevacizumab cardiotoxicity (ONC-11); EXTRIP criteria for paracetamol (APAP-12).
  - Sources: `tools/explain/tox0*_learn.py`, with the reviews in `tox0*_review.md`. The briefs are `BRIEF.md` and `REVIEW_BRIEF.md`; the checker is `check_learn.py`. The build is `build_explain_v2.py`, which now builds every deck that has a `<deck>_learn.py`.
  - **40 card flags** (where the card text looks wrong or outdated) are in the CCM project doc `claude/TOX_Card_Flags_5Nov.md`. The cards are not edited; Naven decides.
  - The few bank Top-ups of TOX03B, TOX04 and TOX05 (5 cards) have no Explain yet.
- Test build now carries the 7 Toxicology decks (`CONFIG.onlyDecks`).
- Checked in a demo walk through every TOX02–TOX06 card: each shows its Explain with all parts and the punchline; no console errors.

## T-082 — 2026-11-05 — Claude — live — 1.4.11
- Promoted test 1.3.57 to live on Naven's instruction (5 Nov: "make the app live also").
  - Copied every file in `test/` to the root except `index.html` and `manifest.webmanifest` (live keeps the name and title "Trace"). New in the root: `js/explain.js`, `data/explain.json` (Explain v2, TOX01 only for now; other decks show the card alone).
  - `CONFIG.onlyDecks` is `null` on live, so live keeps every deck.
  - Live gains everything from T-069 to T-081: Explain v2 (Learn/Revise) for TOX01; flow v3 top bar, strip and two-button bottom bar; card | Explain split with per-side size slider, Fit and pinch; page colours; ink on Explain, Select text, move marks between sides, side-button eraser; Ask Claude with quick intents and chats; Study desk look-up line; the flexible Plan, Change today and Undo.
- Checked before release (demo, live path, decks TOX01 and ABG01, 1400×1000 and 412×915): Flow opens, Reveal and Next work, Explain shows only where it exists, no console errors.
- Not yet checked on the real Tab: S Pen side-button eraser, pinch, Select text.

## T-081 — 2026-11-05 — Claude — test — 1.3.57
- **Repair pile moves like a subject** (Naven, 5 Nov). Its sheet has ↑ Earlier / ↓ Later, so it can sit anywhere among the subjects; subjects' ↑↓ now step over it too. Stored as `st.repair.at` (row index); older plans read `pos` first/last as 0/end. The first/last switch is gone.
- **Undo for the Plan.** Every change keeps the plan as it was (this session, last 40). "↶ Undo last change" on the Plan screen (also after deleting the only stretch) and "↶ Undo" in Change today. Removing a subject or deleting a stretch says where Undo is. Change today's old "Undo today's changes" is now "Reset today".
- Checked in a demo run: repair moved between two subjects, subject up past it, remove + undo, Change today − then Undo.

## T-080 — 2026-11-05 — Claude — test — 1.3.56
- **Quick intents in the Ask menu** (Naven, 5 Nov). The menu now asks *what* before *where*:
  - Chips: Explain, Normal value, Mechanism, Basics first, Compare, Why wrong, Exam angle, Connect. Most-used first; the last one used is preselected. Tap again to clear.
  - A free box, "Or ask in your own words…". With a chip it is added under the chip's line; alone it replaces it.
  - The template's ask line is now `{ask}`. A custom template without `{ask}` gets its old "Explain this part properly…" line replaced, or `{ask}` appended.
  - ⚙ › Claude chats › Quick intents: edit each button's name and line, add, remove, reset (`P aiIntents`, use counts in `P aiIntentUse`).
- **Flexible Plan.**
  - Repair pile: walked first or last in the day; spread evenly, finish by a date, or a fixed number a day; the cap still applies to the spread modes (`st.repair.pos/spread/by/fixed`; older plans read as first + even).
  - Subjects: In order, Evenly, Fixed a day, Finish by (stored on the existing `mode/daily/to`).
  - **Change today** sheet (Plan › Change today…): per row ↑↓ for today's walk order (`st.order[day]`), − + by 5 (a today pin; pins may now go over the day's room), "Finish today (n)" to go deep on one subject, "+ Add for today only" (a subject with `once`, from = to = today; it drops out after today), and "Undo today's changes". The other days re-plan from what is left.
  - `todayCards`/`todayParts` follow the day's order. The grid shows the repair row first or last to match.
- Checked in a demo run at 1400×1000: plan sheets, Change today (order, ±, finish today, undo, add for today), the Ask menu message with an intent + own words, the intents editor. No console errors.

## T-079 — 2026-11-05 — Claude — test — 1.3.55
- **Study desk in Drive** (Naven, 5 Nov). The card library is reachable from a Claude chat through Google Drive.
  - New folder `Trace › Study desk` (id `1X2wz4GPfK_FvnqX536xKjGi1DenfrbKK`) holds `00 INDEX` (every deck with its system, card count, card-ID range, and how to find its cards) and the readable explained file for TOX01.
  - The other decks are read straight from their existing `Trace › decks › <DECK> › cards.jsonl`, so they are always current.
  - Generator: `tools/studydesk/studydesk.py` (it can also write a readable file for every deck).
- **The Ask template now ends with a look-up line:** card {code} in deck {deckid}, find it via the Study desk index, link related cards and cite their IDs. New placeholder {deckid}.

## T-078 — 2026-11-05 — Claude — test — 1.3.54
- **Bottom bar: two buttons.**
  - Left button: **‹ Back** (look at the previous card) on the question side; **‹ Question** (flip back to this card's question, nothing logged) on the answer side; **Further back** while looking back.
  - Right button: Reveal, Next, or Back to current. Q on a keyboard also flips back.
- **Top bar in one line.** Undo, Pause and Going out are icons only (names on long press), and Back moved to the bottom bar.
- **One progress strip.** The count (e.g. 4/30) now leads the strip of tiles; the top-bar count and dial are gone. The title reads "Chunk · cards 3–8".
- **Ask ▸ in the Explain header.** The per-trap "ask why" buttons are removed: they sat under the ink layer and could not be tapped while writing.
- **"→ Move to card" / "→ Move to Explain"** in the selection bar moves lassoed marks to the other side. Dragging them across the divider also works; checked in the demo.
- **Side-button eraser with the pen tools closed.** The proven side-button signature (pen moves with buttons 1, pressure 0, no press, held 70 ms) switches writing on quietly (no toolbar) and erases; 700 ms after the pen goes quiet it switches back. A normal pen touch ends it at once and never draws.

## T-077 — 2026-11-05 — Claude — test — 1.3.53
- **Ask Claude** (Naven, 5 Nov). Claude can't receive a message into an existing chat from a link, so Trace copies a ready question and opens the chosen chat; you paste and send.
  - **Where to start an ask:**
    - "Ask ▸" in the Select-text/lasso bar (the selection);
    - "Ask ▸" in the card header (whole card);
    - "ask why" on each Exam trap line.
  - **The menu:** your chats (the last used one marked), New chat (pre-filled; opens `claude.ai/new?q=…`, not yet confirmed on the Tab), Search Google, Manage chats…
  - **⚙ › Claude chats:** add and remove chats (name + `claude.ai/chat/…` link; ChatGPT and Gemini links also accepted), plus an editable message template with {deck} {code} {title} {question} {answer} {selected} {from}. Kept per profile.
  - Chats open in one named browser tab (`trace-claude`), so asks reuse it.
  - Every ask is logged on the device (`kv.askLog`, last 500).
- Selected text no longer starts with the part's letter ("aEmpirical …").
- Demo check: added a chat, asked about the whole card and about a selection; the link opened and the clipboard held the filled template. No errors.

## T-076 — 2026-11-05 — Claude — test — 1.3.52
Naven's Tab check of 1.3.51, with photos. An independent QA run (Playwright at 1848×1100, 1100×1700 and 412×915 touch) checked the fixes; its bugs are fixed and re-checked.
- **Each side owns its header.**
  - Card: section, code, tags, Edit, Again, Fit and size.
  - Explain: Explain, size, Learn/Revise.
  - Both headers sit outside the scrolling area, so no text shows above or behind the Explain header any more.
- **Zoom is applied to the content inside the scroller** (`.zw` on the card, `.xp` on Explain), not to the scroller itself. This fixes the card scroll jamming after several zooms (zoomed scroll containers in Chrome).
  - QA ran about 40 scroll checks per screen size across sliders, pinches, Fit, writing mode, Next and Back: all reached the bottom and came back.
- **Fit measures correctly.** It ignored the ink layer's old height; Fit from 200% fell to 55% even when the card fitted at 100%.
- **Writing rooms grow with the text** when a side is zoomed (×1.5 at 150%). A room also grows to hold ink written below its edge.
- **No false eraser.** The "mouse after pen" and context-menu side-button guesses are removed: a tap on the toolbar or a long press had armed or started the eraser. The proven signal (pen moves with buttons 1, pressure 0, no press, held 70 ms) is the only one left.
- **Top bar.**
  - The title is always readable and ⚙ always stays on screen, pinned or floating.
  - The pinned pen tools reserve their open width (510 px until first measured), so writing on/off or folding never moves other buttons. QA: 0 px horizontal shift.
  - When one row doesn't fit (Tab portrait, phone), row 1 = title, progress, time, ⚙ and row 2 = Back, Undo, Pause, Going out and the pen tools. On the phone the pen tools wrap instead of running off screen.
- **Subtle size slider.** No black capsule: a thin track, a small white thumb, a muted label; Fit is a light outline chip.

## T-075 — 2026-11-05 — Claude — test — 1.3.51
Naven, 5 Nov: "remove the swipes … go back to the old zoom … page colour … pin".
- **Swipes removed.** Only the Next button turns cards; the ⚙ Next-button and swipe options are gone.
- **Size back to re-flowing zoom.** Each side has one slider (50–200%) and a two-finger pinch, both changing the same size, so the text re-flows.
  - The card also has **Fit** (whole card in view, not below 55%); the slider and pinch turn Fit off.
  - The T-074 fixed-page layout and the A−/A+ buttons are removed.
  - Explain's own bar keeps its size while Explain is zoomed.
- **Page colour** in ⚙: White · Soft grey · Cream · Mint, for the card and Explain (per profile).
- **Pin button in the pen kit**: pinned in the top bar ↔ floating.
  - When pinned, the tools keep one fixed slot in the bar (≥500 px on wide screens), folded or open, so the other buttons never move.
- The colour button is one dot with one thin ring (it had two rings).
- Demo check: Cream page, Explain at 130%, pin → floating; no errors.

## T-074 — 2026-11-05 — Claude — test — 1.3.50
Agreed with Naven on 5 Nov ("Yes, proceed").
- **Highlights sit behind the words.** Ink canvases use a multiply blend, so the paper turns yellow and the letters stay black.
- **New Select-text tool** (I-beam) in the pen kit.
  - Drag from the first word to the last and exactly those words are taken, snapped to whole words, across lines and parts. A tap takes the whole part.
  - The same bar follows: Highlight · Copy text · ? Still unclear.
  - The lasso is now for moving ink. When drawn over words, it only takes lines whose middle lies inside the loop.
- **Pen tools docked in the top bar.** Folded, they are one pen button; tapping the grip folds them. In portrait they take a second row. ⚙ › Pen tools: In the top bar / Floating.
- **Each side has its own text size** (A−/A+ on the card and on Explain). The bar's A−/A+ and Fit/Width are gone.
  - **Zoom is PDF-like.** The text is laid out once at the page width for 100%; a pinch only magnifies or shrinks that page, so lines never re-wrap.
  - Zoomed out, the page sits centred on white; zoomed in, it scrolls both ways (safe centring).
  - The zoom readout is a button that resets to 100%. Size and zoom are kept per profile and per side.
- **Two-finger gestures** on the card area.
  - Swipe: both fingers move the same way, at least 90 px within 0.7 s, at a steady distance. It turns the card: forward reveals, then goes next; back looks at the previous card.
  - Pinch: the distance changes. It zooms the side under the fingers.
  - ⚙ › Next button Show/Hide · 2-finger swipe ↔ sideways / ↕ up-down. Both swipes off forces the button back.
  - Vertical swipes animate vertically.
- **The flow's label** (Plan, Any hit …) moved out of the top bar to a gold chip at the start of the strip, where it can't be cut off.
- **Pure white card and Explain.** Boxes are neutral grey; the NEET gold glow around the card is reduced to a thin grey edge (the NEET tag chip stays).
- Demo check (Tab landscape, touch via CDP): pinch to 280% and to 45%; a two-finger left swipe reveals; Select-text gives the bar; Highlight lands behind the text. No errors.

## T-073 — 2026-11-05 — Claude — test — 1.3.49
Naven's Tab check of 1.3.48.
- **Draggable divider** between the card and Explain: side by side in landscape, stacked in portrait. Limits 22–78%, remembered per profile and orientation; double-tap resets it.
- **Lasso over words selects the words** (when no ink is inside the loop), on either pane. Bar: Highlight (snapped highlights that keep their words) · Copy text (system clipboard) · ? Still unclear (Explain only).
- **Highlighter snap is automatic, with no On/Off.** It snaps only when the stroke starts on words; beside or after a line it draws freely. Before, the snap also caught empty space to the right of the text.
- **Marks dragged with the lasso from one pane onto the other now move there** (Explain ↔ card), converted to that pane's units. Text-tied highlights become free marks.
- **No more false orange eraser on the first touch after picking a tool.**
  - The side-button signature (pen moves with buttons 1, pressure 0, no press) must now hold for 70 ms.
  - It never counts within 250 ms of, or during, a real pen press anywhere on the page.
  - A real press cancels it.
- **Tap a tile in the strip** to look at that walked card (the same look-only Back); the current tile brings you back. The tile you're looking at is outlined.
- **Readout:** a progress number with a thin bar replaces the round dial; time, per card and versus average sit in one quiet box.
- Removed the "explain vXXXX" version tag under each explanation.
- Demo check: divider drag, tile jump (shows 2 cards back), lasso over Explain text shows the bar; no errors.

## T-072 — 2026-11-05 — Claude — test — 1.3.48
Naven's notes from the Tab, 5 Nov: more room for the card and Explain, a PDF-like fit, ink on Explain, and the broken timer.
- **Flow layout v3.** The left panel is gone:
  - **One slim bar:** ✕, deck and section, progress ring, time, per card and versus average, then Back, Undo, Pause, Going out, A−/A+ and ⚙.
  - **⚙ pop-up:** the Explain settings and the key hints.
  - **One strip:** this flow's tiles plus Today's thread on a single line; tap it to open the full tiles with the thread beads.
  - The card and Explain panes get the rest of the screen.
- **Fit like a zoomed-out PDF.** Each pane has **Fit · Width · %**:
  - Fit scales the pane with CSS zoom until the whole card is in view (minimum 55%). The text stays live, so ink, highlights and copying keep working.
  - A two-finger pinch sets a custom size; double-tap switches between Fit and Width.
  - Kept per profile. Defaults: card Fit (Width on phones), Explain Width.
- **Ink on the Explain pane.** It has its own ink layer, saved per depth (Learn and Revise lay out differently).
  - Highlights snap to the explanation's lines. Pen, eraser, lasso and the clipboard work as on the answer.
  - A lasso selection on Explain offers **? Still unclear**, which saves the words on the device (`kv.xpUnclear`) for the next rewrite.
- **The circled letters open the writing room** for their part, in place of the ⌄ chevron. A letter is filled while its room is open and ringed once it holds ink. Lines without a letter keep the chevron.
- **Going back animates in reverse** (Back and browse ←).
- **Timer and "where were you?" fix.**
  - Cause: a leave time left behind when Chrome dropped the tab made the flow clock negative (−20:−1:−33 on Naven's Tab). It also brought back "where were you?" on every switch.
  - Now:
    - the latest leave time is always the one used;
    - away time can never exceed how long the flow has run;
    - a mark older than 12 h is dropped, and so is a "just checking" gap older than 12 h;
    - the question appears only after 5 minutes or more away.
- Demo check (Tab landscape, Pixel 7): no errors; TOX-07 fits at 92% on the Tab.

## T-071 — 2026-11-05 — Claude — test — 1.3.47
- **Fact-check corrections to the TOX01 Explain v2 texts.** An independent reviewer read all 30 explanations against the cards. It found 1 error and about 15 misleading or minor points; all are fixed in `tools/explain/tox01_learn.py` and `tox01_topups_learn.py`:
  - TOX-11: EXTRIP prefers high-flux haemodialysis for phenobarbital, carbamazepine, theophylline and valproate; haemoperfusion is the classic textbook answer (was: "dialysis removes little").
  - TOX-01: thiamine deficiency acts over hours to days, not minutes.
  - TOX-03: sympathomimetic sweating comes from central sympathetic outflow.
  - TOX-05: 5-HT1A and especially 5-HT2A.
  - TOX-08: cyanide and H2S make no arterial saturation gap; the clue is a narrowed arterial–venous difference. The fire-victim stem now also names cyanide.
  - TOX-13: the parent alcohols are relatively non-toxic, not "harmless".
  - Top-ups:
    - QT: thioridazine wording.
    - SAT: methylene blue is an MAO inhibitor (serotonin syndrome).
    - ME: dimercaprol continues with EDTA; arsenic clears from blood in hours to days.
    - CA: airway reasoning (risk of can't-intubate, can't-oxygenate; blind nasal intubation avoided).
    - AS: the interneuron mechanism is marked as proposed; the trap now names class Ia/Ic (lidocaine is second-line after bicarbonate).
    - INH: lactate clearance.

## T-070 — 2026-11-05 — Claude — test — 1.3.46
- **Explain v2, TOX01 only** (Naven, 5 Nov: "do only one deck, in test also put that only deck"). Based on the analysis of HT's 34 annotated PDFs (CCM project doc `HT_PDF_Additions_Analysis_5Nov.md`) and Naven's handwritten notes.
  - **Learn** depth (shown on a card's first sight): subcategory line → What's going on → Part by part (each card letter restated, then the why) → table where a decision or comparison needs one → Close mimics → The traps ("X" is wrong. …) → How it is asked (stem → answer) → **Punchline last**. 240–510 words per main card; 14 rebuilt Top-ups get the same treatment.
  - **Revise** depth (from the second sight): How it is asked, traps, punchline, and a button for the full explanation. A Learn/Revise switch on the panel, and Auto/Learn/Revise in the Flow panel (under "Explain settings").
  - **No hooks or mnemonics, no deck map or deck close, no WHY gist line** (Naven: map cards confuse a first-time reader; the punchline must come after the explanation).
  - Data: `test/data/explain.json` v2, built by `tools/explain/build_explain_v2.py` from `tox01_learn.py` and `tox01_topups_learn.py`. RESP04's pilot explanations are no longer shipped.
- **Explain has its own scroll pane**: beside the answer in landscape, below it in portrait; the answer pane scrolls separately. Ink stays on the answer pane.
- **Flow: Back and Pause.** Back (‹, or ←) looks at cards already walked in this flow, without changing anything logged; looking-back time is not counted as card time. Pause (⏸, or P) stops the clock and covers the card; tap to resume.
- **Cards look like the PDFs**: white page, lighter tinted boxes.
- **Pick fix**: a picked NEET tile now shows the white pick ring outside its gold NEET ring (before, the gold ring hid the pick).
- **Test carries only TOX01**: `CONFIG.onlyDecks = ['TOX01']` in the test channel filters the library, downloads and screens; live is unaffected.
- Checked in the demo (Tab landscape, Pixel 7): shelf shows only TOX01; Learn, Revise switch, separate scroll, Back, Pause; no errors. A medical fact-check of the new texts was running at commit time; its corrections follow in the next entry.

## T-069 — 2026-11-05 — Claude — test — 1.3.45
- **Explain layer pilot** (Naven approved the pilot, 5 Nov) for **TOX01 and RESP04**. The design is in the CCM project doc `Explain_Layer_Design_5Nov.md`.
  - **Data:** `test/data/explain.json`, built by `tools/explain/build_explain.py`. It ships with the app, is stored in IndexedDB and works offline; the service worker does not cache it, like qbank.json. New module: `test/js/explain.js`.
  - **On the answer side:**
    - A **WHY** gist line, always visible.
    - An **Explain** panel. It holds a mechanism chain ending in the answer and one picture (fork, grid, number scale, trio, timeline). Then labelled blocks: Tempting but, Don't confuse, Rule, Numbers, Where it sits. Then an Exam trap block (respects the toggle), pattern chips that open one-page pattern sheets, a tap-to-open Deeper section, a "Your analogy" note saved on the device, and 👍/👎/too-long feedback saved on the device.
    - On screens 1280 px and wider the panel sits beside the answer; on narrower screens it sits below.
    - The old Top-up and Crossfire boxes are replaced on cards that have an explanation.
  - **Exam add-ons:** the useful Top-up lines, rebuilt as extra lettered question/answer parts. They appear from the second time a card is seen.
  - **Rebuilt Top-up cards:** these replace the dense Top-up layer for these decks (`S.xtopups`, which wins over qbank topups in store.js).
    - TOX01: 14 cards — three new concept cards (drug-induced long QT; CO vs methaemoglobin; toxic alcohol: block or dialyse), four spot cards, and the 8 old Top-ups rewritten as lettered parts.
    - RESP04: 1 spot card (Nocardia).
  - **For Any-hit flows:**
    - A **deck map** page opens each deck: its ideas, the walked cards numbered, and skipped cards given as one line each.
    - A **Before this** bridge line appears when the previous card was skipped.
    - A **bridge card** (RSC-24 inside RSC-25) shows a short question with a Show-answer button. It is not counted.
    - A **deck close** page follows the deck's last card: a wrap-up and one recall question.
  - **Flow panel toggles:** Explain "Open on new cards / Only when tapped", and Exam traps "Show / Hide". Each profile keeps its own setting.
  - **Fact check:** an independent fact-check agent reviewed all content; 4 contradictions and about 15 misleading or minor points were fixed before release (labetalol in cocaine, NIV failure mortality in LUNG SAFE, the QRS scale labels, the QT pattern, phenytoin, charcoal timing for paracetamol, MetHb SpO₂ wording, Nocardia duration, radiation dose, thiamine regimen, gist lengths).
  - **Tested in the demo** at 1480×924 and on a phone: TOX01 all-cards flow, and RESP04 Any-hit (map → 4 hits with bridges → Top-up spot card → deck close → done). No errors.

## T-068 — 2026-11-04 — Claude — live — 1.4.10
- Promoted test 1.3.44 to live on Naven's approval (4 Nov 16:30: "update that also into the live up first"). Live gains:
  - the whole ink feature (T-057 to T-066): floating pen strip, pen and highlighter, eraser with the S Pen side button, lasso with resize and rotate, auto shapes, text, rooms under lines, clipboard history, multi-window;
  - the folded Top-up and Crossfire boxes (T-067).
- Checked on a copy of the live root with demo data: Flow opens, the boxes are folded, and the ink regression script passes.

## T-067 — 2026-11-04 — Claude — test — 1.3.44
- **Top-up lines and Crossfire are folded by default.**
  - **Why:** HT found the toxicology cards too dense, gave up on them and went back to her PDFs (4 Nov). The diagnosis is the Top-up layer itself, not toxicology:
    - 658 cards carry 1–5 lines of about 280 characters each, often 2–3× the card's own answer. On TOX-07 the card is about 400 characters and its Top-up box about 1,200.
    - Each line is a compressed QBank explanation with no question shown, with citations, numbers and lists of distractors.
  - **Change:** both boxes are now `<details>` elements shown as "TOP-UP LINES · n · tap to open". Opening one re-anchors any ink on the card.
  - **Next, waiting on Naven:** rebuild the lines as short question-and-answer parts, starting with TOX.

## T-066 — 2026-11-04 — Claude — test — 1.3.43
- Resize and rotate a selection (Naven, 4 Nov 16:16).
  - **Handles:** the selection box has four corner handles and a round rotate handle on a stalk above it (below the box when there is no room above).
  - **Resize:** dragging a corner scales the selection evenly about the opposite corner; strokes, highlights and text grow with it.
  - **Rotate:** turns about the centre of the box and snaps at every 15°. Before turning, rectangles, rounded rectangles, ellipses and triangles become point outlines, and highlights snapped to words become free highlight bands. Text turns with a stored angle.
  - Both are computed from the original marks on every move, so nothing drifts, and both can be undone.
  - **Checked:** in the demo, doubled a squiggle and turned another by 90°.
- A Pages deploy had failed with a GitHub server error (502) on the 1.3.41 and 1.3.42 pushes; Naven saw the test build stuck on 1.3.40. One run was re-run; this push deploys everything.

## T-065 — 2026-11-04 — Claude — test — 1.3.42
- Clipboard history (Naven, 4 Nov 16:11).
  - **What it keeps:** the last 12 copies or cuts, newest first, in `trace.ink.clips`. The old single clip is carried over.
  - **The panel:** the clipboard button on the strip shows how many items there are and opens a panel. Each item has a picture of its ink, a number, how many marks it holds and how long ago it was copied, plus ✕ to remove it. There is also a Clear clipboard button.
  - **Pasting:** pick an item (it is outlined and tagged "tap the card"), then tap where it should go, on this card or any other. Items stay in the clipboard so they can be pasted again; the panel closes after each paste.
  - **Checked:** in the demo, three copies, paste of a chosen older item.

## T-064 — 2026-11-04 — Claude — test — 1.3.41
- S Pen side-button erase confirmed working on Naven's Tab (4 Nov 16:07: it erases and turns orange). He noticed a small lag, so this release makes it faster:
  - It also listens on `pointerrawupdate`, which arrives sooner than `pointermove`.
  - Erasing starts on the first `pointerover` that already has buttons 1.
  - The path between samples is filled in, so fast rubs don't skip ink.
  - Erased ink is redrawn at once instead of on the next frame.
  - An orange eraser ring follows the pen.
- The "armed" flag is cleared when a side-button erase ends, so the next normal stroke writes.
- A **Clear log** button was added to the pen test.

## T-063 — 2026-11-04 — Claude — test — 1.3.40
- S Pen side button, third pen-test log (4 Nov 16:03; 1.3.39 neither erased nor turned orange).
  - **What the log showed:** with the button held, touching the glass sends **no pointerdown**. The pen arrives under a new pointer id as moves with buttons 1 and pressure 0. A normal stroke has a pointerdown and pressure above 0.
  - **New rule:** while writing, pen moves with buttons 1, pressure 0 and no pointerdown erase along their path. The eraser icon turns orange, and erasing ends when the buttons go back to 0 or the pen leaves. The earlier rules stay as fallbacks.
  - **Checked:** in a simulated run of that exact sequence, the earlier stroke was erased and the icon turned orange.

## T-062 — 2026-11-04 — Claude — test — 1.3.39
- S Pen side button, second pen-test log from Naven (4 Nov 15:56).
  - **What the log showed:** no button bits and no context menu. The pen keeps reporting as a pen (buttons 1 while touching), and a separate `pointerover · mouse` pointer appears when the side button is pressed.
  - **New rule:** while writing, and with a pen used recently, that mouse pointer appearing arms the eraser. The next pen stroke erases; a stroke already in progress switches to the eraser. It disarms when the stroke ends or the mouse pointer leaves. The eraser button on the strip turns orange while armed.
  - **Pen-test log:** now shows pointer ids and compatibility mouse events (`mousedown` / `mouseup` / `auxclick`).
  - **Checked:** with simulated events, a pen stroke followed by a mouse-over and another pen stroke erased the first.

## T-061 — 2026-11-04 — Claude — test — 1.3.38
- S Pen side button, from Naven's pen-test screenshot (4 Nov 15:44). On the Galaxy Tab, Chrome never reports the side button as a pen button. While the button is held, the pen turns into a `mouse` pointer (button -1, buttons 0) and a `contextmenu` fires. That menu also caused text selection and Google's "Tap to search" bar.
  - Now, while writing, a `mouse` pointer within 20 s of real pen use, or a context menu on the card, starts erasing. Erasing follows the pointer until the pen comes back as a pen, leaves, or goes quiet for 450 ms. A real mouse on the Mac (no pen seen) still draws.
  - While writing, text selection and the long-press menu are blocked on the card.
  - The pen-test log now records every event, collapses repeats with a count, adds timings and keeps 18 lines.
  - Checked with a simulated Samsung event sequence: a pen stroke, then mouse-over, context menu and mouse moves erased it.

## T-060 — 2026-11-04 — Claude — test — 1.3.37
- Ink round 3 (Naven, 4 Nov 15:16):
  - **S Pen button.** Any pen button beyond plain contact now counts as erase. The eraser settings (tap the eraser twice) have a **Pen test** pad and a log of the last 8 pen events (type, button, buttons). This shows whether the Tab passes the side button to the browser at all.
  - **Auto shape.** Rewritten as a fit of every candidate shape: ellipse, rectangle, rounded rectangle at three radii, capsule, triangle and other four-sided shapes. The box is refined inward for shaky outlines. Upright four-sided outlines become rectangles; open strokes become lines or V shapes, and scribbles stay handwriting. It also works with the highlighter: a free highlight held still becomes a highlighter-style shape.
  - **Lasso.** Maximum sensitivity: an object is selected if any part of it lies inside the loop or the loop line passes within about 7 px of it. A single tap selects one mark.
  - **Selection bar.** Delete, Cut, Copy and Done; 8 colours applied straight to the selection; thinner and thicker. This replaces "Apply pen style", which did nothing.
  - **Clipboard inside the app.** Copy and Cut store the ink (kept in screen pixels), so it works on this card, the next card, any card or another split-screen window. A Paste button with a count appears on the strip; tap it, then tap where the ink should go, and it lands selected.
  - **Text.** The editor opens inside the card where the pen tapped. Its mini bar above has A−/A+, Bold, 5 colours, ✓, and Delete when editing. Tapping existing text with the Text tool edits it. Escape cancels; tapping away keeps the text.
  - **Rooms.** They no longer grow by themselves. A ⌄ at the end of the room adds one full space. When the pen moves to another area or writing ends, the room trims to the space used, in half spaces (2 spaces with half of the second used → 1.5).
  - **Writing limits.** Short, faint dotted marks at the ends of the top and bottom edges of every writing area (no box). The card gets 180 px of extra writing space at the bottom while writing.
  - **Multi-window.** Overlay ink is now saved relative to the block it was written on and stretches with it, so it is no longer hidden in a narrower window or at another text size. Snap highlights store their character range and follow their words when lines re-wrap. Ink saved in the old format still shows only on the same screen.
  - **Toolbar size and position.** The strip sizes itself to the window (30–44 px buttons) and keeps its position as a share of the window. Tapping the grip folds it into one movable round button showing the current tool; tapping that opens the strip again. The floating pen button (not writing) can be dragged too.

## T-059 — 2026-11-04 — Claude — test — 1.3.36
- Ink fixes from Naven's Tab trial (4 Nov 14:20):
  - **Floating toolbar.** A vertical rail at the screen edge; it no longer pushes or covers the card. It can be dragged by its dotted grip, and a double-tap on the grip resets it. Settings and the selection bar open beside the rail.
  - **Tap behaviour.** Tapping a tool only chooses it. Tapping the chosen tool again, or the colour dot, opens its settings, and they close as soon as the pen touches the card.
  - **Pen button.** Removed from the card tags. A round floating pen button at the screen edge starts writing.
  - **Question side writable.** The question face is now a `div role=button` instead of a `<button>`. A tap reveals only when not writing. The overlay is no longer capped at 920 px.
  - **Highlights.** Snap-to-text and free highlights can be erased, selected by lasso or by a single tap with the lasso, moved and deleted. The fix is ink hit-testing by distance to segments, with snap highlights tested as a band.
  - **S Pen side button.** It now erases when held during hover, at touch or mid-stroke. The context menu is blocked while writing. The eraser settings show the last pen signal (`buttons` / `button`) for diagnosis.
  - **Auto shape.** The hold timer restarts only on movement over 5 px, so pressure jitter no longer resets it; it fires after 550 ms with a short vibration. The recogniser was rewritten: corners found on a closed ring, near-straight vertices dropped, and an ellipse-fit score. It recognises circles, ellipses, rectangles, squares, triangles, other four-sided shapes, lines and V shapes; scribbles stay handwriting. A unit check on synthetic shapes with jitter passed.
  - **Lag.** Redraws are batched once per frame, finished ink is cached in a layer while a stroke is live, and Chrome's predicted pen points are drawn ahead of the stroke.
  - **Icons.** All tool icons were redrawn; the pen and highlighter show the colour of their tip.

## T-058 — 2026-11-04 — Claude — test — 1.3.35
- Fix (Naven's Tab, 4 Nov 14:07): on the Tab every card showed a black body — the ink canvas was created with Chrome's low-latency `desynchronized` mode, which Android draws as an opaque black layer. Ink canvases now use the normal 2D context (transparent).

## T-057 — 2026-11-04 — Claude — test — 1.3.34
- **Ink on cards, stage 1** (Naven, 4 Nov: Samsung Notes look and tools): a pen button on every Flow card turns on writing. A dark Samsung-Notes-style toolbar opens above the card: Pen (Fountain pen, Pen, Pencil, Calligraphy, Brush; size as a number 0.5–20; 14 preset colours + 84 swatches + any colour), Highlighter (size 4–40, opacity %, **snap to text line** on/off), Eraser (stroke or partial, size, highlighter-only, clear), Lasso (select → move by dragging, apply pen style, copy, delete), Undo/Redo, Shapes (line, arrow, rectangle, ellipse, triangle; **auto shape**: draw, then hold), Text (size, bold, colour). Pen and mouse write; fingers scroll; the S Pen side button / eraser end erases while held; pressure changes width.
- **Write anywhere** on the question or answer side (overlay). It is tied to this screen's layout and text size (anchored to the block it was written on, so it moves when rooms open); on another screen size it is hidden with a note.
- **Rooms:** a small collapse button beside every answer line (a, b, c…, Top-up lines, Crossfire, Why, Watch) opens a lined room under that line; rooms scale to every screen, grow as you write, and in reading view show a faded peek (tap to open). The button turns into a pen mark when the line has a note.
- Stored per card on this device (`ink|deck|code`); sync across devices and images (needs a bridge update) come later.
- Tests: demo flow on a Mac-width screen — overlay stroke, snap highlight on a text line, auto-shape circle, room with ink, reading-view peek; saved to the device; no page errors.

## T-056 — 2026-11-04 — Claude — live — 1.4.9
- Promoted test 1.3.33 on Naven's approval (4 Nov, 03:49 IST: "I approve"): edit/remove Flow entries, plan subjects starting on any day (T-055).

## T-055 — 2026-11-04 — Claude — test — 1.3.33
- **Edit a Flow entry** (Naven: one card got walked by mistake, HEMO01A HDM-01 on 3 Nov 15:45 from the Mac): a pencil on each Trace Flow entry in the Loft's "Day in the chronicle" and Chronicles opens the entry's cards; remove one card or the whole entry. Removal is an undo (as Flow's Undo), synced to TraceEvents on live. The Sheet's Log row written by Trace for it stays (Log is append-only for the app); Naven can delete that row by hand if the War Map should forget it (note `Trace app · Tmw0j8nni0ogjq`).
- **The Plan:** a subject can start on any day of the stretch ("Starts on" in Add subject, Pick from the Mosaic, and the subject sheet); it works for "in order" and "a little every day" subjects; the row shows "from Fri 6 Nov".
- "Walk today's … in Flow" only shows when today has planned cards.

## T-054 — 2026-11-04 — Claude — live — 1.4.8
- Promoted test 1.3.32 on Naven's instruction (4 Nov, 03:22 IST: "bring the app live, which was in test"): The Plan (T-053) with Drive sync of `plan.json` / `plan-ht.json`, Mosaic Pick + walk chips, Flow thread, re-laid Loft. Also created Drive folder Trace › ht-notes (`1EghHqeR3Sn1CQZBOnZ2XowvRlM1gArCD`) for HT's Samsung Notes PDFs (Naven shares it with HT; she shares folder by folder, no renaming).

## T-053 — 2026-11-04 — Claude — test — 1.3.32
- **The Plan** (Naven + HT's idea, designed with Naven 4 Nov): Loft › "The Plan" opens a full-screen planner (`#/plan`, `js/plan.js`). A stretch = start date + days + pace (+ a catch-up ceiling). Rows are subjects, columns are days, every cell is a **number** (no colour coding; Naven is colour-blind). Repair pile is an automatic first row (pile ÷ days left, up to a daily cap). Subjects fill the days in order, or "a little every day" (n a day, or spread to a last day). Tap a day header → Normal / GT (20) / Half (30) / Off; tap a number → fix it (• mark); tap a subject → rename, order, mode, remove. "Doesn't fit" column + verdict with the three ways out (pace, days, narrow a subject). Re-planned from what was walked: past days show walked, today walked/planned, later days re-spread; extra cards never lower tomorrow; a short day raises normal days up to the ceiling.
- **Adding subjects:** quick add (system + pool + walk count, live count) or **Pick in the Mosaic**.
- **Mosaic:** walk chips are now *Not walked · ×1 · ×2 · ×3+* (combine with the pool chips); **Pick** toggle — tap a first then a last tile (range of lit cards), tap a deck name or chunk name for all of it; picked tiles get a white frame, the first tap a gold dashed frame; tray: Add to plan / Add to flow / Clear.
- **Flow:** "Today's thread" above the card: one bead per card walked today against today's planned number (or 65): light = new, mid = ×2, dark = ×3+, ring = repair, gold edge = past the target, notch = where you should be by now; "day sealed" in gold at the target; parts of the plan underneath. Flow desk: "Today from the plan" with Start (repairs first, then subjects in plan order).
- **Loft re-laid:** plan card full width at the top; chase, cards per day and time in the main column; today's target, a compact calendar, day in the chronicle, coverage and tiles in a side column (stacked on the phone).
- Plan storage: per profile on the device; the live app also syncs it to Drive (`Trace/plan.json`, `plan-ht.json`, newer copy wins); the test build only reads.
- ✦ stars recounted from the current NEET set on load.

## T-052 — 2026-11-04 — Claude — recorder — v2.7 (given to Naven)
- HT review batch (4 Nov, 00:42–00:47 IST, recorder 2.6): SIADH & DI (14 wrong), Adrenal Insufficiency & Crisis (12), Metabolic Encephalopathy (6), Substance-Related Disorders Part 1 (6), Part 2 (12), Part 3 (10), Drug-Related Disorders (15) — all sent automatically, lists match DocT's incorrect counts, no skipped questions in these modules, anchors correct (Q1). 65 wrong questions; 55 mapped to cards, 10 have no card yet.
- Substance Part 2 was sent at 00:44:57; Naven re-opened it, and since nothing new was captured, leaving sent nothing and recording stayed on "HT review" (looked like a failure). **v2.7:** leaving a review that was already sent flashes "nothing new · already sent" and switches recording Off.
- **v2.8** (Naven: same module, two people): a review is only "already sent" for the same person; a review by the other person (HT, then Naven, or back) starts its own session saved under that person, never merged into the first person's.

## T-051 — 2026-11-04 — Claude — live — 1.4.7
- Promoted test 1.3.31 on Naven's explicit approval (4 Nov, 00:33 IST): skipped DocT questions become repairs "Skipped" (T-049/T-050), combined Wrong+Skipped lists; the peak-week preview (T-048) is copied too but only shows on the test app.

## T-050 — 2026-11-04 — Claude — test + recorder — 1.3.31 / recorder v2.5
- Naven's Skipped pass on HT's Glucose review (00:24 IST) arrived as `…_review_3of25.json` (recorder 2.4) without a Skipped list: the questions seen carry both Wrong and Skipped flags, so both filters were ticked together and v2.4 only reads a list when one filter is ticked.
- **Recorder v2.5:** Wrong + Skipped ticked together is read too (Skipped = the grid minus the Wrong list already read; if Wrong isn't known yet, the union is kept as "Wrong+Skipped"); a note flashes the filters the recorder sees ticked; a warning shows if the question grid can't be found.
- **Recorder v2.6:** keeps the first anchor (question ID ↔ paper number) instead of re-setting it on every list read: after a filter change DocT can leave the old question on screen while the grid already shows the new list, which would have tied the wrong number to that ID.
- **Trace 1.3.31:** a combined list flag containing Skipped counts as "Skipped" (unless the question is also wrong).

## T-049 — 2026-11-03 — Claude — test + recorder — 1.3.30 / recorder v2.3
- First real HT review arrived (3 Nov, 23:40 IST): `doct_HT_Glucose_Related_Disorders_…` (attempt + review), Wrong list Q2, 6, 9, 11, 12 = DocT's 5 incorrect; all mapped → 10 repair cards in HT's profile (ENDO02A GLY-05/08/22; ENDO02B DKA-01/04/06/07/13/17/19), due 4 Nov.
- **Skipped questions become repairs** (Naven): recorder v2.3 reads the Skipped list when only Skipped is ticked; Trace counts a Skipped question (not also wrong) as a repair "Skipped", ordered after Wrong and sure and Guessed wrong, before Guessed right.
- **Cohort % check:** the DocT review page holds only the question on screen, so cohort % comes only from questions opened. Recorder v2.3 adds menu › "Save page data for Claude (cohort check)", which saves the JSON replies DocT's own page loaded (read-only, local Downloads only) to see whether every question's cohort % arrives in one reply. Naven decided not to step through every question if it doesn't.
- **Cohort check result (4 Nov, 00:00 IST):** every reply DocT's page loads (review questions included) is encrypted (`{iv, ct}`), so per-question cohort % can't be read from it. Dropped as Naven decided: cohort % only for questions opened on screen. Recorder **v2.4** = v2.3 without the page-data probe (given to Naven).

## T-048 — 2026-11-03 — Claude — test — 1.3.29
- **Peak-week preview in the Loft** (Naven, 3 Nov: "take my peak performance … before INI … assume timings … test version"): a test-only switch at the top of the Loft ("Show it" / "Back to my data") lays Naven's War Map Log rows for **17–23 Oct** (the week before INI-SS: 382 cards, 36 h 19 m; best day 21 Oct, 89 cards) onto the last 7 days. Session start times and minutes are real; cards are spread evenly inside each session. Break reasons are **assumed** from the gaps (9:30 to first session = breakfast; 12:30–15:30 = lunch; 16–18 h = evening tea; 19–21:30 = dinner; short gaps tea/restroom; others rest; a meal or tea counts up to twice its allowance, rest up to 30 min, the remainder stays Unexplained). Drives the Phase 1 chase, cards per day, time, live pace (Loft only); Calendar and Coverage stay real; nothing is saved. Data: `js/peakdata.js` (from the Log tab), logic `js/peek.js`; off on live by design.
- Tests: demo with the peak decks in the library → chase 52.3/day (finish 15 Nov in the demo pool), cards per day and study strips filled, breakdown shows study, meals, rest and unexplained; no page errors.

## T-047 — 2026-11-03 — Claude — live — 1.4.6
- Promoted test 1.3.28 on Naven's explicit approval (3 Nov, 19:50 IST: "i approve to put all these into live"): save/discard on leaving a flow (T-044), test-reminder button (T-041), Loft redesign and Going out / breaks with calendar reminders (T-045), Going out on the palace (T-046). ✦ stars recount from the current NEET set on load.

## T-046 — 2026-11-03 — Claude — test — 1.3.28
- **Going out on the palace** (Naven, 3 Nov): button in the palace top bar. On phones the break banner sits above the bottom bar (it covered the brand at the top); in Flow on phones the live pace line is padded and Going out is a small right-aligned button.
- Tests: demo palace on Mac width and Pixel 7 → Going out → Tea → banner; phone Flow with a break; no page errors.

## T-045 — 2026-11-03 — Claude — test — 1.3.27
- **Loft redesigned** (Naven, 3 Nov): right column is now Coverage (with colour legend) · **Phase 1 chase** (every card walked once by 30 Nov; pools All cards / Any hit / NEET + GT / NEET; current vs required rate, finish-date verdict, live pace, worm chart, weekly bars, today's ring, what-if slider) · **Cards per day** (stacked new / ×2 / ×3+ / repairs + War Map flow; filters; 7/14/30; goal 65) · **Time** (today's 3 numbers, 7-day study strips 9:30–21:30, "Where did my 12 hours go?" Day/Week, the day as a list, study hours per day with 8 h goal, best hours heat row) · small tiles Quiet alcove · Chronicles · Again pile · GT trend. Old hours/cards charts and the big alcove removed. New pure-calculation module `js/loftx.js`.
- **Going out / breaks** (`js/breaks.js`): sheet with breakfast, lunch, dinner 30 · evening tea (4–6 pm) 30 · tea 15 · restroom (counted) · rest (nudge at 20) · duty · phone. Banner stays until **I'm back** (opening Trace doesn't end it). Timed breaks add a calendar reminder at the end (profile's own calendar; removed if back early). After ≥5 min away inside the window: "Away n min, what was it?" with "Still away, just checking". The card clock pauses while away or on a break. Live pace line in the Flow header/aside. Breaks are stored per profile on the device (45 days).
- ✦ stars recounted from the current NEET set on load (`recountStars`).
- Tests: demo Loft on Mac width and Pixel 7, demo tea break → banner → I'm back, Flow live line; no page errors.
- Deferred to next update: time left after scheduled breaks; evening "start tomorrow at 7:30 / 7:00" plan.

## T-044 — 2026-11-03 — Claude — test — 1.3.26
- **Leaving a flow always asks** (Naven, 3 Nov): closing (✕ or Esc) after walking at least one card opens "Save this flow?" with **SAVE**, **Discard n cards** and **Keep going**. The end-of-flow screen's button is now **SAVE**, with "Discard this flow" under it. Discard undoes every view of that flow (unsynced views are deleted; synced ones get an undo event, as Undo already does), clears Continue, and writes no Log rows. Look mode and a flow with no card walked close without asking.
- Tests: demo flow of 2 cards → close → Save keeps 2 walked; Discard returns to 0; no page errors.

## T-043 — 2026-11-03 — Claude — bridge — v5.1 (given to Naven)
- HT's test reminder also rang on Naven's phone: the calendar "Trace · HT" is owned by Naven's account, and an event's own pop-up reminder applies to the owner. Fix given to Naven as a one-line edit: events for HT get no reminder of their own (`if (o.who !== 'HT') ev.addPopupReminder(0);`), so HT's ring comes from her calendar default ("0 minutes", set 3 Nov) and Naven's from his (set to none / hidden). Repo `backend/Code.gs` updated to match.

## T-042 — 2026-11-03 — Claude — bridge — v5
- Naven pasted the v5 patch into "Trace Backend", ran `authoriseCalendar` (Calendar access granted; calendars "Trace" and "Trace · HT" created) and deployed it as a new version of the existing deployment (same link). Verified end to end at 18:56 IST: test 1.3.25 › This device › "Send a test reminder" added an event to "Trace" and his phone showed the Calendar notification two minutes later.

## T-041 — 2026-11-03 — Claude — bridge + test — v5 (prepared) / 1.3.25
- **Bridge v5 (prepared, not yet deployed):** new op `calendar` (`action: add | remove`, `who: Trace | HT`, `at`, `title`, `note`, `id`). It only adds or removes short events (5 min, one pop-up at the event time) in two calendars of its own, **"Trace"** (Naven) and **"Trace · HT"** (HT; Naven shares this one with her), creating them on first use. It never reads or touches any other calendar. `authoriseCalendar()` grants Calendar access and creates both calendars. Repo `backend/Code.gs` updated (placeholder key unchanged).
- **Test 1.3.25:** This device › Reminders › "Send a test reminder (in 2 minutes)" to check the calendar route end to end (the current profile's calendar). Says plainly when the bridge has not been updated yet.
- Agreed with Naven (3 Nov): breaks, "Going out", the evening start-time plan and break reminders will use this route; HT's reminders reach her phone through the shared "Trace · HT" calendar with her own notification setting.

## T-040 — 2026-11-03 — Claude — live — 1.4.5
- Promoted test 1.3.24 on Naven's explicit approval (3 Nov, 15:53 IST): deck downloads work with the library that lacks `cards_id` (T-039), tolerant setup-link reading (T-037) and the on-screen setup link with its check (T-038).

## T-039 — 2026-11-03 — Claude — test — 1.3.24
- **Fix: new devices downloaded no decks** ("5 decks" = only the Top-up decks; Naven's Tab, 3 Nov). The newest `Trace › library.json` (file `1v7sYavDrSS5a2tWvA-9fLR-e0HyUteNx`, written 1 Nov 21:15 UTC, 157 decks) has `folder_id` and `deck_json_id` but **no `cards_id`** for any deck, and `downloadDecks` skipped decks without `cards_id`. Devices that had downloaded from the older library kept working. Now a deck without `cards_id` is found by `findFile(folder_id, 'cards.jsonl')` first (batches of 20) and the found ID is kept in the saved library.
- Deck downloads run in batches of 6 with a 150 s wait; a failed or timed-out batch is reported and the rest continue (before: 25 per batch, and one failure stopped the sync).
- Who wrote the 1 Nov library without `cards_id` is not recorded; whoever writes `library.json` should keep `cards_id` (AGENTS §4 lists it as the deck file).

## T-038 — 2026-11-03 — Claude — test — 1.3.23
- This device › Setup link also shows the link in a box on screen with its length and a check that the saved connection has an address and a key (✓/✗, values not shown separately), so a failed clipboard copy can be seen and the link selected by hand. Naven's paste showed only the link's fixed start.

## T-037 — 2026-11-03 — Claude — test — 1.3.22
- Setup link reading is tolerant: line breaks or spaces inside the link (a message app splitting a long link) are ignored; a cut-off or altered link now says so ("looks cut off / incomplete, copy it again in one piece") instead of a raw `atob` error (seen on Naven's Tab, 3 Nov).

## T-036 — 2026-11-03 — Claude — live — 1.4.4
- Promoted test 1.3.21 on Naven's explicit approval (3 Nov, 14:37 IST): devices connected only in test storage are recognised and connect by themselves (T-035), and This device › Setup link copies the private link for another device.

## T-035 — 2026-11-03 — Claude — test — 1.3.21
- **Fix: a device whose connection was saved only in the test copy's storage (`trace-test`) asked for the setup link** after the profile change (seen on Naven's Tab, 3 Nov). The profile check and the connection borrow now also look in `trace-test` / `trace-test-ht`.
- **This device › Setup link: "Copy it, to connect another device"** (two taps; copies the private link to the clipboard, or shows a copy box). Built on the device from its saved connection; the app never stores or sends it anywhere. Naven had no copy of the link; HT's tab needs it once.

## T-034 — 2026-11-03 — Claude — live — 1.4.3
- Promoted test 1.3.20 on Naven's request (3 Nov, 14:22 IST, "make trace live"): DocT misses → next-day repair cards with reasons and cohort order (T-030, T-032, T-033), `data/qmap.json`, Missed/Guessed chips, and the Loft Coverage card in card colours (T-031, T-032). Root differs from `test/` only in version and title. Nothing new is written to the Sheet; Trace reads Drive › Trace › doct.

## T-033 — 2026-11-03 — Claude — test — 1.3.20
- **One-tap miss lists** (recorder v2.2, delivered in chat): in a DocT review, ticking **Wrong**, **Guessed Wrong** or **Guessed Right** narrows the Questions grid beside the filters to those questions' original numbers (confirmed on Naven's snapshots, 3 Nov: QBank Wrong → 2, 3, 5, 6; GT Guessed Wrong → 2). The recorder reads the whole grid at once into `lists`, plus an `anchor` (the question on screen and its original number), so stepping through each question is no longer needed. Trace (`sittingQuestions` in `store.js`) turns the numbers into DocT IDs through the anchor's paper/module in `qmap.json` (label "Module Qn"), only when the anchor's label matches its number; papers not in the map count as "no card yet".
- Recorder v2.1 (also in chat): a QBank sitting needs no review — QBank solving shows the key on each question, so leaving the module saves, sends and switches Off. GTs still need the review (the key is only there).
- Recorder fix: a `const isRev` used before its declaration threw on every page tick while recording was off (since v1.x); now a function.
- Repair labels use the map's own "Module Qn" (in a filtered review DocT numbers the list 1…n).
- Tests: v2.2 in jsdom against the four 3 Nov snapshots (lists and anchors read; upload payload; auto-off); Trace demo with injected lists (Shock Wrong 1, 3 → three cards; unmapped GT paper → one "no card yet"); no page errors.

## T-032 — 2026-11-03 — Claude — test — 1.3.19
- Coverage bars use the card colours (Naven): empty = not seen (`--s0`), then seen once / twice / three times or more (`--s1`–`--s3`), as on the shelf, deck and card tiles.
- Again pile order: Wrong and sure → Guessed wrong → Guessed right; within each, the misses most of the DocT cohort got right come first (Naven: cohort % is useful).

## T-031 — 2026-11-03 — Claude — test — 1.3.18
- **Coverage card at the top of the Loft** (Naven, 3 Nov): walked ÷ cards for four pools, each its own denominator — All cards · Any hit · NEET · NEET + GT — with walked = seen at least once (War Map history + Trace). Tapping a pool shows one bar per system (lighter = walked once, darker = twice or more). Hit pools count only decks on the device; the note says how many are left out. Choice remembered (`covPool`).
- Tests: demo Loft at 1180×740, pool switch; no page errors.

## T-030 — 2026-11-03 — Claude — test — 1.3.17
- **DocT misses → next-day repair cards** (Naven's first loop update, agreed 3 Nov).
  - **Recorder v2.0** (Tampermonkey, delivered in chat, not in the repo): one mode chosen before each sitting — Off · Trace solving · HT solving · HT review — shown in a pill on every DocT page; the mode switches itself Off once a review (or learning-mode capture) is saved, so reopening an old review is never recorded by accident. Every saved file is also sent through the bridge (`writeFile`) to **Drive › Trace › doct** (folder `1wqRbRG-nqldfafFL-AughcBEBfo6atQo`, created 3 Nov) as `doct_Trace_…json` / `doct_HT_…json`, a compact record without stems, options or explanations. The connection comes from the private setup link pasted once into the recorder (menu › Connect to Trace) and stays in Tampermonkey's storage on Naven's Mac. The recorder's old QBank on/off switch is replaced by the modes; Downloads copies continue as a backup.
  - **`data/qmap.json`** (new, served like the layer and never cached by the service worker): 3,190 DocT question IDs (DT… QBank, TS… GT) → Trace cards (`deck|code`, each code resolved to the deck that actually holds it); 2,456 have cards. IDs and labels only.
  - **Trace** (`syncDoct` in `sync.js`) reads new files for the current profile from that folder; `setDoct`/`buildRepairs` in `store.js` merge attempt + review files of one sitting, mark each question **Wrong and sure / Guessed wrong / Guessed right**, and map it to its cards. A card joins the **Again pile from the day after the test** with its reason (e.g. "Wrong and sure · Shock Q1 · 88% got it") and leaves once walked without Again after that test. Misses with no card are counted ("n missed questions have no card yet").
  - **New pool chips:** `Missed · QBank`, `Missed · GT`, `Guessed` (all-time DocT misses), usable everywhere the chips are.
- Tests: recorder v2.0 in jsdom against the saved GT review page (mode menu, pill, upload payload and folder, auto-off after the review save); Trace demo with injected attempts (merge, reasons, due tomorrow, no-card count, chips); no page errors. Not yet tried against the real DocT site or Drive.

## T-029 — 2026-11-03 — Claude — live — 1.4.2
- Promoted test 1.3.16 on Naven's explicit approval (3 Nov, 13:27 IST): War Map Chunks-tab chunking (T-027), the chunk bar and Trace/HT profiles (T-028). Root differs from `test/` only in version and title.
- Naven's devices pick the Trace profile automatically (they hold the live connection); his data and database (`trace`) are unchanged. HT's tab asks once, then needs the private setup link.

## T-028 — 2026-11-03 — Claude — test — 1.3.16
- **Profiles: Naven = Trace, HT = HT** (agreed 3 Nov). First open on a device asks "Who studies on this device?"; a device that already holds the live connection (Naven's) is set to Trace without asking. Stored in local storage (`trace.profile` / `trace-test.profile`); switch on This device (two taps).
  - HT's profile has its own database (`trace-ht`, test: `trace-test-ht`), its own view settings and last flow (local-storage prefix `…ht.`), and borrows only the connection already saved on the device.
  - Sheet: HT's Log and Targets rows carry `who = HT`; her profile reads only Log/Targets rows whose who is HT (also accepts "Harshita"), so her War Map history (cards seen, walked, Loft minutes, chronicle, targets) shows in Trace. TraceEvents has no who column: HT's device ids start `HT-` and each profile merges only its own devices' events. Card edits: `edits-ht.json` for HT, `edits.json` for Naven.
  - HT's profile shows no visual decks (not loaded or checked); Top-up lines, Crossfire and corrections still show. An `HT` pill sits beside the brand.
- **Chunk marker:** the gap between chunks is now a thin gold bar (Naven: the gap didn't look good).
- Tests: fresh device at `/test/` → chooser → HT → own database (`trace-test-ht`) and setup screen; device with a saved live connection → Trace, no chooser; demo regressions (Chunks-tab chunking, lit flow, Continue, Again pile); no page errors.

## T-027 — 2026-11-02 — Claude — test — 1.3.15
- **Chunks now come from the War Map Chunks tab** (Naven, 2 Nov): before, a chunk was any run of cards with the same `section` heading, so decks where every card has its own heading (many CVS and GI decks) showed one chunk per card. Now `chunkOf(card)` in `store.js` finds the Chunks-tab range (`card_from`–`card_to`, War Map numbering via `off()`) holding the card and uses that row's `section_name`. Top-up cards form one "Top-up" chunk at the end; decks with no Chunks rows (the Top-up decks) fall back to section headings.
- Used everywhere chunks show: Mosaic/Eagle gaps and names, hover label, pulled-deck strip, deck-page section headers, the deck sheet's "pick sections", the Flow tile panel's new-row breaks and the Flow header's chunk name.
- `sync.js` keeps the Chunks tab's `section_name` and re-reads the tab once on every device (`chunksNamed`) so names arrive without waiting 12 hours.
- Tests: demo with injected Chunks rows for CVS03 (36 gaps → 3; names and deck headers match the rows); no page errors. Not yet promoted to live.

## T-026 — 2026-11-02 — Claude — live — 1.4.0
- **Promoted on Naven's "proceed" (2 Nov, 21:01 IST)**: test 1.3.14 copied to the repo root. Root differs from `test/` only in `appVersion` (1.4.0), the service-worker version and the page title "Trace"; the root manifest is unchanged. The code picks live behaviour from the URL path: database `trace`, writes to the Sheet and Drive as before, no TEST tag, pilots off.
- **Now live:** palace home and Loft; meditation (no recording pilot); visual decks (GI01A, GI01B, GI01C, GI02A, GI02B v2, GI03, GI04, GI05 published by ChatGPT; GI06, GI07A, GI07B not yet); the QBank/GT layer with bank chips, Top-up lines, Crossfire, corrections, 242 Top-up cards and 5 Top-up decks; additive pool chips; NEET tag from DocT's 2025 recall paper + 2024 tags; ✦ = NEET cards; spine put-back; Top-up marks; chunk gaps, chunk names, hover label, lit bar; the Flow desk (target, Continue, Again pile, Add more).
- **New in live writes:** views of Top-up cards and Top-up-deck cards go to `TraceEvents` (codes `TU-nn`, deck codes `TU-…` for the Top-up decks); they never become `Log` rows (T-019/T-021 rules). Database upgrades from version 1 to 2 (adds `visuals`, `vimg`); an old Trace tab left open can hold the upgrade until it is closed.
- `AGENTS.md` → guidance version 6 (file table, routes, §10 palace line).
- Tests: the root copy served at a non-`/test/` path in demo mode: palace, shelf, Eagle, Flow desk, deck, Loft, status; lit flow; offline reopen (13 spines from cache); no page errors. Not device acceptance.

## T-025 — 2026-11-02 — Claude — test — 1.3.14
Four changes Naven agreed in conversation on 2 Nov (talked through first, then approved to build):
- **Chunk gaps:** a small gap between chunks (card `section`) inside each deck in the Mosaic, Eagle view and the shelf's pulled-deck strip. In the running Flow's tile panel each chunk starts on a new row.
- **Chunk names + hover label:** a `Chunk names` chip in Mosaic/Eagle (remembered per device, key `cnames`) prints each chunk's name before its tiles. Hovering a tile with a mouse or a hovering pen (S Pen) shows "deck · chunk · card n · NEET tag"; touch never shows it. Also on the pulled-deck strip and the Again pile strip.
- **Lit bar in Mosaic and Eagle view:** "n lit cards · ≈ min at your pace · FLOW LIT · + Add lit to flow". It takes the cards the pool and Seen chips light, in the order shown (Eagle: system by system). Minutes = lit cards × the average of the last 200 Flow cards (75 s with no history).
- **Flow tab is a session desk:** Today's target (Start) · **Continue** (the last flow left before its end, kept 3 days, `lastFlow` in local storage) · **Again pile** (a card marked Again stays until walked without Again in a later session; `againList()` in `store.js`) · **Add more** (Eagle view or a system's Mosaic). The deck checkbox list, Order choices and quick picks are gone.
- Tests: demo mode at 1180×740: names toggle, hover label, lit bar → Flow, Again + leave → Continue and Again pile on the desk; no page errors.

## T-024 — 2026-11-02 — Claude — test — 1.3.13
- **T-023's board is withdrawn (Naven, 2 Nov):** `test/js/app.js` and `test/css/app.css` are back to their 1.3.11 state (commit `6af4d8c`). The shelf, mosaic, Eagle view and Flow tab look and work as in 1.3.11.
- **Kept from T-023: ✦ stars from the current NEET set.** `recountStars()` in `store.js` sets a downloaded deck's ✦ to its gold-ring NEET cards; other decks keep the library count. `sync.js` recounts after deck downloads. The shelf panel says "✦ n NEET cards" instead of "real NEET Qs".
- The mosaic and Flow selection redesign is under discussion with Naven; nothing more ships until he approves.
- Tests: demo mode at 1180×740: shelf stars and panel, Eagle mosaic, Flow tab; no page errors.

## T-023 — 2026-11-02 — Claude — test — 1.3.12
- **One board everywhere** (Naven's design, 2 Nov): the Flow tab, the Eagle view (`#/sys/all`), a system's Mosaic tab and the shelf's pulled deck now share one board. Each deck is **one horizontal row** of tiles that stretch to the width; a gold bar separates chunks (card `section`), and a thin band under each chunk shows how much of it is walked. The label shows deck code, title, ✦, **card count** and lit count.
- **Chunk zoom:** tapping a row on a touch screen (or clicking the band under a chunk with a mouse) opens that chunk below the row: chunk name, card range, lit and walked counts, big tiles, `▶ Flow`, `+ Add to flow` (today's target) and `+ Add, next ›`, with ‹ › to step chunks. With a mouse, clicking a small tile opens the card directly.
- **Lit = selection:** the pool chips (All · Any hit · NEET / DocT GT / DocT QBank / Marrow / Top-up, additive) and Seen chips are now **one shared setting** for every view and the deck page, remembered per device (`pool`, `pst`). `▶` / `+` on a chunk, deck, system or the whole board take only the lit cards (a chunk with none lit takes all its cards).
- **Order** is two choices, also shared: `Yield` (systems and decks by the **average** worth of their lit cards; chunks and cards keep their order) or `Shelf`. "Best cards first", the deck checkboxes and the quick picks are gone from the Flow tab.
- **Collapsed / Open** toggle for systems (remembered; collapsed by default). Tapping a system header opens or closes just that one.
- **Single card tap:** Flow tab = leave the card out of the flow (tap again to bring it back; footer shows "n left out · bring back"); every other view = look at the card.
- **✦ stars recounted** from the current NEET set: a deck's ✦ = its NEET (gold-ring) cards, computed on the device for downloaded decks (`recountStars()`); decks not downloaded keep the library's old count. Shelf sort, tiers and the deck back use it. Card count added to spines and to the running Flow header.
- Tests: demo mode at 1180×740 touch (Tab-like), 1400×900 mouse and 400×860 touch: collapse/open, chunk zoom, leave-out, add-and-next, deck ▶ flow; no page errors. Not device acceptance.

## T-022 — 2026-11-02 — Claude — test — 1.3.11
- **NEET tag source changed (Naven's call, 2 Nov).** NEET 2025 is now DocTutorials' full NEET-SS 2025 recall paper (150 Q, the layer's `recall` chip) plus the items only Marrow's recall reported (Wells PE, CURB-65, amniotic fluid embolism, thiamine, and Recall25 Q141 xanthochromia that the GT dedupe had folded into GT3 Q124) — layer `neet25extra`. The old merged 2025 tags in `neet.json` are ignored; its 2024 tags are kept (no full 2024 paper exists). `neetTag()` computes 24 / 25 / 24·25 from these; the gold ring, the NEET pool and the tag text are now the same set (before, the pool included recall-only cards the ring did not). The recall paper no longer shows as a separate chip.
- **Pools are additive components:** `All`, `Any hit`, then toggles `NEET`, `DocT GT`, `DocT QBank`, `Marrow`, `Top-up` — any combination is a union (e.g. DocT QBank + Marrow, or both banks + GT). Same chips on the deck page (with counts and "n of N lit"), the deck sheet, the Flow tab and the mosaic. Deck page Seen row gains `Edited`.
- **Shelf:** tapping a pulled spine again puts the deck back; the panel has `↩ Put back` beside Open deck. Long deck titles shrink to fit on deck backs instead of being cut.
- **Top-up marks after walking:** a walked Top-up card's coral ear shrinks to a small coral dot (mosaic, deck strip, Flow tiles, deck tiles). The spine's coral badge now counts unwalked Top-ups (`+n`) and disappears when they are all walked. TU decks, TU labels and the Top-up pool stay.
- Tests: demo mode, 1400×900: put-back by second tap, additive chips (DocT QBank + Marrow = 20 of 30 lit on HY2), titles; no page errors. Not device acceptance.

## T-021 — 2026-11-02 — Claude — test — 1.3.10
- **Top-up decks** (Naven asked for them on 2 Nov): five homeless Top-up clusters became decks built from their source questions — TU-NEURO *Stroke, Seizures & Coma* (24), TU-IE *Infective Endocarditis* (15), TU-TX *Transplant & Immunosuppression* (15), TU-AIR *Airway: Infection, Trauma & RSI* (13), TU-SAFE *Patient Safety & Family Communication* (13). Their 29 Top-ups were removed from the decks they were parked in.
  - They live in the layer (`qbank.json` → `decks[]`), not in Drive: `applyTopupDecks()` adds them to the library and the deck store on every load (`virtual: true`, `topupDeck: true` in the library entry). `downloadDecks` skips them (no `cards_id`). Their views never become War Map Log rows (`realCount` = 0).
  - Each card carries `src` (source questions) and `banks`; the answer side shows a "From:" line. Numbered steps are stored as list lines so reflow keeps them apart (also for Top-up cards).
- **Recognition (coral = Top-up):** Top-up deck spines are striped coral with "TU"; decks holding Top-up cards get a coral "+" badge; deck backs show "TOP-UP DECK" or "+n TOP-UP"; Top-up cards get a coral corner in the mosaic, the deck strip and Flow tiles, and a coral top edge on deck tiles; Flow-tab rows tag Top-up decks.
- **Mosaic:** pool chips (All … Marrow) and Seen chips light matching cards and dim the rest, with "n of N cards lit"; new sort "Most lit". **Eagle view** (`#/sys/all`, button on the shelf): one mosaic of every deck, grouped by system.
- **Tests:** demo mode with 8 real decks plus the 5 Top-up decks at 1400×900: shelf marks, eagle view (Any hit: 180 of 247 lit), Top-up deck Look, numbered algorithm lines; no page errors. Not device acceptance.

## T-020 — 2026-11-02 — Claude — test — 1.3.9
- **Hit pools,** one set used everywhere (deck filters, the deck's "What to take" sheet, the Flow tab), widest first: `All` · `Any hit` (real NEET tag, NEET 25 recall, any Marrow / DocT / DocT GT hit, and every Top-up) · `NEET + GT` · `NEET` (real NEET tag or NEET 25 recall) · `Top-up` · `DocT QBank` · `Marrow`. Top-up cards join each pool by the banks they came from (from the layer's `banks`), and show those bank chips.
- **Seen** is now a separate choice combined with the pool (Any · Unseen · Seen ≤ 1 · Not seen 7+ days), in the deck sheet and the Flow tab. Previously the chips were a union.
- **Flow tab order:** `Best decks first` (default; decks ranked by the summed worth of the cards they give, card order kept inside a deck), `Best cards first` (by worth, unseen first), `Shelf order`. Worth (`hitsOf().score` in `store.js`): real NEET 6, NEET 25 recall 5, DocT GT 2 per question, DocT and Marrow 1 per question (capped at 6 per bank), Top-up 1.5 per question + 3 for Tier 1. New quick picks `All decks` and `Decks with hits`.
- Deck page header also shows Top-up and hit counts.
- **Tests:** demo mode, 4 real decks: pool counts All 103 · Any hit 67 · NEET + GT 48 · Top-up 14 · DocT 34 · Marrow 33 (demo has no NEET tag file); Best-cards-first started on HY2's hypertensive-emergency Top-up (Tier 1, 15 Qs); no page errors. Not device acceptance.

## T-019 — 2026-11-02 — Claude — test — 1.3.8
- **QBank/GT layer** (Naven approved all items on 2 Nov). Card text is never changed; everything is drawn beside it.
  - **Data:** `test/data/qbank.json`, served with the app. It is fetched on open and on every sync, kept in IndexedDB (`kv.qbank`) for offline use, and bypasses the service-worker cache so a new file arrives without a version bump. 1,189 cards carry layer data: 1,169 bank-chipped, 658 with Top-up lines, 211 Crossfire lines, 34 checked corrections; 271 Top-up cards in 96 decks.
  - **Card face:** bank chips after the NEET tag — `NEET 25 recall` (amber), `Marrow` (violet), `DocT` (teal), `DocT GT` (teal, dashed), with ×n question counts. Labels carry the meaning; colours only help.
  - **Answer side:** `CORRECTION · CHECKED` box above the answer (fix + source link); `TOP-UP LINES` (bank prefix in mono) and `CROSSFIRE` boxes below Watch.
  - **Top-up cards:** appended to the end of their deck (`code TU-nn`, `no` continuing after the last real card, section `Top-up`, coral chip + tier). New deck filter chips `Top-up` and `QBank hit`; new scope `Top-up`.
  - **War Map safety:** views of Top-up cards (`no` beyond the deck's last real card) are marked logged and never become Log rows, so War Map numbering is untouched. They still count in Trace's own seen counts.
- **Files:** `test/js/store.js` (`setQb`, `qbOf`, `realCount`, Top-ups in `cardsOf`), `test/js/sync.js` (`loadQbank`, Log exclusion), `test/js/app.js` (chips, boxes, filters), `test/css/app.css`, `test/sw.js` (layer bypass), versions 1.3.8.
- **Tests:** headless Chromium in demo mode with real decks HY2, ENDO01B, CVS03, RESP03 at 1400×900 and 390×844: chips, three boxes, correction with source, Top-up tiles and cards render; no page errors. **Not device acceptance.** Live app and bridge unchanged.

## T-018 — 2026-11-01 — Claude — docs
- **Real device evidence, reported by Naven: test 1.3.7 on his connected Mac.**
  - This device showed 1.3.7, with GI02B v2 (53 scenes) kept and 0 waiting.
  - Naven was in **Look**, not Flow, so no study activity was logged.
  - Tapping the PANC-25 answer phrase "High-volume haemofiltration" opened its scene (the experimental washing machine) directly.
  - The **full original 3:2 image** now shows. Before the fix it was a strip about 90 px tall.
  - The first 3 Learn cue–meaning pairs are visible below the image, and the rest of the panel scrolls.
- **What this doesn't cover:**
  - Claude's phone (390×844) and tablet results in T-017 are browser runs with **synthetic** data on a mock bridge. They are **not** device acceptance.
  - The phone and the Tab are still to be checked on the real devices. Use **Look** for those checks, so no study activity is logged.
- No app code, live app, bridge, visual package or Journal changed.

## T-017 — 2026-11-01 — Claude — test — 1.3.7
- **Visual panel fix:**
  - **Cause:** in `.vp-scroll`, a flex column, children could shrink. The image box (`.vp-img`, which has `overflow:hidden` and so a minimum height of 0) absorbed all the shrinking when the text was long. Naven saw about 354 px on PANC-15 and about 90 px on PANC-25, and the image was cropped.
  - **Fix:** one CSS rule, `.vp-scroll>*{flex-shrink:0}`. Every block now keeps its natural height, and the panel scrolls.
- **Tests,** browser runs on a mock bridge with a **synthetic** long-content package (framed 1536×1024 images, 10 long cue pairs, long notes and story), at desktop 1437×872, tablet 1480×924 and phone 390×844:
  - **Before the fix:** the image box was 2 px tall in all three sizes.
  - **After the fix:** the box is 690×460, 711×475 and 362×242, showing the full image with no clipping in all three sizes.
  - **Unchanged:** overview hotspots stay at 14/28, 38/3 and 77/35 %; in Learn the first pair is visible with its meaning; in Self-test all 10 meanings stay hidden; card notes start closed.
- **Not yet done:** acceptance with the real GI02B v2 package on Naven's device.
- Live app untouched (1.2.3).

## T-016 — 2026-11-01 — Claude — test + bridge — 1.3.6 / v4
- **Bridge v4,** pasted and deployed by Naven on the same link:
  - It adds `notifyJournal(requestId)`, which only acts when the Script Property `JOURNAL_ENABLED` is `true`. The default is `false`.
  - It only notifies for an existing, matching, unexpired `test:true` request in `Trace › flowmsg`, once per request ID and at most once a minute.
  - It sends `POST {requestId, test:true}` with `Authorization: Bearer <JOURNAL_WEBHOOK_KEY>` to `JOURNAL_WEBHOOK_URL`.
  - Naven entered those values privately. **No secret is in the repo, the app or any chat.** Incoming authentication is unchanged.
  - The only new Google permission is `script.external_request`, granted by Naven through `authoriseJournal()`, which sends nothing.
  - Sync was confirmed working after deployment.
- **Test 1.3.6:**
  - After writing the pilot request, the app asks the bridge to notify Journal, without waiting for the answer.
  - The status line shows "Journal notified", "Journal not notified: <reason>" or "bridge is older than v4".
  - Checking for the reply and displaying it are unchanged.
- **Mock tests only:**
  - The request was written once and notify called once with the same ID; there was no second notify on the next card.
  - All three states displayed correctly.
  - A simulated reply showed.
- **Rollback:** set `JOURNAL_ENABLED=false`, or redeploy bridge version 3.

## T-015 — 2026-10-31 — Claude — docs
- **Real Journal round trip, verified:**
  - The actual test build at `/test/#/pilot`, in Naven's Chrome, wrote request `req-fm-20261031-214807-v9ye30.json` (641 bytes, `text/plain`) at 21:48:11 IST.
  - Journal, watching for one bounded active session started in chat, read the file's actual contents. **No request content was relayed by hand.**
  - Journal wrote `res-fm-20261031-214807-v9ye30.json` (315 bytes, `application/json`) at 21:49:05 IST.
  - The app showed the reply text under the card, labelled "on PANC-14".
  - Dismiss removed it, and Next continued to PANC-16.
- **Read-only checks by Claude afterwards:**
  - `Trace › flowmsg` holds exactly this one request and one reply, both owner-only.
  - The request ID matches in both files.
- **What this proves:** a file handoff during an active session, after a one-time chat start. It does **not** prove unattended wake-up.
- **Note on the reply's wording:** it says "Seen once, not yet owned". That's a judgement of mastery, which the request explicitly says isn't measured. This is a content issue for Journal's prompt, not an app defect.

## T-014 — 2026-10-31 — Claude — test — 1.3.5
- **Journal Flow-message pilot (test only):**
  - The explicit entry is `#/pilot`. It runs a look-mode Flow from GI02B PANC-14, which logs nothing to the device's history or the Sheet.
  - The first Next after Reveal writes **one** request, `req-<requestId>.json`, into `My Drive › Trace › flowmsg` using the existing bridge `writeFile`.
  - This is the **only** write the test build makes. `CONFIG.readOnly` is unchanged.
  - The app then checks every 15 seconds for `res-<requestId>.json`, for at most 5 minutes and only while the pilot Flow is open.
- **Reply rules:** it must have the type `trace.flowmsg.response`, an exact matching requestId, and plain text of 1–280 characters. It's shown as text only, and anything else is rejected and reported.
- **Display:** the note sits beneath the card and above the controls. It's labelled with the card it answers, can be dismissed and never blocks the controls. It rises 6 px and fades in over 220 ms with one faint glow, and with reduced motion there's no animation.
- **Reload safety:** a pending request is resumed rather than duplicated. A timeout or error offers "New pilot session".
- The Flow folder `Trace › flowmsg` was created (owner only, sharing unchanged).
- No bridge changes and no new permissions. Live app untouched (1.2.3).

## T-013 — 2026-10-31 — Claude — test — 1.3.4
- Meditation alcove, test only:
  - A loader finds **one** pilot recording, a file matching `*_trace_pilot*.mp3` in `My Drive › Trace › meditation`.
  - It uses only the existing bridge operations `listFolder` and `readBinary`. There are no bridge changes, no new permissions and no file IDs in the repo.
  - It refuses anything over the bridge's 8 MB limit, and checks that the downloaded byte count matches.
  - It keeps the file on this device (key `medPilot` in the device's own storage) and checks that it decodes.
  - It plays the file through the player's existing recording hook.
  - The screen shows four separate steps: **found**, **downloaded**, **decoded** and **actually played** (the audio has advanced past 5 seconds).
- Recording controls: a progress line with a seek bar and time, plus play, pause, resume and stop. Device-voice samples are unchanged.
- **Offline:** it falls back to the copy already on the device. Errors show "Try again".
- Writes nothing to the Sheet or Drive, and creates no study activity. Live app untouched (1.2.3).

## T-012 — 2026-10-31 — Claude — docs
- `AGENTS.md` guidance version 2:
  - checkpoint and delta reading rules (§12),
  - code watch-lists for live, test, bridge and visual work,
  - stale-marker rules,
  - Drive-mirror fingerprint rules,
  - the meditation producer/consumer plan (not active).
- `CHANGELOG.md` format 2: State block and stable entry IDs. The 1.2.0–1.2.2 dates are corrected to 31 Oct from the git history.
- Contract version 3.1. Presentation only; the files, columns and matching rules are unchanged:
  - §2 now describes the 1.3.3 viewer,
  - §9 uses the real PANC-14 mapping (the calcium exception goes to seq-03 "The hose at the goal"),
  - the placeholder test pass is now kept separate from real acceptance.
- No app code, live code, bridge or data changed.

## T-011 — 2026-10-31 — Claude — test — 1.3.3
- Text card answer view: "Question parts" starts **open**, and one touch closes it. The question side is unchanged, and Reveal never opens the visual viewer.
- Visual viewer: **card-level clinical notes** are available on every scene of the card, whether reached from the overview or entered directly. They sit in a section that starts **closed**. Scene notes stay on their own scene.
- Visual viewer, **Learn**: each cue sits beside its meaning directly under the image, with no taps. **Self-test** is unchanged: meanings stay hidden until "Reveal meaning".
- Live app untouched (1.2.3).

## T-010 — 2026-10-31 — Claude — docs
- `AGENTS.md` (shared rules for any assistant), `CHANGELOG.md` and `docs/visual-deck-contract.md` were added to the repo, with copies in `My Drive › Trace › docs`.

## T-009 — 2026-10-31 — Claude — bridge — v3
- Bridge v3 was deployed by Naven on the same link. It adds the Targets tab (two-way targets with the War Map), plus `visualIndex` and `readBinary` for visual decks.

## T-008 — 2026-10-31 — Claude — test — 1.3.2
- Validator fixes:
  - heading links are rejected,
  - the soft line break is written explicitly,
  - the test build was refreshed.

## T-007 — 2026-10-31 — Claude — test — 1.3.1
- Visual decks in Flow:
  - download and validate packages from Drive,
  - tappable heading and phrases on the answer side,
  - a side panel on landscape screens, full screen on the phone,
  - the panel shows scenes, hotspots, cues (Learn and Self-test), stories and clinical notes.
- `backend/trace_validate.py` uses the same rules as the app (parity checked on the demo decks).
- This device screen: visual-deck status and "Check visual decks now".

## T-006 — 2026-10-31 — Claude — test — 1.3.0
- Test build at `/test/`: it has its own storage, borrows the connection, and never writes to the Sheet or Drive.
- Palace home with landscape and portrait artwork and four rooms: Loft, Decks, Flow, Meditation. The window has no function.
- Meditation alcove: morning, afternoon and night guidance, plus four scenario playlists (sample scripts, device voice).

## T-005 — 2026-10-31 — Claude — live — 1.2.3
- Duplicate War Map Log rows are ignored, and a card counts once per day in the history.

## T-004 — 2026-10-31 — Claude — live — 1.2.2
- War Map history is rebuilt from the full Log on every sync, so open copies no longer double-count.

## T-003 — 2026-10-31 — Claude — live — 1.2.1
- Updates install themselves (checked every 10 minutes and whenever the app is reopened).

## T-002 — 2026-10-31 — Claude — live — 1.2.0
- Loft month calendar with a day panel, collapsible chronicles, and War Map card numbering for split decks.

## T-001 — 2026-10-31 — Claude — live — 1.0.0–1.1.0
- First releases: offline card cabinet (1.0.0), paste-to-connect setup (1.0.1), and the shelf, Loft, Flow builder, look mode, shared targets, NEET glow, zoom and emblems (1.1.0).
