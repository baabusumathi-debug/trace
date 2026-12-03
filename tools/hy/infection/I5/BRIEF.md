# Writer brief — HY Infection deck, section 5 "Fungi"

## Who it is for
Naven and HT, two final-year anaesthesia residents, sit NEET-SS DM Critical Care on 11 Dec 2026 (150 MCQs, +4/−1). They read this deck as a PDF (HT) and in their card app (Naven), at about 7–8 minutes per card. It must work for someone **meeting the topic fresh**. No term may be used before it is built, and nobody should need to look anything up or ask an AI to understand a card.

This is section 5 of one complete infection high-yield deck (I1–I7). The approved reference for voice, card shapes, trap style and density is the neuro deck's section 1: read /home/claude/trace/tools/hy/neuro/N1/final_nmd_trim.json first and match it. **Then read the finished sections 1–3 of this deck, /home/claude/hyinf/I1/final.json, /home/claude/hyinf/I2/final.json and /home/claude/hyinf/I3/final.json, in full** (and I4/final.json if it exists). You may use every term they build: biofilm, line removal, candiduria and catheter rules from I3, de-escalation. Do not re-teach them; point back in a `why` line when useful. Do not contradict them. I3 already teaches candiduria basics and always-remove-the-line for Candida; here build the fungal side and the pairs. If I3/final.json is not there yet, wait and check again (up to 20 minutes, `sleep 60` between checks); if it is still missing, use I3/draft.json and say so.

Budget **about 14–16 cards**, but coverage beats the budget: every in-scope question must stay answerable. If you run over, mark the lower-yield cards `"plus": true` rather than cutting coverage. Keep a cut list.

**Assume the reader has no structure for this topic.** Build **mechanism → rules → look-alike pairs last**. Pairs for this section, from what the papers show (Naven and HT picked the neighbour each time):
- **PJP first line vs alternative:** TMP-SMX vs clindamycin-primaquine. Naven picked clindamycin-primaquine.
- **Candida in urine vs blood:** fluconazole vs echinocandin. Naven picked caspofungin for urine; fluconazole is right, because echinocandins barely reach urine.
- **Severe endemic mycosis vs Candida:** amphotericin B → azole vs echinocandin → fluconazole step-down. Naven picked the Candida sequence.
- **Aspergillus vs Mucor:** voriconazole vs debridement + liposomal amphotericin. Voriconazole does not cover Mucor.

## Why this section exists (put this, in your words, on the section divider)
- Real NEET asked **5** fungal items. 2024: black nasal septum → mucormycosis; air-crescent sign → aspergilloma. 2025: PJP on CT → bilateral ground glass; fungal pneumonia treatment (voriconazole, liposomal amphotericin, TMP-SMX); pulmonary cryptococcosis.
- The library's most repeated point is invasive aspergillosis → voriconazole (6 times). Then mucor → debridement + liposomal amphotericin (4), PJP → TMP-SMX (3, only 41% right), and candiduria → remove the catheter first (3, 49% right).
- Losses: Naven missed PJP first line (picked clindamycin-primaquine), the renal Candida fungus ball (fluconazole), disseminated endemic mycosis (amphotericin then azole) and the albumin false-positive β-D-glucan. HT missed voriconazole in transplant aspergillosis and left β-D-glucan blank. Most of the rest was guessed.

## Inputs (all in /home/claude/hyinf/I5/)
- `questions.json`: 47 questions (`I5-Lnnn` library, `I5-Gnnn` GT) with stem, options, key, cohort % right, DocT's explanation, source, `concept`, `concept_count`, `shape`, and `your_result`. **A cohort of 0 means the cohort % is unknown, not 0% right.** Write "cohort % not available".
- `cards.json`: the existing cards from Naven's Marrow-based decks (D05B PCP and aspergillosis, D05C IC-58/59, CCM08 CNS-15 cryptococcus), with `chips`. Reuse their content, but write new cards; do not copy them.
- `real_neet.json`: the 5 real NEET items above.

## What goes in
1. **The floor:** the five real NEET items plus their neighbours and mimics, as crisp facts. Imaging signs: halo (early, angioinvasive, neutropenic) vs air-crescent (late, recovery or aspergilloma) vs reverse halo (mucor); ground glass in PJP; black eschar. The drug for each fungus. Pulmonary cryptococcus: host, imaging, treatment by severity (CNS cryptococcus is in the neuro deck; only point to it).
2. **The breadth**, as decision rules:
   - **Foundation: yeast vs mould.** Where each comes from (gut and skin vs inhaled), which host it attacks (lines and gut-barrier breaks vs neutropenia or steroids), and which drug class works. Drug classes: azoles (ergosterol synthesis), echinocandins (cell wall; poor in urine, eye and CNS), polyenes (amphotericin binds ergosterol; liposomal = less nephrotoxic). What each misses: fluconazole misses moulds and C. krusei/glabrata; voriconazole misses Mucor; echinocandins miss Cryptococcus and Mucor.
   - **Candida:** colonisation vs invasive disease; scores and presumptive therapy; candidaemia → echinocandin, remove the line, eye exam, 14 days after the first negative culture, step down to fluconazole; candiduria (asymptomatic: remove or change the catheter, no drug; symptomatic or a fungus ball: fluconazole); hepatosplenic candidiasis; C. auris (resistance, infection control).
   - **Aspergillus:** host; halo vs air-crescent; galactomannan (BAL better than serum); voriconazole first line (isavuconazole as an equal alternative); aspergilloma vs invasive vs ABPA only if asked.
   - **Mucor:** DKA, iron overload, deferoxamine; black eschar; reverse halo; urgent debridement + high-dose liposomal amphotericin; isavuconazole or posaconazole for step-down; voriconazole is a risk factor, not a treatment.
   - **PJP:** host (CD4 <200, steroids, transplant); LDH; ground glass; β-D-glucan; TMP-SMX dose; steroids if PaO₂ <70 mmHg or A–a gradient ≥35 (HIV); second line clindamycin-primaquine or IV pentamidine; prophylaxis is in I6.
   - **Endemic mycoses** (histoplasmosis, blastomycosis): severe or disseminated → liposomal amphotericin, then itraconazole.
   - **Biomarkers:** β-D-glucan (not Cryptococcus or Mucor; false positives with albumin, IVIG, haemodialysis membranes, gauze, Gram-negative bacteraemia) vs galactomannan (false positives with piperacillin-tazobactam in older batches, food, Plasma-Lyte).
