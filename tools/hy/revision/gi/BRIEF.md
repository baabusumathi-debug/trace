# Writer brief — REVISION deck · GI, liver and pancreas (cluster method, plain style)

## Who it is for
Naven and HT, final-year anaesthesia residents, sit NEET-SS DM Critical Care on **11 Dec 2026** (150 MCQs, +4/-1). This is a REVISION deck: they have studied GI, liver and pancreas critical care and have about 1 day. Every card must be easy and efficient — one plain way to hold the whole set, nothing to decode.
Two lessons already learned and built in here:
1. Fronts that pack every cue become checklists that are slow to parse.
2. Backs squeezed into shorthand, arrows and fragments waste time decoding.

## Inputs (in your section folder work/<CODE>/)
- `questions.json` — the DocT library questions classified into this section: `stem`, `options`, `key`, `cohort_pct`, `ids` (how many times asked), `source`, `classification.concept`, `results` (Naven's and HT's recorded attempts: r = right sure, rg = right guessed, wg = wrong guessed, w = wrong sure, b = blank, with the option picked where recorded), 
- `real_neet.json` — **the only real-exam items. These are the floor: every one must be answered by a card, and the item must be visible as a bolded line in `a` or named in the `trap`. None may be cut.** DocT's "2025 Recall" paper is NOT the real exam.
- `losses.md` — every recorded loss or guess by Naven or HT in this section.
- `SECTION.md` — your fixed card list and your task.

## One card = one cluster
They read the front, say the whole set aloud, then flip. A miss, a guess or a slow answer reopens the whole card. About 3-5 minutes a card.

## Card fields
- `id` (card code, e.g. "G3-02"), `type` (`qa` | `compare` | `ladder` | `ifthen` | `map`), `verb` "RECALL ALL", `title` (<= 8 plain words), `count` = number of lettered parts.
- `anchor` — **the way to hold it**: ONE plain sentence of logic that rebuilds the set from a mechanism or a simple ordering principle. Example: "In cirrhosis the splanchnic bed dilates and steals the circulating volume, so every complication downstream (ascites, HRS, hyponatraemia) is the body defending a pressure it cannot hold." Logic and ordering hooks are wanted; **no mnemonics, no acronyms, no stories, no rhymes**.
- `q` — line 1: one plain question saying what the card is about. Then 3-7 short lettered parts, each a plain noun phrase ("a The definition and its time limits", "b The score that decides transplant"). A count in brackets only for a list checked member by member, e.g. "(4)". No numbers or answers on the front. Under ~350 characters.
- `a` — same letters and order as the front. Each part answered in one or two short **complete sentences** (subject and verb, joining words kept), numbers and key words in **bold**. Lists: a lead sentence, then `- ` bullets of a few plain words. No arrows (-> up down) or shorthand outside table cells. Spell out non-standard abbreviations once. A DocT key that differs from current guidance: "DocT's answer is X; current guidance is Y." **Hard cap ~1,700 characters for `a`** (check with python: len of the a text, or of json.dumps for structured answers). Aim for 1,200-1,500; if a cluster cannot fit in plain sentences, drop the least-asked detail to the cut list rather than compress the wording.
- `why` — one plain sentence: the reason behind the most-forgotten item.
- `trap` — `{"text","from"}`, a LIST of such objects when SECTION.md names more than one trap for the card, or null. Only real traps: an option Naven or HT actually picked (from `results`/`losses.md`), a low-cohort question's tempting distractor, or a trap named in your SECTION.md. `text` states the wrong choice and the right one in plain sentences. `from` cites the source, e.g. "DocT All India Mock 3 (2026) Q4 · Naven (1 Dec) and HT (6 Dec) both picked C, sure". Never invent an option split.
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
- **Cut list**: single-ask facts that no repeat, real item or recorded loss supports, and that would overload the card. For each write ONE plain line with its answer, ready to print, e.g. "Hepatic artery thrombosis after liver transplant presents with a sudden rise in transaminases and needs urgent Doppler and re-intervention or re-transplant." Put them in `cut` as `"<question id>: <the line>"`.
- **Do not trust the DocT answer keys as truth.** Check each key you rely on against current guidance before it becomes a bolded line or a trap; if the key is wrong or loosely worded, write the correct fact and say "DocT's answer is X; current guidance is Y". Guidance: EASL 2017 ALF and EASL 2018 decompensated cirrhosis; EASL-CLIF ACLF; AASLD 2021 HRS/ascites and ICA 2019 HRS-AKI criteria; AASLD/EASL HE 2014 and EASL 2022 HE; Baveno VII (2022) for portal hypertension; ERS task force / ILTS 2016 for HPS and PoPH; revised Atlanta 2012, AGA 2024 and ACG 2024 pancreatitis, IAP/APA 2013; ESGE 2020 post-ERCP pancreatitis; ESPEN 2023 ICU nutrition, ASPEN/SCCM 2022; WSACS 2013; ACG/ESGE/International Consensus for upper GI bleeding, ACG 2023 lower GI bleeding; ECCO/ACG/BSG for acute severe UC; Zargar classification; SHEA/SCCM for stress ulcer prophylaxis (SUP-ICU, REVISE 2024).
- Plain words, sentences under 25 words, British spelling.
- Plain-language style (same as resp REWRITE.md): fronts are one plain question plus 3-7 short noun-phrase parts that read instantly; backs answer each part in one or two short complete sentences, joining words kept, no arrows or fragments, non-standard abbreviations spelled out once.

## Output
Write `draft.json` in your section folder:
```json
{"section": {"code": "G3", "title": "...", "short": "...", "foundation": "2-3 plain sentences: the backbone idea that ties this section together (printed on the divider page)", "why_here": "2 lines: what the real paper asks here and where you two lost marks", "inside": ["card titles"], "facts_line": "e.g. 2 real NEET items · 34 library questions · 5 answers lost or guessed"},
 "blocks": [{"title": "...", "cards": [ ... ]}],
 "coverage": {"<question id>": "<card id>" | "cut" | "out of scope: reason"},
 "real_coverage": {"<rid>": "<card id>"},
 "cut": ["<question id>: <one plain line with the answer>"],
 "notes": "keys overruled and why; anything the checker should know"}
```
Validate it parses. Do not render. Validate that every `a` is under ~1,700 characters. Reply with: card ids, part counts and answer lengths, coverage counts (card / cut / out of scope), real items not covered (**must be none**), keys overruled.
