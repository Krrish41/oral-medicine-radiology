# -*- coding: utf-8 -*-
"""
TOM Reference Chapter 50 (Controversial Diseases and Terminologies, PDF p1031-1038).
Every fact carries its PDF page. The chapter prints no questions, so all questions here are predicted.
The book's own view on renaming is given as the book's view; where it differs from common use this is marked as extra.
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


_CAT = "Oral Medicine: Miscellaneous"
_PRED = "### Likely Questions (Predicted - No Past University Papers in Workspace)"
_BOOK = "### Likely Questions (The Textbook's Own Questions, TOM p1038, Marked TB; Others Predicted)"
_VIEW = "View the vector diagram in the **Diagrams & Spotters** tab."
_KIND = {"L": "Long Essay (15 Marks)", "S": "Short Notes (5 Marks each)", "B": "Brief Answers (2 Marks each)"}


def _lq(asked, defs=()):
    """First section: likely questions, then exact definitions as (name, quote, reference)."""
    head = _BOOK if any("(TB" in t for _, t in asked) else _PRED
    s = head + "\n" + "\n".join(f"* **{_KIND[k]}:** {t}" for k, t in asked)
    if defs:
        s += "\n\n### Say It Word for Word\n" + "\n".join(f'* **{n}:** "{q}" *({r})*' for n, q, r in defs)
    return _sec("Likely Exam Questions & Definitions", s)


def _topic(tid, title, badge, points, pearl, sections, comparisons, must_draw, viva):
    sections[-1]["content"] += f"\n\n**Must-draw:** {must_draw} " + _VIEW
    words = sum(len(s["content"].split()) for s in sections)
    return {
        "id": "om_m50_" + tid, "title": title, "badge": badge, "category": _CAT,
        "reading_time": f"{max(5, round(words / 90))} min read",
        "key_points": points, "clinical_pearl": pearl,
        "sections": [_sec(f"{i}. {s['title']}", s["content"]) for i, s in enumerate(sections, 1)],
        "comparisons": comparisons, "must_draw": must_draw, "viva_questions": _vq(*viva),
    }


_LONG, _SHORT = "15-Mark Essay Model", "Short Essay Model"

CHAPTERS = [

    _topic("overview", "Old Names and New Names: the Whole List", _LONG, [
        "Names change when they are inaccurate or misleading (TOM p1031).",
        "Primordial cyst is now odontogenic keratocyst (TOM p1032-1033).",
        "Globulomaxillary and median mandibular cysts are no longer entities (TOM p1032-1034).",
        "Histiocytosis X is Langerhans cell histiocytosis (TOM p1038).",
        "Neurilemmoma is schwannoma; granular cell myoblastoma is granular cell tumor (TOM p1038)."
    ], "Give the new name first and the old name in brackets (advice added; reason for one name TOM p1031).", [
        _lq([("L", "Discuss the controversial diseases and terminologies in oral medicine."), ("S", "(a) Need for changing disease names; (b) Discarded developmental cysts; (c) Discarded names of tumors; (d) Cysts that are not true cysts."), ("B", "(1) New name of primordial cyst; (2) New name of neurilemmoma; (3) New name of traumatic bone cyst; (4) New name of true cementoma; (5) New name of histiocytosis X.")],
            [("Why names are changed", "In dentistry, there are many terminologies for diseases which were used earlier are now discarded or had given new names because they were inaccurate or misleading.", "TOM p1031")]),
        _sec("The Whole List", """### Old Name, New Name, Reason *(TOM p1031-1038)*

