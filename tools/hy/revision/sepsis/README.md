# Sepsis and shock revision (25 cards, V1–V6), 10 Dec 2026

The whole of sepsis and shock in one deck, built by `../SEPSIS_SHOCK_PROMPT.md` in two steps. At Naven's request (by voice, 10 Dec) the shock material already written for Special Topics is carried here in full, and short recaps of cardio and renal points are kept so nothing has to be looked up in another deck mid-revision.

| Section | Cards |
|---|---|
| V1 Recognising sepsis and the first hour | 3 |
| V2 Fluids: how much, which, and will it help | 4 |
| V3 Perfusion: lactate, venous saturation and the target pressure | 3 |
| V4 The drugs: pressors, inotropes and steroids | 5 |
| V5 Every other shock (profiles, haemorrhagic, neurogenic, anaphylaxis) | 7 |
| V6 Why sepsis does this, and what failed | 3 |

**When revising Special Topics, skip S3-02 to S3-05, S3-07 and S8-01** (and S7-02 if V1-02 is fresh): V5 and V1-02 hold the same content, updated.

**Evidence:** the real NEET 2024 and 2025 recall maps (38 sepsis, shock and related items), the DocT library (3,462 questions, `Trace › patterns › library.json.gz`; 187 sepsis and shock questions kept by hand), and `attempts.json` (750 rows; GT9 is HT's only). The paid question text stays off the repo; only counts are kept here. Current guidance is the **Surviving Sepsis Campaign 2026** (published March 2026); where a DocT key differs, the card says "the exam keys X; current guidance says Y".

**Files:**
- `ANALYSIS.md`: step 1, the clusters with real NEET, library and answer counts, and Naven's decisions.
- `CLUSTERS.md`: the card list, what was carried in from other decks, and the pointers.
- `work/V*/draft.json`: the deck as first written. `work/V*/factcheck.json`: the fixes applied. `work/V*/final.json`: after the fixes.
- `build.py`: `python3 build.py final "Sepsis and Shock Revision.pdf"` assembles `deck_all.json` and renders with `../render.py` (cover code V0; coral and salmon, alternating by section; deck name and section number printed on every page).
- `timer_preset.py`: adds the "Revision Sepsis & Shock (25)" preset to `test/timer/` and then `timer/`; safe to re-run.

**Independent fact-check** (an agent that never saw the writing, web-verified against the full SSC 2026 text, NICE NG258, AO Spine 2024 and the trial papers): 0 wrong, 1 outdated (ANDROMEDA-SHOCK-2 added), 2 unclear (SSC 2026 sets no steroid dose or threshold; steroid mortality trials), 4 minor; all 7 applied with `../tox/apply_fixes.py`.

**Blind replay:** all 187 library questions answered from the cards alone: 161 answered (159 match the key), 21 gaps, 5 off-topic. The two misses were the SvO2/ScvO2 normal values (V3-02 now gives both the health and the shock numbers) and the DocT dobutamine key with a plethoric IVC (V4-03). Gaps patched: bundle order and reassessment (V1-03), adequacy of resuscitation (V3-03), HELLP shock and hydroxocobalamin (V4-01, V4-02), commonest high-output hypotension, hyperdynamic LV and effusion (V5-01), bolus response types (V5-02), factor V, plasma and the glycocalyx, TXA for a high LY30 (V5-03). Not patched: SOFA mortality bands and APACHE (Special S7-01), IL-6 and RAAS, angiotensin I (low cohort, doubtful keys), and two faulty questions.
