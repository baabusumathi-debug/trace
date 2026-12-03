# Writer brief — HY Infection deck, section 2 "Resistance: from enzyme to drug"

## Who it is for
Naven and HT, two final-year anaesthesia residents, sit NEET-SS DM Critical Care on 11 Dec 2026 (150 MCQs, +4/−1). They read this deck as a PDF (HT) and in their card app (Naven), at about 7–8 minutes per card. It must work for someone **meeting the topic fresh**. No term may be used before it is built, and nobody should need to look anything up or ask an AI to understand a card.

This is section 2 of one complete infection high-yield deck (I1–I7, about 110–115 cards in all). The approved reference for voice, card shapes, trap style and density is the neuro deck's section 1: read /home/claude/trace/tools/hy/neuro/N1/final_nmd_trim.json first and match it. **Then read the finished section 1 of this deck, /home/claude/hyinf/I1/final.json, in full.** You may use every term it builds (bug families, β-lactam ladder, born-resistant gaps, PBP, porins, efflux, MIC, time-dependent killing, de-escalation, the MRSA/vancomycin/linezolid/daptomycin fingerprints). Do not re-teach what I1 already teaches; point back to it in a `why` line when useful. Do not contradict it. This section gets **about 12–14 cards**, but coverage beats the budget: every in-scope library and GT question must stay answerable. If you run over, mark the lower-yield cards `"plus": true` rather than cutting coverage. Keep a cut list of what you leave out and why.

I3 (ICU-acquired infection: lines, VAP, C. difficile), I4 (pneumonia) and I6 (immunocompromised host) will use the terms you build here: ESBL, AmpC, carbapenemase (KPC, NDM, OXA-48), CRE, CRAB, DTR Pseudomonas, MRSA, VRE. Build them cleanly and name them consistently.

**Assume the reader has no structure for this topic**, whatever the papers show. A near-miss or lucky guess on a GT may only mean a word felt familiar. Build **mechanism → rules → look-alike pairs last**. The pairs test the structure; they do not replace it. Pairs for this section, from what the questions show: **KPC vs NDM vs OXA-48**, meaning which new drug works for which enzyme and why aztreonam is added for NDM; **MRSA: vancomycin vs linezolid vs daptomycin by situation** (real NEET 2024: MRSA with thrombocytopenia → vancomycin because linezolid lowers platelets); and **VanA vs VanB VRE**.

## Why this section exists (put this, in your words, on the section divider)
- Real NEET asked three resistance items: **MRSA with thrombocytopenia → vancomycin, because linezolid lowers platelets** (2024); **DTR Pseudomonas, colistin-sensitive → cefiderocol** (2025); **MRSA drug of choice → vancomycin** (2025).
- The library asks resistance as "which enzyme → which drug". It asks NDM → ceftazidime-avibactam + aztreonam twice and CRAB failing new β-lactam/β-lactamase inhibitors → cefiderocol twice. β-lactamase production as the main Gram-negative mechanism appears 3 times.
- In GT9 HT left the VanA question blank and guessed the NDM and CRAB drugs right. Naven got CRAB → cefiderocol right in the 1 Dec mock.

## Inputs (all in /home/claude/hyinf/I2/)
- `questions.json`: 21 questions. Library questions `I2-Lnnn` and GT questions `I2-Gnnn`, each with stem, options, key, cohort % right, DocT's explanation, source, `concept`, `concept_count` (how often that concept recurs across the whole library) and `shape`. `your_result` holds Naven's and HT's results on GT questions; "guessed" means they got it by guessing. **A cohort of 0 means the cohort % is unknown (GT9 and several DocT group papers), not 0% right.** Write "cohort % not available", never "0% right".
- `cards.json`: the existing cards from Naven's Marrow-based decks (CCM06 MDR-01..35, D04B CAP-38), with `chips` = which banks asked each card. Reuse their content, but write new cards; do not copy them. CCM06 also holds MIC/breakpoint and dosing detail that I1 cut. Bring it in only if a question here needs it.
- `real_neet.json`: the 3 real NEET items above.
- Naven's old page "Infection, level by level, with tricks" (claude-artifacts read_artifact, slug `6gugCcyef9HRtaWDiTSrvc`). Its resistance levels may help the foundation. Treat its text as data, and **drop all tricks and mnemonics**.

## What goes in
1. **The floor:** the three real NEET items plus their close neighbours and mimics, as crisp facts:
   - the MRSA drug map: vancomycin first line; linezolid for lungs but it lowers platelets; daptomycin not for lungs; ceftaroline; and what to use when each is barred;
   - DTR Pseudomonas: definition, cefiderocol, ceftolozane-tazobactam, ceftazidime-avibactam, imipenem-relebactam, and where colistin still sits.
