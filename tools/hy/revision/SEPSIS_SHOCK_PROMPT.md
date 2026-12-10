# Prompt: the Sepsis and Shock revision deck

Paste everything below the line into a new chat in the CCM project.

---

Build the **Sepsis and Shock revision deck** for Naven and HT. Their NEET-SS DM Critical Care exam is on Fri 11 Dec 2026, and **the deck must be finished today**.

Use the same method and look as the revision decks in `tools/hy/revision/` of the trace repo (`baabusumathi-debug/trace`):
- **Method:** brief, clusters, independent fact-check, blind replay. Follow `revision/tox/`, `revision/cardio/` and `revision/gi/`.
- **Card JSON:** follow `revision/endo/work/E1/final.json`. Card types are `qa` and `compare`, with the fields anchor, q, a, why and trap {text, from}.
- **Style:** the plain style of `revision/resp/REWRITE.md`.
- **Tools:** the renderer is `revision/render.py`, fixes are applied with `revision/tox/apply_fixes.py`, and `revision/endo/build.py` is the wrapper.

**Standing rules:**
- Be direct.
- Teach the why.
- No mnemonics.
- Fact-check everything and decide the issues yourself, with no flags to Naven.
- Never use colour alone, because Naven is colourblind. Never put purple next to blue.
- Commit messages end with the session attribution lines.
- Keep secrets and the paid DocT library text out of the public repo.

**Don't repeat what other decks already hold.** Check them and point to them instead:
- **Cardio (C4, pump failure; C5, measuring the circulation):** cardiogenic shock, inotropes, mechanical support, PA catheter, cardiac output monitoring.
- **Infection (I1, bugs and drugs; I3, what the ICU gives the patient; I6, the immunocompromised host):** which antibiotic, de-escalation, duration, procalcitonin to stop, line infections.
- **Tox T12:** hyperthermic syndromes.
- **Endo E1-09:** CIRCI and adrenal crisis. Here, cover only steroids in septic shock.

**Data and where it lives:**
- **Real NEET recall maps:** project docs `claude/NEET2024_Recall_Map.csv` and `claude/NEET2025_Recall_Map.csv`. Use the rows with system Sepsis or Shock, plus related Resus rows. Sepsis is a top real-NEET system.
- **Question library:** Google Drive › `My Drive › Trace › patterns › library.json.gz`, file id `1N07ojCHdwjBa4GEVu4IWvShdFr8conC7`.
  - It holds 3,462 DocT questions from every GT, mock and topic module, including GTs Naven never sat.
  - `cohort_pct` 0 means missing.
- **Naven's and HT's answers:** same folder, `attempts.json`, file id `1nl2hvw_VUY6wyqAZgizayoNeWScOv36s`. It has 750 rows from five papers.
  - Codes: `r` right, `rg` right but guessed, `r?` right with no guess mark saved, `w` wrong, `wg` wrong and guessed, `b` blank.
  - **GT9 holds HT's answers only.**
  - Join to the library by normalised stem: lowercase, letters and digits only, first 160 characters.
- **Existing card text to pull from, not to use as the frame:** the main Trace decks SEP01A–E and HEMO04 (fluid responsiveness), in Drive › `Trace › decks › <CODE> › cards.jsonl`. The DocT-to-card map is `data/qmap.json` in the repo.

**Step 1: analysis only. Keep it under an hour.**
- Gather every sepsis and shock question from the three sources.
- Group them by concept, question-first. Likely clusters (keep only what the data supports):
  - Sepsis-3 definitions, SOFA and qSOFA
  - the hour-1 bundle and antibiotic timing
  - lactate and its clearance, ScvO2, the CO2 gap, capillary refill
  - fluids: how much, balanced vs saline, albumin, fluid responsiveness and the passive leg raise, de-resuscitation
  - vasopressors: norepinephrine first, then vasopressin, adrenaline, angiotensin II, methylene blue; MAP targets (SEPSISPAM, 65 trial)
  - steroids in septic shock
  - shock types by haemodynamic profile
  - haemorrhagic shock classes and permissive hypotension
  - anaphylaxis
  - neurogenic shock
  - source control
  - adjuncts that failed (vitamin C, polymyxin B haemoperfusion, early goal-directed therapy trials)
  - the key trials
- For each cluster, show:
  - real NEET count
  - library count
  - Naven's and HT's record
  - the wrong options they picked
  - a proposed card count
- Rank by real NEET first, then by how often the question repeats.
- Then **stop and wait for Naven's in/out decision.**

**Step 2: after Naven chooses.**
- **Size:** about 25 to 35 cards, split into sections.
- **Real NEET items:** every one in a chosen cluster appears as a bolded line or a trap.
- **Traps:** prefer Naven's real wrong or guessed picks, and cite HT for GT9.
- **Length:** keep each answer under about 1,600 characters, and split a card rather than cram it.
- **Exam keys:** where a key conflicts with current guidance (Surviving Sepsis Campaign 2021 and later updates), write "the exam keys X; current guidance says Y".
- **Checks:** run an independent fact-check, then the blind replay.
- **Render:**
  - Section codes **V1, V2 …**, cover V0.
  - Pick a colour none of the decks use: yellow, green, navy, crimson, brown, orange, slate grey, olive, teal, and dark magenta (taken by Special topics). Coral or salmon would work.
  - The section number and name are printed on every page.
- **Finish:**
  - Commit and push to `tools/hy/revision/sepsis/`.
  - Add a `sepsis` preset to `test/timer/index.html`, then to `timer/index.html`, with a CHANGELOG T-entry.
  - Send Naven the PDF.