| Old name | Now | Why |
| :--- | :--- | :--- |
| **Bowen's disease** | **Carcinoma in situ** | Same histology *(p1031-1032)* |
| **Leontiasis ossea** | Name the bone disease | A sign, not a disease *(p1032)* |
| **Primordial cyst** | **Odontogenic keratocyst** | Same lesion *(p1033)* |
| **Globulomaxillary cyst** | Radicular, lateral periodontal or keratocyst | No epithelium trapped *(p1034)* |
| **Median mandibular cyst** | Lateral periodontal or keratocyst | No fusion of epithelium *(p1034)* |
| **Median palatine cyst** | Posterior extension of the **nasopalatine cyst** | *(p1035)* |
| **Adenomatoid odontogenic tumor** | Adenomatoid odontogenic **cyst** (book's view) | Grows from a cyst lining *(p1036)* |
| **Cementoma** | **Periapical cemento-osseous dysplasia** | Disorganized product *(p1036)* |
| **True cementoma** | **Cementoblastoma** | Neoplasm of cementoblasts *(p1036)* |
| **Gigantiform cementoma** | **Ossifying fibroma** | Mature ossification *(p1036)* |
| **Reparative giant cell granuloma** | **Central giant cell tumor** | Destructive, not a granuloma *(p1037)* |
| **Aneurysmal bone cyst** | Central giant cell tumor (book's view) | No aneurysm, no lining *(p1037-1038)* |
| **Granular cell myoblastoma** | **Granular cell tumor** | Neural, not muscle *(p1038)* |
| **Eagle syndrome** | Part of **DISH** (book's view) | Ossification, not calcification *(p1038)* |
| **Hand-Schuller-Christian, Letterer-Siwe, eosinophilic granuloma, histiocytosis X** | **Langerhans cell histiocytosis** | Cell identified *(p1038)* |
| **Traumatic bone cyst** | **Idiopathic bone cavity** | No epithelium, often no trauma *(p1038)* |
| **Neurilemmoma** | **Schwannoma** | Only Schwann cells grow *(p1038)* |"""),
        _sec("Why It Matters", """### The Book's Reason *(TOM p1031)*
One accurate, descriptive term should replace many names that hide the true nature of the disease. Old names are still used in many parts of the world, so know both."""),
        _sec("Viva Pearls & Must-Draw", """* **Extra:** adenomatoid odontogenic **tumor**, aneurysmal bone cyst and Eagle syndrome are still the usual names in current classifications. Say "this book prefers" when you use the new ones."""),
    ], [
        _cmp("Cyst by Name, Not a Cyst (TOM p1037-1038)", "Point|Aneurysmal bone cyst|Traumatic bone cyst", "Lining|None|None", "Content|Blood spaces|Empty"),
        _cmp("Developmental Theory versus Present View (TOM p1032-1035)", "Point|Old theory|Present view", "Globulomaxillary|Trapped epithelium|Odontogenic", "Median mandibular|Trapped epithelium|Odontogenic", "Median palatine|Separate cyst|Nasopalatine cyst"),
    ], "Two-column list of old and new names joined by arrows, in three groups: cysts, tumors, others.", [
        "New name of primordial cyst?|Odontogenic keratocyst [TOM p1033]", "New name of traumatic bone cyst?|Idiopathic bone cavity [TOM p1038]", "New name of neurilemmoma?|Schwannoma [TOM p1038]", "New name of histiocytosis X?|Langerhans cell histiocytosis [TOM p1038]", "New name of true cementoma?|Cementoblastoma [TOM p1036]", "New name of cementoma?|Periapical cemento-osseous dysplasia [TOM p1036]", "New name of gigantiform cementoma in this book?|Ossifying fibroma [TOM p1036]", "New name of granular cell myoblastoma?|Granular cell tumor [TOM p1038]", "Bowen's disease is the same as what?|Carcinoma in situ [TOM p1031]", "New view of the median palatine cyst?|Posterior extension of the nasopalatine cyst [TOM p1035]", "Name preferred for reparative giant cell granuloma?|Central giant cell tumor [TOM p1037]", "Eagle syndrome is placed under which syndrome?|DISH [TOM p1038]", "Two reasons for renaming diseases?|Old names are inaccurate or misleading [TOM p1031]"]),

    _topic("bowen_leontiasis", "Bowen's Disease and Leontiasis Ossea", _LONG, [
        "Bowen: intraepidermoid carcinoma; may invade over years (TOM p1031).",
        "Causes: sun and arsenic (TOM p1031).",
        "Scale removed: granular surface, no bleeding (TOM p1031).",
        "Leontiasis ossea: a sign of fibrous dysplasia or Paget's disease (TOM p1032).",
        "Mandible looks like the letter W (TOM p1032)."
    ], "Red patch in an older man that will not heal: biopsy it (erythroplakia form TOM p1031; advice added).", [
        _lq([("S", "(a) Bowen's disease; (b) Leontiasis ossea; (c) Radiographic features of leontiasis ossea."), ("L", "Describe leontiasis ossea: causes, types, clinical and radiographic features."), ("B", "(1) Etiology of Bowen's disease; (2) Oral forms of Bowen's disease; (3) W appearance; (4) Three types of leontiasis ossea; (5) Cause of blindness.")],
            [("Bowen's disease", "Actually it is localized 'intraepidermoid carcinoma' that may progress to invasive carcinoma over many years, which is characterized by progressive scaly or crusted plaque-like lesion.", "TOM p1031"),
             ("Leontiasis ossea", "Leontiasis Ossea, also known as leontiasis or lion face, is a rare medical condition, characterized by an overgrowth of the facial and cranial bones.", "TOM p1032")]),
        _sec("Bowen's Disease", """### Features *(TOM p1031-1032)*
Bowen, **1912**: two cases of precancerous skin lesion, chronic atypical epithelial proliferation. Named by **Darier, 1914** (Bowen's precancerous dermatosis).

| Point | Details |
| :--- | :--- |
| **Cause** | **Sun; arsenic** by mouth |
| **Who** | Older, more in males |
| **Where** | Genital mucosa; **oral: erythroplakia, leukoplakia**, red lesion; skin |
| **Look** | Slowly enlarging red patch; scaly, then white or yellowish |
| **Sign** | **Scale off: granular, no bleeding** |
| **Histology** | Disorganized growth, large **hyperchromatic** nuclei, multinucleated cells |

**Discarded:** same picture as **carcinoma in situ**."""),
        _sec("Leontiasis Ossea", """### Causes and Types *(TOM p1032)*
* Leonine look first described in **leprosy**; **Virchow** added "ossea".
* **Fibrous dysplasia, Paget's disease** (most); hyperparathyroidism, renal osteodystrophy; metaphyseal, diaphyseal dysplasia; periostitis; osteitis fibrosa.

| Type | Course |
| :--- | :--- |
| **Early childhood** | Fast; **stops** when growth ends, does not regress |
| **Young adult** | Goes on after growth; may be gross |
| **Adult** | Slow and relentless |

### Clinical *(TOM p1032)*
Bilateral enlargement: maxilla, mandible, malar, then frontal, ethmoid, sphenoid, temporal. **Orbit narrow: proptosis, blindness** (optic nerve). Nasal passage narrow: hard to breathe.

### Radiographic *(TOM p1032)*
* Thick, dense bone, often symmetrical; marrow spaces narrow.
* **Mandible: letter W**: lower border drops below premolars and molars, incisor part unchanged.
* **Cumulus cloud** surface.
* Frontal bone over the orbits; thick nasal bone, septum may or may not be involved; skull base granular or dense and structureless.
* A large mass may project from the mandible on one side and the opposite paranasal region.
* Some patients have one-sided or partial deformity, or thick bones **without** a leonine face.

**Discarded:** it takes much imagination to see the lion."""),
        _sec("Viva Pearls & Must-Draw", """* **Two leonine faces:** leprosy is soft tissue, leontiasis ossea is bone *(names TOM p1032; contrast added)*."""),
    ], [
        _cmp("Leonine Face in Leprosy and in Bone Disease (TOM p1032)", "Point|Leprosy|Leontiasis ossea", "Tissue|Skin nodules (extra)|Bone", "Radiograph|No thick bone (extra)|Thick dense bone"),
        _cmp("Bowen's Disease versus Psoriasis (TOM p1031)", "Point|Bowen's disease|Psoriasis", "Scale removed|No bleeding|Pinpoint bleeding (extra)", "Risk|Invasive carcinoma|None (extra)"),
    ], "Epithelium full of dark nuclei above an intact basement membrane; mandible from the front with lower border like a W.", [
        "What is Bowen's disease?|Localized intraepidermoid carcinoma [TOM p1031]", "Two causes of Bowen's disease?|Sun exposure and arsenic [TOM p1031]", "Who gave the name Bowen's disease?|Darier, 1914 [TOM p1031]", "Oral forms of Bowen's disease?|Erythroplakia, leukoplakia or a red lesion [TOM p1031]", "What is seen when the scale is removed?|A granular surface without bleeding [TOM p1031]", "Nuclei in Bowen's disease?|Large and hyperchromatic [TOM p1031]", "Is leontiasis ossea a disease?|No, it is a sign of other diseases [TOM p1032]", "Two main causes of leontiasis ossea?|Fibrous dysplasia and Paget's disease [TOM p1032]", "Who added the word ossea?|Virchow [TOM p1032]", "Which type stops with growth?|Early childhood type [TOM p1032]", "Shape of the mandible on a radiograph?|Letter W [TOM p1032]", "Surface appearance of the bony projection?|Cumulus cloud [TOM p1032]", "Why may the patient go blind?|Compression of the optic nerve or eyeball [TOM p1032]"]),

    _topic("primordial_globulomaxillary", "Primordial Cyst and Globulomaxillary Cyst", _LONG, [
        "Primordial cyst takes the place of a tooth (TOM p1032).",
        "Third molar area and ramus; 10 to 30 years (TOM p1032).",
        "Globulomaxillary: pear-shaped, between lateral incisor and canine (TOM p1033).",
        "Adjacent teeth are usually vital, roots diverge (TOM p1033).",
        "Today: keratocyst, radicular or lateral periodontal cyst (TOM p1033-1034)."
    ], "Pear between lateral and canine: test the lateral incisor first (nonvital means radicular cyst, TOM p1034).", [
        _lq([("L", "Describe the globulomaxillary cyst: theories, clinical and radiographic features, differential diagnosis and present status."), ("S", "(a) Primordial cyst; (b) Globulomaxillary cyst; (c) Controversy on fissural cysts."), ("B", "(1) Origin of primordial cyst; (2) Aspirate of primordial cyst; (3) Premaxilla-maxillary cyst; (4) Shape of globulomaxillary cyst; (5) Why the term was discarded.")],
            [("Primordial cyst", "It originates when cystic changes take place in the stellate reticulum of the tooth germ before any calcified enamel or dentin has been formed.", "TOM p1032"),
             ("Globulomaxillary cyst (old view)", "It was considered to be an inclusion or developmental cyst that arises from entrapped non-odontogenic epithelium in globulomaxillary suture which occurs at the junction of globular portion of the medial nasal process and maxillary process.", "TOM p1033")]),
        _sec("Primordial Cyst", """### Features *(TOM p1032-1033)*

| Point | Details |
| :--- | :--- |
| **Origin** | **Stellate reticulum** before hard tissue; supernumerary tooth germ; dental lamina |
| **Frequency** | 5 to 6 percent of odontogenic cysts |
| **Who** | **10 to 30 years**, may persist later; sexes equal |
| **Where** | **Ramus and third molar** area; retained deciduous tooth |
| **Symptoms** | Painless; replaces marrow before expanding; pain if infected |
| **Aspirate** | **Thick, granular, yellowish** |
| **Radiograph** | Well defined, hyperostotic border; unilocular or scalloped; roots deflected, rarely resorbed; **a tooth is missing**; smaller in the maxilla |

**Now:** odontogenic keratocyst."""),
        _sec("Globulomaxillary Cyst", """### The Argument *(TOM p1033-1034)*
* **For (1960s):** a classic fissural cyst; epithelium trapped between globular and maxillary processes, active after the teens; "recent" work again shows fusion.
* **Against (Christ):** the maxilla forms by **merging of growth centers**, so nothing is trapped.
* **Book's end:** term **discarded**; the cyst is radicular (nonvital lateral incisor), keratocyst or adenomatoid odontogenic cyst; also lateral periodontal cyst.
* Other names: intra-alveolar; **premaxilla-maxillary** (Ferenczy).

### Features *(TOM p1033)*

| Point | Details |
| :--- | :--- |
| **Site** | Upper **lateral incisor and canine** |
| **Symptoms** | None; pain if infected |
| **Teeth** | **Vital**; roots diverge, contact point moves incisally |
| **Swelling** | Buccal, mucosa normal; crepitus; fluctuant when the cortex is eroded; if infected, mimics a **lateral periodontal abscess** |
| **Aspirate** | **Amber** fluid |
| **Radiograph** | **Pear or tear**, narrow end to the crest; up to 3 to 4 cm; lamina dura intact; sometimes resorption; may push the nasal floor or antrum |"""),
        _sec("Differential Diagnosis", """### Nine Lesions *(TOM p1034)*

| Lesion | Difference |
| :--- | :--- |
| **Lateral periodontal cyst** | Dome, **lower** lateral to premolar, older |
| **Lateral dentigerous cyst** | Around a **crown** |
| **Primordial cyst** | Lower posterior |
| **Giant cell granuloma** | Anterior mandible, multilocular |
| **Traumatic bone cyst** | Round; **dry aspiration** |
| **Adenomatoid tumor** | Unerupted tooth, opaque foci |
| **Surgical defect** | History |
| **Myxoma** | Mandible, honeycomb |
| **Incisive fossa** | Normal |"""),
        _sec("Viva Pearls & Must-Draw", """* **Inverted pear:** the stalk points to the alveolar crest *(TOM p1033)*."""),
    ], [
        _cmp("Primordial versus Dentigerous Cyst (TOM p1032, p1034)", "Point|Primordial|Dentigerous", "Tooth|Missing|Unerupted, present", "Relation|In place of a tooth|Around the crown"),
        _cmp("Globulomaxillary versus Lateral Periodontal Cyst (TOM p1033-1034)", "Point|Globulomaxillary|Lateral periodontal", "Site|Upper lateral and canine|Lower lateral to premolar", "Shape|Pear|Dome"),
        _cmp("Globulomaxillary versus Radicular Cyst (TOM p1033-1034)", "Point|Globulomaxillary|Radicular", "Tooth|Vital|Nonvital"),
    ], "Upper lateral incisor and canine with diverging roots and a pear-shaped cyst; beside it a ramus cyst where the third molar is missing.", [
        "Origin of the primordial cyst?|Stellate reticulum of the enamel organ before hard tissue forms [TOM p1032]", "Commonest site of the primordial cyst?|Ramus and third molar area [TOM p1032]", "Aspirate of a primordial cyst?|Thick granular yellowish material [TOM p1032]", "Radiographic clue to a primordial cyst?|A tooth is missing [TOM p1033]", "Share among odontogenic cysts?|5 to 6 percent [TOM p1032]", "Site of the globulomaxillary cyst?|Between upper lateral incisor and canine [TOM p1033]", "Its shape?|Pear or tear drop [TOM p1033]", "Direction of the small end?|Toward the alveolar crest [TOM p1033]", "Are the adjacent teeth vital?|Usually yes [TOM p1033]", "Aspirate of the globulomaxillary cyst?|Amber fluid [TOM p1033]", "Who disputed its existence?|Christ [TOM p1033]", "Why was the term discarded?|Embryology shows no epithelium trapped there [TOM p1034]", "What does a nonvital lateral incisor suggest?|Radicular cyst [TOM p1034]", "Name suggested by Ferenczy?|Premaxilla-maxillary cyst [TOM p1033]"]),

    _topic("median_cysts", "Median Mandibular and Median Palatine Cysts", _LONG, [
        "Median mandibular: midline of the lower jaw; doubtful entity (TOM p1034).",
        "The mandible is one bilobed mass: no fusion, no trapped epithelium (TOM p1034).",
        "Median palatine: midline behind the premaxilla (TOM p1034).",
        "Teeth are vital in both; amber fluid from the palate (TOM p1034).",
        "Now: posterior extension of the incisive canal cyst (TOM p1034-1035)."
    ], "Midline palatal swelling with vital teeth and amber fluid is a cyst; pus with a dead tooth is an abscess (TOM p1034-1035).", [
        _lq([("S", "(a) Median mandibular cyst; (b) Median palatine cyst; (c) Differential diagnosis of midline palatal swelling."), ("L", "Describe the median cysts of the jaws and their present status."), ("B", "(1) Theory of the median mandibular cyst; (2) Site of the median palatine cyst; (3) Aspirate; (4) Vitality of teeth; (5) Why each was discarded.")],
            [("Median mandibular cyst", "The median mandibular developmental cyst is an extremely rare lesion occurring in the midline of the mandible. It is of questionable existence.", "TOM p1034"),
             ("Median palatine cyst", "It is rare fissural cyst that developed due to entrapment of epithelium in line of fusion of lateral palatal shelves of maxilla.", "TOM p1034")]),
        _sec("Two Cysts Compared", """### Features *(TOM p1034)*

| Point | Median mandibular | Median palatine |
| :--- | :--- | :--- |
| **Site** | Lower central incisors, inferior part | Midline of hard palate, **behind the premaxilla** |
| **Symptoms** | None; found by chance | Midline swelling behind the papilla; pain in some |
| **Signs** | Rarely expands | Fluctuant, not tender, normal mucosa; may perforate, rarely expands; moves **up** if the nasal floor is eroded |
| **Teeth** | Vital, roots diverge, lamina dura intact | Vital, may diverge |
| **Aspirate** | | **Amber** |
| **Radiograph** | Unilocular, round or oval, sometimes seems multilocular | Behind the incisive canal, premolar-molar area; hyperostotic; septum image crosses it |
| **Now** | Lateral periodontal cyst or keratocyst | **Posterior extension of the nasopalatine cyst** |"""),
        _sec("Why the Mandibular Cyst Is Rejected", """### Embryology *(TOM p1034)*
Old theory: remnants trapped in the median mandibular fissure when the two arches fuse. The mandible grows as a **single bilobed mass of mesenchyme with a central isthmus**. No epithelial processes fuse, so nothing can be trapped."""),
        _sec("Differential Diagnosis of the Palatine Cyst", """### Five Lesions *(TOM p1034-1035)*

| Lesion | Difference |
| :--- | :--- |
| **Radicular cyst** | Nonvital tooth, lamina dura lost |
| **Palatal abscess** | **Pus**, nonvital tooth |
| **Incisive canal cyst** | Above the papilla |
| **Mucous retention** | **Lateral**; clear sticky fluid |
| **Salivary tumor** | **Lateral** |"""),
        _sec("Viva Pearls & Must-Draw", """* **Midline or lateral?** This one question separates cyst from salivary tumor *(TOM p1035)*."""),
    ], [
        _cmp("Median Palatine versus Incisive Canal Cyst (TOM p1034-1035)", "Point|Median palatine|Incisive canal", "Site|Behind the papilla|At the papilla", "View|Present view: one lesion|Same lesion, anterior"),
        _cmp("Cyst versus Abscess of the Palate (TOM p1034-1035)", "Point|Cyst|Abscess", "Fluid|Amber|Pus", "Teeth|Vital|Nonvital"),
    ], "Palate from below: papilla, incisive canal cyst, midline cyst behind it, lateral salivary tumor; beside it lower incisors with a midline cyst.", [
        "Site of the median mandibular cyst?|Midline of the mandible at the central incisors [TOM p1034]", "Why can it not be fissural?|No epithelial processes fuse in the mandible [TOM p1034]", "How does the mandible develop?|As one bilobed mesenchymal mass with a central isthmus [TOM p1034]", "Its present status?|Variant of lateral periodontal cyst or keratocyst [TOM p1034]", "Are the lower incisors vital?|Yes [TOM p1034]", "Site of the median palatine cyst?|Midline of the hard palate behind the premaxilla [TOM p1034]", "Old theory of its origin?|Epithelium trapped between the palatal shelves [TOM p1034]", "Aspirate of the median palatine cyst?|Amber fluid [TOM p1034]", "Its present status?|Posterior extension of the nasopalatine cyst [TOM p1035]", "How does a palatal abscess differ?|Yields pus and has a nonvital tooth [TOM p1035]", "How does a retention phenomenon differ?|It lies laterally and yields clear sticky fluid [TOM p1035]", "Where are palatal salivary tumors?|Lateral, not in the midline [TOM p1035]"]),

    _topic("aot", "Adenomatoid Odontogenic Tumor (Cyst)", _LONG, [
        "3 percent of odontogenic tumors; average age 16 (TOM p1035).",
        "Females 2 to 1; maxilla; canine area (TOM p1035).",
        "Surrounds the whole tooth, beyond the cementoenamel junction (TOM p1035).",
        "Small pebbles or snowflakes at the periphery (TOM p1035-1036).",
        "This book prefers adenomatoid odontogenic cyst (TOM p1036)."
    ], "Radiolucency that goes past the neck of an impacted upper canine in a teenage girl: think of this tumor (features TOM p1035; wording added).", [
        _lq([("L", "Describe the adenomatoid odontogenic tumor with its differential diagnosis."), ("S", "(a) Adenomatoid odontogenic tumor; (b) Why adenomatoid odontogenic tumor is called a cyst; (c) Types of adenomatoid odontogenic tumor."), ("B", "(1) Age, sex and site; (2) Follicular type; (3) Target appearance; (4) Difference from dentigerous cyst; (5) Other names.")],
            [("Adenomatoid odontogenic tumor", "A well circumscribed lesion derived from odontogenic epithelium that usually occurs around the crowns of unerupted anterior teeth of young patients and consists of epithelium in swirls and ductal patterns interspersed with spherical calcifications.", "TOM p1035"),
             ("Adenomatoid odontogenic tumor (nature)", "It is tumor of odontogenic epithelium with a duct-like structure and varying degrees of inductive changes in the connective tissue.", "TOM p1035")]),
        _sec("Names, Origin and Types", """### Background *(TOM p1035)*
* **Adenoameloblastoma** (German and Tiecke, 1950), ameloblastic adenomatoid tumor.
* From **dental epithelium**: cells look like ameloblasts.
* Developmental outgrowth; may be partly cystic, or solid masses in the wall of a large cyst.
* **Types:** peripheral, central; **follicular** (with embedded tooth), **extrafollicular** (without)."""),
        _sec("Clinical and Radiographic Features", """### Features *(TOM p1035)*

| Point | Details |
| :--- | :--- |
| **Age** | 5 to 50; **70 percent in the 2nd decade**, mean 16 |
| **Sex** | Female **2:1** |
| **Site** | **Anterior maxilla, canine**; rarely gingiva |
| **Clinical** | Slow painless swelling, asymmetry, **missing tooth**; expands, does not invade; may fluctuate |
| **Attachment** | Capsule fixed to the tooth like a dentigerous cyst |
| **Radiograph** | Unilocular, sclerotic border, mixed; **extends beyond the cementoenamel junction** |
| **Foci** | **Small pebbles**, more at the periphery with age |
| **Target** | Dense center in a lucent halo |
| **Effects** | Roots separated, tooth displaced, eruption blocked, cortex expanded, resorption |"""),
        _sec("Differential Diagnosis", """### Six Lesions *(TOM p1035-1036)*

| Lesion | Difference |
| :--- | :--- |
| **Dentigerous cyst** | 2nd to 4th decade, posterior; only around the **crown** |
| **Ameloblastoma** | Older, posterior, **multilocular** |
| **Ameloblastic fibroma** | Premolar-molar, multilocular |
| **Ameloblastic fibro-odontoma** | Multilocular; enamel and dentin opacities |
| **Calcifying odontogenic cyst** | Older; lower premolar |
| **Fibroma, myxoma** | **Tennis racquet** pattern |"""),
        _sec("Tumor or Cyst?", """### The Book's Argument *(TOM p1036)*
* The proliferation **grows from a cyst lining** and fills the lumen.
* The calcified material is **dentinoid**, induced by root sheath epithelium.

*Extra: current classifications keep the name adenomatoid odontogenic tumor.*"""),
        _sec("Viva Pearls & Must-Draw", """* **Two-thirds tumor** (memory aid, extra): two thirds in maxilla, in females, with impacted canine."""),
    ], [
        _cmp("Adenomatoid Tumor versus Dentigerous Cyst (TOM p1035-1036)", "Point|Adenomatoid tumor|Dentigerous cyst", "Surrounds|Crown and part of root|Crown only", "Site|Anterior|Posterior", "Opacities|Pebbles|None (extra)"),
        _cmp("Follicular versus Extrafollicular (TOM p1035)", "Point|Follicular|Extrafollicular", "Embedded tooth|Yes|No"),
    ], "Impacted upper canine inside a round radiolucency reaching down its root, with small dots at the edge; beside it a dentigerous cyst ending at the neck.", [
        "Old name of adenomatoid odontogenic tumor?|Adenoameloblastoma [TOM p1035]", "Average age?|16 years [TOM p1035]", "Sex ratio?|Females 2 to males 1 [TOM p1035]", "Commonest site?|Anterior maxilla, canine region [TOM p1035]", "Share of odontogenic tumors?|3 percent [TOM p1035]", "What is the follicular type?|One associated with an embedded tooth [TOM p1035]", "How far does the radiolucency extend?|Beyond the cementoenamel junction [TOM p1035]", "What do the opacities look like?|Small pebbles or snowflakes [TOM p1035-1036]", "What is the target appearance?|Dense center within a radiolucent halo [TOM p1035]", "Is it invasive?|No, it expands [TOM p1035]", "Nature of the calcified material?|Dentinoid [TOM p1036]", "Why does the book call it a cyst?|The growth arises from a cyst lining and fills the lumen [TOM p1036]", "Pattern of myxoma in the differential diagnosis?|Tennis racquet [TOM p1036]"]),

    _topic("cementomas", "Cementoma, True Cementoma and Gigantiform Cementoma", _SHORT, [
        "Cementoma is now periapical cemento-osseous dysplasia (TOM p1036).",
        "True cementoma is cementoblastoma, a neoplasm (TOM p1036).",
        "Gigantiform cementoma is grouped with ossifying fibroma (TOM p1036).",
        "Lower first molar; under 25 years; tooth vital (TOM p1036).",
        "Opaque mass, dark line, thin white line (TOM p1036)."
    ], "Test vitality before you open a tooth for a periapical opacity: here it is alive (vital TOM p1036; advice added).", [
        _lq([("S", "(a) Cementoma; (b) True cementoma; (c) Gigantiform cementoma."), ("L", "Discuss the cementomas and their present names."), ("B", "(1) Tooth most affected; (2) Radiographic layers; (3) Vitality; (4) New name of true cementoma; (5) New name of gigantiform cementoma.")],
            [("Cementoma", "It is a true neoplasm of functional cementoblasts, which forms large masses of cementum or cementum-like tissue on the tooth root.", "TOM p1036"),
             ("Cementoblastoma", "slow growing neoplastic proliferation of cementoblasts", "TOM p1036")]),
        _sec("Features", """### Cementoma *(TOM p1036)*

| Point | Details |
| :--- | :--- |
| **Age, sex** | Under **25**, no sex preference |
| **Site** | Mandible **3 times** maxilla; **lower first molar**, then second and third |
| **Tooth** | **Vital**; pain in some |
| **Signs** | Slow, expands the plates; periapical cementomas are **multiple** |
| **Radiograph** | **Opaque center, dark capsule line, thin white cortical line** |"""),
        _sec("New Names", """### Three Changes *(TOM p1036)*

| Old | New | Reason |
| :--- | :--- | :--- |
| **Cementoma** | Periapical cemento-osseous dysplasia | Disorganized product of the **bone, ligament, cementum** complex |
| **True cementoma** | Cementoblastoma | Slow **neoplasm** of cementoblasts, premolar and molar roots |
| **Gigantiform cementoma** | Ossifying fibroma | Large, round, opaque; mature ossification |"""),
        _sec("Viva Pearls & Must-Draw", """* **Site tells them apart:** dysplasia at lower incisors of middle-aged women, cementoblastoma fused to a lower first molar root in the young *(first part extra; second TOM p1036)*."""),
    ], [
        _cmp("Cemento-osseous Dysplasia versus Cementoblastoma (TOM p1036)", "Point|Dysplasia|Cementoblastoma", "Nature|Disorganized reaction|Neoplasm", "Number|Often multiple|Single (extra)", "Tooth|Lower incisors (extra)|Premolar, molar"),
    ], "Lower first molar with a round opaque mass on its root, dark halo and thin white rim.", [
        "New name of cementoma?|Periapical cemento-osseous dysplasia [TOM p1036]", "New name of true cementoma?|Cementoblastoma [TOM p1036]", "Gigantiform cementoma is now considered what?|Large ossifying fibroma [TOM p1036]", "Tooth most often affected?|Mandibular first molar [TOM p1036]", "Usual age?|Under 25 years [TOM p1036]", "Jaw ratio?|Mandible three times the maxilla [TOM p1036]", "Is the tooth vital?|Yes, unless involved by chance [TOM p1036]", "Three layers on the radiograph?|Opaque center, dark line and thin white line [TOM p1036]", "What is the dark line?|The fibrous capsule [TOM p1036]", "Which cementomas are multiple?|Periapical [TOM p1036]", "Origin of the dysplasia?|Bone, periodontal membrane and cementum complex [TOM p1036]", "Nature of cementoblastoma?|Slow growing neoplasm of cementoblasts [TOM p1036]"]),

    _topic("giant_cell", "Reparative Giant Cell Granuloma and Aneurysmal Bone Cyst", _LONG, [
        "Giant cell granuloma: under 20, anterior to the first molar (TOM p1036).",
        "It destroys rather than repairs, and is not a granuloma (TOM p1037).",
        "Aneurysmal bone cyst: no aneurysm and no cyst lining (TOM p1037).",
        "90 percent under 30; mandibular molar region; females (TOM p1037).",
        "Soap bubble, ballooned cortex, blood on aspiration (TOM p1037)."
    ], "Rapid swelling, blood wells up, no pulse and no bruit: aneurysmal bone cyst. With bruit: hemangioma (TOM p1037).", [
        _lq([("L", "Describe the aneurysmal bone cyst: pathogenesis, clinical and radiographic features and differential diagnosis."), ("S", "(a) Reparative giant cell granuloma; (b) Pathogenesis of aneurysmal bone cyst; (c) Soap bubble appearance; (d) Aneurysmal bone cyst: why the name is wrong."), ("B", "(1) Who described it; (2) Age; (3) Egg shell crackling; (4) Difference from hemangioma; (5) New name in this book.")],
            [("Aneurysmal bone cyst", "It is an uncommon hemorrhagic lesion of the bone which is rarely seen in the jaw.", "TOM p1037"),
             ("Nature of aneurysmal bone cyst", "It represents an exaggerated localized proliferative response of the vascular tissue.", "TOM p1037")]),
        _sec("Reparative Giant Cell Granuloma", """### Features *(TOM p1036-1037)*
* **Under 20**; **anterior to the first permanent molar**; usually single; may regress.
* More than one lesion can occur. From a small spot to most of the bone; **margin unclear, no cortex**; plates destroyed but periosteum lays a thin, wavy cover; jaw expanded.
* **Now central giant cell tumor:** the process is **destructive**, not reparative; it is a proliferative reaction, **not a granuloma**."""),
        _sec("Aneurysmal Bone Cyst: Pathogenesis", """### Three Views *(TOM p1037)*
Jaffe and Lichtenstein, **1942**. Tumor-like **reactive** lesion.

1. **Altered hemodynamics:** venous pressure rises, vessels dilate, bone resorbs with giant cells; osteoid and new bone follow.
2. **Repair of a hematoma** that **keeps its link with the vessel**, so blood wells up. In giant cell granuloma the link is lost.
3. **Biesecker:** a primary lesion makes an **arteriovenous fistula**; secondary to non-osteogenic fibroma, osteoblastoma, hemangioma."""),
        _sec("Aneurysmal Bone Cyst: Features", """### Clinical *(TOM p1037)*

| Point | Details |
| :--- | :--- |
| **Who** | **90 percent under 30**, females |
| **Site** | **Mandibular molar** region |
| **History** | Trauma, recent tooth displacement |
| **Swelling** | Firm, painful, **rapid**; trismus if near the joint |
| **Signs** | Teeth tilted but **vital**; bleeding; **egg shell crackling; no pulse, no bruit** |

### Radiographic *(TOM p1037)*
Expansile radiolucency; fine random septa, **soap bubble**; margin less regular than a cyst but clearer than cancer; both plates **ballooned**; some root resorption."""),
        _sec("Differential Diagnosis and Name", """### Eight Lesions *(TOM p1037)*

| Lesion | Difference |
| :--- | :--- |
| **Ameloblastoma** | Older, lower posterior |
| **Giant cell granuloma** | Anterior |
| **Central hemangioma** | Profuse bleeding, **bruit** |
| **Multilocular cyst** | Well-defined border |
| **Myxoma** | Missing or unerupted tooth, honeycomb |
| **Cherubism** | Younger, **bilateral** |
| **Metastasis** | Older |
| **Hyperparathyroidism** | Older; high alkaline phosphatase |

**Name discarded** *(p1037-1038)*: blood spaces hold **fibroblasts, not endothelium**; no lining. Book groups it as **central giant cell tumor** with large blood spaces.

*Extra: aneurysmal bone cyst is still the usual name in current classifications.*"""),
        _sec("Viva Pearls & Must-Draw", """* **Aspirate before biopsy** in every expansile radiolucency *(extra)*."""),
    ], [
        _cmp("Aneurysmal Bone Cyst versus Giant Cell Granuloma (TOM p1036-1037)", "Point|Aneurysmal bone cyst|Giant cell granuloma", "Site|Molar region|Anterior to first molar", "Blood vessel|Link kept|Link lost", "Growth|Rapid|Variable, may regress"),
        _cmp("Aneurysmal Bone Cyst versus Central Hemangioma (TOM p1037)", "Point|Aneurysmal bone cyst|Hemangioma", "Bruit|Absent|Present", "Aspiration|Blood wells up|Profuse bleeding"),
    ], "Mandible in section with a ballooned lesion in the molar region, thin cortex, random septa and blood spaces; giant cells in an inset.", [
        "Usual age of giant cell granuloma?|Before 20 years [TOM p1036]", "Usual site of giant cell granuloma?|Anterior to the first permanent molar [TOM p1036]", "Why is reparative a wrong word?|The process is destructive [TOM p1037]", "Who described the aneurysmal bone cyst?|Jaffe and Lichtenstein, 1942 [TOM p1037]", "Why is its name misleading?|It has no aneurysm and is not a true cyst [TOM p1037]", "Age of most patients?|Under 30 in 90 percent [TOM p1037]", "Usual jaw site?|Mandibular molar region [TOM p1037]", "Classical radiographic appearance?|Soap bubble with ballooned cortex [TOM p1037]", "Sign when the cortex is very thin?|Egg shell crackling [TOM p1037]", "How does a central hemangioma differ?|Bruit and profuse bleeding [TOM p1037]", "Biesecker's theory?|A primary bone lesion causes an arteriovenous fistula [TOM p1037]", "What lines the blood spaces?|Fibroblasts, not endothelium [TOM p1038]", "Three lesions it may follow?|Non-osteogenic fibroma, osteoblastoma and hemangioma [TOM p1037]", "How is cherubism separated?|Younger and bilateral [TOM p1037]"]),

    _topic("other_terms", "Granular Cell Tumor, Eagle Syndrome, Langerhans Disease, Idiopathic Cavity and Schwannoma", _LONG, [
        "Granular cell tumor: S-100 positive, muscle actin negative (TOM p1038).",
        "Eagle syndrome: long styloid with neck pain, 1937 (TOM p1038).",
        "Langerhans cell histiocytosis joins three old diseases (TOM p1038).",
        "Traumatic bone cyst: empty, no epithelium (TOM p1038).",
        "Schwannoma: only Schwann cells proliferate (TOM p1038)."
    ], "Neck pain on turning the head and a hard cord in the tonsillar fossa: feel for the styloid (pain and styloid TOM p1038; signs added).", [
        _lq([("S", "(a) Granular cell myoblastoma; (b) Eagle syndrome; (c) Langerhans cell histiocytosis; (d) Traumatic bone cyst; (e) Neurilemmoma versus schwannoma."), ("L", "Explain why the terms granular cell myoblastoma, histiocytosis X, traumatic bone cyst and neurilemmoma were discarded."), ("B", "(1) Marker of granular cell tumor; (2) Three diseases of histiocytosis X; (3) DISH; (4) Lining of traumatic bone cyst; (5) Meaning of neurilemmoma.")],
            [("Eagle syndrome", "In this syndrome there is neck pain associated with elongated calcified styloid process.", "TOM p1038"),
             ("Traumatic bone cyst", "It is empty space seen in the bone and many times it is not related to trauma.", "TOM p1038"),
             ("Histiocytosis X", "There is pathological accumulation of histiocytes and eosinophilic leukocytes.", "TOM p1038")]),
        _sec("Granular Cell Tumor", """### Not Muscle *(TOM p1038)*
* Benign tumor of **tongue** or floor of mouth; may cause **pseudoepitheliomatous hyperplasia**.
* Thought to be muscle: tongue is muscle and the tumor merges with it.
* **Electron microscope:** granules are **lysosomes**, as in Schwann cells.
* **Stains:** muscle actin **negative**, **S-100 positive**. Origin **neural**."""),
        _sec("Eagle Syndrome", """### Long Styloid *(TOM p1038)*
Eagle, an otolaryngologist, **1937**: elongated styloid process with neck pain. Once called calcification; it is **ossification of the stylohyoid ligament** with mature bone. Intervertebral ligaments are often affected, so the book puts it in **DISH** (printed diffuse intraosseous skeletal hypertrophy)."""),
        _sec("Langerhans Cell Histiocytosis", """### Three in One *(TOM p1038)*
**Hand-Schuller-Christian, Letterer-Siwe, eosinophilic granuloma**. Reticuloendothelial condition, perhaps a reaction to infection. The main cell is the **antigen-processing Langerhans cell**; the three stay as clinical forms."""),
        _sec("Idiopathic Bone Cavity and Schwannoma", """### Two More *(TOM p1038)*

| Old name | Why wrong | New |
| :--- | :--- | :--- |
| **Traumatic bone cyst** | Empty; **no epithelium**; often no trauma | Idiopathic bone cavity |
| **Neurilemmoma** (neurinoma, neurolemmoma) | Neurilemma includes Schwann cell membrane, **basal lamina** and collagen; only **Schwann cells** grow | **Schwannoma** |

Theodor Schwann, 1810 to 1882, founder of the cell theory. Greek: neuron nerve, lemma husk, eilema close sheath."""),
        _sec("Viva Pearls & Must-Draw", """* **S-100** is positive in granular cell tumor *(TOM p1038)* and in schwannoma *(extra)*: both are neural."""),
    ], [
        _cmp("Granular Cell Tumor: Old and New View (TOM p1038)", "Point|Myoblastoma|Granular cell tumor", "Origin|Muscle|Neural", "Proof|Light microscope|S-100 and electron microscope"),
        _cmp("Neurilemmoma versus Schwannoma as Names (TOM p1038)", "Point|Neurilemmoma|Schwannoma", "Implies|Whole nerve sheath|Schwann cell only", "Correct|No|Yes"),
        _cmp("Three Forms of Langerhans Cell Histiocytosis (TOM p1038)", "Point|Letterer-Siwe|Hand-Schuller-Christian|Eosinophilic granuloma", "Course|Acute, infants (extra)|Chronic, many sites (extra)|Localized (extra)", "Same cell|Langerhans|Langerhans|Langerhans"),
    ], "Four panels: granular cells with S-100 plus; long styloid beside the hyoid; Langerhans cell joining three names; nerve in section with only Schwann cells marked.", [
        "Common site of granular cell tumor?|Tongue [TOM p1038]", "Epithelial change over it?|Pseudoepitheliomatous hyperplasia [TOM p1038]", "What are the granules?|Lysosomal vesicles [TOM p1038]", "Marker positive in granular cell tumor?|S-100 protein [TOM p1038]", "Marker negative in it?|Muscle actin [TOM p1038]", "Feature of Eagle syndrome?|Neck pain with an elongated styloid process [TOM p1038]", "Which ligament ossifies?|Stylohyoid [TOM p1038]", "Three diseases under Langerhans cell histiocytosis?|Hand-Schuller-Christian, Letterer-Siwe and eosinophilic granuloma [TOM p1038]", "What is the Langerhans cell?|An antigen-processing cell [TOM p1038]", "Content of a traumatic bone cyst?|Empty space [TOM p1038]", "Why is it not a cyst?|It has no epithelium [TOM p1038]", "Which cell proliferates in schwannoma?|Schwann cell only [TOM p1038]", "What else is in the neurilemma?|Basal lamina and collagen fibrils [TOM p1038]", "Who was Schwann?|German anatomist, founder of the cell theory [TOM p1038]"]),
]
