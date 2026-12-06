# Readability rewrite (revision deck) — same content, plain language

Naven studied the first cards and found that working out *what is being asked* and *what the back is saying* wastes time. Causes: fronts became long packed checklists of cues; backs were squeezed into shorthand, arrows and fragments, with the joining words dropped. The content is fact-checked and must stay; only the wording and layout change.

Rewrite every card listed in your task, editing SECTION/final.json in place (fields `q`, `a`, `count`, and `why`/`anchor` only if they are shorthand). Do not change facts, numbers, traps' facts, ids, or titles.

## Front (`q`)
- Line 1: one plain question of one line that says what the card is about, e.g. "What do you set and watch in pressure control, volume control, PRVC and pressure support?"
- Then 3–7 short lettered parts, each a plain noun phrase saying what to recall: "a The tidal volume target", "b What a scooped flow trace means". Parts must read instantly: no stacked hints, no semicolon chains, no "and the DocT key, and the one it is not".
- A count in brackets only where the part is a list the exam checks member by member, e.g. "c The causes of a sudden zero ETCO2 (3)".
- No numbers, no answers on the front. Keep `q` under ~350 characters.
- Set `count` = the number of lettered parts (the chip then reads "5 to recall").
- If the old front had more parts than fit, merge related parts into one plain part (the back still holds every fact).

## Back (`a`)
- Same order and letters as the front. Each lettered part is answered in **one or two short complete sentences** (subject and verb, joining words kept), number or key word in **bold**. Example: "a Set the tidal volume at **6 mL/kg** of predicted body weight; the range is **4–8**."
- Where a part is a list, write the lead sentence and then the members as `- ` bullets of a few plain words each.
- No arrows (→ ↑ ↓) and no shorthand fragments in sentences. Write "rises", "falls", "leads to". Arrows are allowed only inside table cells if needed, and keep cells to plain short phrases.
- Abbreviations: only standard ones (PEEP, FiO2, VT, ARDS, ECMO, NIV, HFNC, PE, CTPA, RV, LV, ICU). Spell out others at least once on the card.
- "DocT keys X" lines stay, written as a sentence: "DocT's answer is X; current guidance is Y."
- `compare` cards: keep the table, but make the column heads and row labels plain words and the cells short plain phrases (no fragments needing decoding). `ifthen`: each row is "If …" / "Then …" in plain words. `ladder`: each step one plain sentence.
- Keep the answer within ~1,300 characters; if plain sentences don't fit, drop the least-asked detail rather than compress the wording (list what you dropped in your reply).
- `why`: one plain sentence. `anchor`: one plain sentence. Trap text: plain sentences.

Validate SECTION/final.json parses. Reply with: per card, new part count and anything dropped.
