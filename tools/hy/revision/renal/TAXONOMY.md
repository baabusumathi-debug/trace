# Renal + CRRT revision deck: classification task

You classify MCQs from an Indian NEET-SS DM Critical Care question bank for a **renal and renal-replacement revision deck**. The batch was pre-filtered by broad keywords (renal words, plus acid-base and electrolyte words), so many questions are NOT renal. For each question decide:

1. `in`: true / false / "ab".
   - true when the tested point is renal critical care: AKI definition/staging (KDIGO, RIFLE, AKIN), urine output criteria, biomarkers (NGAL, cystatin C, TIMP-2·IGFBP7, furosemide stress test), prerenal vs intrinsic (FENa, FEUrea, urine Na, casts, BUN:Cr), causes and specific AKI types (contrast-associated, rhabdomyolysis, hepatorenal syndrome, abdominal compartment syndrome, cardiorenal, septic AKI, nephrotoxins incl. aminoglycoside/vancomycin/amphotericin/NSAID/ACEi, obstruction, glomerulonephritis/RPGN, HUS/TTP renal, TLS-as-AKI), AKI prevention and fluids for the kidney (balanced vs saline in AKI, diuretics in AKI), RRT indications (AEIOU, refractory K/acidosis/overload/uraemic complications), RRT timing trials (AKIKI, ELAIN, IDEAL-ICU, STARRT-AKI, AKIKI-2), modality choice (IHD vs CRRT vs SLED vs PD), CRRT physics and modes (diffusion, convection, ultrafiltration, adsorption; SCUF, CVVH, CVVHD, CVVHDF; pre vs post dilution, filtration fraction, sieving coefficient), CRRT dose (20–25 mL/kg/h effluent; RENAL, ATN trials), anticoagulation (regional citrate: calcium ratio, citrate accumulation, heparin, no anticoagulation), circuit troubleshooting (access/return/TMP pressures, filter clotting, catheter site and length), dialysis complications (disequilibrium syndrome, hypotension, hypophosphataemia on CRRT), drug dosing in AKI and on CRRT/IHD (which drugs need adjustment, dialysability, loading dose unchanged, vancomycin/aminoglycoside levels, sieving), extracorporeal removal of poisons (which toxins are dialysable: lithium, toxic alcohols, salicylates, metformin, valproate…), kidney transplant ICU issues, CKD patient in ICU (uraemic bleeding, desmopressin), urological ICU problems.
   - "ab" when the tested point is acid-base or electrolytes (ABG reading, anion gap, compensation, RTA, sodium/potassium/calcium/magnesium/phosphate disorders and treatment, SIADH/DI, TLS electrolytes, citrate hypocalcaemia after transfusion), and NOT about the kidney or RRT. (If the point is "hyperkalaemia refractory → dialysis" or "citrate accumulation on CRRT" → true.)
   - false when renal is only the backdrop (sepsis bundles, drug chosen for another reason, pre-eclampsia, liver failure unless hepatorenal, etc.).
2. `topic` (only when in=true): one code:
   - `DEF` AKI definition, staging, urine output, biomarkers, scoring
   - `DIAG` prerenal vs intrinsic vs postrenal: FENa/FEUrea/urine Na/osmolality/casts/BUN:Cr, imaging, renal biopsy
   - `CAUSE` specific AKI types: contrast, rhabdomyolysis, HRS, abdominal compartment, cardiorenal, septic, nephrotoxins, GN/RPGN, HUS, TLS-AKI, obstruction; their prevention and treatment
   - `PREV` general AKI prevention and supportive care: fluids, diuretics, MAP targets, drugs that do not work (dopamine, fenoldopam, ANP)
   - `IND` indications for RRT, uraemic complications
   - `TIME` timing of RRT (trials), when to stop RRT
   - `MOD` modality choice: IHD vs CRRT vs SLED vs PD, and dialysis complications (disequilibrium, hypotension)
   - `CRRT` CRRT physics, modes, dose, filtration fraction, pre/post dilution, filter, catheter
   - `ANTI` CRRT anticoagulation: citrate, heparin, citrate toxicity/accumulation, total:ionised calcium ratio
   - `TROUB` circuit pressures and alarms, clotting, troubleshooting
   - `DRUG` drug dosing in AKI/CKD/RRT, dialysability, extracorporeal toxin removal
   - `MISC` transplant, CKD in ICU, urology, other
3. `concept`: the tested point in 3–8 words, worded so the same point asked twice gets **identical** wording (e.g. "KDIGO: creatinine rise 0.3 in 48 h", "FENa <1%: prerenal", "Citrate toxicity: total/ionised Ca >2.5"). Reuse an earlier wording when it is the same point.
4. `shape`: `fact` | `numbers` | `next-step` | `diagnose` | `mechanism` | `except` | `trial` | `compare`.

For in="ab" give also `topic` as one of: `ABG` (reading, compensation, anion gap, delta, Stewart), `RTA`, `NA` (sodium, SIADH, DI, ODS), `K`, `CA` (calcium), `MGP` (magnesium, phosphate), `OTHER`, and a `concept`.

Output JSON only: `{"<id>": {"in": true, "topic": "CRRT", "concept": "...", "shape": "fact"}, ...}` with **every id present**. For in=false give `{"in": false}` only.
