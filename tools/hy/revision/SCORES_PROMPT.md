# Prompt: the scoring systems sheet

Paste everything below the line into a new chat in the CCM project.

---

Build a **scoring systems sheet** for Naven: every ICU score that matters for NEET-SS DM Critical Care, all in one place.

**The exam is today, Fri 11 Dec 2026, at 2 PM, and the sheet must be in his hands by 12:00.** Speed beats completeness. Don't stop to ask questions; decide yourself.

**Standing rules:**
- No mnemonics.
- Plain, short English.
- Be fact-accurate, and decide any fact-check issue yourself.
- Never use colour alone, because Naven is colourblind: every colour also carries a printed label.

**Step 1: rank the scores. Spend 20 minutes at most.**
- **Real NEET items:** the project docs `claude/NEET2024_Recall_Map.csv` and `claude/NEET2025_Recall_Map.csv`. The 2024 paper asked about APACHE versions, MACOCHA, GCS M3, RASS, qSOFA, Child-Pugh and MELD. The 2025 paper asked about APACHE II, CURB-65, Wells, MACOCHA and the shock index.
- **The question library:** Google Drive › `My Drive › Trace › patterns › library.json.gz`, file id `1N07ojCHdwjBa4GEVu4IWvShdFr8conC7`. Count how often each score is named. It holds 3,462 DocT questions; keep that text out of any public repo.
- **The order:** real NEET first, then how often the library asks the score.

**Candidates.** Keep those that the real papers or at least 2 library questions ask:
- **General severity:** APACHE II/III/IV, SAPS, SOFA, qSOFA, MODS, NUTRIC, NRS-2002.
- **Infection:** CURB-65, PSI, CPIS.
- **Airway and lung:**
  - **Airway:** MACOCHA, Mallampati, Cormack-Lehane.
  - **Lung and weaning:** Berlin ARDS, Murray score, ROX index, HACOR, RSBI.
- **Neuro:**
  - **Consciousness:** GCS, FOUR score.
  - **Stroke:** NIHSS.
  - **SAH:** Hunt-Hess, WFNS, modified Fisher.
  - **Sedation and delirium:** RASS, CAM-ICU, CPOT.
  - **Neurotoxicity:** ICE score.
- **Cardiovascular and clot:** Wells (PE and DVT), Geneva, PESI and sPESI, CHA2DS2-VASc, HAS-BLED, Caprini and Padua, 4Ts.
- **Blood:** the ISTH DIC score.
- **Liver and gut:**
  - **Liver:** Child-Pugh, MELD, King's College criteria.
  - **GI bleed:** Glasgow-Blatchford, Rockall, Forrest.
  - **Pancreatitis:** Ranson, BISAP, Atlanta, CT severity index, Marshall.
- **Endocrine:** Burch–Wartofsky.
- **Trauma and burns:** ISS, RTS, the shock index, Parkland and the rule of nines.
- **Kidney:** KDIGO AKI.
- **Obstetrics:** obstetric shock index, MEOWS.
- **Anything else the data shows.**

Leave out paediatric-only scores.

**Step 2: build the sheet. Aim to finish by 12:00.**
- **Format:** a printable PDF of about 4 to 6 A4 pages, made as HTML and printed with headless Chrome.
- **Layout:** group the scores by system. Each score gets one compact row or block:
  1. **What it measures, and when it is used.**
  2. **Its parts,** with their points where the exam asks for them.
  3. **The cut-offs, and what each one means.**
  4. **One "watch" line:** the exam trap, such as what is NOT in the score, or which version adds what. Examples: heart rate is not in CURB-65; procalcitonin is not in qSOFA; APACHE II scores 0–71 from 12 physiology variables plus age plus chronic health, taken from the worst value in the first 24 hours.
- **Tags:** mark each real NEET item with a "real NEET 2024" or "real NEET 2025" tag.
- **Fact-check every number** against the original score paper or the current guideline. If a widely taught number differs from the original, write both.
- **Deliver:**
  - Save the HTML and PDF to `tools/hy/revision/scores/` in the trace repo (`baabusumathi-debug/trace`), then commit and push. Commit messages end with the session attribution lines.
  - Send Naven the PDF.
