# Writer brief — REVISION deck · Toxicology (cluster method, plain style)

## Who it is for
Naven and HT, final-year anaesthesia residents, sit NEET-SS DM Critical Care on **11 Dec 2026** (150 MCQs, +4/-1). This is a REVISION deck: they have studied toxicology and have 1.5 days. Every card must be easy and efficient — one plain way to hold the whole set, nothing to decode.
Two lessons already learned and built in here:
1. Fronts that pack every cue become checklists that are slow to parse.
2. Backs squeezed into shorthand, arrows and fragments waste time decoding.

## Inputs (in your section folder work/<CODE>/)
- `questions.json` — the DocT library questions classified into this section: `stem`, `options`, `key`, `cohort_pct`, `ids` (how many times asked), `source`, `classification.concept`, `results` (Naven's and HT's recorded attempts: r = right sure, rg = right guessed, wg = wrong guessed, w = wrong sure, b = blank, with the option picked where recorded), and for section T13/T10/T12/T6 a `misc_group` hint.
- `real_neet.json` — **the only real-exam items. These are the floor: every one must be answered by a card, and the item must be visible as a bolded line in `a` or named in the `trap`. None may be cut.** DocT's "2025 Recall" paper is NOT the real exam.
- `losses.md` — every recorded loss or guess by Naven or HT in this section.
- `SECTION.md` — your fixed card list and your task.

## One card = one cluster
They read the front, say the whole set aloud, then flip. A miss, a guess or a slow answer reopens the whole card. About 3-5 minutes a card.

## Card fields
- `id` (card code, e.g. "T5-02"), `type` (`qa` | `compare` | `ladder` | `ifthen` | `map`), `verb` "RECALL ALL", `title` (<= 8 plain words), `count` = number of lettered parts.
- `anchor` — **the way to hold it**: ONE plain sentence of logic that rebuilds the set from a mechanism or a simple ordering principle. Example: "Every toxic alcohol raises the osmolal gap first and the anion gap later, because the parent alcohol is the osmole and its acid metabolite is the acid." Logic and ordering hooks are wanted; **no mnemonics, no acronyms, no stories, no rhymes**.
- `q` — line 1: one plain question saying what the card is about. Then 3-7 short lettered parts, each a plain noun phrase ("a The antidote and its dose", "b What the pupils look like"). A count in brackets only for a list checked member by member, e.g. "(4)". No numbers or answers on the front. Under ~350 characters.
- `a` — same letters and order as the front. Each part answered in one or two short **complete sentences** (subject and verb, joining words kept), numbers and key words in **bold**. Lists: a lead sentence, then `- ` bullets of a few plain words. No arrows (-> up down) or shorthand outside table cells. Spell out non-standard abbreviations once. A DocT key that differs from current guidance: "DocT's answer is X; current guidance is Y." Aim for <= ~1,300 characters; if a cluster cannot fit in plain sentences, drop the least-asked detail to the cut list rather than compress the wording.
- `why` — one plain sentence: the reason behind the most-forgotten item.
- `trap` — `{"text","from"}` or null. Only real traps: an option Naven or HT actually picked (from `results`/`losses.md`), a low-cohort question's tempting distractor, or a trap named in your SECTION.md. `text` states the wrong choice and the right one in plain sentences. `from` cites the source, e.g. "DocT GT8 · Naven picked A (lead level alone)". Never invent an option split.
- `plus`: true only where SECTION.md says.

## Form follows the information
| Information | type | `a` |
|---|---|---|
| Set of facts | `qa` | lettered lines `a ...`, `b ...` |
| Look-alikes / conditions side by side | `compare` | `{"cols":["", "A","B","C"], "same":"what they share (plain sentence)", "rows":[["a Label","...","...","..."]]}` <= 7 rows x 4 cols, plain short phrases |
| Sequence / escalation | `ladder` | `{"steps":["a ...","b ..."]}` one plain sentence each |
| Which-when | `ifthen` | `{"rows":[["a If ...","Then ..."]]}` |

## What goes in
- Everything the cluster's questions and real items test. **Real NEET items are never cut.**
- Weight by how often it is asked (`ids` length, repeats across papers), by low `cohort_pct`, and by Naven's and HT's recorded losses.
- **Cut list**: single-ask facts that no repeat, real item or recorded loss supports, and that would overload the card. For each write ONE plain line with its answer, ready to print, e.g. "Elemental mercury swallowed from a broken thermometer is almost always benign; it is vapour and salts that poison." Put them in `cut` as `"<question id>: <the line>"`.
- Current guidance, decided by you, naming the DocT key when it differs: AHA/ERC 2020-2025 resuscitation, ASHP/AACT antidote guidance, EAPCCT/AACT position papers on decontamination (charcoal, lavage, urine alkalinisation), ExTRIP for extracorporeal removal, King's College criteria, ACMT/AAP on HIET and lipid emulsion, Indian national snakebite protocol (2024) and WHO SEARO for antivenom, SCCM/ACCM poisoning statements.
- Plain words, sentences under 25 words, British spelling.

## Output
Write `draft.json` in your section folder:
```json
{"section": {"code": "T5", "title": "...", "short": "...", "foundation": "2-3 plain sentences: the backbone idea that ties this section together (printed on the divider page)", "why_here": "2 lines: what the real paper asks here and where you two lost marks", "inside": ["card titles"], "facts_line": "e.g. 2 real NEET items · 34 library questions · 15 answers lost or guessed"},
 "blocks": [{"title": "...", "cards": [ ... ]}],
 "coverage": {"<question id>": "<card id>" | "cut" | "out of scope: reason"},
 "real_coverage": {"<rid>": "<card id>"},
 "cut": ["<question id>: <one plain line with the answer>"],
 "notes": "keys overruled and why; anything the checker should know"}
```
Validate it parses. Do not render. Reply with: card ids and part counts, coverage counts (card / cut / out of scope), real items not covered (**must be none**), keys overruled.
