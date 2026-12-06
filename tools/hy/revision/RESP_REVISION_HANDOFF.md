# Handoff — Respiratory & Ventilation REVISION deck (4 Dec 2026, updated 6 Dec)

You are building a **revision deck** for Naven and HT for respiratory medicine and mechanical ventilation, starting from the evidence analysis. You start with no history, so this file tells you what you need. **Read `tools/hy/infection/HANDOFF.md` first** (same repo). It holds Naven's standing rules (§2), the build principles (§4), and the exact writer → fact-check → replay → render pipeline with prompts (§7). This file only adds what is different for a revision deck. Where the two disagree, this file wins for this deck.

---

## 0. Agreed with Naven on 6 Dec — read this first; where it conflicts with anything below, this section wins

**Timing.** The exam is on **Fri 11 Dec**. Revision runs Sun 6 to Wed 9 Dec, mixed with new reading: shock-sepsis and biostats HY decks come next in the pipeline, and the last sections of neuro and infection are still being walked. **Thursday 10 Dec is a light day**: a quick pass over traps only, nothing new.

**Respiratory + ventilation is the trial.** Naven will judge whether this deck matches what he has in mind before the method goes to any other system. So:
- Show him the analysis and the cluster list first.
- Then build **one section**, send its PDF and wait for his reaction before building the rest.
- Keep the build fast. This is a 1-day job, not a 3-day one.

**System-wise, not cross-system.**
- One system per revision deck, so he always knows when a system is finished.
- **Synthesis only where it genuinely exists inside the system**, and only if the questions show it is asked. Examples:
  - ventilator settings for ARDS vs asthma vs COPD side by side
  - oxygen/SpO2 targets across conditions
  - NIV: where it helps vs where it fails
  - the weaning numbers in one ladder
  - shunt vs dead space vs hypoventilation
- Don't force synthesis. If a topic stands alone, its card stands alone.
- **Cross-system synthesis is parked for the very end, only if time allows.** Do not build it in this deck. The slices discussed for later are recorded here only:
  - one drug across systems
  - look-alike numbers (MAP 65 vs 85–90, CPP 60, Pplat 30, ΔP 15)
  - one sign with different causes (hyperthermias, NAGMA)
  - escalation ladders side by side
  - one special patient across systems (pregnancy, transplant, neutropenia)
  - age (adult vs child vs neonate; elderly)
  - old answer vs new answer

**What each card revises — three layers, and the questions decide which aspects.**
1. **Anchor line:** one sentence of the central concept, enough to bring the structure back without re-teaching it. This is the structure line in §2.
2. **The details that fade:** numbers, cut-offs, criteria, drugs, doses, sequences. This is most of the card, because it is what goes after a month and what the one-liner questions test.
3. **The traps:** the wrong options they actually picked, the zone-scan borrowed numbers and confidently-wrong items, and old answer vs new answer.

**Left out:** explanation paragraphs, mechanisms already built, and any detail no question has touched. Within a topic, the questions decide which aspect gets a card. For example, ARDS questions probe the Berlin numbers, ventilation targets and when to prone, not the pathology, so that is what the ARDS card holds. Naven should not have to decide what to revise; the evidence decides, and the analysis doc shows him why.

**Pace and size.** Revision cards should run at about **3–4 minutes each** (his HY pace is 7–8). Aim for about 25–35 cards. Anything below the line goes on the per-section cut list, so nothing is left out silently.

**After the deck is done:**
- Add it to the study timer (`timer/index.html` and `test/timer/index.html`, the `DECKS` object). Give it its own preset and a **Load …** button in Settings, as for HY Infection/HY Neuro, with card-ID prefixes matching the PDF.
- Log the change in `CHANGELOG.md` as a new T-entry. Loading a different deck files the old session automatically.

---

## 1. Why this deck, and why it is different

- NEET-SS DM Critical Care is on **11 Dec 2026**. Respiratory is the **largest system on the real paper**: 34 of 153 questions in Dec 2025 (22%, including ECMO). The 2024 paper had about 20 in its M2 module.
- Naven and HT **already studied** respiratory and ventilation, from Marrow-derived decks about 1–1.5 months ago. The concepts were built with effort, and the decks were good. What fades after a month is the **numbers, cut-offs and which-of-two-look-alikes**. Naven's own zone scan (project doc `claude/viva/Zone_Scan_Results_13Nov.md`) showed exactly this. The frame survives and the numbers drift: the ARDS SpO2 target, RSBI written upside down, PEEP for auto-PEEP used in the wrong patient.
- **The flaw to correct:** the old decks were built notes → cards, and the exam hits were matched to them afterwards. This deck goes the other way: **questions → clusters → cards**. Anything no question touches stays out. The old decks are only a **source to pull text from**, never the frame.
- **Naven's worry, which the design must answer:** "if I test one fact, the fact sitting next to it fades without my noticing". So every card is a **cluster**: you recall the *whole set* before flipping, and a miss on any part reopens the whole card.

