# -*- coding: utf-8 -*-
"""
TOM Reference Chapter 36 (Metabolic Disorders, PDF p924-935) with DMR Reference Chapter 29, nutritional and metabolic part (PDF p698-704).
Every fact carries its PDF page. Misprints and places where a chapter disagrees with itself are kept and marked.

Topics
 1. Metabolism and Nutritional Disturbances: Definitions and Classification
 2. Protein Energy Malnutrition: Marasmus and Kwashiorkor
 3. Amyloidosis
 4. Porphyria
 5. Langerhans Cell Histiocytosis: Names, Variants and Clinical Features
 6. Langerhans Cell Histiocytosis: Radiographic Features, Diagnosis and Management
 7. Gaucher's Disease
 8. Niemann-Pick Disease and Tay-Sachs Disease
 9. Hurler's Syndrome
10. Hereditary Fructose Intolerance, Lipoid Proteinosis and Hypoglycemia
11. Acrodermatitis Enteropathica (Zinc Deficiency)
12. Phosphorus and Hypophosphatasia
13. Calcium and Magnesium
14. Sodium and Potassium
15. Malabsorption Syndrome (Sprue, Celiac Disease)
"""


def _vq(*items):
    """'Question|Answer [TOM pNNN]' to the house viva string."""
    out = []
    for it in items:
        q, a = it.split("|")
        out.append(f"{q.strip()} (Answer: {a.strip()}.)")
    return out


def _cmp(title, headers, *rows):
    """Comparison table from pipe-separated rows."""
    return {"title": title, "headers": headers.split("|"), "rows": [r.split("|") for r in rows]}


def _sec(title, content):
    return {"title": title, "content": content}


_CAT = "Oral Medicine: Systemic Diseases"
_PRED = "### Likely Questions (Predicted - No Past University Papers in Workspace)"
_BOOK = "### Likely Questions (The Textbook's Own Questions, TOM p935, Marked TB; Others Predicted)"
_VIEW = "View the vector diagram in the **Diagrams & Spotters** tab."
_KIND = {"L": "Long Essay (15 Marks)", "S": "Short Notes (5 Marks each)", "B": "Brief Answers (2 Marks each)"}


def _lq(asked, defs=(), head=_PRED):
    """First section: likely questions, then exact definitions as (name, quote, reference)."""
    s = head + "\n" + "\n".join(f"* **{_KIND[k]}:** {t}" for k, t in asked)
    if defs:
        s += "\n\n### Say It Word for Word\n" + "\n".join(f'* **{n}:** "{q}" *({r})*' for n, q, r in defs)
    return _sec("1. Likely Exam Questions & Definitions", s)


def _topic(tid, title, badge, points, pearl, sections, comparisons, must_draw, viva):
    sections[-1]["content"] += f"\n\n**Must-draw:** {must_draw} " + _VIEW
    words = sum(len(s["content"].split()) for s in sections)
    return {
        "id": "om_m36_" + tid, "title": title, "badge": badge, "category": _CAT,
        "reading_time": f"{max(5, round(words / 90))} min read",
        "key_points": points, "clinical_pearl": pearl, "sections": sections,
        "comparisons": comparisons, "must_draw": must_draw, "viva_questions": _vq(*viva),
    }


_LONG, _SHORT = "15-Mark Essay Model", "Short Essay Model"

