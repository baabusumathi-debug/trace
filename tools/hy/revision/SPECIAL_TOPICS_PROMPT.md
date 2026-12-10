# Prompt: the "Special topics" revision deck (gap map first)

Paste everything below the line into a new chat in the CCM project.

---

You are helping Naven, who sits **NEET-SS DM Critical Care** in India. HT is his study partner.

Your job is to build the last revision deck: one **"Special topics"** deck that covers every chapter no revision deck covers yet. It must look and read exactly like the revision decks already built.

Work in **two steps**. After step 1, stop and wait for Naven's in/out decision.

**Naven's standing rules:**
- Be direct and give one thing at a time.
- Teach the why.
- No mnemonics.
- Fact-check everything before it reaches a card, and decide fact-check issues yourself: don't send him flags.
- Never use colour alone, because he is colourblind. Every colour also carries a printed name or number, and never put purple next to blue.
- Commit messages end with the session attribution lines. No secrets in any file.
- Don't touch `/pages` or `js/ink.js`.

## What already exists (repo `baabusumathi-debug/trace`, branch `main`)

Clone the repo. All of these are in `tools/hy/`.

**Revision decks** (`revision/<name>/`). Each has `deck_all.json`, a PDF and `work/<code>/` holding the draft, fact-check and final JSON.

| Deck | Code | Cards | Sections |
|---|---|---|---|
| resp | R, navy | 38 | ventilation, ventilator reading, weaning, obstructive lungs, gas exchange and pulmonary circulation, airway and pleura |
| cardio | C, crimson | 46 | arrest and after, rhythm, ACS, pump failure, measuring the circulation, pericardium, aorta and valves |
| renal | K, brown | 32 | AKI, causes, dialysis decision, CRRT, drugs, the kidney patient |
| tox | T, orange | 37 | 13 sections, including bites and stings, and the hyperthermic syndromes (heat stroke, NMS, serotonin syndrome, malignant hyperthermia) |
| gi | G, slate grey | 31 | acute liver failure, cirrhosis and encephalopathy, portal hypertension, pancreas, **ICU nutrition**, bleeding and the abdomen (surgical abdomen, abdominal compartment syndrome) |
| transplant | X, olive | 6 | includes **brain death, apnoea test and donation after circulatory death** |
| endo | E, teal | 12 | DKA and HHS, hypoglycaemia, thyroid, adrenal and CIRCI, phaeochromocytoma, diabetes insipidus, calcium |

**High-yield decks:**
- `neuro/`: N, yellow, 149 cards. Neuromuscular, CNS infection, encephalopathies, seizures, TBI and ICP, sedation, analgesia and delirium, stroke and SAH, coma, cord and bedside signs.
- `infection/`: I, green, 153 cards. Includes the immunocompromised host and sepsis antibiotics.
- Both have core cuts in `core/`.

**Main Trace decks:** electrolytes and ABG are covered there, and Naven keeps them as they are.

**The method to copy:**
- Brief, clusters, fact-check and replay files: `revision/tox/`, `revision/cardio/`, `revision/gi/`.
- Card JSON format: `revision/transplant/work/X1/final.json` and `revision/endo/work/E1/final.json`. Card types are `qa` and `compare`, with the fields anchor, q, a, why and trap {text, from}.
- Plain-language style: `revision/resp/REWRITE.md`.
- Renderer: `revision/render.py`.
- Fact-check applier: `revision/tox/apply_fixes.py`.
- Small build wrapper: `revision/endo/build.py`.

## The data and where it lives

1. **Question library:** Google Drive › `My Drive › Trace › patterns › library.json.gz` (file id `1N07ojCHdwjBa4GEVu4IWvShdFr8conC7`).
   - 3,462 unique DocT questions from every GT, mock and topic module.
   - Fields: `papers`, `kinds`, `key`, `cohort_pct` (0 means missing), `explanation`, `references`.
   - The `real_neet_recall` rows are the real NEET 2025 paper.
   - This is paid content: keep it out of the public repo.
2. **Naven's and HT's answers:** same Drive folder, `attempts.json` (file id `1nl2hvw_VUY6wyqAZgizayoNeWScOv36s`).
   - 750 rows: GT7, GT8, GT9, All India Mock 2 and Mock 3. Naven sat Mock 3 as the 1 Dec paper.
   - Codes: `r` right, `rg` right but guessed, `r?` right with no guess mark saved, `w` wrong, `wg` wrong and guessed, `b` blank.
   - **GT9 has HT's answers only.** Naven's GT9 isn't recorded.
   - Join to the library by normalised stem (lowercase, letters and digits only, first 160 characters), never by question number.