3. Every in-scope question must be answerable from this section; report which card answers each in `coverage`. A question fully answered by an earlier section's card may point to that card id. Out-of-scope questions go in `coverage` as "out of scope (Ix: …)".

## Shape of the section
- Suggested blocks: **Yeast vs mould, and the three drug classes** (foundation) → **Candida** → **Aspergillus and Mucor** → **PJP and Cryptococcus** → **Endemic mycoses and fungal markers** → **Look-alikes** (last).
- Each block opens with a foundation card where it needs one; later cards' `why` lines tie back to it. One foundation may serve two blocks.
- Blocks and the cards inside them run in teaching order. Mark lower-yield cards `"plus": true`.
- One chunk = one card; never split a table or ladder into many cards.
- Density cap: about 1,050 characters of answer JSON per card. Tables ≤ 6 rows × 4 columns of short cells.

## The kind of information decides the form
| Information | Card type | Shown as |
|---|---|---|
| A single fact or number | `qa` | one answer line with its reason |
| Things that get confused | `compare` | a side-by-side table: what they share first, then the differences |
| An escalation or sequence | `ladder` | numbered steps, top to bottom |
| "Which one when" (bug → drug, drug → trap) | `ifthen` | if → then rows |
| Location | `map` | stations along a path (the renderer draws them as a chain) |
| Mechanism to build first | `foundation` | 3–5 lines + the click sentence |

No visual where the information has no shape. Here the forms are mostly compare tables (yeast vs mould, imaging signs, biomarkers, the look-alike pairs) and if-then rows (fungus → drug, site → drug).

## Card rules (from Naven's standing rules)
- Stems are simple and quick to parse. Every part of the answer must be asked for by the stem; set multi-part stems as lettered lines `a …`, `b …`. No clinical vignettes in stems; ask the testable axis.
- Answer lines are short; bold the key word with `**…**`. A `qa` answer is at most about 90 words.
- `why`: one or two plain lines, cause → effect, tied to the block's foundation.
- `trap`: `{text, from}`. `text` is the wrong option that caught people and why it is wrong. `from` cites the real question: the source + cohort % (+ "Naven guessed it", "HT got it wrong" etc. from `your_result`), e.g. "DocT Group GT 1 Dec Q22 · 41% right · Naven picked clindamycin-primaquine". Give a trap only where a real question shows it; otherwise `null`. **Never invent an option split** ("most chose X"); the data holds only % right.
- **Real NEET = only the items in real_neet.json.** "NEET-SS Critical Care Group 2025 Recall" and "2025 Recall" in sources are **DocT papers**, not the real exam.
- **No mnemonics, memory tricks, stories or acronym hooks.** Naven writes his own hook in a blank box.
- **Current answers:** use current guidance: IDSA 2016 candidiasis and aspergillosis guidelines, ECMM/ESCMID 2019 mucormycosis global guideline, ESCMID/ECMM 2021 Candida auris statements, NIH/CDC/IDSA adult OI guidelines (PJP, Cryptococcus), IDSA endemic mycoses guidance, EORTC/MSGERC 2020 definitions, and standard texts. Where a bank's key differs from current evidence, teach the current answer and name the bank key so they still recognise it ("DocT keys X; current guidance is Y because …"). Decide every such issue yourself; leave no flags for the reader.
- Plain words. Sentences under 25 words. No asides.
- The section should feel written for these two: the divider says why it is here and where they lost marks.

## Output
Write `/home/claude/hyinf/I5/draft.json` and validate it with `python3 -c "import json; json.load(open('draft.json'))"`:
```json
{
 "section": {"code": "I5", "title": "Fungi", "why_here": "2–3 lines", "inside": ["block titles"], "facts_line": "e.g. 47 DocT questions · 5 real NEET (2024–25)"},
 "blocks": [
  {"title": "Yeast vs mould", "cards": [
    {"id": "FG-01", "type": "foundation", "verb": "BUILD", "title": "short heading", "q": "stem",
     "a": ["line", "line"], "click": "the one sentence", "why": null, "trap": null, "plus": false}
  ]}
 ],
 "coverage": {"I5-L001": "FG-06", "I5-G001": "FG-11"},
 "cut": ["what you left out and why"],
 "notes": "anything the checker should know (bank keys you overruled and why, out-of-scope question ids)"
}
```
Card ids use the prefix `FG-`. Verbs: MAP, COMPARE, DISCRIMINATE, ROUTE, BUILD, TRACE, DECIDE. Answer field by type: `qa`/`foundation` → `a` is a list of lines (`a …` lettered lines match the stem's parts); `compare` → `a` is {"cols": ["", "A", "B"], "same": "what they share", "rows": [["feature", "…", "…"]]}; `ladder` → `a` is {"steps": ["…"]}; `ifthen` → `a` is {"rows": [["if …", "then …"]]}; `map` → `a` is {"stations": [{"name": "…", "features": "…"}]}.
