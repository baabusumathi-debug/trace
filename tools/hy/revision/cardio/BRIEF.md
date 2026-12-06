# Writer brief — REVISION deck · Cardiac critical care (cluster method, plain style)

## Who it is for
Naven and HT, final-year anaesthesia residents, sit NEET-SS DM Critical Care on **11 Dec 2026** (150 MCQs, +4/−1). They studied cardiology before but it is their **weak** system: Naven knew 37% of cardiac GT questions outright, HT 46%. Naven finds cardiology "grilling" and asked for cards that are **easy and efficient**: each card must teach an easy way to hold the set, in plain language, with nothing to decode. The respiratory deck taught us two lessons, both built in here:
1. Fronts that pack every cue become checklists that are slow to parse.
2. Backs squeezed into shorthand, arrows and fragments waste time decoding.

## Inputs (in your section folder)
- `clusters.json` (cluster → question ids and real-NEET items) — **follow it**; every question in a cluster must be answerable from its card (or go on the cut list).
- `questions.json` (stem, options, key, key_text, cohort_pct, DocT explanation, `your_result` incl. the option picked when wrong), `real_neet.json` (the only real-exam items; DocT's "2025 Recall" paper is NOT real NEET), `cards.json` (old Marrow-derived cards: a source of checked wording and numbers, never the frame).
- `/home/claude/hycard/CLUSTERS.md` for the whole deck plan (do not duplicate neighbouring sections except in synthesis cards).

## One card = one cluster
They read the front, say the whole set aloud, then flip. A miss, a guess or a slow answer reopens the whole card. About 3–5 minutes a card.

## Card fields
- `id` (cluster code), `type` (`qa` | `compare` | `ladder` | `ifthen` | `map`), `verb` "RECALL ALL", `title` (≤ 8 plain words), `count` = number of lettered parts.
- `anchor` — **the way to hold it**: ONE plain sentence of logic that rebuilds the whole set from the backbone (preload, afterload, contractility, rhythm) or from a simple ordering principle. Example: "Types 1 and 2 are the disease (plaque vs supply–demand), type 3 is death before blood is drawn, and types 4 and 5 are procedures, the smaller one first: PCI is 4, CABG is 5." Another: "Levosimendan and milrinone act beyond the beta receptor, so they still work when a beta-blocker sits on it." It may reveal the structure but should not list every answer. Logic and ordering hooks are wanted; no acronyms, no stories, no rhymes.
- `q` — line 1: one plain question that says what the card is about. Then 3–7 short lettered parts, each a plain noun phrase ("a The five types of MI", "b Where troponin rises without a plaque problem"). A count in brackets only for a list checked member by member, e.g. "(5)". No numbers or answers on the front. Under ~350 characters.
- `a` — same letters and order as the front. Each part answered in one or two short **complete sentences** (subject and verb, joining words kept), numbers and key words in **bold**. Lists: a lead sentence, then `- ` bullets of a few plain words. No arrows (→ ↑ ↓) or shorthand outside table cells. Spell out non-standard abbreviations once. A DocT key that differs from current guidance: "DocT's answer is X; current guidance is Y." Aim for ≤ ~1,300 characters; if a cluster cannot fit in plain sentences, **split it** into two cards (ids `<code>a`/`<code>b` noted in `notes`) rather than compress.
- `why` — one plain sentence: the reason behind the most-forgotten item.
- `trap` — `{"text","from"}` or null. Only real traps: an option Naven/HT actually picked (from `your_result`), a low-cohort question's tempting distractor, or the borrowed-rule errors listed in your section task. `text` says the wrong choice and the right one in plain sentences. `from` cites the source, e.g. "DocT All India Mock 3 Q24 · Naven picked hydralazine". Never invent an option split.
- `plus`: true only where the task says.

## Form follows the information
| Information | type | `a` |
|---|---|---|
| Set of facts | `qa` | lettered lines `a …`, `b …` |
| Look-alikes / conditions side by side | `compare` | `{"cols":["", "A","B","C"], "same":"what they share (plain sentence)", "rows":[["a Label","…","…","…"]]}` ≤ 7 rows × 4 cols, plain short phrases |
| Sequence / escalation | `ladder` | `{"steps":["a …","b …"]}` one plain sentence each |
| Which-when | `ifthen` | `{"rows":[["a If …","Then …"]]}` |

## What goes in
- Everything the cluster's questions and real items test. Real NEET items are never cut.
- **Cut list**: single-ask facts that no repeat, real item or loss supports, and that would overload the card. For each, write ONE plain line with its answer, ready to print, e.g. "Dressler syndrome is pericarditis 2–10 weeks after MI; treat with aspirin or NSAID." Put them in `cut` as `"<question id>: <the line>"`.
- Current guidance (decide yourself; name the DocT key when it differs): AHA/ERC 2020–2025 resuscitation and post-arrest (incl. 2025 updates if you know them), ESC 2023 ACS, 2024 ESC/ACC dissection and hypertension, ESC 2021/2023 HF, SCAI shock stages, ESC 2019 SVT, AHA 2018 bradycardia, ESC 2020/2024 AF, UDMI 4 (2018), ESC 2022 VA/SCD, AHA/ASA 2022 ICH, ACOG for pregnancy.
- Plain words, sentences < 25 words, British spelling.

## Output
Write `draft.json` in your section folder:
```json
{"section": {"code": "C1", "title": "...", "short": "...", "foundation": "2–3 plain sentences: the backbone idea that ties this section together (printed on the divider page)", "why_here": "2 lines: what the real paper asks here and where you two lost marks", "inside": ["card titles"], "facts_line": "e.g. 8 real NEET items · 81 library questions · 10 answers lost or guessed"},
 "blocks": [{"title": "...", "cards": [ ... ]}],
 "coverage": {"<question id>": "<card id>" | "cut" | "out of scope: reason"},
 "real_coverage": {"<year rid>": "<card id>"},
 "cut": ["<question id>: <one plain line with the answer>"],
 "notes": "keys overruled and why; splits; anything the checker should know"}
```
Validate it parses. Do not render. Reply with: card ids and part counts, coverage counts (card / cut / out of scope), real items not covered (should be none), keys overruled, any split.
