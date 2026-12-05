# Respiratory & ventilation classification task

You classify MCQs from an Indian NEET-SS DM Critical Care question bank for a **respiratory and mechanical-ventilation revision deck**. The batch was pre-filtered by keywords, so many questions are NOT respiratory (e.g. a shock question that mentions oxygen). For each question decide:

1. `in`: is the **tested point** a respiratory / ventilation / airway topic? true / false.
   - true when the answer turns on: ventilator settings or physiology, ARDS management, oxygen therapy/NIV/HFNC, weaning/extubation/tracheostomy, COPD/asthma management, ECMO (VV or VA), gas-exchange physiology (A–a gradient, shunt, dead space, V/Q, West zones, hypoxaemia mechanisms, oxygen content/delivery as a respiratory question, respiratory failure types), capnography, pulmonary embolism, pleural disease and lung ultrasound, airway management (RSI, difficult airway, devices, cricothyroidotomy), other pulmonary disorders (ILD, pulmonary hypertension in the lung context, haemoptysis, HAPE, inhalational lung injury, drowning lung, aspiration pneumonitis, alveolar haemorrhage).
   - false when respiration is only the backdrop: infection treatment (pneumonia/VAP antibiotics, PJP, TB, fungal → infection deck), sepsis/shock/vasopressors/fluids, cardiac, neuro, toxicology (unless the tested point is the lung/ventilation itself), acid–base as metabolic arithmetic (an ABG question whose point is respiratory failure/compensation in COPD → true, topic GAS), paediatric/neonatal-only physiology (false unless adult-relevant ventilation), sedation/delirium, nutrition.
   - VAP prevention bundle → false (infection deck). Ventilator-associated lung injury, P-SILI → true.
2. `topic`: one code:
   - `LPV` lung-protective ventilation: ARDSNet VT/Pplat/driving pressure/PEEP tables, oxygenation targets, permissive hypercapnia, VILI
   - `ARDS` Berlin/global definition and severity, prone positioning, NMB, recruitment manoeuvres, steroids/fluids in ARDS, HFOV, iNO, ECMO referral, ARDS trials and subphenotypes
   - `MODE` ventilator modes (VC, PC, PRVC, PSV, SIMV, APRV, IRV, NAVA, PAV), set vs measured variables, scalars and loops reading (shape → mode)
   - `ASYN` patient–ventilator asynchrony (trigger, flow, cycle; reverse triggering, double triggering, ineffective effort, auto-trigger)
   - `MECH` respiratory mechanics: compliance (static/dynamic), resistance, PIP vs Pplat, time constants, auto-PEEP (detection and causes), PEEP haemodynamics, heart–lung interaction
   - `OXY` oxygen devices and FiO2, HFNC, NIV/CPAP (indications, failure, contraindications, settings), oxygen targets/toxicity outside ARDS, aerosol/humidification on NIV
   - `WEAN` weaning readiness, SBT, RSBI, extubation failure and post-extubation support, tracheostomy timing/complications, diaphragm dysfunction, cuff leak
   - `OBS` COPD and asthma: exacerbation management, ventilating obstructive lungs, dynamic hyperinflation management, spirometry, aerosol delivery on the ventilator
   - `ECMO` VV/VA ECMO: indications, contraindications, physiology, cannulation, recirculation, Harlequin, anticoagulation, trials (CESAR, EOLIA)
   - `GAS` gas exchange: A–a gradient, shunt vs dead space vs hypoventilation vs V/Q, West zones, hypoxic pulmonary vasoconstriction, O2 content/delivery, oxyhaemoglobin curve, respiratory failure types, surfactant/Laplace, ABG of respiratory failure
   - `CAPNO` capnography: ETCO2 determinants, PaCO2–ETCO2 gap, waveform shapes, ETT confirmation
   - `PE` pulmonary embolism: risk scores (Wells, Geneva, PESI), diagnosis (D-dimer, CTPA, echo signs), risk strata, thrombolysis/anticoagulation, PE in pregnancy
   - `PLEU` pleura and chest: effusion (Light's), pneumothorax, chest drains, empyema mechanics, lung ultrasound signs (A/B-lines, sliding, lung point, barcode, sinusoid, BLUE protocol)
   - `AIR` airway: assessment scores (MACOCHA, Mallampati, LEMON), RSI drugs, preoxygenation/apnoeic oxygenation, DAS algorithm, CICO, SGA, devices, post-intubation, extubation of difficult airway, paediatric airway signs
   - `MISC` other pulmonary: ILD, pulmonary hypertension in ICU, haemoptysis, DAH, HAPE, inhalational injury, drowning, aspiration pneumonitis, humidification/HME, lung transplant physiology
3. `concept`: the tested point in 3–8 words, written so the same concept asked twice gets the **identical** wording (e.g. "ARDSNet: Pplat ≤30", "RSBI: RR/VT, cut-off 105", "Auto-PEEP: end-expiratory hold", "VV-ECMO recirculation", "Prone in ARDS: P/F <150, ≥16 h", "HFNC: PEEP effect", "Shunt: refractory to FiO2"). Before writing a new concept, check whether an earlier one in your batch is the same point and reuse it exactly.
4. `shape`: how it is asked — one of `fact` (single recall), `numbers` (threshold/dose/target/formula), `next-step` (what to do now in a scenario), `diagnose` (read a scalar/waveform/US/ABG/picture, pick the cause), `mechanism`, `except` (all-except / false statement), `trial`, `compare` (which of two look-alikes).

Output JSON only: `{"<id>": {"in": true, "topic": "LPV", "concept": "...", "shape": "numbers"}, ...}` with **every id present**. For `in: false` give `{"in": false}` only.
