# Writer brief — REVISION deck · Renal and CRRT (cluster method, plain style)

## Who it is for
Naven and HT, final-year anaesthesia residents, sit NEET-SS DM Critical Care on **Fri 11 Dec 2026** (150 MCQs, +4/−1). They studied renal and RRT about a month ago from Marrow-derived decks (RENAL01–04). What fades is numbers, cut-offs and which-of-two-look-alikes. On GT renal questions Naven was sure and right on only 7 of 32 appearances: 16 right **guesses**, 9 wrong. The job of every card is to turn a guess into certainty. This is the last renal pass before the exam: cards must be **easy and quick to read**. Two lessons from the respiratory deck are built in:
1. Fronts that pack every cue become checklists that are slow to parse.
2. Backs squeezed into shorthand, arrows and fragments waste time decoding.

## Inputs (in your section folder)
- `clusters.json` (cluster → title, question ids, real-NEET ids). **Follow it**: one card per cluster (split only if it cannot fit, see below). Every question in a cluster must be answerable from its card, or go on the cut list, or be marked out of scope.
- `questions.json` (stem, options, key, cohort_pct, DocT explanation, `your_result`: per GT appearance Naven's/HT's result r = right sure, rg = right guessed, wg = wrong guessed, w = wrong sure, b = blank, plus picks where known).
- `real_neet.json` — the **only** real-exam items. DocT's "2025 Recall" paper is NOT real NEET.
- `OLDCARDS.txt` — where the old cards are (reference for checked wording/numbers, never the frame).
- `/home/claude/hyrenal/CLUSTERS.md` — the whole deck plan. Do not duplicate neighbouring sections except in a synthesis card.

## Scope notes
- Acid-base and electrolytes are a **separate deck**. Here only the bridge points: hyperkalaemia and metabolic acidosis as dialysis triggers, citrate (accumulation, hypocalcaemia), hypophosphataemia/hypokalaemia on CRRT.
- Some clusters have few or no library questions (timing trials, CRRT dose, troubleshooting) but Naven asked for them. Build those from current guidance with the details an MCQ would test; keep them tight.
- Candiduria/emphysematous pyelonephritis antibiotic choice belongs to the infection deck; keep only the renal/urological decision here.

## One card = one cluster
They read the front, say the whole set aloud, then flip. A miss, a guess or a slow answer reopens the whole card. About 3–5 minutes a card.

## Card fields
- `id` (cluster code, e.g. "K1-03"), `type` (`qa` | `compare` | `ladder` | `ifthen`), `verb` "RECALL ALL", `title` (≤ 8 plain words), `count` = number of lettered parts.
- `anchor` — **the way to hold it**: ONE plain sentence of logic that rebuilds the whole set (from the backbone: blood flow to the kidney → filter → tubule → outflow; or for RRT: what moves solute — diffusion for small, convection for middle — and what the circuit needs). Example: "A tubule that still works holds on to sodium, so a low FENa means the kidney is under-filled, not damaged." It may reveal the structure but should not list every answer. Logic and ordering, no acronyms, no stories, no rhymes, no mnemonics.
- `q` — line 1: one plain question that says what the card is about. Then 3–7 short lettered parts, each a plain noun phrase ("a The three KDIGO stages by creatinine", "b The urine output rule"). A count in brackets only for a list checked member by member, e.g. "(4)". No numbers or answers on the front. Under ~350 characters. Every item on the back must have a cue on the front (the last item of a list is the one that drops).
- `a` — same letters and order as the front. Each part answered in one or two short **complete sentences** (subject and verb, joining words kept), numbers and key words in **bold**. Lists: a lead sentence, then `- ` bullets of a few plain words. No arrows (→ ↑ ↓) or shorthand outside table cells. Spell out non-standard abbreviations once (AKI, RRT, CRRT, IHD, ICU, ECG are standard). A DocT key that differs from current guidance: "DocT's answer is X; current guidance is Y." Aim for ≤ ~1,300 characters; if a cluster cannot fit in plain sentences, **split it** into two cards (ids `<code>a`/`<code>b`, noted in `notes`) rather than compress.
- `why` — one plain sentence: the reason behind the most-forgotten item.
- `trap` — `{"text","from"}` or null. Only real traps: an option Naven/HT actually picked or guessed (from `your_result`), a low-cohort question's tempting distractor, or a classic borrowed-rule error. `text` says the wrong choice and the right one in plain sentences. `from` cites the source, e.g. "DocT GT7 · Naven guessed wrong" or "DocT QBank · cohort 31%". Never invent an option split.
- `plus`: true for K2-07, K6-01, K6-02 (lower yield, skip if behind).
- Trials: one line each, trial name + exactly the point to take away (Naven's rule), kept apart from the mechanism.

## Form follows the information
| Information | type | `a` |
|---|---|---|
| Set of facts | `qa` | lettered lines `a …`, `b …` (a list of strings, or one string with newlines) |
| Look-alikes side by side | `compare` | `{"cols":["", "A","B","C"], "same":"what they share (plain sentence)", "rows":[["a Label","…","…","…"]]}` ≤ 7 rows × 4 cols, plain short phrases |
| Sequence / escalation | `ladder` | `{"steps":["a …","b …"]}` one plain sentence each |
| Which-when | `ifthen` | `{"rows":[["a If …","Then …"]]}` |

## What goes in
- Everything the cluster's questions and real items test. Real NEET items are never cut.
- **Cut list**: single-ask facts no repeat, real item or loss supports, that would overload the card. ONE plain line each with its answer, ready to print, e.g. "Retroperitoneal fibrosis is best imaged with CT; it starts around the aortic bifurcation." Put them in `cut` as `"<question id>: <the line>"`.
- Current guidance (decide yourself; name the DocT key when it differs): KDIGO 2012 AKI and its 2023/2024 updates and consensus (ADQI), ICA/ADQI 2024 HRS-AKI, WSACS 2013 abdominal compartment, ACR-NKF 2020 contrast consensus, KDIGO/EXTRIP for extracorporeal removal, AKIKI/AKIKI-2/ELAIN/IDEAL-ICU/STARRT-AKI, RENAL/ATN dose trials, SSC 2021 for sepsis fluids.
- Plain words, sentences < 25 words, British spelling.

## Output
Write `draft.json` in your section folder:
```json
{"section": {"code": "K1", "title": "...", "short": "...", "foundation": "2–3 plain sentences: the backbone idea that ties this section together (printed on the divider page)", "why_here": "2 lines: what the real paper asks here and where you two lost marks", "inside": ["card titles"], "facts_line": "e.g. 2 real NEET items · 42 library questions · 3 answers lost or guessed"},
 "blocks": [{"title": "...", "cards": [ ... ]}],
 "coverage": {"<question id>": "<card id>" | "cut" | "out of scope: reason"},
 "real_coverage": {"<rid>": "<card id>"},
 "cut": ["<question id>: <one plain line with the answer>"],
 "notes": "keys overruled and why; splits; anything the checker should know"}
```
Validate it parses (python). Do not render. Reply with: card ids and part counts, coverage counts (card / cut / out of scope), real items not covered (should be none), keys overruled, any split.
