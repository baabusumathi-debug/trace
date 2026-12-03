# Writer brief — HY Infection deck, section 3 "What the ICU gives the patient"

## Who it is for
Naven and HT, two final-year anaesthesia residents, sit NEET-SS DM Critical Care on 11 Dec 2026 (150 MCQs, +4/−1). They read this deck as a PDF (HT) and in their card app (Naven), at about 7–8 minutes per card. It must work for someone **meeting the topic fresh**. No term may be used before it is built, and nobody should need to look anything up or ask an AI to understand a card.

This is section 3 of one complete infection high-yield deck (I1–I7, about 110–115 cards in all). The approved reference for voice, card shapes, trap style and density is the neuro deck's section 1: read /home/claude/trace/tools/hy/neuro/N1/final_nmd_trim.json first and match it. **Then read the finished sections 1 and 2 of this deck, /home/claude/hyinf/I1/final.json and /home/claude/hyinf/I2/final.json, in full.** You may use every term they build: bug families, β-lactam ladder, time-dependent killing, augmented renal clearance, de-escalation, durations (I1 BD-23), ESBL/AmpC/carbapenemases, CRE, CRAB, DTR Pseudomonas, MRSA and VRE maps. Do not re-teach them; point back in a `why` line when useful. Do not contradict them. If I2/final.json is not there yet when you start, wait a few minutes and check again; it is being finished.

**This is the highest-yield section of the deck:** real NEET-SS asked 10 of its 30 infection questions here. Budget **about 18–20 cards**, but coverage beats the budget: every in-scope library and GT question must stay answerable. If you run over, mark the lower-yield cards `"plus": true` rather than cutting coverage. Keep a cut list of what you leave out and why.

**Assume the reader has no structure for this topic**, whatever the papers show. Build **mechanism → rules → look-alike pairs last**. The pairs test the structure; they do not replace it. Pairs for this section: **what the 2022 SHEA VAP bundle dropped vs kept** (Naven and HT both picked "limiting antibiotics" when the answer was routine chlorhexidine mouthwash, which is no longer recommended); **CLABSI vs colonisation vs contamination**, read with differential time to positivity; **C. difficile: soap and water vs alcohol rub** and **oral vs IV fidaxomicin/vancomycin** (IV fidaxomicin does not exist; IV vancomycin does not reach the colon).

## Why this section exists (put this, in your words, on the section divider)
- Real NEET asked **10** items here, the most of any section. 2024: C. difficile control with soap-and-water handwashing; chlorhexidine-alcohol as the best skin antiseptic. 2025: the 2022 VAP prevention bundle; the C. difficile drug of choice (with an IV fidaxomicin trap); CoNS as the commonest CLABSI organism; subclavian as the least-infected central line site; susceptible Pseudomonas VAP → meropenem, keeping colistin in reserve; no PEP after an HCV needlestick; electronic hand-hygiene monitoring; MSSA bacteraemia ≥14 days.
- Library: 73 questions (VAP 33, lines 24, C. difficile 9, infection control 7). The most repeated: CRBSI diagnosed by differential time to positivity (4); late-onset VAP → MRSA + antipseudomonal cover (3); acquired colonisation as the source of secondary endogenous infection (3).
- Both readers lost **routine chlorhexidine oral care is no longer recommended** (GT8). HT got Pseudomonas CRBSI duration wrong (GT9). Most of the rest they got right only by guessing: MSSA CRBSI duration, antibiotic lock salvage, subglottic drainage, fulminant C. difficile, biofilm.

## Inputs (all in /home/claude/hyinf/I3/)
- `questions.json`: 73 questions. Library questions `I3-Lnnn` and GT questions `I3-Gnnn`, each with stem, options, key, cohort % right, DocT's explanation, source, `concept`, `concept_count` and `shape`. `your_result` holds Naven's and HT's results on GT questions; "guessed" means they got it by guessing. **A cohort of 0 means the cohort % is unknown, not 0% right.** Write "cohort % not available".
- `cards.json`: the existing cards from Naven's Marrow-based decks (CCM02 CLABSI, CCM03 VAP, CCM11 C. difficile, D05C IC-54), with `chips` = which banks asked each card. Reuse their content, but write new cards; do not copy them.
- `real_neet.json`: the 10 real NEET items above.

