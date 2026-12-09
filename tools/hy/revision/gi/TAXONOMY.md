# GI revision deck: classification task

You classify MCQs from an Indian NEET-SS DM Critical Care question bank for a **GI, liver, pancreas and nutrition revision deck**. The batch was pre-filtered by broad keywords (liver, bowel, nutrition, transplant, endoscopy and so on), so many questions are NOT GI. For each question decide:

1. `in`: true / false.
   - true when the **tested point** is GI critical care: liver, biliary, pancreas, gut, abdominal wall pressure, GI bleeding, ICU nutrition, stress ulcer prophylaxis.
   - false when GI is only the backdrop (sepsis bundle in a cholangitis stem, antibiotic choice for intra-abdominal infection, paracetamol nomogram/NAC dosing (toxicology deck), C. difficile infection (infection deck), renal AKI not hepatorenal, electrolytes alone, trauma laparotomy/FAST/REBOA (trauma), obstetric liver disease (AFLP/HELLP go to obstetrics, so false), liver transplant infections (CMV etc., infection deck)).
   - Keep as true: hepatorenal syndrome (HRS-AKI), King's College criteria and ALF management even if paracetamol-caused, refeeding syndrome, abdominal compartment syndrome, ACS after burns/fluids, liver transplant ICU care (non-infective), Ogilvie, toxic megacolon (non-C. diff), mesenteric ischaemia.
2. `topic` (only when in=true): one code:
   - `ALF` acute liver failure: definitions (O'Grady/hyperacute), causes, King's College, MELD for ALF, cerebral oedema/ICP, ammonia, coagulopathy, transplant listing, plasma exchange, MARS, NAC in non-paracetamol ALF
   - `CLD` cirrhosis, ACLF (EASL-CLIF, grades), Child-Pugh, MELD/MELD-Na, coagulopathy/TEG in cirrhosis, drug dosing in cirrhosis, albumin (ANSWER/ATTIRE), ascites and paracentesis
   - `HE` hepatic encephalopathy: West Haven, precipitants, lactulose, rifaximin, LOLA, protein in HE
   - `HRS` hepatorenal syndrome / HRS-AKI criteria, terlipressin, albumin, norepinephrine, TIPS for HRS
   - `SBP` spontaneous bacterial peritonitis: diagnosis (PMN >250), treatment, albumin, prophylaxis; secondary peritonitis vs SBP
   - `VAR` variceal bleeding: vasoactives (terlipressin, octreotide), antibiotics, banding timing, TIPS/pre-emptive TIPS, balloon tamponade, restrictive transfusion, beta-blockers
   - `HPS` hepatopulmonary syndrome, portopulmonary hypertension, platypnoea-orthodeoxia, transplant suitability
   - `LTX` liver transplant ICU (non-infective): graft dysfunction, hepatic artery thrombosis, Budd-Chiari, other liver (ischaemic hepatitis, alcoholic hepatitis Maddrey/steroids, cholestasis)
   - `PANC` acute pancreatitis: diagnosis (Atlanta), lipase, severity scores (Ranson, BISAP, CTSI, APACHE), fluids (WATERFALL), nutrition in pancreatitis, antibiotics, infected necrosis (step-up), timing of ERCP/cholecystectomy, hypertriglyceridaemic pancreatitis, complications
   - `ERCP` post-ERCP pancreatitis (rectal NSAID/indomethacin, stent, risk factors), cholangitis drainage timing, ERCP complications
   - `UGIB` non-variceal upper GI bleed: Glasgow-Blatchford, Rockall, Forrest, PPI, endoscopy timing, transfusion threshold, tranexamic acid (HALT-IT)
   - `LGIB` lower GI bleed: angiodysplasia, diverticular, localisation (CTA), surgery
   - `MES` mesenteric ischaemia (arterial, venous, NOMI), ischaemic colitis
   - `ACS` intra-abdominal hypertension and abdominal compartment syndrome: WSACS definitions, bladder pressure technique, APP, decompression
   - `NUT` ICU nutrition: timing of EN/PN, calories, protein, NUTRIC/NRS-2002, gastric residual, prokinetics, feeding in shock, refeeding syndrome, glutamine, trials (EPaNIC, CALORIES, NUTRIREA, EFFORT), immunonutrition
   - `SUP` stress ulcer prophylaxis: indications, PPI vs H2RA, risks (REVISE, SUP-ICU)
   - `COL` colitis and colonic emergencies: toxic megacolon (UC, surgery timing), fulminant UC, Ogilvie (neostigmine), volvulus
   - `SURG` other acute abdomen: bowel obstruction causes, oesophageal rupture/Boerhaave, caustic injury (Zargar), perforation, acalculous cholecystitis, cholecystitis, re-laparotomy, open abdomen, anastomotic leak, diarrhoea in ICU (non-C. diff)
3. `concept`: the tested point in 3–8 words, worded so the same point asked twice gets **identical** wording (e.g. "SBP: ascitic PMN >250", "Post-ERCP pancreatitis: rectal indomethacin", "HRS-AKI: no response to albumin 48 h"). Reuse an earlier wording when it is the same point.
4. `shape`: `fact` | `numbers` | `next-step` | `diagnose` | `mechanism` | `except` | `trial` | `compare`.

Output JSON only: `{"<id>": {"in": true, "topic": "PANC", "concept": "...", "shape": "fact"}, ...}` with **every id present**. For in=false give `{"in": false}` only.