CHAPTERS = [

    _topic("metabolism_overview", "Metabolism and Nutritional Disturbances: Definitions and Classification", _LONG, [
        "Metabolism: sum total of tissue activity (TOM p924).",
        "Protein need: 1 g per kg body weight (TOM p924).",
        "Primary deficiency: poor intake; secondary: other causes (DMR p698-699).",
        "Lipids: simple, compound, derived, miscellaneous (TOM p927).",
        "Carbohydrates: mono, oligo, polysaccharide (TOM p930)."
    ], "An alert dentist may see the early oral change before it becomes irreversible (DMR p699).", [
        _lq([("L", "Classify nutritional and metabolic disturbances with their oral importance."), ("S", "(a) Classification of nutritional disturbances; (b) Functions of lipids; (c) Classification of carbohydrates."), ("B", "(1) Define metabolism; (2) Primary and secondary nutritional deficiency.")],
            [("Metabolism (DMR)", "Metabolism may be defined as the sum total of tissue activity as considered in terms of physiochemical changes associated with and regulated by availability, utilization and disposal of proteins, carbohydrates, fats, vitamins, minerals, and water with the influence that the endocrinal system exerts on these processes.", "DMR p699")]),
        _sec("2. Nutrition", """### Two Kinds of Deficiency *(DMR p698-699)*
* **Primary:** inadequate intake.
* **Secondary:** raised metabolic rate, malabsorption, functional or organic gut disorder, raised excretion.

Severity follows **intensity and duration**. Any change from normal metabolism is a disturbance of metabolism *(TOM p924)*."""),
        _sec("3. Classification", """### Table 29.3 *(DMR p698)*

| Group | Members |
| :--- | :--- |
| **Carbohydrate** | Hurler's syndrome, lipoid proteinosis, hereditary fructose intolerance, hypoglycemia |
| **Protein** | Marasmus, kwashiorkor; amyloidosis A, B, C; porphyria: erythropoietic, hepatic |
| **Lipid, non-lipid reticuloendotheliosis** | Hand-Schuller-Christian, Letterer-Siwe, eosinophilic granuloma |
| **Lipid reticuloendotheliosis** | Gaucher's, Niemann-Pick; TOM adds Tay-Sachs *(TOM p927)* |
| **Vitamin** | B complex, C, choline, inositol; A, D, E, K |
| **Mineral** | Zinc: acrodermatitis enteropathica; calcium; phosphorus: hypophosphatasia, pseudohypophosphatasia; magnesium; sodium; potassium; iron: iron deficiency anemia, Plummer-Vinson syndrome; fluoride; iodine |
| **Water** | Listed without detail |
| **Others** | Malabsorption syndrome |"""),
        _sec("4. Proteins, Lipids, Carbohydrates", """### Proteins *(TOM p924)*
In every living tissue; make cells, hormones, enzymes, plasma proteins, antibodies. **1 g/kg**; more in late pregnancy, lactation, infancy, childhood, adolescence.

### Lipids *(TOM p927)*
Hardly soluble in water; soluble in ether, chloroform, benzene.

| Class | Meaning |
| :--- | :--- |
| **Simple** | Esters of fatty acid and alcohol: fats, waxes |
| **Compound** | With another group added |
| **Derived** | From hydrolysis of the first two |
| **Miscellaneous** | Carotenoids, vitamins E and K |

**Functions:** fuel; insulation; building blocks; essential fatty acids; nervous system; fat soluble vitamins; lipoprotein carries triglyceride and cholesterol.

### Carbohydrates *(TOM p930)*
**Mono:** glucose, fructose. **Oligo** (2 to 3 units): sucrose, maltose, lactose, raffinose. **Poly:** cellulose, starch, glycogen, dextrin. **Functions:** best energy source; fuel of the fetus; part of cell membrane."""),
        _sec("5. Viva Pearls & Must-Draw", """* **Too little eaten is primary; eaten but lost is secondary** *(DMR p698-699)*."""),
    ], [
        _cmp("Primary versus Secondary Deficiency (DMR p698-699)", "Type|Cause", "Primary|Low intake", "Secondary|High metabolism, malabsorption, gut disease, loss"),
        _cmp("Mono, Oligo and Polysaccharide (TOM p930)", "Type|Units|Example", "Mono|1|Glucose", "Oligo|2 to 3|Sucrose", "Poly|Many|Starch"),
    ], "Tree of metabolic disturbances: carbohydrate, protein, lipid, vitamin, mineral, water, with one disease on each branch.", [
        "Define metabolism?|The sum total of tissue activity in the use and disposal of nutrients [DMR p699]", "Daily protein need?|1 g per kg body weight [TOM p924]", "Primary nutritional deficiency?|From inadequate intake [DMR p698]", "Two causes of secondary deficiency?|Malabsorption and increased excretion [DMR p698-699]", "Three carbohydrate classes?|Mono, oligo and polysaccharides [TOM p930]", "Example of a disaccharide?|Sucrose [TOM p930]", "Four lipid classes?|Simple, compound, derived and miscellaneous [TOM p927]", "What carries cholesterol in blood?|Lipoprotein [TOM p927]", "A disturbance of carbohydrate metabolism?|Hurler's syndrome [DMR p698]", "A disturbance of zinc?|Acrodermatitis enteropathica [DMR p698]", "Two lipid storage diseases?|Gaucher's and Niemann-Pick disease [DMR p698]", "What does severity depend on?|Intensity and duration of the deficiency [DMR p699]"]),

    _topic("protein_energy_malnutrition", "Protein Energy Malnutrition: Marasmus and Kwashiorkor", _LONG, [
        "Marasmus: overall food deficit; kwashiorkor: protein (TOM p924).",
        "Age 1 to 3 years (TOM p925).",
        "Kwashiorkor: edema, flaky paint skin, striped flag hair (TOM p925).",
        "Red bald tongue, scalloped by teeth (TOM p925).",
        "Late eruption, linear hypoplasia, less caries (TOM p925)."
    ], "Edema separates kwashiorkor from marasmus at one look (TOM p925).", [
        _lq([("L", "Discuss types, clinical and oral manifestations and management of protein energy malnutrition."), ("S", "(a) Marasmus and kwashiorkor; (b) Oral manifestations of protein deficiency."), ("B", "(1) Striped flag appearance; (2) Flaky paint dermatosis.")],
            [("Marasmus", "It is an overall deficit of food intake which results from near starvation with deficiency of protein and nonprotein nutrient", "TOM p924"), ("Kwashiorkor", "It is associated with primary dietary protein deficiency", "TOM p924")]),
        _sec("2. Types and Etiology", """### Three Types *(TOM p924)*
**Marasmus, kwashiorkor, marasmic kwashiorkor** (combined).

### Causes *(TOM p924)*
Long febrile illness, massive burns, large chronic ulcer; urinary infection, tuberculosis, parasites; hyperthyroidism and hypermetabolism; stress, starvation, vomiting, diarrhea."""),
        _sec("3. Clinical Features", """### Two Children *(TOM p925)*

| Feature | Marasmus | Kwashiorkor |
| :--- | :--- | :--- |
| **Body** | Emaciated; fat and muscle wasted | Less wasting; **general edema** |
| **Hair** | Sparse | Thin, red; **striped flag** from good and bad periods |
| **Skin** | Not stressed | **Flaky paint dermatosis** |
| **Liver** | Not stressed | Large, fatty |
| **Other** | Infantile gastroenteritis | |"""),
        _sec("4. Oral Manifestations", """### Mouth *(TOM p925)*
* **Tongue** bright red, smooth; in kwashiorkor swollen, **scalloped**.
* **Lips:** bilateral angular cheilosis, fissures; circumoral pigment lost.
* **Dry mouth**, yet **less caries**: no carbohydrate substrate.
* Epithelium strips off, leaving a raw bleeding surface.
* **Jaws** small; eruption late; incisors and molars grow slowly.
* Gingiva and ligament degenerate. **Linear hypoplasia** of deciduous teeth.
* **Maxillofacial gangrene** from necrotizing gingivitis."""),
        _sec("5. Diagnosis and Management", """### Laboratory *(TOM p925)*
Mild normocytic normochromic anemia; reticulocytes normal; marrow hypocellular.

### Treatment *(TOM p925)*
Antibiotics; **milk-based formula** with corn oil and maltodextrin."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Marasmus is all bone; kwashiorkor is all water** *(TOM p925)*."""),
    ], [
        _cmp("Marasmus versus Kwashiorkor (TOM p924-925)", "Feature|Marasmus|Kwashiorkor", "Lack|All food|Protein", "Edema|No|Yes", "Wasting|Severe|Less", "Hair|Sparse|Striped flag"),
        _cmp("Dry Mouth with Few Caries (TOM p925)", "Factor|Effect", "Xerostomia|Should raise caries (extra)", "No carbohydrate|Lowers caries"),
    ], "Two children: one skin and bone, one swollen with banded hair and flaking skin; tongue with scalloped edges.", [
        "Lack in marasmus?|Protein and all other food [TOM p924]", "Lack in kwashiorkor?|Dietary protein [TOM p924]", "Age?|1 to 3 years [TOM p925]", "Which has edema?|Kwashiorkor [TOM p925]", "What is striped flag hair?|Bands from alternate poor and good nutrition [TOM p925]", "Skin in kwashiorkor?|Flaky paint dermatosis [TOM p925]", "Liver in kwashiorkor?|Enlarged and fatty [TOM p925]", "Tongue?|Bright red, smooth, may be scalloped [TOM p925]", "Why is caries reduced?|Lack of carbohydrate substrate [TOM p925]", "Defect of deciduous teeth?|Linear hypoplasia [TOM p925]", "Severe oral infection?|Maxillofacial gangrene [TOM p925]", "Anemia type?|Normocytic normochromic [TOM p925]", "Diet used?|Milk-based formula with corn oil and maltodextrin [TOM p925]"]),

    _topic("amyloidosis", "Amyloidosis", _LONG, [
        "Amyloid protein laid down in tissues (TOM p925).",
        "Type A secondary, B primary, C aging and local (TOM p925).",
        "Macroglossia with yellow nodules and tooth marks (TOM p926).",
        "Bluish, spongy gingiva; dry mouth (TOM p926).",
        "Congo red: birefringence and dichroism (TOM p926)."
    ], "A large firm tongue in an adult with fatigue and purpura: think of myeloma behind it (TOM p925-926).", [
        _lq([("L", "Discuss types, clinical and oral features, diagnosis and management of amyloidosis."), ("S", "(a) Oral manifestations of amyloidosis; (b) Forms of amyloid."), ("B", "(1) Stain for amyloid; (2) Cause of macroglossia in amyloidosis.")]),
        _sec("2. Forms and Types", """### Forms of Amyloid *(TOM p925)*

| Form | Seen in |
| :--- | :--- |
| **A (secondary)** | Long inflammation, genetic disease, familial Mediterranean fever |
| **B (primary)** | Immunoglobulin **light chain** origin; multiple myeloma, macroglobulinemia |
| **C** | Aging, localized, pheochromocytoma |

### Types of Disease *(TOM p925)*
Primary; with multiple myeloma (adults); secondary to chronic inflammation; localized (skin, bladder, airway); familial (Mediterranean, polyneuropathy); hormone related (endocrine tumors).

### Causes *(TOM p925)*
Rheumatoid arthritis; tuberculosis, osteomyelitis, regional enteritis, ulcerative colitis; myeloma, Hodgkin's lymphoma, renal cell carcinoma."""),
        _sec("3. Clinical Features", """### Body *(TOM p925-926)*
* **Kidney, heart, gut**, liver, airway, skin, eye, adrenal, nerve, spleen.
* Fatigue, ankle edema, dyspnea, paresthesia, orthostatic hypotension, weight loss.
* **Purpura**; **waxy lesions** of eyelid, nasolabial fold, neck, axilla, perineum that bleed on pressure.
* **Congestive cardiac failure**; large liver, malabsorption, colitis."""),
        _sec("4. Oral Manifestations", """### Mouth *(TOM p926)*
* Hard to chew, swallow, talk; **vocal cord paresis** from deposits in the upper larynx.
* **Macroglossia** in primary and secondary forms: submucosa and muscle; **garnet-colored** swellings, **yellow nodules** on the lateral border, **tooth marks**, less movement; nodules of cheek and lip.
* **Gingiva** bluish, spongy, hypertrophied.
* **Xerostomia** from the salivary glands. Yellow nodules of the face."""),
        _sec("5. Diagnosis and Management", """### Tests *(TOM p926)*
**Congo red:** birefringence and dichroism. **99mTc scan** finds soft-tissue deposits.

### Treatment *(TOM p926)*
**Melphalan**; melphalan with prednisone and fluoxymesterone; renal transplant; **debulking** of the tongue."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Waxy skin, big tongue, Congo red** *(TOM p926)*."""),
    ], [
        _cmp("Primary versus Secondary Amyloid (TOM p925)", "Feature|Primary, B|Secondary, A", "Origin|Immunoglobulin light chain|Fibrillar protein, unknown origin", "Disease|Myeloma|Chronic inflammation"),
        _cmp("Macroglossia of Amyloid versus Acromegaly (TOM p860, p926)", "Feature|Amyloidosis|Acromegaly", "Tongue|Nodular, garnet and yellow|Smooth large (extra)", "Jaw|Normal|Class III"),
    ], "Large tongue with yellow lateral nodules and tooth marks, a waxy eyelid, and an amyloid deposit under Congo red.", [
        "What is amyloidosis?|Deposition of amyloid in tissue [TOM p925]", "Which form comes from light chains?|Type B, primary [TOM p925]", "Disease linked to type A?|Familial Mediterranean fever and chronic inflammation [TOM p925]", "Tumor linked to type B?|Multiple myeloma [TOM p925]", "Commonest oral sign?|Macroglossia [TOM p926]", "Color of tongue swellings?|Garnet, with yellowish nodules on the border [TOM p926]", "Gingiva?|Bluish, spongy and hypertrophied [TOM p926]", "Why is speech difficult?|Paresis of the vocal cord from deposits [TOM p926]", "Skin lesion?|Waxy lesions that bleed on pressure [TOM p926]", "Stain?|Congo red [TOM p926]", "What does the stain show?|Birefringence and dichroism [TOM p926]", "Alkylating agent used?|Melphalan [TOM p926]", "Surgery for the tongue?|Debulking [TOM p926]"]),

    _topic("porphyria", "Porphyria", _LONG, [
        "Enzyme defect in heme formation; porphyrins collect (TOM p926).",
        "Erythropoietic: marrow; hepatic: liver (TOM p926).",
        "First sign: red urine (TOM p926).",
        "Red-brown teeth glow red in ultraviolet light (TOM p926).",
        "Stop trigger drugs; heme arginate, glucose (TOM p926)."
    ], "Before giving a new drug to a patient with acute porphyria ask the physician: drugs trigger the attack (TOM p926).", [
        _lq([("L", "**[TB]** Classify porphyria and discuss in detail about clinical features, oral manifestation and management."), ("S", "(a) Classification of porphyria; (b) Teeth in porphyria."), ("B", "(1) First sign of porphyria; (2) Urine test in porphyria.")],
            [("Porphyria", "It is a group of disorders in which there is defect in enzymes involved in heme mechanism.", "TOM p926")], _BOOK),
        _sec("2. Classification", """### Two Sites *(TOM p926; DMR p698)*

| Site | Types |
| :--- | :--- |
| **Erythropoietic** (marrow, developing red cells) | Uroporphyria; protoporphyria |
| **Hepatic** (liver) | Acute intermittent; variegate; cutanea tarda (printed cutaneous); hereditary coproporphyria |"""),
        _sec("3. Clinical Features", """### Body *(TOM p926)*
* Non-sex-linked **recessive**; sexes equal.
* **Red urine** with uroporphyrin: at birth or in the first two years.
* **Photosensitivity:** not in the newborn; comes with sunlight.
* **Vesicles and bullae** of face, back, hands; fluid **fluoresces red**; slow healing, depressed pigmented scars.
* **Anemia** often.
* **Hepatic form:** abdominal crisis, psychological symptoms, loss of myelin."""),
        _sec("4. Oral Manifestations", """### Mouth *(TOM p926)*
* **Teeth:** porphyrin binds **calcium phosphate** in dentin; both dentitions **red or brownish**, red fluorescence in ultraviolet light.
* **Mucosa:** bullous, erosive lesions.
* Atrophic **cheilitis**; advanced **periodontal disease**."""),
        _sec("5. Diagnosis and Management", """### Tests *(TOM p926)*
Red urine, photophobia, oral ulcers. Urine: **5-aminolevulinic acid and porphobilinogen**.

### Treatment *(TOM p926)*
**Venesection** cuts hepatic iron. **Stop trigger drugs.** Intravenous **heme arginate**, fluid, electrolytes, glucose.

Erythropoietic porphyria with hemolysis is also in the blood chapter *(TOM p889)*."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Red urine first, red teeth later, red glow always** *(TOM p926)*."""),
    ], [
        _cmp("Erythropoietic versus Hepatic (TOM p926)", "Feature|Erythropoietic|Hepatic", "Site|Marrow|Liver", "Main signs|Skin and teeth|Abdomen, nerves, mind"),
        _cmp("Two Chapters on Porphyria (TOM p889, p926)", "Page|Treatment given", "p889|Splenectomy", "p926|Venesection, stop drugs, heme arginate"),
    ], "Heme pathway with a broken step; marrow and liver as two sites; red-brown tooth glowing in ultraviolet light.", [
        "Basic defect?|Enzyme defect in heme formation [TOM p926]", "Two main groups?|Erythropoietic and hepatic [TOM p926]", "Name the hepatic types?|Acute intermittent, variegate, cutanea tarda and hereditary coproporphyria [TOM p926]", "Inheritance?|Non-sex-linked recessive [TOM p926]", "First sign?|Red urine [TOM p926]", "Cause of photosensitivity?|Porphyrin in the skin [TOM p926]", "Why do teeth take up porphyrin?|It has affinity for calcium phosphate [TOM p926]", "Color of the teeth?|Red or brownish [TOM p926]", "Ultraviolet test?|Red fluorescence [TOM p926]", "Urine findings?|5-aminolevulinic acid and porphobilinogen [TOM p926]", "Why venesection?|To reduce hepatic iron overload [TOM p926]", "Drug given intravenously?|Heme arginate [TOM p926]", "Signs of the hepatic form?|Abdominal crisis and psychological symptoms [TOM p926]"]),

    _topic("lch_clinical", "Langerhans Cell Histiocytosis: Names, Variants and Clinical Features", _LONG, [
        "Abnormal proliferation of Langerhans cells or precursors (DMR p699).",
        "Hand-Schuller-Christian, Letterer-Siwe, eosinophilic granuloma (TOM p927).",
        "Triad: punched-out skull, exophthalmos, diabetes insipidus (TOM p927).",
        "Letterer-Siwe: infant, rash, fever, fatal (TOM p927; DMR p701).",
        "10 percent have oral lesions, often first (DMR p699)."
    ], "Socket that will not heal in a child with loose teeth: biopsy the granulation tissue (TOM p928).", [
        _lq([("L", "Discuss Langerhans cell histiocytosis: variants, clinical, oral and radiographic features and management."), ("S", "(a) Hand-Schuller-Christian disease; (b) Letterer-Siwe disease; (c) Eosinophilic granuloma."), ("B", "(1) Triad of Hand-Schuller-Christian disease; (2) Histiocytosis X.")],
            [("Langerhans cell histiocytosis (DMR)", "The disorders included in the category of Langerhan's cell histiocytosis (LCH) are abnormalities that result from the abnormal proliferation of Langerhan's cells or their precursors.", "DMR p699"), ("Letterer-Siwe disease", "It is an acute fulminating disease, which invariably occurs in infants usually before the age of 3 years.", "TOM p927")]),
        _sec("2. History of the Names", """### Time Line *(TOM p927)*

| Year | Name | Event |
| :--- | :--- | :--- |
| **1893** | Hand | Child: diabetes insipidus, large liver and spleen, punched-out skull |
| **1915, 1920** | Schuller; Christian | Same picture |
| **1924, 1933** | Letterer; Siwe | Infant: fever, large organs, petechiae |
| **1940** | Otani and Ehrlich | Seven solitary granulomas of bone |
| **1953** | Lichtenstein | **Histiocytosis X** |
| **Now** | | **Langerhans cell histiocytosis** |

Once thought a disturbance of lipid metabolism; TOM ties Hand-Schuller-Christian disease to **cholesterol** error."""),
        _sec("3. Classification", """### Old and New *(TOM p927; DMR p699)*
* **Old:** eosinophilic granuloma (solitary); Hand-Schuller-Christian (chronic disseminated, xanthomatosis, multifocal); Letterer-Siwe (acute disseminated).
* **New:** **nonmalignant** (unifocal or multifocal eosinophilic granuloma) and **malignant** (Letterer-Siwe, variants of histiocytic lymphoma). All forms are **clonal**."""),
        _sec("4. Clinical Features", """### Compared *(TOM p927-928; DMR p699-701)*

| Feature | Hand-Schuller-Christian | Letterer-Siwe | Eosinophilic granuloma |
| :--- | :--- | :--- | :--- |
| **Age** | Under 5; up to third decade *(DMR)* | Under 1 *(TOM)*, under 3 *(TOM, DMR)* | Older child, young adult |
| **Sex** | Boys 2:1 | Not given | Male 2:1 |
| **Main signs** | **Triad**; facial asymmetry; otitis media; papules, nodules | **Skin rash** of trunk, scalp, limbs; spiking low fever; large spleen, liver, nodes; lung, gut; anemia, hemorrhage | **Local dull pain**, swelling; round, well-marked bone lesion |
| **Sites** | Skull, face | Whole body | Skull, mandible, femur, humerus, rib; pelvis *(DMR)*; rarely soft tissue |
| **Course** | Chronic, comes and goes; many fatal *(DMR)* | Fulminating, fatal | Best (implied); tissue soft brown, later gray and fibrous |"""),
        _sec("5. Oral Manifestations", """### By Form *(TOM p928; DMR p699-701)*
* **Hand-Schuller-Christian:** sore mouth, ulcers, halitosis, bad taste, loose sore teeth, early exfoliation, **sockets do not heal**, alveolar loss.
* **Letterer-Siwe:** ulcers, **gingival hyperplasia**, diffuse jaw destruction, early loss of teeth.
* **Eosinophilic granuloma:** jaw swelling, soft mass, bleeding gingiva, pain, ulcer; mimics **juvenile periodontitis**; teeth slough."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Skull, eye, thirst** *(TOM p927)*."""),
    ], [
        _cmp("Three Forms at a Glance (TOM p927-928)", "Form|Patient|Clue", "Hand-Schuller-Christian|Child|Triad", "Letterer-Siwe|Infant|Rash and fever", "Eosinophilic granuloma|Young adult|Solitary bone lesion"),
        _cmp("Age in Letterer-Siwe Disease (TOM p927; DMR p701)", "Place|Age", "TOM, variant|Before 3 years", "TOM, clinical|Under 1 year", "DMR|Below 3 years"),
    ], "Child's head with punched-out skull holes, bulging eye and a water glass; infant with trunk rash; jaw with one round hole.", [
        "Old collective name?|Histiocytosis X [TOM p927]", "Who proposed histiocytosis X?|Lichtenstein in 1953 [TOM p927]", "Classic triad?|Punched-out skull lesions, exophthalmos and diabetes insipidus [TOM p927]", "Which form is fulminating?|Letterer-Siwe disease [TOM p927]", "Which form is solitary?|Eosinophilic granuloma [TOM p927]", "First sign of Letterer-Siwe disease?|Skin rash of trunk, scalp and extremities [TOM p927]", "Sex ratio in eosinophilic granuloma?|Male to female 2:1 [TOM p928]", "What does the jaw lesion mimic?|Juvenile periodontitis [TOM p928]", "What happens to extraction sockets?|They fail to heal [TOM p928]", "How many have oral lesions?|About 10 percent [DMR p699]", "Gingiva in Letterer-Siwe disease?|Hyperplasia [TOM p928]", "Is it clonal?|Yes, all forms [DMR p699]", "Other name of Hand-Schuller-Christian disease?|Chronic disseminated histiocytosis X or xanthomatosis [TOM p927]"]),

    _topic("lch_radiology", "Langerhans Cell Histiocytosis: Radiographic Features, Diagnosis and Management", _LONG, [
        "Punched-out lucency without cortical margin (TOM p928).",
        "Scooped-out alveolar bone, starting at mid root (DMR p701).",
        "Floating teeth, little root resorption (TOM p928).",
        "Birbeck granules: rod-shaped (TOM p929).",
        "Curettage, radiation, intralesional steroid, chemotherapy (TOM p929)."
    ], "Periodontitis starts at the crest; histiocytosis starts at mid root and scoops the bone (DMR p701).", [
        _lq([("L", "Describe radiographic features, differential diagnosis and management of Langerhans cell histiocytosis."), ("S", "(a) Floating teeth appearance; (b) Scooped-out appearance; (c) Differential diagnosis of eosinophilic granuloma."), ("B", "(1) Birbeck granules; (2) Punched-out lesion.")]),
        _sec("2. Radiographic Features by Form", """### Table *(TOM p928; DMR p701)*

| Form | Signs |
| :--- | :--- |
| **Hand-Schuller-Christian** | **Skull:** front of vault, floor of anterior and middle fossa; also long bones, mandible. Lucent, sharp, no cortex, **punched out**. Alveolar: starts below the crest, mesial and distal crest stay: **scooped out** |
| **Letterer-Siwe** | **Floating teeth** above the mandibular canal, mostly posterior; displaced teeth and follicles; pathological fracture |
| **Eosinophilic granuloma** | Mandible more, **posterior and ramus**; one or many; round or elliptical; punched out, border rarely hyperostotic; floating teeth; **periosteal new bone**; sclerosis if infected |"""),
        _sec("3. Fine Points", """### DMR Adds *(DMR p700-701)*
* Alveolar lesion begins at **mid root**, grows in a circle, then takes the crest.
* **Lamina dura** lost; only minor root resorption.
* Periosteal bone, commoner with **intraosseous** lesions, looks like that of inflammation.
* Foci may join in time: hanging tooth look.
* **CT:** outer cortex and soft tissue. **Nuclear scan:** other bones."""),
        _sec("4. Diagnosis and Differential", """### Biopsy and Blood *(TOM p929)*
**Langerhans cells** with rod-shaped **Birbeck granules**; plasma cells, lymphocytes, giant cells. Anemia; less often low white cells, platelets. **Serum cholesterol normal, tissue cholesterol raised.**

### Differential *(TOM p929; DMR p701)*

| Disease | Difference |
| :--- | :--- |
| **Oral carcinoma** | Older; irregular border |
| **Periodontal disease** | Starts at the crest; condensing osteitis |
| **Primordial, dentigerous cyst** | Rounder, corticated |
| **Benign giant cell tumor** | Bone inside, expansion |
| **Traumatic bone cyst** | Better defined |
| **Fibrous dysplasia** | Marked, corticated border |
| **Apical infection** | Dead pulp |
| **Cherubism** | Bilateral, jaws only |
| **Metastatic carcinoma** | Known primary; rare in children |
| **Leukemia** | Starts deep in the medulla; histiocytosis at the crest |
| **Multiple myeloma** | Albumin-globulin ratio reversed; **Bence Jones** protein |"""),
        _sec("5. Management", """### By Extent *(TOM p929; DMR p701)*
**Curettage** or excision; limited **radiation** if out of reach; **intralesional corticosteroid**; disseminated: **prednisolone, vinblastine, etoposide, cyclophosphamide**."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Punched, scooped, floating** *(TOM p928)*."""),
    ], [
        _cmp("Histiocytosis versus Periodontitis (DMR p701)", "Feature|Histiocytosis|Periodontitis", "Starts|Mid root|Crest", "Shape|Scooped out|Down the root surface", "Border|No sclerosis|Condensing osteitis"),
        _cmp("Local versus Disseminated Disease (TOM p929)", "Extent|Treatment", "Local|Curettage, steroid injection", "Disseminated|Chemotherapy"),
    ], "Skull with sharp round holes, and a mandible with molars floating in a scooped-out lucency; rod-shaped Birbeck granule.", [
        "Typical border in the skull?|Punched out, without cortical margin [TOM p928]", "Why scooped out?|Destruction starts below the crest and the crest remains at the sides [TOM p928]", "Where does the alveolar lesion begin?|Mid root region [DMR p701]", "What is floating teeth?|Teeth standing in space after bone support is lost [TOM p928]", "Common jaw site?|Posterior mandible and ramus [DMR p701]", "Diagnostic granule?|Birbeck granule [TOM p929]", "Shape of the granule?|Rod shaped [TOM p929]", "Serum cholesterol?|Normal, but tissue cholesterol is raised [TOM p929]", "How is leukemia different?|It begins deep in the medulla [TOM p929]", "Protein that suggests myeloma?|Bence Jones protein [TOM p929]", "Treatment of a local lesion?|Curettage or excision [TOM p929]", "Drugs for disseminated disease?|Prednisolone, vinblastine, etoposide and cyclophosphamide [TOM p929]", "Is root resorption marked?|No, only minor [DMR p701]"]),

    _topic("gaucher_disease", "Gaucher's Disease", _LONG, [
        "Lack of glucocerebrosidase; autosomal recessive (TOM p929).",
        "Type I no brain, II acute, III subacute (TOM p929).",
        "Large spleen, liver, nodes; bleeding; pingueculae (TOM p929).",
        "Porous jaws; worm-eaten premolar and molar bone (TOM p929).",
        "Crumpled silk cytoplasm; enzyme replacement (TOM p929)."
    ], "Extraction in the affected area may bleed badly: check platelets first (TOM p929).", [
        _lq([("S", "(a) **[TB]** Gaucher disease; (b) Radiographic features of Gaucher's disease; (c) Types of Gaucher's disease."), ("L", "Discuss Gaucher's disease."), ("B", "(1) Pingueculae; (2) Gaucher cell; (3) Enzyme lacking in Gaucher's disease.")],
            [("Gaucher's disease (DMR)", "This is a familial derangement of lipid metabolism.", "DMR p702")], _BOOK),
        _sec("2. Cause and Types", """### Defect *(TOM p929)*
Faulty metabolism of **kerasin**. No **glucocerebrosidase**: glucosylceramide fills lysosomes of macrophages and monocytes, chiefly in marrow.

### Types *(TOM p929; DMR p702)*

| Type | Feature |
| :--- | :--- |
| **I** chronic, non-neuronopathic | No cerebral involvement |
| **II** acute, infantile, neuronopathic | Large liver and spleen, central nervous system |
| **III** subacute neuronopathic | Like II, later and longer |"""),
        _sec("3. Clinical Features", """### Body and Mouth *(TOM p929; DMR p702)*
* Mostly **adults**, slow. Large nodes, spleen, less so liver.
* **Bone pain** from marrow; anemia, **thrombocytopenia**.
* **Bleeding** of nose and **gums**, and after extraction.
* Pigmented skin; **pingueculae:** thick brownish conjunctival tissue.
* Infantile form: death within the first year *(TOM)*; death usually before 3 years *(DMR)*."""),
        _sec("4. Radiographic Features", """### Bone *(TOM p929; DMR p702)*
* Gaucher cells replace marrow: **rarefaction**.
* **Generalized porosity** of both jaws, trabeculae lost, thin mandibular cortex.
* **Pseudocystic lucencies** in mandibular molar, premolar and mental region and maxillary premolar region: **worm eaten**; also in long bones. Lamina dura lost."""),
        _sec("5. Diagnosis and Management", """### Biopsy *(TOM p929)*
Spleen, liver: **Gaucher cell**, round, pale, small eccentric nucleus, **wrinkled or crumpled silk** cytoplasm.

### Treatment *(TOM p929; DMR p702)*
**Macrophage-targeted glucocerebrosidase**, purified or recombinant."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Crumpled silk cell, worm-eaten jaw** *(TOM p929)*."""),
    ], [
        _cmp("Gaucher's versus Niemann-Pick (TOM p929-930)", "Feature|Gaucher's|Niemann-Pick", "Enzyme|Glucocerebrosidase|Sphingomyelinase", "Cell|Crumpled silk|Foam cell", "Death|Infant form early; adult slow|Within 3 years"),
        _cmp("Death in Gaucher's Disease: Two Books (TOM p929; DMR p702)", "Book|Statement", "TOM|Infantile form within the first year", "DMR|Usually before 3 years"),
    ], "Pale cell with a small side nucleus and silk-like folds, and a mandible with worm-eaten premolar and molar bone.", [
        "Enzyme lacking?|Glucocerebrosidase [TOM p929]", "Inheritance?|Autosomal recessive [TOM p929]", "Which type spares the brain?|Type I [TOM p929]", "What are pingueculae?|Thick brown conjunctival fibrous tissue [TOM p929]", "Why do gums bleed?|Thrombocytopenia is present [TOM p929]", "Why bone pain?|Marrow changes [TOM p929]", "Jaw appearance?|Generalized porosity with worm-eaten areas [TOM p929]", "Site in the mandible?|Molar and premolar region [DMR p702]", "Cytoplasm of the Gaucher cell?|Wrinkled or crumpled silk [TOM p929]", "Position of its nucleus?|Eccentric [TOM p929]", "Treatment?|Enzyme replacement [TOM p929]", "Risk at extraction?|Bleeding [TOM p929]"]),

    _topic("niemann_pick_tay_sachs", "Niemann-Pick Disease and Tay-Sachs Disease", _SHORT, [
        "Niemann-Pick: lack of sphingomyelinase (TOM p930).",
        "Large liver and spleen, slow growth, nerve signs (TOM p930).",
        "Foam cells with lipid droplets (TOM p930).",
        "Tay-Sachs: lack of hexosaminidase A (TOM p930).",
        "Death within 3 years; at 3 to 5 years (TOM p930)."
    ], "Both are infant diseases met as a family history rather than in the chair (extra; facts TOM p930).", [
        _lq([("S", "(a) Niemann-Pick disease; (b) Tay-Sachs disease."), ("B", "(1) Foam cell; (2) Enzyme lacking in Tay-Sachs disease.")]),
        _sec("2. Niemann-Pick Disease", """### Features *(TOM p930)*
* **Sphingomyelin lipidosis:** phospholipid stored.
* Lungs, liver, nervous system. **Hepatosplenomegaly**, poor physical and mental growth, severe nerve disturbance.
* **Biopsy: foam cell**, large reticuloendothelial cell with many lipid droplets.
* Symptomatic care; death within **3 years**. Enzyme replacement, organ transplant, **genetic counseling**."""),
        _sec("3. Tay-Sachs Disease", """### Features *(TOM p930)*
No **hexosaminidase A**: **ganglioside** fills lysosomes of **neurons**. Heterogeneous; nerve degeneration after birth; death at **3 to 5 years**."""),
        _sec("4. Viva Pearls & Must-Draw", """* **Pick has foam, Sachs has ganglioside** *(TOM p930)*."""),
    ], [
        _cmp("Niemann-Pick versus Tay-Sachs (TOM p930)", "Feature|Niemann-Pick|Tay-Sachs", "Enzyme|Sphingomyelinase|Hexosaminidase A", "Stored|Phospholipid|Ganglioside", "Site|Liver, spleen, lung, nerve|Neuron"),
        _cmp("Age at Death (TOM p930)", "Disease|Age", "Niemann-Pick|Within 3 years", "Tay-Sachs|3 to 5 years"),
    ], "Foam cell full of droplets beside a neuron swollen with ganglioside.", [
        "Another name for Niemann-Pick disease?|Sphingomyelin lipidosis [TOM p930]", "Enzyme lacking in it?|Sphingomyelinase [TOM p930]", "What is stored?|Phospholipid [TOM p930]", "Organs involved?|Lungs, liver and nervous system [TOM p930]", "Typical cell?|Foam cell [TOM p930]", "What fills the foam cell?|Lipid droplets [TOM p930]", "Survival?|Death usually within 3 years of age [TOM p930]", "Enzyme lacking in Tay-Sachs disease?|Hexosaminidase A [TOM p930]", "What collects in Tay-Sachs disease?|Ganglioside [TOM p930]", "In which cells?|Neurons [TOM p930]", "Age at death in Tay-Sachs disease?|3 to 5 years [TOM p930]", "Advice to the family?|Genetic counseling [TOM p930]"]),

    _topic("hurler_syndrome", "Hurler's Syndrome", _LONG, [
        "Mucopolysaccharide disturbance; autosomal recessive (TOM p930).",
        "Seen by 2 years; death before puberty (TOM p930).",
        "Large head, saddle nose, corneal clouding, claw hand (TOM p930).",
        "Short broad mandible, prominent gonion, spaced small teeth (TOM p930).",
        "Lucencies like dentigerous cysts (TOM p930-931)."
    ], "Child with coarse face, open mouth and several dentigerous-cyst-like lucencies: test the urine (TOM p930-931).", [
        _lq([("S", "(a) **[TB]** Hurler syndrome; (b) Oral manifestations of Hurler's syndrome."), ("L", "Discuss Hurler's syndrome."), ("B", "(1) Claw hand; (2) Gargoyle cells.")],
            [("Hurler's syndrome", "It is disturbance of mucopolysaccharide metabolism, which is characterized by elevated mucopolysaccharide excretion ratio and an excessive intracellular accumulation of chondroitin sulphate B and heparin sulphate in those tissue and organ where they are normally found.", "TOM p930")], _BOOK),
        _sec("2. Clinical Features", """### Child *(TOM p930; DMR p702)*

| Part | Sign |
| :--- | :--- |
| **Head** | Large, prominent forehead |
| **Eyes** | Hypertelorism, puffy lids, bushy brows, **corneal clouding** |
| **Nose** | Broad saddle nose, wide nostrils, noisy breathing |
| **Mouth** | Thick lips, large tongue, open |
| **Trunk** | Short neck, spinal defect, large liver and spleen, big abdomen |
| **Limbs** | **Claw hand** from flexion contracture |
| **Mind** | Mentally challenged *(DMR)* |

DMR ascribes it to deficiency of mucopolysaccharides; TOM to their **accumulation**."""),
        _sec("3. Oral and Radiographic Features", """### Jaws *(TOM p930-931; DMR p702)*
* Mandible **short and broad**; **prominent gonions**, wide intergonial distance.
* Teeth small, misshapen, **spaced**. Gingival hyperplasia; poor hygiene *(DMR)*.
* **Radiograph:** local bone destruction, seen as **hyperplastic dental follicles** and resembling dentigerous cyst."""),
        _sec("4. Diagnosis and Management", """### Tests *(TOM p931)*
Mucopolysaccharide in **urine** and in liver, spleen, nerve, cartilage, bone, heart. Fibroblasts become **clear (gargoyle) cells**.

### Outcome *(TOM p930-931; DMR p702)*
No treatment. Death before **10 years** from pneumonia and cardiac failure; elsewhere before or at puberty."""),
        _sec("5. Viva Pearls & Must-Draw", """* **Big head, clawed hand, broad jaw, cyst-like follicles** *(TOM p930-931)*."""),
    ], [
        _cmp("Hurler's versus Cretinism (TOM p863, p930)", "Feature|Hurler's|Cretinism", "Cause|Mucopolysaccharide|Thyroid hormone lack", "Cornea|Clouded|Not described", "Treatment|None|Thyroxine"),
        _cmp("Hurler Lucency versus Dentigerous Cyst (TOM p930-931)", "Feature|Hurler's|Dentigerous cyst", "Nature|Hyperplastic follicle|True cyst", "Other signs|Coarse face, claw hand|None"),
    ], "Child's face with big forehead, saddle nose, thick lips; claw hand; short broad mandible with a cyst-like follicle.", [
        "What is disturbed?|Mucopolysaccharide metabolism [TOM p930]", "Inheritance?|Autosomal recessive [TOM p930]", "Two substances that collect?|Chondroitin sulfate B and heparin sulfate [TOM p930]", "Age it appears?|Within the first two years [TOM p930]", "Nose?|Broad saddle nose [TOM p930]", "Cornea?|Progressive clouding [TOM p930]", "Hand?|Claw hand [TOM p930]", "Mandible?|Short, broad with prominent gonions [TOM p930]", "Teeth?|Small, misshapen and spaced [TOM p930]", "Radiographic lesion resembles?|Dentigerous cyst [TOM p931]", "What is it really?|Hyperplastic dental follicle [TOM p930]", "Special cell?|Clear or gargoyle cell [TOM p931]", "Causes of death?|Pneumonia and cardiac failure [TOM p931]"]),

    _topic("fructose_intolerance_hypoglycemia", "Hereditary Fructose Intolerance, Lipoid Proteinosis and Hypoglycemia", _LONG, [
        "Fructose 1-phosphate aldolase lacking (TOM p931).",
        "Aversion to sweets, few caries (TOM p931).",
        "Hypoglycemia: hunger, sweat, tremor, confusion (TOM p931).",
        "Conscious: orange juice; unconscious: glucagon 1 mg (TOM p931).",
        "Child glucagon 0.025 mg/kg (TOM p931)."
    ], "Diabetic patient turns odd, sweaty and drunk-like in the chair: give sugar at once (TOM p931).", [
        _lq([("S", "(a) Hypoglycemia in the dental clinic; (b) Hereditary fructose intolerance."), ("L", "Discuss causes, clinical features and emergency management of hypoglycemia."), ("B", "(1) Dose of glucagon; (2) Why caries is low in fructose intolerance.")],
            [("Hypoglycemia", "It is a subnormal blood glucose level.", "TOM p931")]),
        _sec("2. Fructose Intolerance and Lipoid Proteinosis", """### Fructose Intolerance *(TOM p931)*
Autosomal recessive. **Hypoglycemia and vomiting** after fructose; strong **dislike of sweets and fruit**; **fewer caries**.

### Lipoid Proteinosis *(TOM p931)*
The page sends the reader to Chapter 8 of the book, on keratotic and nonkeratotic lesions."""),
        _sec("3. Hypoglycemia: Causes and Features", """### Causes *(TOM p931)*
Late meal, low calories, unusual exertion, insulin measurement error or **overdose**, brittle diabetic, oral drugs.

### Features *(TOM p931)*
* **Early:** sudden hunger, sweating, tremor, anxiety, faintness, nausea, palpitation.
* **Later:** confusion, bizarre or aggressive behavior, staggering, seems drunk, seizure, **loss of consciousness**.
* **Signs:** rapid pulse, pressure may rise, mild hypothermia; cold clammy skin."""),
        _sec("4. Management", """### In Order *(TOM p931)*
1. Call the **physician**; keep **airway** and ventilation.
2. **Glucometer.**
3. **Conscious:** orange juice or other fast sugar.
4. **Cannot swallow: glucagon** IM or SC: adult **1 mg**, child **0.025 mg/kg**; repeat in 5 to 20 minutes.
5. Response expected in **5 minutes**. It harms veins less than 50 percent dextrose. Start normal saline to keep the vein open."""),
        _sec("5. Viva Pearls & Must-Draw", """* **Awake: juice. Asleep: glucagon** *(TOM p931)*."""),
    ], [
        _cmp("Hypoglycemia versus Hyperglycemia (TOM p872, p931)", "Feature|Hypoglycemia|Hyperglycemia", "Onset|Sudden|Slow", "Skin|Cold, clammy|Warm, dry", "Treatment|Sugar, glucagon|Refer"),
        _cmp("Adult versus Child Glucagon (TOM p931)", "Patient|Dose", "Adult|1 mg", "Child|0.025 mg/kg"),
    ], "Sweating patient in the chair; arrow to orange juice if awake and to a glucagon syringe if not.", [
        "Enzyme lacking in fructose intolerance?|Fructose 1-phosphate aldolase [TOM p931]", "Its effect on caries?|Fewer caries [TOM p931]", "Its inheritance?|Autosomal recessive [TOM p931]", "Common cause of hypoglycemia in a diabetic?|Insulin overdose or a delayed meal [TOM p931]", "First symptom?|Sudden hunger with sweating and tremor [TOM p931]", "Skin in hypoglycemia?|Cold and clammy [TOM p931]", "Pulse?|Rapid [TOM p931]", "Treatment if conscious?|Orange juice or fast sugar [TOM p931]", "Treatment if unable to swallow?|Glucagon IM or SC [TOM p931]", "Adult dose of glucagon?|1 mg [TOM p931]", "Child dose?|0.025 mg per kg [TOM p931]", "How soon should it act?|Within 5 minutes [TOM p931]", "Advantage over 50 percent dextrose?|Less sclerosing to veins [TOM p931]"]),

    _topic("acrodermatitis_enteropathica", "Acrodermatitis Enteropathica (Zinc Deficiency)", _SHORT, [
        "Autosomal recessive; zinc cures it (TOM p931).",
        "Childhood, after weaning (TOM p932).",
        "Skin lesion, hair loss, nail change, diarrhea (TOM p932).",
        "Perioral erosions, candidiasis, white papillomas (TOM p932).",
        "Zinc sulfate 220 mg daily (TOM p932)."
    ], "Weeping rash round the mouth, fingers and buttocks soon after weaning: think zinc (TOM p932).", [
        _lq([("S", "(a) Acrodermatitis enteropathica; (b) Oral manifestations of zinc deficiency."), ("B", "(1) Four primary signs; (2) Dose of zinc sulfate.")]),
        _sec("2. Clinical and Oral Features", """### Body *(TOM p931-932)*
* Rare. **Four signs: skin lesion, hair loss, nail change, diarrhea.**
* Early: red, pustular, moist erosions of face and mouth. Later: vesiculobullous rash of **buttocks, elbows, fingers, toes**. Slow growth, mental change.

### Mouth *(TOM p932)*
* **Perioral** weeping erosions, angular fissures, dermatitis.
* Buccal mucosa, palate, gingiva, tonsil: red and white spots, erosions, ulcers, desquamation.
* **Candidiasis**; many small **white papillomas** of cheek and tongue border; severe halitosis.
* Called stomatitis, glossitis, or thrush-like stomatitis."""),
        _sec("3. Diagnosis and Management", """### Test and Treatment *(TOM p932)*
Serum **zinc** low. **Zinc sulfate 220 mg daily:** remarkable improvement."""),
        _sec("4. Viva Pearls & Must-Draw", """* **Acral rash, enteric trouble, zinc cure** *(TOM p932)*."""),
    ], [
        _cmp("Acrodermatitis versus Candidiasis Alone (TOM p932)", "Feature|Acrodermatitis|Candidiasis alone (extra)", "Skin of limbs|Rash|None", "Hair|Lost|Normal", "Zinc|Low|Normal"),
        _cmp("Early versus Full Disease (TOM p932)", "Stage|Site", "Early|Orofacial", "Full|Buttocks, elbows, fingers, toes"),
    ], "Infant outline with red patches at mouth, elbows, fingers, buttocks and toes; thin hair; zinc tablet.", [
        "Which mineral lacks?|Zinc [TOM p931]", "Inheritance?|Autosomal recessive [TOM p931]", "When does it appear?|After weaning [TOM p932]", "Four primary signs?|Skin lesions, hair loss, nail changes and diarrhea [TOM p932]", "Where is the late rash?|Buttocks, elbows, fingers and toes [TOM p932]", "Perioral lesion?|Weeping erosions with angular fissures [TOM p932]", "Common infection?|Candidiasis [TOM p932]", "White lesions of the cheek and tongue?|Small papillomas [TOM p932]", "Breath?|Severe halitosis [TOM p932]", "Laboratory finding?|Low serum zinc [TOM p932]", "Treatment?|Zinc sulfate 220 mg daily [TOM p932]", "Effect on growth?|Retarded [TOM p932]"]),

    _topic("hypophosphatasia", "Phosphorus and Hypophosphatasia", _LONG, [
        "Low serum alkaline phosphatase; high urinary phosphoethanolamine (TOM p932).",
        "Autosomal recessive; perinatal, infantile, juvenile, adult (TOM p932).",
        "Early loss of deciduous incisors: no cementum (TOM p933; DMR p704).",
        "Beaten copper skull (TOM p933).",
        "No sure cure; prosthesis, counseling (TOM p933)."
    ], "Baby incisor falls out with a full root and no inflammation: order alkaline phosphatase (TOM p933; DMR p704).", [
        _lq([("L", "Discuss types, clinical, oral and radiographic features and management of hypophosphatasia."), ("S", "(a) Premature loss of deciduous teeth in hypophosphatasia; (b) Beaten copper appearance; (c) Pseudohypophosphatasia."), ("B", "(1) Enzyme lacking in hypophosphatasia; (2) Need of phosphorus.")],
            [("Hypophosphatasia (DMR)", "This is a rare inherited disorder that is caused by either a reduced production or a defective function of alkaline phosphatase.", "DMR p703")]),
        _sec("2. Phosphorus", """### Role and Need *(TOM p932)*
Phosphorylation of fat and carbohydrate; phosphoproteins (casein), nerve polypeptides; **ATP** for muscle; pyridoxal phosphate for tyrosine, tryptophan and arginine (printed arginate). **240 mg** infant to **800 mg** adult; 50 percent more in pregnancy and lactation."""),
        _sec("3. Types", """### Four *(TOM p932)*, Three *(DMR p703)*

| Type | Features |
| :--- | :--- |
| **Perinatal** *(TOM)* | At birth; dies in hours of respiratory failure |
| **Infantile** | TOM: 6 months. DMR: begins in utero. Severe **hypocalcemia**, rib defects, failure to thrive; mostly lethal |
| **Juvenile** | Infection, slow growth, **rachitic rosary**, bent limbs; lung, gut, kidney trouble. DMR: after 6 months |
| **Adult** | Mild; past rickets, lucent bone, fracture; **metatarsal** stress fracture may be first |

**Homozygous:** from the uterus, bowed limbs, unossified skull, death in the first year. **Heterozygous:** milder; late walking *(DMR)*."""),
        _sec("4. Clinical and Oral Features", """### Body *(TOM p932-933; DMR p704)*
Anorexia, irritability, vomiting, mild fever. Sutures close early: bulging, gyral marks (printed gray), brachycephalic (printed brachiocephalic) skull.

### Mouth *(TOM p933; DMR p704)*
* **Cementum almost absent**, no attached fibers: **early loss of deciduous teeth, incisors first**, often the first sign. Permanent teeth late.
* Roots short or resorbed at the apex; teeth hypoplastic; **large pulp and canals**; poor alveolar bone; gingivitis."""),
        _sec("5. Radiographic Features", """### Bones and Teeth *(TOM p933; DMR p704)*
* **Metaphysis** spotty, streaky, irregular; fine uncalcified strands run lengthwise; periosteal new bone.
* **Skull** poorly calcified; **beaten copper** (convolutional) markings from raised pressure.
* Jaws lucent; cortex and **lamina dura thin**; alveolar bone lost; enamel thin, pulp large."""),
        _sec("6. Diagnosis and Management", """### Tests *(TOM p933)*
Low bone, liver and kidney isozyme of **alkaline phosphatase**; high **phosphoethanolamine** in blood and urine. Biopsy: much unmineralized osteoid.

### Treatment *(TOM p933; DMR p704)*
Symptomatic; enzyme infusion fails. **Prosthesis**; **genetic counseling**. DMR: high vitamin D helps partly but calcifies tissue; high oral phosphate helps moderately.

### Pseudohypophosphatasia *(TOM p933; DMR p704)*
Same picture with **normal** alkaline phosphatase."""),
        _sec("7. Viva Pearls & Must-Draw", """* **No phosphatase, no cementum, no baby teeth** *(TOM p933)*."""),
    ], [
        _cmp("Hypophosphatasia versus Rickets (TOM p920, p933)", "Feature|Hypophosphatasia|Rickets", "Alkaline phosphatase|Low|High (extra)", "Cementum|Almost absent|Not described", "Deciduous teeth|Lost early|Erupt late", "Skull|Beaten copper|Craniotabes, bossing"),
        _cmp("Homozygous versus Heterozygous (TOM p932; DMR p704)", "State|Course", "Homozygous|Death in first year", "Heterozygous|Mild; fractures, late walking"),
    ], "Child with missing lower incisors, a shed incisor with full root and no cementum, and a beaten copper skull.", [
        "Which enzyme is low?|Alkaline phosphatase [TOM p932]", "What rises in urine?|Phosphoethanolamine [TOM p932]", "Inheritance?|Autosomal recessive [TOM p932]", "Four types?|Perinatal, infantile, juvenile and adult [TOM p932]", "First dental sign?|Premature loss of primary incisors [DMR p704]", "Why are teeth lost?|Cementum is almost absent [TOM p933]", "Skull appearance?|Beaten copper [TOM p933]", "Cause of that appearance?|Raised intracranial pressure [TOM p933]", "Pulp?|Large chamber and canals [TOM p933]", "First sign in adults?|Stress fracture of a metatarsal [TOM p932]", "What is pseudohypophosphatasia?|Same disease with normal alkaline phosphatase [TOM p933]", "Is enzyme infusion useful?|No [TOM p933]", "Adult need of phosphorus?|800 mg [TOM p932]"]),

    _topic("calcium_magnesium", "Calcium and Magnesium", _LONG, [
        "99 percent of calcium is in bone and teeth (DMR p702).",
        "360 mg infant, 800 mg adult, 1200 mg pregnancy (TOM p933).",
        "Calcium lack: tetany, hemorrhage, enamel hypoplasia (TOM p933; DMR p702).",
        "Magnesium lack: tetany with normal calcium (TOM p933-934).",
        "Tetany below 1.30 mEq per liter of magnesium (TOM p934)."
    ], "Tetany with normal calcium: measure magnesium (TOM p933-934).", [
        _lq([("L", "Discuss disorders of calcium metabolism and their effect on jaws and teeth."), ("S", "(a) Calcium deficiency; (b) Magnesium deficiency; (c) Classification of calcium metabolism disorders."), ("B", "(1) Daily need of calcium; (2) Magnesium and tetany.")]),
        _sec("2. Calcium", """### Facts *(TOM p933; DMR p702)*
* **Role:** bone, teeth, membrane permeability, heart rhythm, neuromuscular action, **clotting**.
* **99 percent** in bone and teeth, 1 percent in tissue and fluid.
* **Daily:** infant 360 mg, child and adult 800, adolescent, pregnant, lactating 1200.
* One third is absorbed; high protein diet helps. Leaves in feces and urine.

### Deficiency *(TOM p933; DMR p702-703)*
* **Internal hemorrhage**, paralysis, irritability, **tetany** with carpopedal spasm, laryngospasm, convulsion; pathologic calcification.
* **Teeth:** **enamel hypoplasia**, much interglobular dentin. **Alveolar bone** is very sensitive: hemorrhagic, fibro-osteoid; teeth loosen, **lamina dura lost**."""),
        _sec("3. Disorders of Calcium Metabolism", """### Table 29.4 *(DMR p703)*

| Group | Members |
| :--- | :--- |
| **1. Calcium homeostasis** | Low dietary calcium; vitamin D lack (rickets, osteomalacia) or excess; abnormal vitamin D metabolism in liver and tubular disease; hyper- and hypoparathyroidism; uremia |
| **2. Osteoporosis** | Steroid, pituitary, thyroid hormone; senile |
| **3. Bone destruction** | Carcinomatosis, myelomatosis |
| **4. Unknown cause** | Paget's disease |
| **5, 6** | Acidosis; hypercalcemia |"""),
        _sec("4. Magnesium", """### Facts *(TOM p933-934)*
* Every phosphorylating step; phosphatase and carboxylase.
* **Daily:** 50 mg infant to 400 mg teenage male; 150 mg more in pregnancy and lactation.
* **Lack:** long diarrhea and vomiting. Carpopedal spasm, positive **Chvostek sign**, athetosis, startle; serum magnesium low, **calcium normal**; **tetany below 1.30 mEq/L**; personality change, anorexia. **Mouth:** local degeneration with **enamel hypoplasia**.
* **Treatment:** **magnesium sulfate IM**; tetany goes promptly.
* **Excess:** antacids in renal failure: nervous depression, muscle paralysis. High intake gives rickets in growing animals."""),
        _sec("5. Viva Pearls & Must-Draw", """* **Two minerals, one spasm** *(TOM p933-934)*."""),
    ], [
        _cmp("Calcium versus Magnesium Tetany (TOM p933-934)", "Feature|Calcium|Magnesium", "Serum calcium|Low|Normal", "Treatment|Calcium|Magnesium sulfate IM"),
        _cmp("Calcium Need (TOM p933)", "Person|mg daily", "Infant|360", "Adult|800", "Pregnancy|1200"),
    ], "Skeleton holding 99 percent of calcium and a drop of blood holding 1 percent; hand in carpopedal spasm with a magnesium meter at 1.30.", [
        "Share of calcium in bone and teeth?|99 percent [DMR p702]", "Adult calcium need?|800 mg [TOM p933]", "Need in pregnancy?|1200 mg [TOM p933]", "How much is absorbed?|About one third [TOM p933]", "Role in blood?|Coagulation [TOM p933]", "Dental effect of calcium lack?|Enamel hypoplasia and interglobular dentin [DMR p702]", "Lamina dura in calcium lack?|Generalized loss [DMR p703]", "Cause of magnesium lack?|Frequent diarrhea and vomiting [TOM p933]", "Serum calcium in magnesium lack?|Normal [TOM p933]", "Magnesium level at which tetany appears?|Below 1.30 mEq per liter [TOM p934]", "Treatment?|Magnesium sulfate IM [TOM p934]", "Who is at risk of magnesium excess?|Patients with renal insufficiency on antacids [TOM p934]", "Oral sign of magnesium lack?|Enamel hypoplasia [TOM p934]"]),

    _topic("sodium_potassium", "Sodium and Potassium", _SHORT, [
        "Sodium: acid-base balance and osmotic pressure (TOM p934).",
        "Least salt need about 0.5 g (TOM p934).",
        "Potassium: intracellular, 2 to 4 g a day (TOM p934).",
        "Low potassium: weakness, absent reflexes, heart change (TOM p934).",
        "High potassium: tingling, arrhythmia, collapse (TOM p934)."
    ], "Diuretics, vomiting or high steroid dose with weakness: ask for potassium before a long procedure (TOM p934).", [
        _lq([("S", "(a) Potassium deficiency; (b) Hyperkalemia; (c) Sodium metabolism."), ("B", "(1) Causes of hyperkalemia; (2) Daily need of potassium.")]),
        _sec("2. Sodium", """### Facts *(TOM p934)*
* Acid-base equilibrium, osmotic pressure. Kidney excretes it; the **adrenal** controls tubular reabsorption. None in urine with low-salt diet and heavy sweating.
* **Lack:** long low-salt diet. Weakness, fatigue, apathy, anorexia, nausea, **muscle cramps**, vascular collapse."""),
        _sec("3. Potassium", """### Facts *(TOM p934)*
Mostly **intracellular**; most needed in rapid growth; 90 percent leaves in urine.

| State | Causes | Signs |
| :--- | :--- | :--- |
| **Low** | Diarrhea, vomiting, malnutrition, diuretics, exchange resins, cortisone excess, insulin treatment of acidosis | Muscle irritability, weakness, reflexes weak or absent, confusion, **paralysis**, heart conduction fault, gut change |
| **High** | Tissue breakdown, **adrenal insufficiency**, dehydration, excess dose | Confusion, numb tingling limbs, pallor, cold skin, weakness, **arrhythmia**, collapse |

No oral sign is given for either."""),
        _sec("4. Viva Pearls & Must-Draw", """* **Both ends of potassium stop the heart** (rule extra; signs *(TOM p934)*)."""),
    ], [
        _cmp("Low versus High Potassium (TOM p934)", "Feature|Low|High", "Drug cause|Diuretic, cortisone|Potassium given in excess", "Adrenal|Excess hormone|Insufficiency", "Nerve sign|Absent reflex|Tingling"),
        _cmp("Sodium versus Potassium (TOM p934)", "Ion|Place|Need", "Sodium|Outside the cell (extra)|0.5 g salt at least", "Potassium|Inside the cell|2 to 4 g"),
    ], "Cell with potassium inside and sodium outside; two ECG strips and two lists for low and high potassium.", [
        "Function of sodium?|Acid-base balance and osmotic pressure [TOM p934]", "Which gland controls sodium reabsorption?|Adrenal [TOM p934]", "Least salt need?|About 0.5 g [TOM p934]", "Muscle sign of sodium lack?|Cramps [TOM p934]", "Where is potassium found?|Mostly inside cells [TOM p934]", "Potassium need?|2 to 4 g daily [TOM p934]", "How much leaves in urine?|About 90 percent [TOM p934]", "Drugs that lower potassium?|Diuretics and cortisone [TOM p934]", "Reflexes in low potassium?|Reduced or absent [TOM p934]", "Endocrine cause of high potassium?|Adrenal insufficiency [TOM p934]", "Sensory sign of high potassium?|Numbness and tingling of the extremities [TOM p934]", "Heart in high potassium?|Rhythm disturbance [TOM p934]"]),

    _topic("malabsorption_syndrome", "Malabsorption Syndrome (Sprue, Celiac Disease)", _SHORT, [
        "Poor digestion or absorption of many nutrients (TOM p934).",
        "Diarrhea, constipation, flatulence; tingling (TOM p934).",
        "Brown skin pigment, dry scaly skin (TOM p934).",
        "Atrophic glossitis; fungiform papillae last longer (TOM p934).",
        "B12, folic acid, supervised diet (TOM p934)."
    ], "Burning bald tongue with loose stools: the fault is in the gut, not the plate (TOM p934).", [
        _lq([("S", "(a) Malabsorption syndrome; (b) Tongue in sprue."), ("B", "(1) Other names of malabsorption syndrome; (2) Bone change in malabsorption.")],
            [("Malabsorption syndrome", "It includes conditions causing poor digestion or absorption to a variable degree of a number of nutrients, fats, proteins, carbohydrates, vitamins, minerals and water.", "TOM p934")]),
        _sec("2. Clinical and Oral Features", """### Body *(TOM p934)*
**Sprue, idiopathic steatorrhea, celiac disease.** Digestive or absorptive fault. Poor calcium: **osteoporosis**, skeletal anomalies.
* Diarrhea, constipation, flatulence first; then irritability, numb tingling limbs, malaise, weakness.
* Irregular **brown pigment** of face, neck, limbs; dry scaly skin.

### Mouth *(TOM p934)*
* Severe **glossitis:** filiform papillae go, **fungiform stay a while** as small pink or red projections.
* Painful **burning** of tongue and mucosa.
* Red swelling; **palatal** lesions like multiple **aphthous ulcers**."""),
        _sec("3. Diagnosis and Management", """### Test and Treatment *(TOM p934)*
Low **blood calcium**. **Vitamin B12 and folic acid**; careful diet with vitamins and minerals."""),
        _sec("4. Viva Pearls & Must-Draw", """* **Food goes in, nothing gets in** *(TOM p934)*."""),
    ], [
        _cmp("Malabsorption versus Dietary Lack (TOM p934)", "Feature|Malabsorption|Diet", "Food|Enough|Poor", "Gut signs|Yes|Not first"),
        _cmp("Papillae in Sprue (TOM p934)", "Papilla|Fate", "Filiform|Lost", "Fungiform|Persist for a time"),
    ], "Flat gut villi letting nutrients pass by, and a bald tongue with a few red dots.", [
        "Other names?|Sprue, idiopathic steatorrhea and celiac disease [TOM p934]", "First symptoms?|Diarrhea, constipation and flatulence [TOM p934]", "Skin change?|Irregular brown pigmentation with dry scales [TOM p934]", "Nerve symptoms?|Irritability, numbness and tingling [TOM p934]", "Bone effect?|Osteoporosis [TOM p934]", "Papillae lost?|Filiform [TOM p934]", "Papillae that persist?|Fungiform [TOM p934]", "Tongue symptom?|Painful burning [TOM p934]", "Palatal lesions resemble?|Multiple aphthous ulcers [TOM p934]", "Blood finding?|Low calcium [TOM p934]", "Vitamins given?|B12 and folic acid [TOM p934]", "Which nutrients are affected?|Fat, protein, carbohydrate, vitamins, minerals and water [TOM p934]"]),
]
