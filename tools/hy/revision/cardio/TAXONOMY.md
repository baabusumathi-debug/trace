# Cardiac critical care classification task

You classify MCQs from an Indian NEET-SS DM Critical Care question bank for a **cardiac critical care revision deck**. The batch was pre-filtered by broad keywords, so many questions are NOT cardiac (e.g. septic shock, a drug that blocks something). For each question decide:

1. `in`: is the **tested point** cardiac critical care? true / false.
   - true when the answer turns on: resuscitation (BLS/ACLS, post-arrest care, targeted temperature, arrest in pregnancy), arrhythmias and ECG reading, pacing, ACS, heart failure and cardiomyopathies, cardiogenic shock and inotropes, mechanical circulatory support (IABP, Impella, VA-ECMO as cardiac support, LVAD), haemodynamic monitoring (PA catheter, CVP and arterial waveforms, cardiac output methods, ScvO2/SvO2, shock haemodynamic profiles), cardiac echo/POCUS, pericardial disease (tamponade, constriction), valve disease in the ICU, aortic dissection and hypertensive emergencies, pulmonary hypertension/RV failure NOT due to PE, cardiac drugs (antiarrhythmics, inotropes, vasodilators, antihypertensives), cardiac surgery ICU, congenital heart disease in adults, cardiotoxicity.
   - false when cardiac is only the backdrop: **septic shock, vasopressor choice in sepsis, fluid responsiveness/PLR/fluids** (separate shock-sepsis deck), **pulmonary embolism** and **VV-ECMO** (respiratory deck), infective endocarditis antibiotics (infection deck), electrolyte treatment (hyperkalaemia, Mg) unless the tested point is the ECG or the arrhythmia, toxicology antidotes (beta-blocker/CCB/digoxin poisoning → false unless the point is the arrhythmia mechanism), anaphylaxis, stroke, paediatric-only physiology.
   - Hypovolaemic vs cardiogenic vs obstructive haemodynamic profile tables (CVP/PCWP/CO/SVR) → true (topic HAEMO). Cardiogenic shock → true.
2. `topic`: one code:
   - `RESUS` BLS/ACLS algorithms, CPR quality, drugs in arrest, airway in CPR, post-ROSC care, TTM, prognostication after arrest, arrest in pregnancy, ECPR selection
   - `ARRH` tachy- and bradyarrhythmias: diagnosis and management, AF/flutter, SVT, VT/VF, torsades, AV blocks, pacing (transcutaneous/transvenous, pacemaker codes, capture), cardioversion energies, antiarrhythmic choice
   - `ECG` reading the ECG: STEMI territories and mimics (pericarditis, early repolarisation, Wellens, de Winter, Brugada, LBBB/Sgarbossa), electrolyte/drug/hypothermia ECG changes, QT
   - `ACS` STEMI/NSTEMI: diagnosis (troponin, UDMI), reperfusion (PCI vs lysis, timing), antiplatelets/anticoagulants, mechanical complications (VSR, papillary rupture, free wall), RV infarct, stent thrombosis
   - `HF` acute heart failure, SCAPE, BNP, cardiomyopathies (Takotsubo, PPCM, HOCM/LVOTO, myocarditis), cardiotoxicity, diuretics/vasodilators in AHF
   - `CSHOCK` cardiogenic shock: definition/SCAI stages, inotropes and vasopressors in cardiogenic shock (dobutamine, milrinone, levosimendan, NE), mechanical support (IABP, Impella, VA-ECMO as cardiac support, LVAD), Forrester classes
   - `HAEMO` haemodynamic monitoring: PA catheter (waveforms, wedge, zones, complications), CVP waveform, arterial line (damping, distal amplification), cardiac output methods (thermodilution, pulse contour, Fick), SvO2/ScvO2, shock-type haemodynamic profiles, derived variables, coronary perfusion pressure
   - `ECHO` cardiac echo/POCUS: views, LV/RV function (EF, EPSS, TAPSE, VTI), RUSH, valve assessment, TEE indications/contraindications
   - `PERI` pericardial: tamponade (signs, pulsus, echo, management), constrictive pericarditis vs restrictive cardiomyopathy, acute pericarditis
   - `AORTA` aortic dissection (classification, BP/HR targets, drugs, surgery), hypertensive emergencies (drugs, targets by condition)
   - `VALVE` valve disease in ICU (AS, MS, MR, AR haemodynamics and management), prosthetic valves, cardiac surgery ICU (post-CABG, cardioplegia, post-op bleeding/tamponade), adult congenital, pulmonary hypertension/RV failure (non-PE)
   - `DRUGS` cardiac pharmacology asked on its own: receptor actions of inotropes/vasopressors/vasodilators, antiarrhythmic classes and side effects, digoxin, nitrates, beta-blockers
3. `concept`: the tested point in 3–8 words, worded so the same point asked twice gets the **identical** wording (e.g. "VF: adrenaline after 2nd shock", "Tamponade: RV diastolic collapse", "Milrinone: PDE3, works when beta-blocked", "PCWP > LVEDP: mitral stenosis"). Reuse an earlier wording when it is the same point.
4. `shape`: `fact` | `numbers` | `next-step` | `diagnose` (read an ECG/trace/echo/picture) | `mechanism` | `except` | `trial` | `compare`.

Output JSON only: `{"<id>": {"in": true, "topic": "ACS", "concept": "...", "shape": "next-step"}, ...}` with **every id present**. For `in: false` give `{"in": false}` only.
