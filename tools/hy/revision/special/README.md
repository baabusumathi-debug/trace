# Special topics revision (45 cards, S1–S8), 10 Dec 2026

The last revision deck: the chapters no other revision deck covers. Built by `../SPECIAL_TOPICS_PROMPT.md` in two steps; shock and sepsis, and biostatistics, were left out at Naven's request.

| Section | Cards |
|---|---|
| S1 Obstetrics in the ICU | 9 |
| S2 Bleeding, clotting and transfusion | 8 |
| S3 Trauma and polytrauma | 8 |
| S4 Cancer in the ICU | 6 |
| S5 Burns, cold and electrical injury | 5 |
| S6 Ethics, law and communication | 4 |
| S7 Scores and outcome prediction | 3 |
| S8 Anaphylaxis and the ultrasound extras | 2 |

**Evidence:** the real NEET 2024 and 2025 recall maps (hand-coded), the DocT library (3,462 questions, `Trace › patterns › library.json.gz`) and `attempts.json` (750 rows). The paid question text stays off the repo; only counts are kept here.

**Files:**
- `GAP_MAP.md`: step 1, every candidate chapter with its counts, coverage and the in/cut call.
- `CLUSTERS.md`: the card list and where each cut topic already lives.
- `FACTCHECK.md`: the brief for the independent fact-check.
- `work/S*/draft.json`: the deck as first written.
- `work/S*/factcheck.json`: the independent fact-check (two agents that never saw the writing): 28 fixes in all, applied with `../tox/apply_fixes.py`.
- `work/S*/final.json`: after the fixes and the replay patches.
- `build.py`: `python3 build.py final "Special Topics Revision.pdf"` assembles `deck_all.json` and renders with `../render.py` (cover code S0, dark magenta, kept darker than the biostats fuchsia; deck name and section number printed on every page).
- `timer_preset.py`: adds the "Revision Special Topics (45)" preset to `test/timer/` and then `timer/`.

**Blind replay:** 144 library questions (18 per section, chosen from real recall items, Naven's and HT's misses, the most repeated and a random set) answered from the cards alone: 106 pass, 13 gaps, 0 wrong, 25 off-topic keyword hits. Gaps patched: phaeochromocytoma in pregnancy (S1-09 g), highest-risk VTE surgery (S2-08 a), the ATRA/DIC recall key (S2-01 b), metal removal in electrical burns (S5-05), brain temperature in drowning (S5-04 b), Maastricht categories (S6-02 e), the palliative-care barrier (S6-03 d), persistent high SOFA (S7-02). Not patched: febrile neutropenia (HY infection deck) and the septic shock definition (sepsis deck).
