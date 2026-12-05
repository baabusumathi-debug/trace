# Writer brief — REVISION deck (cluster method) · Resp & MV

Reusable for any already-studied system: change only the header block (deck name, section, clusters, traps, guidelines).

## Who it is for and what a revision card is
Naven and HT, final-year anaesthesia residents, sit NEET-SS DM Critical Care on **11 Dec 2026** (150 MCQs, +4/−1). They **already studied** this system about a month ago from good decks. What fades is the **numbers, cut-offs, list members and which-of-two-look-alikes**; the frame survives. This deck does not re-teach. Naven's worry: "if I test one fact, the fact next to it fades unnoticed". So:

- **One card = one cluster** of exam-tested points that belong together (what one exam answer needs in mind at once).
- They read the front, **say the whole set aloud**, then flip. A miss, a guess or a slow answer reopens the whole card.
- Pace: about **3–4 minutes a card**. Write for that.
- Built **questions → clusters → cards**. The old cards (`cards.json`) are only a source of wording and checked facts, never the frame.

## Inputs (in the section folder given in your task)
- `clusters.json`: cluster code → its question ids and its real-NEET items. **Follow it.** Every in-scope question in a cluster must be answerable from that cluster's card.
- `questions.json`: every library question (id, cluster, concept, concept_count, shape, stem, options, key, key_text, cohort_pct = % of DocT users right, DocT explanation, `your_result` for Naven/HT incl. the option they picked when wrong).
- `real_neet.json`: the **only** real-exam items. DocT's "NEET-SS Critical Care Group 2025 Recall" paper is a DocT paper, **not** the real exam: never call it real NEET.
- `cards.json`: the old Marrow-derived cards for this area + `bank_lines` (notes added from QBank hits). Pull wording and numbers from here when they agree with current guidance.
- `/home/claude/hyresp/CLUSTERS.md`: the full cluster list for the deck (so you know what neighbouring sections hold; do not duplicate their content except in the named synthesis cards).

## Card anatomy (exact fields)
- `id`: the cluster code given in your task (e.g. `R1-03`).
- `type`: `qa` | `compare` | `ladder` | `ifthen` | `map` | `foundation` (foundation only where your task allows one).
- `verb`: `"RECALL ALL"` (foundation: `"BUILD"`).
- `title`: the cluster name, short (≤ 8 words), e.g. "Severe ARDS: the rescue ladder".
- `count`: the number of items they must produce (integer). The last item of a list is the one that drops, so the count is printed on the front.
- `anchor`: **one plain sentence of mechanism** that lets them rebuild the set without re-teaching (e.g. "The ARDS lung is small, not stiff: every target protects the part still open."). No mnemonic, no wordplay.
- `q`: first line = the recall instruction ("Say every number before you flip." / "Name all seven and their points."), then the **lettered parts** `a …`, `b …` listing what must be recalled (each part short; the parts together = `count` items or groups; say "(5)" after a part that is itself a list). Stems must be quick to parse; every part of the answer is asked for by a part of `q`.
- `a`: the full set in the form the information has (below). **Bold every number and every key word** with `**…**`.
- `why`: one line — the reason behind the **most-forgotten** item in the set (not a summary).
- `trap`: `{"text": "...", "from": "..."}` or `null`. Only traps that really happened: a wrong option Naven/HT picked (`your_result`), a low-cohort question's tempting distractor, or the zone-scan items in your task. `text` names the wrong value/choice and the right one in one or two sentences, e.g. "Borrowed rule: external PEEP at 80% of auto-PEEP is for the *breathing* COPD patient's trigger work; the passive asthmatic needs a longer expiratory time." `from` = source, e.g. "DocT GT8 Q10 · you both picked 6" or "DocT GT9 Q83 · HT lost it" or "Zone scan 13 Nov · said 92–96%". **Never invent an option split** ("most chose X"): the data has only % right. If several traps, put the most costly one; a second may go as the last line of `a`.
- `plus`: true only where your task says.
- **No mnemonics, memory tricks, stories or acronym hooks** (the dashed box is for his own). A list may carry its count; that is not a mnemonic.

## The kind of information decides the form of `a`
| Information | type | `a` format |
|---|---|---|
| Lettered set of facts/numbers | `qa` | list of lines; lines starting `a `, `b ` match the stem's parts; `- ` bullets allowed |
| Look-alikes / options side by side | `compare` | `{"cols": ["", "A", "B", "C"], "same": "what they share", "rows": [["feature", "…", "…", "…"]]}` (≤ 7 rows × 4 cols, short cells) |
| Escalation / sequence | `ladder` | `{"steps": ["…", "…"]}` |
| Which-when | `ifthen` | `{"rows": [["if …", "then …"]]}` |
| Path / location | `map` | `{"stations": [{"name": "…", "features": "…"}]}` |
| Foundation (only if allowed) | `foundation` | list of 3–5 lines + `"click"`: one sentence |

## What goes in, what stays out
- **In:** what the cluster's questions and real items test: numbers, cut-offs, criteria, members of lists, drugs/doses, sequences, which-of-two, how a trace/scan looks → what it means (about a fifth of library questions show a scalar, lung US, capnogram or ABG: keep those as "looks like → means" rows).
- **Out:** explanation paragraphs, mechanisms beyond the anchor, and any detail **no question asks**. Within a cluster, the questions decide which aspects get space.
- **Single-ask long-tail facts** that would overload the card: put them on the section's `cut` list with the question id, unless they are real NEET (never cut real NEET).
- **Density:** aim for a card answerable in 3–4 minutes. Hard cap ~1,300 characters of answer JSON (`a` serialised); if a cluster cannot fit, say so in `notes` and propose a split (do not cram).
- **Current answers:** teach current guidance; where a bank key differs, teach current and name the key so they still recognise it ("DocT keys X; current guidance is Y because…"). Decide yourself; no flags for the reader. Guidelines to use: ARDSNet; ATS/ESICM/SCCM 2017 and 2023/24 ARDS guidance; 2023 global ARDS definition; ERS/ATS NIV 2017; ATS/CHEST 2017 liberation; ESICM 2023 ARDS; ELSO (2021 VV guideline, anticoagulation 2021/22); GOLD 2025; GINA 2025; ESC 2019 PE (+ 2023/24 updates if you know them); DAS 2015/2018 (ICU intubation 2018, extubation 2012); BTS oxygen 2017.
- Plain words, sentences < 25 words. British spelling (as the old cards).

## Output
Write `draft.json` in the section folder:
```json
{
 "section": {"code": "R1", "title": "…", "short": "…", "why_here": "2–3 lines: why this section, where they lost marks", "inside": ["card titles in order"], "facts_line": "e.g. 16 real NEET items · 106 library questions · 13 answers lost or guessed"},
 "blocks": [{"title": "…", "cards": [ {"id": "R1-01", "type": "qa", "verb": "RECALL ALL", "title": "…", "count": 7, "anchor": "…", "q": "Say every number before you flip.\na …\nb …", "a": [...], "why": "…", "trap": {"text": "…", "from": "…"}, "plus": false} ]}],
 "coverage": {"<question id>": "<card id>" or "cut" or "out of scope: reason", "...": "..."},
 "real_coverage": {"<year rid>": "<card id>"},
 "cut": ["<question id>: fact — why cut"],
 "notes": "bank keys overruled or qualified and why; anything the checker should know"
}
```
Validate it parses with `python3 -c "import json;json.load(open('…/draft.json'))"`. Do not render anything.

Reply with: card count and ids, coverage counts (card / cut / out of scope), real items not covered (should be none), bank keys overruled, and any card you think is too dense.
