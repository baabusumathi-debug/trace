# Writer brief — HY Neuro deck, section 5 "Brain trauma and intracranial pressure"

## Who it is for
Naven and HT, two final-year anaesthesia residents, NEET-SS DM Critical Care on 11 Dec 2026 (150 MCQs, +4/−1). They read this deck as a PDF (HT) and in their card app (Naven). It must work for someone **meeting the topic fresh**: no term used before it is built, and nobody should need to look anything up or ask an AI to understand a card.

This is section 2 of one complete neuro high-yield deck. Section 1 (neuromuscular) was approved: read /home/claude/hyneuro/final_nmd.json first and match its voice, card shapes, trap style and density. The whole neuro deck is capped at about 110 cards, so this section gets **about 13 cards**, never at the cost of coverage: every library question on the topic must stay answerable. Keep a cut list of what you leave out and why.

## Why this section exists (put this, in your words, on the section divider)
- TBI and ICP are the real NEET's most-asked neuro topic: 5 questions across 2024–25 (SDH vs EDH vessels, CVP cannot measure ICP, ICP 25 next step, hypothermia trials, CPP = MAP − ICP).
- In the four recent DocT papers you two lost little here (1 of 8 and 1 of 6), so this section is a tight, confident sweep, not new learning.
- The library holds 70 cards here; this section keeps only what is asked.

## Inputs (all in /home/claude/hyneuro/N5/)
- `questions.json`: library questions (DocT QBank, DocT GTs, mocks) with id, stem, options, key, cohort % right, DocT's explanation, source and `your_result`. The list was pulled by keywords, so some are off-topic or belong to another section; skip those and list them as out of scope.
- `cards.json`: the existing cards for this topic (Marrow-derived decks, HY4, TU-NEURO top-ups) with `bank_lines`, plus `real_neet`: the real NEET-SS recall items for this topic.

## What goes in
1. **The floor:** every real-NEET item in `real_neet`, plus its close neighbours and mimics, as crisp facts.
2. **The breadth:** what the library keeps asking, as decision rules. Rank by how often a concept recurs across the questions. Scope hint: Monro-Kellie and CPP, herniation signs (incl. uncal: ipsilateral dilated pupil), EDH vs SDH, BTF/SIBICC targets and tiers (osmotherapy doses, hyperventilation place, barbiturates, decompressive craniectomy trials DECRA/RESCUEicp, hypothermia trials Eurotherm/POLAR, steroids CRASH), ICP monitoring indications and waveforms (P1/P2/P3, Lundberg), non-invasive ICP (ONSD, TCD; CVP is not), PbtO2, fluids in TBI (saline not albumin/hypotonic), TXA (CRASH-3), seizure prophylaxis pointer to section 4.
3. Every in-scope question must be answerable from the section; report which card answers each. If coverage needs more cards than the budget, coverage wins, but say so.
4. Low-yield detail only if a question asks it.

## Shape of the section
- Suggested blocks (change if a better arc appears): **The fixed box: the foundation** → **Injury patterns and herniation** → **Targets and the tiered ladder** → **Monitoring**.
- Each block opens with one foundation card (mechanism in 3–5 plain lines + the click sentence), unless one foundation serves two blocks; later cards' `why` lines tie back to it.
- Order blocks by yield, cards inside a block in teaching order; mark lower-yield cards `"plus": true`.
- One chunk = one card; never split a table or ladder into many cards. Do not cram: no card denser than the densest card in section 1.

## The kind of information decides the form
| Information | Card type | Shown as |
|---|---|---|
| A single fact or number | `qa` | one answer line with its reason |
| Things that get confused | `compare` | a side-by-side table: what they share first, then the differences |
| An escalation or sequence | `ladder` | numbered steps, top to bottom |
| "Which one when" | `ifthen` | if → then rows |
| Location | `map` | stations along a path (the renderer draws them as a chain) |
| Mechanism to build first | `foundation` | 3–5 lines + the click sentence |

No visual where the information has no shape.

## Card rules (from Naven's standing rules)
- Stems simple and quick to parse; every part of the answer is asked for by the stem; multi-part stems as lettered lines `a …`, `b …`. No clinical vignettes in stems; ask the testable axis.
- Answer lines short; bold the key word with `**…**`. A `qa` answer ≤ ~90 words; a table ≤ 6 rows × 4 columns of short cells.
- `why`: one or two plain lines, cause → effect, tied to the block's foundation.
- `trap`: the wrong option that caught people and why it is wrong, citing the real question: `from` = e.g. "DocT GT9 Q122 · 31% right" or "DocT Group GT 1 Dec Q110 · 31% right · you guessed it" (use the question's source and cohort). Only where a real question shows the trap; otherwise `null`.
- **No mnemonics, no memory tricks, no stories.** Naven writes his own hooks in a blank box.
- **Current answers:** use current guidelines and standard texts (e.g. IDSA 2004/2017 healthcare-associated ventriculitis and meningitis, ESCMID 2016 acute bacterial meningitis, IDSA cryptococcal 2010 and WHO 2022 cryptococcal guidance, Infectious Diseases texts). Where a bank's key differs from current evidence, teach the current answer and name the bank key so they recognise it ("DocT keys X; current guidance is Y because …"). Decide yourself; leave no flags for the reader.
- Plain words. Sentences under 25 words. No asides.
- The section should feel written for these two: the divider says why it is here and what is inside.

## Output
Write `/home/claude/hyneuro/N5/draft.json`:
```json
{
 "section": {"code": "N5", "title": "Brain trauma and intracranial pressure", "why_here": "2–3 lines", "inside": ["block titles"], "facts_line": "e.g. 14 of 78 DocT neuro questions · 2 real NEET 2025"},
 "blocks": [
  {"title": "Where is the lesion?", "cards": [
    {"id": "TB-01", "type": "foundation", "verb": "BUILD", "title": "short heading", "q": "stem", 
     "a": ["line", "line"], "click": "the one sentence", "why": null, "trap": null, "plus": false}
  ]}
 ],
 "coverage": {"N5-Q001": "TB-03", "...": "..."},
 "cut": ["what you left out and why"],
 "notes": "anything the checker should know (bank keys you overruled and why, out-of-scope question ids)"
}
```
Answer field by type: `qa`/`foundation` → `a`: list of lines (`a …` lettered lines match the stem's parts); `compare` → `a`: {"cols": ["", "A", "B"], "same": "what they share", "rows": [["feature", "…", "…"]]}; `ladder` → `a`: {"steps": ["…"]}; `ifthen` → `a`: {"rows": [["if …", "then …"]]}; `map` → `a`: {"stations": [{"name": "…", "features": "…"}]}.

When done, reply with: card count by type, blocks, any L-question you could not cover and why, and every bank key you overruled.
