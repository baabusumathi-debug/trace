# Writer brief — HY Infection deck, section 7 "Infections by site, and tropical fevers"

## Who it is for
Naven and HT, two final-year anaesthesia residents, sit NEET-SS DM Critical Care on 11 Dec 2026 (150 MCQs, +4/−1). They read this deck as a PDF (HT) and in their card app (Naven), at about 7–8 minutes per card. It must work for someone **meeting the topic fresh**. No term may be used before it is built, and nobody should need to look anything up or ask an AI to understand a card.

This is the last section (7) of one complete infection high-yield deck. The approved reference for voice, card shapes, trap style and density is the neuro deck's section 1: read /home/claude/trace/tools/hy/neuro/N1/final_nmd_trim.json first and match it. **Then read the finished sections of this deck in full: /home/claude/hyinf/I1/final.json to I6/final.json** (for any that has no final yet, read its draft.json, and wait for the final for up to 20 minutes, `sleep 60` between checks). You may use every term they build. Do not re-teach them; point back in a `why` line when useful. Do not contradict them.

## Scope rule for this section (agreed with Naven, 4 Dec)
The real exam asked **nothing** here (0 of 30 infection items), but the DocT library asked it 134 times. So this section is **neither short nor exhaustive. Budget: about 24–28 cards, hard ceiling 30.** For each topic ask: *"If NEET asked this, what would the ICU-side question be?"* Cover that: the rule that decides a drug, a duration, source control or a threshold. Also cover **every GT question Naven or HT lost or guessed** (listed below) and **every concept the library repeats**. A single-ask fact that would never become an ICU one-liner may go on the cut list; record it in `coverage` as "cut (single-ask, non-ICU)". This is the one section where coverage does not beat the cap.

Already taught elsewhere, so point coverage there and do not re-teach:
- **Botulism** (diagnosis, antitoxin, incremental response on repetitive stimulation) → neuro deck section N1. Mark it "out of scope (neuro N1)".
- **Meningococcaemia and terminal complement deficiency, asplenia** → I6 (and I3 IU-24 for splenectomy vaccines). Point to those card ids.
- **CAUTI** → I3 IU-18. **SARS-CoV-2 ACE2** → I4.
- Meningitis and encephalitis are in the neuro deck (N2).

**There is no endocarditis source deck.** Write the endocarditis cards from the questions and current guidance (AHA 2015 scientific statement, ESC 2023 endocarditis guideline including its modified Duke/ISCVID 2023 criteria).

**Assume the reader has no structure for this topic.** The section opens with **the four questions for every infected patient**: is it real → which site and host → which bug and resistance → which drug, dose and duration, plus taking out the source. Every later card answers those four for its site. Look-alike pairs go last. Pairs for this section, from what was lost:
- **Bug after TAVI / early prosthetic valve:** Enterococcus vs viridans strep (Naven picked viridans strep).
- **Lemierre by organism:** Fusobacterium vs Staph aureus (Naven picked Staph aureus).
- **Staph vs strep toxic shock** (Naven picked "profound neutropenia" over toxin-mediated disease).
- **Enterococcal prosthetic-valve endocarditis duration:** 6 weeks vs 10 days (Naven picked 10 days).
- **IVDU right-sided endocarditis signs** vs pulmonary hypertension (Naven picked pulmonary hypertension).
- **Dog bite:** ampicillin-sulbactam vs clindamycin alone (Naven picked clindamycin alone).

## Why this section exists (put this, in your words, on the section divider)
- The real NEET-SS asked none of these in 2024–25, but DocT asks them constantly (134 questions). If NEET does ask, it will be an ICU-side one-liner: which drug, how long, when to operate.
- Naven lost or guessed most of the endocarditis and soft-tissue questions in the 1 Dec mock: TAVI enterococcus, enterococcal duration, IVDU signs, Lemierre, dog bite, staph toxic shock, Babesia. Naven and HT both lost terminal complement deficiency (GT7) and botulism's incremental response (GT7).
- The library's most repeated items: emphysematous pyelonephritis (6), Lemierre (3), dengue fluids (3), necrotising fasciitis → urgent debridement (3), and SBP → third-generation cephalosporin (3).

## Inputs (all in /home/claude/hyinf/I7/)
- `questions.json`: 134 questions (`I7-Lnnn` library, `I7-Gnnn` GT; topics SITE 87, VIR 26, TROP 21) with stem, options, key, cohort % right, DocT's explanation, source, `concept`, `concept_count`, `shape`, and `your_result`. **A cohort of 0 means the cohort % is unknown, not 0% right.** Write "cohort % not available".
- `cards.json`: the existing cards from Naven's Marrow-based decks (CCM09 leptospirosis and rickettsia, CCM10 dengue, SEP01B SEP-13 urosepsis), with `chips`. Reuse their content, but write new cards; do not copy them.
- `real_neet.json`: empty for this section.

