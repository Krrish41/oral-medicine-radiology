# -*- coding: utf-8 -*-
"""
TOM Reference Chapter 5 (Investigations in Dentistry, PDF p85-104).
Every fact carries its PDF page. Tables, formulas and the flow chart were read from the page images.
Misprints and places where the chapter disagrees with itself are kept and marked.


Topics
 1. Diagnostic Tests for Oral Cancer: Classification and Vital Staining
 2. ViziLite, Acridine Binding and Photodiagnosis
 3. Biopsy: Indications, Uses and Submission of the Specimen
 4. Types of Biopsy: Excisional, Incisional, Intraosseous, Punch, Frozen Section
 5. Exfoliative Cytology
 6. Fine-Needle Aspiration Cytology and Oral CDx
 7. Molecular Methods and Immunofluorescence
 8. Caries Activity Tests: Lactobacillus, Snyder, Alban, Mutans
 9. Caries Activity Tests: Buffer, Fosdick, Dewar, Swab, Reductase
10. Collection of Blood and Normal Hematological Values
11. Red Cell Investigations: Count, Indices, Hematocrit, Hemoglobin
12. White Cell and Platelet Counts
13. Bleeding Time, Capillary Fragility and Clotting Time
14. ESR and Special Hematological Tests
15. Detection of Diabetes Mellitus
16. Blood Chemistry
17. Radiological Investigations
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


_CAT = "Oral Medicine: Basics"
_PRED = "### Likely Questions (Predicted - No Past University Papers Available)"
_BOOK = "### Likely Questions (The Textbook's Own Questions, TOM p104, Marked TB; Others Predicted)"
_VIEW = "View the vector diagram in the **Diagrams & Spotters** tab."
_KIND = {"L": "Long Essay (15 Marks)", "S": "Short Notes (5 Marks each)", "B": "Brief Answers (2 Marks each)"}


def _lq(asked, defs=(), head=_PRED):
    """First section: likely questions, then exact definitions as (name, quote, reference)."""
    head = _BOOK if any("(TB" in t for _, t in asked) else head
    s = head + "\n" + "\n".join(f"* **{_KIND[k]}:** {t}" for k, t in asked)
    if defs:
        s += "\n\n### Say It Word for Word\n" + "\n".join(f'* **{n}:** "{q}" *({r})*' for n, q, r in defs)
    return _sec("1. Likely Exam Questions & Definitions", s)


def _topic(tid, title, badge, points, pearl, sections, comparisons, must_draw, viva):
    sections[-1]["content"] += f"\n\n**Must-draw:** {must_draw} " + _VIEW
    words = sum(len(s["content"].split()) for s in sections)
    return {
        "id": "om_m05_" + tid, "title": title, "badge": badge, "category": _CAT,
        "reading_time": f"{max(5, round(words / 90))} min read",
        "key_points": points, "clinical_pearl": pearl, "sections": sections,
        "comparisons": comparisons, "must_draw": must_draw, "viva_questions": _vq(*viva),
    }


_LONG, _SHORT = "15-Mark Essay Model", "Short Essay Model"

CHAPTERS = [

    _topic("cancer_tests_vital_staining", "Diagnostic Tests for Oral Cancer: Classification and Vital Staining", _LONG, [
        "Four groups: clinical, photodiagnosis, histopathological, molecular (TOM p86).",
        "Toluidine blue 1 percent stains DNA and RNA (TOM p86).",
        "Biopsy sites that stain on two successive visits (TOM p86).",
        "Lugol's iodine stains glycogen of normal epithelium (TOM p86).",
        "Toluidine: sensitive; Lugol: specific (TOM p86)."
    ], "The dorsum of the tongue always stains with toluidine blue: do not call it cancer (TOM p86).", [
        _lq([("L", "Discuss in detail diagnostic test for detection of oral cancer. (TB)"), ("S", "(a) Toluidine blue test (TB); (b) Lugol's iodine test; (c) Classification of diagnostic tests for cancer."), ("B", "(1) Mechanism of toluidine blue; (2) Contents of Lugol's iodine; (3) Positive staining; (4) Stain of inflamed tissue with iodine; (5) Combination of the two stains.")]),
        _sec("2. Classification", """### Diagnostic Tests for Cancer *(TOM p85-86)*
Laboratory study is an extension of physical examination. The earlier the diagnosis, the better the prognosis; the tests look for cellular and tissue alteration.

