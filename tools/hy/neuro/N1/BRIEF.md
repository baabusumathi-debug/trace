# Writer brief — HY Neuro deck, section "Neuromuscular weakness" (pilot)

## Who it is for
Naven and HT, two final-year anaesthesia residents, NEET-SS DM Critical Care on 11 Dec 2026 (150 MCQs, +4/−1). They read this deck as a PDF (HT) and in their card app (Naven). It must work for someone **meeting the topic fresh**: no term used before it is built, and nobody should need to look anything up or ask an AI to understand a card.

This section is the **pilot** of one complete neuro high-yield deck. It is judged before the rest is written, so quality matters more than speed.

## Why this section exists (put this, in your words, on the section divider)
- Neuromuscular disease was 14 of the 78 neuro-type questions in the four recent DocT papers. Naven lost 4 of 12 and guessed 6 of the 8 he got right; HT got all 3 of hers right, 2 by guessing.
- The real NEET-SS 2025 asked two of them: critical illness myopathy (sensation intact, motor weak), and decrement on repetitive nerve stimulation (myasthenia) vs increment (Lambert-Eaton).

## Inputs (all in /home/claude/hyneuro/lib/)
- `nmd_questions.json`: 39 real library questions (DocT QBank, DocT GTs, mocks) with stem, options, key, cohort % right, DocT's explanation, the source, and `your_result` where Naven or HT sat it. Ids L01–L39.
- `nmd_cards.json`: the existing NMD01–03 cards (made from Marrow's notes), each with `bank_lines` (what DocT/Marrow/GT asked about that card and the key) and `bank_counts`; plus three HY4 cards that touch this area.
- NEET recall (real exam): 2025-M8-Q6 "prolonged paralysis, sensation intact, motor weakness → critical illness myopathy"; 2025-M8-Q7 "decremental CMAP on repetitive stimulation → post-synaptic, myasthenia gravis (incremental = Lambert-Eaton)".

## What goes in
1. **The floor:** every concept the real NEET asked, plus its close neighbours and mimics. Here: the whole localisation (anterior horn, nerve, junction, muscle), CIP vs CIM vs ICU-acquired weakness, MG vs LEMS vs botulism on nerve tests.
2. **The breadth:** concepts the library keeps asking, ranked by frequency in the 39 questions and the bank lines. These are learned as decision rules ("in this situation, pick this").
3. Every one of L01–L39 must be answerable from the section. You will report which card answers each.
4. DocT-only depth (myasthenia biologics, e.g. eculizumab, efgartigimod, rozanolixizumab, rituximab in MuSK) goes in **one compact comparison card**, not many.
5. Drop what is neither asked nor needed to understand what is asked.

## Shape of the section
- Topic blocks in teaching order (suggested, change if a better arc appears): **Where is the lesion (foundation)** → **Breathing: when the muscles fail** → **Guillain-Barré and its variants** → **Myasthenia gravis and crisis** → **Botulism and the descending-paralysis mimics** → **ICU-acquired weakness (CIP/CIM)** → **Other neuropathies the papers like** (porphyria, MMN, arsenic, motor neuron disease) if the questions justify them.
- Each block **opens with one foundation card**: the mechanism in 3–5 plain lines, plus the one sentence that makes it click (a sentence that unites two things that seemed different, or splits two that seemed the same). Every later card's `why` line ties back to that foundation.
- Order blocks by yield, cards inside a block in teaching order. Mark lower-yield cards `"plus": true` (skipped when running behind).
- Target **28–38 cards** for the whole section. One chunk = one card; never split a table or ladder into many cards.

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
- **Current answers:** use current guidelines and standard texts (e.g. EFNS/PNS GBS 2023, international MG consensus 2020/2021, AAN). Where a bank's key differs from current evidence, teach the current answer and name the bank key so they recognise it ("DocT keys X; current guidance is Y because …"). Decide yourself; leave no flags for the reader.
- Plain words. Sentences under 25 words. No asides.
- The section should feel written for these two: the divider says why it is here and what is inside.

## Output
Write `/home/claude/hyneuro/draft_nmd.json`:
```json
{
 "section": {"code": "N1", "title": "Neuromuscular weakness", "why_here": "2–3 lines", "inside": ["block titles"], "facts_line": "e.g. 14 of 78 DocT neuro questions · 2 real NEET 2025"},
 "blocks": [
  {"title": "Where is the lesion?", "cards": [
    {"id": "NM-01", "type": "foundation", "verb": "BUILD", "title": "short heading", "q": "stem", 
     "a": ["line", "line"], "click": "the one sentence", "why": null, "trap": null, "plus": false}
  ]}
 ],
 "coverage": {"L01": "NM-07", "...": "..."},
 "notes": "anything the checker should know (bank keys you overruled and why)"
}
```
Answer field by type: `qa`/`foundation` → `a`: list of lines (`a …` lettered lines match the stem's parts); `compare` → `a`: {"cols": ["", "A", "B"], "same": "what they share", "rows": [["feature", "…", "…"]]}; `ladder` → `a`: {"steps": ["…"]}; `ifthen` → `a`: {"rows": [["if …", "then …"]]}; `map` → `a`: {"stations": [{"name": "…", "features": "…"}]}.

When done, reply with: card count by type, blocks, any L-question you could not cover and why, and every bank key you overruled.