3. **Raw DocT recorder files:** Naven's Mac, `~/Downloads/trace_doct_*.json`. You only need these if the library looks wrong.
4. **Real NEET recall maps** (project docs):
   - `claude/NEET2024_Recall_Map.csv` (122 items) and `claude/NEET2025_Recall_Map.csv` (153 items), each with its domain, system, topic and deck card.
   - `claude/NEET2024_Recall_Alignment.md` (the paper's shape: core CCM about 75–80%, obstetrics 8% in 2025, research and ethics 3%).
5. **Marrow QBank to card map** (project docs): `claude/QMap_full_932.csv` and `claude/QMap_FINAL_card_lines.csv`. These cover the 64 QBank modules and are the best list of chapters.
6. **Map from DocT questions to the main decks:** `data/qmap.json` in the repo.
7. **The 9 Dec theme scan:** Drive `Trace › patterns › patterns_report.md`. Use it only for counts; its one-liners are not usable.

## Step 1: the gap map (analysis only, build nothing)

**List every chapter of the syllabus**, from the QBank modules plus the DocT topic modules (paper names in the library). For each chapter, record:
- which deck above covers it (deck and section), or "none"
- its real NEET 2024 and 2025 count
- its library count (distinct questions, and how many papers each appeared in)
- Naven's and HT's record where they sat it: wrong, guessed and blank

**Candidates Naven named:**
- burns
- trauma and polytrauma (massive transfusion, lethal triad, REBOA, FAST, ATLS)
- obstetrics (pre-eclampsia, eclampsia, HELLP, PPH, amniotic fluid embolism, maternal arrest, pregnancy and drugs)
- ICU nutrition: check it against GI section G5, and add only what that misses
- brain death: already in transplant X1-05, so add only what it misses

**Also check these:**
- haematology (DIC, HIT, TTP, transfusion reactions, TRALI vs TACO, anticoagulant reversal)
- oncologic emergencies (TLS, hyperviscosity, cord compression, SVC syndrome)
- temperature and environment (hypothermia, drowning, high altitude, electrical injury). Heat stroke is already in tox T12.
- shock and sepsis as a whole (definitions, bundles, fluids, vasopressors, steroids)
- scores and outcome prediction
- biostatistics and research
- ethics, communication and Indian medico-legal law
- POCUS and echo outside cardio
- airway and anaesthesia
- haemodynamic monitoring outside cardio C5
- ECMO outside resp
- paediatrics and neonatal (real NEET went from 2% to 0%, so probably out)
- anything else the map turns up

**Then show Naven:**
- one table, ranked by real NEET then library frequency, marking each candidate section as **in** or **cut**
- the proposed sections, each with its card clusters and a card count. Aim for about **40–50 cards in all**, in 6–9 sections.

**Then stop and wait for his decision.**

## Step 2: build, after Naven decides

1. **Cluster question-first:** one card per cluster, with three layers: an anchor line, the details that fade, and real traps.
2. **Traps:** every real NEET item in a chosen section must appear as a bolded line or a trap. For traps, prefer Naven's real wrong or guessed picks. For GT9, cite HT.
3. **Length:** keep each answer under about 1,600 characters. Split a card rather than cram it.
4. **Fact-check independently:** use a separate pass that never saw the writing. It produces find/replace fixes with sources, and `apply_fixes.py` applies them. Where an exam key conflicts with current guidance, the card says "the exam keys X; current guidance says Y".
5. **Blind replay:** answer the library questions from the cards alone, and patch any gaps.
6. **Render** with `revision/render.py`:
   - Section code **S** (S1, S2 …), cover S0.
   - Add a colour kept apart from all the existing ones (yellow, green, navy, crimson, brown, orange, slate grey, olive, teal). Dark magenta is a good choice. Never put it next to blue.
   - Every page already prints the deck name and section number.
7. **Commit and push** to `tools/hy/revision/special/`, with the same files as the other decks.
8. **Timer:** add a `special` preset to `test/timer/index.html` first, then `timer/index.html`, and add a CHANGELOG T-entry.
9. **Send Naven the PDF.**