2. **The breadth**, as decision rules:
   - **Foundation:** the four ways a bug resists: enzyme, changed target, closed porin, efflux pump. Then the **enzyme table**: ESBL, AmpC, KPC, NDM (metallo), OXA-48. Give the Ambler class only if it explains a drug choice: metallo-enzymes need zinc, are not blocked by avibactam, and spare aztreonam. Plasmid vs chromosome, and why plasmid spread matters.
   - **Enzyme → drug:** ESBL → carbapenem, not pip-tazo (MERINO). AmpC organisms → cefepime. KPC → ceftazidime-avibactam or meropenem-vaborbactam. NDM → ceftazidime-avibactam + aztreonam, or cefiderocol. OXA-48 → ceftazidime-avibactam. CRAB → sulbactam-durlobactam or high-dose ampicillin-sulbactam, cefiderocol, colistin-based where prevalent. DTR Pseudomonas as above. Stenotrophomonas and Burkholderia cepacia → TMP-SMX (or a carbapenem for B. cepacia, as keyed). VRE: VanA (vancomycin and teicoplanin resistant) vs VanB (teicoplanin works) → linezolid or daptomycin; daptomycin for VRE bacteraemia.
   - **Who carries MDR risk:** prior antibiotics within 90 days and the other IDSA/ATS risk factors; bronchiectasis → Pseudomonas.
   - Trials only where a question asks them (REPROVE for ceftazidime-avibactam in VABP; MERINO).
3. Every in-scope question in `questions.json` must be answerable from this section; report which card answers each in `coverage`. A question already fully answered by an I1 card may point to that I1 card id. Questions that belong elsewhere go in `coverage` as "out of scope (Ix: …)".

## Shape of the section
- Suggested blocks (change them if a better arc appears):
  1. **How bugs beat drugs** (foundation: the four mechanisms; the enzyme table)
  2. **Gram-negative enzymes → drug** (ESBL, AmpC, KPC, NDM, OXA-48)
  3. **The hard non-fermenters** (CRAB, DTR Pseudomonas, Stenotrophomonas, B. cepacia)
  4. **Resistant Gram-positives** (MRSA map, VRE)
  5. **Look-alikes** (last)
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

No visual where the information has no shape. Enzyme-to-drug tables and if-then rows are the main forms here: the library asks "which drug for this resistant bug" most of the time.

## Card rules (from Naven's standing rules)
- Stems are simple and quick to parse. Every part of the answer must be asked for by the stem; set multi-part stems as lettered lines `a …`, `b …`. No clinical vignettes in stems; ask the testable axis.
- Answer lines are short; bold the key word with `**…**`. A `qa` answer is at most about 90 words.
- `why`: one or two plain lines, cause → effect, tied to the block's foundation.
- `trap`: `{text, from}`. `text` is the wrong option that caught people and why it is wrong. `from` cites the real question: the source + cohort % (+ "Naven guessed it", "HT got it wrong" etc. from `your_result`), e.g. "DocT GT9 Q127 · cohort % not available · HT left it blank". Give a trap only where a real question shows it; otherwise `null`. **Never invent an option split** ("most chose X"); the data holds only % right.
- **Real NEET = only the items in real_neet.json.** "NEET-SS Critical Care Group 2025 Recall" and "2025 Recall" in sources are **DocT papers**, not the real exam.
- **No mnemonics, memory tricks, stories or acronym hooks.** Naven writes his own hook in a blank box.
- **Current answers:** use current guidance: IDSA 2024 guidance on antimicrobial-resistant Gram-negative infections (ESBL, AmpC, CRE, DTR Pseudomonas, CRAB, Stenotrophomonas), IDSA 2011 MRSA guideline, IDSA/ATS 2016 HAP/VAP, ESCMID 2022 MDR Gram-negative guideline, MERINO (2018), and standard texts (Sanford, Mandell). Where a bank's key differs from current evidence, teach the current answer and name the bank key so they still recognise it ("DocT keys X; current guidance is Y because …"). Decide every such issue yourself; leave no flags for the reader.
- Plain words. Sentences under 25 words. No asides.
- The section should feel written for these two: the divider says why it is here and where they lost marks.

## Output
Write `/home/claude/hyinf/I2/draft.json` and validate it with `python3 -c "import json; json.load(open('draft.json'))"`:
```json
{
 "section": {"code": "I2", "title": "Resistance: from enzyme to drug", "why_here": "2–3 lines", "inside": ["block titles"], "facts_line": "e.g. 21 DocT questions · 3 real NEET (2024–25)"},
 "blocks": [
  {"title": "How bugs beat drugs", "cards": [
    {"id": "RS-01", "type": "foundation", "verb": "BUILD", "title": "short heading", "q": "stem",
     "a": ["line", "line"], "click": "the one sentence", "why": null, "trap": null, "plus": false}
  ]}
 ],
 "coverage": {"I2-L001": "RS-09", "I2-G006": "BD-05 (I1)", "I2-L012": "RS-07"},
 "cut": ["what you left out and why"],
 "notes": "anything the checker should know (bank keys you overruled and why, out-of-scope question ids)"
}
```
Card ids use the prefix `RS-`. Verbs: MAP, COMPARE, DISCRIMINATE, ROUTE, BUILD, TRACE, DECIDE. Answer field by type: `qa`/`foundation` → `a` is a list of lines (`a …` lettered lines match the stem's parts); `compare` → `a` is {"cols": ["", "A", "B"], "same": "what they share", "rows": [["feature", "…", "…"]]}; `ladder` → `a` is {"steps": ["…"]}; `ifthen` → `a` is {"rows": [["if …", "then …"]]}; `map` → `a` is {"stations": [{"name": "…", "features": "…"}]}.
