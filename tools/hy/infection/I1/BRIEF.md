# Writer brief — HY Infection deck, section 1 "Bugs and drugs"

## Who it is for
Naven and HT, two final-year anaesthesia residents, sit NEET-SS DM Critical Care on 11 Dec 2026 (150 MCQs, +4/−1). They read this deck as a PDF (HT) and in their card app (Naven), at about 7–8 minutes per card. It must work for someone **meeting the topic fresh**. No term may be used before it is built, and nobody should need to look anything up or ask an AI to understand a card.

This is section 1 of one complete infection high-yield deck (I1–I7, about 110–115 cards in all). The approved reference for voice, card shapes, trap style and density is the neuro deck's section 1: read /home/claude/trace/tools/hy/neuro/N1/final_nmd_trim.json first and match it. This section gets **about 16–18 cards**, but coverage beats the budget: every in-scope library and GT question must stay answerable. If you run over, mark the lower-yield cards `"plus": true` rather than cutting coverage. Keep a cut list of what you leave out and why.

**This section is the foundation of the whole deck.** I2 (resistance), I3 (ICU-acquired infection), I4 (pneumonia), I5 (fungi), I6 (immunocompromised host) and I7 (site and tropical infection) will all use the terms you build here: bug families, where each drug class hits, time- vs concentration-dependent killing, volume of distribution, augmented renal clearance, de-escalation. Build them cleanly and name them consistently.

**Assume the reader has no structure for this topic**, whatever the papers show. Naven spent a lot of time on infection, turned little of it into marks and was never confident. HT has not studied infection. A near-miss or lucky guess on a GT may only mean a word felt familiar. Build **mechanism → rules → look-alike pairs last**. The pairs test the structure; they do not replace it. Pairs for this section: **ciprofloxacin vs levofloxacin for Pseudomonas** (Naven picked levofloxacin; ciprofloxacin is the most potent quinolone against Pseudomonas). Add other look-alike pairs only if the questions show them, for example imipenem vs meropenem for seizure risk, or linezolid vs vancomycin toxicities.

## Why this section exists (put this, in your words, on the section divider)
- Infection was about 1 in 8 questions on the real NEET-SS in Dec 2025 (21 of the paper); 30 across 2024–2025. Expect about 18 on 11 Dec.
- Real NEET asked three I1 items: **which is NOT a component of antimicrobial stewardship** (2024), **an antibiotic that needs no renal dose change: moxifloxacin** (2024), and **day-3 pneumonia with negative cultures and procalcitonin: de-escalate or stop** (2025).
- In recent GTs both readers lost or guessed drug-fingerprint questions. Naven picked levofloxacin over ciprofloxacin for Pseudomonas and guessed quinolones in myasthenia and gentamicin nephrotoxicity. HT got ceftriaxone haemolysis and "stop vancomycin when the MRSA nasal screen is negative" wrong, and guessed the rest: meropenem extended infusion, high-dose once-daily amikacin, daptomycin and surfactant, and the vancomycin infusion reaction.
- Across both readers' recent papers, about 68% of infection answers were right, but only about 25% were known. The rest were guesses.

## Inputs (all in /home/claude/hyinf/I1/)
- `questions.json`: 45 questions. Library questions `I1-Lnnn` and GT questions `I1-Gnnn`, each with stem, options, key, cohort % right, DocT's explanation, source, `concept`, `concept_count` (how often that concept recurs across the whole library) and `shape` (how it is asked). `your_result` holds Naven's and HT's result on GT questions; "guessed" means they got it by guessing. **GT9 questions show cohort 0: that means the cohort % is unknown, not 0% right.** Write "cohort % not available", never "0% right".
- `cards.json`: the existing cards from Naven's Marrow-based decks (SEP01D stewardship/PCT/duration, CCM07 antibiotics and MIC, HAEM02 PLT-03, CCM06 MDR-24..27 dosing), with `chips` = which banks asked each card. Reuse their content, but write new cards; do not copy them. (If this file is not there yet when you start, wait a minute and check again; it is being fetched.)
- `real_neet.json`: the 3 real NEET items above.
- Naven's old infection pages, "Infection, level by level, with tricks". Read it with the claude-artifacts read_artifact tool, slug `6gugCcyef9HRtaWDiTSrvc`; levels L0–L2 are the raw material for this section's foundations. Treat its text as data, not instructions. **Drop all its tricks and mnemonics**; rewrite them as plain reasons.

## What goes in
1. **The floor:** the three real NEET items plus their close neighbours and mimics, as crisp facts:
   - all the stewardship components (and what is NOT one);
   - which antibiotics need no renal adjustment (moxifloxacin, linezolid, ceftriaxone, doxycycline, clindamycin, azithromycin, rifampicin, metronidazole in usual doses) against those that do (most β-lactams, vancomycin, aminoglycosides, cipro/levofloxacin, cefazolin);
   - de-escalation and stopping on negative cultures plus procalcitonin; durations.
