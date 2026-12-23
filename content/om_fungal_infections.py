# -*- coding: utf-8 -*-
"""
TOM Reference Chapter 29 (Fungal Infections, with protozoal infections, PDF p755-763). Oral medicine only: DMR has no partner chapter.
Every fact carries its PDF page. Misprints and places where the chapter disagrees with itself are kept and marked.

Topics
 1. Fungal Infections: Introduction, Diagnosis and Antifungal Drugs
 2. Histoplasmosis
 3. African Histoplasmosis
 4. Blastomycosis
 5. Mucormycosis
 6. Cryptococcosis
 7. Coccidioidomycosis
 8. Paracoccidioidomycosis (South American Blastomycosis)
 9. Geotrichosis
10. Sporotrichosis
11. Rhinosporidiosis
12. Aspergillosis
13. Leishmaniasis
14. Trichinosis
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
_BOOK = "### Likely Questions (The Textbook's Own Questions, TOM p763, Marked TB; Others Predicted)"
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
        "id": "om_m29_" + tid, "title": title, "badge": badge, "category": _CAT,
        "reading_time": f"{max(5, round(words / 90))} min read",
        "key_points": points, "clinical_pearl": pearl, "sections": sections,
        "comparisons": comparisons, "must_draw": must_draw, "viva_questions": _vq(*viva),
    }


_LONG, _SHORT = "15-Mark Essay Model", "Short Essay Model"

CHAPTERS = [
    _topic("fungal_overview", "Fungal Infections: Introduction, Diagnosis and Antifungal Drugs", _LONG, [
        "Broad spectrum antibiotics, radiation, cytotoxic and immunosuppressive drugs have raised fungal disease (TOM p755).",
        "Three forms: yeasts, yeast-like and filamentous organisms (TOM p755).",
        "Eukaryotic, no chlorophyll, chemotropic, obligate or facultative aerobes (TOM p755).",
        "Tests: direct microscopy, KOH, KOH with calcofluor white, Gram stain, India ink (TOM p755).",
        "Slow chronic infection as a rule; life-threatening in HIV (TOM p755)."
    ], "A chronic ulcer or a black palate in a diabetic or immunosuppressed patient is fungal until the biopsy says otherwise (TOM p757-758).", [
        _lq([("L", "Enumerate the deep fungal infections and discuss their oral manifestations and drug treatment."),
             ("S", "(a) General characters of fungi; (b) Laboratory diagnosis of fungal infection; (c) Antifungal drugs."),
             ("B", "(1) Mycology; (2) Aflatoxin; (3) Three forms of pathogenic fungi; (4) Uses of amphotericin B.")],
            [("Mycology", "Study of fungi is called Mycology, and the name is derived from “Mykos” meaning ‘mushroom’.", "TOM p755")]),
        _sec("2. General Characters of Fungi", """### Facts *(TOM p755)*
* Placed in the **plant kingdom**; **non-photosynthetic**, as chlorophyll is absent.
* **Three forms:** yeasts, yeast-like and filamentous.
* **Eukaryotic.** Natural habitats: water, soil and decaying organic debris.
* **Obligate or facultative aerobes. Chemotropic:** nutrients come from chemicals in nature.
* **No exotoxin or endotoxin**, except **aflatoxin** of *Aspergillus*.
* They cause **slowly progressive chronic infections**, not the acute disease of bacteria and viruses. In immunocompromised patients (HIV) they may be acute and life-threatening."""),
        _sec("3. Why They Are Increasing", """### Causes *(TOM p755)*
Broad spectrum antibiotics, radiation, cytotoxic and immunosuppressive drugs. Many cases are missed because diagnostic facilities are lacking."""),
        _sec("4. Diagnosis", """### Laboratory Methods *(TOM p755)*
1. Direct microscopy
2. **Potassium hydroxide (KOH)** preparation
3. KOH with **calcofluor white**
4. **Gram** staining
5. **India ink** preparation

