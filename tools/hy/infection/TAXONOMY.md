# Infection classification task

You classify MCQs from an Indian NEET-SS DM Critical Care question bank. For each question decide:

1. `inf`: is the **tested point** an infection-deck topic? true / false.
   - true when the answer turns on: a microbe, an antimicrobial (choice, dose, PK/PD, toxicity, duration, stewardship), resistance, a diagnosis of an infection, infection prevention, or an infection syndrome's management.
   - false when infection is only the backdrop and the tested point is something else (ventilator settings in COVID ARDS, vasopressor choice in septic shock, fluids, lactate, sepsis definitions/SOFA/qSOFA, organ support, liver failure, oncology without infection, transfusion, etc.).
   - Sepsis definitions, bundles, fluids, vasopressors, steroids, lactate → false (they belong to a separate shock-sepsis deck). But "which empirical antibiotic in septic shock from X" → true.
   - CNS infections (meningitis, encephalitis, brain abscess, tetanus, cerebral malaria as a CNS question, CSF interpretation, cryptococcal meningitis) → `inf`: true but topic `CNS`.
2. `topic`: one code:
   - `ABX` antimicrobial pharmacology: classes, spectrum, PK/PD, dosing (renal, ARC, CRRT, obesity), TDM, adverse effects/interactions, stewardship, de-escalation, procalcitonin, duration
   - `MDR` resistance: mechanisms, ESBL, AmpC, CRE (KPC/NDM/OXA-48), CRAB, DTR Pseudomonas, Stenotrophomonas, MRSA, VRE, newer agents, colistin, antibiogram/MIC/breakpoints
   - `CAP` community-acquired pneumonia, severity scores, atypicals, influenza, COVID-specific therapy, aspiration, empyema, lung abscess
   - `VAP` HAP/VAP diagnosis, treatment, prevention, VAE
   - `LINE` CLABSI/CRBSI and other device infections (not urinary)
   - `SITE` endocarditis, intra-abdominal infection, necrotising soft-tissue infection, UTI/CAUTI/urosepsis source, bone/joint, toxic shock, other site infections
   - `CDI` C. difficile
   - `FUN` fungal: Candida (incl. C. auris), Aspergillus, Mucor, PJP, Cryptococcus outside CNS, endemic mycoses, antifungal drugs
   - `IMM` immunocompromised host: febrile neutropenia, transplant infections, HIV/OIs, CMV, prophylaxis by CD4
   - `TROP` tropical: malaria, dengue, leptospirosis, scrub typhus/rickettsia, typhoid, melioidosis, rabies, other tropical/zoonotic
   - `VIR` TB, viral hepatitis, herpes viruses (non-CMV), other bacterial/viral/parasitic infections not above
   - `IPC` infection prevention and control, hand hygiene, isolation, PPE, needlestick/PEP, vaccination, bundles
   - `CNS` CNS infection (see above)
3. `concept`: the tested point in 3–8 words, written so the same concept asked twice gets the same wording (e.g. "ESBL bacteraemia: carbapenem over pip-tazo", "Linezolid: thrombocytopenia", "Scrub typhus: doxycycline", "Febrile neutropenia: empirical antipseudomonal β-lactam"). Reuse an earlier concept string exactly when it is the same point.
4. `shape`: how it is asked — one of `fact` (single recall), `which-drug` (drug for bug/situation), `diagnose` (pick the diagnosis/organism/test), `mechanism`, `numbers` (dose/threshold/duration), `except` (all-except / false statement), `trial`.

Output JSON only: `{"<id>": {"inf": true, "topic": "MDR", "concept": "...", "shape": "which-drug"}, ...}` with every id present. For `inf: false` give `{"inf": false}` only.