## What goes in (suggested blocks; change them if a better arc appears)
1. **The four questions** (foundation; source control as the fourth half).
2. **Endocarditis:** bug by setting (native: Staph aureus; IVDU: right-sided, tricuspid; early prosthetic or TAVI: Staph, CoNS, Enterococcus; viridans strep); modified Duke criteria in brief; TEE indications; drug and duration by organism (MSSA: cefazolin or anti-staph penicillin; MRSA: vancomycin, or daptomycin for persistent bacteraemia; viridans strep: ceftriaxone, no gentamicin in CKD; Enterococcus: ampicillin + gentamicin or ceftriaxone, 6 weeks for a prosthetic valve); surgery indications (abscess, heart failure, uncontrolled infection, embolism with large vegetation).
3. **Skin and soft tissue:** necrotising fasciitis (pain out of proportion, pus not the hallmark, LRINEC in brief, urgent debridement, broad cover + clindamycin for toxin); Fournier and SGLT2 inhibitors; Vibrio after seawater (doxycycline + ceftazidime); clostridial myonecrosis and gas gangrene; toxic shock, staph vs strep, plus C. sordellii after abortion; bites (ampicillin-sulbactam; Capnocytophaga in asplenia).
4. **Abdomen and urine:** SBP (PMN >250, monomicrobial E. coli, third-generation cephalosporin, albumin on days 1 and 3); cirrhosis infection and ACLF; secondary peritonitis (ceftriaxone + metronidazole; anaerobes; about 4 days after source control, STOP-IT — consistent with I1); infected pancreatic necrosis; emphysematous pyelonephritis (gas in the parenchyma, diabetes); persistent pyelonephritis fever.
5. **Neck and chest spaces:** Lemierre (Fusobacterium, internal jugular thrombophlebitis); deep neck infection; mediastinitis after sternotomy vs after oesophageal injury; orbital cellulitis.
6. **Tropical fevers and other ICU infections:** one tropical table — severe malaria (criteria incl. hypoglycaemia; IV artesunate, no renal adjustment), dengue (phases, critical phase, judicious fluids), leptospirosis (Weil disease), scrub typhus and rickettsiae (doxycycline), typhoid only if asked, melioidosis only if asked. Add a second small card only if needed: Babesia (tetrads), visceral leishmaniasis (liposomal amphotericin), anthrax (ciprofloxacin), viral haemorrhagic fevers (supportive), chikungunya. TB in the ICU, small: bactericidal vs bacteriostatic drugs, isoniazid hepatotoxicity and sequential reintroduction, TB-IRIS in HIV, atypical radiology in immunodeficiency.
7. **Look-alikes** (last).

## Shape of the section
- Each block opens with a foundation card where it needs one; later cards' `why` lines tie back to it. One foundation may serve two blocks.
- Blocks and the cards inside them run in teaching order. Mark lower-yield cards `"plus": true`. With the 30-card ceiling, expect about a quarter to be plus.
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

No visual where the information has no shape. Here the forms are mostly if-then rows (setting → bug → drug → duration), compare tables for the pairs, one tropical table, and a ladder for surgery or source-control decisions.

## Card rules (from Naven's standing rules)
- Stems are simple and quick to parse. Every part of the answer must be asked for by the stem; set multi-part stems as lettered lines `a …`, `b …`. No clinical vignettes in stems; ask the testable axis.
- Answer lines are short; bold the key word with `**…**`. A `qa` answer is at most about 90 words.
- `why`: one or two plain lines, cause → effect, tied to the block's foundation.
- `trap`: `{text, from}`. `text` is the wrong option that caught people and why it is wrong. `from` cites the real question: the source + cohort % (+ "Naven guessed it", "HT got it wrong" etc. from `your_result`), e.g. "DocT Group GT 1 Dec Q75 · 41% right · Naven picked viridans strep". Give a trap only where a real question shows it; otherwise `null`. **Never invent an option split** ("most chose X"); the data holds only % right.
- **Real NEET = only the items in real_neet.json.** "NEET-SS Critical Care Group 2025 Recall" and "2025 Recall" in sources are **DocT papers**, not the real exam.
- **No mnemonics, memory tricks, stories or acronym hooks.** Naven writes his own hook in a blank box.
- **Current answers:** use current guidance: AHA 2015 IE statement and ESC 2023 IE guideline (Duke-ISCVID 2023), IDSA 2014 skin and soft-tissue guideline, SIS/IDSA 2010 and SIS 2017 intra-abdominal guidance, AASLD/EASL SBP guidance, WHO 2024 malaria guidelines, WHO / India NVBDCP dengue guidance, Indian (ICMR/ISCCM) tropical fever guidance, ATS/CDC/IDSA TB guidance, and standard texts. Where a bank's key differs from current evidence, teach the current answer and name the bank key so they still recognise it ("DocT keys X; current guidance is Y because …"). Decide every such issue yourself; leave no flags for the reader.
- Plain words. Sentences under 25 words. No asides.
- The section should feel written for these two: the divider says why it is here and where they lost marks.

## Output
Write `/home/claude/hyinf/I7/draft.json` and validate it with `python3 -c "import json; json.load(open('draft.json'))"`:
```json
{
 "section": {"code": "I7", "title": "Infections by site, and tropical fevers", "why_here": "2–3 lines", "inside": ["block titles"], "facts_line": "e.g. 134 DocT questions · not asked by real NEET 2024–25"},
 "blocks": [
  {"title": "The four questions", "cards": [
    {"id": "SI-01", "type": "foundation", "verb": "BUILD", "title": "short heading", "q": "stem",
     "a": ["line", "line"], "click": "the one sentence", "why": null, "trap": null, "plus": false}
  ]}
 ],
 "coverage": {"I7-L001": "SI-05", "I7-G013": "out of scope (neuro N1)", "I7-L099": "cut (single-ask, non-ICU)"},
 "cut": ["what you left out and why"],
 "notes": "anything the checker should know (bank keys you overruled and why, out-of-scope question ids)"
}
```
Card ids use the prefix `SI-`. Verbs: MAP, COMPARE, DISCRIMINATE, ROUTE, BUILD, TRACE, DECIDE. Answer field by type: `qa`/`foundation` → `a` is a list of lines (`a …` lettered lines match the stem's parts); `compare` → `a` is {"cols": ["", "A", "B"], "same": "what they share", "rows": [["feature", "…", "…"]]}; `ladder` → `a` is {"steps": ["…"]}; `ifthen` → `a` is {"rows": [["if …", "then …"]]}; `map` → `a` is {"stations": [{"name": "…", "features": "…"}]}.
