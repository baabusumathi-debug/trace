# Writer brief — HY Infection deck, section 4 "Pneumonia from outside"

## Who it is for
Naven and HT, two final-year anaesthesia residents, sit NEET-SS DM Critical Care on 11 Dec 2026 (150 MCQs, +4/−1). They read this deck as a PDF (HT) and in their card app (Naven), at about 7–8 minutes per card. It must work for someone **meeting the topic fresh**. No term may be used before it is built, and nobody should need to look anything up or ask an AI to understand a card.

This is section 4 of one complete infection high-yield deck (I1–I7). The approved reference for voice, card shapes, trap style and density is the neuro deck's section 1: read /home/claude/trace/tools/hy/neuro/N1/final_nmd_trim.json first and match it. **Then read the finished sections 1–3 of this deck, /home/claude/hyinf/I1/final.json, /home/claude/hyinf/I2/final.json and /home/claude/hyinf/I3/final.json, in full.** You may use every term they build: bug families, atypicals, β-lactam ladder, de-escalation and procalcitonin, durations, MDR risk factors (I2 RS-05), MRSA and DTR Pseudomonas, VAP and its 48-hour definition, aspiration past the cuff. Do not re-teach them; point back in a `why` line when useful. Do not contradict them. If I3/final.json is not there yet when you start, wait and check again (up to 20 minutes, `sleep 60` between checks); if it is still missing, use I3/draft.json and say so.

Budget **about 8–10 cards**, but coverage beats the budget: every in-scope question must stay answerable. If you run over, mark the lower-yield cards `"plus": true` rather than cutting coverage. Keep a cut list.

**Assume the reader has no structure for this topic.** Build **mechanism → rules → look-alike pairs last**. Pairs for this section: **CURB-65 vs PSI vs ATS/IDSA severe-CAP criteria** (what each decides: admit, mortality, ICU); **aspiration pneumonia vs aspiration pneumonitis** (asked twice); **severe CAP without vs with MRSA/Pseudomonas risk**.

## Why this section exists (put this, in your words, on the section divider)
- Real NEET 2025 asked three CAP items: **improved, cultures negative → stop at 5 days**; **severe CAP regimen → β-lactam + macrolide**; **CURB-65 components (heart rate is not one)**.
- The library repeats the severe CAP regimen (3 times), aspiration pneumonia vs pneumonitis (2), Pseudomonas-risk regimen (2), early oseltamivir in severe influenza (2) and influenza myocarditis (2). Several score low: aspiration in dependent segments 21% right, non-resolving CAP → chest CT 38%, the Pseudomonas-risk regimen 32–44%, the severe-CAP regimen 33%.
- Naven got influenza myocarditis right only by guessing (1 Dec mock).

## Inputs (all in /home/claude/hyinf/I4/)
- `questions.json`: 22 questions (`I4-Lnnn` library, `I4-Gnnn` GT) with stem, options, key, cohort % right, DocT's explanation, source, `concept`, `concept_count`, `shape`, and `your_result`. **A cohort of 0 means the cohort % is unknown, not 0% right.** Write "cohort % not available".
- `cards.json`: the existing cards from Naven's Marrow-based decks (D04A, D04B CAP), with `chips` = which banks asked each card. Reuse their content, but write new cards; do not copy them.
- `real_neet.json`: the 3 real NEET items above.

## What goes in
1. **The floor:** the three real NEET items plus their neighbours and mimics, as crisp facts:
   - CURB-65, its five parts and cut-offs, and what is NOT in it;
   - the ATS/IDSA 2019 severe CAP criteria: 2 major and 9 minor, with ≥3 minor → ICU;
   - PSI predicts 30-day mortality;
   - severe CAP: β-lactam + macrolide, or β-lactam + respiratory quinolone; penicillin allergy;
   - add MRSA or Pseudomonas cover only with risk (prior isolation, or recent hospitalisation plus IV antibiotics), linked to I2;
   - duration ≥5 days and clinically stable; stop on negative cultures; procalcitonin (I1).
