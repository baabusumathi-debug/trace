# Writer brief — HY Infection deck, section 6 "The immunocompromised host"

## Who it is for
Naven and HT, two final-year anaesthesia residents, sit NEET-SS DM Critical Care on 11 Dec 2026 (150 MCQs, +4/−1). They read this deck as a PDF (HT) and in their card app (Naven), at about 7–8 minutes per card. It must work for someone **meeting the topic fresh**. No term may be used before it is built, and nobody should need to look anything up or ask an AI to understand a card.

This is section 6 of one complete infection high-yield deck (I1–I7). The approved reference for voice, card shapes, trap style and density is the neuro deck's section 1: read /home/claude/trace/tools/hy/neuro/N1/final_nmd_trim.json first and match it. **Then read the finished sections of this deck in full: /home/claude/hyinf/I1/final.json, I2/final.json, I3/final.json, and I4/final.json and I5/final.json if they exist** (if I5/final.json is missing, read I5/draft.json, and wait for the final for up to 20 minutes, `sleep 60` between checks). You may use every term they build. **I5 (fungi) already teaches PJP treatment, the TMP-SMX dose, steroids, Aspergillus, Mucor and Candida.** Many PJP questions sit in this file too: where an I5 card answers one fully, point coverage to that I5 card id and do not re-teach it. Here build the **host**: which defence is missing, and so which bug comes. Do not contradict earlier sections.

Budget **about 12–14 cards**, but coverage beats the budget: every in-scope question must stay answerable. If you run over, mark the lower-yield cards `"plus": true` rather than cutting coverage. Keep a cut list.

**Assume the reader has no structure for this topic.** Build **mechanism → rules → look-alike pairs last**. Pairs for this section: **asplenia vs terminal complement deficiency/eculizumab vs chronic granulomatous disease (CGD)**, the three "recurrent infection" hosts (in a GT a reader picked "absent spleen" where the answer was terminal complement block); and **CMV: pre-emptive vs prophylaxis, ganciclovir vs valganciclovir vs foscarnet**.

## Why this section exists (put this, in your words, on the section divider)
- Real NEET asked **6** items here. 2024: commonest opportunistic infection after liver transplant → CMV; absolute contraindication to lung transplant → active infection (HIV in the stem). 2025: febrile neutropenia unresponsive at day 4 → add an echinocandin; why cultures go before antibiotics in neutropenic fever; CD4-based prophylaxis; commonest cause of respiratory failure in the oncology ICU → pneumonia.
- The library repeats PJP → TMP-SMX (5 times, already in I5), CMV pneumonitis → ganciclovir (3), and persistent febrile neutropenia → empirical antifungal (2). Low scorers: antiretrovirals when the gut route is lost (3% right), PJP in HIV with low CD4 and respiratory failure (21%), CMV pneumonitis → ganciclovir (38%).
- Naven left cerebral toxoplasmosis (pyrimethamine-sulfadiazine) blank in the 1 Dec mock. Both readers got CGD (Staph and Aspergillus) right only by guessing.

## Inputs (all in /home/claude/hyinf/I6/)
- `questions.json`: 32 questions (`I6-Lnnn` library, `I6-Gnnn` GT) with stem, options, key, cohort % right, DocT's explanation, source, `concept`, `concept_count`, `shape`, and `your_result`. **A cohort of 0 means the cohort % is unknown, not 0% right.** Write "cohort % not available".
- `cards.json`: the existing cards from Naven's Marrow-based decks (D05A, D05C: CMV, febrile neutropenia, immunocompromised), with `chips`. Reuse their content, but write new cards; do not copy them.
- `real_neet.json`: the 6 real NEET items above.

## What goes in
1. **The floor:** the six real NEET items plus their neighbours and mimics, as crisp facts:
   - CMV after solid-organ transplant (timeline; ganciclovir IV, valganciclovir oral; foscarnet if resistant or marrow-suppressed; pre-emptive PCR-guided therapy vs prophylaxis);
   - lung-transplant absolute contraindications;
   - febrile neutropenia (definition; cultures first, within 1 hour; an antipseudomonal β-lactam alone; add an antifungal at day 4–7 of persistent fever; add a second drug only for shock or resistance, e.g. meropenem + amikacin for resistant Pseudomonas; fever may be the only sign);
   - HIV prophylaxis by CD4: PJP <200, toxoplasma <100 and IgG-positive, MAC no longer routine with ART;
   - the oncology ICU: pneumonia is the commonest cause of respiratory failure.
