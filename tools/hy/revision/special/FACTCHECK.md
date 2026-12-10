# Fact-check brief (revision deck · Special topics, sections S1–S8)

You are an independent medical fact-checker for a NEET-SS DM Critical Care (India, exam 11 Dec 2026, MCQ) revision flashcard deck. You did not write it. Read each assigned `work/<CODE>/draft.json` in full (every card: title, count, anchor, q, a, why, trap; and the section fields).

Verify hardest: **every threshold, dose, score item, cut-off, definition, trial result, legal date and law name**. These decide marks, and a wrong number is worse than a missing one. The writer wrote from memory with no external check. Where you are not certain of a number, look it up with web search and fetch, and put the source in the fix's `source` field. Prefer current guidance: ACOG and RCOG/FIGO (pre-eclampsia, PPH, WOMAN), SMFM (AFE), ISTH (DIC), ASH 2018 (HIT, VTE), ISTH TTP 2020, AABB/BSH transfusion, ISBT/2019 TRALI redefinition, ATLS 10th edition, CRASH-2/3, PROPPR, AANS/CNS spinal cord injury, TLS (Cairo-Bishop, ASCO), Endocrine Society hypercalcaemia, ELN APL, ABA burns, ERC 2021/2025 and Wilderness Medical Society (hypothermia, frostbite, drowning), AHA 2025 (arrest, POCUS in arrest), Supreme Court of India (Aruna Shanbaug 2011, Common Cause 2018 and its January 2023 modification), Mental Healthcare Act 2017, SSC 2021, APACHE/SAPS/MPM/SOFA/NEWS2 original papers, World Allergy Organization / EAACI / Resuscitation Council UK anaphylaxis.

Where an exam key conflicts with current guidance, the card must say "the exam keys X; current guidance says Y". Do not delete the exam key; make the conflict explicit.

Also check:
- `count` equals the number of lettered parts in `q`; every lettered part is answered in `a`; nothing important in `a` is unasked.
- Each `a` stays under about 1,600 characters; if a fix makes one longer, trim elsewhere in the same fix.
- The anchor is one plain sentence of logic, not a mnemonic. No mnemonics, rhymes or stories anywhere (named tools the exam asks, such as SBAR, VALUE, SPIKES or the 4Ts, are allowed).
- Plain complete sentences, no arrows, no shorthand fragments.
- Each trap's text states the wrong choice and the right one correctly. Do not change the `from` field's paper or question numbers (they come from the user's records); you may fix its wording.

Decide each issue yourself; do not send flags back. Write `work/<CODE>/factcheck.json` for each section:
`{"verdict": "...", "fixes": [{"card", "field", "find", "replace", "severity": "error|outdated|unclear|style", "source", "reason"}], "ok_cards": [...], "notes": "..."}`.
`find` must be an exact substring of the field text (for structured fields `a` that are objects: of `json.dumps(field, ensure_ascii=False)`); use card `SECTION` with field `section.<name>` for section fields; nested `trap.text` is allowed. Verify with python that each `find` occurs in its field before you finish, and that applying the fixes leaves valid JSON. Keep fixes surgical: change only what is wrong or unclear.