| Group | Tests |
| :--- | :--- |
| **Clinical** | Vital staining (toluidine blue, Lugol's iodine), ViziLite, acridine binding |
| **Photodiagnosis** | 5-aminolevulinic acid (ALA) fluorescence endoscopic imaging, the digitized form, autofluorescence spectroscopy, fluorescence photography |
| **Histopathological** | Biopsy, exfoliative cytology, OralCDx |
| **Molecular** | Nuclear DNA content, tumor markers, microsatellite markers |"""),
        _sec("3. Toluidine Blue", """### Facts *(TOM p86)*
**Tolonium chloride**, as mouthwash or topical application. Good sensitivity, very low false negative rate; shows dysplasia and early malignancy not recognizable clinically.

### Mechanism *(TOM p86)*
* **Binds nucleic acid:** acidophilic, metachromatic nuclear dye of the **thiazine** group; dysplastic and anaplastic areas hold more DNA and retain it.
* **Intracellular canals** are wider in malignant epithelium, so dye enters.
* **Normal epithelium** stains blue, but loses it after **1 percent acetic acid**.
* **Benign ulcer:** well-defined uptake at the margin. **Dysplasia or malignancy:** diffuse marginal pattern.

### Contents *(TOM p86)*

| Item | Amount |
| :--- | :--- |
| **Toluidine blue** | 1 g |
| **Acetic acid** | 10 cc |
| **Absolute alcohol** | 4.19 cc |
| **Distilled water** | 86 cc |
| **pH** | 4.5 |

**Kit of three:** 1 percent toluidine blue 10 mL; 1 percent acetic acid as pre-rinse and as post-rinse.

### Technique *(TOM p86)*
1. Rinse with water twice, **20 seconds** each; then 1 percent acetic acid, 20 seconds.
2. Dry gently with gauze; do not abrade.
3. Apply dye with a cotton swab.
4. Rinse with acetic acid, about 150 mL for **1 minute**; then water.
5. If positive, repeat in **1 to 2 weeks**; biopsy every site positive on **two successive visits**."""),
        _sec("4. Lugol's Iodine", """### Facts *(TOM p86-87)*
Retained in **normal** squamous cells, not in dysplastic or malignant cells. Less sensitive, more **specific**. Used with toluidine blue: blue marks the abnormal (reactive and dysplastic), iodine the normal.

* **Contents:** iodine 2 g, potassium iodide 4 g, distilled water 100 cc.
* **Glycogen** gives a **brown black** stain; alcohol and formaldehyde fixation remove it.
* **Proliferating epithelium:** glycogen falls as keratosis rises; poorly stained or unstained.
* **Inflamed tissue:** more glycogen, **dark brown**."""),
        _sec("5. Viva Pearls & Must-Draw", """* **Blue sticks to the bad, brown to the good** *(TOM p86)*."""),
    ], [
        _cmp("Toluidine Blue versus Lugol's Iodine (TOM p86)", "Point|Toluidine blue|Lugol's iodine", "Binds|DNA and RNA|Glycogen", "Stains|Dysplastic, malignant|Normal", "Strength|Sensitivity|Specificity", "Color|Blue|Brown black"),
        _cmp("Benign Ulcer versus Malignancy with Toluidine Blue (TOM p86)", "Lesion|Uptake at margin", "Benign ulcer|Well defined", "Dysplasia, malignancy|Diffuse"),
    ], "Tongue border with a blue patch and brown normal mucosa; four step strip of the technique.", [
        "Four groups of tests for oral cancer?|Clinical, photodiagnosis, histopathological and molecular [TOM p86]", "Other name of toluidine blue?|Tolonium chloride [TOM p86]", "To what does it bind?|Nucleic acids, DNA and RNA [TOM p86]", "Dye group?|Thiazine [TOM p86]", "What removes it from normal mucosa?|1 percent acetic acid [TOM p86]", "Which normal site always stains?|Dorsum of the tongue [TOM p86]", "pH of the solution?|4.5 [TOM p86]", "When is the test repeated?|After 1 to 2 weeks [TOM p86]", "When is biopsy advised?|Site positive on two successive visits [TOM p86]", "Contents of Lugol's iodine?|Iodine 2 g, potassium iodide 4 g, water 100 cc [TOM p86]", "What does iodine react with?|Glycogen [TOM p86]", "Color of normal epithelium with iodine?|Brown black [TOM p86]", "Which stain is more specific?|Lugol's iodine [TOM p86]", "Inflamed tissue with iodine?|Dark brown [TOM p87]"]),

    _topic("vizilite_photodiagnosis", "ViziLite, Acridine Binding and Photodiagnosis", _LONG, [
        "ViziLite: chemiluminescent light after 1 percent acetic acid (TOM p87).",
        "Dysplastic mucosa looks white, normal dark (TOM p87).",
        "ALA raises protoporphyrin in dysplastic cells (TOM p87).",
        "Autofluorescence: collagen, elastin, NADP (TOM p87).",
        "All are non-invasive aids; biopsy confirms (extra)."
    ], "Autofluorescence also shows the best spot for the biopsy (TOM p87).", [
        _lq([("L", "Describe optical methods for early detection of oral cancer."), ("S", "(a) ViziLite; (b) Photodiagnosis; (c) 5-aminolevulinic acid; (d) Autofluorescence spectroscopy."), ("B", "(1) Contents of ViziLite kit; (2) Acridine binding method; (3) Photosensitizers; (4) Endogenous fluorophores; (5) Fluorescence photography.")]),
        _sec("2. ViziLite", """### Kit *(TOM p87)*
Non-toxic **chemiluminescent** light. Useful for biopsy proven squamous cell dysplasia not seen with the naked eye.

| Part | What it is |
| :--- | :--- |
| **Rinse** | 1 percent acetic acid |
| **Capsule** | Chemiluminescent light stick |
| **Retractor** | Sheath and handle |

### Mechanism and Technique *(TOM p87)*
1. **Acetic acid first:** cytoplasmic dehydration changes the refractile property; atypical keratinized mucosa has a raised **nuclear-cytoplasmic ratio**.
2. **Shine the capsule.** Normal tissue absorbs the light: **dark**. Larger nuclei of dysplastic cells reflect it: **white**."""),
        _sec("3. Acridine Binding", """### Method *(TOM p87)*
Uptake of **acriflavine** by desquamated buccal cells is measured. Dysplastic cells hold more DNA and stain more intensely."""),
        _sec("4. Photodiagnosis", """### Principle *(TOM p87)*
Light induced fluorescence (**LIF**) spectroscopy: fluorescence of a photosensitizer accumulated in tumor tissue. Photosensitizers: **m-THPC**, **delta aminolevulinic acid**.

| Method | Points |
| :--- | :--- |
| **ALA fluorescence endoscopic imaging** | ALA is a precursor in **heme** synthesis. After oral ALA, **protoporphyrin** forms in dysplastic cells and fluoresces |
| **Digitized ALA imaging** | Same, with high quality images; measures the fluorescence |
| **Autofluorescence spectroscopy** | Non-invasive; detects change in structure and chemistry of cells; finds the best **biopsy site**. Endogenous fluorophores: collagen, elastin, nicotinamide adenine dinucleotide phosphate |
| **Fluorescence photography** | Positive fluorescence falls as cancer regresses, and vice versa; adjunct in squamous cell carcinoma |"""),
        _sec("5. Viva Pearls & Must-Draw", """* **ViziLite: white is worrying** *(TOM p87)*."""),
    ], [
        _cmp("ViziLite versus Toluidine Blue (TOM p86-87)", "Point|ViziLite|Toluidine blue", "Agent|Light|Dye", "Abnormal looks|White|Blue", "Shared step|Acetic acid|Acetic acid"),
        _cmp("ALA Imaging versus Autofluorescence (TOM p87)", "Method|Fluorophore", "ALA|Protoporphyrin made after a dose", "Autofluorescence|Collagen, elastin already in tissue"),
    ], "Mouth lit by a stick with a white patch on dark mucosa; cell with ALA turning into glowing protoporphyrin.", [
        "What is ViziLite?|A non-toxic chemiluminescent light [TOM p87]", "Three parts of the kit?|Rinse, capsule and retractor [TOM p87]", "What is the rinse?|1 percent acetic acid [TOM p87]", "How does normal mucosa look?|Dark [TOM p87]", "How does dysplastic mucosa look?|White [TOM p87]", "Why white?|Large nuclei reflect the light [TOM p87]", "Dye in the acridine method?|Acriflavine [TOM p87]", "Meaning of LIF?|Light induced fluorescence [TOM p87]", "Two photosensitizers?|m-THPC and delta aminolevulinic acid [TOM p87]", "What does ALA form in the cell?|Protoporphyrin [TOM p87]", "ALA is a precursor of?|Heme [TOM p87]", "Three natural fluorophores?|Collagen, elastin and NADP [TOM p87]", "Extra use of autofluorescence?|Locates the optimal biopsy site [TOM p87]"]),

    _topic("biopsy_principles", "Biopsy: Indications, Uses and Submission of the Specimen", _LONG, [
        "Tissue removed from a living person for histopathology (TOM p87).",
        "Do not delay: rapid growth, fixed nodes, root resorption (TOM p88).",
        "Include adjacent normal tissue (TOM p88).",
        "Avoid iodine antiseptic on the surface (TOM p88).",
        "Pieces not over 0.5 cm; fix at once (TOM p88)."
    ], "No local cause, bleeding on its own, fixed nodes: biopsy now, not after two weeks of waiting (signs TOM p88).", [
        _lq([("L", "Define biopsy. Discuss its indications and method of submitting a specimen."), ("S", "(a) Indications of biopsy; (b) Features in which biopsy should not be delayed; (c) Fixation of specimen."), ("B", "(1) Karnovsky's fixative; (2) Iodine and biopsy; (3) Submission of teeth; (4) Uses of biopsy; (5) Instruments for biopsy.")],
            [("Biopsy", "It is a process of surgically removing tissue from a patient for histopathological examination. It is the removal of sample tissue from living individuals.", "TOM p87")]),
        _sec("2. Indications and Uses", """### Indications *(TOM p87)*
* **Undiagnosed** condition after careful examination.
* **Nature** of a soft tissue or intraosseous lesion.
* **Screening** of removed tissue, including granuloma and cyst.
* **Malignancy:** confirm existence and nature so that treatment starts at once.
* **Non-neoplastic lesions:** mucosal nodules, papilloma, erosive lichen planus, erythema multiforme, lupus erythematosus, pemphigus, pemphigoid, desquamative gingivitis.

### Uses *(TOM p88)*
Diagnosis (neoplastic or not), **grading**, metastatic lesion, **recurrence**, management. It gives information on prognosis and treatment *(TOM p87)*."""),
        _sec("3. Do Not Delay", """### Five Warnings *(TOM p88)*
(The heading is printed "Avoidance or Delay for Biopsy"; the text says it should **not** be delayed.)
1. **Rapid growth** not explained by inflammation, edema, new vessels.
2. **No local irritant,** above all if chronically ulcerated or bleeding spontaneously.
3. **Firm regional nodes,** fixed to surrounding tissue.
4. **Root resorption, loose teeth** with rapid expansion of the jaw.
5. **History of cancer** elsewhere, past oral cancer, radiation."""),
        _sec("4. Submitting the Specimen", """### Steps *(TOM p88)*

| Step | Detail |
| :--- | :--- |
| **Write** | Date, name, age, sex, site, brief clinical look, symptoms, tentative diagnosis |
| **Include** | Lesion **and** adjacent normal tissue |
| **Section** | Fresh scalpel or razor, soon; pieces not over **0.5 cm**; identify each fragment |
| **Avoid** | **Iodine** antiseptics: they stain cells permanently |
| **Fix** | At once, 2 to 4 hours. Most common as printed: **Karnovsky's** (4 percent paraformaldehyde, 5 percent glutaraldehyde in 0.1 M). The instrument list and procedures use **10 percent formalin** *(TOM p88-89)* |
| **Teeth** | Clip the apex or drill a small hole into the radicular pulp, so fixative enters |
| **Preserve** | Tiny blocks before fixation; special fixative with least dehydration or osmotic shock; post-fixation |"""),
        _sec("5. Types and Instruments", """### Types *(TOM p88)*
**Common:** excisional, incisional, fine needle, punch, scrape, trephine. **Less common:** bite, cone, core, endoscopic, irrigation, pressure, shave, sponge.

### Instruments *(TOM p88)*
* **Excisional, incisional:** local anesthesia with vasoconstrictor, scalpel, pointed scissors, tissue forceps, hemostat, sterile sponge, curved needle, suture, needle holder, wide mouthed bottle with 10 percent formalin.
* **Intraosseous:** periosteal elevator, bone bur, curette.
* **Aspiration:** 10 to 20 cc syringe with a large needle."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Lesion plus normal edge, small pieces, straight into fixative** *(TOM p88)*."""),
    ], [
        _cmp("Karnovsky's versus Formalin in this Chapter (TOM p88-89)", "Fixative|Where it appears", "Karnovsky's|Named the most commonly used", "10 percent formalin|Instrument list and every procedure"),
        _cmp("Common versus Less Common Biopsies (TOM p88)", "Group|Types", "Common|Excisional, incisional, needle, punch, scrape, trephine", "Less common|Bite, cone, core, endoscopic, shave, sponge"),
    ], "Biopsy bottle with a label, specimen showing lesion with a normal margin, and a clipped tooth apex.", [
        "Define biopsy?|Removal of sample tissue from a living individual for histopathology [TOM p87]", "Four non-neoplastic indications?|Erosive lichen planus, pemphigus, pemphigoid and lupus [TOM p87]", "Five situations where biopsy is not delayed?|Rapid growth, no local cause, fixed nodes, root resorption and past cancer [TOM p88]", "Uses of biopsy?|Diagnosis, grading, metastasis, recurrence and management [TOM p88]", "Why avoid iodine?|It stains tissue cells permanently [TOM p88]", "Largest size of a piece?|0.5 cm [TOM p88]", "What must accompany the lesion in the specimen?|Adjacent clinically normal tissue [TOM p88]", "Contents of Karnovsky's fixative?|4 percent paraformaldehyde and 5 percent glutaraldehyde [TOM p88]", "Fixative in the biopsy bottle?|10 percent formalin [TOM p88]", "Fixation time given?|2 to 4 hours [TOM p88]", "How is a tooth prepared?|Clip the apex or drill into the radicular pulp [TOM p88]", "Needle and syringe for aspiration?|10 to 20 cc syringe with a large needle [TOM p88]"]),

    _topic("biopsy_types", "Types of Biopsy: Excisional, Incisional, Intraosseous, Punch, Frozen Section", _LONG, [
        "Excisional: whole lesion, smaller than 1 cm (TOM p88-89).",
        "Incisional: wedge with normal tissue, large lesion (TOM p89).",
        "Blade at 45 degrees, elliptical incision (TOM p89).",
        "Punch: hollow tube, no suture (TOM p89).",
        "Frozen: immediate report, slides not kept (TOM p89)."
    ], "Take an incisional biopsy away from the ulcer and the slough: inflammation there confuses the report (TOM p89).", [
        _lq([("L", "What are the different types of biopsies? Describe excisional and incisional biopsy."), ("S", "(a) Excisional biopsy; (b) Incisional biopsy; (c) Frozen section; (d) Punch biopsy; (e) Intraosseous biopsy."), ("B", "(1) Site for incisional biopsy; (2) Angle of the blade; (3) Uses of frozen section; (4) Size for excisional biopsy; (5) Drawback of frozen section.")],
            [("Excisional biopsy", "Total excision of a small lesion for microscopic examination is called as 'excisional biopsy'. It is a therapeutic as well as a diagnostic procedure.", "TOM p88")]),
        _sec("2. Excisional", """### Indications *(TOM p89)*
Lesion under **1 cm** that can be removed with a normal margin and closed primarily; sessile or pedunculated; freely movable, above the mucosa or just beneath.

### Procedure *(TOM p89)*
1. 2 percent local anesthetic with vasoconstrictor, **not into the lesion**.
2. **Elliptical incision** on either side of the base, lines meeting; blade at **45 degrees** toward the center.
3. Outward tension by suture or forceps at the edge; do **not crush**.
4. Dissect gently with scalpel or scissors.
5. **10 percent formalin** at once.
6. Silk or absorbable sutures about **5 mm** apart."""),
        _sec("3. Incisional", """### Indications *(TOM p89)*
A **wedge** of pathological tissue with the surrounding normal zone.
* **Large, diffuse, deep** lesion not removable under local anesthesia.
* Diagnosis will decide **conservative or radical** treatment.

### Procedure *(TOM p89)*
1. Site **away from obvious ulceration or necrosis**.
2. Infiltrate 2 percent anesthetic around.
3. Elliptical incision, deep enough to include connective tissue down to **muscle or bone**.
4. Suture through the end, upward tension while dissecting."""),
        _sec("4. Intraosseous", """### Procedure *(TOM p89)*
Less often done; may be **exploratory curettage** for a large radiological change.
1. Match radiographs with the anatomy; choose the flap site.
2. Block and local infiltration, 2 percent with vasoconstrictor.
3. Scalpel firm on the cortex; strip the flap with the periosteal elevator.
4. Small bone bur, low speed, water spray: a **small square window** in the cortical plate.
5. Curette a **deep sample**; 10 percent formalin.
6. Replace the flap."""),
        _sec("5. Punch and Frozen Section", """### Punch *(TOM p89)*
Rarely needed in the mouth, as lesions are accessible. A sharpened **hollow tube**, several mm wide, is rotated down to muscle or bone. Small defect, **no suture**.

### Frozen Section *(TOM p89)*
* **Use:** immediate report; malignant or not; are the **margins** of an excised cancer clear, at the time of surgery.
* **Method:** deep freeze, section, stain.
* **Drawback:** slides **cannot be preserved** for future reference."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Small: excise. Large: incise. Hurry: freeze** *(TOM p89)*."""),
    ], [
        _cmp("Excisional versus Incisional (TOM p88-89)", "Point|Excisional|Incisional", "Tissue|Whole lesion|Wedge", "Size|Under 1 cm|Large, diffuse", "Purpose|Diagnosis and treatment|Diagnosis"),
        _cmp("Frozen Section versus Routine Biopsy (TOM p88-89)", "Point|Frozen|Routine", "Report|At once|After fixing and processing", "Slides|Not preserved|Preserved"),
    ], "Four sections: ellipse round a small nodule, wedge from a large lesion with normal edge, punch tube, bone window with curette.", [
        "What is excisional biopsy?|Total excision of a small lesion for microscopy [TOM p88]", "Size limit?|Smaller than 1 cm [TOM p89]", "Angle of the blade?|45 degrees toward the center of the lesion [TOM p89]", "Where is anesthetic not injected?|Into the lesion itself [TOM p89]", "Distance between sutures?|About 5 mm [TOM p89]", "Shape of an incisional specimen?|Wedge [TOM p89]", "Which area is avoided?|Obvious ulceration or necrosis [TOM p89]", "Two indications of incisional biopsy?|Large lesion, and to decide conservative or radical treatment [TOM p89]", "How is cortical bone opened?|Small square window with a bone bur and water spray [TOM p89]", "What is a punch?|A sharpened hollow tube [TOM p89]", "Does a punch wound need sutures?|No [TOM p89]", "Two uses of frozen section?|Immediate diagnosis and checking tumor margins [TOM p89]", "Its drawback?|Slides cannot be preserved [TOM p89]"]),

    _topic("exfoliative_cytology", "Exfoliative Cytology", _LONG, [
        "Microscopy of cells shed from an epithelium (TOM p89).",
        "George Papanicolaou: father of cytology (TOM p90).",
        "Cancer cells shed easily: few tight junctions, low calcium (TOM p90).",
        "Five classes; biopsy from III upward (TOM p91).",
        "Keratinized surface gives false negatives (TOM p90)."
    ], "A negative smear from a thick white patch proves nothing: keratin hides the dysplasia (TOM p90).", [
        _lq([("L", "What are the different types of biopsies and discuss in detail exfoliative cytology? (TB, spelling corrected)"), ("S", "(a) Principle of Pap smear; (b) Classes of cytological smear; (c) Advantages and disadvantages of exfoliative cytology."), ("B", "(1) Father of cytology; (2) Class III smear; (3) Fixative for smear; (4) Instruments for smear; (5) False negative cytology.")],
            [("Exfoliative cytology", "It is the microscopic examination of the cells shed from an epithelium.", "TOM p89")]),
        _sec("2. Principle", """### Pap Smear *(TOM p89-90)*
Surface is wiped with a sponge or scraped. Some cancer cells are so typical that they are recognized individually. Developed by **George Papanicolaou**.

| Cell | Look |
| :--- | :--- |
| **Normal** | Polyhedral; little variation in size and shape |
| **Dysplastic** | Large, **pleomorphic**, raised nucleo-cytoplasmic ratio, **hyperchromatic**, prominent nuclei, abnormal mitosis |

**Why cancer cells exfoliate:** lowered cohesion, from fewer **tight junctions** or lower **calcium**."""),
        _sec("3. Advantages and Disadvantages", """### Advantages *(TOM p90)*
Quick, simple, painless, low cost, no anesthesia, bloodless, safe, rapid diagnosis; checks **false negative biopsy**; follow up of recurrent carcinoma; screening of lesions not warranting biopsy. The list also quotes reports of 100 percent accuracy in **lymph node aspiration** (metastatic carcinoma, melanoma, Hodgkin's and non-Hodgkin's lymphoma); that belongs to FNAC.

### Disadvantages *(TOM p90)*
* **Firm tumors:** few cells in the aspirate.
* **False negative:** inadequate sample; thick keratin with subtle dysplasia.
* Some specimens too poor in cells to assess."""),
        _sec("4. Indications", """### When *(TOM p90)*
* Patient **refuses biopsy**, or permission cannot be obtained for a suspicious lesion.
* **Follow-up** after radiation; recall of high risk patients; sequential study of treated mucosa.
* **Debilitated** patient.
* **Adjunct:** pemphigus, white sponge nevus, malignant and premalignant lesions.
* **Periodic review:** leukoplakia, lichen planus.
* **Vesicular** lesions where a rapid Tzanck smear is not available.
* **Population screening** for oral cancer: the recommended method."""),
        _sec("5. Procedure", """### Instruments *(TOM p90)*
Glass slide, lead pencil, cement spatula or wax carver, wooden tongue depressor, toothpick, cytospray, 95 percent isopropyl or ethyl alcohol.

### Steps *(TOM p90-91)*
1. **Two slides** per site; name, date, site in **lead pencil** on the frosted end.
2. Instrument with a **square edge**; toothpick for a tiny lesion.
3. Clear debris and mucus.
4. Stretch the tissue; scrape from **back to front**, firmly, several times, over the whole surface.
5. Spread quickly and evenly.
6. Fix **before it dries**: spraycyte, 95 percent alcohol, or equal alcohol and ether; stand 30 minutes.
7. Repeat for the second smear."""),
        _sec("6. Interpretation", """### Five Classes *(TOM p91)*

| Class | Meaning | Action |
| :--- | :--- | :--- |
| **I** Normal | Only normal cells | |
| **II** Atypical | Minor atypia, no malignant change | |
| **III** Indeterminate | Wider atypia, not clear-cut; precancer or carcinoma in situ | Biopsy **recommended** |
| **IV** Suggestive of cancer | Few malignant cells or many borderline | Biopsy **mandatory** |
| **V** Positive | Obviously malignant | Biopsy **mandatory** |"""),
        _sec("7. Viva Pearls & Must-Draw", """* **Three: think. Four and five: cut** *(TOM p91)*."""),
    ], [
        _cmp("Exfoliative Cytology versus Biopsy (TOM p87-90)", "Point|Cytology|Biopsy", "Sample|Surface cells|Tissue", "Anesthesia|No|Yes", "Error|False negative in keratin|Confirms the diagnosis"),
        _cmp("Normal versus Dysplastic Cell (TOM p90)", "Point|Normal|Dysplastic", "Shape|Polyhedral, uniform|Pleomorphic", "Nucleus|Small|Large, dark", "Mitosis|Normal|Abnormal"),
    ], "Spatula scraping from back to front, slide with frosted end, and five cells for Classes I to V.", [
        "Define exfoliative cytology?|Microscopic examination of cells shed from an epithelium [TOM p89]", "Father of cytology?|George Papanicolaou [TOM p90]", "Two reasons why cancer cells shed easily?|Fewer tight junctions and lower calcium [TOM p90]", "Five features of a dysplastic cell?|Large, pleomorphic, high nuclear ratio, hyperchromatic and abnormal mitosis [TOM p90]", "Main cause of a false negative?|Inadequate sample or thick keratin [TOM p90]", "How many slides per site?|Two [TOM p90]", "What is used to write on the slide?|Lead pencil [TOM p90]", "Direction of scraping?|From the back of the lesion forward [TOM p90]", "Three fixatives?|Spraycyte, 95 percent alcohol, or alcohol with ether [TOM p90]", "When is it fixed?|Before the smear dries [TOM p90]", "Class II?|Atypical without malignant change [TOM p91]", "Class III?|Indeterminate; biopsy recommended [TOM p91]", "Class V?|Positive for cancer; biopsy mandatory [TOM p91]", "Best use in public health?|Population screening for oral cancer [TOM p90]"]),

    _topic("fnac_oral_cdx", "Fine-Needle Aspiration Cytology and Oral CDx", _LONG, [
        "FNAC: aspirate by a fine needle under negative pressure (TOM p91).",
        "Kun 1847; Martin and Ellis 1930 (TOM p91).",
        "Release the pressure before withdrawal (TOM p91).",
        "Oral CDx: brush, transepithelial sample, computer (TOM p91).",
        "Positive or atypical: scalpel biopsy (TOM p91)."
    ], "Release the plunger inside the lump, or the cells fly into the syringe (rule TOM p91; reason extra).", [
        _lq([("L", "Describe fine-needle aspiration cytology."), ("S", "(a) FNAC; (b) Oral CDx test; (c) Indications of FNAC."), ("B", "(1) Discovery of FNAC; (2) Fixation of FNAC smear; (3) Atypical result of brush biopsy; (4) Ideal use of brush biopsy; (5) Neural network in brush biopsy.")],
            [("FNAC", "It is the microscopic examination of an aspirate obtained by inserting a fine needle into the lesion.", "TOM p91"), ("Oral CDx", "It is highly specialized computer assisted analysis of an oral brush biopsy performed on oral tissue.", "TOM p91")]),
        _sec("2. FNAC", """### Facts *(TOM p91)*
Painless, safe, rapid. Discovered by **Kun in 1847**; reintroduced in **1930** by **Martin and Ellis**.

### Indications *(TOM p91)*
* Salivary gland tumors.
* Where open biopsy needs an extensive procedure.
* Enlarged, suspicious **lymph nodes**.
* Recurrence or local extension.
* Metastatic squamous cell carcinoma in cervical nodes.

### Procedure *(TOM p91)*
1. Position the needle in the target.
2. Pull the plunger: **negative pressure**; move back and forth for a wider field.
3. **Release** the pressure while still inside.
4. Withdraw; draw air (printed "defumed air") into the syringe; blow the aspirate on the slide.
5. **Fix:** 95 percent alcohol, 1 hour for Pap stain, a little longer for hematoxylin and eosin."""),
        _sec("3. Oral CDx", """### Brush Biopsy *(TOM p91)*
Ideal to decide the need for scalpel biopsy in **benign-looking leukoplakia**.
1. Disposable **brush** collects a **transepithelial** sample.
2. A computer with a **neural network** screens it; it can find as few as **two abnormal cells** among more than a thousand.
3. A **pathologist** gives the final diagnosis.

| Result | Meaning | Action |
| :--- | :--- | :--- |
| **Negative** | No epithelial abnormality | |
| **Positive** | Definite cellular evidence of dysplasia | Scalpel biopsy |
| **Atypical** | Abnormal epithelial changes | Scalpel biopsy |"""),
        _sec("4. Viva Pearls & Must-Draw", """* **Needle for the deep lump, brush for the flat patch** (memory aid; uses *(TOM p91)*)."""),
    ], [
        _cmp("FNAC versus Brush Biopsy (TOM p91)", "Point|FNAC|Oral CDx", "Tool|Needle, syringe|Brush, computer", "Lesion|Node, gland|Surface leukoplakia"),
        _cmp("Smear versus Brush (TOM p90-91)", "Method|Depth", "Exfoliative smear|Surface cells", "Brush|Transepithelial"),
    ], "Needle in a node with to and fro arrows; brush through the full epithelium feeding a computer.", [
        "Define FNAC?|Microscopy of an aspirate taken by a fine needle [TOM p91]", "Who discovered it?|Kun in 1847 [TOM p91]", "Who reintroduced it?|Martin and Ellis in 1930 [TOM p91]", "Four indications?|Salivary tumor, suspicious node, recurrence and metastasis [TOM p91]", "Why move the needle back and forth?|To sample a greater field [TOM p91]", "When is negative pressure released?|While the needle is still in the target [TOM p91]", "Fixation for Pap stain?|95 percent alcohol for 1 hour [TOM p91]", "What does Oral CDx use to collect cells?|A disposable brush [TOM p91]", "Depth of the sample?|Transepithelial [TOM p91]", "Type of computer?|Neural network based image processor [TOM p91]", "How sensitive is it as stated?|Two abnormal cells among more than a thousand [TOM p91]", "Action on an atypical result?|Scalpel biopsy [TOM p91]", "Ideal lesion for it?|Benign-looking oral leukoplakia [TOM p91]"]),

    _topic("molecular_immunofluorescence", "Molecular Methods and Immunofluorescence", _LONG, [
        "DNA content: polyploidy, aneuploidy by flow cytometer (TOM p91).",
        "Tumor markers: substances released by cancer cells (TOM p91).",
        "PCNA and Ki-67 in some leukoplakia (TOM p92).",
        "FITC gives apple green fluorescence (TOM p92).",
        "Direct, indirect, sandwich (TOM p92)."
    ], "Indirect immunofluorescence needs one labeled serum for many tests, and it shines brighter (TOM p92).", [
        _lq([("L", "Describe immunofluorescence and its techniques."), ("S", "(a) Tumor markers; (b) Direct and indirect immunofluorescence; (c) Sandwich technique; (d) Quantification of nuclear DNA."), ("B", "(1) Flow cytometer; (2) Fluorescein isothiocyanate; (3) Microsatellite markers; (4) Aneuploidy; (5) Loss of heterozygosity.")],
            [("Tumor markers", "Tumor markers are defined as biochemical substances synthesized and released by cancer cells.", "TOM p91")]),
        _sec("2. Molecular Methods", """### Nuclear DNA Content *(TOM p91)*
DNA depends on the number of chromosomes. Dysplasia and malignancy: **polyploidy** (more) or **aneuploidy** (abnormal number). Measured by **flow cytometer**: automated, precise, reproducible, reliable, objective. **Limit:** shows only severe dysplasia.

### Tumor Markers *(TOM p91-92)*
May also be made by the host in response. Found in blood, body cavity fluid, cell membrane, cytoplasm. The text says there is **no tumor marker for oral cancer**; **PCNA** and **Ki-67** in some leukoplakia help predict behavior.

### Microsatellite Markers *(TOM p92)*
Sensitive for **clonal change**; small quantity of DNA; **polymerase chain** based. Oral premalignancy shows **loss of heterozygosity**."""),
        _sec("3. Immunofluorescence", """### Principle *(TOM p92)*
**Fluorescein isothiocyanate (FITC)** or **rhodamine** is conjugated to antibody globulin without loss of specificity. Under **ultraviolet** light the labeled part shines **apple green** on a dark or counterstained ground. Finds tissue structures, abnormal antibody deposits, bacteria, viruses.

| Type | Steps |
| :--- | :--- |
| **Direct** | Labeled antiserum on a thin unfixed smear or section; incubate at **37 C**; wash in buffered saline; ultraviolet microscope |
| **Indirect** | **Unlabeled** specific antiserum, then **FITC anti-globulin**; wash; microscope |
| **Sandwich** | Section with the antibody, then solution of its **antigen**, then labeled antiserum of the **same specificity**: antigen lies between two layers of antibody |

**Advantages of indirect:** brighter (several anti-globulins on each antibody); cheaper and versatile (one labeled serum); more than one component per slide."""),
        _sec("4. Viva Pearls & Must-Draw", """* **Direct: one layer. Indirect: two. Sandwich: antigen in the middle** *(TOM p92)*."""),
    ], [
        _cmp("Direct versus Indirect Immunofluorescence (TOM p92)", "Point|Direct|Indirect", "Labeled serum|Specific antibody|Anti-globulin", "Layers|One|Two", "Brightness|Less|More", "Cost|Each antibody labeled|One label for all"),
        _cmp("Polyploidy versus Aneuploidy (TOM p91)", "Term|Chromosomes", "Polyploidy|More in number", "Aneuploidy|Abnormal number"),
    ], "Three stacks on an antigen: labeled antibody; antibody with several labeled anti-globulins; antibody, antigen, labeled antibody.", [
        "What is polyploidy?|More number of chromosomes [TOM p91]", "Instrument for DNA content?|Flow cytometer [TOM p91]", "Its limitation?|It detects only severe dysplasia [TOM p91]", "Define tumor markers?|Biochemical substances synthesized and released by cancer cells [TOM p91]", "Markers seen in some leukoplakia?|PCNA and Ki-67 [TOM p92]", "Base of microsatellite analysis?|Polymerase chain reaction [TOM p92]", "Finding in oral premalignancy?|Loss of heterozygosity [TOM p92]", "Two fluorescent dyes?|FITC and rhodamine [TOM p92]", "Color seen?|Bright apple green [TOM p92]", "Light used?|Ultraviolet [TOM p92]", "Incubation temperature?|37 C [TOM p92]", "Which serum is labeled in the indirect method?|Anti-globulin antiserum [TOM p92]", "Why is the indirect method brighter?|Several anti-globulin molecules bind each antibody [TOM p92]", "Why the name sandwich?|Antigen lies between two layers of the same antibody [TOM p92]"]),

    _topic("caries_tests_culture_acid", "Caries Activity Tests: Lactobacillus, Snyder, Alban, Mutans", _LONG, [
        "Rate at which teeth are destroyed by plaque acid (TOM p92).",
        "Hadley 1933: lactobacillus count; high above 10,000 (TOM p92-93).",
        "Snyder: 24 hours high, 48 medium, 72 slight (TOM p93).",
        "Alban: softer medium, patient drools in; + to ++++ (TOM p94).",
        "S. mutans above 100,000 per mL: high (TOM p94)."
    ], "Snyder reads the hour of the color change, Alban reads its depth (TOM p93-94).", [
        _lq([("L", "Discuss caries activity tests."), ("S", "(a) Caries activity test (TB); (b) Snyder's test; (c) Lactobacillus count test; (d) Alban's test."), ("B", "(1) Uses of caries activity tests; (2) Indicator in Snyder's test; (3) MSB agar; (4) Interpretation of Alban's test; (5) Quebec counter.")],
            [("Caries activity", "Caries activity can be defined as the occurrence and rate at which teeth are destroyed by the acid produced by plaque bacteria or it can also be defined as the sum total of new carious lesions and the enlargement of existing carious cavities during the given time.", "TOM p92")]),
        _sec("2. Uses", """### Four Uses *(TOM p92)*
1. Need and extent of **preventive** measures.
2. Success of **therapeutic** measures.
3. Motivation in **diet and hygiene** programs.
4. Identify **high risk** groups and persons."""),
        _sec("3. Lactobacillus Count", """### Hadley, 1933 *(TOM p92-93)*
Colonies on **tomato peptone agar** or LBB agar.
1. Stimulated saliva **before breakfast**, chewing paraffin.
2. Shake; spread 1:10 and 1:100 dilutions.
3. **37 C, 3 to 4 days**; count in a **Quebec counter**; per mL of saliva.

| Count per mL | Activity |
| :--- | :--- |
| **Under 1,000** | Immune |
| **1,000 to 5,000** | Slight |
| **5,000 to 10,000** | Medium |
| **Over 10,000** | High |

**Drawback:** results take days; counting is tedious (the text also calls it quick and easy)."""),
        _sec("4. Snyder's Test", """### Acid Production *(TOM p93)*
Ability of salivary organisms to form acid from carbohydrate.
* **Medium:** bactopeptone 20 g, dextrose 20 g, sodium chloride 5 g, agar 16 g, **bromocresol green** 0.02 g.
* Add **0.2 cc** saliva; 37 C for **72 hours**.
* **Blue-green to yellow** at pH 5.4 to 3.8.

| Change in | Activity |
| :--- | :--- |
| **24 hours** | High |
| **48 hours** | Medium |
| **72 hours** | Slight |
| **None** | Immune |"""),
        _sec("5. Alban's Test", """### Modified Snyder *(TOM p93-94)*
Less agar (5 mL per tube), simple, cheap; recommended for all caries prone patients. **Softer medium** lets saliva and acid diffuse without melting; the patient **expectorates directly** into the tube.
1. Snyder agar **60 g in 1 liter** water; boil on low flame; do not scorch.
2. 5 mL per tube; autoclave **15 minutes**; cool; refrigerate.
3. Drool into **two tubes**; 37 C for **4 days**; read daily for color and depth.

| Score | Text *(TOM p94)* | Flow chart 5.1 *(TOM p93)* |
| :--- | :--- | :--- |
| **Negative** | No change | No change |
| **+** | Beginning, from the top down | One fourth |
| **++** | One half | One half |
| **+++** | Three fourths | Three fourths |
| **++++** | Total | Total (printed +++) |"""),
        _sec("6. Streptococcus Mutans Level", """### Mutans Count *(TOM p94)*
Sampled with tongue blades (tooth air dried for plaque). Culture on **MSB agar** (mitis salivarius bacitracin). More than **100,000 colonies per mL** saliva: high activity. (The flow chart prints "calories/mL".)"""),
        _sec("7. Viva Pearls & Must-Draw", """* **One day high, two days medium, three days slight** *(TOM p93)*."""),
    ], [
        _cmp("Snyder versus Alban (TOM p93-94)", "Point|Snyder|Alban", "Saliva|0.2 cc by pipette|Drooled directly", "Incubation|72 hours|4 days", "Reading|Time of change|Depth of change"),
        _cmp("Lactobacillus versus Mutans Count (TOM p92-94)", "Point|Lactobacillus|S. mutans", "Medium|Tomato peptone, LBB agar|MSB agar", "High|Over 10,000 per mL|Over 100,000 per mL"),
    ], "Four Alban tubes turning yellow from the top; Snyder clock 24, 48, 72 hours.", [
        "Define caries activity?|Occurrence and rate at which teeth are destroyed by plaque acid [TOM p92]", "Who introduced the lactobacillus test?|Hadley in 1933 [TOM p92]", "Its medium?|Tomato peptone agar or LBB agar [TOM p92]", "When is saliva collected?|Before breakfast [TOM p92]", "High lactobacillus count?|Over 10,000 per mL [TOM p93]", "Indicator in Snyder's test?|Bromocresol green [TOM p93]", "Color change?|Blue-green to yellow [TOM p93]", "Change in 24 hours?|High activity [TOM p93]", "Amount of saliva in Snyder's test?|0.2 cc [TOM p93]", "Main feature of Alban's test?|Softer medium with direct expectoration [TOM p94]", "Incubation of Alban's test?|4 days at 37 C [TOM p94]", "Alban ++?|Half the tube has changed color [TOM p94]", "Medium for S. mutans?|Mitis salivarius bacitracin agar [TOM p94]", "High S. mutans level?|More than 100,000 colonies per mL [TOM p94]"]),

    _topic("caries_tests_buffer_enzyme", "Caries Activity Tests: Buffer, Fosdick, Dewar, Swab, Reductase", _LONG, [
        "Buffer: acid needed to lower salivary pH; 0.45 mL limit (TOM p94).",
        "Fosdick: calcium dissolved from powdered enamel in 4 hours (TOM p94).",
        "Dewar: plaque on mitis salivarius agar, 72 hours (TOM p94).",
        "Swab: buccal swab in Snyder medium, 48 hours (TOM p94).",
        "Reductase: diazoresorcinol, blue to red, 15 minutes (TOM p94)."
    ], "Reductase is the fastest: the answer is in the tube in 15 minutes (TOM p94).", [
        _lq([("L", "Describe caries activity tests other than bacterial counts."), ("S", "(a) Buffer capacity test; (b) Fosdick test; (c) Reductase test; (d) Dewar test."), ("B", "(1) Low buffer capacity; (2) Diazoresorcinol; (3) Swab test; (4) Highly conductive; (5) Powdered enamel in caries testing.")]),
        _sec("2. Buffer Capacity", """### Technique *(TOM p94)*
1. **10 mL** stimulated saliva **under oil**, at least 1 hour after eating; measure 4 mL.
2. Adjust to **pH 7.0** with lactic acid or base, at room temperature.
3. Add lactic acid until **pH 6.0**; the amount used is the buffer capacity.

### Interpretation *(TOM p94)*
**Low:** less than **0.45 mL** of standard **hydrochloric acid** to reach **pH 5**. **High:** 0.45 mL or more.

(The technique uses lactic acid to pH 6, the interpretation hydrochloric acid to pH 5; kept as printed.)"""),
        _sec("3. Fosdick Calcium Dissolution", """### Technique *(TOM p94)*
1. **25 mL** gum stimulated saliva; analyze part for calcium.
2. Rest in an **8 inch** sterile tube with **0.1 g powdered human enamel**.
3. Seal, shake **4 hours** at body temperature; analyze again. If paraffin is used, add about 5 percent glucose.

**Meaning:** more enamel dissolved, higher salivary calcium, higher caries activity."""),
        _sec("4. Dewar and Swab", """### Dewar *(TOM p94)*
Plaque from the **gingival third of buccal surfaces**, in **Ringer's solution**; shake; streak on mitis salivarius agar; aerobic, 37 C, **72 hours**; count colonies in **10 fields**. Semi-quantitative screen for caries organisms including streptococci.

### Swab *(TOM p94)*
Swab the **buccal** surfaces; Snyder medium; **48 hours**; read the pH change."""),
        _sec("5. Reductase", """### Technique and Reading *(TOM p94-95)*
Activity of the salivary enzyme reductase. Saliva with **diazoresorcinol** turns blue; read at 30 seconds and 15 minutes.

| Change | Reading as printed |
| :--- | :--- |
| **Blue at 15 minutes** | Non-conductive |
| **Orchid at 15 minutes** | Slightly conductive |
| **Red at 15 minutes** | Moderately conductive |
| **Red at once** | Highly conductive |
| **Pink or white at once** | Extremely conductive |

(Conductive here means conducive to caries: extra note.)"""),
        _sec("6. Viva Pearls & Must-Draw", """* **Fosdick dissolves, Dewar cultures, reductase colors** *(TOM p94)*."""),
    ], [
        _cmp("Low versus High Buffer Capacity (TOM p94)", "Capacity|Acid needed|Caries risk (extra)", "Low|Under 0.45 mL|Higher", "High|0.45 mL or more|Lower"),
        _cmp("Dewar versus Swab (TOM p94)", "Point|Dewar|Swab", "Sample|Plaque, gingival third|Buccal surface swab", "Medium|Mitis salivarius|Snyder", "Time|72 hours|48 hours"),
    ], "Row of reductase tubes: blue, orchid, red, pink; tube with enamel powder being shaken.", [
        "Saliva needed for the buffer test?|10 mL, of which 4 mL is measured [TOM p94]", "Why under oil?|To protect it from air (extra); the text only says under oil [TOM p94]", "Low buffer capacity?|Less than 0.45 mL of acid to reach pH 5 [TOM p94]", "Fosdick test measures?|Calcium dissolved from powdered enamel [TOM p94]", "How long is the tube shaken?|4 hours [TOM p94]", "Weight of enamel?|0.1 g [TOM p94]", "Dewar sample site?|Gingival third of buccal tooth surfaces [TOM p94]", "Transport fluid in the Dewar test?|Ringer's solution [TOM p94]", "Medium of the swab test?|Snyder medium [TOM p94]", "Reagent in the reductase test?|Diazoresorcinol [TOM p94]", "Red after 15 minutes?|Moderately conductive [TOM p94]", "Pink or white at once?|Extremely conductive [TOM p95]", "Which test is read within 15 minutes?|Reductase test [TOM p94]"]),

    _topic("blood_collection_normal_values", "Collection of Blood and Normal Hematological Values", _LONG, [
        "Capillary: finger prick, wipe the first drop (TOM p95).",
        "Venous: antecubital vein, 20 gauge, tourniquet (TOM p95).",
        "Arterial: radial artery (TOM p95).",
        "Send venous blood within 1 to 2 hours (TOM p95).",
        "Hemoglobin: males 13 to 18, females 11.5 to 16.5 g/dL (TOM p95)."
    ], "Never squeeze the pricked finger: do not milk it for blood (TOM p95).", [
        _lq([("L", "Describe collection of blood and give normal hematological values."), ("S", "(a) Collection of venous blood; (b) Capillary blood specimen; (c) Normal hematological values."), ("B", "(1) Normal hemoglobin; (2) Normal platelet count; (3) Normal ESR; (4) Normal differential count; (5) Arterial specimen.")]),
        _sec("2. Capillary Blood", """### Finger Prick *(TOM p95)*
Convenient at the chairside; also ear lobe or ankle pad.
1. Rub the **palmar surface** of index or second finger with 70 percent alcohol; wipe the excess; let it evaporate.
2. Puncture rapidly with a lancet; **do not squeeze**.
3. Hand at waist level; **wipe the first drop**; take the next in a capillary tube or on a slide."""),
        _sec("3. Venous and Arterial Blood", """### Venipuncture *(TOM p95)*
Most laboratory tests; **antecubital vein**.
* **Equipment:** 10 to 20 mL sterile syringe with **20-gauge** needle, or vacutainer with adaptor and evacuated tubes; tourniquet or 20 inch soft rubber tube; alcohol and dry sponges.
1. Apply tourniquet; choose the vein.
2. 70 percent alcohol; air dry.
3. Insert, aspirate, **remove the tourniquet**.
4. Dry swab over the site, withdraw; patient bends the forearm and presses.
5. Sealed tube to the laboratory within **1 to 2 hours**.

**Arterial:** puncture of the **radial artery**."""),
        _sec("4. Normal Values", """### Table 5.1 *(TOM p95, read from the page image)*

| Test | Normal |
| :--- | :--- |
| **Hemoglobin** | Male 13 to 18, female 11.5 to 16.5 g/dL |
| **Red cells** | Male 4.5 to 6.5, female 3.8 to 5.8 million per mm<sup>3</sup> |
| **White cells** | 4,000 to 11,000 per mm<sup>3</sup> |
| **Platelets** | 1,50,000 to 4,50,000 per mm<sup>3</sup> |
| **Hematocrit** | Birth 54; male 42 to 50; female 36 to 45 percent |
| **MCV; MCH; MCHC** | 78 to 98 fl; 27 to 32 pg; 32 to 36 g/dL |
| **ESR under 50** | Male under 15, female under 20 mm/hr |
| **ESR over 50** | Male under 20, female under 30 mm/hr |
| **Reticulocytes** | 25 to 85 x 10<sup>9</sup>/L |
| **Bleeding time** | 1 to 6 minutes |
| **Clotting time** | Capillary 3 to 5; Lee and White 4 to 10 minutes |
| **Clot retraction** | Half the original mass in 1 hour |
| **Prothrombin; thrombin time** | 9 to 12; 12 to 14 seconds |
| **Fibrinogen** | 150 to 400 mg/dL |
| **PTTK (kaolin)** | Printed "35-35 seconds" (unsure) |

| White cell | Percent | Absolute, x 10<sup>9</sup>/L |
| :--- | :--- | :--- |
| **Neutrophil** | 50 to 77 | 2.0 to 7.5 |
| **Eosinophil** | 0 to 4 | 0.04 to 0.4 |
| **Basophil** | 0 to 2 | 0.01 to 0.1 |
| **Lymphocyte** | 20 to 47 | 1.5 to 4.0 |
| **Monocyte** | 0 to 9 | 0.2 to 0.8 |"""),
        _sec("5. Viva Pearls & Must-Draw", """* **Prick, wipe, take the second drop** *(TOM p95)*."""),
    ], [
        _cmp("Capillary versus Venous versus Arterial (TOM p95)", "Blood|Site|Use", "Capillary|Finger, ear lobe|Chairside", "Venous|Antecubital vein|Most laboratory tests", "Arterial|Radial artery|Arterial specimen"),
        _cmp("Male versus Female Values (TOM p95)", "Test|Male|Female", "Hemoglobin|13 to 18|11.5 to 16.5", "Hematocrit|42 to 50|36 to 45", "ESR under 50|Under 15|Under 20"),
    ], "Finger prick with the first drop wiped; arm with tourniquet and needle in the antecubital vein.", [
        "Surface of the finger pricked?|Palmar surface of index or second finger [TOM p95]", "Which drop is discarded?|The first [TOM p95]", "Vein commonly used?|Antecubital vein [TOM p95]", "Needle gauge?|20 [TOM p95]", "Delivery time to the laboratory?|1 to 2 hours [TOM p95]", "Artery used?|Radial [TOM p95]", "Normal hemoglobin in males?|13 to 18 g/dL [TOM p95]", "In females?|11.5 to 16.5 g/dL [TOM p95]", "Normal white cell count?|4,000 to 11,000 per cubic mm [TOM p95]", "Normal platelet count?|1,50,000 to 4,50,000 per cubic mm [TOM p95]", "Normal MCV?|78 to 98 fl [TOM p95]", "Normal neutrophils?|50 to 77 percent [TOM p95]", "Normal prothrombin time?|9 to 12 seconds [TOM p95]", "Normal bleeding time?|1 to 6 minutes [TOM p95]", "Hematocrit at birth?|54 [TOM p95]"]),

    _topic("red_cell_investigations", "Red Cell Investigations: Count, Indices, Hematocrit, Hemoglobin", _LONG, [
        "Count by hemocytometer or Coulter counter (TOM p95).",
        "MCH, MCHC, MCV from three measured values (TOM p96).",
        "Hematocrit: percent volume of packed red cells (TOM p96).",
        "12,500 rpm for 5 minutes (TOM p96).",
        "Drabkin: cyanmethemoglobin (TOM p97)."
    ], "Small and pale, large and normal, or normal and normal: the indices name the anemia (TOM p96).", [
        _lq([("L", "Discuss investigations of red blood cells."), ("S", "(a) Erythrocyte indices; (b) Hematocrit; (c) Estimation of hemoglobin; (d) Total erythrocyte count."), ("B", "(1) MCV formula; (2) MCHC formula; (3) Drabkin's solution; (4) Sahli's method; (5) Indices in macrocytic anemia.")],
            [("Hematocrit", "It is a measure of volume percent of packed red blood cells in whole blood.", "TOM p96"), ("MCH", "The hemoglobin content of erythrocyte is referred to as the mean corpuscular hemoglobin (MCH) expressed in picograms of hemoglobin per cell", "TOM p96"), ("MCHC", "The concentration of hemoglobin in the erythrocyte is referred to as the mean corpuscular hemoglobin concentration (MCHC)", "TOM p96"), ("MCV", "Average red cell volume referred to as the mean corpuscular volume (MCV) is expressed in cubic microns per cell.", "TOM p96")]),
        _sec("2. Total Erythrocyte Count", """### Method *(TOM p95-96)*
Cells per cubic mm; an indirect estimate of hemoglobin.
* **Chairside:** diluted blood in a calibrated glass chamber (**hemocytometer**).
* **Automated (Coulter counter):** blood diluted with modified Eagle's solution passes three narrow apertures with electrodes; each cell causes a **drop in voltage**; the three readings are averaged.

**Reduced** in some anemias; **raised** in polycythemia and dehydration."""),
        _sec("3. Indices", """### Formulas: Table 5.2 *(TOM p96, read from the page image)*

| Index | Formula |
| :--- | :--- |
| **MCH** | Hemoglobin (g/dL) / red cells (million per mm<sup>3</sup>) x **10** |
| **MCHC** | Hemoglobin (g/dL) / hematocrit x **100** |
| **MCV** | Hematocrit / red cells (million per mm<sup>3</sup>) x **10** |

**Worked example (extra):** hemoglobin 15, red cells 5, hematocrit 45: MCH 30 pg, MCHC 33.3 g/dL, MCV 90 fl.

### Anemias: Table 5.3 *(TOM p96)*

| Anemia | MCV | MCH | MCHC |
| :--- | :--- | :--- | :--- |
| **Microcytic hypochromic** | Low | Low | Low |
| **Macrocytic normochromic** | High | High | Normal |
| **Normocytic normochromic** | Normal | Normal | Normal |"""),
        _sec("4. Hematocrit", """### Indications *(TOM p96)*
Signs of anemia; blood loss with pallor of mucosa, palate, conjunctiva, nailbeds; fitness for **general anesthesia** or surgery; syncope, fatigue, glossitis, atrophy of papillae, recurrent gingivitis and stomatitis.

### Technique *(TOM p96)*
1. Two **heparinized** capillary tubes, three fourths full, no bubbles.
2. Seal the end away from the blood in a flame; do not heat the blood.
3. Cool; place opposite each other, **sealed ends outward**.
4. **12,500 rpm, 5 minutes.**
5. Read on the scale with a magnifier.

**Raised:** primary and secondary polycythemia, dehydration. **Reduced:** anemia *(TOM p97)*."""),
        _sec("5. Hemoglobin", """### Methods *(TOM p97)*
In g/dL; shows oxygen carrying capacity; needed for MCH and MCHC.
* **Photoelectric colorimeter:** stable colored product compared with a standard.
* **Drabkin's:** potassium cyanide, ferricyanide, sodium bicarbonate give **cyanmethemoglobin**.
* **Sahli's:** 0.1 N hydrogen chloride. **Oxyhemoglobin method:** 0.1 sodium carbonate.

**Raised:** printed "primary and secondary dehydration" (polycythemia is probably meant). **Reduced:** anemia."""),
        _sec("6. Viva Pearls & Must-Draw", """* **MCHC alone is multiplied by 100; the other two by 10** *(TOM p96)*."""),
    ], [
        _cmp("Microcytic versus Macrocytic (TOM p96)", "Index|Microcytic hypochromic|Macrocytic normochromic", "MCV|Low|High", "MCH|Low|High", "MCHC|Low|Normal"),
        _cmp("Drabkin versus Sahli (TOM p97)", "Method|Reagent", "Drabkin|Cyanide and ferricyanide", "Sahli|0.1 N hydrogen chloride"),
    ], "Capillary tube after centrifuging with packed cells and plasma; three red cells: small pale, normal, large.", [
        "Device for manual red cell count?|Hemocytometer [TOM p95]", "What signals a cell in the Coulter counter?|A drop in voltage at the aperture [TOM p95]", "Two causes of a raised count?|Polycythemia and dehydration [TOM p96]", "MCV formula?|Hematocrit over red cells in millions, times 10 [TOM p96]", "MCHC formula?|Hemoglobin over hematocrit, times 100 [TOM p96]", "MCH formula?|Hemoglobin over red cells in millions, times 10 [TOM p96]", "Indices in microcytic hypochromic anemia?|All three decreased [TOM p96]", "MCHC in macrocytic anemia?|Normal [TOM p96]", "Define hematocrit?|Volume percent of packed red cells in whole blood [TOM p96]", "Centrifuge speed and time?|12,500 rpm for 5 minutes [TOM p96]", "Which way do sealed ends point?|Outward [TOM p96]", "Product in Drabkin's method?|Cyanmethemoglobin [TOM p97]", "Acid in Sahli's method?|0.1 N hydrogen chloride [TOM p97]", "Why is hematocrit needed before general anesthesia?|To judge tolerance of anesthesia or surgery [TOM p96]"]),

    _topic("white_cells_platelets", "White Cell and Platelet Counts", _LONG, [
        "Leukocytosis: infection, leukemia, trauma, exercise (TOM p97).",
        "Leukopenia: aplastic anemia, viral infection, drugs (TOM p97).",
        "Differential: count 100 to 200 cells, Wright's stain (TOM p97).",
        "Eosinophils: parasites and allergy (TOM p98).",
        "Aplastic anemia lowers four white cells and platelets (TOM p98)."
    ], "A normal total can hide an abnormal mix: always ask for the differential (reason TOM p97).", [
        _lq([("L", "Discuss white blood cell count and its interpretation."), ("S", "(a) Differential leukocyte count; (b) Causes of leukopenia; (c) Causes of thrombocytopenia; (d) Eosinophilia."), ("B", "(1) Wright's stain; (2) Neutrophilia; (3) Causes of leukocytosis; (4) Megakaryocyte; (5) Thrombocytosis.")]),
        _sec("2. Total White Cell Count", """### Use and Method *(TOM p97)*
Index of systemic infection; rules out **leukemia** and **malignant neutropenia**. Hemocytometer or automated counter; red cells are lysed with dilute **acetic acid**.

### Table 5.4 *(TOM p97)*

| Leukocytosis | Leukopenia |
| :--- | :--- |
| Acute and chronic infection | Aplastic anemia |
| Leukemia | Influenza, measles, respiratory tract infection |
| Polycythemia | Catarrhal jaundice |
| Trauma | Early leukemia |
| Exercise, fear, pain | Marrow depression by drugs |
| After general anesthesia | Drug and chemical toxicity, shock |"""),
        _sec("3. Differential Count", """### Method *(TOM p97)*
Air dried smear; **Wright's** or another Romanovsky stain; **100 to 200 cells** per slide, in fields chosen to correct uneven spread.

### Table 5.5 *(TOM p98)*

| Cell | Increased | Decreased |
| :--- | :--- | :--- |
| **Neutrophil** | Pregnancy, exercise, infection, inflammation, neoplasm, severe hemorrhage, hemolysis, erythroblastosis fetalis, drugs and poisons such as corticosteroids | Aplastic anemia, cyclic and malignant neutropenia, drug myelosuppression, early leukemia |
| **Lymphocyte** | Lymphocytic leukemia, mumps, German measles, whooping cough, chronic infection, convalescence | Aplastic anemia, "myelogenous anemia" (as printed) |
| **Monocyte** | Hodgkin's disease, "monocytic anemia" (as printed), malaria, kala-azar, subacute bacterial endocarditis, tuberculosis | Aplastic anemia, acute leukemia |
| **Eosinophil** | Parasites, allergy, drug reaction, dermatoses (pemphigus, pemphigoid, atrophic dermatitis), scarlet fever | Immune defect, acute stress, ACTH injection, typhoid, aplastic anemia |
| **Basophil** | Chronic myelogenous leukemia, polycythemia, myelofibrosis | None listed |

(In the two printed "anemia" entries, leukemia is probably meant.)"""),
        _sec("4. Platelets", """### Facts *(TOM p97)*
**2 to 5 micrometer** particles from the cytoplasm of **megakaryocytes** in red marrow. Small and sticky, so a smear count has a large error. Special hemocytometer with **phase contrast**, or autoanalyzer.

### Table 5.6 *(TOM p98)*

| Thrombocytosis | Thrombocytopenia |
| :--- | :--- |
| Chronic myelocytic leukemia | Thrombocytopenic purpura |
| Polycythemia vera | Immune reaction |
| Hemolytic anemia | Transfusion |
| Trauma | Aplastic anemia |"""),
        _sec("5. Viva Pearls & Must-Draw", """* **Bacteria: neutrophil. Chronic: lymphocyte. Worm: eosinophil** *(TOM p98)*."""),
    ], [
        _cmp("Leukocytosis versus Leukopenia (TOM p97)", "Point|Leukocytosis|Leukopenia", "Infection|Acute and chronic|Influenza, measles", "Marrow|Leukemia|Aplastic anemia, early leukemia"),
        _cmp("Eosinophilia versus Eosinopenia (TOM p98)", "Point|Raised|Reduced", "Causes|Parasite, allergy, pemphigus|Stress, ACTH, typhoid"),
    ], "Five white cells in a row with one classic disease under each; platelets budding from a megakaryocyte.", [
        "Two diseases ruled out by a total count?|Leukemia and malignant neutropenia [TOM p97]", "What lyses the red cells?|Dilute acetic acid [TOM p97]", "Three physiological causes of leukocytosis?|Exercise, fear and pain [TOM p97]", "Three infections with leukopenia?|Influenza, measles and respiratory tract infection [TOM p97]", "Stain for the differential count?|Wright's stain [TOM p97]", "How many cells are counted?|100 to 200 [TOM p97]", "Neutrophils rise in?|Infection, inflammation, pregnancy and exercise [TOM p98]", "Lymphocytes rise in?|Whooping cough, mumps and chronic infection [TOM p98]", "Monocytes rise in?|Malaria, tuberculosis and endocarditis [TOM p98]", "Eosinophils rise in?|Parasitic infection and allergy [TOM p98]", "Basophils rise in?|Chronic myelogenous leukemia and polycythemia [TOM p98]", "Origin of platelets?|Megakaryocytes of red bone marrow [TOM p97]", "Size of platelets?|2 to 5 micrometers [TOM p97]", "Two causes of thrombocytopenia?|Purpura and aplastic anemia [TOM p98]"]),

    _topic("bleeding_clotting_tests", "Bleeding Time, Capillary Fragility and Clotting Time", _LONG, [
        "Bleeding time: time for the hemostatic plug (TOM p97).",
        "Cuff 40 mm, lancet, filter paper every 30 seconds (TOM p97-98).",
        "Tourniquet: midway between systolic and diastolic, 5 minutes (TOM p99).",
        "Positive: definite new petechiae below the cuff (TOM p99).",
        "Clotting time: table 4 to 10, text 10 to 25 minutes (TOM p95, p99)."
    ], "Petechiae only in the mouth may be denture trauma; the tourniquet test tells (TOM p98).", [
        _lq([("L", "Describe tests for bleeding disorders in the dental office."), ("S", "(a) Bleeding time; (b) Rumpel Leede test; (c) Clotting time."), ("B", "(1) Positive tourniquet test; (2) Causes of prolonged clotting time; (3) Cuff pressure in bleeding time; (4) Petechia versus pressure; (5) Tourniquet test and scurvy.")],
            [("Bleeding time", "It measures the time required for hemostatic plug to form.", "TOM p97"), ("Capillary fragility test", "It is the test of the ability of superficial capillaries of the skin of the forearm and hand to withstand an increased intraluminal pressure and a certain degree of hypoxia.", "TOM p98")]),
        _sec("2. Bleeding Time", """### Technique *(TOM p97-98)*
Screens a patient with prolonged bleeding after past surgery.
1. Seat the patient, arm supported. Cuff on the upper arm at **40 mm**.
2. Palmar forearm, halfway between elbow and wrist, free of veins; alcohol; air dry.
3. Tense the skin; puncture with the lancet pressed firmly; start the watch.
4. Touch **filter paper** to the drop every **30 seconds** until it stops.
5. Clean with 70 percent alcohol.

### Interpretation *(TOM p98)*
Abnormal: fault of **capillaries** (structure, contraction) or of **platelets** (number, function). The text adds that lack of any clotting factor may raise it *(TOM p97)*. A result of 5 minutes does not mean that every wound stops in 5 minutes: it depends on the wound, vessel caliber, tissue damage, blood pressure and response to the type of anesthesia."""),
        _sec("3. Capillary Fragility", """### Indications *(TOM p98)*
Tourniquet or **Rumpel Leede** test: suspected platelet disorder; **petechiae** of mouth or skin (commonest indication); screening for **scurvy**.

### Technique *(TOM p98-99)*
1. Explain: longer than a blood pressure reading, numb or painful for a while.
2. Mark any existing petechiae with ink. A petechia does **not fade** under a glass slide.
3. Record blood pressure; deflate to zero.
4. Inflate **midway between systolic and diastolic** for **5 minutes**. No vigorous movement (lactate, pain).
5. Remove; exercise the arm.

**Positive:** unequivocal petechiae distal to the cuff. **Negative:** only one or two, or doubtful; repeat if needed."""),
        _sec("4. Clotting Time", """### Technique *(TOM p99)*
1 mL (printed "millimeter") venous blood in each of **four dry tubes** in a water bath. Tilt the first every **30 seconds** until blood stops flowing; then the next, and so on. Result: average of the **last three tubes**.

**Normal:** text **10 to 25 minutes** *(TOM p99)*; Table 5.1: capillary 3 to 5, Lee and White 4 to 10 minutes *(TOM p95)*. **Answer: 4 to 10 minutes, Lee and White.**

**Prolonged:** stage II and stage IV disorders, cirrhosis, hemophilia A and B, factor XI deficiency, hypofibrinogenemia, heparin, dicumarol."""),
        _sec("5. Viva Pearls & Must-Draw", """* **Bleeding time asks the platelet and the vessel, clotting time asks the factors** *(TOM p98-99)*."""),
    ], [
        _cmp("Bleeding Time versus Clotting Time (TOM p95-99)", "Point|Bleeding time|Clotting time", "Tests|Capillaries, platelets|Clotting factors", "Normal|1 to 6 minutes|4 to 10, or 10 to 25 minutes", "Raised in|Platelet disorder|Hemophilia, heparin"),
        _cmp("Cuff in Two Tests (TOM p97-99)", "Test|Pressure", "Bleeding time|40 mm", "Tourniquet|Midway between systolic and diastolic"),
    ], "Forearm with cuff at 40 mm and lancet, filter paper with shrinking drops; second arm with petechiae below the cuff.", [
        "What does bleeding time measure?|Time for the hemostatic plug to form [TOM p97]", "Cuff pressure?|40 mm [TOM p97]", "How often is filter paper touched?|Every 30 seconds [TOM p98]", "Two causes of abnormal bleeding time?|Capillary fault and platelet fault [TOM p98]", "Other names of the capillary fragility test?|Tourniquet test and Rumpel Leede test [TOM p98]", "Cuff pressure in it?|Halfway between systolic and diastolic [TOM p99]", "Duration?|5 minutes [TOM p99]", "Commonest indication?|Petechiae in the mouth or on the skin [TOM p98]", "Vitamin deficiency screened by it?|Scurvy [TOM p98]", "How is a petechia proved?|It does not fade under a glass slide [TOM p99]", "What is a positive test?|Unequivocal new petechiae distal to the cuff [TOM p99]", "How many tubes for clotting time?|Four [TOM p99]", "Which tubes give the result?|Average of the last three [TOM p99]", "Four causes of prolonged clotting time?|Hemophilia, cirrhosis, heparin and dicumarol [TOM p99]"]),

    _topic("esr_special_hematology", "ESR and Special Hematological Tests", _LONG, [
        "ESR follows chronic infection and collagen disease (TOM p99).",
        "Westergren: vertical tube, read at 1 hour (TOM p99).",
        "PT tests the prothrombin complex (TOM p99).",
        "Schilling: below 5 percent excreted in pernicious anemia (TOM p99-100).",
        "Platelets survive 8 to 9 days (TOM p100)."
    ], "Iron stores empty before anemia shows: serum iron and TIBC find it first (TOM p100).", [
        _lq([("L", "Discuss special hematological investigations."), ("S", "(a) Schilling test (TB); (b) Erythrocyte sedimentation rate; (c) Bone marrow aspiration; (d) Prothrombin time."), ("B", "(1) Westergren method; (2) Partial thromboplastin time; (3) TIBC; (4) Platelet survival time; (5) Marrow biopsy.")],
            [("ESR", "It is a measure of the rate at which RBCs sediment in a tube of plasma.", "TOM p99"), ("Partial thromboplastin time", "It is the time, in seconds, that is required for a clot to form in a sample of oxalated plasma, to which a partial thromboplastin reagent and calcium chloride is added", "TOM p99"), ("Prothrombin time", "It is the time in seconds that is required for fibrin threads to form in citrated or oxalated plasma, where known amount of tissue thromboplastin and calcium is added.", "TOM p99")]),
        _sec("2. ESR", """### Use *(TOM p99)*
Follows chronic infection (**tuberculosis, osteomyelitis**) and disease with altered globulins: collagen disease, nephritis, rheumatic fever, dysproteinemia.

**Mechanism:** change in plasma or the red cell surface, or in plasma protein, makes red cells **aggregate**.

**Westergren:** graduated tube of **oxalated** blood, absolutely **vertical**; read every 10 minutes and at the end of **1 hour**."""),
        _sec("3. Coagulation", """### PTT and PT *(TOM p99)*
* **Partial thromboplastin time:** partial thromboplastin and calcium chloride are added.
* **Prothrombin time:** tissue thromboplastin and calcium are in excess, so delay means a fault of the **prothrombin complex** or very severe **fibrinogen** deficiency."""),
        _sec("4. Schilling Test and Iron", """### Schilling Test *(TOM p99-100)*
Ability to **absorb** oral vitamin B12, in megaloblastic macrocytic anemia.
1. Oral radioactive B12 labeled with **cobalt 60**.
2. Unlabeled B12 **intramuscularly** as a **flushing dose**.
3. Measure the label in **24 hour urine**.

| Person | Excreted |
| :--- | :--- |
| **Normal** | 8 to 25 percent |
| **Pernicious anemia** | Under 5 percent |

### Serum Iron and TIBC *(TOM p100)*
Iron deficiency is the commonest cause of anemia, which appears only after stores are empty. **Serum iron:** iron bound to **transferrin**. **TIBC:** total iron that plasma transferrin can bind in vitro."""),
        _sec("5. Marrow and Platelet Survival", """### Marrow *(TOM p100)*
* **Aspiration:** anemia, leukemia, multiple myeloma, metastasis. Large bore needle through a trochar into the **iliac crest or sternum**; smear; Wright's stain.
* **Biopsy:** spatial relation and degree of hyperplasia or hypoplasia.

### Platelet Survival *(TOM p100)*
In thrombocytopenic purpura. Platelets labeled with **chromium 51** are injected; samples over days. Normal **8 to 9 days**: time to fall to 10 percent of the peak."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Mouth hot, muscle cold, then read the urine: Schilling** *(TOM p99-100)*."""),
    ], [
        _cmp("PT versus PTT (TOM p99)", "Test|Reagent added", "PT|Tissue thromboplastin and calcium", "PTT|Partial thromboplastin and calcium chloride"),
        _cmp("Marrow Aspiration versus Biopsy (TOM p100)", "Test|Shows", "Aspiration|Immature cells", "Biopsy|Arrangement, hyperplasia, hypoplasia"),
    ], "Vertical Westergren tube at 0 and 60 minutes; Schilling path: capsule, stomach, injection, urine jar.", [
        "Define ESR?|Rate at which red cells sediment in a tube of plasma [TOM p99]", "Method of ESR in the text?|Westergren [TOM p99]", "Two infections followed by ESR?|Tuberculosis and osteomyelitis [TOM p99]", "Why does ESR rise?|Red cells aggregate [TOM p99]", "Position of the tube?|Absolutely vertical [TOM p99]", "Prolonged PT suggests?|Abnormal prothrombin complex or severe fibrinogen deficiency [TOM p99]", "What does the Schilling test measure?|Absorption of oral vitamin B12 [TOM p99]", "Label used?|Cobalt 60 [TOM p99]", "Why give unlabeled B12 by injection?|Flushing dose to drive the label into urine [TOM p100]", "Result in pernicious anemia?|Less than 5 percent excreted [TOM p100]", "Normal excretion?|8 to 25 percent [TOM p100]", "What is TIBC?|Total iron that plasma transferrin can bind [TOM p100]", "Two sites of marrow aspiration?|Iliac crest and sternum [TOM p100]", "Label for platelets?|Chromium 51 [TOM p100]", "Normal platelet survival?|8 to 9 days [TOM p100]"]),

    _topic("diabetes_detection", "Detection of Diabetes Mellitus", _LONG, [
        "Four dental reasons to detect it (TOM p100).",
        "Suspect: weight loss, thirst, boils, periodontal abscess (TOM p100).",
        "Best office screen: 2 hour postprandial, 75 g carbohydrate (TOM p101).",
        "Above 140 mg/dL at 2 hours: abnormal (TOM p101).",
        "Renal threshold 160 to 180 mg/dL (TOM p101)."
    ], "Clean urine does not clear the patient: a raised renal threshold hides the sugar (TOM p101).", [
        _lq([("L", "Discuss investigations for diabetes mellitus and its importance in dentistry."), ("S", "(a) Oral glucose tolerance test; (b) Postprandial blood glucose; (c) Urine glucose; (d) Indications of testing for diabetes."), ("B", "(1) Renal threshold; (2) Renal glycosuria; (3) Preservative for glucose sample; (4) Fasting glucose; (5) Oral disease in diabetes.")]),
        _sec("2. Importance and Indications", """### In Dentistry *(TOM p100)*
Insidious; permanent cardiovascular, renal, cerebral, optic damage.
1. **Periodontal therapy** gives a poorer response.
2. **Slow healing;** necrosis, secondary infection.
3. **Oral disease:** thrush, denture sore mouth.
4. **Acute oral infection** has greater systemic effects.

### Whom to Test *(TOM p100)*
* Weight loss with adequate diet, thirst, frequent urination, repeated boils, skin infection, periodontal abscess, severe bone loss.
* Suspicion without typical signs. **Family history.**
* Known diabetic not under care and unwilling to see a physician."""),
        _sec("3. Urine and Blood Glucose", """### Tests *(TOM p101)*

| Test | Points |
| :--- | :--- |
| **Urine strip** (Tes-Tape, Clinistix, Chemstrip) | Most **convenient**; mild diabetes may be missed; **false positive** in renal glycosuria |
| **Fasting blood glucose** | Hospital screening; hard to ensure in outpatients; may faint |
| **2 hour postprandial** | After **75 g** carbohydrate; more sensitive; **best screen for the dentist** |
| **Oral glucose tolerance** | Definitive; when fasting glucose is not constantly raised |

Blood glucose is the most accurate method.

### Postprandial Technique *(TOM p101)*
1. Breakfast at 8 am: fruit juice, cereal with 2 teaspoons sugar, milk, tea or coffee with sugar, anything else. Afternoon test: lunch at 1 pm with sandwich, cake or pie, sweet drink.
2. Finger prick; wipe the first drop; cover the whole reagent area for exactly **1 minute**.
3. Wash off with a sharp stream of water; compare with the chart at once. A color between two blocks is printed as "inappropriate".
4. Test urine from the same time."""),
        _sec("4. Reading", """### Values *(TOM p101)*

| State | Glucose, mg/dL |
| :--- | :--- |
| **Normal fasting** | About 70 to 110 (Table 5.7: 65 to 104 *(TOM p100)*) |
| **Normal after a meal** | Rises to about 160; back within 2 hours |
| **Moderate diabetes** | Fasting may reach 200 |
| **Abnormal at 2 hours** | Above **140** |
| **Renal threshold** | **160 to 180** |

A raised threshold in **kidney disease** gives a **false negative** urine test. Diagnosis only by a physician after history, examination and tests."""),
        _sec("5. Oral Glucose Tolerance Test", """### Method *(TOM p101-102)*
Separates diabetes from other hyperglycemia such as hyperthyroidism. Fasting plasma glucose of **140 or more** counts as raised in the text (current criterion is 126 mg/dL: extra).
1. **Healthy, ambulatory** patient, no interfering drugs.
2. Three days of free diet, over **150 g** carbohydrate daily, normal activity.
3. Morning; fast **10 to 16 hours**; water allowed; stay seated, **no smoking**.
4. Fasting sample.
5. **50 to 100 g** glucose, not over 25 g/dL, within **5 minutes**. Zero time is the start of the drink.
6. Samples every **30 minutes for 2 hours**: five in all.
7. **Sodium fluoride** stops glycolysis, **potassium oxalate** stops clotting; separate within 4 hours."""),
        _sec("6. Viva Pearls & Must-Draw", """* **75 g, 2 hours, 140** *(TOM p101)*."""),
    ], [
        _cmp("Renal Glycosuria versus Raised Threshold (TOM p101)", "State|Blood glucose|Urine test", "Renal glycosuria|Normal|False positive", "Kidney disease with high threshold|High|False negative"),
        _cmp("Fasting versus Postprandial Test (TOM p101)", "Point|Fasting|Postprandial", "Setting|Hospital|Dental office", "Sensitivity|Less|More"),
    ], "Two glucose curves over 2 hours, normal and diabetic, with the 140 mark and the renal threshold band.", [
        "Four dental reasons to detect diabetes?|Poor periodontal response, slow healing, oral disease and severe infection [TOM p100]", "Two oral diseases linked with it?|Thrush and denture sore mouth [TOM p100]", "Oral signs for suspicion?|Periodontal abscesses and severe bone loss [TOM p100]", "Best screening test for a dentist?|2 hour postprandial blood glucose [TOM p101]", "Carbohydrate in the meal?|75 g [TOM p101]", "Abnormal value at 2 hours?|Above 140 mg/dL [TOM p101]", "Normal renal threshold?|160 to 180 mg/dL [TOM p101]", "Cause of false positive urine sugar?|Renal glycosuria [TOM p101]", "Cause of false negative?|Raised renal threshold in kidney disease [TOM p101]", "Fasting before the tolerance test?|10 to 16 hours [TOM p101-102]", "Glucose dose?|50 to 100 g [TOM p101]", "How many samples?|Five [TOM p102]", "Role of sodium fluoride?|Inhibits glycolysis [TOM p102]", "Role of potassium oxalate?|Prevents clotting [TOM p102]", "When is zero time?|At the beginning of the drink [TOM p102]"]),

    _topic("blood_chemistry", "Blood Chemistry", _LONG, [
        "Calcium and phosphorus vary inversely; product 30 to 40 (TOM p102).",
        "Tetany below 7 mg/dL calcium (TOM p102).",
        "Alkaline phosphatase: osteoblast activity (TOM p102).",
        "Gout: uric acid 8 to 15 mg/dL (TOM p102).",
        "Jaundice shows above 2 to 3 mg/dL bilirubin (TOM p102)."
    ], "High calcium with low phosphorus: think of the parathyroid before you scrape out a giant cell lesion (values TOM p102; advice extra).", [
        _lq([("L", "Discuss the biochemical investigations of importance in dentistry."), ("S", "(a) Serum calcium and phosphorus; (b) Serum alkaline phosphatase; (c) Serum uric acid; (d) Serum protein electrophoresis."), ("B", "(1) Chvostek's sign; (2) Serum bilirubin in jaundice; (3) Biochemistry in hyperparathyroidism; (4) Normal creatinine; (5) Thyroid function test.")]),
        _sec("2. Normal Values", """### Table 5.7 *(TOM p100)*

| Test (serum) | Normal |
| :--- | :--- |
| **Amylase** | 25 to 125 U/L |
| **Bilirubin, total** | 0.18 to 0.94 mg/dL |
| **Cholesterol** | 180 to 200 mg/dL; mild 200 to 250; moderate 250 to 300; severe over 300 |
| **Urate** | Male 2.0 to 7.0; female 2.0 to 6.0 mg/dL |
| **Calcium** | 8.6 to 10.6 mg/dL |
| **Chloride; sodium** | 98 to 106; 136 to 146 mEq/L |
| **Magnesium** | 1.7 to 2.43 mEq/L |
| **Creatinine** | Male 0.9 to 1.3; female 0.7 to 1.1 mg/dL |
| **Urea nitrogen** | 8 to 18 mg/dL |
| **Folate** | Serum 5 to 25; erythrocyte 166 to 640 (unit printed mg/mL) |
| **Glucose** | Fasting serum 65 to 104; whole blood 60 to 90; postprandial under 140 mg/dL |
| **Iron** | Male 60 to 180; female 40 to 170 micrograms/dL |
| **Iron binding capacity; saturation** | 250 to 400 micrograms/dL; 20 to 55 percent |
| **Acid phosphatase** | 0.8 to 1.5 mmol/L (as printed) |
| **Alkaline phosphatase** | 39 to 117 U/L |
| **Protein; albumin; globulin** | 6.2 to 7.7; 3.5 to 5.0; 2.3 to 3.5 g/dL (globulin printed mg/dL) |
| **Triglyceride** | Under 186 mg/dL |
| **TSH; T4; T3** | 0.2 to 4.5 mU/L; 9 to 21 pmol/L; 0.9 to 2.4 nmol/L |"""),
        _sec("3. Calcium, Phosphorus, Alkaline Phosphatase", """### Calcium and Phosphorus *(TOM p102)*
**Order when you suspect:** Paget's disease, fibrous dysplasia, hyperparathyroidism, osteoporosis, multiple myeloma, osteogenic sarcoma, metastasis.

They vary **inversely** (phosphorus 2 to 5 mg/dL). **Product** 30 to 40 in adults, up to 50 to 60 in growing children. Calcium under **7 mg/dL** (hypoparathyroidism): **tetany**, positive **Chvostek's sign**.

### Alkaline Phosphatase *(TOM p102)*
Mostly from **osteoblasts**; also obstructive liver disease, liver malignancy or abscess, amyloid disease, leukemia, sarcoidosis. May be high in **lytic** lesions too, from remodeling around them.

### Table 5.8 *(TOM p102; the column heads are misprinted, so calcium, phosphorus and alkaline phosphatase are read in that order)*

| Disease | Calcium | Phosphorus | Alkaline phosphatase |
| :--- | :--- | :--- | :--- |
| **Normal** | 8.8 to 10.5 mg/dL | 2 to 5 mg/dL | 1 to 4 Bodansky units |
| **Rickets** | Usually normal, except in tetany | Low | 20 to 40 times normal |
| **Osteomalacia** | Low | Low | Little if any change |
| **Hyperparathyroidism** | Marked rise | Usually low | 2 to 50 times normal |
| **Paget's disease** | Usually normal | Usually normal | Occasionally raised (as printed) |
| **Osteogenesis imperfecta** | Usually normal | Usually normal | Usually normal |
| **Solitary bone cyst** | Normal | Normal | Normal |
| **Bone metastasis** | May be raised | Normal | Normal or slightly raised |
| **Tetany** | 7 mg/dL or less | Normal or raised | Normal |"""),
        _sec("4. Other Tests", """### Serum Tests *(TOM p102)*

| Test | Points |
| :--- | :--- |
| **Uric acid** | End product of **purine** (nucleoprotein). Text: male 4 to 8.5, female 2.8 to 7.5 mg/dL. Raised in leukemia, lymphoma, anemia, lobar pneumonia. **Gout: 8 to 15.** Useful in TMJ disease with **tophi** on face or ears |
| **Albumin, globulin** | Part of the routine profile |
| **Protein electrophoresis** | Suspected **multiple myeloma** or SLE; radiolucent jaw defect. Low voltage current moves proteins at different rates on paper or gel; bands are measured |
| **Bilirubin** | From red cells broken down after **120 days**. Text range 0.1 to 0.8; jaundice seen above **2 to 3 mg/dL**. May mean hepatitis: infection hazard |
| **Thyroid** | Radioisotope uptake, or T3 and T4 by protein displacement or **radioimmunoassay**. Estrogen raises binding sites, so T4 rises |"""),
        _sec("5. Viva Pearls & Must-Draw", """* **Hyperparathyroidism: calcium up, phosphorus down, phosphatase up** *(TOM p102)*."""),
    ], [
        _cmp("Rickets versus Osteomalacia (TOM p102)", "Test|Rickets|Osteomalacia", "Calcium|Usually normal|Low", "Phosphorus|Low|Low", "Alkaline phosphatase|20 to 40 times|Little change"),
        _cmp("Hyperparathyroidism versus Tetany (TOM p102)", "Test|Hyperparathyroidism|Tetany", "Calcium|High|7 mg/dL or less", "Phosphorus|Usually low|Normal or raised"),
    ], "Seesaw of calcium and phosphorus; four disease columns with up and down arrows.", [
        "Relation of calcium to phosphorus?|Inverse [TOM p102]", "Product in normal adults?|30 to 40 [TOM p102]", "In growing children?|Up to 50 to 60 [TOM p102]", "Calcium level at which tetany appears?|Below 7 mg/dL [TOM p102]", "Sign of tetany named?|Chvostek's sign [TOM p102]", "Main source of alkaline phosphatase?|Osteoblasts [TOM p102]", "Calcium and phosphorus in hyperparathyroidism?|Calcium high, phosphorus usually low [TOM p102]", "Alkaline phosphatase in rickets?|20 to 40 times normal [TOM p102]", "Uric acid in gout?|8 to 15 mg/dL [TOM p102]", "Uric acid comes from?|Purines of nucleoprotein [TOM p102]", "Test for suspected multiple myeloma?|Serum protein electrophoresis [TOM p102]", "Bilirubin at which jaundice is evident?|Above 2 to 3 mg/dL [TOM p102]", "Effect of estrogen on T4?|Raises it by more binding sites [TOM p102]", "Normal serum creatinine in males?|0.9 to 1.3 mg/dL [TOM p100]", "Normal sodium?|136 to 146 mEq/L [TOM p100]"]),

    _topic("radiological_investigations", "Radiological Investigations", _SHORT, [
        "Intraoral projection is the backbone (TOM p102).",
        "Periapical: whole tooth and periapical area (TOM p102).",
        "Bitewing: crowns and alveolar crests (TOM p103).",
        "Occlusal: wider area than a periapical film (TOM p102).",
        "Special: OPG, sialography, CT, MRI, ultrasound (TOM p103-104)."
    ], "Ask one question of each film: apex, periapical; crest and contact, bitewing; a large lesion, occlusal (uses TOM p102-103).", [
        _lq([("L", "Enumerate the radiological investigations used in dentistry."), ("S", "(a) Intraoral projections; (b) Extraoral projections; (c) Special radiological examinations."), ("B", "(1) Bitewing radiograph; (2) Occlusal radiograph; (3) Water's view; (4) Sialography; (5) OPG.")]),
        _sec("2. Intraoral", """### Three Films *(TOM p102-103)*

| Film | Shows |
| :--- | :--- |
| **Periapical** | All the tooth, surrounding bone, mainly the **periapical area** |
| **Occlusal** | More teeth and bone than a periapical film |
| **Bitewing** | Only **crowns** and adjacent **alveolar crests** |"""),
        _sec("3. Extraoral and Special", """### Extraoral *(TOM p103)*
Posteroanterior skull, lateral oblique body and ramus of mandible, lateral skull, **reverse Towne's**, TMJ radiography, **submentovertex**. **Water's view** for maxillary sinus disorder (figure).

### Special *(TOM p103-104)*
Cephalometric, **sialography**, OPG, ultrasound, MRI, computed tomography, digital radiography, radionuclide imaging.

The techniques are covered in the radiology topics of this portal, from the DMR Reference."""),
        _sec("4. Viva Pearls & Must-Draw", """* **Apex: periapical. Crest: bitewing. Sinus: Water's** *(TOM p102-103)*."""),
    ], [
        _cmp("Periapical versus Bitewing (TOM p102-103)", "Film|Shows", "Periapical|Crown, root and apex", "Bitewing|Crowns and alveolar crests"),
        _cmp("Intraoral versus Extraoral (TOM p102-103)", "Group|Examples", "Intraoral|Periapical, occlusal, bitewing", "Extraoral|Lateral oblique, reverse Towne's, submentovertex"),
    ], "Two molars with three frames: periapical round the whole tooth, bitewing round the crowns, occlusal round the arch.", [
        "Backbone of dental radiography?|Intraoral projection [TOM p102]", "Three intraoral films?|Periapical, occlusal and bitewing [TOM p102-103]", "What does a periapical film show best?|Periapical area [TOM p102]", "What does a bitewing show?|Crowns and adjacent alveolar crests [TOM p103]", "Which intraoral film covers a larger area?|Occlusal [TOM p102]", "Four extraoral views?|Posteroanterior skull, lateral oblique, reverse Towne's and submentovertex [TOM p103]", "View for the maxillary sinus?|Water's view [TOM p103]", "View named for the TMJ?|TMJ radiography [TOM p103]", "Special examination of a salivary gland by contrast?|Sialography [TOM p103]", "Three cross-sectional or non x-ray methods listed?|CT, MRI and ultrasound [TOM p103]", "Imaging with isotopes?|Radionuclide imaging [TOM p104]", "Full form of OPG?|Orthopantomograph (extra); listed as OPG [TOM p103]"]),
]