2. **The breadth**, as decision rules:
   - **Foundation: which defence is missing predicts the bug.** Neutrophils → bacteria (Gram-negatives incl. Pseudomonas, Staph) and moulds. T cells (HIV, transplant, steroids) → PJP, CMV, toxoplasma, Cryptococcus, TB, Listeria, Nocardia. Antibody and spleen → encapsulated bugs (pneumococcus, Hib, meningococcus). Terminal complement (C5–C9, eculizumab) → Neisseria. CGD (NADPH oxidase) → catalase-positive organisms (Staph, Aspergillus, Nocardia, Serratia).
   - **Transplant timeline:** <1 month (surgical, nosocomial), 1–6 months (opportunistic: CMV, PJP), >6 months (community).
   - **HIV in the ICU:** PJP with low CD4 and respiratory failure; IRIS after starting ART; when to continue ART when enteral access is lost (asked: 3% right); CMV retinitis; cerebral toxoplasmosis → pyrimethamine-sulfadiazine + leucovorin; APOL1 and HIV-associated nephropathy if asked.
   - Post-influenza or steroid-induced immunosuppression and PJP; diagnosing CMV pneumonitis after HSCT (BAL PCR or antigen, histology).
   - Splenectomy vaccines live in I3 IU-24: point to it, do not re-teach.
3. Every in-scope question must be answerable from this section; report which card answers each in `coverage`. A question fully answered by an earlier section's card may point to that card id. Out-of-scope questions go in `coverage` as "out of scope (Ix: …)".

## Shape of the section
- Suggested blocks: **Which defence is missing** (foundation) → **Febrile neutropenia** → **Transplant and CMV** → **HIV in the ICU** → **Look-alikes** (last).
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

No visual where the information has no shape. Here the forms are mostly a map or compare table (defence → bug), if-then rows (CD4 → prophylaxis; day → next step in febrile neutropenia), a timeline-ladder (transplant months) and compare tables for the pairs.

## Card rules (from Naven's standing rules)
- Stems are simple and quick to parse. Every part of the answer must be asked for by the stem; set multi-part stems as lettered lines `a …`, `b …`. No clinical vignettes in stems; ask the testable axis.
- Answer lines are short; bold the key word with `**…**`. A `qa` answer is at most about 90 words.
- `why`: one or two plain lines, cause → effect, tied to the block's foundation.
- `trap`: `{text, from}`. `text` is the wrong option that caught people and why it is wrong. `from` cites the real question: the source + cohort % (+ "Naven guessed it", "HT got it wrong" etc. from `your_result`), e.g. "DocT Group GT 1 Dec Q74 · 55% right · Naven left it blank". Give a trap only where a real question shows it; otherwise `null`. **Never invent an option split** ("most chose X"); the data holds only % right.
- **Real NEET = only the items in real_neet.json.** "NEET-SS Critical Care Group 2025 Recall" and "2025 Recall" in sources are **DocT papers**, not the real exam.
- **No mnemonics, memory tricks, stories or acronym hooks.** Naven writes his own hook in a blank box.
- **Current answers:** use current guidance: IDSA 2010 / ASCO-IDSA 2018 and ECIL febrile neutropenia guidance, ESCMID/ECIL 2024 updates if present, AST IDCOP 2019 and the 2018 international CMV consensus (solid-organ transplant), NIH/CDC/IDSA adult HIV opportunistic infection guidelines, ISHLT 2021 lung transplant candidate selection, and standard texts. Where a bank's key differs from current evidence, teach the current answer and name the bank key so they still recognise it ("DocT keys X; current guidance is Y because …"). Decide every such issue yourself; leave no flags for the reader.
- Plain words. Sentences under 25 words. No asides.
- The section should feel written for these two: the divider says why it is here and where they lost marks.

## Output
Write `/home/claude/hyinf/I6/draft.json` and validate it with `python3 -c "import json; json.load(open('draft.json'))"`:
```json
{
 "section": {"code": "I6", "title": "The immunocompromised host", "why_here": "2–3 lines", "inside": ["block titles"], "facts_line": "e.g. 32 DocT questions · 6 real NEET (2024–25)"},
 "blocks": [
  {"title": "Which defence is missing", "cards": [
    {"id": "IM-01", "type": "foundation", "verb": "BUILD", "title": "short heading", "q": "stem",
     "a": ["line", "line"], "click": "the one sentence", "why": null, "trap": null, "plus": false}
  ]}
 ],
 "coverage": {"I6-L001": "IM-07", "I6-L003": "FG-11 (I5)"},
 "cut": ["what you left out and why"],
 "notes": "anything the checker should know (bank keys you overruled and why, out-of-scope question ids)"
}
```
Card ids use the prefix `IM-`. Verbs: MAP, COMPARE, DISCRIMINATE, ROUTE, BUILD, TRACE, DECIDE. Answer field by type: `qa`/`foundation` → `a` is a list of lines (`a …` lettered lines match the stem's parts); `compare` → `a` is {"cols": ["", "A", "B"], "same": "what they share", "rows": [["feature", "…", "…"]]}; `ladder` → `a` is {"steps": ["…"]}; `ifthen` → `a` is {"rows": [["if …", "then …"]]}; `map` → `a` is {"stations": [{"name": "…", "features": "…"}]}.
