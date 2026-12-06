# Classify each MCQ by system (NEET-SS DM Critical Care mock papers)

For each question give the system whose knowledge the **tested point** belongs to (not the backdrop), a 3–8 word `concept`, and for neuro/infection the sub-area.

`sys` codes:
- `NEURO` (stroke/ICH/SAH, TBI/ICP, seizures, encephalopathy, neuromuscular, coma/brain death/cord, sedation-analgesia-delirium/PADIS) — give `sub` = N1 neuromuscular · N3 encephalopathy & mimics · N4 seizures · N5 TBI/ICP · N6 sedation/analgesia/delirium · N7 stroke/ICH/SAH · N8 coma/brain death/cord/bedside signs
- `CNSINF` CNS infection (meningitis, encephalitis, abscess, tetanus) — neuro deck section N2
- `INF` infection (non-CNS) — give `sub` = I1 antimicrobial pharmacology/stewardship · I2 resistance/MDR · I3 ICU-acquired (CLABSI, VAP, CAUTI, C. diff, IPC) · I4 CAP/influenza · I5 fungal · I6 immunocompromised · I7 site infections (IE, skin, abdomen, urinary) & tropical/other
- `RESP` respiratory and mechanical ventilation, ARDS, NIV/HFNC, weaning, ECMO (respiratory), PE, pleura, lung US, gas exchange
- `AIRWAY` airway management, RSI, difficult airway
- `SHOCK` shock & sepsis (definitions, bundles, fluids, vasopressors, steroids, haemodynamic monitoring, lactate, fluid responsiveness)
- `CVS` cardiology (ACS, arrhythmias, HF, cardiogenic shock devices, echo, valves, aortic, pericardial), resuscitation/ACLS → `RESUS`
- `RENAL` AKI, RRT; `ABG` acid-base; `ELEC` electrolytes
- `GI` liver, pancreas, GI bleed, nutrition, abdominal
- `HAEM` haematology, transfusion, coagulation, oncology emergencies
- `ENDO` endocrine (DKA, thyroid, adrenal, glucose)
- `TOX` toxicology, envenomation, environmental (heat, cold, drowning)
- `TRAUMA` trauma, burns
- `OBS` obstetric critical care
- `PAED` paediatric/neonatal-specific
- `RES` biostatistics, epidemiology, research, ethics, scores used as research
- `SCORE` ICU scoring systems (APACHE, SOFA as score)
- `ANAES` anaesthesia/pharmacology not above, procedures, POCUS basics
- `MISC`

Output JSON only: {"<id>": {"sys": "...", "sub": "N7"|null, "concept": "..."}} for every id.
