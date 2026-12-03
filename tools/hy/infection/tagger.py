import re
# order matters: first match wins for primary tag; all matches kept
T=[
('CNS','CNS infection (in neuro deck)',r'meningit|encephalit|brain abscess|tetanus|cryptococcal mening|ventriculitis|\bcsf\b.*(culture|gram)|neurocystic'),
('FUN','Fungal: Candida, Aspergillus, Mucor, PJP, Cryptococcus',r'candid|aspergill|mucor|pneumocystis|\bpjp\b|\bpcp\b|cryptococc|galactomannan|beta-d-glucan|\(1,3\)|echinocandin|caspofungin|micafungin|anidulafungin|voriconazole|posaconazole|isavuconazole|fluconazole|amphotericin|antifungal|histoplasm|halo sign|air.?crescent|c\.? ?auris'),
('IMM','Immunocompromised host: febrile neutropenia, transplant, HIV, CMV',r'neutropen|transplant|\bhiv\b|\bcd4\b|\bcmv\b|cytomegalo|immunocompromis|immunosuppress|tacrolimus|chemotherap|\bart\b regimen|antiretroviral|iris\b|immune reconstitution|ebv|ptld'),
('TROP','Tropical fevers: malaria, dengue, leptospirosis, scrub typhus, typhoid, melioidosis',r'malaria|falciparum|vivax|artesunate|quinine|dengue|leptospir|weil|scrub typhus|orientia|rickettsi|eschar|typhoid|enteric fever|salmonella typhi|melioid|burkholderia|chikungunya|japanese enceph|rabies|plague|anthrax|hantavirus|kyasanur|nipah|yellow fever|ebola|viral haemorrhagic|viral hemorrhagic|brucell'),
('CDI','C. difficile and antibiotic-associated diarrhoea',r'difficile|fidaxomicin|bezlotox|pseudomembran|toxic megacolon'),
('VAP','HAP / VAP',r'ventilator.associated pneum|\bvap\b|hospital.acquired pneum|\bhap\b|cpis|ventilator.associated (event|condition)|\bvae\b|subglottic'),
('LINE','Line infections: CLABSI / CRBSI',r'clabsi|crbsi|catheter.related blood|central line.associated|catheter.related infection|line infection|catheter tip|antibiotic lock|differential time to positiv|central venous catheter.*infect'),
('CAP','Community-acquired pneumonia, influenza, COVID',r'community.acquired pneum|\bcap\b|curb|psi\b|pneumonia severity|legionell|mycoplasma|atypical pneum|influenza|oseltamivir|covid|sars-cov|pneumococc|streptococcus pneumoniae|aspiration pneum|empyema|lung abscess|parapneumonic|psittac|q fever'),
('MDR','Resistance: ESBL, AmpC, CRE, CRAB, DTR Pseudomonas, MRSA, VRE',r'esbl|ampc|carbapenem.resistant|\bcre\b|\bcrab\b|kpc|ndm|oxa-48|metallo|carbapenemase|colistin|polymyxin|ceftazidime.avibactam|avibactam|cefiderocol|meropenem.vaborbactam|imipenem.relebactam|ceftolozane|sulbactam|tigecycline|aztreonam|\bmrsa\b|methicillin|\bvre\b|vancomycin.resistant|linezolid|daptomycin|multidrug|multi-drug|\bmdr\b|xdr|pan.?drug|acinetobacter|pseudomonas|stenotrophomonas|klebsiella'),
('ABX','Antimicrobial pharmacology: PK/PD, dosing, toxicity, stewardship',r'pharmacokinet|pharmacodynam|time.dependent|concentration.dependent|\bmic\b|auc/mic|t\s?>\s?mic|extended infusion|prolonged infusion|loading dose|therapeutic drug monitoring|trough|augmented renal|renal dos|aminoglycoside|gentamicin|amikacin|vancomycin|red man|nephrotox|ototox|beta.lactam|stewardship|de-?escalat|procalcitonin|antibiogram|post.antibiotic effect|quinolone|fluoroquinolone|macrolide|qt prolong|serotonin syndrome.*linezolid|clindamycin|metronidazole|carbapenem|cephalosporin|penicillin|tazobactam|antibiotic duration|duration of antibiotic|blood culture|empiric'),
('SITE','Site infections: endocarditis, abdomen, skin/necrotising, urinary, bone',r'endocarditis|duke|vegetation|necrotizing fasciitis|necrotising fasciitis|fournier|lrinec|gas gangrene|clostridium perfringens|cellulitis|toxic shock|intra.?abdominal infection|peritonitis|cholangitis|liver abscess|amoebic|splenic abscess|pyelonephritis|urosepsis|cauti|catheter.associated urinary|emphysematous|osteomyelitis|septic arthritis|mediastinitis|surgical site infection|diabetic foot'),
('IPC','Infection prevention: hand hygiene, isolation, PEP',r'hand hygiene|handwash|isolation precaution|contact precaution|airborne|droplet|n95|personal protective|\bppe\b|needle.?stick|post.?exposure prophylaxis|\bpep\b|chlorhexidine|decoloni|bundle|surveillance|outbreak|hepatitis b vaccin|hbig'),
('VIR','Other viral and miscellaneous infections',r'herpes|hsv|varicella|zoster|acyclovir|hepatitis [bc]\b|measles|mumps|tuberculo|\btb\b|mycobacter|rifampicin|isoniazid|diphtheria|pertussis|syphilis|leishman|kala.azar|filari|strongyloid|hydatid|echinococ|amoeb|cysticerc|helminth'),
]
EXCL=r'septic shock|vasopress|norepinephrine|hydrocortisone|lactate|qsofa|sofa|fluid resuscitat|surviving sepsis|sepsis bundle'
def tag(text):
    s=text.lower()
    hits=[k for k,_,rx in T if re.search(rx,s)]
    return hits
NAMES={k:n for k,n,_ in T}