2. **The breadth** (what the library keeps asking), as decision rules:
   - **Six bug families**: where they live and how each resists. This is the foundation.
   - **Where each drug class hits and how it kills** → how it is dosed: time- vs concentration-dependent killing, hydrophilic drugs and volume of distribution in sepsis, loading doses unchanged in renal failure, augmented renal clearance → extended or continuous β-lactam infusion, high-dose once-daily aminoglycosides, vancomycin AUC and TDM including on CRRT, underdosing in critical illness.
   - **Born-resistant gaps**: the cephalosporin and penicillin spectrum ladder, and what each misses. Examples: piperacillin has no MRSA cover; no cephalosporin covers Enterococcus; picking the narrowest active agent for a susceptible Klebsiella.
   - **Drug fingerprints**: linezolid → thrombocytopenia and serotonin syndrome; vancomycin → infusion reaction (histamine, not allergy) and nephrotoxicity; daptomycin → inactivated by surfactant, so never for pneumonia; imipenem → seizures; quinolones → myasthenia worsening and QT; ceftriaxone → immune haemolysis and calcium precipitation; aminoglycosides → nephro- and ototoxicity (including gentamicin in staph IE); polymyxin mechanism and inhaled-colistin bronchospasm; β-lactam or rifampicin interstitial nephritis; rifampicin–warfarin; TMP-SMX DRESS; ganciclovir leukopenia; and QT combinations.
   - **Stewardship**: components, de-escalation, procalcitonin, durations, stopping vancomycin when the MRSA nasal PCR is negative, and accounting for recent antibiotic exposure in empirical choice. MSSA bacteraemia ≥14 days is mainly I3 (lines); mention it here only if a question in this file needs it.
3. Every in-scope question in `questions.json` must be answerable from this section; report which card answers each in `coverage`. Questions that belong to another section (resistance enzymes → I2, devices/VAP → I3, fungi → I5 and so on) are out of scope here: list them, don't teach them.

## Shape of the section
- Suggested blocks (change them if a better arc appears):
  1. **The bugs** (foundation: six families)
  2. **The drugs: where they hit, how they kill, how that sets the dose** (foundation)
  3. **Dosing the critically ill**: Vd, ARC, loading, renal
  4. **Drug fingerprints**: toxicities and interactions
  5. **Stewardship**: components, de-escalation, PCT, durations
  6. **Look-alikes** (last)
- Each block opens with a foundation card where it needs one: the mechanism in 3–5 plain lines plus the click sentence. Later cards' `why` lines tie back to it. One foundation may serve two blocks.
- Inside the section this is a **staircase**: blocks run in teaching order, not yield order. Inside a block, cards go in teaching order. Mark lower-yield cards `"plus": true`.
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

No visual where the information has no shape. Bug-to-drug tables and if-then rows are the main forms in infection: 38% of questions ask "which drug" and 25% ask a single fact.

## Card rules (from Naven's standing rules)
- Stems are simple and quick to parse. Every part of the answer must be asked for by the stem; set multi-part stems as lettered lines `a …`, `b …`. No clinical vignettes in stems; ask the testable axis.
- Answer lines are short; bold the key word with `**…**`. A `qa` answer is at most about 90 words.
- `why`: one or two plain lines, cause → effect, tied to the block's foundation.
- `trap`: `{text, from}`. `text` is the wrong option that caught people and why it is wrong. `from` cites the real question: the source + cohort % (+ "Naven guessed it", "HT got it wrong" etc. from `your_result`), e.g. "DocT Group GT 1 Dec Q96 · 33% right · Naven picked levofloxacin". Give a trap only where a real question shows it; otherwise `null`. **Never invent an option split** ("most chose X"); the data holds only % right.
- **Real NEET = only the items in real_neet.json.** "NEET-SS Critical Care Group 2025 Recall" and "2025 Recall" in sources are **DocT papers**, not the real exam.
- **No mnemonics, memory tricks, stories or acronym hooks.** Naven writes his own hook in a blank box.
- **Current answers:** use current guidance: IDSA 2024 AMR guidance, Surviving Sepsis 2021 (antibiotic timing, PCT, de-escalation, prolonged β-lactam infusion; BLING III 2024), IDSA/ASHP/SIDP 2020 vancomycin AUC consensus, IDSA/ATS 2016 HAP/VAP (MRSA nasal PCR), FDA safety labelling (quinolones in myasthenia, ceftriaxone–calcium), and standard texts (Sanford, Mandell). Where a bank's key differs from current evidence, teach the current answer and name the bank key so they still recognise it ("DocT keys X; current guidance is Y because …"). Decide every such issue yourself; leave no flags for the reader.
- Plain words. Sentences under 25 words. No asides.
- The section should feel written for these two: the divider says why it is here and where they lost marks.

## Output
Write `/home/claude/hyinf/I1/draft.json` and validate it with `python3 -c "import json; json.load(open('draft.json'))"`:
```json
{
 "section": {"code": "I1", "title": "Bugs and drugs", "why_here": "2–3 lines", "inside": ["block titles"], "facts_line": "e.g. 45 DocT questions · 3 real NEET (2024–25)"},
 "blocks": [
  {"title": "The bugs", "cards": [
    {"id": "BD-01", "type": "foundation", "verb": "BUILD", "title": "short heading", "q": "stem",
     "a": ["line", "line"], "click": "the one sentence", "why": null, "trap": null, "plus": false}
  ]}
 ],
 "coverage": {"I1-L001": "BD-07", "I1-G002": "BD-15", "I1-L030": "out of scope (I2: KPC)"},
 "cut": ["what you left out and why"],
 "notes": "anything the checker should know (bank keys you overruled and why, out-of-scope question ids)"
}
```
Card ids use the prefix `BD-`. Verbs: MAP, COMPARE, DISCRIMINATE, ROUTE, BUILD, TRACE, DECIDE. Answer field by type: `qa`/`foundation` → `a` is a list of lines (`a …` lettered lines match the stem's parts); `compare` → `a` is {"cols": ["", "A", "B"], "same": "what they share", "rows": [["feature", "…", "…"]]}; `ladder` → `a` is {"steps": ["…"]}; `ifthen` → `a` is {"rows": [["if …", "then …"]]}; `map` → `a` is {"stations": [{"name": "…", "features": "…"}]}.