**Sabouraud's glucose agar** is the culture medium named for Cryptococcus *(TOM p759)* and Sporotrichum *(TOM p761)*."""),
        _sec("5. Infections in This Chapter", """### List *(TOM p755)*
There is **no satisfactory classification** of fungal disease.

| Fungal | Protozoal and parasitic |
| :--- | :--- |
| Histoplasmosis, African histoplasmosis, blastomycosis, mucormycosis, cryptococcosis, coccidioidomycosis, paracoccidioidomycosis, geotrichosis, sporotrichosis, rhinosporidiosis, aspergillosis | Leishmaniasis, trichinosis |

**Candidiasis** is not described in this chapter; it is named only in the drug table and as the commonest opportunistic infection *(TOM p761-762)*."""),
        _sec("6. Antifungal Drugs", """### Table 29.1 *(TOM p762)*

| Drug | Used in |
| :--- | :--- |
| **Amphotericin B** | Aspergillosis, cryptococcosis, systemic candidiasis |
| **Nystatin** | Oral and cutaneous candidiasis |
| **Clotrimazole** | Oral and cutaneous candidiasis |
| **Miconazole** | Histoplasmosis, blastomycosis, cutaneous candidiasis |
| **Ketoconazole** | Histoplasmosis, blastomycosis, oropharyngeal, chronic mucocutaneous and cutaneous candidiasis |
| **Fluconazole** | Cryptococcosis, mucosal candidiasis |
| **Itraconazole** | Blastomycosis, histoplasmosis, aspergillosis, candidiasis |

**The text adds** amphotericin B for severe histoplasmosis, African histoplasmosis, blastomycosis, mucormycosis, coccidioidomycosis, severe paracoccidioidomycosis, geotrichosis and visceral leishmaniasis *(TOM p756-762)*."""),
        _sec("7. Viva Pearls & Must-Draw", """* **Amphotericin B is the common answer for severe deep fungal disease** *(TOM p756-762)*.
* **Two exceptions: sporotrichosis takes potassium iodide, rhinosporidiosis takes the knife** *(TOM p761)*."""),
    ], [
        _cmp("Three Fungi by Shape (TOM p756-761)", "Fungus|What the laboratory sees", "Histoplasma|Tiny yeasts inside macrophages", "Zygomycetes|Non-septate hyphae branching at obtuse angles", "Cryptococcus|Budding yeast with a thick gelatinous capsule", "Sporotrichum|Small ovoid budding cells, septate hyphae", "Rhinosporidium|Sporangia full of endospores"),
        _cmp("Fungal versus Bacterial Infection (TOM p755)", "Feature|Fungal|Bacterial", "Course|Slow, chronic|Often acute", "Toxins|None, except aflatoxin|Exotoxins and endotoxins", "Patient|Often immunocompromised|Any"),
    ], "Five round microscope fields: yeasts in a macrophage, wide hyphae with obtuse branches, a capsulated yeast, budding ovoid cells and a sporangium with endospores.", [
        "What is mycology?|The study of fungi [TOM p755]",
        "What does mykos mean?|Mushroom [TOM p755]",
        "Three forms of pathogenic fungi?|Yeasts, yeast-like and filamentous organisms [TOM p755]",
        "Why are fungi non-photosynthetic?|They have no chlorophyll [TOM p755]",
        "Are fungi eukaryotic?|Yes, all of them [TOM p755]",
        "What does chemotropic mean?|They obtain nutrients from chemicals in nature [TOM p755]",
        "Which fungal exotoxin is named?|Aflatoxin of Aspergillus [TOM p755]",
        "Name four laboratory methods.|Direct microscopy, KOH, Gram stain and India ink [TOM p755]",
        "What may be added to KOH?|Calcofluor white [TOM p755]",
        "Why is fungal disease increasing?|Antibiotics, radiation, cytotoxic and immunosuppressive drugs [TOM p755]",
        "Which drugs in Table 29.1 are only for candidiasis?|Nystatin and clotrimazole [TOM p762]",
        "Uses of fluconazole in the table?|Cryptococcosis and mucosal candidiasis [TOM p762]",
        "Uses of amphotericin B in the table?|Aspergillosis, cryptococcosis and systemic candidiasis [TOM p762]",
        "Which culture medium is used for fungi?|Sabouraud's glucose agar [TOM p759, p761]"]),

    _topic("histoplasmosis", "Histoplasmosis", _LONG, [
        "Darling's disease; Histoplasma capsulatum, a dimorphic fungus (TOM p755).",
        "Dust with bird droppings is inhaled (TOM p755).",
        "Three types: acute primary, progressive disseminated, chronic cavitary (TOM p755).",
        "Mouth: nodular, ulcerative or vegetative lesion with gray membrane, indurated (TOM p756).",
        "Ketoconazole 6 months, itraconazole, amphotericin B if severe (TOM p756)."
    ], "An indurated ulcer with a large liver and spleen is not always cancer. Look for yeasts inside macrophages (TOM p756).", [
        _lq([("L", "Describe the types, clinical features, oral manifestations, diagnosis and management of histoplasmosis."),
             ("S", "(a) Histoplasmosis (TB); (b) Oral lesions of histoplasmosis; (c) Histoplasmin skin test."),
             ("B", "(1) Darling's disease; (2) Dimorphic fungus; (3) Source of infection.")], (), _BOOK),
        _sec("2. Etiology", """### Organism *(TOM p755)*
* Also **Darling's disease**. ***Histoplasma capsulatum*,** a **dimorphic** fungus that grows as a **yeast** in infected tissue.
* Inhalation of dust contaminated with **droppings**, particularly of infected **birds**."""),
        _sec("3. Types and Clinical Features", """### Three Types *(TOM p755)*

| Type | Features |
| :--- | :--- |
| **Acute primary** | Mild, self-limited lung disease; heals with **fibrosis and calcification**. Chronic low-grade fever, malaise, headache, productive cough, pleuritic pain. Patchy infiltrate on the chest film |
| **Progressive disseminated** | Children and elders. **Hepatosplenomegaly, lymphadenopathy;** marrow: anemia, leukopenia. Kidney; gastrointestinal and **oropharyngeal ulcers** |
| **Chronic cavitary** | Mimics cavitary tuberculosis. **Bilateral, upper lung fields.** Cough, dyspnea, weight loss |"""),
        _sec("4. Oral Manifestations", """### Mouth *(TOM p756)*
* Common in the **progressive disseminated** form.
* **Sites:** buccal mucosa, gingiva, tongue, palate, lip.
* **Symptoms:** sore throat, painful chewing, hoarseness, dysphagia.
* **Look:** nodular, ulcerative or vegetative. Untreated: firm papules or nodules that ulcerate and slowly enlarge. **Resembles malignancy.**
* **Surface:** nonspecific **gray membrane; indurated**."""),
        _sec("5. Diagnosis and Differential Diagnosis", """### Diagnosis *(TOM p756)*
* **Clinical:** hepatomegaly, splenomegaly and an oral ulcer.
* **Laboratory:** many tiny intracellular bodies, a little over **1 micron**. Biopsy: small oval **yeasts in macrophages** and reticuloendothelial cells, chronic granuloma, epithelial cells, **giant cells with caseation necrosis**.
* **Histoplasmin skin test:** delayed hypersensitivity, like the tuberculin test. Positive means **past or present** infection; it cannot tell them apart.

### Differential Diagnosis *(TOM p756)*

| Disease | Test |
| :--- | :--- |
| **Tuberculosis** | Sputum, tuberculin test |
| **Blastomycosis** | Biopsy and culture |
| **Mucormycosis** | Biopsy |
| **Cryptococcosis** | Culture on Sabouraud's glucose agar |"""),
        _sec("6. Management", """### Treatment *(TOM p756)*
* **Supportive:** analgesic, antipyretic.
* **Ketoconazole** for **6 months** in patients who are not immunosuppressed.
* **Itraconazole:** more effective and less toxic than ketoconazole.
* **Intravenous amphotericin B** in chronic and severe forms."""),
        _sec("7. Viva Pearls & Must-Draw", """* **Yeast inside the macrophage is the key** *(TOM p756)*.
* **Darling: histoplasmosis. Gilchrist: blastomycosis. Lutz: paracoccidioidomycosis** *(TOM p755-756, p759)*."""),
    ], [
        _cmp("Histoplasmosis versus African Histoplasmosis (TOM p755-756)", "Feature|Histoplasmosis|African", "Organism|H. capsulatum|H. duboisii, larger", "Main site|Lung|Skin, lymph nodes, bone", "Mouth|Ulcers with gray membrane|Bone resorption, loose teeth", "Drug|Ketoconazole, itraconazole|Amphotericin B"),
        _cmp("Histoplasmosis versus Tuberculosis (TOM p755-756)", "Feature|Histoplasmosis|Tuberculosis", "Source|Bird droppings|Infected droplets", "Skin test|Histoplasmin|Tuberculin", "Cavities|Bilateral, upper lung|Similar picture"),
    ], "A macrophage packed with tiny oval yeasts, and a chart from bird droppings to lung to the three types.", [
        "Another name for histoplasmosis?|Darling's disease [TOM p755]",
        "Causative fungus?|Histoplasma capsulatum [TOM p755]",
        "What is a dimorphic fungus here?|One that grows in the yeast form in infected tissue [TOM p755]",
        "How is it acquired?|By inhaling dust contaminated with bird droppings [TOM p755]",
        "Three types?|Acute primary, progressive disseminated and chronic cavitary [TOM p755]",
        "How does the acute form heal?|With fibrosis and calcification [TOM p755]",
        "Which form has oral lesions?|The progressive disseminated form [TOM p756]",
        "Blood changes in the disseminated form?|Anemia and leukopenia from marrow involvement [TOM p755]",
        "Which disease does the cavitary form mimic?|Chronic cavitary tuberculosis [TOM p755]",
        "Appearance of oral lesions?|Nodular, ulcerative or vegetative, with a gray membrane [TOM p756]",
        "What do they resemble?|Malignancy [TOM p756]",
        "Where are the yeasts found?|Inside macrophages and reticuloendothelial cells [TOM p756]",
        "What does a positive histoplasmin test show?|Past or present infection, without separating them [TOM p756]",
        "Course of ketoconazole?|6 months [TOM p756]",
        "Drug for severe disease?|Intravenous amphotericin B [TOM p756]"]),

    _topic("african_histoplasmosis", "African Histoplasmosis", _SHORT, [
        "Histoplasma duboisii, larger than H. capsulatum (TOM p756).",
        "Localized: skin, lymph nodes, bone with cyst-like lesions (TOM p756).",
        "Disseminated: many skin lesions, liver and spleen; fatal (TOM p756).",
        "Jaws: bone resorption and loose teeth (TOM p756).",
        "Amphotericin B, with surgery if needed (TOM p756)."
    ], "Many skin lesions together with loose teeth is the clue the book gives (TOM p756).", [
        _lq([("L", "Not usually set as a long essay."),
             ("S", "(a) African histoplasmosis."),
             ("B", "(1) Histoplasma duboisii; (2) Jaw involvement in African histoplasmosis.")]),
        _sec("2. Etiology", """### Organism *(TOM p756)*
***Histoplasma duboisii*,** larger than *H. capsulatum*. Named for its distinct clinical form and geographical distribution."""),
        _sec("3. Clinical Features", """### Two Forms *(TOM p756)*

| Localized | Disseminated |
| :--- | :--- |
| Skin, lymph nodes or localized bone; **cyst-like** bone lesions | Many skin lesions; viscera, especially **liver and spleen**; progressive and **fatal** |"""),
        _sec("4. Oral Manifestations", """### Jaws *(TOM p756)*
Mucosa and jaw bones. **Bone resorption of mandible and maxilla loosens the teeth.**"""),
        _sec("5. Diagnosis and Management", """### Diagnosis *(TOM p756)*
Multiple skin lesions with loose teeth.

### Management *(TOM p756)*
**Amphotericin B** is the drug of choice. The lesion may need surgery."""),
        _sec("6. Viva Pearls & Must-Draw", """* **H. capsulatum loves the lung; H. duboisii loves skin and bone** *(TOM p755-756)*."""),
    ], [
        _cmp("Localized versus Disseminated Form (TOM p756)", "Feature|Localized|Disseminated", "Skin|Confined|Multiple lesions", "Viscera|Spared|Liver, spleen", "Outcome|Not stated|Fatal"),
    ], "A mandible with cyst-like dark areas and tilted loose teeth, next to a large and a small yeast.", [
        "Cause of African histoplasmosis?|Histoplasma duboisii [TOM p756]",
        "How does it differ in size?|It is larger than Histoplasma capsulatum [TOM p756]",
        "Why is it called African?|Distinct clinical form and geographical distribution [TOM p756]",
        "Two forms?|Localized and disseminated [TOM p756]",
        "Sites of the localized form?|Skin, lymph nodes and localized bone [TOM p756]",
        "Appearance in bone?|Cyst-like lesions [TOM p756]",
        "Viscera in the disseminated form?|Liver and spleen especially [TOM p756]",
        "Course of the disseminated form?|Progressive and fatal [TOM p756]",
        "Oral tissues involved?|Mucosa and jaw bones [TOM p756]",
        "Dental sign?|Loosening of teeth from bone resorption [TOM p756]",
        "Drug of choice?|Amphotericin B [TOM p756]",
        "What else may be needed?|Surgical intervention [TOM p756]"]),

    _topic("blastomycosis", "Blastomycosis", _LONG, [
        "Gilchrist disease; Blastomyces dermatitidis, a soil organism of farm workers (TOM p756).",
        "Primary pulmonary, cutaneous and disseminated types (TOM p757).",
        "Skin: verrucous, crusted, serpiginous border, healing center, pus under the crust (TOM p757).",
        "Mouth: painless verrucous ulcer with indurated border, mistaken for carcinoma (TOM p757).",
        "Itraconazole; amphotericin B for 8 to 10 weeks in chronic cases (TOM p757)."
    ], "Pseudoepitheliomatous hyperplasia can fool the pathologist and the ulcer can fool the dentist. Ask for culture before calling it carcinoma (TOM p757).", [
        _lq([("L", "Describe the clinical features, oral manifestations, radiographic features and management of blastomycosis."),
             ("S", "(a) Blastomycosis; (b) Blastomycosis versus squamous cell carcinoma."),
             ("B", "(1) Gilchrist disease; (2) Pseudoepitheliomatous hyperplasia; (3) Skin lesion of blastomycosis.")],
            [("Pseudoepitheliomatous hyperplasia", "It may often induce a benign reaction of overlying epithelium in mucosal or skin lesions called “pseudoepitheliomatous hyperplasia.”", "TOM p757")]),
        _sec("2. Etiology", """### Organism *(TOM p756)*
* ***Blastomyces dermatitidis***; also **Gilchrist disease**.
* A normal inhabitant of **soil**, so common in **agricultural work**.
* Mostly by **inhalation**.
* Oral lesion: **primary** (local inoculation) or **secondary** (spread from elsewhere)."""),
        _sec("3. Types and Clinical Features", """### Primary Pulmonary *(TOM p757)*
Middle age, men more than women. Chronic: malaise, high-grade fever, mild cough. Untreated: breathlessness, weight loss, blood-tinged sputum; sometimes adult respiratory distress syndrome.

### Cutaneous *(TOM p757)*
* By metastatic spread through the **lymphatics** to skin, mucosa and bone.
* **Subcutaneous nodule**, then a well circumscribed indurated ulcer.
* Elevated, **verrucous, crusted**; single or many; **hands and face**.
* **Slanted serpiginous border**, healing in the center. **Pus exudes when the crust is lifted.**

### Disseminated or Systemic *(TOM p757)*
From the lung. **Bones** in many cases; liver, kidney, spleen, gut; **cerebral abscesses**."""),
        _sec("4. Oral Manifestations", """### Mouth *(TOM p757)*
* Oropharyngeal pain; enlarged **cervical nodes**.
* Non-specific, **painless verrucous ulcer with indurated borders**. **Often mistaken for squamous cell carcinoma.**
* Some are hard nodules or sessile, granulomatous-appearing plaques.
* **Pseudoepitheliomatous hyperplasia** of the epithelium above."""),
        _sec("5. Radiographic Features and Diagnosis", """### Radiograph *(TOM p757)*
* **Periostitis and subperiosteal new bone**; osteoblastic reaction in later stages.
* Chest film: lung involvement in most.

### Diagnosis *(TOM p757)*
Chronic painless oral ulcer in a farm worker, or with lung symptoms. **Biopsy and culture.**

### Differential Diagnosis *(TOM p757)*

| Disease | Clue |
| :--- | :--- |
| **Squamous cell carcinoma** | Weeks or months, induration, older patients |
| **Tuberculosis** | Undermined flabby borders, usually painless; sputum, Mantoux |
| **Histoplasmosis** | Culture, biopsy |
| **Mucormycosis** | Biopsy |
| **Cryptococcosis** | Culture |"""),
        _sec("6. Management", """### Treatment *(TOM p757)*
* **Itraconazole** for chronic blastomycosis.
* **Amphotericin B** in chronic cases, intravenously for **8 to 10 weeks**.
* **Acute** blastomycosis needs no treatment."""),
        _sec("7. Viva Pearls & Must-Draw", """* **Farmer, lung, wart-like ulcer** *(TOM p756-757)*."""),
    ], [
        _cmp("Blastomycosis versus Squamous Cell Carcinoma (TOM p757)", "Feature|Blastomycosis|Carcinoma", "Patient|Middle-aged farm worker|Older patient", "Chest|Usually involved|Not a feature here", "Epithelium|Benign hyperplasia|Malignant", "Proof|Culture and biopsy|Biopsy"),
        _cmp("North versus South American Blastomycosis (TOM p756-757, p759-760)", "Feature|North American|South American", "Organism|Blastomyces dermatitidis|Paracoccidioides brasiliensis, larger", "Oral ulcer|Verrucous, indurated|Mulberry-like", "Other name|Gilchrist disease|Lutz disease"),
    ], "A skin plaque with a raised winding border, healed center and pus under a lifted crust, and a warty indurated lip ulcer.", [
        "Cause of blastomycosis?|Blastomyces dermatitidis [TOM p756]",
        "Another name?|Gilchrist disease [TOM p756]",
        "Why are farm workers affected?|The organism normally lives in soil [TOM p756]",
        "Usual route of infection?|Inhalation [TOM p756]",
        "Three types?|Primary pulmonary, cutaneous and disseminated [TOM p757]",
        "Who gets the pulmonary form?|Middle-aged people, men more than women [TOM p757]",
        "Border of the skin lesion?|Slanted and serpiginous, with healing in the center [TOM p757]",
        "What happens when the crust is lifted?|Pus exudes [TOM p757]",
        "Brain lesion in the disseminated type?|Cerebral abscess [TOM p757]",
        "Describe the oral ulcer.|Painless and verrucous with indurated borders [TOM p757]",
        "What is it mistaken for?|Squamous cell carcinoma [TOM p757]",
        "What is pseudoepitheliomatous hyperplasia?|A benign reaction of the overlying epithelium [TOM p757]",
        "Radiographic sign?|Periostitis with subperiosteal new bone [TOM p757]",
        "Drug for chronic disease?|Itraconazole [TOM p757]",
        "Course of intravenous amphotericin B?|8 to 10 weeks [TOM p757]"]),

    _topic("mucormycosis", "Mucormycosis", _LONG, [
        "Phycomycosis or zygomycosis; saprobic Zygomycetes (TOM p757).",
        "Diabetes, tuberculosis, renal failure, leukemia, cirrhosis, severe burns (TOM p757).",
        "Rhinomaxillary form: nose and sinus, then orbit, palate, cavernous sinus, brain (TOM p757).",
        "Invades arteries: black necrotic palatal ulcer with bare bone (TOM p758).",
        "Non-septate hyphae at obtuse angles; debridement, amphotericin B, control diabetes (TOM p758)."
    ], "Black palate with a swollen cheek in a diabetic is an emergency. Send for CT and biopsy the same day: the fungus travels in arteries to the brain (TOM p757-758; urgency is an extra).", [
        _lq([("L", "Describe the etiology, clinical features, oral manifestations, radiographic features and management of mucormycosis."),
             ("S", "(a) Mucormycosis (TB); (b) Rhinomaxillary mucormycosis; (c) Black necrotic ulcer of the palate."),
             ("B", "(1) Predisposing factors; (2) Hyphae of mucormycosis; (3) Cause of ischemia.")], (), _BOOK),
        _sec("2. Etiology", """### Organism *(TOM p757)*
* Also **phycomycosis** or **zygomycosis**; saprobic organisms of class **Zygomycetes**.
* **Low resistance:** **diabetes**, tuberculosis, renal failure, leukemia, cirrhosis, severe burns.
* Begins with inhalation."""),
        _sec("3. Types", """### Classification *(TOM p757)*
1. **Superficial:** external ear, fingernails, skin.
2. **Visceral:** pulmonary; gastrointestinal; **rhinocerebral or rhinomaxillary**, the one of dental importance."""),
        _sec("4. Clinical Features", """### Spread *(TOM p757-758)*
* Starts in the **lateral wall of the nose and maxillary sinus**. **Arterial invasion** carries it to orbit, palate, maxillary alveolus, then **cavernous sinus and brain**; may kill.
* **Artery:** fibrosis and **ischemia** of the area supplied.
* **Symptoms:** ptosis, **proptosis**, nasal obstruction, fever, swelling of the cheek, **paresthesia of the face**.
* **Nose:** **reddish black** turbinate and septum; discharge from necrosis.
* **Brain:** trigeminal and facial neuropathy, lethargy, neurologic deficit, death."""),
        _sec("5. Oral Manifestations", """### Mouth *(TOM p758)*
* **Commonest site: maxillary sinus.** Also palate, lip, alveolar bone, gingiva.
* **Palate:** large deep ulcer from necrosis of palatal vessels, **black and necrotic**, with **denuded bone**.
* **Massive destruction** if treatment is late."""),
        _sec("6. Radiographic Features and Diagnosis", """### Imaging *(TOM p758)*
* **Mucoperiosteal thickening** of the sinus; later nodular soft tissue that **mimics a tumor**.
* **CT:** best for bone destruction and spread to orbit and brain.

### Diagnosis *(TOM p758)*
Nose, palate and neurological signs together. Microscopy: **non-septate hyphae branching at obtuse angles**.

### Differential Diagnosis *(TOM p758)*

| Disease | Clue |
| :--- | :--- |
| **Squamous cell carcinoma** | Indurated, longer history, firm borders, older patient |
| **Necrotizing sialometaplasia** | Rare; hard and soft palate only; usually painless |
| **Aphthous ulcer** | Short, painful, heals in 1 to 3 weeks |"""),
        _sec("7. Management", """### Treatment *(TOM p758)*
1. **Radical surgical debridement.**
2. **High dose systemic amphotericin B.**
3. **Control the underlying disease,** such as diabetes.
4. **Obturator** for the palatal defect.
5. Symptomatic: secondary infection, pain."""),
        _sec("8. Viva Pearls & Must-Draw", """* **Cut, amphotericin, control sugar, close the hole** *(TOM p758)*.
* **Obtuse and non-septate** *(TOM p758)*. Aspergillus is septate with acute branching (extra, not in this chapter)."""),
    ], [
        _cmp("Mucormycosis versus Aspergillosis (TOM p757-758, p761)", "Feature|Mucormycosis|Aspergillosis", "Host|Diabetes, renal failure, leukemia, burns|Immunocompromised, diabetes", "Sinus|Mucoperiosteal thickening, bone destruction|Aspergilloma, antrolith", "Palate|Deep black necrotic ulcer|Painful ulcer with a black ring", "Drug|High dose amphotericin B|Amphotericin B"),
        _cmp("Black Palate: Mucormycosis versus Gumma (TOM p717, p758)", "Feature|Mucormycosis|Gumma", "Color|Black, necrotic|Dull red granulomatous base", "Course|Fast|Slow", "Cause|Vessel invasion by fungus|Tertiary syphilis"),
    ], "A coronal head section with arrows from the lateral nasal wall to sinus, orbit, palate and brain, and a palate with a black ulcer showing bone.", [
        "Other names for mucormycosis?|Phycomycosis and zygomycosis [TOM p757]",
        "Class of the organism?|Zygomycetes [TOM p757]",
        "Name four predisposing diseases.|Diabetes, renal failure, leukemia and tuberculosis [TOM p757]",
        "Which form matters to the dentist?|Rhinocerebral or rhinomaxillary [TOM p757]",
        "Where does it start?|Lateral wall of the nose and maxillary sinus [TOM p757]",
        "How does it spread?|By arterial invasion [TOM p757]",
        "Why does tissue die?|Arterial fibrosis and ischemia [TOM p758]",
        "Eye signs?|Ptosis and proptosis [TOM p758]",
        "Which cranial nerves suffer most?|Trigeminal and facial [TOM p758]",
        "Color of the nasal turbinate?|Reddish black [TOM p758]",
        "Palatal lesion?|Large deep black necrotic ulcer with bare bone [TOM p758]",
        "Early sinus sign on the film?|Mucoperiosteal thickening [TOM p758]",
        "Best imaging?|CT [TOM p758]",
        "Hyphae?|Non-septate, branching at obtuse angles [TOM p758]",
        "Main treatment?|Radical debridement with high dose amphotericin B [TOM p758]",
        "How is the palatal defect managed?|Prosthetic obturator [TOM p758]"]),

    _topic("cryptococcosis", "Cryptococcosis", _SHORT, [
        "Torulosis; Cryptococcus neoformans and C. bacillispora (TOM p758).",
        "Gram positive budding yeast, thick gelatinous capsule, 5 to 20 microns (TOM p758).",
        "Lung, skin and meninges; commonest in HIV (TOM p758).",
        "Coin lesion on the chest film (TOM p759).",
        "Ketoconazole 6 to 12 weeks; amphotericin B up to 10 weeks (TOM p759)."
    ], "Headache with raised intracranial pressure and brown skin papules in an HIV patient with a mouth ulcer: think of Cryptococcus (TOM p758-759).", [
        _lq([("L", "Not usually set as a long essay."),
             ("S", "(a) Cryptococcosis and its oral manifestations."),
             ("B", "(1) Torulosis; (2) Coin lesion; (3) Capsule of Cryptococcus.")]),
        _sec("2. Etiology", """### Organism *(TOM p758)*
* Also **torulosis**. ***Cryptococcus neoformans*** and ***C. bacillispora*.**
* **Gram positive, budding, yeast-like**, with an extremely thick **gelatinous capsule**; **5 to 20 microns**.
* Inhaled. More in immunosuppression, mostly **HIV positive** patients."""),
        _sec("3. Clinical Features", """### General *(TOM p758-759)*
* Slightly more in **middle-aged males**.
* **Lung:** silent, or cough with mucoid sputum; pleuritic pain, hemoptysis.
* **Skin:** multiple **brown papules** that ulcerate.
* **Brain:** **meningoencephalic** lesions with raised intracranial pressure.
* **Chest film:** infiltrates, sometimes a **coin lesion**."""),
        _sec("4. Oral Manifestations", """### Mouth *(TOM p759)*
* Hard and soft palate, gingiva, **extraction socket**, tongue, tonsillar pillar.
* Simple non-specific ulcers, single or multiple; nodular and granulomatous, may ulcerate."""),
        _sec("5. Diagnosis", """### Tests *(TOM p758-759)*
Brown skin lesions, neurological signs and an oral ulcer. Gram positive capsulated yeast. Culture on **Sabouraud's glucose agar**."""),
        _sec("6. Management", """### Treatment *(TOM p759)*
* **Mild to moderate:** ketoconazole, **6 to 12 weeks**.
* **Severe:** intravenous amphotericin B, up to **10 weeks**.
* **Combinations:** amphotericin B with **flucytosine**; fluconazole with itraconazole."""),
        _sec("7. Viva Pearls & Must-Draw", """* **Capsule, coin, cranium** *(TOM p758-759)*."""),
    ], [
        _cmp("Cryptococcus versus Histoplasma (TOM p755-756, p758)", "Feature|Cryptococcus|Histoplasma", "Size|5 to 20 microns|A little over 1 micron", "Place|Thick capsule, in tissue|Inside macrophages", "Organ hit|Meninges|Liver, spleen, marrow"),
    ], "A budding yeast with a dark round body and a wide clear capsule, and a chest outline with a coin lesion.", [
        "Another name for cryptococcosis?|Torulosis [TOM p758]",
        "Two causative species?|Cryptococcus neoformans and Cryptococcus bacillispora [TOM p758]",
        "Special structure of the organism?|Extremely thick gelatinous capsule [TOM p758]",
        "Size of the organism?|5 to 20 microns [TOM p758]",
        "Commonest host?|HIV positive patients [TOM p758]",
        "Usual organ infected?|The lung [TOM p758]",
        "Skin lesion?|Multiple brown papules that ulcerate [TOM p758]",
        "Neurological effect?|Meningoencephalic lesions with raised intracranial pressure [TOM p758]",
        "Chest film sign?|Coin lesion [TOM p759]",
        "Dental site of note?|Extraction socket [TOM p759]",
        "Culture medium?|Sabouraud's glucose agar [TOM p759]",
        "Drug in mild disease?|Ketoconazole for 6 to 12 weeks [TOM p759]",
        "Partner of amphotericin B?|Flucytosine [TOM p759]"]),

    _topic("coccidioidomycosis", "Coccidioidomycosis", _SHORT, [
        "Valley fever, desert fever, coccidioidal granuloma (TOM p759).",
        "Coccidioides immitis in dust; summer, after dust storms (TOM p759).",
        "Symptoms 14 days after inhalation; runs 10 to 14 days (TOM p759).",
        "Skin: erythema nodosum or erythema multiforme (TOM p759).",
        "Mouth: proliferative granulomatous ulcers that heal with a scar; lytic jaw lesions (TOM p759)."
    ], "Fever, cough and joint pain two weeks after a dust storm is the history to ask for (TOM p759).", [
        _lq([("L", "Not usually set as a long essay."),
             ("S", "(a) Coccidioidomycosis."),
             ("B", "(1) Valley fever; (2) Skin signs of coccidioidomycosis; (3) Cause of death.")]),
        _sec("2. Etiology", """### Organism *(TOM p759)*
* ***Coccidioides immitis*,** in dust carrying its **spores**; inhaled by man and animals.
* **Summer**, after dust storms. Symptoms about **14 days** after inhalation. Self-limiting in **10 to 14 days**."""),
        _sec("3. Types and Clinical Features", """### Types *(TOM p759)*
Primary non-disseminated; progressive disseminated. All ages, mostly males.

| Form | Features |
| :--- | :--- |
| **Primary pulmonary** | Cough, pleural pain, headache, anorexia, low-grade fever, joint pain |
| **Primary cutaneous** | Like **erythema nodosum** or **erythema multiforme**; granulomatous, verrucous or necrotic ulcers with thick pus; regional nodes |
| **Progressive disseminated** | Rapid; lungs to viscera, bones, joints, skin, nervous system. **Meningitis is the commonest cause of death** |"""),
        _sec("4. Oral Manifestations", """### Mouth and Jaw *(TOM p759)*
* Head and neck lesions occur "with some frequency".
* Proliferative, granulomatous, ulcerated; **non-specific**.
* Heal by **hyalinization and scar**.
* **Lytic lesions** of the jaw may develop."""),
        _sec("5. Diagnosis and Management", """### Diagnosis *(TOM p759)*
Respiratory symptoms with an oral ulcer. Biopsy: mononuclear cells, lymphocytes, plasma cells and foci of **coagulation necrosis**.

### Management *(TOM p759)*
* **Amphotericin B:** immunosuppressed, disseminated or severe lung disease; long course.
* **Fluconazole:** high dose, long.
* **Ketoconazole:** alternative."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Dust, two weeks, desert fever** *(TOM p759)*."""),
    ], [
        _cmp("Coccidioidomycosis versus Histoplasmosis (TOM p755-756, p759)", "Feature|Coccidioidomycosis|Histoplasmosis", "Source|Desert dust with spores|Dust with bird droppings", "Skin|Erythema nodosum or multiforme|Not described", "Death from|Meningitis|Not stated", "Necrosis|Coagulation|Caseation"),
    ], "A time line from dust storm to symptoms at 14 days and recovery in 10 to 14 days, with a second track to meningitis.", [
        "Other names for coccidioidomycosis?|Valley fever, desert fever and coccidioidal granuloma [TOM p759]",
        "Causative organism?|Coccidioides immitis [TOM p759]",
        "How is it acquired?|Inhaling dust with spores [TOM p759]",
        "When do symptoms start?|About 14 days after inhalation [TOM p759]",
        "Which season?|Summer, after dust storms [TOM p759]",
        "How long does it last?|10 to 14 days [TOM p759]",
        "Two types?|Primary non-disseminated and progressive disseminated [TOM p759]",
        "Skin reactions?|Erythema nodosum or erythema multiforme [TOM p759]",
        "Commonest cause of death?|Meningitis [TOM p759]",
        "How do oral lesions heal?|By hyalinization and scar formation [TOM p759]",
        "Jaw lesion?|Lytic lesion [TOM p759]",
        "Biopsy finding?|Mononuclear cells with foci of coagulation necrosis [TOM p759]",
        "Alternative to amphotericin B?|Ketoconazole [TOM p759]"]),

    _topic("paracoccidioidomycosis", "Paracoccidioidomycosis (South American Blastomycosis)", _SHORT, [
        "South American blastomycosis, Lutz disease; Paracoccidioides brasiliensis (TOM p759).",
        "Farmers, middle age, males (TOM p759).",
        "Lung signs; adrenal involvement with hypoadrenocorticism (TOM p759).",
        "Mulberry-like ulcers of alveolar mucosa, gingiva and palate (TOM p760).",
        "Sulfonamide if mild to moderate; intravenous amphotericin B if severe (TOM p760)."
    ], "The fungus may enter through the periodontal tissues, so the first sign may be a mulberry-like gingival ulcer (TOM p759-760).", [
        _lq([("L", "Not usually set as a long essay."),
             ("S", "(a) Paracoccidioidomycosis."),
             ("B", "(1) Lutz disease; (2) Mulberry-like ulceration; (3) Endocrine effect.")]),
        _sec("2. Etiology", """### Organism *(TOM p759)*
***Paracoccidioides brasiliensis*.** Also **South American blastomycosis** and **Lutz disease**. Commoner in **farmers**."""),
        _sec("3. Clinical Features", """### General *(TOM p759)*
* South America; middle age.
* "Exclusively found in males as compared to females" (as printed; the summary box says males more than females, *TOM p760*).
* Lung infection. **Adrenal** involvement in some: **hypoadrenocorticism**."""),
        _sec("4. Oral Manifestations", """### Mouth *(TOM p759-760)*
* **Sites:** alveolar mucosa, gingiva, palate; also lips.
* May enter through the **periodontal tissues**.
* **Papillary lesions**; extensive **mulberry-like ulceration**.
* Severe regional **lymphadenopathy**."""),
        _sec("5. Diagnosis and Management", """### Diagnosis *(TOM p760)*
Lung signs with mulberry-like ulcers. The organism is **larger than the North American form**.

### Management *(TOM p760)*
* **Mild to moderate:** sulfonamide.
* **Severe:** intravenous amphotericin B.
* **Not life-threatening:** itraconazole, ketoconazole in some."""),
        _sec("6. Viva Pearls & Must-Draw", """* **The deep mycosis treated with a sulfonamide** *(TOM p760)*."""),
    ], [
        _cmp("Mulberry in Two Diseases (TOM p718, p760)", "Feature|Mulberry-like ulcer|Mulberry molar", "Disease|Paracoccidioidomycosis|Congenital syphilis", "Tissue|Mucosa|First permanent molar"),
    ], "A gingiva and alveolar mucosa with a knobbed red mulberry-like ulcer, and arrows to node, lung and adrenal.", [
        "Other names for paracoccidioidomycosis?|South American blastomycosis and Lutz disease [TOM p759]",
        "Causative organism?|Paracoccidioides brasiliensis [TOM p759]",
        "Which occupation is at risk?|Farmers [TOM p759]",
        "Sex and age?|Males, middle age [TOM p759]",
        "Endocrine complication?|Hypoadrenocorticism from adrenal involvement [TOM p759]",
        "Possible oral portal of entry?|The periodontal tissues [TOM p759]",
        "Typical oral ulcer?|Mulberry-like [TOM p760]",
        "Oral sites?|Alveolar mucosa, gingiva and palate [TOM p759]",
        "Node change?|Severe regional lymphadenopathy [TOM p759]",
        "Size of the organism?|Larger than the North American form [TOM p760]",
        "Drug in mild to moderate cases?|Sulfonamide [TOM p760]",
        "Drug in severe cases?|Intravenous amphotericin B [TOM p760]"]),

    _topic("geotrichosis", "Geotrichosis", _SHORT, [
        "Geotrichum candidum in debilitated patients (TOM p760).",
        "Lung and oral mucosa (TOM p760).",
        "White velvety patches like thrush; tonsils too (TOM p760).",
        "Rectangular spores, 4 to 8 microns, often with rounded ends (TOM p760).",
        "Nystatin and amphotericin B (TOM p760)."
    ], "Thrush that does not show Candida on the smear may be Geotrichum: look for rectangular spores (TOM p760).", [
        _lq([("L", "Not usually set as a long essay."),
             ("S", "(a) Geotrichosis."),
             ("B", "(1) Shape of Geotrichum; (2) Geotrichosis versus candidiasis.")]),
        _sec("2. Etiology", """### Organism *(TOM p760)*
***Geotrichum candidum*,** in patients with **debilitating** disease."""),
        _sec("3. Clinical Features", """### Lung *(TOM p760)*
Pneumonitis or bronchitis; sputum often **tinted with blood**."""),
        _sec("4. Oral Manifestations", """### Mouth *(TOM p760)*
**White, velvety, patch-like** covering, isolated or diffuse, like **candidiasis**. **Tonsillar** lesions are common."""),
        _sec("5. Diagnosis and Management", """### Diagnosis *(TOM p760)*
Lung involvement with a thrush-like lesion. Small **rectangular** organism; spores **4 to 8 microns**, often with rounded ends. Tissue: non-specific acute inflammation.

### Management *(TOM p760)*
Topical and systemic **nystatin and amphotericin B**."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Rectangle, not oval** *(TOM p760)*."""),
    ], [
        _cmp("Geotrichosis versus Candidiasis (TOM p760, p762)", "Feature|Geotrichosis|Candidiasis", "Look|White velvety patch|White patch of thrush", "Spore|Rectangular|Oval yeast (extra)", "Drug|Nystatin, amphotericin B|Nystatin, clotrimazole and others"),
    ], "A tongue with a white velvety patch and a chain of rectangular spores with rounded ends.", [
        "Cause of geotrichosis?|Geotrichum candidum [TOM p760]",
        "Who gets it?|Patients with debilitating diseases [TOM p760]",
        "Common sites?|Lung and oral mucosa [TOM p760]",
        "Lung symptoms?|Pneumonitis or bronchitis with blood-tinted sputum [TOM p760]",
        "What does the oral lesion resemble?|Candidiasis or thrush [TOM p760]",
        "Texture of the patch?|White and velvety [TOM p760]",
        "Which other oral area is often involved?|The tonsils [TOM p760]",
        "Shape of the organism?|Rectangular, often with rounded ends [TOM p760]",
        "Size of the spores?|About 4 to 8 microns [TOM p760]",
        "Tissue reaction?|Non-specific acute inflammation [TOM p760]",
        "Treatment?|Nystatin and amphotericin B, topical and systemic [TOM p760]",
        "Distribution of the patches?|Isolated or diffuse [TOM p760]"]),

    _topic("sporotrichosis", "Sporotrichosis", _SHORT, [
        "Sporotrichum schenckii; thorns, animals, laboratory accident (TOM p760).",
        "Incubation a week to 3 weeks (TOM p760).",
        "Sporotrichotic chancre: firm red to purple nodule that ulcerates (TOM p760).",
        "Jaw: large loculated lesion of molar region and ramus, inferior expansion (TOM p760).",
        "Potassium iodide by mouth (TOM p761)."
    ], "A gardener with a nodule at the site of a thorn prick and nodes along the arm: sporotrichosis, and the drug is potassium iodide (TOM p760-761; gardener is an extra).", [
        _lq([("L", "Not usually set as a long essay."),
             ("S", "(a) Sporotrichosis; (b) Jaw lesion of sporotrichosis."),
             ("B", "(1) Sporotrichotic chancre; (2) Drug for sporotrichosis; (3) Causes of sporotrichosis.")]),
        _sec("2. Etiology", """### Causes *(TOM p760)*
* ***Sporotrichum schenckii*.** Predominantly a **skin** disease.
* Contact with **animals**, domestic and wild.
* **Thorns** of plants or bushes.
* Laboratory or clinical accident in hospital workers."""),
        _sec("3. Clinical Features", """### Course *(TOM p760)*
* **Incubation:** one week to 3 weeks.
* **Skin, subcutaneous tissue;** oral, nasal and pharyngeal mucosa.
* **Sporotrichotic chancre:** firm **red to purple nodule** at the site of inoculation; soon ulcerates.
* **Nodes:** enlarge, may ulcerate and drain."""),
        _sec("4. Oral Manifestations", """### Mouth *(TOM p760)*
* Non-specific ulcers of oral, nasal and pharyngeal mucosa.
* Old lesions: **granulomatous, vegetative or papillomatous**.
* **Pain;** cervical nodes are **always** enlarged."""),
        _sec("5. Radiographic Features", """### Jaw *(TOM p760)*
* Rarely in bone; resembles tuberculosis.
* **Mandible:** large destructive lesion of the **molar region and ramus**, **loculated and cystic**, with marked expansion of the **inferior** aspect.
* **Periosteal reaction:** in long bones; "confined to jaws of children" (as printed)."""),
        _sec("6. Diagnosis and Management", """### Diagnosis *(TOM p760-761)*
Nodes with a non-specific oral ulcer. Small ovoid branching organism with **septate hyphae**, budding; **3 to 5 microns**. Culture on **Sabouraud's glucose agar**. Granulomatous tissue reaction.

### Management *(TOM p761)*
Oral **potassium iodide** in suitable doses."""),
        _sec("7. Viva Pearls & Must-Draw", """* **Thorn, chancre, iodide** *(TOM p760-761)*."""),
    ], [
        _cmp("Sporotrichotic Chancre versus Syphilitic Chancre (TOM p716, p760)", "Feature|Sporotrichotic|Syphilitic", "Cause|Fungus, thorn or animal|Treponema pallidum, sexual contact", "Look|Red to purple nodule, then ulcer|Indurated ulcer with rolled edge", "Drug|Potassium iodide|Penicillin"),
    ], "A hand with a thorn, a purple nodule and nodes in a line up the arm, and a mandible with a loculated lesion expanding the lower border.", [
        "Cause of sporotrichosis?|Sporotrichum schenckii [TOM p760]",
        "Tissue mainly affected?|Skin [TOM p760]",
        "Three ways of infection?|Animals, thorns and laboratory accidents [TOM p760]",
        "Incubation period?|A week to 3 weeks [TOM p760]",
        "What is the sporotrichotic chancre?|A firm red to purple nodule at the inoculation site that ulcerates [TOM p760]",
        "Behavior of the nodes?|They enlarge and may ulcerate and drain [TOM p760]",
        "Old oral lesions look like what?|Granulomatous, vegetative or papillomatous [TOM p760]",
        "Jaw region affected?|Molar region and ramus of the mandible [TOM p760]",
        "Radiographic pattern?|Loculated cystic with inferior expansion [TOM p760]",
        "Size of the fungus?|3 to 5 microns [TOM p761]",
        "Culture medium?|Sabouraud's glucose agar [TOM p761]",
        "Drug?|Potassium iodide by mouth [TOM p761]"]),

    _topic("rhinosporidiosis", "Rhinosporidiosis", _SHORT, [
        "Rhinosporidium seeberi; nose, nasopharynx, oropharynx (TOM p761).",
        "Nasal irritation with mucoid discharge (TOM p761).",
        "Soft, friable, vascular polyps; soft palate is the main oral site (TOM p761).",
        "Sporangia with endospores of 5 to 7 microns (TOM p761).",
        "Surgical removal with cautery (TOM p761)."
    ], "A soft pink polyp hanging behind the soft palate that bleeds on touch: do not biopsy without cautery at hand (bleeding, TOM p761; advice is an extra).", [
        _lq([("L", "Not usually set as a long essay."),
             ("S", "(a) Rhinosporidiosis."),
             ("B", "(1) Oral site of rhinosporidiosis; (2) Sporangium; (3) Treatment.")]),
        _sec("2. Etiology", """### Organism *(TOM p761)*
***Rhinosporidium seeberi*.** Oropharynx and nasopharynx; also larynx, skin, eyes and genital mucosa."""),
        _sec("3. Clinical Features", """### General *(TOM p761)*
* Nasal irritation, then **mucoid discharge**.
* **Skin:** small verrucae or warts that become **pedunculated**.
* **Polypoid masses** reach the pharynx: soft, **friable, highly vascular**.
* **Genital** lesions resemble **condylomas**."""),
        _sec("4. Oral Manifestations", """### Mouth *(TOM p761)*
**Soft palate** most often. Mucoid discharge; soft, **reddish pink, tumor-like polyp** that spreads to pharynx and larynx. Vascular; **bleeds readily**."""),
        _sec("5. Diagnosis and Management", """### Diagnosis *(TOM p761)*
Pedunculated wart, nasal polyp and a soft palatal growth. **Sporangia** with many round or ovoid **endospores, 5 to 7 microns**.

### Management *(TOM p761)*
**Surgical removal and cautery.** The source names no drug."""),
        _sec("6. Viva Pearls & Must-Draw", """* **A bag full of balls: the sporangium** *(TOM p761)*."""),
    ], [
        _cmp("Rhinosporidiosis versus Rhinoscleroma (TOM p732-733, p761)", "Feature|Rhinosporidiosis|Rhinoscleroma", "Cause|Rhinosporidium seeberi|Klebsiella rhinoscleromatis", "Mass|Soft, vascular polyp|Firm nodular nose (Hebra nose)", "Soft palate|Polyp that bleeds|Numbness", "Care|Surgery, cautery|Antibiotics"),
    ], "A profile section with a polyp from the nose hanging behind the soft palate, and a sporangium packed with endospores.", [
        "Cause of rhinosporidiosis?|Rhinosporidium seeberi [TOM p761]",
        "Main regions?|Oropharynx and nasopharynx [TOM p761]",
        "First symptoms?|Nasal irritation with mucoid discharge [TOM p761]",
        "Skin lesion?|Small warts that become pedunculated [TOM p761]",
        "Consistency of the polyp?|Soft, friable and highly vascular [TOM p761]",
        "What do genital lesions resemble?|Condylomas [TOM p761]",
        "Commonest oral site?|Soft palate [TOM p761]",
        "Color of the oral growth?|Reddish pink [TOM p761]",
        "Microscopic finding?|Sporangia with many endospores [TOM p761]",
        "Size of endospores?|5 to 7 microns [TOM p761]",
        "Treatment?|Surgical removal with cautery [TOM p761]",
        "Where may the growth spread?|To the pharynx and larynx [TOM p761]"]),

    _topic("aspergillosis", "Aspergillosis", _LONG, [
        "Second to candidiasis among opportunistic infections; A. fumigatus causes 90 percent (TOM p761).",
        "Diabetes and immunocompromise; spores inhaled from soil and debris (TOM p761).",
        "Forms: nasal, allergic fungal sinusitis, aspergilloma, disseminated (TOM p761).",
        "Palate: painful ulcer with a ring of black necrotic tissue; gray or violaceous gingival ulcer; antroliths (TOM p761).",
        "Intravenous amphotericin B; debridement; itraconazole (TOM p761)."
    ], "An antrolith or a fungus ball in one maxillary sinus should make you ask for Aspergillus (TOM p761).", [
        _lq([("L", "Describe the clinical forms, oral manifestations and management of aspergillosis."),
             ("S", "(a) Aspergillosis; (b) Aspergilloma; (c) Oral aspergillosis in hematological malignancy."),
             ("B", "(1) Common species; (2) Antrolith; (3) Allergic fungal sinusitis.")],
            [("Aspergillosis", "It is a fungal infection caused either by sensitization to parasitic colonization, or tissue invasion by species of genus Aspergillus.", "TOM p761"),
             ("Aspergilloma", "It is mass of fungal hyphae seen in maxillary sinus", "TOM p761")]),
        _sec("2. Etiology", """### Organism *(TOM p761)*
* Saprobe of soil, water and decaying debris; **resistant spores** are inhaled.
* ***A. flavus* and *A. fumigatus***; *A. fumigatus* causes **90 percent**.
* **Second only to candidiasis** as an opportunist. Commoner in **diabetes mellitus**."""),
        _sec("3. Clinical Features", """### Sites and Forms *(TOM p761)*
* **Sites:** respiratory tract, external auditory canal, nasopharynx, cornea, gut, skin.
* **Asthmatic episodes** in sensitive persons.

| Form | Features |
| :--- | :--- |
| **Nasal** | Swelling, ulceration, crusting, necrosis of anterior turbinates, septum, nasal wall |
| **Allergic fungal sinusitis** | Allergic picture in the sinus |
| **Aspergilloma** | Mass of hyphae in the maxillary sinus |
| **Disseminated** | Immunocompromised; chest pain, cough, fever; **poor prognosis** |"""),
        _sec("4. Oral Manifestations", """### Mouth *(TOM p761)*
* **Palate and tongue.** Soft palate more in upper respiratory involvement.
* **Palate:** **painful ulcer surrounded by a ring of black necrotic tissue**.
* **Gingiva:** ulcer of **gray or violaceous** hue.
* **Antroliths.**
* **Hematological malignancy:** **yellowish-black** ulcer of soft palate and posterior tongue; intense local pain, bleeding, dysphagia."""),
        _sec("5. Diagnosis", """### Clues *(TOM p761)*
Gray oral ulcer with nasal infection and chest pain. The organism is seen on **biopsy**."""),
        _sec("6. Management", """### Treatment *(TOM p761)*
* **Amphotericin B,** intravenous: treatment of choice.
* **Surgical debridement;** individual plan in the immunocompromised.
* **Itraconazole** with local debridement (the sentence is incomplete in the book)."""),
        _sec("7. Viva Pearls & Must-Draw", """* **Aspergillus also makes aflatoxin** *(TOM p755)*.
* **Order of opportunists: Candida, then Aspergillus** *(TOM p761)*."""),
    ], [
        _cmp("Four Forms of Aspergillosis (TOM p761)", "Form|Host|Hallmark", "Nasal|Not stated|Crusting and necrosis", "Allergic sinusitis|Sensitive person|Allergic sinus picture", "Aspergilloma|Not stated|Ball of hyphae in the sinus", "Disseminated|Immunocompromised|Chest pain, poor prognosis"),
    ], "A maxillary sinus holding a fungus ball and an antrolith, and a palate with a painful ulcer ringed in black.", [
        "Rank of aspergillosis among opportunistic infections?|Second to candidiasis [TOM p761]",
        "Two common species?|Aspergillus flavus and Aspergillus fumigatus [TOM p761]",
        "Which species causes 90 percent?|Aspergillus fumigatus [TOM p761]",
        "Which systemic disease predisposes?|Diabetes mellitus [TOM p761]",
        "Natural habitat?|Soil, water and decaying organic debris [TOM p761]",
        "What is an aspergilloma?|A mass of fungal hyphae in the maxillary sinus [TOM p761]",
        "Nasal form?|Swelling, ulceration, crusting and necrosis of the turbinates and septum [TOM p761]",
        "Prognosis of the disseminated form?|Poor [TOM p761]",
        "Palatal lesion?|Painful ulcer with a ring of black necrotic tissue [TOM p761]",
        "Color of gingival ulcers?|Gray or violaceous [TOM p761]",
        "What stone may form in the sinus?|An antrolith [TOM p761]",
        "Oral picture in hematological malignancy?|Yellowish-black ulcer of the soft palate and posterior tongue [TOM p761]",
        "Treatment of choice?|Amphotericin B, intravenously [TOM p761]",
        "How is it confirmed?|By biopsy [TOM p761]"]),

    _topic("leishmaniasis", "Leishmaniasis", _SHORT, [
        "Flagellate protozoa carried by the sandfly (TOM p762).",
        "Visceral (kala azar): L. donovani; cutaneous: L. braziliensis (TOM p762).",
        "Visceral: fever, massive spleen, dark face, bleeding gingiva, loose teeth (TOM p762).",
        "Mucocutaneous: mucosal ulcers 1 to 2 years after the skin ulcer; mutilation (TOM p762).",
        "Amphotericin B; small lesions frozen, curetted or infiltrated (TOM p762)."
    ], "A depressed scar on the skin and a destroyed nose two years later: mucocutaneous leishmaniasis (TOM p762).", [
        _lq([("L", "Not usually set as a long essay."),
             ("S", "(a) Leishmaniasis and its oral manifestations; (b) Kala azar."),
             ("B", "(1) Vector; (2) Incubation of visceral leishmaniasis; (3) Drug of choice.")]),
        _sec("2. Etiology and Types", """### Protozoa *(TOM p762)*
Genus **Leishmania**, three flagellate protozoa; **sandfly** bite.

| Type | Species |
| :--- | :--- |
| **Visceral (kala azar)** | *Leishmania donovani* |
| **Cutaneous** | *Leishmania braziliensis* |"""),
        _sec("3. Clinical Features", """### Visceral *(TOM p762)*
* **Incubation:** 2 weeks to 2 years.
* Low-grade fever of slow onset, or sudden sweating and high intermittent fever. Cough, diarrhea.
* **Spleen massively enlarged.** Untreated: anemia, wasting.

### Mucocutaneous *(TOM p762)*
* **Incubation:** 1 week to 1 month. **Young men.**
* Old skin ulcer from the bite, healed with a **depressed scar**.
* **Nose:** congestion, ulcer, later loss of all its soft tissues."""),
        _sec("4. Oral Manifestations", """### Visceral *(TOM p762)*
Increased **pigmentation of the face**; spontaneous bleeding, edematous gingiva, loose teeth.

### Mucocutaneous *(TOM p762)*
* **1 to 2 years** after the skin lesion.
* Lips, soft palate, larynx.
* Long standing, destructive **granulating ulcers**; severe mutilation. Regional nodes."""),
        _sec("5. Diagnosis and Management", """### Diagnosis *(TOM p762)*
Facial pigmentation with edematous gingiva. The organism is isolated from the lesion.

### Management *(TOM p762)*
* **Amphotericin B:** drug of choice for visceral; parenteral when lesions are multiple.
* **Small mucocutaneous lesion:** freezing with liquid carbon dioxide, curettage, or infiltration with 1 to 2 mL of a drug printed "sodium of weeks gluconate" (garbled in the book)."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Spleen and dark face: visceral. Scar and nose: mucocutaneous** *(TOM p762)*."""),
    ], [
        _cmp("Visceral versus Mucocutaneous Leishmaniasis (TOM p762)", "Feature|Visceral|Mucocutaneous", "Species|L. donovani|L. braziliensis", "Incubation|2 weeks to 2 years|1 week to 1 month", "Main sign|Massive spleen|Destroyed nose and lip", "Mouth|Bleeding edematous gingiva|Granulating mutilating ulcers"),
    ], "A sandfly between two figures: one with a huge spleen and dark face, one with a skin scar and destroyed nose and lip.", [
        "Vector of leishmaniasis?|Sandfly [TOM p762]",
        "Another name for visceral leishmaniasis?|Kala azar [TOM p762]",
        "Species in kala azar?|Leishmania donovani [TOM p762]",
        "Species in the cutaneous type?|Leishmania braziliensis [TOM p762]",
        "Incubation of the visceral type?|2 weeks to 2 years [TOM p762]",
        "Main sign of the visceral type?|Massive enlargement of the spleen [TOM p762]",
        "Facial sign?|Increased pigmentation [TOM p762]",
        "Gingival signs?|Spontaneous bleeding and edema with loose teeth [TOM p762]",
        "When do mucosal lesions appear?|1 to 2 years after the skin lesion [TOM p762]",
        "Oral sites in the mucocutaneous type?|Lips, soft palate and larynx [TOM p762]",
        "Scar of the first bite?|Depressed [TOM p762]",
        "Drug of choice?|Amphotericin B [TOM p762]",
        "Care of a small lesion?|Freezing with liquid carbon dioxide, curettage or infiltration [TOM p762]"]),

    _topic("trichinosis", "Trichinosis", _SHORT, [
        "Trichinella spiralis from undercooked pork (TOM p762).",
        "Striated muscle: masseter, neck, diaphragm (TOM p762).",
        "Fever, periorbital edema, muscle pain, eosinophilia (TOM p762).",
        "Mouth: tongue first; trismus, cramps, monotonous speech, petechiae (TOM p762).",
        "No specific treatment; poor prognosis if severe (TOM p762)."
    ], "Trismus with puffy eyes and eosinophilia after a pork meal is not an infected tooth (TOM p762).", [
        _lq([("L", "Not usually set as a long essay."),
             ("S", "(a) Trichinosis."),
             ("B", "(1) Source of trichinosis; (2) Trismus in trichinosis; (3) Blood finding.")]),
        _sec("2. Etiology", """### Organism *(TOM p762)*
***Trichinella spiralis*,** a small spiral thread-like organism (a worm, though the book files it under protozoal infections). From parasitized food, usually **pork not completely cooked**."""),
        _sec("3. Clinical Features", """### General *(TOM p762)*
* **Sites:** striated muscle, masseter, neck muscles, diaphragm.
* Fever, **facial and periorbital edema**, muscle pain, **eosinophilia**."""),
        _sec("4. Oral Manifestations", """### Mouth *(TOM p762)*
* **Tongue** most often; also muscles attached to the mandible, mandibular alveolar process, gingiva.
* **Trismus**, cramps of face, jaw and tongue; **monotony of speech**.
* **Petechiae** of buccal mucosa, palate and floor of the mouth; bleeding from gingiva, lips and nose."""),
        _sec("5. Diagnosis and Management", """### Diagnosis *(TOM p762)*
Trismus, monotonous speech and petechiae.

### Management *(TOM p762)*
**No specific treatment.** Severe cases have a poor prognosis."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Muscle worm, muscle signs** *(TOM p762)*."""),
    ], [
        _cmp("Trismus: Trichinosis versus Tetanus (TOM p732, p762)", "Feature|Trichinosis|Tetanus", "Source|Undercooked pork|Wound", "Face|Periorbital edema|Risus sardonicus", "Blood|Eosinophilia|Not a feature", "Care|No specific treatment|Antitoxin, penicillin, diazepam"),
    ], "A muscle fiber with a coiled larva, and a face with puffy eyes and shaded masseter and tongue.", [
        "Cause of trichinosis?|Trichinella spiralis [TOM p762]",
        "Usual source?|Pork that is not completely cooked [TOM p762]",
        "Tissue invaded?|Striated muscle [TOM p762]",
        "Which jaw muscle is named?|Masseter [TOM p762]",
        "Facial sign?|Facial and periorbital edema [TOM p762]",
        "Blood finding?|Eosinophilia [TOM p762]",
        "Commonest oral site?|Tongue [TOM p762]",
        "Effect on jaw opening?|Trismus [TOM p762]",
        "Effect on speech?|Monotony of speech [TOM p762]",
        "Mucosal sign?|Petechiae of buccal mucosa, palate and floor of mouth [TOM p762]",
        "Specific treatment?|None [TOM p762]",
        "Prognosis in severe cases?|Poor [TOM p762]"]),
]