## 2. Card design (revision-specific)

- **One card = one cluster of exam-tested points that belong together**, e.g. "Lung-protective ventilation: every target", "Berlin ARDS: four criteria and the three bands", "Weaning: readiness → SBT → extubation, every number", "Auto-PEEP: cause, how to see it, what fixes it in the passive vs the spontaneously breathing patient".
- **Front (`q`):** the cluster title, plus an instruction to recall the whole set ("Say every number before you flip"). Then, as the second line of the stem, the **structure line**: one plain sentence of mechanism that lets them rebuild the set (e.g. "The ARDS lung is small, not stiff: every target protects the part still open"). Lettered parts (`a …`, `b …`) list what must be recalled, so they know how many items to produce; Naven's zone scan showed that the last item of a list is the one that drops.
- **Back (`a`):** the full set in the form the information has: `compare` table, `ladder`, `ifthen` rows, or lettered `qa` lines. Bold the numbers.
- **`why`:** one line, the reason behind the most-forgotten item.
- **`trap`:** the mix-up the papers or the zone scan actually showed ("Borrowed number: 30 mL/kg is sepsis, not pancreatitis"), with `from` (source + cohort %, or "Zone scan 13 Nov"). Only real traps; never invent option splits.
- **No `foundation` teaching sequence.** They have built the concepts already; the structure line replaces it. Exception: if the evidence shows a whole cluster never learned (e.g. ECMO physiology), one short foundation card is allowed.
- **No mnemonics or memory tricks** (Naven's rule). A list may carry its **count** in the stem ("five indications") — that is not a mnemonic, and it is what stops the last item dropping.
- **Old answer vs current answer:** teach current, name the bank key. Examples: ARDS SpO2 88–95% (ARDSNet); RSBI = RR ÷ VT in litres, cut-off 105; permissive hypercapnia contraindicated in raised ICP.
- Size target: **25–35 cluster cards**, about 5–8 minutes each at their pace (they recall a set before flipping). Coverage beats the cap; anything cut goes on a cut list.
- Use the existing renderer (`tools/hy/neuro/render.py`): card types `qa, compare, ladder, ifthen, map` all work. Set the `verb` field to `"RECALL ALL"`. Colour: **shades of blue**, clearly apart from neuro's yellow and infection's green. **Never blue next to purple**: Naven cannot separate them. Add `R0`–`Rn` entries to `SHADES` and set `"cover_code": "R0"`, `"short": "Revision · Resp & MV"`. Every section's number and name are printed anyway.

## 3. Step 1 — the evidence analysis (do this first, before any card)

Same method as infection (`tools/hy/infection/`: `TAXONOMY.md`, `build_lib.py`, `build_gt.py`, `analyse.py`, `build_inputs.py`). Adapt, don't reinvent.

**3.1 Gather every respiratory/ventilation question**
- **Real NEET recall:** project docs `claude/NEET2024_Recall_Map.csv` and `claude/NEET2025_Recall_Map.csv` (columns: rid, module, question, answer, domain, system, topic, gt_hit, qb_hit, card_match, deck, card, note…). Take `system` in {Resp, Airway, Physiology (resp), Echo/POCUS (lung)} and the respiratory rows of M2. Read them with the Projects tool (`project_read`). These are the floor.
- **DocT library:** 77 review files on Naven's Mac at `~/Downloads/trace_doct_*.json`. Stage them with the device bridge (`device_stage_files`; they land in `/mnt/user-data/uploads/Downloads/`). Format: `{"module", "questions": {id: {stem, options, correct, cohort_pct, explanation, …}}}`. Deduplicate by normalised stem (see `build_lib.py`). The modules include ARDS, COPD_Respiratory_Failure, Mechanical_Ventilation, Specific_Pulmonary_Disorders, Procedures_Techniques_POCUS and all the GT papers. If the Mac is unreachable, ask Naven to open the Claude desktop app, or to attach the files.
- **DocT papers with results:** `tools/gt/captures/GT_2026-12-01_Naven.json` (Naven: `status` right/wrong/blank, `guess`, `pick`), `tools/gt/captures/GT9_HT.json` (HT: status, guess, `sys` tag), `data/gt/GT7.json` and `data/gt/GT8.json` (`people.Trace` = Naven, `people.HT`: `res` string r/w/b per question, `guess` list, `picks`). `tools/hy/infection/build_gt.py` already reads all four.
- **Marrow QBank:** not stored as text. Its lines appear on cards as `chips` (kind `marrow`) in `data/qbank.json`, and as "QBnn-Qnn" in the recall maps. Use those counts as an extra frequency signal.
- **Zone scan 13 Nov:** project doc `claude/viva/Zone_Scan_Results_13Nov.md`. Naven's confidently-wrong list (§4 there) and the "borrowed numbers" table (Pattern 3) are ready-made traps. Use them.

**3.2 Classify** with a sonnet agent, as `TAXONOMY.md` does for infection. Write a respiratory taxonomy first. Suggested topic codes:
- `LPV` lung-protective ventilation and the ARDSNet numbers
- `ARDS` Berlin definition, prone, NMB, recruitment, ECMO referral
- `MODE` modes and scalars
- `ASYN` asynchrony
- `MECH` compliance, resistance, Pplat/PIP, driving pressure, auto-PEEP
- `OXY` oxygen devices, HFNC, NIV indications and failure
- `WEAN` weaning, SBT, RSBI, extubation, post-extubation support
- `OBS` COPD/asthma on the ventilator
- `ECMO`
- `GAS` A–a gradient, shunt vs dead space, West zones, V/Q
- `CAPNO` capnography
- `PE` pulmonary embolism
- `PLEU` pleura, Light's criteria, lung ultrasound
- `AIR` airway, RSI, difficult airway
- `MISC`

Exclude infection (pneumonia, VAP: in the infection deck), CNS, and sepsis/shock. Output per question: `inf`-style `in` (true/false), `topic`, `concept` (3–8 words, identical wording for the same tested point), `shape`.

**3.3 Analyse**, as `analyse.py` does:
- real NEET by topic
- library and GT counts by topic
- Naven's and HT's results split into right-known / right-guessed / wrong-guessed / wrong-sure / blank
- the options they actually picked on wrong answers (these become the pairs and traps)
- concepts ranked by frequency, with real NEET first
- question shapes

**3.4 Report to Naven in a Claude Doc** (Docs artifact), in this order:
1. bottom line
2. how the real paper asks it
3. how you two did
4. why the misses happen
5. what the library keeps asking
6. proposed cluster list with card count
7. decisions for Naven

He likes walking through it section by section by voice, so keep each section short and lead with the point. Wait for his go-ahead on the cluster list before writing cards.

## 4. Step 2 — from clusters to cards

- **Group the concepts into clusters.** A cluster is what one exam answer needs in mind at once: everything the paper could ask about one decision. Every in-scope question maps to exactly one cluster. Rank clusters by real NEET hits, then by library frequency.
- **Sections:** 4–6 by area, for example:
  1. Ventilating the injured lung (LPV, ARDS rescue, ECMO)
  2. Reading the ventilator (mechanics, scalars, modes, asynchrony, capnography)
  3. Off the ventilator (oxygen devices, HFNC, NIV, weaning, extubation)
  4. Obstructive lungs on the ventilator
  5. Gas exchange and the pulmonary circulation (A–a gradient, shunt vs dead space, West zones, PE)
  6. Airway and pleura

  Adjust to what the evidence shows.
- **Inputs per section** (as `build_inputs.py` writes them):
  - `questions.json`: every in-scope question with id, source, concept, concept_count, shape, stem, options, key, cohort %, explanation, and `your_result` for Naven/HT
  - `cards.json`: old card text for the clusters
  - `real_neet.json`
  - `clusters.json`: cluster → question ids. This one is new for revision, and the writer must follow it.
- **Old card text:** from Drive, `My Drive › Trace › decks › <DECK> › cards.jsonl` (Trace folder id `1e_lx6kl_MhG4aOracgTr_HG3NUp7OsYs`; older `.jsonl.txt` copies are in folder `1BJJ0EiEDbetLevJpe9Fh0D5z2MA8N_-m`). Respiratory/ventilation decks, judging by the recall maps: RESP01A–C (ARDS), RESP02A–B (COPD/asthma), RESP03, RESP04, RESP05 (PA catheter / West zones), RESP06A–B (PE), RESP07A–B (pleura), MV01–MV05 incl. MV04A–B (weaning), ECMO01, ECMO02A–B, ABG01 (oxygen, shunt), and TU-AIR (airway, full text in `data/qbank.json` → `decks`). Confirm the list against `Trace › library.json`.
- **Writer (fable) brief changes**, in a copy of the `BRIEF_N2.md` structure:
  - "This is a REVISION deck for readers who learned this a month ago: one card per cluster in `clusters.json`; front = cluster title + recall-all instruction + one structure line + lettered list of what to recall; back = the full set."
  - "Every question in the cluster must be answerable from the card."
  - "Nothing that no question asks."
  - "Use the zone-scan borrowed-number and confidently-wrong items as traps where they fit."
  - Then the infection handoff's standing additions: real NEET only from `real_neet.json`; DocT's "2025 Recall" paper is not the real exam; no invented option splits; current guidelines. The guidelines to name are ARDSNet, ATS/ESICM/SCCM 2017 and 2023/24 ARDS, ERS/ATS NIV 2017, ATS/CHEST 2017 liberation, ESICM 2023, ELSO, GOLD 2025, GINA 2025, ESC 2019 PE, and DAS 2018/2020.
- **Fact-check (fable) and blind replay (sonnet)** exactly as in the infection handoff §7.4–7.5. Replay is the proof the cluster design works: run it on **all** in-scope questions. Also run a "neighbour" check: for 10 random cards, ask the replay agent to write the whole set from the front alone, then compare. That tests Naven's worry directly.

## 5. How Naven will use it

- In the **last days before the exam**, together with HT on one laptop: recall the whole set aloud, then flip.
- **A miss, a guess or a slow right answer reopens the whole card.** Put this on the cover's "how to use" lines.
- Cover lead in the HY style, e.g.:
  - "Respiratory is about 1 in 5 questions on 11 December."
  - "Each card is one cluster the exam asks: say the whole set before you flip."

## 6. Open decisions — ask Naven once, after the analysis

1. **Scope:** respiratory + ventilation + ECMO + airway + PE + pleura? Or should ECMO, PE or airway go elsewhere?
2. Card count: 25–35, coverage beats the cap?
3. Colour: shades of blue (never next to purple)?
4. Should the same cluster method be used for other studied systems later (cardio, renal/ABG, tox)? If yes, write this deck's brief so it can be reused.

## 7. Practical

- Keep the main chat light. Writers and fact-checkers run as background agents on "fable"; classification and replay run on "sonnet". If a usage limit stops an agent, resume it with SendMessage after the reset.
- Work in `/home/claude/hyresp/`. Commit to `tools/hy/revision/` in the repo; push with `git -c push.negotiate=true push`. Commit messages end with the session attribution lines.
- The Claude project's document storage is **full**. Deliver files with SendUserFile and keep the master copies in the repo.
- Send Naven each section's PDF as it finishes.

## Status 6 Dec 2026, ~04:00 IST: DECK COMPLETE
`tools/hy/revision/resp/Resp MV Revision.pdf` — 38 cluster cards in 6 sections (83 pages). Naven waived the section-1 pilot ("no need a pilot, write it") and asked for three changes from the voice review: an ARDS vs asthma vs COPD settings card (R4-05), an oxygen-targets card (R3-06), ECMO troubleshooting in two (R1-07/R1-08).
- Evidence analysis: Claude Doc https://claude.ai/artifact/UzodAYa7Q4qzYNZ2YgoQxv · data in `resp/` (merged.json, cluster_map.json, real_neet.json).
- Pipeline: `resp/BRIEF.md` (reusable writer brief for any studied system) → `FACTCHECK.md` → `REPLAY.md` → `FRONTS.md` (front-tightening pass) → `assemble.py` + `revision/render.py` (R0–R6 blues, anchor box, "N to recall" chip).
- Splits beyond the 34 planned: prone on its own card (R1-03), NIV stop/contraindications (R3-03), obstructive grades/inhalers/pregnancy (R4-02), non-cardiogenic oedema in two (R6-05/R6-06). IDs renumbered sequentially (`id_renumber.json`).
- Blind replay vs keys: R1 103/105, R2 89/90, R3 67/68 after fixes, R4 42/43, R5 86/86, R6 121/122 — every remaining miss is a DocT key the card overrules and names.
- Neighbour check: first pass showed fronts cued only the headline items; every front was rewritten so each back item has a cue and a bracketed count; re-check: 96.5% of back items cued (332/344).
- Timer: `timer/` and `test/timer/` have a "Load Revision Resp & MV (38)" preset (R1–R6).
- Lesson for the next system: write fronts item-complete from the start (FRONTS.md rules into BRIEF.md), and expect 25–50 items per cluster card.

## 7 Dec 2026: Part 2 readability rewrite
Naven found the cards slow to parse (packed fronts, shorthand backs). Cards R2-03 to the end were rewritten (`REWRITE.md`: plain one-line question + 3–7 plain lettered parts; backs in short full sentences, no arrows) and checked (`READCHECK.md`: cold read + facts kept vs `prerewrite/`). Delivered as a separate file, `Resp MV Revision - Part 2.pdf` (30 cards), so his annotations on R1-01–R2-02 stay. PE split into four cards (R5-04 to R5-07). For the next system: write in this plain style from the start.