## What goes in
1. **The floor:** all 10 real NEET items plus their close neighbours and mimics, as crisp facts:
   - skin antiseptics: chlorhexidine-alcohol vs povidone-iodine vs chlorhexidine alone;
   - line sites: subclavian < jugular < femoral for infection, with the thrombosis and pneumothorax trade-offs;
   - CLABSI organisms by frequency;
   - the 2022 SHEA/IDSA/APIC VAP prevention compendium: what is essential, what is additional, and what is no longer recommended;
   - C. difficile treatment by severity: first episode, fulminant, recurrence, and why each route;
   - needlestick PEP: HBV by vaccine status, HIV, HCV none (follow-up testing only);
   - hand-hygiene monitoring;
   - Staph aureus bacteraemia duration and work-up (I1 BD-23 has the bare numbers; here build the why and the line-removal rules).
2. **The breadth**, as decision rules:
   - **Foundation: how a device becomes an infection.** Biofilm; extraluminal route early (skin) vs intraluminal route later (hub); colonisation of the gut and oropharynx → aspiration past the cuff; why biofilm makes antibiotics fail and lines must come out.
   - **CLABSI/CRBSI:** definitions; differential time to positivity (≥2 h) and quantitative cultures; when to remove vs salvage with an antibiotic lock (CoNS, tunnelled line); always-remove organisms (S. aureus, Pseudomonas, Candida, mycobacteria); durations by organism (CoNS, MSSA ≥14 d, Pseudomonas 7–14 d per IDSA 2009, Candida); prevention bundle.
   - **VAP:** definition (≥48 h after intubation); diagnosis (clinical + culture, no CPIS, quantitative cultures optional); early vs late onset and empirical cover by MDR risk (link to I2's MDR risk factors); susceptible Pseudomonas → a β-lactam, not colistin; 7-day course; prevention (head of bed raised, subglottic drainage, cuff pressure 20–30 cmH₂O, daily sedation interruption and SBT, toothbrushing; heat-moisture exchanger; SDD components and status; early aspiration pneumonia in coma).
   - **CAUTI and candiduria:** treat only symptomatic infection; remove or change the catheter; fluconazole for symptomatic candiduria. Keep the candiduria vs candidaemia pair for I5, but mention it here if a question needs it.
   - **C. difficile:** risk; diagnosis (two-step: GDH/toxin, PCR); first-line fidaxomicin or oral vancomycin (IDSA/SHEA 2021); fulminant: oral/rectal vancomycin + IV metronidazole; recurrence (fidaxomicin, bezlotoxumab, FMT); infection control (contact precautions, soap and water, because alcohol does not kill spores).
   - **Infection prevention:** hand-hygiene moments, electronic monitoring, contact and isolation precautions, needlestick PEP.
3. Every in-scope question in `questions.json` must be answerable from this section; report which card answers each in `coverage`. A question fully answered by an I1 or I2 card may point to that card id. Questions that belong elsewhere go in `coverage` as "out of scope (Ix: …)".

## Shape of the section
- Suggested blocks (change them if a better arc appears):
  1. **How a device becomes an infection** (foundation)
  2. **Lines: CLABSI** (site and antiseptic, organisms, diagnosis, remove vs salvage, durations)
  3. **The ventilator: VAP** (diagnosis, empirical cover, duration, prevention bundle)
  4. **Catheters and candiduria** (plus where thin)
  5. **C. difficile**
  6. **Hands and needles** (infection control, PEP)
  7. **Look-alikes** (last)
- Each block opens with a foundation card where it needs one: the mechanism in 3–5 plain lines plus the click sentence. Later cards' `why` lines tie back to it. One foundation may serve two blocks.
- This is a **staircase**: blocks run in teaching order, and so do the cards inside each block. Mark lower-yield cards `"plus": true`.
- One chunk = one card; never split a table or ladder into many cards.
- Density cap: no card denser than the densest neuro card (about 1,050 characters of answer JSON). Tables ≤ 6 rows × 4 columns of short cells.

## The kind of information decides the form
| Information | Card type | Shown as |
|---|---|---|
| A single fact or number | `qa` | one answer line with its reason |
| Things that get confused | `compare` | a side-by-side table: what they share first, then the differences |
| An escalation or sequence | `ladder` | numbered steps, top to bottom |
| "Which one when" (bug → drug, drug → trap) | `ifthen` | if → then rows |
| Location | `map` | stations along a path (the renderer draws them as a chain) |
| Mechanism to build first | `foundation` | 3–5 lines + the click sentence |

No visual where the information has no shape. Here the forms are mostly if-then rows (which organism → remove or salvage; which severity → which C. difficile regimen), ladders (bundles, time-courses) and compare tables for the look-alike pairs.

## Card rules (from Naven's standing rules)
- Stems are simple and quick to parse. Every part of the answer must be asked for by the stem; set multi-part stems as lettered lines `a …`, `b …`. No clinical vignettes in stems; ask the testable axis.
- Answer lines are short; bold the key word with `**…**`. A `qa` answer is at most about 90 words.
- `why`: one or two plain lines, cause → effect, tied to the block's foundation.
- `trap`: `{text, from}`. `text` is the wrong option that caught people and why it is wrong. `from` cites the real question: the source + cohort % (+ "Naven guessed it", "HT got it wrong" etc. from `your_result`), e.g. "DocT GT8 Q143 · both of you picked limiting antibiotics". Give a trap only where a real question shows it; otherwise `null`. **Never invent an option split** ("most chose X"); the data holds only % right.
- **Real NEET = only the items in real_neet.json.** "NEET-SS Critical Care Group 2025 Recall" and "2025 Recall" in sources are **DocT papers**, not the real exam.
- **No mnemonics, memory tricks, stories or acronym hooks.** Naven writes his own hook in a blank box.
- **Current answers:** use current guidance: IDSA 2009 CRBSI guideline, SHEA/IDSA/APIC 2022 compendium (CLABSI and VAP prevention), IDSA/ATS 2016 HAP/VAP, IDSA/SHEA 2021 C. difficile focused update, CDC/WHO needlestick PEP (US PHS 2013 HIV PEP, CDC 2018 HBV, CDC 2020 HCV), WHO hand hygiene, and standard texts. Where a bank's key differs from current evidence, teach the current answer and name the bank key so they still recognise it ("DocT keys X; current guidance is Y because …"). Decide every such issue yourself; leave no flags for the reader.
- Plain words. Sentences under 25 words. No asides.
- The section should feel written for these two: the divider says why it is here and where they lost marks.

## Output
Write `/home/claude/hyinf/I3/draft.json` and validate it with `python3 -c "import json; json.load(open('draft.json'))"`:
```json
{
 "section": {"code": "I3", "title": "What the ICU gives the patient", "why_here": "2–3 lines", "inside": ["block titles"], "facts_line": "e.g. 73 DocT questions · 10 real NEET (2024–25)"},
 "blocks": [
  {"title": "How a device becomes an infection", "cards": [
    {"id": "IU-01", "type": "foundation", "verb": "BUILD", "title": "short heading", "q": "stem",
     "a": ["line", "line"], "click": "the one sentence", "why": null, "trap": null, "plus": false}
  ]}
 ],
 "coverage": {"I3-L001": "IU-04", "I3-G010": "IU-12", "I3-L050": "RS-05 (I2)"},
 "cut": ["what you left out and why"],
 "notes": "anything the checker should know (bank keys you overruled and why, out-of-scope question ids)"
}
```
Card ids use the prefix `IU-`. Verbs: MAP, COMPARE, DISCRIMINATE, ROUTE, BUILD, TRACE, DECIDE. Answer field by type: `qa`/`foundation` → `a` is a list of lines (`a …` lettered lines match the stem's parts); `compare` → `a` is {"cols": ["", "A", "B"], "same": "what they share", "rows": [["feature", "…", "…"]]}; `ladder` → `a` is {"steps": ["…"]}; `ifthen` → `a` is {"rows": [["if …", "then …"]]}; `map` → `a` is {"stations": [{"name": "…", "features": "…"}]}.
