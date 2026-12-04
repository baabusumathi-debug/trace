# Handoff — HY Infection deck (4 Dec 2026)

You are taking over the **HY Infection deck** for Naven (and his study partner HT). This document is everything the previous chat knew. Read it fully before doing anything. The goal is that your writers produce cards indistinguishable from the approved HY Neuro deck.

---

## 0. Start here (first 10 minutes)

1. Clone/pull the repo `baabusumathi-debug/trace` (branch `main`). Everything you need is in `tools/hy/`:
   - `tools/hy/infection/` — this handoff, the evidence data, `build_inputs.py`.
   - `tools/hy/neuro/` — the finished neuro deck: `render.py` (the renderer, already extended for infection), `assemble.py`, `apply_fixes.py`, every section's `BRIEF*.md`, drafts, fact-checks, replays, finals, and `HY_Neuro_Deck.pdf`.
2. Open the evidence doc: **[Infection HY deck — evidence analysis](https://claude.ai/artifact/8kuYU1GfWeU6kZk5WzzV33)** (a Claude Doc). It is the source of truth for weights and the section plan.
3. Look at 3–4 cards of `tools/hy/neuro/N1/final_nmd_trim.json` and pages of `HY_Neuro_Deck.pdf` so you know the target look and voice.
4. Ask Naven the **three open decisions** (§6) in one message, then start section I1.

---

## 1. Who and what

- **Naven**: final-year MD Anaesthesiology resident (IMS BHU). **HT**: his study partner. Both sit **NEET-SS DM Critical Care on 11 Dec 2026** (150 MCQs, +4/−1 negative marking).
- They study these HY decks together on one laptop, about **7–8 minutes per card** (not 3). HT reads the PDF; Naven may also use it in his card app (Trace).
- This deck is one of the last-10-days HY decks (neuro done; infection now; shock-sepsis and biostats later). **CNS infection is NOT in this deck** — it is already section N2 of the neuro deck.

## 2. Naven's standing rules (never break)

- **Never colour alone** (he is colourblind): every section always prints its number and name; any colour-coded thing also has a symbol or label.
- **No mnemonics, memory tricks, stories or acronym hooks** in cards. He writes his own hook in the blank dashed box. Old pages' "tricks" are rewritten as plain reasons.
- **Fact-check before anything enters a card. Decide fact-check issues yourself; never send him flags.** Where a bank key differs from current evidence, teach the current answer and name the bank key ("DocT keys X; current guidance is Y because…").
- **Be direct, one thing at a time, teach the why.**
- **Credits matter:** big writing and checking jobs go to separate agents (writer and fact-checker on the strongest model, "fable"; replay/classify/format on the regular model, "sonnet"). Keep the main chat light. If an agent hits a usage limit, wait for the reset and **resume it with SendMessage** (its work is saved) — do not respawn.
- **Test first, then live** applies to the Trace app, not to these PDFs. Don't touch `/pages` or `js/ink.js`. Commit messages end with the session attribution lines.

## 3. What the evidence says (details in the evidence doc)

- **Real NEET-SS asked 30 infection questions** (2024: 9; Dec 2025: 21 ≈ 1 in 8 of the paper). Expect ~18 on the day. List: `tools/hy/infection/real_neet.json` (year, item, topic). They are **ICU-side one-liners**: immunocompromised 6, fungal 5, lines 4, drugs 3, resistance 3, pneumonia 3, VAP 2, C. diff 2, IPC 2, **tropical 0, site infections 0**.
- **Naven** (1 Dec mock, GT7, GT8): 51 infection Qs → 13 right-known, 22 right-guessed, 10 wrong-guessed, 4 wrong-sure, 2 blank. **HT** (GT9, GT7, GT8): 40 → 10 / 17 / 6 / 4 / 3. Score ~68% but only ~25% known.
- **Wrong answers were the neighbour option** (right family, wrong member) → look-alike pair cards. The pairs actually picked:

| Picked | Right | Pair to teach | Section |
|---|---|---|---|
| Clindamycin-primaquine | TMP-SMX | PJP first line vs alternative | I5 |
| Viridans strep | Enterococcus | Bug after TAVI / early prosthetic valve | I7 |
| Staph aureus | Fusobacterium | Lemierre by organism | I7 |
| Levofloxacin | Ciprofloxacin | Which quinolone for Pseudomonas | I1 |
| Caspofungin | Fluconazole | Candida in urine vs blood | I5 |
| Echinocandin → fluconazole | Amphotericin → azole | Severe endemic mycosis vs Candida | I5 |
| Absent spleen | Terminal complement block | Asplenia vs complement (eculizumab) vs CGD | I6 |
| Limiting antibiotics | Routine chlorhexidine mouthwash | What the 2022 VAP bundle dropped | I3 |
| Profound neutropenia | Toxin-mediated disease | Staph vs strep toxic shock | I7 |
| 10 days | 6 weeks | Enterococcal prosthetic-valve IE duration | I7 |
| Pulmonary hypertension | IE | IVDU right-sided endocarditis signs | I7 |
| Clindamycin alone | Ampicillin-sulbactam | Dog bite | I7 |

- **Library is a long tail:** 307 DocT infection questions (non-CNS) carry ~296 distinct tested points; only ~48–50 repeat. So cards must be **rules that generate answers** (bug→drug, drug→trap, enzyme→drug, the four questions), not one card per fact.
- **Question shapes:** which-drug 38%, single fact 25%, diagnose (organism/sign/test) 18%, then mechanism, all-except, numbers, trial. → main forms are bug-to-drug tables and if-then rows.
- **Repeated library points** (examples): aspergillosis→voriconazole (6), emphysematous pyelonephritis (6), PJP→TMP-SMX (8), mucor→debridement + liposomal AmB (4), CRBSI by differential time to positivity (4), Lemierre, CMV in transplant→ganciclovir, late VAP cover, candiduria, severe CAP regimen, necrotising fasciitis, SBP, dengue fluids, MSSA bacteraemia 14 days, NDM→ceftazidime-avibactam + aztreonam, daptomycin & surfactant, vancomycin infusion reaction, subclavian line.

## 4. Agreed build principles (from the neuro deck + today)

1. **Floor:** every real-NEET item in the section, plus close neighbours and mimics, as crisp facts.
2. **Breadth:** what the library keeps asking, ranked by `concept_count`, as decision rules.
3. **Coverage beats the cap.** Every in-scope library/GT question must be answerable — **except section I7** (site + tropical), where the real exam asked nothing: there cover the repeated concepts and every GT question Naven/HT lost or guessed; single-ask long-tail facts may go to the cut list.
4. **Cut list per section**; cut items return as add-on cards if a later paper asks them. Lower-yield cards get `"plus": true` (rendered "+ plus"; skip when behind).
5. **The kind of information decides the form** (no forced visuals): single fact → `qa` line + reason; confusables → `compare` table (shared features first, then differences); escalation → `ladder`; which-when → `ifthen` rows; location → `map`; grading/time-course → ladder/scale.
6. **Understanding comes from the deck itself**, for someone meeting it fresh. Each block opens with a `foundation` card (mechanism in 3–5 plain lines + the one "click" sentence); every later card's `why` ties back to it. No term used before it is built.
7. **NEW for infection — the build-up (agreed 4 Dec):** **assume no structure in either reader**, whatever the papers show (a near-miss may only mean the word felt familiar). Each section goes **mechanism → rules → look-alike pairs last**, as a test of the structure, not a replacement for it. The GT data decides only *what goes in and its weight*, never how much they already know. This adds ~10–15 building cards.
8. **It's a staircase:** I1 and I2 are the foundations every later section uses; write and read them first. Later cards may assume I1/I2 terms.
9. The deck should feel **written for these two**: the cover and each divider say why the section is there and where they lost marks.
10. Trim without cramming: no card denser than the densest neuro card (~1,050 characters of answer JSON); `qa` answers ≤ ~90 words; tables ≤ 6 rows × 4 columns of short cells.

## 5. The deck plan (≈110–115 cards)

| Code | Section | Opens with (foundation) | Holds | Cards ≈ | Real NEET | Library+GT Qs |
|---|---|---|---|---|---|---|
| I1 | Bugs and drugs | Six bug families (where they live, how each resists); where each drug hits and how it kills → how it is dosed | Born-resistant pairs · cephalosporin seesaw/penicillin ladder · drug fingerprints (linezolid platelets & serotonin, vancomycin infusion reaction & AUC, daptomycin–surfactant, imipenem seizures, quinolones–myasthenia/QT, ceftriaxone haemolysis/calcium, aminoglycoside once daily) · renal: which need no change (moxifloxacin, linezolid, ceftriaxone, doxy…) · augmented renal clearance → extended infusion · stewardship components, de-escalation, procalcitonin, durations · cipro vs levo for Pseudomonas | 16–18 | 3 | 45 |
| I2 | Resistance to drug | The enzyme table (ESBL, AmpC, KPC, NDM, OXA-48) | ESBL → carbapenem (MERINO) · AmpC organisms → cefepime · KPC → ceftazidime-avibactam/meropenem-vaborbactam · NDM → ceftazidime-avibactam + aztreonam or cefiderocol · OXA-48 · CRAB → sulbactam-durlobactam/high-dose amp-sulbactam, cefiderocol · DTR Pseudomonas → ceftolozane-tazobactam/cefiderocol · Steno → TMP-SMX · MRSA map (vanco; linezolid lungs/platelets; dapto not lung; ceftaroline) · VRE (VanA/VanB → linezolid/dapto) | 12–14 | 3 | 21 |
| I3 | What the ICU gives the patient | How a device becomes an infection (biofilm, route in) | CLABSI: CoNS commonest, subclavian least, chlorhexidine-alcohol, differential time to positivity, lock salvage, durations by organism (MSSA ≥14 d, Pseudomonas 7 d…), always-remove list · VAP: definition (≥48 h), diagnosis (no CPIS), early vs late empirical cover, susceptible Pseudomonas → β-lactam not colistin, 7-day course, 2022 bundle (no routine CHG mouthwash; subglottic drainage, HOB, toothbrushing, cuff 20–30) · CAUTI and candiduria · C. difficile (soap and water; fidaxomicin/oral vanco; IV fidaxomicin trap; fulminant regimen) · hand hygiene, needlestick PEP (HBV, HIV, HCV none) | 18–20 | 10 | 73 |
| I4 | Pneumonia from outside | Severity decides the regimen | CURB-65 (admit) vs ATS/IDSA major/minor (ICU) · severe CAP: β-lactam + macrolide; add MRSA/Pseudomonas only with risk · stop at 5 days if improving · steroids in severe CAP (CAPE COD) · influenza → oseltamivir early · aspiration pneumonia vs pneumonitis · empyema/lung abscess | 8–10 | 3 | 22 |
| I5 | Fungi | Yeast vs mould (where it comes from, which drug class) | Candida: colonisation vs invasive, candidaemia → echinocandin, remove line, eye exam; candiduria → remove catheter, fluconazole; C. auris · Aspergillus: host, halo vs air-crescent, galactomannan (BAL > serum), voriconazole · Mucor: black eschar, DKA, debridement + liposomal AmB (not vori) · PJP: ground glass, TMP-SMX + steroids if PaO2 <70; clinda-primaquine 2nd line · Cryptococcus lung · endemic mycoses → AmB then azole · β-D-glucan/galactomannan false positives | 14–16 | 5 | 47 |
| I6 | The immunocompromised host | Which defence is missing predicts the bug (neutrophils / T cells / antibody-spleen / complement) | Febrile neutropenia (definition, antipseudomonal β-lactam within 1 h, cultures first and why, day 4–7 add antifungal) · transplant timeline (<1 mo, 1–6 mo, >6 mo; CMV commonest after liver Tx → ganciclovir) · HIV by CD4 (prophylaxis thresholds, IRIS, toxoplasma) · asplenia vs complement/eculizumab vs CGD · lung-transplant contraindications · oncology ICU respiratory failure = pneumonia | 12–14 | 6 | 32 |
| I7 | Infections by site, and tropical fevers | The four questions for every infected patient: is it real → which site and host → which bug and resistance → which drug, dose, duration (+ take out the source) | Endocarditis (bug by setting incl. TAVI/early PVE enterococcus, IVDU right-sided, TEE indications, durations, surgery indications) · necrotising soft tissue (LRINEC, debridement, clindamycin, Vibrio seawater, Fournier/SGLT2) · toxic shock staph vs strep · abdomen (SBP PMN >250, ceftriaxone + metronidazole) · emphysematous pyelonephritis · Lemierre · bites · one tropical table (malaria severe criteria/artesunate, dengue phases & fluids, leptospirosis, scrub typhus doxycycline, typhoid, melioidosis) | 18–20 | 0 | 134 |

Pairs from §3 go at the **end** of their section (a `compare` or `ifthen` card per pair, or a small "look-alikes" card grouping 2–3 pairs).

## 6. Open decisions — ask Naven once, then proceed

1. **Colour:** proposed **shades of green** (already in `render.py` as `I0`–`I7`). Section number + name always printed.
2. **Site infections and tropical fevers kept short** (rules + one table) because the real exam asked them zero times — confirm.
3. **Order:** start writing **I1**, then **I3** (highest real yield), then I2, I5, I6, I4, I7. (Reading order in the PDF stays I1→I7.)
4. (Already agreed) ~110–115 cards, coverage beats cap.

If he doesn't answer and says "proceed", take the proposals.

**Decided 4 Dec (02:00–02:20), supersedes the proposals above:**
1. Colour: **deep green and teal**, alternating by section (palette in `tools/hy/infection/render.py`; I0 cover deep green-teal, I1 green, I2 teal, I3 emerald, I4 petrol teal, I5 forest, I6 dark teal, I7 pine). Section number and name always printed.
2. I7 is **neither short nor extended**: about 24–28 cards. For each site/tropical topic ask "if NEET asked this, what would the ICU-side question be?" and cover that, plus every GT question Naven/HT lost or guessed, plus repeated concepts. Single-ask facts that would never become an ICU one-liner go to the cut list.
3. Write order = **topic order I1 → I7** (Naven: "go in order of the topics itself, not weightage"). It also keeps the staircase honest: I3 uses I2's terms.
4. No TU-IE deck exists on Drive; I7 endocarditis cards must be written from the questions and current guidance (AHA 2015, ESC 2023).

## 7. Pipeline per section (exactly what built neuro)

Working dir suggestion: `/home/claude/hyinf/` (copy `render.py`, `apply_fixes.py` there from `tools/hy/neuro/`).

**7.1 Inputs.** `python3 tools/hy/infection/build_inputs.py /home/claude/hyinf` → `I1..I7/questions.json` (library questions `Ix-Lnnn` and GT questions `Ix-Gnnn` with `your_result` for Naven/HT, `concept`, `concept_count`, `shape`, cohort %, DocT explanation) and `Ix/real_neet.json`.
Then build `Ix/cards.json` from the existing decks (Marrow-derived, built by Naven). Card text lives in Drive: `My Drive › Trace › decks › <DECK> › cards.jsonl` (Trace folder id `1e_lx6kl_MhG4aOracgTr_HG3NUp7OsYs`); older copies named `<DECK> cards.jsonl.txt` (prefer `.v2` if present) are in folder `1BJJ0EiEDbetLevJpe9Fh0D5z2MA8N_-m`. Card fields: `deck, code, no, section, q, a, why, watch, hook`. Source decks:
- I1: SEP01D (SEP-43..45 stewardship/PCT/duration), CCM07 (MIC), HAEM02 PLT-03, CCM06 MDR-24..27 (dosing)
- I2: CCM06 (MDR-01..35), D04B CAP-38
- I3: CCM02 (CLABSI), CCM03 (VAP), CCM11 (CDI), D05C IC-54
- I4: D04A, D04B (CAP)
- I5: D05B (PCP & Aspergillosis), D05C IC-58/59, CCM08 CNS-15 (crypto)
- I6: D05A, D05C (CMV & FN)
- I7: TU-IE (if present), CCM09 (lepto/rickettsia), CCM10 (dengue), SEP01B SEP-13 (urosepsis)
Include `real_neet` in cards.json as in neuro (`{"cards":[…], "real_neet":[…]}`). Bank-line counts per card are in `data/qbank.json` (`cards[<DECK>|<CODE>].chips`: marrow/doct/gt/recall).

**7.2 Brief.** Write `Ix/BRIEF.md` from the template `tools/hy/neuro/N2/BRIEF_N2.md` (copy its structure verbatim: Who it is for → Why this section exists → Inputs → What goes in → Shape of the section → The kind of information decides the form → Card rules → Output schema). Change: deck name "HY Infection", section code/title/budget, id prefix (I1 `BD-`, I2 `RS-`, I3 `IC-` is taken by old decks so use `IU-`, I4 `PN-`, I5 `FG-`, I6 `IM-`, I7 `ST-` is taken by neuro stroke so use `SI-`), the "why" bullets (use §3/§5 numbers and the section's real items and losses), scope (§5 row), suggested blocks, and add these lines:
- "Assume the reader has no structure for this topic. Build mechanism → rules → look-alike pairs last (pairs: …list from §3)."
- "From section 2 on: you may use terms built in I1/I2 (read `/home/claude/hyinf/I1/final.json`)."
- "Trap `from` = source + cohort % (+ 'Naven guessed it' etc. from `your_result`). Never invent an option split ('most chose X') — the data has only % right."
- "Real NEET = only the items in real_neet.json. 'NEET-SS Critical Care Group 2025 Recall' and '2025 Recall' in sources are **DocT papers**, not the real exam."
- Current guidance to use: IDSA 2024/2026 AMR guidance, IDSA/ATS 2016 HAP/VAP, SHEA 2022 VAP & CLABSI prevention, IDSA 2009 CRBSI, IDSA/SHEA 2021 C. difficile, ATS/IDSA 2019 CAP (+ CAPE COD 2023), IDSA 2016 candidiasis & aspergillosis, ECIL/ESCMID FN, AHA 2015 & ESC 2023 IE, SSC 2021/2026 where relevant, WHO malaria 2024, WHO/NVBDCP dengue.

**7.3 Writer (fable, background).** Prompt used for every neuro section:
> "You are the writer for a medical exam high-yield flashcard deck. Read /home/claude/hyinf/Ix/BRIEF.md carefully and follow it exactly. First read the approved neuro section 1 at <path>/tools/hy/neuro/N1/final_nmd_trim.json to match its voice, card shapes, trap style ({text, from} objects) and density. Inputs are in /home/claude/hyinf/Ix/ (questions.json, cards.json, real_neet.json). Read every in-scope question in full and every card before writing. Write /home/claude/hyinf/Ix/draft.json in the brief's schema and validate it parses with python3 json.load. Do not render anything. Reply with: card count by type, blocks, out-of-scope question ids (count if many), in-scope questions you could not cover, bank keys overruled or qualified, and the cut list."
Expect writers to overshoot the budget (neuro: 13→18, 9→17). Accept if density holds; ask for "+ plus" marks instead of cutting coverage.

**7.4 Fact-check (fable, background, independent).** Template:
> "You are an independent medical fact-checker for a NEET-SS DM Critical Care (India, exam 11 Dec 2026, MCQ) high-yield flashcard section on <topic>. You did not write it. Read /home/claude/hyinf/Ix/draft.json in full (every card: q, a, why, trap, click, plus notes and cut) and the brief BRIEF.md. Sources: questions.json, cards.json, real_neet.json. Verify hardest: <the section's doses, thresholds, drug choices, durations, guideline years; every bank key the writer overruled or qualified>. Remove any 'real NEET' claim not in real_neet.json. Also check: each trap 'from' matches its question's source and cohort %; no answer goes beyond its stem; no term used before it is built; no mnemonics. Decide each issue yourself. Write /home/claude/hyinf/Ix/factcheck.json: {"verdict","fixes":[{"card","field","find","replace","severity":"error|outdated|unclear|style","source","reason"}],"ok_cards","notes"}; 'find' is an exact substring of the field text (structured answers: of json.dumps(field, ensure_ascii=False)); use card "SECTION" with field section.facts_line / section.why_here for divider text; nested fields like trap.text are allowed. Verify each find occurs exactly once and the file parses. Reply with fix counts by severity and the three most important."
Apply: `python3 apply_fixes.py Ix/draft.json Ix/factcheck.json Ix/final.json` (prints "applied n of m" and any NOT APPLIED — fix those by hand).

**7.5 Replay (sonnet, background, blind).** Build `replay_q.json` (in-scope ids from `final.json["coverage"]` whose value isn't "out of scope"; fields id, stem, options — **no key**) and `replay_keys.json`. Prompt:
> "You are testing whether a flashcard section is enough to answer exam questions. Read /home/claude/hyinf/Ix/final.json (all cards: q, a, why, trap, click). Then answer each MCQ in /home/claude/hyinf/Ix/replay_q.json using ONLY what the cards teach, not your own knowledge. For each question record the option letter the cards lead you to, the card id(s) that gave it, and status "pass" if the cards clearly decide it, "weak" if you had to infer, "gap" if the cards don't cover it (then say what is missing in 'gap'). Do not open any other files. Write replay_raw.json as {"results":[{"id","picked","answered_by":[],"status","gap"}]} and verify it parses. Reply with counts by status."
Grade against the keys with a short script; for every miss decide: out-of-scope (fine), image-only (fine), flawed bank key the card already names (fine), or a real gap → add one line to the right card yourself (small JSON edit) and note it. Neuro results for reference: 34/34, 41/42, 63/64, 65/68, 62/63.

**7.6 Render.** `render.py` usage: `python3 render.py deck.json out.pdf`, where `deck.json = {"deck": {"title","short","lead","sections":[[title, facts_line]],"how":[…],"cover_code":"I0"}, "sections":[<final.json>,…]}`. Infection settings: `"title": "Infection High Yield"`, `"short": "HY Infection"`, `"cover_code": "I0"`; section codes `I1`…`I7` pick the green shades automatically; footer reads "HY Infection · Section n · <title>". Fonts: Poppins at `/usr/share/fonts/truetype/google-fonts/`, DejaVu at `/usr/share/fonts/truetype/dejavu/` (present in the standard container; if missing, install `fonts-dejavu` and fetch Poppins from Google Fonts via pip-accessible mirrors or ask). Card types supported: `foundation, qa, compare, ladder, ifthen, map`. The ⚠ glyph is drawn in DejaVu; tables size the first column to its longest word. Check pages visually after rendering: `pdftoppm -r 45 -png out.pdf p && montage p-*.png -tile 10x -geometry +3+3 sheet.png`, then Read the sheet; zoom into the densest pages at -r 90.
Assemble the whole deck by adapting `tools/hy/neuro/assemble.py` (change the `files` map to I1..I7 finals and the base deck block; it computes "n cards · facts_line" per section and the plus count).
Write a cover `lead` and `how` lines in the neuro style ("Infection is about 18 of the 150 questions on 11 December…"; "Sections 1 and 2 are the rules every later card uses: read them first."; "Cards marked "+ plus" are lower yield…"; "The dashed box on each answer is yours for your own hook.").

**7.7 Deliver and commit.** Send the section PDF to Naven with SendUserFile as each section finishes (he likes to see progress), then the full deck. Commit everything to `tools/hy/infection/` (`git -c push.negotiate=true push`), commit message ending with the session attribution lines.

## 8. Lessons from neuro (avoid these)

- Writers wrote "real NEET" for DocT's "2025 Recall" paper twice; the checker had to remove it. Put the rule in the brief.
- Writers invented option splits ("half chose X"); only % right exists. Rule in the brief.
- Writers sometimes used a term before it was built (e.g. "PE" for phenytoin equivalents) — checkers catch it; keep the rule.
- Old teaching vs current guideline (e.g. routine chlorhexidine mouthwash; MAP targets) — card teaches current, names the bank key so it is still recognised.
- A section's foundation card can serve two blocks; fine.
- Budgets: neuro planned 110 and landed at 149 (135 core + 14 plus). Tell Naven honestly when a section runs over; coverage wins.
- The 5-hour usage limit hit mid-run; resumed agents with SendMessage after the reset, no rework.

## 9. Files

| What | Where |
|---|---|
| This handoff | `tools/hy/infection/HANDOFF.md` (repo) and project doc `claude/Infection_HY_Handoff_4Dec.md` |
| Evidence doc | https://claude.ai/artifact/8kuYU1GfWeU6kZk5WzzV33 |
| Classified questions | `tools/hy/infection/merged.json` (`L`: 355 library infection Qs incl. CNS; `GG`: 78 GT infection Qs with Naven/HT results — codes `r`/`w`/`b` + `g` = guessed), `class_lib.json`, `class_gt.json`, `TAXONOMY.md` |
| Real NEET items | `tools/hy/infection/real_neet.json`; full recall maps in project docs `claude/NEET2024_Recall_Map.csv`, `claude/NEET2025_Recall_Map.csv` |
| Section inputs builder | `tools/hy/infection/build_inputs.py` |
| Renderer & tools | `tools/hy/neuro/render.py`, `apply_fixes.py`, `assemble.py` |
| Brief template | `tools/hy/neuro/N2/BRIEF_N2.md` (and N3–N8 `BRIEF.md`) |
| Voice/density reference | `tools/hy/neuro/N1/final_nmd_trim.json`, `tools/hy/neuro/HY_Neuro_Deck.pdf` |
| Naven's old infection pages (foundation content to reuse, minus tricks) | "Infection, level by level, with tricks" https://claude.ai/artifact/6gugCcyef9HRtaWDiTSrvc (levels L0–L2 → I1/I2 foundations); "Infection atlas, with tricks" https://claude.ai/artifact/T28UEnERDQWVhZD65548dJ (the four-questions frame → I7 opener) |
| Raw DocT library (if ever needed) | Naven's Mac `~/Downloads/trace_doct_*.json` (stage with the device bridge) |

## Status 4 Dec 2026, 09:40 IST: DECK COMPLETE
All seven sections final and assembled: `HY Infection.pdf` (153 cards, 135 core + 18 plus, 314 pages), `deck_all.json`, `assemble_inf.py`.
| Section | Cards | Blind replay vs keys |
|---|---|---|
| I1 Bugs and drugs | 25 | 44/45 (miss = DocT's wrong vanco-loading key) |
| I2 Resistance | 19 | 21/21 |
| I3 ICU-acquired | 27 | 71/72 (miss = DocT linezolid key for MRSA CRBSI) |
| I4 Pneumonia | 15 | 22/22 |
| I5 Fungi | 22 | 45/46 (miss = voriconazole item with no single answer) |
| I6 Immunocompromised | 18 | 31/31 |
| I7 Site & tropical | 27 | 120/121 (miss = garbled DocT TB-jaundice key); 6 single-ask Qs cut, 7 pointed to other decks |
Known data issue: Group GT 1 Dec Q70/Q71 records are shifted by one (Babesia vs Hunt and Hess); SI-21 trap cites the library copy only.
IDSA 2026 AMR update (Aug 2026) applied in I2 from summaries; KPC/OXA-48 order still on 2024 wording.