2. **The breadth**, as decision rules:
   - **Foundation: severity decides the place and the regimen.** Organisms by setting: pneumococcus, atypicals, Legionella; exposure–pathogen pairs (asked).
   - Steroids in severe CAP: CAPE COD 2023 (hydrocortisone), and the 2024/2025 SCCM/ATS position. Not in influenza.
   - Non-resolving CAP → chest CT.
   - **Influenza:** early oseltamivir in severe or high-risk cases, whatever the symptom duration; myocarditis; and COVID entry through ACE2 if asked.
   - **Aspiration:** pneumonia vs pneumonitis (timing, fever, antibiotics or not); dependent segments by position; post-stroke dysphagia; no routine anaerobic cover.
   - Empyema and lung abscess only if a question asks.
3. Every in-scope question must be answerable from this section; report which card answers each in `coverage`. A question fully answered by an earlier section's card may point to that card id. Out-of-scope questions go in `coverage` as "out of scope (Ix: …)".

## Shape of the section
- Suggested blocks: **Severity decides everything** (foundation; scores) → **The regimen** (by risk; steroids; duration) → **Influenza and viral pneumonia** → **Aspiration** → **Look-alikes** (last).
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

No visual where the information has no shape. Here the forms are mostly compare tables (scores, pneumonia vs pneumonitis), if-then rows (risk → regimen) and one or two ladders.

## Card rules (from Naven's standing rules)
- Stems are simple and quick to parse. Every part of the answer must be asked for by the stem; set multi-part stems as lettered lines `a …`, `b …`. No clinical vignettes in stems; ask the testable axis.
- Answer lines are short; bold the key word with `**…**`. A `qa` answer is at most about 90 words.
- `why`: one or two plain lines, cause → effect, tied to the block's foundation.
- `trap`: `{text, from}`. `text` is the wrong option that caught people and why it is wrong. `from` cites the real question: the source + cohort % (+ "Naven guessed it", "HT got it wrong" etc. from `your_result`), e.g. "DocT GT 4 · 21% right". Give a trap only where a real question shows it; otherwise `null`. **Never invent an option split** ("most chose X"); the data holds only % right.
- **Real NEET = only the items in real_neet.json.** "NEET-SS Critical Care Group 2025 Recall" and "2025 Recall" in sources are **DocT papers**, not the real exam.
- **No mnemonics, memory tricks, stories or acronym hooks.** Naven writes his own hook in a blank box.
- **Current answers:** use current guidance: ATS/IDSA 2019 CAP guideline, CAPE COD (NEJM 2023) and the 2024 SCCM / 2025 ATS statements on corticosteroids in severe CAP, CDC/IDSA 2018 influenza guidance, BTS where relevant, and standard texts. Where a bank's key differs from current evidence, teach the current answer and name the bank key so they still recognise it ("DocT keys X; current guidance is Y because …"). Decide every such issue yourself; leave no flags for the reader.
- Plain words. Sentences under 25 words. No asides.
- The section should feel written for these two: the divider says why it is here and where they lost marks.

## Output
Write `/home/claude/hyinf/I4/draft.json` and validate it with `python3 -c "import json; json.load(open('draft.json'))"`:
```json
{
 "section": {"code": "I4", "title": "Pneumonia from outside", "why_here": "2–3 lines", "inside": ["block titles"], "facts_line": "e.g. 22 DocT questions · 3 real NEET (2025)"},
 "blocks": [
  {"title": "Severity decides everything", "cards": [
    {"id": "PN-01", "type": "foundation", "verb": "BUILD", "title": "short heading", "q": "stem",
     "a": ["line", "line"], "click": "the one sentence", "why": null, "trap": null, "plus": false}
  ]}
 ],
 "coverage": {"I4-L001": "PN-06", "I4-L003": "PN-02"},
 "cut": ["what you left out and why"],
 "notes": "anything the checker should know (bank keys you overruled and why, out-of-scope question ids)"
}
```
Card ids use the prefix `PN-`. Verbs: MAP, COMPARE, DISCRIMINATE, ROUTE, BUILD, TRACE, DECIDE. Answer field by type: `qa`/`foundation` → `a` is a list of lines (`a …` lettered lines match the stem's parts); `compare` → `a` is {"cols": ["", "A", "B"], "same": "what they share", "rows": [["feature", "…", "…"]]}; `ladder` → `a` is {"steps": ["…"]}; `ifthen` → `a` is {"rows": [["if …", "then …"]]}; `map` → `a` is {"stations": [{"name": "…", "features": "…"}]}.
