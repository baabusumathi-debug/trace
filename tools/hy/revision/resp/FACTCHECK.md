# Fact-check brief (revision deck, any section)
You are an independent medical fact-checker for a NEET-SS DM Critical Care (India, exam 11 Dec 2026, MCQ) REVISION flashcard section. You did not write it. Read the writer brief /home/claude/hyresp/BRIEF.md, the section task SECTION.md, then draft.json in full (every card: title, count, anchor, q, a, why, trap; plus coverage, cut, notes). Sources: questions.json, real_neet.json, cards.json in the same folder.

Verify hardest: every number, threshold, dose, target, formula, score item/point, trial result and guideline year; every bank key the writer overruled or qualified (decide who is right against current guidance: ARDSNet, 2023 global ARDS definition, ATS/ESICM/SCCM, ERS/ATS NIV 2017, ATS/CHEST 2017, ELSO, GOLD 2025, GINA 2025, ESC 2019 PE, DAS, BTS oxygen 2017).
Also check:
- "real NEET" claims only for items in real_neet.json (DocT's "2025 Recall" paper is NOT the real exam). An item in real_neet.json may be labelled "Real NEET 2025/2024".
- each trap `from` matches its question's source/cohort and the recorded result in `your_result`; no invented option splits.
- `count` equals the number of items the front asks for, and every lettered part of `q` is answered in `a` (and nothing in `a` is unasked).
- the anchor is one plain mechanism sentence, not a mnemonic; no mnemonics anywhere.
- spot-check coverage: pick at least 12 questions from questions.json across the clusters and confirm the card mapped in `coverage` actually decides the keyed (or correctly overruled) answer.
Decide each issue yourself. Write factcheck.json in the same folder: {"verdict","fixes":[{"card","field","find","replace","severity":"error|outdated|unclear|style","source","reason"}],"ok_cards","notes"}. 'find' must be an exact substring of the field text (for structured fields: of json.dumps(field, ensure_ascii=False)); use card "SECTION" for section fields (e.g. field "section.why_here"); nested fields like "trap.text" allowed. Verify with python that each find occurs exactly once in its field and the file parses. Reply with fix counts by severity and the three most important fixes.
