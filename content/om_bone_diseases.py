# -*- coding: utf-8 -*-
"""
TOM Reference Chapter 31 (Diseases of Bone Manifested in Jaw, PDF p811-841) merged with
DMR Reference Chapter 28 (Diseases of the Bones Manifested in the Jaws, PDF p651-680).
Every fact carries its PDF page. Where the two books differ, both versions are kept and tagged. Misprints are marked.

Topics
 1. Fibro-osseous Lesions: Definition and Classification
 2. Fibrous Dysplasia: Etiology and Types
 3. Fibrous Dysplasia: Clinical Features and McCune-Albright's Syndrome
 4. Fibrous Dysplasia: Radiographic Features
 5. Fibrous Dysplasia: Diagnosis, Differential Diagnosis and Management
 6. Juvenile Ossifying Fibroma
 7. Cherubism
 8. Central Giant Cell Granuloma
 9. Paget's Disease: Etiology and Clinical Features
10. Paget's Disease: Radiographic Features, Diagnosis and Management
11. Florid Osseous Dysplasia
12. Cemento-ossifying Fibroma
13. Peripheral Ossifying Fibroma
14. Osteoporosis
15. Infantile Cortical Hyperostosis (Caffey's Disease)
16. Osteopetrosis
17. Osteogenesis Imperfecta
18. Leontiasis Ossea
19. Progressive Systemic Sclerosis (Scleroderma): Jaw Changes
20. Pierre Robin Syndrome
21. Marfan's Syndrome
22. Down's Syndrome
23. Achondroplasia
24. Skeletal Fluorosis (Fluoride Toxicity)
25. Generalized Cortical Hyperostosis (Van Buchem Disease)
26. Massive Osteolysis (Gorham Syndrome)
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
_PRED = "### Likely Questions (Predicted - No Past University Papers Available)"
_BOOK = "### Likely Questions (The Textbook's Own Questions, TOM p841, Marked TB; Others Predicted)"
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
        "id": "om_m31_" + tid, "title": title, "badge": badge, "category": _CAT,
        "reading_time": f"{max(5, round(words / 90))} min read",
        "key_points": points, "clinical_pearl": pearl, "sections": sections,
        "comparisons": comparisons, "must_draw": must_draw, "viva_questions": _vq(*viva),
    }


_LONG, _SHORT = "15-Mark Essay Model", "Short Essay Model"

CHAPTERS = [
    _topic("fol_classification", "Fibro-osseous Lesions: Definition and Classification", _LONG, [
        "Normal bone is replaced by benign fibrous tissue with varying mineralization (TOM p811; DMR p651).",
        "First classification: medullary bone origin and periodontal origin (TOM p811; DMR p652).",
        "Waldron 1993: fibrous dysplasia, reactive (dysplastic) lesions, fibro-osseous neoplasms (TOM p811).",
        "Waldron 1997 adds familial gigantiform cementoma and cherubism (DMR p652).",
        "DMR also has a five-group table: developmental, reactive, neoplasm, endocrinal, unknown (DMR p651)."
    ], "Start every fibro-osseous answer with where it arises: marrow or periodontal ligament. The site and age then follow (TOM p811).", [
        _lq([("L", "Classify fibro-osseous lesion and discuss in detail fibrous dysplasia (TB)."),
             ("S", "(a) Define fibro-osseous lesions; (b) Waldron's classification; (c) Fibro-osseous lesions of periodontal origin."),
             ("B", "(1) Three reactive lesions of the tooth bearing area; (2) Bone dysplasia; (3) Fibro-osseous neoplasms.")],
            [("Fibro-osseous lesions", "lesions in which there is replacement of normal bone by a tissue composed of the collagen fibers and fibroblasts that contain varying amounts of mineralized substance which may be bony or cementum like in appearance.", "DMR p651"),
             ("Fibro-osseous lesions", "In these lesions, normal bone is replaced by benign fibrous tissue showing varying amounts of mineralization.", "TOM p811"),
             ("Bone dysplasias", "Bone dysplasias constitute a group of conditions in which normal bone is replaced with fibrous tissue containing abnormal bone or cementum.", "DMR p651")], _BOOK),
        _sec("2. The Idea", """### Bone and Its Diseases *(TOM p811)*
* Bone is a dense calcified tissue that reacts in a **dynamic** fashion. Its diseases may arise at **any age**: some are congenital, others begin in early childhood or young adulthood.
* The most sinister facet of fibro-osseous enlargement of the jaws is that a healthy person may take on a **monstrous appearance**.

### What Happens in the Bone *(DMR p651)*
* **Spongy bone** is replaced by a peculiar **fibrous tissue**, with or without **osteoid metaplasia**.
* It results from abnormal development of **bone forming mesenchyme**. Mineralized substance varies in amount.
* The definition **does not include peripheral (extraosseous) lesions**."""),
        _sec("3. First Classification", """### By Origin *(TOM p811; DMR p652, Table 28.2)*

| Medullary bone origin | Periodontal origin |
| :--- | :--- |
| Fibrous dysplasia | Periapical cemental dysplasia |
| Fibro-osteoma | Florid osseous dysplasia |
| Cherubism | Cemento-ossifying fibroma |
| Juvenile ossifying fibroma | Cementifying fibroma |
| Giant cell tumor | Ossifying fibroma |
| Aneurysmal bone cyst *(DMR only)* | |
| Jaw lesions in hyperparathyroidism | |
| Paget's disease | |"""),
        _sec("4. Waldron's Classification", """### Two Versions

| Group | 1993 *(TOM p811)* | 1997 *(DMR p652, Table 28.3)* |
| :--- | :--- | :--- |
| **A** | Fibrous dysplasia | Fibrous dysplasia |
| **B. Reactive (dysplastic) lesions of the tooth bearing area** | Periapical cemental, focal cemento-osseous and florid cemento-osseous dysplasia | **Non-hereditary:** the same three. **Hereditary:** familial gigantiform cementoma |
| **C. Fibro-osseous neoplasms** | Cementifying, ossifying or cemento-ossifying fibroma | The same three and **juvenile ossifying fibroma** |
| **D** | Not listed | **Cherubism** |

The reactive lesions are presumed to come from the **periodontal ligament**. The three types seem to be the **same pathologic process** *(TOM p811)*."""),
        _sec("5. DMR's Five-group Classification", """### Table 28.1 *(DMR p651)*

| Group | Lesions |
| :--- | :--- |
| **A. Developmental** | Solitary bone cyst, cherubism, choristomas (printed "charistomas"), gigantiform cementoma |
| **B. Reactive or reparative: central** | Traumatic periostitis, Garre's osteomyelitis, sclerosing osteomyelitis (focal, diffuse), osseous keloid, central giant cell granuloma, periapical cemental dysplasia, aneurysmal bone cyst |
| **B. Reactive or reparative: peripheral** | Peripheral giant cell granuloma, myositis ossificans |
| **C. Neoplasm** | Compact and cancellous osteomas, osteoid osteoma, osteoblastoma, benign cementoblastoma, periodontoma (ossifying fibroma), aggressive periodontoma (juvenile ossifying fibroma) |
| **D. Endocrinal or metabolic** | Brown's tumor of hyperparathyroidism |
| **E. Unknown etiology** | Fibrous dysplasia (monostotic and polyostotic), Paget's disease |"""),
        _sec("6. Other Lesions of Bone in This Chapter", """### List *(TOM p811)*
Osteoporosis, infantile cortical hyperostosis, osteopetrosis, osteogenesis imperfecta, Pierre Robin syndrome, Marfan's syndrome, Down's syndrome, achondroplasia, skeletal fluorosis, generalized cortical hyperostosis and massive osteolysis."""),
        _sec("7. Viva Pearls & Must-Draw", """* **Fibrous dysplasia stands alone in every classification**; the cemento-osseous dysplasias are reactive and the fibromas are neoplasms *(TOM p811; DMR p652)*.
* Cherubism is **medullary** in the first classification, **developmental** in Table 28.1 and a **separate group** in Waldron 1997 *(DMR p651-652)*."""),
    ], [
        _cmp("Medullary versus Periodontal Origin (TOM p811)", "Feature|Medullary origin|Periodontal origin", "Tissue of origin|Bone marrow space|Periodontal ligament", "Where in the jaw|Any part of the bone|Tooth bearing area", "Examples|Fibrous dysplasia, cherubism, Paget's disease|Periapical and florid dysplasia, cemento-ossifying fibroma"),
        _cmp("Waldron 1993 and 1997 (TOM p811; DMR p652)", "Item|1993|1997", "Hereditary cemental lesion|Not listed|Familial gigantiform cementoma", "Juvenile ossifying fibroma|Not listed|Under neoplasm", "Cherubism|Not listed|Group D"),
    ], "A classification tree with two trunks, medullary and periodontal origin, and their lesions as branches.", [
        "What is a fibro-osseous lesion?|Normal bone replaced by fibrous tissue with varying mineralization [TOM p811; DMR p651]",
        "What may the mineralized substance look like?|Bone or cementum [DMR p651]",
        "Which lesions does the DMR definition leave out?|Peripheral, extraosseous lesions [DMR p651]",
        "Two groups of the first classification?|Medullary bone origin and periodontal origin [TOM p811]",
        "Who gave the 1993 classification?|Waldron [TOM p811]",
        "Three groups of Waldron 1993?|Fibrous dysplasia, reactive lesions, fibro-osseous neoplasms [TOM p811]",
        "Three reactive lesions of the tooth bearing area?|Periapical, focal and florid cemento-osseous dysplasia [TOM p811]",
        "Likely tissue of origin of the reactive lesions?|Periodontal ligament [TOM p811]",
        "Which hereditary lesion does the 1997 version list?|Familial gigantiform cementoma [DMR p652]",
        "Where is cherubism in Waldron 1997?|Group D, by itself [DMR p652]",
        "Three names of the fibro-osseous neoplasm?|Cementifying, ossifying and cemento-ossifying fibroma [TOM p811]",
        "Which endocrine lesion is in Table 28.1?|Brown tumor of hyperparathyroidism [DMR p651]",
        "Which two are of unknown etiology in Table 28.1?|Fibrous dysplasia and Paget's disease [DMR p651]",
        "Which medullary lesion does only DMR list?|Aneurysmal bone cyst [DMR p652]"]),

    _topic("fd_overview", "Fibrous Dysplasia: Etiology and Types", _LONG, [
        "Lichtenstein coined the term in 1938 (TOM p812).",
        "Arises from bone forming mesenchyme in the spongiosa (TOM p812).",
        "Postzygotic mutation of the GNAS I gene (TOM p812).",
        "Early embryonic mutation: polyostotic; postnatal: monostotic (TOM p812).",
        "Types: monostotic, polyostotic (Jaffe, McCune-Albright), craniofacial, monomelic (TOM p812; DMR p652)."
    ], "One gene, two diseases: the earlier the mutation, the more bones are involved (TOM p812).", [
        _lq([("L", "Discuss the etiopathogenesis and classification of fibrous dysplasia, and describe each type."),
             ("S", "(a) Etiology of fibrous dysplasia; (b) Classification of fibrous dysplasia; (c) Subclinical fibrous dysplasia."),
             ("B", "(1) GNAS I; (2) Monomelic; (3) Synonyms of fibrous dysplasia; (4) Jaffe type.")],
            [("Fibrous dysplasia", "This is a fibro-osseous condition involving one or more bones of the cranial and extra cranial skeleton, consisting of non-encapsulated lesions which have undergone localized change in normal bone metabolism and shows replacement of the normal cancellous bone by cellular fibrous tissues containing islands of metastatic bone.", "DMR p651"),
             ("Jaffe type", "Fibrous dysplasia involving variable number of bones, accompanied by pigmented lesions of the skin or ‘Café-au-Lait’ spots", "TOM p812"),
             ("Albright's syndrome", "A severe form of fibrous dysplasia involving nearly all the bones in the body, accompanied by pigmented lesions of the skin plus endocrine disturbances of various types.", "TOM p812")]),
        _sec("2. Origin and Names", """### Origin *(TOM p812)*
* Arises from the **bone forming mesenchyme in the spongiosa** and develops by **proliferation of fibrous tissue**.
* **Lichtenstein in 1938** coined the term.

### Synonyms *(TOM p812; DMR p651)*
Fibrocystic disease, osteitis fibrosa localisata, focal osteitis fibrosa, fibro-osteodystrophy; Jaffe-Lichtenstein *(DMR)*."""),
        _sec("3. Etiopathogenesis", """### Theories *(TOM p812)*
There is no general agreement, and it appears to have **no familial, hereditary or congenital basis**.

| Theory | Detail |
| :--- | :--- |
| **Developmental** | Jaffe and Lichtenstein: aberrant activity in the bone forming mesenchyme. **Favored by most**, as it begins early in life and is active during growth |
| **Endocrine** | Sternberg and Joseph: complex endocrine disturbance with local tissue susceptibility |
| **Genetic** | **Postzygotic mutation in GNAS I** (guanine nucleotide binding protein) gene |

**Timing of the mutation decides the type:** early embryonic period gives **polyostotic**, postnatal life gives **monostotic** disease *(TOM p812)*."""),
        _sec("4. Classification", """### First Classification *(TOM p812; DMR p652)*
1. **Monostotic:** only one bone.
2. **Polyostotic:** more than one bone.
   * **Jaffe type:** variable number of bones with skin pigmentation (cafe-au-lait spots).
   * **McCune-Albright's syndrome:** nearly all bones, skin pigmentation and **endocrine disturbance**.
   * **Craniofacial form** *(DMR)*: confined to the bones of the craniofacial complex.
   * **Monomelic** *(DMR)*: one extremity only; very rare.

### Second Classification, Stewart *(TOM p812)*
Monostotic, monomelic (one extremity, rarely found), polyostotic and Albright's syndrome."""),
        _sec("5. Subclinical Fibrous Dysplasia", """### Meaning *(TOM p812; DMR p652)*
An **unsuspected lesion found by accident on a routine radiograph**, with no clinical evidence. It has **no effect on the surrounding bone** *(DMR p656)*."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Lichtenstein named it in 1938; Jaffe names the polyostotic type; Albright adds the glands** *(TOM p812)*.
* The DMR definition prints "islands of **metastatic** bone". It is quoted as printed; the sense is **metaplastic** bone, as in the opening paragraph on osteoid metaplasia *(DMR p651)*."""),
    ], [
        _cmp("Types of Fibrous Dysplasia (TOM p812; DMR p652)", "Type|Bones|Skin|Glands", "Monostotic|One|Occasional pigmented lesion|Normal", "Jaffe|Variable number|Cafe-au-lait spots|Normal", "McCune-Albright|Nearly all|Cafe-au-lait spots|Disturbed", "Monomelic|One extremity|Not described|Not described"),
        _cmp("Timing of GNAS I Mutation (TOM p812)", "Time|Result", "Early embryonic period|Polyostotic fibrous dysplasia", "Postnatal life|Monostotic fibrous dysplasia"),
    ], "Three body outlines with one bone, several bones, and nearly all bones with skin spots and glands marked.", [
        "Who coined the term fibrous dysplasia?|Lichtenstein, in 1938 [TOM p812]",
        "Tissue of origin?|Bone forming mesenchyme in the spongiosa [TOM p812]",
        "Give three synonyms.|Fibrocystic disease, focal osteitis fibrosa and fibro-osteodystrophy [TOM p812]",
        "Which gene is mutated?|GNAS I, guanine nucleotide binding protein [TOM p812]",
        "When does the mutation occur?|After the zygote is formed: postzygotic [TOM p812]",
        "Early embryonic mutation gives which type?|Polyostotic [TOM p812]",
        "Postnatal mutation gives which type?|Monostotic [TOM p812]",
        "Is it hereditary?|It appears to have no familial, hereditary or congenital basis [TOM p812]",
        "Who proposed the endocrine theory?|Sternberg and Joseph [TOM p812]",
        "Why is a developmental theory favored?|It begins early in life and is active during growth [TOM p812]",
        "What is monomelic fibrous dysplasia?|Involvement of one extremity [TOM p812; DMR p652]",
        "Whose classification includes the monomelic type?|Stewart's [TOM p812]",
        "What is subclinical fibrous dysplasia?|An unsuspected lesion found on a routine radiograph [TOM p812; DMR p652]",
        "Which type adds endocrine disturbance?|McCune-Albright's syndrome [TOM p812; DMR p652]"]),

    _topic("fd_clinical", "Fibrous Dysplasia: Clinical Features and McCune-Albright's Syndrome", _LONG, [
        "Monostotic form is 70 percent of cases and often in the jaws (DMR p652).",
        "Maxilla more than mandible; premolar-molar area (TOM p813; DMR p652).",
        "Slow, usually painless unilateral swelling with intact mucosa (TOM p813).",
        "Polyostotic: female to male 3:1, bone pain, spontaneous fracture, ballooning jaws (TOM p812-813).",
        "McCune-Albright: precocious puberty by 5 years, cafe-au-lait spots, endocrine disease (TOM p812; DMR p653)."
    ], "A child with a painless one-sided maxillary swelling should have the skin looked at for coffee-with-milk spots (TOM p812-813).", [
        _lq([("L", "Describe the clinical features and oral manifestations of the monostotic and polyostotic types of fibrous dysplasia."),
             ("S", "(a) McCune-Albright's syndrome; (b) Craniofacial fibrous dysplasia; (c) Oral manifestations of monostotic fibrous dysplasia."),
             ("B", "(1) Cafe-au-lait spots; (2) Precocious puberty; (3) Dental anomalies in fibrous dysplasia; (4) Most common jaw site.")]),
        _sec("2. Monostotic Type", """### General Features

| Feature | Detail |
| :--- | :--- |
| **Frequency** | **70 percent** of all cases *(DMR p652)* |
| **Age** | Usually children **younger than 10 years** *(TOM p812)*; "occurs in the older age group" *(DMR p652)* |
| **Sex** | Both sexes equally *(TOM p812; DMR p652)* |
| **Sites** | Ribs, femur, maxilla, mandible *(TOM p812)*; ribs, femur, **tibia**, maxilla, mandible in that order *(DMR p652)* |
| **Outside the bone** | Only occasional pigmented skin lesions *(TOM p812)* |
| **Course** | Static when skeletal growth stops; may become active in **pregnancy** or with **oral contraceptives** *(DMR p652)* |
| **Discovery** | Often an incidental radiographic finding *(DMR p652)* |"""),
        _sec("3. Monostotic Type in the Jaws", """### Oral Manifestations *(TOM p813; DMR p652)*
* **Maxilla more than mandible,** mostly **posterior**; commonest in the **premolar-molar area**.
* **Unilateral, slow growing facial swelling with intact mucosa.** Usually **painless**; some patients have discomfort or frank pain.
* The **buccal and labial cortical plates** enlarge. In the mandible, a **protuberant excrescence of the inferior border**.
* **Teeth:** malaligned, tipped or displaced. **Supernumerary teeth**, commonly in the **maxillary midline and mandibular premolar region**; often impacted and may block normal teeth.
* Pain and pathological fracture are **rare** *(DMR p652)*."""),
        _sec("4. Polyostotic Type (Jaffe)", """### General Features *(TOM p812)*
* **Female to male 3:1.** Usually children **under 10 years** *(DMR p652)*.
* **Sites in order:** back, buttocks, thighs, shoulders, chest, neck and face.
* **Skin:** irregular, light brown melanotic **cafe-au-lait spots**.
* **Recurrent bone pain** is the commonest skeletal symptom. **Spontaneous fracture** is a common complication.
* Lesions may be unilateral or in nearly all bones. They become static when growth ceases, but **proliferation may continue**.
* Rarely, continuous extension gives **great deformity and blindness**.

### In the Jaws *(TOM p813; DMR p653, p656)*
Expansion and **ballooning** of the jaws, facial asymmetry; **disturbed eruption** from loss of support of the developing teeth; sometimes **intraoral pigmentation** *(TOM)*.

**Alkaline phosphatase** is usually normal, sometimes raised in this type *(DMR p653)*."""),
        _sec("5. McCune-Albright's Syndrome", """### Features *(TOM p812; DMR p653)*
* **Exclusively in females** *(TOM)*; **usually** in females *(DMR)*. TOM also says it is rare in boys, where it shows as **gynecomastia**.
* **Precocious puberty:** pubic and axillary hair and breast development by **5 years**; **vaginal bleeding**.
* **Other endocrine disease:** goiter, hyperthyroidism, hyperparathyroidism *(TOM)*, Cushing's syndrome, acromegaly.
* **Cafe-au-lait spots:** flat, irregular "coffee-with-milk" pigmentation.
* **Long bones** often affected, with crippling deformity or fracture. Bone and skin lesions are **usually unilateral** *(DMR)*.
* **Prognosis:** the active period usually ends in adult life. Calcification may go on for years, and a quiet lesion may become active again *(TOM p812-813)*."""),
        _sec("6. Craniofacial Type", """### Features *(TOM p813; DMR p656)*
* Extends to the **maxillary sinus, zygomatic process, floor of the orbit** and sometimes the **base of the skull**.
* **Severe malocclusion** and facial deformity.
* Narrowed nerve foramina: **anosmia, deafness and blindness**. **Proptosis** of the affected eye."""),
        _sec("7. Viva Pearls & Must-Draw", """* **Maxilla, premolar-molar, painless, buccal** is the one-line description of the jaw lesion *(TOM p813)*.
* **Answer: it starts in childhood or adolescence** and is often found later. The books: under 10 years *(TOM p812)*, older age group *(DMR p652)*."""),
    ], [
        _cmp("Monostotic versus Polyostotic (TOM p812-813; DMR p652-653)", "Feature|Monostotic|Polyostotic", "Bones|One|More than one", "Sex|Equal|Female to male 3:1", "Pain|Usually painless|Recurrent bone pain", "Fracture|Rare|Common complication", "Skin|Occasional pigment|Cafe-au-lait spots"),
        _cmp("Jaffe Type versus McCune-Albright (TOM p812)", "Feature|Jaffe type|McCune-Albright", "Bones|Variable number|Nearly all", "Endocrine disease|Absent|Present", "Precocious puberty|No|By 5 years"),
    ], "A face with a one-sided maxillary swelling, a cafe-au-lait patch, and an orbit pushed up with nerve foramina narrowed.", [
        "What share of cases is monostotic?|70 percent [DMR p652]",
        "Which jaw is affected more?|The maxilla [TOM p813; DMR p652]",
        "Commonest area in the jaws?|Premolar-molar area [TOM p813; DMR p652]",
        "Which cortical plates expand?|Buccal and labial [TOM p813; DMR p652]",
        "Mandibular sign?|Protuberant excrescence of the inferior border [TOM p813; DMR p652]",
        "Where are supernumerary teeth found?|Maxillary midline and mandibular premolar region [TOM p813; DMR p652]",
        "What can reactivate a monostotic lesion?|Pregnancy and oral contraceptives [DMR p652]",
        "Sex ratio in the polyostotic type?|Female to male 3:1 [TOM p812]",
        "Commonest skeletal symptom of the polyostotic type?|Recurrent bone pain [TOM p812]",
        "Why is eruption disturbed?|The developing teeth lose their support [TOM p813; DMR p653]",
        "Endocrine features of McCune-Albright?|Precocious puberty, goiter, hyperthyroidism, Cushing's syndrome, acromegaly [TOM p812; DMR p653]",
        "By what age do sexual characters appear?|5 years [TOM p812; DMR p653]",
        "How does precocious puberty show in boys?|Gynecomastia [TOM p812]",
        "What are cafe-au-lait spots?|Flat irregular areas of coffee-with-milk pigmentation [TOM p812]",
        "Neurologic effects of craniofacial disease?|Anosmia, deafness and blindness [TOM p813; DMR p656]",
        "Eye sign?|Proptosis [TOM p813; DMR p656]"]),

    _topic("fd_radiographic", "Fibrous Dysplasia: Radiographic Features", _LONG, [
        "Early radiolucent, then mixed, then mature radiopaque (TOM p813-814; DMR p656).",
        "Margins blend imperceptibly with normal bone (TOM p814; DMR p656).",
        "Ground glass, orange peel, thumb print, fingerprint, smoky mottled (TOM p814; DMR p656).",
        "Obisesan: six types (TOM p815; DMR p656).",
        "CT density 34 to 513 Hounsfield units (TOM p815)."
    ], "Ask about the margin first. Fibrous dysplasia fades into normal bone; an ossifying fibroma stops at a line (TOM p816; DMR p658).", [
        _lq([("L", "Describe the radiographic features of fibrous dysplasia in its early, mixed and mature stages."),
             ("S", "(a) Obisesan's classification; (b) Craniofacial fibrous dysplasia on radiographs; (c) CT features."),
             ("B", "(1) Orange peel appearance; (2) Ground glass appearance; (3) Thumb print appearance; (4) Pagetoid type.")],
            [("Orange peel type", "in this type there are alternating areas of granular density and radiolucency giving a radiographic appearance resembling the peel of the orange.", "DMR p656"),
             ("Chalky type", "It manifests itself as a well-circumscribed lesion consisting of an amorphous dense radiopaque material.", "TOM p815")]),
        _sec("2. Early Lesion: Mostly Fibrous", """### Radiolucent Stage *(TOM p813-814; DMR p656)*
* **Radiolucent, ill-defined borders** that blend into normal bone.
* Often **unilocular**; occasional bony septa give a multilocular look.
* A **wider granular band of increased density** surrounds the lucency.
* **Lamina dura** lost at involved apices, or less dense than normal. **Roots resorbed**, developing teeth destroyed.
* The jaw expands when the lesion reaches the surface."""),
        _sec("3. Mixed Lesion", """### Radiolucent and Radiopaque *(TOM p814; DMR p656)*
* Appearance follows the **maturity** and the mix of fibrous and osseous tissue.
* New bone shows as **very small opacities of poor density**, which look **granular** as they enlarge.
* **More varied in the mandible, more homogeneous in the maxilla**; denser in the maxilla and skull base *(DMR)*.
* A maxillary lesion may spread to the zygoma, sphenoid, occiput and base of the skull *(TOM)*."""),
        _sec("4. Mature Lesion: Mostly Bone", """### Named Appearances

| Appearance | What is seen |
| :--- | :--- |
| **Orange peel (stippled)** | Dense bone with a stippled texture *(TOM p814)* |
| **Ground glass (granular)** | Fine granular texture, like small fragments of a **shattered windshield** *(TOM p814; DMR p656)* |
| **Thumb print** | Mandible deepened; cortex lost at one spot, with a smooth **downward curve of the inferior margin**, as if soft bone was pressed by a thumb *(TOM p814)* |
| **Smoky mottled** | Trabeculae increase in size and number *(TOM p814)* |
| **Dense, structureless** | Homogeneous. Commonest at the **base of the skull**, with the maxilla and nasal bones *(TOM p814-815)* |
| **Cotton wool** | Wispy arrangement *(DMR p656)* |
| **Fingerprint** | Trabeculae in a **swirling pattern**; a distinctive sign *(DMR p656)* |

Abnormal trabeculae are **shorter, thinner, irregular and more numerous**. Mature lesions may hold cyst-like lucencies, like simple bone cysts *(DMR p656)*."""),
        _sec("5. Effects on Surrounding Structures", """### Teeth, Sinus, Canal and Cortex
* **Teeth:** tilted and bodily displaced *(TOM p814)*. Lamina dura lost, and the **periodontal space may look very narrow** as bone density rises *(DMR p656)*.
* **Maxillary sinus:** may be obliterated *(TOM p814)*. Entry is usually from the **lateral border**; the **posterosuperior part is last** to go *(DMR p656)*.
* **Inferior dental canal** is displaced **superiorly** *(DMR p656)*.
* **Mandible:** vertical depth increased, with a **ribbon-like** inferior cortex. Expansion is to the buccal and distal aspect *(TOM p814)*.
* The **outer cortex is thinned** *(DMR p656)*."""),
        _sec("6. Obisesan's Six Types", """### Classification *(TOM p815; DMR p656)*

| Type | Appearance |
| :--- | :--- |
| **Peau d'orange** | Alternating granular density and lucency |
| **Whorled plaque-like** | Well-circumscribed; amorphous plaques of intermediate density in a whorled **onion peel** *(TOM)* or **fingerprint** *(DMR)* pattern |
| **Diffuse sclerotic** | Homogeneous dense area merging with normal bone |
| **Cyst-like** | Radiolucent, more often multilocular, well-defined margins |
| **Pagetoid** | Marked expansion with alternating opacity and lucency |
| **Chalky** | Well-circumscribed, amorphous, dense radiopaque material |"""),
        _sec("7. Craniofacial Type and CT", """### Craniofacial Fibrous Dysplasia *(TOM p815; DMR p658)*
* Marked density encroaching on the **orbit and antrum**.
* **Skull base:** granular, structureless, thickened, denser. **Frontal bone** also thickened.
* **Nasal septum** grossly thickened, dense and curved: a **caricature of the letter S**.

### CT
* Shows the extent of the lesion, especially **orbital involvement**. Expansion with scattered or confluent islands of bone. Attenuation **34 to 513 Hounsfield units** or more *(TOM p815)*.
* Gives a three-dimensional record and a **baseline** for later comparison *(DMR p659)*."""),
        _sec("8. Viva Pearls & Must-Draw", """* **Lucent, mixed, opaque:** the film tells the age of the lesion *(TOM p813-814)*.
* **S-shaped septum, thumb print border and fingerprint trabeculae** are the three pictures to remember *(TOM p814-815; DMR p656)*.
* TOM prints "ring of orange" where DMR has "peel of the orange" *(TOM p814-815; DMR p656)*."""),
    ], [
        _cmp("Three Stages on the Film (TOM p813-814; DMR p656)", "Stage|Tissue|Appearance", "Early|Mostly fibrous|Radiolucent, ill-defined", "Mixed|Fibrous and osseous|Small granular opacities", "Mature|Mostly bone|Ground glass, orange peel, dense"),
        _cmp("Maxillary versus Mandibular Lesion (DMR p656; TOM p814)", "Feature|Maxilla|Mandible", "Texture|More homogeneous|More varied", "Density|More opaque|Less opaque", "Special sign|Obliterated sinus|Thumb print border"),
    ], "Six squares showing Obisesan's six textures: orange peel, whorled plaque, diffuse sclerotic, cyst-like, pagetoid and chalky.", [
        "Three radiographic stages?|Radiolucent, mixed and radiopaque [TOM p813-814]",
        "Describe the margin.|Ill-defined, blending with normal bone [TOM p813-814; DMR p656]",
        "What gives the ground glass look?|Many small, short, irregular trabeculae [DMR p656]",
        "What is the ground glass look compared to?|Small fragments of a shattered windshield [DMR p656]",
        "What is the thumb print appearance?|A smooth downward curve of the inferior mandibular margin [TOM p814]",
        "What is the distinctive trabecular pattern?|A swirl like a fingerprint [DMR p656]",
        "Name Obisesan's six types.|Orange peel, whorled plaque-like, diffuse sclerotic, cyst-like, pagetoid, chalky [TOM p815; DMR p656]",
        "What happens to the lamina dura?|It is lost or less dense [TOM p814; DMR p656]",
        "Which way is the inferior dental canal displaced?|Superiorly [DMR p656]",
        "Which part of the antrum is involved last?|Posterosuperior [DMR p656]",
        "What does the nasal septum look like?|A gross caricature of the letter S [TOM p815; DMR p658]",
        "CT attenuation range?|34 to 513 Hounsfield units or more [TOM p815]",
        "Why use CT?|For extent, orbital involvement and a baseline [TOM p815; DMR p659]",
        "Which jaw shows a more homogeneous lesion?|The maxilla [DMR p656]"]),

    _topic("fd_differential", "Fibrous Dysplasia: Diagnosis, Differential Diagnosis and Management", _LONG, [
        "Biopsy: C-shaped, Chinese character trabeculae in a fibrous stroma (TOM p815).",
        "Differential diagnosis goes by stage: osteolytic, mottled, mature (TOM p815-816; DMR p658-659).",
        "Ossifying fibroma: round, dome-shaped, sharp margin, mandible 70 percent (TOM p816; DMR p658).",
        "Paget's disease: older, many bones, bilateral, raised alkaline phosphatase (TOM p816).",
        "Surgical removal and osseous contouring; cosmetic work after growth ends (TOM p816; DMR p659)."
    ], "A solitary, painless, firm fusiform swelling with ground glass bone in a young person is almost certainly fibrous dysplasia (TOM p816).", [
        _lq([("L", "Discuss the diagnosis, differential diagnosis and management of fibrous dysplasia."),
             ("S", "(a) Fibrous dysplasia versus ossifying fibroma; (b) Fibrous dysplasia versus Paget's disease; (c) Histology of fibrous dysplasia."),
             ("B", "(1) Chinese character trabeculae; (2) Osseous contouring; (3) Serum alkaline phosphatase in fibrous dysplasia.")]),
        _sec("2. Diagnosis", """### Three Steps *(TOM p815)*
* **Clinical:** painless maxillary swelling, intact mucosa, cafe-au-lait spots.
* **Radiological:** ground glass or granular appearance.
* **Laboratory:** alkaline phosphatase may be raised in **50 percent** of cases when polyostotic lesions are numerous and active.
* **Biopsy:** proliferating **fibroblasts** in a compact stroma of interlacing **collagen**; irregular trabeculae with no pattern, some **C-shaped (Chinese character shaped)**."""),
        _sec("3. Osteolytic Stage", """### Differential Diagnosis *(TOM p815; DMR p658)*

| Lesion | Difference |
| :--- | :--- |
| **Central giant cell granuloma** | Faint **wispy trabeculae**; fibrous dysplasia is stippled or granular |
| **Traumatic bone cyst** | No cortical bulging, no displaced teeth |
| **Healing simple bone cyst** | New bone may look very similar, on film and microscope *(DMR)* |
| **Dental cyst** | Thin, smooth, well-defined cortex |
| **Aneurysmal bone cyst** | **Hemorrhagic aspirate** |
| **Chronic osteitis** | Always at the roots of **pulpless teeth** |
| **Chronic osteomyelitis** | 30 to 80 years against 10 to 20; history of trauma, fracture or debilitating disease |
| **Squamous cell carcinoma** | Older, mandible, spreads rapidly |
| **Metastatic tumor** | Older; premolar-molar region of the mandible |
| **Reticular cell and Ewing's sarcoma** | Rarely in the maxilla |"""),
        _sec("4. Mottled Stage", """### Differential Diagnosis *(TOM p815-816; DMR p658-659)*

| Lesion | Difference |
| :--- | :--- |
| **Lymphoma of bone** | Poorly defined, irregular, bizarre; fibrous dysplasia keeps **smooth outer borders** |
| **Chondrosarcoma** | Often painful, much older patient |
| **Osteoblastic metastasis** | Seldom monotonous; history of a primary tumor |
| **Osteosarcoma** | **Sunburst**, **Codman's triangle**, asymmetrical band-like widening of the periodontal ligament |
| **Paget's disease** | Several bones, bilateral, older; **raised alkaline phosphatase**, which is normal in fibrous dysplasia *(TOM)* |
| **Periapical cemental dysplasia** | Bilateral, periapical epicenter, older *(DMR)* |
| **Chronic osteomyelitis** | Purulent discharge; **sequestra** *(DMR)* |

**Osteomyelitis against fibrous dysplasia** *(DMR p659)*: in osteomyelitis the **periosteum** lays new bone **outside** the old cortex, which is still seen within. Fibrous dysplasia expands from **inside** and thins the cortex, which stays at the outer surface."""),
        _sec("5. Fibrous Dysplasia versus Ossifying Fibroma", """### Five Differences *(TOM p816; DMR p658)*

| Feature | Fibrous dysplasia | Cementifying and ossifying fibroma |
| :--- | :--- | :--- |
| **Shape** | Rectangular | Rounded |
| **Expansion** | Elongated, **fusiform** | **Nodular or dome-shaped** |
| **Margin** | Indistinct | Sharply defined |
| **Jaw** | Slightly more in the maxilla | About **70 percent in the mandible** |
| **Age** | Active cases under **20 years** | **7 to 58 years** |

In the maxilla *(DMR p659)*: bone altered around teeth **without displacement from one epicenter** favors fibrous dysplasia. Its bulge into the antrum keeps the **original outline of the antral wall**; a neoplasm is more convex."""),
        _sec("6. Mature Stage", """### Differential Diagnosis *(TOM p816; DMR p659)*
* **Paget's disease:** ground glass, but the overall effect is **rarefaction**, not opacity. Polyostotic, bilateral, older; the **whole mandible** is involved *(DMR)*.
* **Hyperparathyroidism:** ground glass from many small, randomly oriented trabeculae; demineralized, thinned cortices; teeth **stand out in contrast**; generalized loss of lamina dura; brown tumors. **Alkaline phosphatase and calcium raised, phosphate lowered** *(DMR)*."""),
        _sec("7. Management", """### Treatment
* **Surgical removal** of the lesion. **Osseous contouring** to correct the deformity *(TOM p816)*.
* **Orthodontic and cosmetic surgery after skeletal growth is complete** *(DMR p659)*."""),
        _sec("8. Viva Pearls & Must-Draw", """* **Sunburst and Codman's triangle mean osteosarcoma; a hemorrhagic aspirate means aneurysmal bone cyst** *(TOM p815-816)*.
* TOM gives alkaline phosphatase as raised in 50 percent of active polyostotic cases *(TOM p815)*, yet "within normal limit" when compared with Paget's disease *(TOM p816)*; DMR explains it as usually normal, sometimes raised in the polyostotic type *(DMR p653)*.
* TOM p816 prints "giant cell lesions of **hyperthyroidism**" once; the heading and DMR p659 say **hyperparathyroidism**."""),
    ], [
        _cmp("Fibrous Dysplasia versus Ossifying Fibroma (TOM p816; DMR p658)", "Feature|Fibrous dysplasia|Ossifying fibroma", "Margin|Blends with normal bone|Sharp", "Shape|Rectangular, fusiform|Round, dome-shaped", "Jaw|Maxilla slightly more|Mandible 70 percent", "Age|Under 20 years|7 to 58 years"),
        _cmp("Fibrous Dysplasia versus Osteomyelitis (TOM p815-816; DMR p658-659)", "Feature|Fibrous dysplasia|Chronic osteomyelitis", "Age|10 to 20 years|30 to 80 years", "New bone|Inside, cortex thinned|Outside, from the periosteum", "Pus and sequestra|Absent|Present"),
    ], "Two jaw segments side by side: a fusiform lesion with a fading margin and a round lesion with a sharp margin; beside them C-shaped trabeculae.", [
        "Histologic hallmark?|C-shaped, Chinese character trabeculae in fibrous stroma [TOM p815]",
        "When is alkaline phosphatase raised?|In 50 percent of numerous active polyostotic lesions [TOM p815]",
        "Shape of expansion in fibrous dysplasia?|Elongated and fusiform [TOM p816; DMR p658]",
        "Shape of expansion in ossifying fibroma?|Nodular or dome-shaped [TOM p816; DMR p658]",
        "Which jaw for ossifying fibroma?|Mandible, about 70 percent [TOM p816; DMR p658]",
        "Age range for ossifying fibroma?|7 to 58 years [TOM p816; DMR p658]",
        "Which lesion gives a hemorrhagic aspirate?|Aneurysmal bone cyst [TOM p815; DMR p658]",
        "Three signs of osteosarcoma?|Sunburst, Codman's triangle, asymmetrical widening of the periodontal ligament [TOM p816; DMR p658]",
        "How does the traumatic bone cyst differ?|No cortical bulging or displaced teeth [TOM p815; DMR p658]",
        "Where is new bone laid in osteomyelitis?|On the outer cortex, by the periosteum [DMR p659]",
        "Overall effect of Paget's ground glass?|Rarefaction [TOM p816; DMR p659]",
        "Blood changes in hyperparathyroidism?|Alkaline phosphatase and calcium raised, phosphate lowered [DMR p659]",
        "Two treatments in TOM?|Surgical removal and osseous contouring [TOM p816]",
        "When is cosmetic surgery done?|After skeletal growth is complete [DMR p659]"]),

    _topic("juvenile_ossifying_fibroma", "Juvenile Ossifying Fibroma", _SHORT, [
        "Young, or juvenile aggressive, ossifying fibroma (TOM p816).",
        "Two types: WHO (trabecular) and psammomatoid (TOM p816).",
        "Under 15 years; swelling, nasal obstruction, proptosis (TOM p816).",
        "Unilocular or multilocular with a distinct radiopaque border (TOM p816; DMR p659).",
        "Complete local excision (TOM p817; DMR p659)."
    ], "Mean age settles it: 8.5 years for the juvenile lesion, 26.4 years for the ordinary ossifying fibroma (TOM p816).", [
        _lq([("L", "Describe the classification, clinical features, radiographic features and management of juvenile ossifying fibroma."),
             ("S", "(a) Juvenile ossifying fibroma; (b) Psammomatoid variant; (c) Juvenile ossifying fibroma versus ossifying fibroma."),
             ("B", "(1) Slootweg's classification; (2) Psammoma-like ossicles; (3) Synonyms.")],
            [("Juvenile ossifying fibroma", "It is a controversial term that has been distinguished from the larger group of ossifying fibroma on the basis of age of the patient.", "DMR p659")]),
        _sec("2. Names and Types", """### Synonyms *(TOM p816; DMR p659)*
Young ossifying fibroma, juvenile aggressive ossifying fibroma, trabecular desmo-osteoblastoma.

### Slootweg's Two Groups *(TOM p816)*

| Feature | WHO type (trabecular) | With psammoma-like ossicles |
| :--- | :--- | :--- |
| **Site** | Maxilla and mandible, slight maxillary predilection | **Orbit, paranasal sinuses**, extragnathic bones |
| **Age** | Usually childhood | **Wider range** |
| **Tissue** | Strands of immature **cellular osteoid** | Small **spherical ossicles** with osteoid rims |

The WHO type is restricted to lesions that fit the **1992 WHO monograph**."""),
        _sec("3. Clinical Features", """### Findings *(TOM p816; DMR p659)*
* **Under 15 years.** Both jaws equally, though one report favors the maxilla *(TOM)*.
* **Swelling** is the presenting symptom.
* **Pressure effects:** nasal obstruction, exophthalmos, proptosis; sometimes **permanent blindness**. **Meningitis** from intracranial extension *(TOM)*.
* DMR says it is "**neither fatal nor locally invasive**" *(DMR p659)*. **Answer:** benign, but **locally aggressive**, as TOM's list of complications shows."""),
        _sec("4. Radiographs, Diagnosis and Treatment", """### Radiographic Features *(TOM p816; DMR p659)*
Unilocular or multilocular; **radiolucent or mixed** with radiopaque foci; **distinct radiopaque border**.

### Diagnosis *(TOM p816)*
* Clinical diagnosis is **not possible**. A mixed lesion in a young patient is the clue.
* **Biopsy:** non-encapsulated; **myxomatous foci**, nuclear crowding, **multinucleated osteoclasts**.

### Differential Diagnosis *(TOM p816; DMR p659)*
**Ossifying fibroma:** mean age 26.4 years, with **lamellar bone and cementicles**, smoothly contoured cells and curvilinear trabeculae.

### Management
**Complete local excision** *(TOM p817)*, or **thorough curettage**; prognosis is uncertain *(DMR p659)*."""),
        _sec("5. Viva Pearls & Must-Draw", """* **Trabecular goes to the jaws; psammomatoid goes to the orbit and sinuses** *(TOM p816)*."""),
    ], [
        _cmp("Juvenile versus Ordinary Ossifying Fibroma (TOM p816; DMR p659)", "Feature|Juvenile|Ordinary", "Mean age|8.5 years|26.4 years", "Lamellar bone and cementicles|Absent|Present", "Curvilinear trabeculae|Absent|Present"),
    ], "A maxilla with a bordered mixed lesion pressing on the orbit, and two microscope fields: osteoid strands and spherical ossicles.", [
        "Give two synonyms.|Young ossifying fibroma and juvenile aggressive ossifying fibroma [TOM p816]",
        "Who divided it into two groups?|Slootweg and colleagues [TOM p816]",
        "Two histologic types?|Trabecular (WHO) and psammomatoid [TOM p816]",
        "Usual site of the psammomatoid type?|Orbit or paranasal sinuses [TOM p816]",
        "Age limit?|Under 15 years [TOM p816; DMR p659]",
        "Presenting symptom?|Swelling [TOM p816; DMR p659]",
        "Eye effects?|Exophthalmos, proptosis, sometimes blindness [TOM p816]",
        "Why may meningitis occur?|Intracranial extension [TOM p816]",
        "Describe the border.|Distinct and radiopaque [TOM p816; DMR p659]",
        "Is the lesion encapsulated?|No [TOM p816]",
        "Mean ages of the juvenile and ordinary lesions?|8.5 and 26.4 years [TOM p816]",
        "Treatment of choice?|Complete local excision [TOM p817; DMR p659]",
        "What else does DMR allow?|Thorough curettage [DMR p659]"]),

    _topic("cherubism", "Cherubism", _LONG, [
        "Jones, 1933; autosomal dominant; affects only the jaws (TOM p817).",
        "Grades I to III by site and severity (TOM p817; DMR p660).",
        "Early childhood; bilateral, painless, firm; angle and ramus first (TOM p817; DMR p660).",
        "Bilateral multilocular radiolucency; teeth hanging in air (TOM p818; DMR p661).",
        "Regresses after puberty, so delay surgery (TOM p817-818; DMR p661)."
    ], "Rapid growth to 7 or 8 years, slow to puberty, then regression. Time is the main treatment (TOM p817-818).", [
        _lq([("L", "Describe the etiology, grades, clinical features, radiographic features and management of cherubism."),
             ("S", "(a) Cherubism (TB); (b) Grades of cherubism; (c) Radiographic features of cherubism."),
             ("B", "(1) Eyes raised to heaven appearance; (2) Hanging teeth; (3) Synonyms of cherubism; (4) Histology of cherubism.")],
            [("Cherubism", "This is a rare, inherited developmental abnormality that causes bilateral enlargement of the jaws, giving the child a cherubic facial appearance.", "DMR p659"),
             ("Cherubism", "It is autosomal dominant inherited fibro-osseous disease that affects only the jaws causing bony expansion.", "TOM p817")], _BOOK),
        _sec("2. Name", """### Term *(TOM p817)*
* **Jones, 1933.** The chubby face resembles the plump-cheeked **cherubs of Renaissance painting**.
* **Synonyms:** familial fibrous dysplasia of the jaws, disseminated juvenile fibrous dysplasia, familial multilocular cystic disease of the jaws, hereditary fibrous dysplasia of the jaws.
* **Avoid these names:** it is not fibrous dysplasia. It is made of **giant cell granuloma-like tissue**, does **not form a bone matrix** and regresses with age *(DMR p659-660)*."""),
        _sec("3. Etiology and Grades", """### Etiology *(TOM p817)*
* **Developmental:** anomalous dental development with disturbed bone forming mesenchyme.
* **Hormonal:** latent hyperparathyroidism, hormone-dependent benign neoplasm.
* **Other:** trauma, aberrant ossification.

### Grades *(TOM p817; DMR p660)*

| Grade | Extent |
| :--- | :--- |
| **I** | Bilateral, symmetrical; mainly the **ramus** |
| **II** | **Ramus and body**; congenital absence of third and sometimes second mandibular molars; **maxillary tuberosity** also affected |
| **III** | **Whole mandible and maxilla**; considerable facial deformity |"""),
        _sec("4. Clinical Features", """### Findings *(TOM p817-818; DMR p660-661)*
* **Age:** 2 to 4 years *(TOM)*; 2 to 6 years *(DMR)*. Chubby cheeks may hide it until the **second decade** *(DMR)*. **Males twice as often** *(TOM)*.
* **Site:** both mandibular angles; then the posterior maxilla. The epicenter is always **posterior** and growth is **forward** *(DMR)*.
* **Swelling:** bilateral, firm, hard, **painless**, intact mucosa; full round lower face.
* **Eyes raised to heaven:** stretched cheek skin pulls down the lower lid and shows a line of **sclera**. Orbital floor involvement pushes the globe up.
* **Palate:** wide alveolar processes reduce it to a **narrow fissure**; V-shaped cleft *(TOM)*.
* **Function:** difficulty in speech, swallowing, chewing and breathing; limited jaw movement.
* **Submandibular lymph nodes** may be enlarged.
* **Teeth:** early loss of primary teeth; permanent teeth displaced (anteriorly, *DMR*), unerupted or absent; malocclusion.

### Course *(TOM p817; DMR p661)*
Rapid growth to **7 to 8 years**; static or slow until **puberty**; then the maxilla regresses. The mandible progresses slowly to **20 years**, then regresses. The face is almost normal in the **4th to 5th decades**."""),
        _sec("5. Radiographic Features", """### Findings *(TOM p818; DMR p661)*
* **Bilateral, symmetrical, cyst-like multilocular radiolucency**, up to several centimeters; well-defined and corticated.
* Starts near the **angle**, spreads back to the ramus and forward to the body. Septa coalesce as it enlarges. Fine granular bone and **wispy trabeculae**, like a central giant cell granuloma *(DMR)*.
* **Teeth hanging in air** on posteroanterior views.
* Buccal and lingual expansion; thin cortex may disappear; inferior alveolar canal displaced; maxillary lesions encroach on the **sinus**.
* **Tooth buds** destroyed or displaced before calcification; deciduous teeth shed early."""),
        _sec("6. Diagnosis and Differential Diagnosis", """### Diagnosis *(TOM p818; DMR p661)*
* Cherubic face with bilateral swelling and bilateral lucencies.
* Calcium, phosphorus and alkaline phosphatase **normal** *(DMR)*; **alkaline phosphatase may rise in active cases**.
* **Biopsy:** large **multinucleated giant cells** in loose, delicate fibrillar stroma *(TOM)*.

### Differential Diagnosis *(TOM p818; DMR p661)*

| Lesion | Difference |
| :--- | :--- |
| **Fibrous dysplasia** | Cherubism is bilateral |
| **Giant cell granuloma** | Anterior mandible |
| **Aneurysmal bone cyst** | Tender |
| **Central hemangioma** | Gingival bleeding, **pumping tooth** syndrome |
| **Hyperparathyroidism** | Not bilateral; abnormal blood chemistry |
| **Metastatic tumor** | Older; primary tumor elsewhere |
| **Ameloblastoma** | Unilateral, older |
| **Odontogenic myxoma** | History of a missing tooth |
| **Nevoid basal cell carcinoma** | No facial swelling; skin and **rib** anomalies |
| **Multiple dentigerous cysts** | Impacted teeth present |"""),
        _sec("7. Management", """### Treatment *(TOM p818-819; DMR p661)*
* **Delay surgery** as long as possible; DMR: until skeletal growth ends.
* **Surgical contouring** for esthetics or active growth.
* **Homogeneous bone grafts** in extensive disease, to prevent mandibular fracture.
* **Orthodontic care.** **Calcitonin** is under trial."""),
        _sec("8. Viva Pearls & Must-Draw", """* **Both angles, painless child, floating teeth: cherubism** *(TOM p817-818)*.
* TOM prints "little angle (cherubs)" for angel *(TOM p817)*, "no facial swelling is seen in cherubism" in the nevoid basal cell row, and "hyperthyroidism" for hyperparathyroidism *(TOM p818)*. DMR p661 gives the correct sense of the last two."""),
    ], [
        _cmp("Cherubism versus Fibrous Dysplasia (TOM p812-818; DMR p660-661)", "Feature|Cherubism|Fibrous dysplasia", "Inheritance|Autosomal dominant|None apparent", "Side|Bilateral|Usually unilateral", "Main jaw|Mandible, posterior|Maxilla, posterior", "Film|Multilocular lucency|Ground glass", "Bone matrix|Not formed|Formed"),
        _cmp("Three Grades (TOM p817; DMR p660)", "Grade|Mandible|Maxilla", "I|Ramus|Not described", "II|Ramus and body|Tuberosity", "III|Whole|Whole"),
    ], "A chubby face with sclera showing below the iris, and a mandible with multilocular lucencies at both angles and floating teeth.", [
        "Who coined the term?|Jones, in 1933 [TOM p817]",
        "Mode of inheritance?|Autosomal dominant [TOM p817]",
        "Which bones are affected?|Only the jaws [TOM p817]",
        "Why should the term familial fibrous dysplasia be avoided?|There is no similarity; the tissue is giant cell granuloma-like and forms no bone matrix [TOM p817; DMR p660]",
        "Describe grade I.|Bilateral symmetrical expansion mainly in the ramus [TOM p817; DMR p660]",
        "Which teeth may be absent in grade II?|Third and sometimes second mandibular molars [TOM p817; DMR p660]",
        "Age of onset?|2 to 4 years; DMR gives 2 to 6 [TOM p817; DMR p660]",
        "Why eyes raised to heaven?|Stretched cheek skin depresses the lower lid and shows the sclera [TOM p817; DMR p661]",
        "Until what age is growth rapid?|7 to 8 years [TOM p817; DMR p661]",
        "Which jaw regresses first?|The maxilla, after puberty [TOM p817; DMR p661]",
        "Classic radiographic picture?|Bilateral multilocular radiolucency at the angles [TOM p818; DMR p661]",
        "What do the teeth look like on a posteroanterior view?|Hanging in air [TOM p818; DMR p661]",
        "Biopsy finding?|Multinucleated giant cells in a delicate fibrillar stroma [TOM p818]",
        "Why delay surgery?|The lesion becomes static and regresses [TOM p818]",
        "Why give a bone graft?|To prevent pathological fracture [TOM p819]"]),

    _topic("cgcg", "Central Giant Cell Granuloma", _LONG, [
        "Non-neoplastic reactive bone disease of unknown stimulus (TOM p819).",
        "Non-aggressive and aggressive types (TOM p820).",
        "60 percent under 20 years; mandible twice the maxilla; anterior; crosses the midline (TOM p820).",
        "Recurrence 12 percent under 2 cm, 37 percent over 2 cm (TOM p820).",
        "Curettage; weekly triamcinolone; calcitonin 12 months; interferon-alfa (TOM p821)."
    ], "A lucency in the front of the mandible that crosses the midline in a teenager is a giant cell granuloma. Check the calcium before cutting (TOM p820-821).", [
        _lq([("L", "Discuss central giant cell granuloma under types, clinical features, radiographic features, differential diagnosis and management."),
             ("S", "(a) Central giant cell granuloma; (b) Giant cell tumor versus giant cell granuloma; (c) Medical management of central giant cell granuloma."),
             ("B", "(1) Synonyms; (2) Recurrence rate; (3) Wispy septa; (4) Conditions with giant cells in the jaw.")],
            [("Central giant cell granuloma", "It is a non-neoplastic bone disease reactive to some unknown stimulus.", "TOM p819")]),
        _sec("2. Name and Types", """### Name *(TOM p819)*
* First described in the jaws by **Waren, 1837** (printed so).
* Old names: osteoclastoma, "myeloid sarcoma", chronic hemorrhagic osteomyelitis, giant cell reparative granuloma. The word **reparative is now dropped**. DMR sends this topic to its Ch 26 *(DMR p662)*.

### Types *(TOM p820)*
* **Non-aggressive:** slow growing and benign.
* **Aggressive:** rapidly growing and destructive."""),
        _sec("3. Clinical Features", """### Findings *(TOM p820)*

| Feature | Detail |
| :--- | :--- |
| **Age** | Adolescents and young adults: **60 percent under 20, 74 percent under 30 years** |
| **Jaw** | **Mandible twice** the maxilla |
| **Site** | **Anterior half**, many cross the **symphysis**; bicuspid region. Maxilla: canine fossa and ethmoid region |
| **First sign** | Bone expansion with **early loosening of deciduous teeth** |
| **Symptoms** | Swelling and asymmetry; usually painless; may be tender; slow |
| **Teeth** | Mobile but **vital** |
| **Recurrence** | **12 percent under 2 cm; 37 percent over 2 cm** |"""),
        _sec("4. Radiographic Features", """### Findings *(TOM p820)*
* **Solitary unilocular or multilocular radiolucency**; may fill the mandibular body and **cross the midline**.
* **Bossing** of the buccal cortex: uneven, undulating bulge.
* Borders smooth or undulating, **moderately** well-defined and corticated.
* **Wispy**, mildly wavy trabeculae; sometimes **honeycomb**.
* Teeth and buds displaced, roots resorbed; maxillary bone eroded or expanded.
* DMR's case: expansile, multilocular, corticated, with displaced and resorbed teeth *(DMR p662)*."""),
        _sec("5. Biopsy and Differential Diagnosis", """### Biopsy *(TOM p820)*
Loose fibrillar stroma with proliferating **fibroblasts**, small capillaries and prominent **multinucleated giant cells**.

### Differential Diagnosis *(TOM p820-821)*

| Lesion | Difference |
| :--- | :--- |
| **Ameloblastoma** | Older; posterior mandible; **hard, curved, arch-like septa** |
| **Aneurysmal bone cyst** | Not in the anterior mandible; aspiration gives **blood** |
| **Odontogenic myxoma** | Honeycomb; missing or impacted tooth |
| **Traumatic bone cyst** | No tooth movement, no expansion |
| **Fluid-filled odontogenic cyst** | No septa or spicules; regular smooth expansion |
| **Brown tumor** | **Raised serum calcium** |
| **Cherubism** | Bilateral, posterior, familial |
| **Metastatic tumor** | Older; primary tumor |
| **Central hemangioma** | Bleeding at tooth necks, **pumping tooth** |
| **Socket, surgical defect, residual cyst** | History of extraction or surgery |"""),
        _sec("6. Giant Cell Tumor versus Granuloma", """### Table 31.1 *(TOM p821)*

| Giant cell tumor | Central giant cell granuloma |
| :--- | :--- |
| 3rd and 4th decades, unusual below 20; **males** | Children and young adults; often **females** |
| **Long bones** (femur, tibia); rare in the jaw | **Mandible**, anterior to the first molar |
| Giant cells **larger, more nuclei** | Smaller, fewer nuclei |
| **Evenly** distributed | **Unevenly** distributed |
| **Not** preceded by trauma | Preceded by **trauma** |
| **No** new bone | Foci of **osteoid and new bone** |"""),
        _sec("7. Management", """### Treatment *(TOM p821)*
* **Thorough curettage.**
* **Triamcinolone acetonide** injected into the lesion **weekly**.
* **Salmon calcitonin daily for 12 months**, intradermal injection or nasal spray.
* **Interferon-alfa** in some cases.
* **Partial resection** for aggressive tumor."""),
        _sec("8. Viva Pearls & Must-Draw", """* **Granuloma: young, female, mandible, uneven, trauma, osteoid. Tumor: the opposite of each** *(TOM p821)*.
* TOM p821 heads a line "Brown tumors of **hyperthyroidism**"; raised calcium belongs to **hyperparathyroidism**, as in its Paget section *(TOM p823)*."""),
    ], [
        _cmp("Giant Cell Granuloma versus Ameloblastoma (TOM p820)", "Feature|Giant cell granuloma|Ameloblastoma", "Age|Young|Older", "Site|Anterior to the first molar|Posterior mandible", "Septa|Light and wispy|Hard, curved, arch-like"),
        _cmp("Giant Cell Tumor versus Granuloma (TOM p821)", "Feature|Tumor|Granuloma", "Age|3rd to 4th decade|Children and young adults", "Bone|Femur, tibia|Mandible", "Giant cells|Even, many nuclei|Uneven, fewer nuclei", "Trauma|No|Yes", "New bone|Absent|Present"),
    ], "An anterior mandible with a scalloped lucency crossing the midline and wispy septa; two microscope fields with even and clustered giant cells.", [
        "Is it a neoplasm?|No, it is a reactive bone disease [TOM p819]",
        "Which word has been dropped from the name?|Reparative [TOM p819]",
        "Two types?|Non-aggressive and aggressive [TOM p820]",
        "Share of cases under 20 years?|60 percent [TOM p820]",
        "Which jaw is involved more?|The mandible, twice as often [TOM p820]",
        "Earliest sign?|Bone expansion with early loosening of deciduous teeth [TOM p820]",
        "Are the teeth vital?|Yes [TOM p820]",
        "Recurrence by size?|12 percent under 2 cm and 37 percent over 2 cm [TOM p820]",
        "What is bossing?|An uneven, undulating bulge of the buccal cortex [TOM p820]",
        "Describe the septa.|Wispy and mildly wavy, sometimes honeycomb [TOM p820]",
        "How is a brown tumor excluded?|Serum calcium is raised in it [TOM p821]",
        "Which steroid is injected and how often?|Triamcinolone acetonide, weekly [TOM p821]",
        "How long is calcitonin given?|Daily for 12 months [TOM p821]",
        "How are giant cells arranged in the granuloma?|Unevenly [TOM p821]",
        "When is partial resection done?|In aggressive tumors [TOM p821]"]),

    _topic("paget_clinical", "Paget's Disease: Etiology and Clinical Features", _LONG, [
        "Osteitis deformans; Sir James Paget, 1877 (TOM p821).",
        "Intense osteoclastic resorption, then osteoblastic woven bone (TOM p821; DMR p662).",
        "Over 40 years, more in men; skull, femur, sacrum, pelvis (TOM p821).",
        "Larger hat, bowed legs, deafness, simian face, waddling gait (TOM p821-822).",
        "Jaws: maxilla three times the mandible, bilateral, poor denture fit (TOM p822)."
    ], "An old patient whose hat and denture both became too small has Paget's disease (TOM p821-822).", [
        _lq([("L", "Discuss the etiology, clinical features, oral manifestations and complications of Paget's disease."),
             ("S", "(a) Etiology of Paget's disease; (b) Oral manifestations of Paget's disease; (c) Complications of Paget's disease."),
             ("B", "(1) Osteitis deformans; (2) Simian appearance; (3) Slow virus theory; (4) Extraction in Paget's disease.")],
            [("Paget's disease", "This is a condition of resorption and apposition of osseous tissue in one or more than one bone simultaneously, but it is not a generalized skeletal disease.", "DMR p662"),
             ("Paget's disease", "There is abnormal resorption and apposition of bone in one or more bones.", "TOM p821")]),
        _sec("2. Name and Process", """### Basics *(TOM p821; DMR p662)*
* **Osteitis deformans. Sir James Paget, 1877.** Fondly called "**collage of matrix madness**" *(TOM)*.
* An intense wave of **osteoclastic resorption** leaves irregular cavities; **vigorous osteoblastic activity** then forms **woven bone**."""),
        _sec("3. Etiology", """### Theories *(TOM p821)*

| Theory | Detail |
| :--- | :--- |
| **Inflammatory** | First idea; now ruled out |
| **Circulatory** | Very vascular bone; vessels like **arteriovenous aneurysms** |
| **Slow virus** | **Intranuclear inclusions** in abnormal osteoclasts |
| **Genetic and environmental** | **Autosomal dominant** with genetic heterogeneity |
| **Connective tissue** | Disorder of connective tissue biosynthesis |
| **Others** | Vasculitis, trauma, hormonal imbalance, degenerative neurologic disorders |"""),
        _sec("4. General Clinical Features", """### Findings

| Feature | Detail |
| :--- | :--- |
| **Place** | Britain most; less in North America and Western Europe *(TOM p821)*. Great Britain and **Australia**; less in North America *(DMR p662)* |
| **Age and sex** | Over 40 years; **male to female 2:1** *(TOM p821)* |
| **Sites** | Skull, femur, sacrum, pelvis; usually polyostotic *(TOM p821)*. Pelvis, femur, skull, vertebrae; **infrequent in the jaws** *(DMR p662)* |
| **Skull** | First complaint: needs a **larger hat** *(TOM p821)* |
| **Bone pain** | "**Consistent**", weight bearing areas *(TOM p821)*; "**inconsistent**", uncommon in the face and jaws *(DMR p663)* |
| **Nerves** | Neuralgic pain from narrowed foramina; **deafness** (petrous temporal bone); mental disturbance, dizziness *(TOM p821)* |
| **Signs** | **Bowed legs**, curved spine; bones **warm** and prone to fracture *(TOM p821)* |
| **Simian appearance** | Grotesque face, waddling gait and short stature *(TOM p822)* |
| **Waddling gait** | Broad flat chest and spinal curvature *(TOM p822)* |"""),
        _sec("5. Oral Manifestations", """### In the Jaws *(TOM p822; DMR p662-663)*
* **Maxilla three times the mandible** *(TOM)*; **bilateral and symmetrical**.
* **Teeth migrate**, causing malocclusion. In edentulous patients the ridge grows and the **denture no longer fits**.
* Alveolus widens and the **palate flattens**. Lips become too small to cover the jaws, so the **mouth stays open**.
* **Extraction sites** heal slowly, with more osteomyelitis and **heavy bleeding in the lytic phase**; also **dry socket** *(DMR)*."""),
        _sec("6. Complications and Prognosis", """### General *(TOM p822; DMR p664)*
Deformity, limb fracture, compression of the spine, giant cell lesions, **renal and salivary calculi**, hypercalcemia.

### In the Jaws *(TOM p822; DMR p663-664)*
**Osteogenic sarcoma**, osteomyelitis, pathological fracture, facial paralysis. DMR adds giant cell tumor, **carcinoma of the overlying mucosa and of the antrum**, and gives about **1 percent** for osteosarcoma *(DMR p663)*.

**Suspect sarcoma** when bone pain and alkaline phosphatase rise markedly. The prognosis is then **poor** *(TOM p822)*."""),
        _sec("7. Viva Pearls & Must-Draw", """* **Hat, hearing, hips and denture:** ask about all four *(TOM p821-822)*.
* **Pain:** the most common complaint when there are symptoms, though many patients have none. **Places:** pelvis, spine, femur, skull; in the jaws, maxilla more than mandible *(TOM p821; DMR p662-663)*."""),
    ], [
        _cmp("Paget's Disease versus Fibrous Dysplasia (TOM p812-822)", "Feature|Paget's disease|Fibrous dysplasia", "Age|Over 40|Under 20 when active", "Side in the jaws|Bilateral|Usually unilateral", "Alkaline phosphatase|Markedly raised|Usually normal", "Process|Resorption then apposition|Fibrous replacement"),
        _cmp("Where the Books Differ (TOM p821-822; DMR p662-663)", "Point|TOM|DMR", "Bone pain|Consistent|Inconsistent", "Places|Britain, less in North America and Western Europe|Great Britain, Australia, less in North America"),
    ], "A stooped figure with a large skull, curved spine and bowed legs, and a broad flat palate beside it.", [
        "What is another name for Paget's disease?|Osteitis deformans [TOM p821; DMR p662]",
        "Who described it and when?|Sir James Paget, 1877 [TOM p821]",
        "What starts the disease?|An intense wave of osteoclastic activity [TOM p821; DMR p662]",
        "Evidence for the slow virus theory?|Intranuclear inclusions in abnormal osteoclasts [TOM p821]",
        "Inheritance?|Autosomal dominant with genetic heterogeneity [TOM p821]",
        "Usual age?|Over 40 years [TOM p821]",
        "First complaint in skull disease?|The need for a larger hat [TOM p821]",
        "Why is the patient deaf?|Petrous temporal bone compresses the cochlear nerve [TOM p821]",
        "Why are the bones warm?|Increased vascularity [TOM p821]",
        "What is the simian appearance?|Ape-like look from the face, waddling gait and short stature [TOM p822]",
        "Which jaw is affected more?|The maxilla, three times [TOM p822]",
        "Why does the denture not fit?|The alveolar ridge enlarges [TOM p822; DMR p662]",
        "Danger of extraction in the lytic phase?|Excessive bleeding from vascular bone [TOM p822; DMR p663]",
        "When is sarcoma suspected?|Marked rise in pain and alkaline phosphatase [TOM p822]",
        "Share developing osteosarcoma?|About 1 percent [DMR p663]"]),

    _topic("paget_radiographic", "Paget's Disease: Radiographic Features, Diagnosis and Management", _LONG, [
        "Three stages: radiolucent, granular or ground glass, dense cotton wool (TOM p822; DMR p664-666).",
        "Osteoporosis circumscripta in the skull (TOM p822; DMR p666).",
        "Lincoln's sign or black beard on the bone scan (TOM p822).",
        "Alkaline phosphatase raised; calcium and phosphorus normal; mosaic bone (TOM p823).",
        "Calcitonin and bisphosphonates; surgery; radiation (TOM p823; DMR p667)."
    ], "Alkaline phosphatase alone raised is Paget's; with calcium raised and phosphate low it is hyperparathyroidism (TOM p823).", [
        _lq([("L", "Describe the radiographic stages, laboratory findings, differential diagnosis and management of Paget's disease."),
             ("S", "(a) Radiographic features of Paget's disease; (b) Osteoporosis circumscripta; (c) Medical management of Paget's disease."),
             ("B", "(1) Cotton wool appearance; (2) Lincoln's sign; (3) Mosaic bone; (4) Hypercementosis.")]),
        _sec("2. Early Radiolucent Stage", """### Findings *(TOM p822; DMR p664-666)*
* **Inferior mandibular cortex** looks osteoporotic and **laminated**.
* **Posterior to the bicuspids:** fewer trabeculae, running **straight along the bone** with few intersections.
* **Anterior:** coarse trabeculae that intersect and leave large spaces. Coarse sparse trabeculae **converging to the midline** are highly suggestive.
* **Root resorption.** Loss of **lamina dura** *(DMR p664)*.
* **Skull: osteoporosis circumscripta**, a discrete lucency with an irregular margin and denser bone around it.
* **Lincoln's sign (black beard):** marked uptake through the **whole mandible** on bone scintigraphy *(TOM)*."""),
        _sec("3. Granular Stage", """### Ground Glass *(TOM p822; DMR p666)*
* Short, randomly oriented trabeculae, like fibrous dysplasia *(DMR)*.
* **Rounded dense patches**, a few millimeters to a centimeter, with no visible bone structure. Commoner in the **mandible** *(DMR)*."""),
        _sec("4. Dense Stage", """### Appositional Stage *(TOM p822-823; DMR p666)*
* **Cotton wool appearance:** rounded opaque patches that coalesce.
* Bone up to **four times its normal thickness**. Outer cortex thinned but intact, laminated on the occlusal film *(DMR)*.
* **Irregular alveolar enlargement; prognathic mandible.**
* **Hypercementosis**, loss of lamina dura and ligament space, and **ankylosis**.
* **Maxillary sinus:** may be encroached upon and **obliterated** *(TOM p822)*; the air space is **usually not diminished to a great extent** *(DMR p666)*. TOM itself says it "fails to reduce the air space" when comparing with fibrous dysplasia *(TOM p823)*.
* **Osteogenic sarcoma:** frank destruction, loss of margin on one side, soft tissue shadow.

The stages often **overlap** and are less clear in the jaws *(DMR p664)*."""),
        _sec("5. Laboratory Findings", """### Blood, Urine and Biopsy *(TOM p823; DMR p664)*

| Test | Result |
| :--- | :--- |
| **Serum alkaline phosphatase** | Raised, sometimes **200 or more KA units**; higher than in any other disorder *(DMR)* |
| **Calcium, phosphorus** | Normal |
| **Urinary hydroxyproline** | From 440 mg to **1 g per 24 hours** (as printed) |
| **Biopsy** | **Mosaic bone** |"""),
        _sec("6. Differential Diagnosis", """### Early Stage *(TOM p823; DMR p666)*

| Lesion | Difference |
| :--- | :--- |
| **Hyperparathyroidism** | Calcium **also** raised, phosphate lowered; overall radiolucency |
| **Osteoporosis** | Bone not enlarged, no straight linear trabeculae; normal blood |
| **Osteomalacia** | **Pseudofractures**; calcium and phosphorus low |
| **Multiple myeloma** | Painful; **punched out** skull lesions; Bence Jones protein |

### Mixed Stage *(TOM p823; DMR p666-667)*

| Lesion | Difference |
| :--- | :--- |
| **Osteogenic sarcoma** | 10 to 40 years; sunburst, Codman's triangle |
| **Cementifying and ossifying fibroma** | Younger; well-defined |
| **Fibrous dysplasia** | Younger; antrum reduced |
| **Osteoblastic metastasis** | Primary tumor |
| **Ossifying subperiosteal hematoma** | Under 15 years, recent trauma |
| **Ossifying post-surgical defect** | History of surgery |
| **Chronic osteomyelitis** | Rare in the maxilla |
| **Chondroma, chondrosarcoma** | Painful |
| **Metabolic disease** | Bone **not enlarged** *(DMR)* |

### Radiopaque Stage *(TOM p823; DMR p667)*
* **Florid osseous dysplasia:** only in the jaws, **above the inferior alveolar canal**, often with a radiolucent capsule.
* **Osteosclerosis, tori, osteoma:** small and confined to the jaw."""),
        _sec("7. Management", """### Medical *(TOM p823; DMR p667)*
* **Calcitonin:** parathyroid hormone antagonist from the thyroid; suppresses resorption, **relieves pain**, lowers alkaline phosphatase.
* **Bisphosphonates:** etidronate, pamidronate, alendronate, tiludronate, risedronate. They inhibit resorption and mineralization.
* **Sodium phosphate** *(TOM)*; DMR names **sodium etidronate** for the same action.
* **Mithramycin:** second line because of toxicity to osteoclasts. **Plicamycin:** inhibits osteoclasts.

### Other
**Surgery** for esthetics or deformity. **Radiation** in some cases *(TOM)*; for complications *(DMR)*."""),
        _sec("8. Viva Pearls & Must-Draw", """* **Lines first, granules next, cotton wool last** *(TOM p822; DMR p664-666)*.
* TOM lists mithramycin and plicamycin as two drugs. *Extra, not in the source:* they are two names of the same drug.
* TOM Fig. 31.23, in the Paget section, is captioned as a patient with **fibrous dysplasia** *(TOM p822)*."""),
    ], [
        _cmp("Blood Chemistry (TOM p823; DMR p666)", "Disease|Alkaline phosphatase|Calcium|Phosphate", "Paget's disease|Raised|Normal|Normal", "Hyperparathyroidism|Raised|Raised|Lowered", "Osteomalacia|Not given|Lowered|Lowered", "Osteoporosis|Normal|Normal|Normal"),
        _cmp("Cotton Wool: Paget's versus Florid Osseous Dysplasia (TOM p823-824; DMR p667)", "Feature|Paget's disease|Florid osseous dysplasia", "Bones|Many|Jaws only", "Mandible|Whole|Above the alveolar canal", "Capsule|Absent|Radiolucent capsule", "Alkaline phosphatase|Raised|Not raised"),
    ], "Three mandible segments: straight horizontal trabeculae, granular bone, and cotton wool patches with hypercementosed roots.", [
        "Three radiographic stages?|Radiolucent, granular, dense radiopaque [TOM p822; DMR p664-666]",
        "Trabecular pattern in early disease?|Few trabeculae running straight along the bone [TOM p822; DMR p664]",
        "What is osteoporosis circumscripta?|A discrete lytic area in the skull [TOM p822; DMR p666]",
        "What is Lincoln's sign?|Uptake through the whole mandible on a bone scan [TOM p822]",
        "What is the other name of Lincoln's sign?|Black beard [TOM p822]",
        "Late appearance?|Cotton wool [TOM p822; DMR p666]",
        "How thick may the bone become?|Four times normal [TOM p822; DMR p666]",
        "Change at the roots?|Hypercementosis and ankylosis [TOM p822; DMR p666]",
        "Which serum value is raised?|Alkaline phosphatase [TOM p823; DMR p664]",
        "Which urine value is raised?|Hydroxyproline [TOM p823; DMR p664]",
        "Histologic pattern?|Mosaic bone [TOM p823]",
        "Distinguish it from osteomalacia.|Osteomalacia has pseudofractures and low calcium and phosphorus [TOM p823; DMR p666]",
        "Two actions of calcitonin?|Suppresses resorption and relieves pain [TOM p823; DMR p667]",
        "Name three bisphosphonates.|Etidronate, pamidronate and alendronate [TOM p823]",
        "Why is mithramycin second line?|It is toxic [TOM p823]",
        "Signs of sarcomatous change?|Bone destruction, lost margin and soft tissue shadow [TOM p823; DMR p666]"]),

    _topic("florid_osseous_dysplasia", "Florid Osseous Dysplasia", _LONG, [
        "A widespread form of periapical dysplasia from cells near the periodontal ligament (TOM p823).",
        "Females, mean age 42 years, predilection for blacks (TOM p823).",
        "All four quadrants, bilateral, above the inferior alveolar canal (TOM p824).",
        "Radiolucent, mixed, radiopaque stages; radiolucent capsule and cortical rim (TOM p824).",
        "Keep the teeth and the mouth clean; healing is poor (TOM p824)."
    ], "Do not extract or biopsy lightly. After tooth loss this bone heals poorly and osteomyelitis may follow (TOM p824).", [
        _lq([("L", "Describe the clinical features, radiographic stages, differential diagnosis and management of florid osseous dysplasia."),
             ("S", "(a) Florid osseous dysplasia (TB); (b) Florid osseous dysplasia versus Paget's disease; (c) Periapical cemental dysplasia: where it is described."),
             ("B", "(1) Synonyms; (2) Target appearance; (3) Radiolucent capsule; (4) Robinson's definition.")],
            [("Florid osseous dysplasia (Robinson)", "an abnormal reaction of bone to irritation or stimulation", "TOM p823")], _BOOK),
        _sec("2. Nature and Names", """### Nature *(TOM p823)*
* **Widespread form of periapical dysplasia**, from cells in or near the **periodontal ligament space**.
* Normal bone is replaced by **fibrous tissue** with cementum-like material, bone or both.
* **Autosomal dominant.** Robinson's term includes chronic diffuse sclerosing osteomyelitis and sclerotic cemental masses.

### Synonyms *(TOM p823; DMR p667)*
Chronic sclerosing osteomyelitis, sclerosing osteitis, multiple enostosis, sclerotic cemental masses. DMR adds gigantiform cementoma, florid cemento-osseous dysplasia, familial multiple cementomas."""),
        _sec("3. Clinical Features", """### Findings *(TOM p823-824)*
* **Females**, middle age, **mean 42 years**; predilection for **blacks**. The text says "exclusively"; the summary box says F > M.
* Restricted to the jaws; **mandible** most.
* **Painless expansion** of the alveolar process; sometimes intermittent, poorly localized pain.
* Teeth are **vital**.
* **Secondary infection:** osteomyelitis, mucosal ulcer, fistulous tract."""),
        _sec("4. Radiographic Features", """### General *(TOM p824)*
* **Bilateral, both jaws, all four quadrants; above the inferior alveolar nerve canal.**
* Each lesion up to **2 to 3 cm**, well-defined, with a **radiolucent capsule and a cortical rim**. May extend to the ramus or sinus.
* **Hypercementosis** and wide periodontal ligament space.

### Three Stages *(TOM p824)*

| Stage | Appearance |
| :--- | :--- |
| **Radiolucent** | Well-defined lucency over the apex |
| **Mixed** | Dense masses inside the lucency; **target appearance** |
| **Radiopaque** | Multiple opacities, separated from teeth by the ligament space; **cotton wool** |"""),
        _sec("5. Diagnosis and Differential Diagnosis", """### Diagnosis *(TOM p824)*
Painless expansion with mixed or opaque lesions in **four quadrants** and active hypercementosis.

### Differential Diagnosis *(TOM p824)*

| Lesion | Difference |
| :--- | :--- |
| **Paget's disease** | No capsule; raised alkaline phosphatase; **entire mandible** |
| **Chronic sclerosing osteomyelitis** | Signs of infection |
| **Osteopetrosis** | Skull thickened, diffuse opacity, bone **enlarged** |"""),
        _sec("6. Management", """### Treatment *(TOM p824)*
* **Effective oral hygiene**, since healing is poor and osteomyelitis may follow tooth loss.
* **Recontouring** of superficial lesions near the crest, to fit a denture or prevent ulceration."""),
        _sec("7. Related Lesions Described Elsewhere", """### Where to Read Them
* **Periapical cemental dysplasia:** TOM Chapter 11, Odontogenic Tumor of Jaw *(TOM p823)*; DMR Chapter 26 *(DMR p667)*. The textbook's second long question for this chapter is on it *(TOM p841)*. DMR's synonyms: cementoma, fibrocementoma, sclerosing cementum, periapical osteofibrosis, periapical fibrous dysplasia, periapical fibro-osteoma and "periapical fibrosarcoma" (as printed).
* **Giant cell lesions of hyperparathyroidism:** TOM Chapter 33 *(TOM p823)*; DMR Chapter 29 *(DMR p667)*."""),
        _sec("8. Viva Pearls & Must-Draw", """* **Four quadrants, above the canal, with a capsule** *(TOM p824)*.
* The synonym "chronic sclerosing osteomyelitis" also appears in the differential list. The books use it both ways *(TOM p823-824)*."""),
    ], [
        _cmp("Florid Osseous Dysplasia versus Paget's Disease (TOM p824)", "Feature|Florid osseous dysplasia|Paget's disease", "Capsule|Radiolucent, with cortical rim|None", "Alkaline phosphatase|Not raised|Raised", "Mandible|Above the canal|Entire"),
        _cmp("Three Stages (TOM p824)", "Stage|Film", "Radiolucent|Lucency over the apex", "Mixed|Target appearance", "Radiopaque|Cotton wool"),
    ], "A panoramic outline with capsulated opacities in all four quadrants, all above the inferior alveolar canal.", [
        "What is it a widespread form of?|Periapical dysplasia [TOM p823]",
        "Cell of origin?|Cells in or near the periodontal ligament space [TOM p823]",
        "Mean age?|42 years [TOM p823]",
        "Sex most affected?|Females [TOM p823]",
        "Are the teeth vital?|Yes [TOM p824]",
        "Where do lesions lie in relation to the canal?|Above the inferior alveolar canal [TOM p824]",
        "How many quadrants?|All four [TOM p824]",
        "Maximum size of one lesion?|2 to 3 cm [TOM p824]",
        "What surrounds each lesion?|A radiolucent capsule and a cortical rim [TOM p824]",
        "What is the target appearance?|A central calcified mass in a radiolucent lesion [TOM p824]",
        "Late appearance?|Cotton wool [TOM p824]",
        "Why stress oral hygiene?|Poor healing and osteomyelitis follow tooth loss [TOM p824]",
        "When is recontouring needed?|For a denture or to prevent ulceration [TOM p824]",
        "Where is periapical cemental dysplasia described?|TOM Chapter 11 and DMR Chapter 26 [TOM p823; DMR p667]"]),

    _topic("cemento_ossifying_fibroma", "Cemento-ossifying Fibroma", _LONG, [
        "Benign osteogenic neoplasm; one entity since WHO 1992 (TOM p824).",
        "Females, 3rd to 4th decade; mandibular premolar-molar area (TOM p824).",
        "Well-defined, thin radiolucent capsule line, sometimes a sclerotic border (TOM p825).",
        "Concentric growth; thinned but intact cortex; wispy or snowflake pattern (TOM p825).",
        "Enucleation; resection if the inferior border or sinus is involved (TOM p827)."
    ], "It grows like a ball, equally in all directions, and shells out. Fibrous dysplasia does neither (TOM p816, p825).", [
        _lq([("L", "Describe the nomenclature, clinical features, radiographic features, differential diagnosis and management of cemento-ossifying fibroma."),
             ("S", "(a) Nomenclature of cemento-ossifying fibroma; (b) Radiographic features of ossifying fibroma; (c) Cemento-ossifying fibroma versus cementoblastoma."),
             ("B", "(1) Giant ossifying fibroma; (2) Flocculent pattern; (3) WHO 1992; (4) Origin.")],
            [("Cemento-ossifying fibroma", "It is a benign neoplasm that is osteogenic (non-odontogenic), well-defined and rarely encapsulated, consisting of fibrous tissue with variable amounts of mineralized material similar to bone and/or cementum.", "TOM p824")]),
        _sec("2. Nomenclature", """### One Lesion, Three Names *(TOM p824)*
* First described by **Montgomery, 1927**. **Hamner** first used the terms cementifying and ossifying fibroma, by the tissue seen.
* The names have little practical value: many lesions hold **both** tissues and behave alike. They lie on a **spectrum from bone to cementum**.
* **Waldron:** the common progenitor cell is in the **periodontium**.
* **WHO 1992** joined them as **cemento-ossifying fibroma**.
* Chromosomal abnormalities are known; the mechanism is not."""),
        _sec("3. Clinical Features", """### Findings *(TOM p824-825)*

| Feature | Detail |
| :--- | :--- |
| **Age, sex** | **Females, 3rd or 4th decade** |
| **Mandible** | **Premolar-molar**, above the inferior alveolar canal |
| **Maxilla** | Canine fossa and zygomatic arch |
| **Elsewhere** | Orbitofrontal bone, nasopharynx, sinuses, skull base; not outside the craniofacial complex |
| **Symptoms** | Facial asymmetry; in the maxilla **nasal stuffiness and epiphora**; exophthalmos, visual disturbance |
| **Giant ossifying fibroma** | Over **80 mm** |
| **Growth** | Slow, then sometimes rapid; **cortex and mucosa intact**; teeth displaced |"""),
        _sec("4. Radiographic Features", """### Periphery and Interior *(TOM p825)*
* **Well-defined.** A **thin radiolucent line** (fibrous capsule); sometimes a sclerotic border.
* **Early:** solitary cyst-like lucency, no periosteal reaction. **Later:** mixed.
* **Bone type:** like fibrous dysplasia, **wispy** (stretched tufts of cotton) or **flocculent** (large heavy snowflakes).
* **Cementum type:** solid amorphous opacities (**cementicles**).

### Effects *(TOM p825-826)*
* **Concentric growth**, outward equally in all directions.
* Outer cortex displaced and thinned but **intact**. Inferior cortex bowed or eroded; canal displaced.
* May fill the **maxillary sinus**, but a **bony partition always remains**. Globe and teeth displaced.
* **Lamina dura** usually missing; roots may be resorbed.

DMR sends this lesion to its Ch 26 *(DMR p667)*; its films show fine internal calcification with displaced unerupted teeth in a 9-year-old, and a large mature opaque lesion *(DMR p668)*."""),
        _sec("5. Diagnosis", """### Biopsy *(TOM p826)*
Many **fibroblasts with flat elongated nuclei** in interlacing collagen; **Chinese letter shaped** islands of bone or calcification. The clinical picture is not specific."""),
        _sec("6. Differential Diagnosis", """### Early Radiolucent Stage *(TOM p826)*

| Lesion | Difference |
| :--- | :--- |
| **Socket, residual cyst** | History of extraction or surgery |
| **Primordial cyst** | Missing permanent tooth |
| **Ameloblastoma** | Most posterior mandible; lip paresthesia; multilocular |
| **Periapical cemental dysplasia** | Older; vital **lower incisors** |
| **Adenomatoid odontogenic tumor** | Young; impacted maxillary canine |

### Mixed Stage *(TOM p826-827)*

| Lesion | Difference |
| :--- | :--- |
| **Calcifying epithelial odontogenic tumor** | Posterior body and ramus |
| **Osteoid osteoma** | Males under 30; **night pain**; lucency with a sclerotic halo |
| **Osteoblastoma** | Bone to stroma 1:1; atypia, mitoses |
| **Osteosarcoma** | Aggressive; destroys cortex, spreads along the ligament |
| **Benign cementoblastoma** | 2nd to 3rd decade; **attached to the root**; radiolucent halo; pain |
| **Juvenile ossifying fibroma** | Under 15; maxilla; rapid; no capsule |
| **Osteoblastic metastasis, chondrosarcoma** | Ill-defined; periosteal bone; rapid |
| **Paget's disease** | Cotton wool, enlarged bone |
| **Fibrous dysplasia** | Evenly granular, ill-defined; root resorption rare |

### Mature Stage *(TOM p827)*

| Lesion | Difference |
| :--- | :--- |
| **Periapical hypercementosis** | Attached to the root, inside the ligament space |
| **Condensing osteitis** | **Non-vital** tooth, no radiolucent rim |
| **Idiopathic osteosclerosis** | Irregular shape, no rim |
| **Complex odontoma** | Uneven density, seldom periapical |"""),
        _sec("7. Management", """### Treatment *(TOM p827)*
* **Conservative enucleation:** small, clinically encapsulated lesions.
* **Resection:** inferior border involved or extension into the maxillary sinus."""),
        _sec("8. Viva Pearls & Must-Draw", """* **Capsule line, concentric growth, intact cortex** *(TOM p825)*.
* TOM p827 says fibrous dysplasia is commoner in the **mandible**; TOM p813 and p816 and DMR p652 say **maxilla**. Use the maxilla.
* TOM p824 calls the lesion "rarely encapsulated", yet p825 and p827 describe a radiolucent fibrous capsule."""),
    ], [
        _cmp("Cemento-ossifying Fibroma versus Cementoblastoma (TOM p827)", "Feature|Cemento-ossifying fibroma|Cementoblastoma", "Age|3rd to 4th decade|2nd to 3rd decade", "Root|Not attached|Attached", "Pain|Usually none|Sometimes", "Film|Mixed, thin capsule line|Opaque with radiolucent halo"),
        _cmp("Adult versus Juvenile Lesion (TOM p827)", "Feature|Cemento-ossifying|Juvenile ossifying", "Age|3rd to 4th decade|Under 15", "Jaw|Mandible|Maxilla", "Growth|Usually slow|Rapid", "Capsule|Fibrous capsule|None"),
    ], "A mandible with a round mixed lesion, a thin radiolucent rim, bowed intact lower cortex and displaced canal, with concentric arrows.", [
        "Who first described ossifying fibroma of the jaws?|Montgomery, in 1927 [TOM p824]",
        "Who proposed origin in the periodontium?|Waldron [TOM p824]",
        "What did the WHO do in 1992?|Joined the two lesions as cemento-ossifying fibroma [TOM p824]",
        "Usual patient?|A woman in the third or fourth decade [TOM p824]",
        "Usual jaw site?|Mandibular molar-premolar area above the canal [TOM p824]",
        "When is it called giant?|Over 80 mm [TOM p825]",
        "What does the thin radiolucent line represent?|A fibrous capsule [TOM p825]",
        "What is a flocculent pattern?|Like large, heavy snowflakes [TOM p825]",
        "What is a wispy pattern?|Like stretched tufts of cotton [TOM p825]",
        "How does it grow?|Concentrically, equally in all directions [TOM p825]",
        "What always remains in the sinus?|A bony partition between sinus and tumor [TOM p825]",
        "Biopsy shape of the bone islands?|Chinese letter shape [TOM p826]",
        "Which lesion is attached to the root?|Benign cementoblastoma [TOM p827]",
        "Which lesion hurts at night?|Osteoid osteoma [TOM p826]",
        "When is resection advised?|Inferior border involvement or sinus extension [TOM p827]"]),

    _topic("peripheral_ossifying_fibroma", "Peripheral Ossifying Fibroma", _SHORT, [
        "Tumor-like growth of the oral soft tissues (TOM p827).",
        "Linked to sharp teeth, rough restorations and ill-fitting dentures (TOM p827).",
        "Reddish brown, firm, pedunculated or sessile; may be ulcerated (TOM p827).",
        "Superficial bone erosion; calcification on low penetration films (TOM p827-828).",
        "No separate treatment text is given for this lesion (TOM p828)."
    ], "Take the film with low penetration, or the fine calcification inside the lump will be missed (TOM p828).", [
        _lq([("L", "Describe the etiology, clinical and radiographic features of peripheral ossifying fibroma."),
             ("S", "(a) Peripheral ossifying fibroma; (b) Radiographic features of peripheral ossifying fibroma."),
             ("B", "(1) Irritants; (2) Low penetration film.")],
            [("Peripheral ossifying fibroma", "It presents as a tumor-like growth of the oral soft tissues and is often associated with sharp teeth, rough restoration, and ill-fitting dentures.", "TOM p827")]),
        _sec("2. Clinical Features", """### Findings *(TOM p827)*
* The central lesion is intraosseous, but gum and soft tissue forms are described.
* **Reddish brown, firm, pedunculated or sessile** mass at the **site of trauma**.
* May be excrescent, **ulcerated**, painful and friable, and **bleeds on touch**. The ulcer often brings the patient.
* Adjacent teeth may be **mobile**."""),
        _sec("3. Radiographic Features and Diagnosis", """### Findings *(TOM p827-828)*
* **Edentulous patients:** superficial **erosion** of the underlying bone.
* **Low penetration intraoral film:** varying **calcification** within the lesion.
* The clinical picture is not specific; erosion with calcification is the clue."""),
        _sec("4. What the Book Leaves Out", """### Gap *(TOM p828)*
No biopsy, differential diagnosis or management is given under this heading, and DMR Ch 28 has no section on it. Nothing has been added here."""),
        _sec("5. Viva Pearls & Must-Draw", """* **Trauma, red-brown lump, erosion below, calcium within** *(TOM p827-828)*."""),
    ], [
        _cmp("Central versus Peripheral Lesion (TOM p824-828)", "Feature|Cemento-ossifying fibroma|Peripheral ossifying fibroma", "Site|Within bone|Soft tissue", "Cause|Neoplasm|Associated with irritation", "Mucosa|Intact|May be ulcerated", "Bone|Expanded|Superficial erosion"),
    ], "A gingival lump on a stalk beside a rough restoration, with fine calcified specks inside and a shallow bone erosion below.", [
        "What is a peripheral ossifying fibroma?|A tumor-like growth of the oral soft tissues [TOM p827]",
        "Name three associated irritants.|Sharp teeth, rough restorations and ill-fitting dentures [TOM p827]",
        "Color and consistency?|Reddish brown and firm [TOM p827]",
        "How is it attached?|By a stalk or a broad base [TOM p827]",
        "Where does it form?|At the site of trauma [TOM p827]",
        "What often brings the patient?|Ulceration of the surface [TOM p827]",
        "What happens on touch?|It bleeds [TOM p827]",
        "Effect on adjacent teeth?|They may be mobile [TOM p827]",
        "Bone change in edentulous patients?|Superficial erosion [TOM p827]",
        "Which film shows the calcification?|An intraoral film of low penetration [TOM p828]",
        "Radiologic clue to diagnosis?|Bone erosion with calcification in the lesion [TOM p828]",
        "Is the clinical diagnosis specific?|No [TOM p828]"]),

    _topic("osteoporosis", "Osteoporosis", _LONG, [
        "Low bone mass; rarefaction from deficient matrix (TOM p828; DMR p669).",
        "Primary with aging; secondary from drugs, malnutrition, hormones (TOM p828; DMR p669).",
        "Fractures of forearm, spine and hip (TOM p829; DMR p669).",
        "Thin inferior cortex and lamina dura; wedge-shaped vertebrae (TOM p829; DMR p669).",
        "Estrogen, calcium, bisphosphonates, exercise; DEXA measures density (TOM p830; DMR p669)."
    ], "Use the teeth as the standard of density. If they stand out against pale bone and the lower border is thin, think of osteoporosis (DMR p669).", [
        _lq([("L", "Discuss osteoporosis under types, mechanism of bone loss, clinical and radiographic features and management."),
             ("S", "(a) Mechanism of bone loss in osteoporosis; (b) Radiographic features in the jaws; (c) Drugs in osteoporosis."),
             ("B", "(1) Colles' fracture; (2) Osteopenia; (3) DEXA; (4) Secondary osteoporosis.")],
            [("Osteoporosis", "It is a generalized decrease in the bone mass in which the histological appearance of the bone is normal.", "DMR p669"),
             ("Osteoporosis", "It is characterized by low bone mass and micro-architectural bone fragility.", "TOM p828"),
             ("Osteoporosis (by density)", "a condition when the concentration of bone (mineral) lies more than two standard deviation below the corresponding values for the age, when matched with normal value.", "TOM p829"),
             ("Skeletal osteopenia", "A decrease in bone mass from unbalanced system in which there is decreased bone formation or increased bone resorption, is designated as skeletal osteopenia.", "TOM p829")]),
        _sec("2. Types", """### Primary and Secondary *(TOM p828; DMR p669)*

| Type | Cause |
| :--- | :--- |
| **Primary** | Aging. Bone mass rises to **35 to 40 years**, then slowly declines *(DMR)* |
| **Secondary** | **Corticosteroid or heparin** therapy, malnutrition, scurvy; hormonal imbalance, inactivity *(DMR)* |

The name osteoporosis is used when bone loss comes with **pain, deformity or fracture**; before that it is **osteopenia** *(TOM p829)*."""),
        _sec("3. Mechanism of Bone Loss", """### Causes *(TOM p828-829)*

| Cause | How bone is lost |
| :--- | :--- |
| **Imbalance** | More resorption, less formation, or both |
| **Postmenopausal** | Fall in **estrogen**; formation lags behind resorption |
| **Senile** (over 60) | Less calcium and vitamin D absorbed; less anabolic hormone, muscle protein and blood flow; small **thrombi** plug vessels |
| **Cushing's syndrome** | **Cortisol** limits matrix made by osteoblasts and promotes **osteoclast** formation |
| **Drugs** | Cortisone, as in Cushing's; **contraceptives** raise cortisol. Together: abnormal megakaryocytes, sticky platelets, thrombi |
| **Malnutrition** | Too little **protein** (diet, colitis) for matrix. **Vitamin C** lack: weak sinusoids rupture, blood pools, hypoxia |
| **Stress** | Progesterone compounds and cortisol form thrombi |
| **Thyrotoxic** | Usually children; thyroxin makes steroid action more efficient |"""),
        _sec("4. Clinical Features", """### General *(TOM p829; DMR p669)*
* Most at risk: **postmenopausal women** *(DMR)*.
* **Fractures:** forearm (Colles'), spine, hip; ribs *(DMR)*.
* **Loss of height** from a shorter trunk. Severe pain on movement; affected vertebrae **painful on percussion**.
* **Osteomyelitis**, as the bone is relatively avascular.

### Oral Manifestations *(TOM p829; DMR p669)*
* **Osteomyelitis** and **jaw fracture during extraction**.
* Enamel hypoplasia, dentinal defects, arrested roots, delayed eruption, early loss, missing or malformed teeth, caries."""),
        _sec("5. Radiographic Features", """### Jaws and Spine *(TOM p829; DMR p669)*
* Overall **reduced density**, judged against the teeth *(DMR)*.
* **Thin inferior mandibular cortex**; thin **lamina dura**.
* Fewer trabeculae, **least evident in the alveolar process** because the teeth load it. Those left follow lines of stress, or lie radially with wide spaces *(TOM)*.
* Nasal fossa and maxillary sinus outlines are **less distinct**.
* **Wedge-shaped vertebrae** on the lateral film.
* **DEXA and quantitative CT** measure bone mineral density better than plain films *(DMR)*."""),
        _sec("6. Diagnosis", """### Laboratory and Differential *(TOM p829; DMR p669)*
* Anemia, hepatomegaly, low RBC count, raised phosphatase. **Biopsy:** prominent osteoblasts, few osteoclasts, disordered trabeculae *(TOM)*.
* **Infantile cortical hyperostosis:** few bones, specific history, **subperiosteal** new bone."""),
        _sec("7. Management", """### Treatment *(TOM p830; DMR p669)*

| Measure | Detail |
| :--- | :--- |
| **Lifestyle** | Good nutrition, exercise, no smoking or alcohol |
| **Calcium** | **1000 mg/day** |
| **Hormone replacement** | **Estrogen, choice for prevention.** Add **progesterone** if the uterus is intact, to lower endometrial cancer risk |
| **Bisphosphonates** | Pyrophosphate analogs; bind bone, are taken up by osteoclasts and **kill them** |
| **Alendronate** | Printed as **110 mg daily** with calcium |
| **Etidronate** | **400 mg daily for 2 weeks**, then 13 weeks of calcium |
| **Others** | Stanozolol, vitamin D. **Calcitonin** injection, rarely used: hot flushes, nausea |
| **Dental** | Ridge grafts and implants; plaque control, removal of local factors, antibiotics in early onset periodontitis |

*Extra, not in the source:* the usual daily dose of alendronate for treatment is 10 mg. Check a pharmacology text before quoting 110 mg."""),
        _sec("8. A Caution on This Section", """### Mixed Descriptions *(TOM p828-829; DMR p669)*
Both books place facts here that match their account of **osteopetrosis**: persistent **calcified cartilage** filling the marrow, a **congenital autosomal recessive form fatal in early life**, marrow loss with anemia, RBC count below 1,000,000 (printed "per cubic meter" in DMR), hepatomegaly, and few osteoclasts. They are recorded as printed. In a viva, give them under osteopetrosis *(TOM p831-832; DMR p671-672)*."""),
        _sec("9. Viva Pearls & Must-Draw", """* **Wrist, spine, hip** are the three fractures *(TOM p829; DMR p669)*.
* **Histology is normal; there is just less bone** *(DMR p669)*."""),
    ], [
        _cmp("Primary versus Secondary (TOM p828; DMR p669)", "Feature|Primary|Secondary", "Cause|Aging|Drugs, malnutrition, hormones, inactivity", "Example|Senile osteoporosis|Corticosteroid therapy"),
        _cmp("Osteoporosis versus Osteopetrosis (TOM p828-832; DMR p669-673)", "Feature|Osteoporosis|Osteopetrosis", "Bone mass|Reduced|Increased", "Cortex|Thin|Thick", "Usual patient|Postmenopausal woman|Infant or child, milder adult form"),
    ], "A mandible with a thin lower cortex and sparse trabeculae, and a lateral spine with one wedge-shaped vertebra.", [
        "Define osteoporosis.|A generalized decrease in bone mass with normal histology [DMR p669]",
        "Two types?|Primary and secondary [TOM p828; DMR p669]",
        "Until what age does bone mass increase?|About 35 to 40 years [DMR p669]",
        "Which two drugs cause the secondary type?|Corticosteroids and heparin [TOM p828; DMR p669]",
        "Which hormone falls after menopause?|Estrogen [TOM p829]",
        "Two effects of excess cortisol?|Less matrix formed and more osteoclasts [TOM p829]",
        "Three typical fracture sites?|Forearm, spine and hip [TOM p829; DMR p669]",
        "Why does the patient lose height?|The trunk shortens [TOM p829; DMR p669]",
        "Shape of affected vertebrae?|Wedge [TOM p829; DMR p669]",
        "Where is trabecular loss least evident?|In the alveolar process [TOM p829; DMR p669]",
        "Two tests of bone mineral density?|DEXA and quantitative CT [DMR p669]",
        "Daily calcium dose?|1000 mg [TOM p830]",
        "Why add progesterone to estrogen?|To reduce the risk of endometrial carcinoma [TOM p830]",
        "How do bisphosphonates act?|Osteoclasts ingest them and die [TOM p830]",
        "Etidronate regimen?|400 mg daily for 2 weeks, then calcium for 13 weeks [TOM p830]"]),

    _topic("infantile_cortical_hyperostosis", "Infantile Cortical Hyperostosis (Caffey's Disease)", _SHORT, [
        "Caffey's disease, Caffey-Silverman syndrome; 1945 (TOM p830).",
        "Autosomal dominant and sporadic forms (TOM p830; DMR p669).",
        "Average onset 9 weeks; before 6 months (TOM p830; DMR p671).",
        "Mandible and clavicle; bilateral; fever and irritability (TOM p830; DMR p671).",
        "Thick laminated inferior cortex; no specific treatment (TOM p831; DMR p671)."
    ], "A feverish, irritable baby under 6 months with a swollen jaw on both sides and a layered lower border has Caffey's disease (TOM p830-831).", [
        _lq([("L", "Describe the etiology, clinical features, radiographic features and differential diagnosis of infantile cortical hyperostosis."),
             ("S", "(a) Caffey's disease; (b) Radiographic features of Caffey's disease; (c) Caffey's disease versus osteomyelitis."),
             ("B", "(1) Two forms; (2) Commonest bones; (3) Laboratory findings.")],
            [("Infantile cortical hyperostosis", "It is characterized by unusual cortical thickening of certain bones and it occurs in two forms, i.e. autosomal dominant form and sporadic form.", "TOM p830")]),
        _sec("2. Etiology", """### Theories *(TOM p830)*
* **Embryonic osteodysgenesis** from a local defect in blood supply.
* **Inherited arteriolar defect:** hypoxia, focal necrosis of soft tissue, periosteal proliferation.
* **Allergy:** edema lifts the periosteum and calcium is laid down.
* **Hereditary:** autosomal dominant."""),
        _sec("3. Clinical Features", """### Findings *(TOM p830; DMR p671)*
* **Average onset 9 weeks**, most before **6 months**; sexes equal.
* **Mandible, clavicle**, scapula, frontal bone, ulna; **bilateral**.
* **Fever and hyperirritability.** Sudden soft tissue swelling, warm and tender, **without inflammation of the skin**. It subsides slowly and may **recur** there or elsewhere.
* Pseudoparalysis, pleurisy, dysphagia (TOM prints "dysphasia").
* **Jaws:** residual asymmetry at the **angle and ramus**, malocclusion, enamel hypoplasia."""),
        _sec("4. Radiographic Features and Laboratory", """### Radiographs *(TOM p830-831; DMR p671)*
* Bone changes appear **only after the swelling has subsided**.
* **Thick inferior cortex** from subperiosteal new bone, sometimes **laminated**; smooth or irregular surface.
* Whole mandibular body enlarged and evenly denser. **Lamina dura and follicle cortices normal.**

### Laboratory *(TOM p831; DMR p671)*
Anemia, leukocytosis, monocytosis, **raised ESR** and alkaline phosphatase."""),
        _sec("5. Differential Diagnosis", """### Differences *(TOM p831; DMR p671)*

| Lesion | Difference |
| :--- | :--- |
| **Callus** | Unilateral or asymmetrical |
| **Osteoma** | Rare so young |
| **Cherubism** | Multilocular lucency; no cortical thickening |
| **Osteoporosis** | Cancellous bone affected |
| **Osteomyelitis** | Rare below 6 months; not the whole mandible |
| **Periostitis** | Unilateral, with a cause; lamination **only at the inferior margin** |
| **Fibrous dysplasia** | Change **within** the bone; Caffey's is **added to** it |
| **Hypovitaminosis A** | Metacarpals; over 1 year |"""),
        _sec("6. Management", """### Treatment *(TOM p831)*
**No specific treatment.**"""),
        _sec("7. Viva Pearls & Must-Draw", """* **Swelling first, film later** *(TOM p830; DMR p671)*.
* *Extra, not in the source:* cortical hyperostosis is usually linked with excess vitamin A. Both books print "**hypo**vitaminosis A" *(TOM p831; DMR p671)*."""),
    ], [
        _cmp("Caffey's Disease versus Periostitis (TOM p831; DMR p671)", "Feature|Caffey's disease|Periostitis", "Side|Bilateral|Unilateral, localized", "Cause|None visible|Underlying cause seen", "Lamination|All over the bone surface|Inferior margin only"),
    ], "A small mandible with onion-like layers of new bone along the whole lower border on both sides.", [
        "Give two other names.|Caffey's disease and Caffey-Silverman syndrome [TOM p830; DMR p669]",
        "When was it described in detail?|1945 [TOM p830]",
        "Average age of onset?|9 weeks [TOM p830]",
        "Upper age for most cases?|6 months [TOM p830; DMR p671]",
        "Two most common bones?|Clavicle and mandible [TOM p830]",
        "General symptoms?|Fever and hyperirritability [TOM p830; DMR p671]",
        "When do bone changes appear on film?|After the swelling subsides [TOM p830; DMR p671]",
        "Where is the new bone laid?|Beneath the periosteum [TOM p831; DMR p671]",
        "What happens to the lamina dura?|It stays normal [TOM p831; DMR p671]",
        "Blood findings?|Anemia, leukocytosis, monocytosis, raised ESR and alkaline phosphatase [TOM p831; DMR p671]",
        "How does it differ from fibrous dysplasia?|Bone is added outside, not changed within [TOM p831; DMR p671]",
        "Treatment?|None specific [TOM p831]"]),

    _topic("osteopetrosis", "Osteopetrosis", _LONG, [
        "Marble bone, Albers-Schonberg disease, osteosclerosis fragilis generalisata (TOM p831).",
        "Osteoclast defect: dense but brittle bone (TOM p831; DMR p671).",
        "Infantile malignant recessive form; benign dominant adult form (TOM p831; DMR p671-672).",
        "Anemia, big liver and spleen, blindness, deafness, facial palsy (TOM p831; DMR p672).",
        "Marble bone on film; marrow transplant; avoid extraction (TOM p831-833; DMR p673)."
    ], "Too much bone, too little marrow, too little blood supply. An extraction can end in osteomyelitis or a fractured jaw (TOM p831-833).", [
        _lq([("L", "Discuss osteopetrosis under types, clinical features, oral manifestations, radiographic features and management."),
             ("S", "(a) Types of osteopetrosis; (b) Oral manifestations of osteopetrosis; (c) Radiographic features of osteopetrosis."),
             ("B", "(1) Marble bone disease; (2) Bladder of lard; (3) Melorheostosis; (4) Extraction in osteopetrosis.")],
            [("Osteopetrosis", "This is a disorder of the bone that results from a defect in the differentiation and function of the osteoclasts, leading to abnormal formation of the primary skeleton and a generalized increase in bone mass.", "DMR p671")]),
        _sec("2. Nature and Types", """### Nature *(TOM p831; DMR p671)*
**Endosteal** bone is laid down without matching resorption, because normal **osteoclasts** do not form. Bone is dense, hard and **brittle**. Filled marrow spaces harm blood formation and narrow foramina compress cranial nerves.

### Types

| TOM p831 | DMR p671-672 |
| :--- | :--- |
| **Infantile (malignant)**, recessive; rarely lives beyond **2 years** | **Severe recessive** (congenital); the same |
| **Intermediate**, recessive; fracture at the end of the first decade | **Mild recessive**; unerupted teeth, prognathism, fractures, osteomyelitis |
| **Transient**, recessive; resolves without therapy | Not listed |
| **Adult (benign)**, dominant; skeletal signs, little defect | **Benign dominant (tarda)**; mandibular osteomyelitis common |"""),
        _sec("3. Clinical Features", """### Findings *(TOM p831; DMR p672)*
* **Skeleton:** poor development, bent long bones, badly healed pathological fractures.
* **Narrow foramina:** loss of hearing and vision, **facial palsy**; vestibular dysfunction *(DMR)*.
* **Marrow displaced:** **anemia**; liver, spleen and nodes take over, so **hepatosplenomegaly**.
* **Frontal bossing**, obliterated sinuses, hydrocephalus, mental retardation.
* **Benign form:** often without symptoms, found by accident or by a fracture *(DMR)*.
* **Prognosis:** very poor in the infantile form *(TOM)*."""),
        _sec("4. Oral Manifestations", """### Jaws and Teeth *(TOM p831; DMR p672)*
* **Osteomyelitis**, mostly **mandibular**, from marrow fibrosis and poor blood supply; may follow dental or periodontal disease *(DMR)*.
* **Teeth:** enamel hypoplasia, defective dentin, small pulps, caries; delayed eruption, early loss, malformed roots and crowns, ankylosis *(DMR)*."""),
        _sec("5. Radiographic Features", """### Findings *(TOM p831-832; DMR p672-673)*
* **Marble bone:** diffuse, homogeneous, symmetrical sclerosis with **no distinction between cortex and marrow**.
* **Skull:** base thick and dense, foramina narrow, diploe effaced; the head resembles a **bladder of lard**.
* **Long bones:** short, thick, deformed, ends **splayed**; fractures.
* **Milder change:** thick trabeculae, small marrow spaces.
* **Roots** may be hidden by the dense bone.
* **Lamina dura:** almost **lost** in the density *(TOM p832)*; **thickened**, in early stages an almost pathognomonic finding in adults *(DMR p673)*."""),
        _sec("6. Laboratory Findings and Differential Diagnosis", """### Laboratory *(TOM p832; DMR p672)*
* **RBC below 1,000,000 per cu mm.** Calcium and phosphate normal *(DMR)*.
* **Serum acid phosphatase raised** in the benign dominant form. **Biopsy:** many osteoblasts, few osteoclasts *(TOM)*.

### Differential Diagnosis *(TOM p832-833; DMR p673)*

| Lesion | Difference |
| :--- | :--- |
| **Polyostotic fibrous dysplasia** | Part of a bone; asymmetric |
| **Paget's disease** | Certain bones; alkaline phosphatase markedly raised |
| **Sclerotic cemental masses** | Black women over 30; **jaws only**; radiolucent rim |
| **Infantile cortical hyperostosis** | **Subperiosteal**, not endosteal |

**DMR adds** *(p673)*: sclerosteosis, pyknodysostosis, craniometaphyseal and diaphyseal dysplasia, osteopathia striata, fluoride poisoning, renal disease, and
* **Melorheostosis:** rare, **unilateral**, nodular density like **candle grease run down the side of a candle**.
* **Idiopathic hypercalcemia:** infants with an **elfin** look, retardation, weakness and anorexia; small dense skull with **convolution markings**; lamina dura indistinct, follicle walls intact."""),
        _sec("7. Management", """### Treatment *(TOM p833; DMR p673)*
* **Bone marrow transplantation: treatment of choice**; a matched donor is hard to find.
* **Interferon gamma-1b with calcitriol** reduces bone mass.
* Corticosteroid, parathormone, macrophage colony stimulating factor, erythropoietin.
* **Infection:** fluoroquinolones, lincomycin, **hyperbaric oxygen**.
* **Avoid major surgery.** Extraction carries a risk of **osteomyelitis and jaw fracture**."""),
        _sec("8. Viva Pearls & Must-Draw", """* **Acid phosphatase for osteopetrosis, alkaline phosphatase for Paget's** *(TOM p832)*.
* DMR prints "secondary **hyperthyroidism** from renal disease" *(DMR p673)*. *Extra:* the sense is hyperparathyroidism."""),
    ], [
        _cmp("Infantile versus Adult Form (TOM p831; DMR p671-672)", "Feature|Infantile|Adult", "Inheritance|Autosomal recessive|Autosomal dominant", "Course|Rarely beyond 2 years|Mild, may be symptomless", "Nerves and marrow|Severely affected|Little affected"),
        _cmp("Osteopetrosis versus Paget's Disease (TOM p822-832; DMR p673)", "Feature|Osteopetrosis|Paget's disease", "Age|Infant onward|Over 40", "Extent|Whole skeleton|Certain bones", "Enzyme|Acid phosphatase|Alkaline phosphatase", "Defect|Osteoclasts fail|Resorption then excess formation"),
    ], "A femur with splayed ends and no marrow cavity, a skull with a thick white base, and a jaw film where roots vanish in dense bone.", [
        "Give two synonyms.|Marble bone disease and Albers-Schonberg disease [TOM p831; DMR p671]",
        "Which cell is defective?|The osteoclast [TOM p831; DMR p671]",
        "Which type is malignant?|Infantile, autosomal recessive [TOM p831; DMR p671]",
        "Which type is benign?|Adult, autosomal dominant [TOM p831; DMR p672]",
        "Why is there anemia?|Bone displaces the marrow [TOM p831; DMR p672]",
        "Why do liver and spleen enlarge?|They take over blood formation [TOM p831; DMR p672]",
        "Why deafness and facial palsy?|Cranial foramina are narrowed [TOM p831; DMR p672]",
        "Commonest jaw complication?|Osteomyelitis of the mandible [TOM p831; DMR p672]",
        "What is marble bone appearance?|Homogeneous sclerosis with no line between cortex and marrow [TOM p831]",
        "What does the head resemble?|A bladder of lard [TOM p832; DMR p673]",
        "Which enzyme is raised in the benign form?|Acid phosphatase [TOM p832; DMR p672]",
        "Red cell count?|Below 1,000,000 per cu mm [TOM p832; DMR p672]",
        "Which disease looks like candle grease?|Melorheostosis [DMR p673]",
        "Treatment of choice?|Bone marrow transplantation [TOM p833; DMR p673]",
        "Risks of extraction?|Osteomyelitis and jaw fracture [TOM p833]"]),

    _topic("osteogenesis_imperfecta", "Osteogenesis Imperfecta", _LONG, [
        "Brittle bone, Lobstein disease; autosomal dominant (TOM p833).",
        "Collagen does not mature: bone, dentin, sclera, ligament, skin (TOM p833).",
        "Fractures, blue sclera, deafness, lax joints (TOM p833).",
        "Dentinogenesis imperfecta in most cases (TOM p833).",
        "Wormian bones, bowing, osteopenia (TOM p834)."
    ], "Opalescent teeth with blue sclera: protect the jaw, because the bone breaks as easily as the dentin (TOM p833-834).", [
        _lq([("L", "Describe the pathogenesis, types, clinical features, oral manifestations and radiographic features of osteogenesis imperfecta."),
             ("S", "(a) Blue sclera; (b) Oral manifestations of osteogenesis imperfecta; (c) Clinical types of osteogenesis imperfecta."),
             ("B", "(1) Vrolik's type; (2) Osteopsathyrosis; (3) Wormian bones.")]),
        _sec("2. Pathogenesis and Types", """### Pathogenesis *(TOM p833)*
**Collagen maturation is impaired.** Collagen is the main part of **bone, dentin, sclera, ligament and skin**, so all of these change. Etiology unknown; **autosomal dominant**.

### Two Types by Onset *(TOM p833)*
* **Congenital, Vrolik's type:** present at birth.
* **Tarda, Lobstein's type** (**osteopsathyrosis**): recognized later.

### Four Clinical Types *(TOM p833-834)*

| Type | Features |
| :--- | :--- |
| **Neonatal lethal** | Multiple fractures; seldom survives |
| **Severe non-lethal** | Evident in late childhood; fracture with minimal trauma; deformity, dwarfed stature |
| **Moderate and deforming** | Dentinogenesis imperfecta and blue sclera |
| **Mild, non-deforming** | Looks normal; fractures more easily |"""),
        _sec("3. Clinical Features", """### Findings *(TOM p833)*
* Many infants are **stillborn or die soon after birth**.
* **Fragile, porous bones** that fracture on crawling or walking. They heal readily, but the new bone is just as poor. **Hyperplastic callus** may mimic osteosarcoma.
* **Bowed bones**, hyperextensible joints, lax ligaments, peculiar skull shape.
* **Blue sclera:** thin sclera lets the **pigmented choroid** show through.
* **Deafness**, printed as due to "osteosclerosis". *Extra:* the usual term is otosclerosis.
* Abnormal electrical reaction of muscle; capillary bleeding."""),
        _sec("4. Oral Manifestations", """### Teeth and Jaws *(TOM p833)*
* **Dentinogenesis imperfecta** in most cases; sometimes enamel hypoplasia.
* **Deciduous teeth:** poorly calcified, semi-translucent or waxy, **faint dirty pink**, half normal size, globular crowns, short roots.
* **Malocclusion** from **maxillary hypoplasia**; sometimes class I. **Impacted first and second molars** more often.
* Films in DMR show retained teeth with **obliterated pulp chambers** *(DMR p673-674)*. DMR describes the disease in its Ch 23 *(DMR p674)*."""),
        _sec("5. Radiographic Features, Diagnosis and Management", """### Radiographs *(TOM p834)*
* **Wormian bones:** bones within the skull sutures.
* **Bowing and fractures**; osteoporotic bone with few trabeculae.
* **Sharply pointed chin**: softened bone flattens the sides of the mandible.

### Biopsy *(TOM p834)*
Immature spongy bone; osteoblastic activity retarded; fetal collagen does not become mature collagen.

### Management *(TOM p834)*
Treat the **fractures**. Treat the **teeth as in dentinogenesis imperfecta**."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Bone, teeth, eyes, ears** are the four to examine *(TOM p833)*.
* **Vrolik at birth, Lobstein later** *(TOM p833)*. DMR prints Lodstein *(DMR p674)*."""),
    ], [
        _cmp("Congenital versus Tarda (TOM p833)", "Feature|Congenital|Tarda", "Eponym|Vrolik|Lobstein", "Recognized|At birth|Later in life"),
    ], "An eye with a blue sclera, a bowed long bone with a fracture line, a skull suture with small wormian bones and a globular tooth.", [
        "Two other names?|Brittle bone and Lobstein disease [TOM p833]",
        "Basic defect?|Impaired maturation of collagen [TOM p833]",
        "Which tissues contain collagen?|Bone, dentin, sclera, ligament and skin [TOM p833]",
        "Inheritance?|Autosomal dominant [TOM p833]",
        "What is Vrolik's type?|The congenital type [TOM p833]",
        "What is osteopsathyrosis?|The tarda type [TOM p833]",
        "Why is the sclera blue?|It is thin and the pigmented choroid shows through [TOM p833]",
        "What can hyperplastic callus mimic?|Osteosarcoma [TOM p833]",
        "Which dental anomaly is associated?|Dentinogenesis imperfecta [TOM p833]",
        "Color of the deciduous teeth?|Faint dirty pink [TOM p833]",
        "Why is there malocclusion?|Maxillary hypoplasia [TOM p833]",
        "What are wormian bones?|Bones within the skull sutures [TOM p834]",
        "Why is the chin pointed?|Soft bone flattens the sides of the mandible [TOM p834]",
        "Which clinical type seldom survives?|Neonatal lethal type [TOM p833]"]),

    _topic("leontiasis_ossea", "Leontiasis Ossea", _SHORT, [
        "Leonine face from bilateral bone disease (DMR p674).",
        "Due to fibrous dysplasia, Paget's disease and other dysplasias (DMR p674).",
        "Maxillae, mandible and malar bones enlarge (DMR p674).",
        "Three types by age of onset and course (DMR p674).",
        "Mandible gives a rough W shape with a cumulus cloud surface (DMR p674)."
    ], "It is a face, not a disease. Name the look, then look for fibrous dysplasia or Paget's disease behind it (DMR p674).", [
        _lq([("L", "Describe the causes, types, clinical features and radiographic features of leontiasis ossea."),
             ("S", "(a) Leontiasis ossea; (b) Three types of leontiasis ossea."),
             ("B", "(1) Meaning of the term; (2) W-shaped mandible; (3) Causes.")],
            [("Leontiasis", "The word 'Leontiasis' has been used to describe the leonine appearance of some patients with facial leprosy.", "DMR p674")]),
        _sec("2. Meaning and Causes", """### Term *(DMR p674)*
**Leontiasis:** lion-like face of facial leprosy. **Ossea** is added for a leonine face in **bilateral bone disease**.

**Believed to result from:** fibrous dysplasia, Paget's disease, metaphyseal or diaphyseal dysplasia, periostitis of the jaws, osteitis fibrosa."""),
        _sec("3. Clinical Features", """### Findings *(DMR p674)*
* **Bilateral enlargement** of maxillae, mandible and malar bones; sometimes frontal, ethmoid, sphenoid and temporal bones.
* **Small orbits, protruding eyes**; **blindness** from optic nerve compression.
* **Difficult breathing** from narrow nasal passages.

### Three Types *(DMR p674)*

| Type | Onset | Course |
| :--- | :--- | :--- |
| **First** | Early life | Quick, **stops** with skeletal growth; does not regress |
| **Second** | Early years | Slow or quick, **continues** after growth; gross deformity |
| **Third** | Early adulthood or middle life | Slow and inexorable |"""),
        _sec("4. Radiographic Features", """### Findings *(DMR p674)*
* Bones vary in size and density; thick dense trabeculae, narrow marrow spaces.
* **Skull base** evenly dense or granular. Nasal bone thick; septum may be involved.
* Gross facial deformity: mandible projects on one side, the paranasal region on the other.
* **Mandible:** inferior margin below the **bicuspids and molars** projects far down, incisor area hardly changed: a rough **W-shaped caricature**. The surface looks like a **cumulus cloud**."""),
        _sec("5. Viva Pearls & Must-Draw", """* **Lion face, W jaw, cloud surface** *(DMR p674)*.
* TOM Ch 31 has no section on this condition; DMR gives no treatment."""),
    ], [
        _cmp("Three Types (DMR p674)", "Type|Starts|Stops with growth", "First|Early life|Yes", "Second|Early years|No", "Third|Adulthood|No"),
    ], "A broad leonine face with small orbits, and a mandible outline drooping on both sides like a W with a cloudy lower edge.", [
        "What does leontiasis mean?|A lion-like appearance [DMR p674]",
        "In which disease was the word first used?|Facial leprosy [DMR p674]",
        "What does ossea add?|The look is caused by bilateral bone disease [DMR p674]",
        "Name two main causes.|Fibrous dysplasia and Paget's disease [DMR p674]",
        "Which bones enlarge in a classical case?|Maxillae, mandible and malar bones [DMR p674]",
        "Why do the eyes protrude?|The orbital cavity is reduced [DMR p674]",
        "Cause of blindness?|Compression of the optic nerve [DMR p674]",
        "Why is breathing difficult?|The nasal passage is narrowed [DMR p674]",
        "Which type stops with skeletal growth?|The first [DMR p674]",
        "Which type begins in adult life?|The third [DMR p674]",
        "What shape does the mandible take?|A rough W [DMR p674]",
        "What does the projecting surface resemble?|A cumulus cloud [DMR p674]"]),

    _topic("scleroderma", "Progressive Systemic Sclerosis (Scleroderma): Jaw Changes", _SHORT, [
        "Generalized connective tissue disease that hardens the skin; cause unknown (DMR p675).",
        "Middle aged women (DMR p675).",
        "Leathery skin and limited mouth opening; xerostomia (DMR p675).",
        "Periodontal ligament space nearly doubled, lamina dura normal (DMR p675).",
        "Bilateral erosions at muscle attachments; the angle may fracture (DMR p675)."
    ], "Wide ligament space around firm teeth with a normal lamina dura: look at the patient's skin (DMR p675).", [
        _lq([("L", "Describe the clinical and radiographic features of progressive systemic sclerosis in the jaws, with the differential diagnosis."),
             ("S", "(a) Scleroderma: radiographic features; (b) Causes of widened periodontal ligament space."),
             ("B", "(1) Mandibular erosions in scleroderma; (2) Risk at the mandibular angle.")],
            [("Progressive systemic sclerosis", "This is a generalized connective tissue disease that causes hardening of the skin and other tissues.", "DMR p675")]),
        _sec("2. Clinical Features", """### Findings *(DMR p675)*
* **Middle age, women more than men.** Cause unknown.
* The serious complications come from the **gastrointestinal tract, heart, lungs and kidneys**.
* **Skin** thick, leathery and fixed to deeper tissue; facial disease **limits mandibular opening**.
* **Mouth:** xerostomia, more filled, missing or decayed teeth, deeper pockets, more gingivitis."""),
        _sec("3. Radiographic Features", """### Findings *(DMR p675)*
* **Mandibular erosions at muscle attachments:** angles, coronoid process, digastric region, condyles. **Bilateral, symmetrical, smooth and sharply defined.** They progress with the disease.
* **Periodontal ligament space nearly doubled**, more around the **posterior teeth**, yet the teeth are **not mobile** and gingival attachment is intact.
* **Lamina dura normal.**
* The figure of linear scleroderma also shows resorption of the alveolar crest."""),
        _sec("4. Differential Diagnosis and Management", """### Other Causes of a Wide Ligament Space *(DMR p675)*

| Cause | Difference |
| :--- | :--- |
| **Tooth mobility** | The tooth moves |
| **Orthodontic movement; fixation with arch bars** | History |
| **Malignant invasion of the ligament** | Lamina dura **destroyed**, irregular widening |
| **Sarcoma** | Not around most of the root; interdental bone destroyed |

### Management *(DMR p675)*
Bone loss at the **mandibular angle may lead to fracture**: take **periodic radiographs**."""),
        _sec("5. Viva Pearls & Must-Draw", """* **Wide space, firm tooth, normal lamina dura** *(DMR p675)*.
* TOM Ch 31 has no section on this disease."""),
    ], [
        _cmp("Wide Ligament Space: Scleroderma versus Malignancy (DMR p675)", "Feature|Scleroderma|Malignant invasion", "Widening|Even, nearly double|Irregular", "Lamina dura|Normal|Destroyed"),
    ], "A mandible with smooth bites out of both angles and coronoids, and a molar with an evenly wide ligament space and intact lamina dura.", [
        "What is progressive systemic sclerosis?|A generalized connective tissue disease that hardens skin and other tissues [DMR p675]",
        "Which patients are affected most?|Middle aged women [DMR p675]",
        "What is the cause?|Unknown [DMR p675]",
        "Which organs give serious complications?|Gastrointestinal tract, heart, lungs and kidneys [DMR p675]",
        "Why is mouth opening limited?|The facial skin is thick and fixed [DMR p675]",
        "Salivary symptom?|Xerostomia [DMR p675]",
        "Where are the mandibular erosions?|Angles, coronoid process, digastric region and condyles [DMR p675]",
        "Describe the erosion borders.|Smooth and sharply defined [DMR p675]",
        "How wide is the ligament space?|Nearly double [DMR p675]",
        "Which teeth show it more?|Posterior teeth [DMR p675]",
        "Are the teeth mobile?|No [DMR p675]",
        "State of the lamina dura?|Normal [DMR p675]",
        "Why take periodic radiographs?|To watch for bone loss that may fracture the angle [DMR p675]"]),

    _topic("pierre_robin", "Pierre Robin Syndrome", _SHORT, [
        "Robin anomalad; arrested development (TOM p834; DMR p675).",
        "Triad: cleft palate, micrognathia, glossoptosis (TOM p834; DMR p675).",
        "Small mandible is the first event; the tongue follows (TOM p834).",
        "Bird facies (TOM p834; DMR p675).",
        "Airway and feeding first, then cleft closure and orthodontics (TOM p834)."
    ], "The newborn's danger is the airway, not the cleft (TOM p834).", [
        _lq([("L", "Describe Pierre Robin syndrome: triad, sequence of events, clinical features and management."),
             ("S", "(a) Pierre Robin syndrome; (b) Triad of Pierre Robin syndrome."),
             ("B", "(1) Bird facies; (2) Glossoptosis; (3) Robin anomalad.")]),
        _sec("2. Sequence of Events", """### How the Triad Forms *(TOM p834; DMR p675-676)*
1. **Arrested development** leaves the mandible small: **micrognathia**.
2. The tongue is displaced backward: **glossoptosis**.
3. The tongue lies **between the palatal shelves**, so they do not meet: **cleft palate**."""),
        _sec("3. Clinical Features", """### Findings *(TOM p834; DMR p675-676)*
* **Bird facies**, retrognathic profile.
* **Respiratory difficulty from birth:** the unsupported tongue falls down and back and **partially obstructs the epiglottis**. It can cause **asphyxiation** *(TOM)*.
* Congenital **heart defects**, other skeletal abnormalities, ocular lesions, mental retardation.
* DMR's case: residual mandibular retrusion, facial angle **82 degrees** *(DMR p675)*."""),
        _sec("4. Management", """### Treatment *(TOM p834; DMR p676)*
* **Breathing support and feeding assistance** in infancy.
* **Surgical closure** of the cleft; **orthodontic treatment** *(TOM)*; **orthognathic surgery** *(DMR)*."""),
        _sec("5. Viva Pearls & Must-Draw", """* **Small jaw, back tongue, open palate**, in that order *(TOM p834)*."""),
    ], [
        _cmp("Parts of the Triad (TOM p834)", "Part|Meaning|Effect", "Micrognathia|Small mandible|Bird facies", "Glossoptosis|Tongue falls back|Airway obstruction", "Cleft palate|Shelves kept apart|Feeding difficulty"),
    ], "An infant profile with a small receding chin, the tongue fallen back over the epiglottis and a cleft palate above.", [
        "Another name for the syndrome?|Robin anomalad [TOM p834; DMR p675]",
        "What is the triad?|Cleft palate, micrognathia and glossoptosis [TOM p834; DMR p675]",
        "What is glossoptosis?|Falling back of the tongue [TOM p834]",
        "Which event comes first?|Mandibular hypoplasia [TOM p834]",
        "Why is the palate cleft?|The tongue lies between the palatal shelves [TOM p834; DMR p676]",
        "What is the characteristic face?|Bird facies [TOM p834; DMR p675]",
        "Why is breathing difficult?|The tongue partially obstructs the epiglottis [TOM p834; DMR p676]",
        "When is it noticed?|From birth [TOM p834]",
        "Worst outcome of the airway problem?|Asphyxiation [TOM p834]",
        "Name two associated defects.|Congenital heart defects and ocular lesions [TOM p834; DMR p676]",
        "What support is needed in infancy?|Breathing and feeding support [TOM p834]",
        "Which later treatments are given?|Surgical closure with orthodontic or orthognathic treatment [TOM p834; DMR p676]"]),

    _topic("marfan", "Marfan's Syndrome", _SHORT, [
        "Marfan-Achard syndrome, arachnodactyly; autosomal dominant (TOM p834; DMR p676).",
        "Collagen is abnormally soluble (TOM p835; DMR p676).",
        "Spider fingers, long narrow face, lax joints (TOM p835; DMR p676).",
        "Ectopia lentis and aortic disease (TOM p836; DMR p676).",
        "High arched palate, bifid uvula, multiple odontogenic cysts (TOM p836; DMR p676)."
    ], "A tall patient with spider fingers and a high palate needs a heart history before treatment: the aorta is at risk (TOM p835-836).", [
        _lq([("L", "Describe the etiology, clinical features and oral manifestations of Marfan's syndrome."),
             ("S", "(a) Marfan's syndrome; (b) Oral manifestations of Marfan's syndrome."),
             ("B", "(1) Arachnodactyly; (2) Ectopia lentis; (3) Cardiovascular complications.")],
            [("Marfan's syndrome", "It is basically a disease of connective tissue related to defective organization of collagen which is abnormally soluble.", "TOM p835")]),
        _sec("2. General Features", """### Findings *(TOM p835-836; DMR p676)*
* **Limbs:** very long tubular bones; long, thin, tapering **spider fingers** and toes.
* **Face and skull** long and narrow (dolichocephaly).
* **Joints:** hyperextensible, habitual dislocation; kyphosis or scoliosis; flatfoot.
* **Chest:** the figure shows **pectus excavatum** *(TOM p835)*.
* **Eyes:** bilateral **ectopia lentis**, from weak or ruptured suspensory ligaments.
* **Heart:** **aortic aneurysm, aortic regurgitation**, valvular defects, enlarged heart."""),
        _sec("3. Oral Manifestations and Management", """### Mouth *(TOM p836; DMR p676)*
* **High arched palate, bifid uvula**, malocclusion.
* **Multiple odontogenic cysts** of both jaws.
* Temporomandibular dysarthrosis.
* DMR's case: marked **class II malocclusion** *(DMR p676)*.

### Management
**No specific treatment;** prognosis is good *(TOM p836)*."""),
        _sec("4. Viva Pearls & Must-Draw", """* **Fingers, lens, aorta, palate** *(TOM p835-836)*.
* *Extra, not in the source:* aortic disease can be fatal, so read "prognosis is good" with care."""),
    ], [
        _cmp("Marfan's Syndrome versus Achondroplasia (TOM p834-837)", "Feature|Marfan's|Achondroplasia", "Stature|Tall|Short", "Fingers|Long and tapering|Stubby", "Joints|Hyperextensible|Limited motion", "Skull|Long and narrow|Brachycephalic"),
    ], "A tall thin figure with arms spread, a spider hand, a displaced lens and a widened aorta.", [
        "Two other names?|Marfan-Achard syndrome and arachnodactyly [TOM p834; DMR p676]",
        "Mode of inheritance?|Autosomal dominant [TOM p834; DMR p676]",
        "What is wrong with the collagen?|It is poorly organized and abnormally soluble [TOM p835; DMR p676]",
        "What is a spider finger?|A long, thin, tapering finger [TOM p835; DMR p676]",
        "Shape of the face?|Long and narrow [TOM p835; DMR p676]",
        "Joint finding?|Hyperextensibility with habitual dislocation [TOM p835; DMR p676]",
        "Cause of ectopia lentis?|Weak or ruptured suspensory ligaments [TOM p836; DMR p676]",
        "Two aortic complications?|Aneurysm and regurgitation [TOM p836; DMR p676]",
        "Palatal finding?|High arched vault [TOM p836; DMR p676]",
        "Uvula finding?|Bifid [TOM p836; DMR p676]",
        "Which jaw lesions are multiple?|Odontogenic cysts [TOM p836; DMR p676]",
        "Treatment?|None specific [TOM p836; DMR p676]"]),

    _topic("down_syndrome", "Down's Syndrome", _LONG, [
        "Trisomy 21; subnormal mentality with many anomalies (TOM p836; DMR p676).",
        "Three types; typical trisomy with 47 chromosomes in 95 percent (TOM p836; DMR p677).",
        "Brachycephaly, flat face, slanting eyes with epicanthal folds (TOM p836; DMR p677).",
        "Macroglossia, fissured or pebbly tongue, small maxilla, microdontia (TOM p836; DMR p677).",
        "Severe periodontal disease without a local cause (TOM p836; DMR p677)."
    ], "Plan periodontal care early and ask about the heart: both decide what you can do for this patient (TOM p836).", [
        _lq([("L", "Describe the types, clinical features and oral manifestations of Down's syndrome."),
             ("S", "(a) Down's syndrome (TB); (b) Oral manifestations of Down's syndrome."),
             ("B", "(1) Types of Down's syndrome; (2) Causes; (3) Tongue in Down's syndrome; (4) Epicanthal folds.")],
            [("Down's syndrome", "It is associated with subnormal mentality in which an extremely wide variety of anomalies and functional disorders may occur.", "TOM p836")], _BOOK),
        _sec("2. Cause and Types", """### Cause *(TOM p836; DMR p676)*
* **Excess chromosomal material** of all or part of **chromosome 21**.
* Linked with **advanced maternal age**, uterine and placental abnormalities, chromosomal aberration.
* Also trisomy 21 syndrome. "Mongolism" is an old name in the books.

### Types *(TOM p836; DMR p677)*

| Type | Chromosomes |
| :--- | :--- |
| **Typical trisomy 21** | **47; 95 percent** of cases |
| **Translocation** | **46** |
| **Mosaicism** | Chromosomal mosaicism |"""),
        _sec("3. Clinical Features", """### Findings *(TOM p836; DMR p677)*
* **Skull:** **brachycephalic**, frontal prominence, flat occiput; large anterior fontanelle, open sutures.
* **Face** flat; **flat nasal bridge**.
* **Eyes:** small, slanting, almond-shaped fissures, **epicanthal folds**, hypertelorism.
* **Others:** sexual underdevelopment, **cardiac abnormalities**, hypermobile joints."""),
        _sec("4. Oral Manifestations", """### Findings *(TOM p836; DMR p677)*
* **Tongue:** **macroglossia with protrusion**, fissured *(TOM)* or **pebbly** from large papillae.
* **Open mouth** *(TOM)*, prognathism, **high arched palate**.
* **Maxillary sinus** hypoplastic or absent.
* **Teeth:** malformed, enamel hypoplasia, **microdontia**.
* **Malocclusion:** maxillary arch small relative to the mandible.
* **Severe destructive periodontal disease** with no apparent local cause."""),
        _sec("5. Imaging, Diagnosis and Management", """### Imaging
* **Periodontal bone loss** *(TOM p836)*; not specific.
* CT in DMR: small retruded maxilla and sinus, vestibular dysplasia, **stenosis of the external auditory canal**, **C1-C2 dislocation** *(DMR p677)*.

### Management *(TOM p836)*
**No specific treatment.** TOM says many patients die in the first year of life."""),
        _sec("6. Viva Pearls & Must-Draw", """* **47, 46 and mixed** are the three chromosome patterns *(TOM p836; DMR p677)*.
* DMR's C1-C2 dislocation is a reason to **support the neck** in the chair. *Extra: the precaution is not in the source; the finding is* *(DMR p677)*."""),
    ], [
        _cmp("Three Types (TOM p836; DMR p677)", "Type|Chromosomes|Share", "Typical trisomy|47|95 percent", "Translocation|46|Not given", "Mosaicism|Not given|Not given"),
        _cmp("Down's versus Marfan's Syndrome (TOM p834-836)", "Feature|Down's|Marfan's", "Cause|Extra chromosome 21 material|Autosomal dominant collagen defect", "Skull|Short and broad|Long and narrow", "Shared oral finding|High arched palate|High arched palate"),
    ], "A round flat face with slanting eyes and a protruding fissured tongue, with three chromosome-21 bars beside it.", [
        "Which chromosome is involved?|Chromosome 21 [TOM p836; DMR p676]",
        "Chromosome count in the typical type?|47 [TOM p836; DMR p677]",
        "Share of the typical type?|95 percent [TOM p836; DMR p677]",
        "Chromosome count in the translocation type?|46 [TOM p836; DMR p677]",
        "Which maternal factor is linked?|Advanced maternal age [TOM p836; DMR p676]",
        "Shape of the skull?|Brachycephalic with a flat occiput [TOM p836; DMR p677]",
        "Eye findings?|Slanting eyes, epicanthal folds and hypertelorism [TOM p836; DMR p677]",
        "Tongue findings?|Macroglossia, protrusion, fissures, pebbly papillae [TOM p836; DMR p677]",
        "Tooth findings?|Microdontia, malformation and enamel hypoplasia [TOM p836; DMR p677]",
        "Why is there malocclusion?|The maxillary arch is small relative to the mandible [TOM p836; DMR p677]",
        "Special feature of the periodontal disease?|Severe, with no apparent local cause [TOM p836; DMR p677]",
        "State of the maxillary sinus?|Hypoplastic or absent [TOM p836; DMR p677]",
        "Neck finding on CT?|C1-C2 dislocation [DMR p677]",
        "Joint finding?|Hypermobility [TOM p836; DMR p677]"]),

    _topic("achondroplasia", "Achondroplasia", _SHORT, [
        "Chondrodystrophia fetalis; autosomal dominant dwarfism (TOM p836-837; DMR p678).",
        "Endochondral bone formation is disturbed (TOM p836; DMR p678).",
        "Short limbs, bowed legs, stubby fingers, lordosis (TOM p837; DMR p678).",
        "Small skull base, retruded maxilla, relative prognathism (TOM p837; DMR p678).",
        "Short clubbed bones and narrow foramen magnum (TOM p837; DMR p678)."
    ], "The mandible is not too big; the maxilla is held back by a short skull base (TOM p837).", [
        _lq([("L", "Describe the pathogenesis, clinical features, oral manifestations and radiographic features of achondroplasia."),
             ("S", "(a) Achondroplasia; (b) Radiographic features of achondroplasia."),
             ("B", "(1) Chondrodystrophia fetalis; (2) Relative prognathism; (3) Narrow foramen magnum.")],
            [("Achondroplasia", "This is a disturbance of endochondral bone formation, which results in a characteristic form of dwarfism.", "DMR p678")]),
        _sec("2. Clinical Features", """### Findings *(TOM p837; DMR p678)*
* **Short stature** with thick muscular limbs and **bowed legs**. Both books print "less than 14 meters"; *extra: read as 1.4 meters*.
* **Hands** small, fingers **stubby**. Elbows cannot be straightened; arms do not hang freely; joint motion limited.
* **Lumbar lordosis**, prominent buttocks, protruding abdomen.
* **Skull:** brachycephalic; **base small and constricted** from retarded cartilage growth; calvarium large and bulging. **Depressed nasal bridge.**"""),
        _sec("3. Oral Manifestations", """### Findings *(TOM p837; DMR p678)*
* **Retruded maxilla** from restricted growth of the skull base: **relative mandibular prognathism**.
* **Congenitally missing teeth** and altered tooth shape."""),
        _sec("4. Radiographic Features, Biopsy and Management", """### Radiographs *(TOM p837; DMR p678)*
* **Long bones short, thick or clubbed** at the ends. Epiphyses close early or late.
* Skull base bones **fuse early**: short base, **narrow foramen magnum**.

### Biopsy *(TOM p837)*
The **zone of provisional calcification** is retarded or absent. Cartilage columns are disordered, calcify poorly and are not replaced by bone.

### Management
**No specific treatment** *(TOM p838; DMR p678)*."""),
        _sec("5. Viva Pearls & Must-Draw", """* **Cartilage bones are short; the vault, a membrane bone, grows on**: large head on a small base *(TOM p837)*. *Extra: the word membrane is not in the source.*"""),
    ], [
        _cmp("Two Parts of the Skull (TOM p837)", "Part|Growth|Result", "Base|Retarded cartilage growth|Small, narrow foramen magnum", "Calvarium|Large, bulging|Prominent forehead"),
    ], "A short figure with a large vault and bowed legs, a clubbed short bone, and a skull base with a narrow foramen magnum.", [
        "Another name?|Chondrodystrophia fetalis [TOM p836; DMR p678]",
        "Which type of bone formation is disturbed?|Endochondral [TOM p836; DMR p678]",
        "Inheritance?|Autosomal dominant [TOM p837; DMR p678]",
        "Describe the hands.|Small with stubby fingers [TOM p837; DMR p678]",
        "Which spinal curve is increased?|Lumbar lordosis [TOM p837; DMR p678]",
        "Why is the skull base small?|Its cartilaginous parts grow slowly [TOM p837; DMR p678]",
        "Nose finding?|Depressed bridge [TOM p837; DMR p678]",
        "Why does the mandible look prognathic?|The maxilla is retruded [TOM p837; DMR p678]",
        "Dental finding?|Congenitally missing or misshapen teeth [TOM p837; DMR p678]",
        "Ends of the long bones?|Thickened or clubbed [TOM p837; DMR p678]",
        "Foramen magnum?|Narrow [TOM p837; DMR p678]",
        "Which zone is abnormal under the microscope?|Zone of provisional calcification [TOM p837]"]),

    _topic("skeletal_fluorosis", "Skeletal Fluorosis (Fluoride Toxicity)", _SHORT, [
        "Two forms: acute and chronic (TOM p838; DMR p678).",
        "Acute: vomiting, salivation, weak pulse, acidosis, coma (TOM p838; DMR p678).",
        "Chronic: stiff gait, joint pain, rigid spine (TOM p838; DMR p678).",
        "Dense thick bones, osteophytes, calcified ligaments (TOM p838; DMR p678).",
        "Remove fluoride, support vital signs, calcium gluconate, glucose, bicarbonate (TOM p838)."
    ], "Acute poisoning kills by the heart and electrolytes; chronic poisoning cripples the spine (TOM p838).", [
        _lq([("L", "Describe the acute and chronic features, radiographic features and management of fluoride toxicity."),
             ("S", "(a) Skeletal fluorosis; (b) Management of acute fluoride toxicity."),
             ("B", "(1) Radiographic features; (2) Use of calcium gluconate; (3) Two forms of toxicity.")]),
        _sec("2. Clinical Features", """### Two Forms *(TOM p838; DMR p678)*

| Acute | Chronic |
| :--- | :--- |
| Nausea, vomiting, epigastric distress; diarrhea *(TOM)* | **Stiff gait**, limited movement |
| **Excess salivation**, mucus, headache, sweating | **Pain** in joints of hands, feet and spine |
| **Barely detectable pulse**, hypotension, arrhythmia, electrolyte disturbance | Severe: rigid spine and joints, **crippling**, immobility |
| **Respiratory and metabolic acidosis, coma** | |

TOM gives one mixed list; the split into acute and chronic is DMR's. Both mention **mutation or genetic disorder** as a cause; DMR adds "birth anomaly"."""),
        _sec("3. Radiographic Features", """### Findings *(TOM p838; DMR p678)*
* **Increased bone density.**
* **Thick limb bones with osteophytes.**
* **Calcified tendons and ligaments.**"""),
        _sec("4. Management", """### Acute Toxicity *(TOM p838; DMR p678)*
* **Eliminate fluoride** and support **vital signs**.
* **Emetics** only if there is a **gag reflex** and the patient is not already vomiting.
* **Glucose** to reverse **hyperkalemia**; **calcium gluconate** for calcium levels.
* **Sodium bicarbonate or Ringer lactate** to reduce acidosis and raise fluoride excretion."""),
        _sec("5. Viva Pearls & Must-Draw", """* **Dense bone with calcified ligaments** separates fluorosis from other causes of dense bone *(TOM p838)*.
* It is on DMR's list of causes of a generally sclerotic skeleton *(DMR p673)*."""),
    ], [
        _cmp("Acute versus Chronic (DMR p678)", "Feature|Acute|Chronic", "Main effect|Gut, heart, electrolytes|Joints and spine", "Radiograph|Not described|Dense bone, osteophytes", "Danger|Acidosis and coma|Crippling"),
    ], "A stiff spine with bridging ligament calcification and a thick femur with osteophytes, beside a list of emergency drugs.", [
        "Two forms of fluoride toxicity?|Acute and chronic [TOM p838; DMR p678]",
        "Early gut symptoms?|Nausea, vomiting and epigastric distress [TOM p838; DMR p678]",
        "Pulse in acute toxicity?|Barely detectable [TOM p838; DMR p678]",
        "Two types of acidosis seen?|Respiratory and metabolic [TOM p838; DMR p678]",
        "Joints affected in the chronic form?|Hands, feet and spine [TOM p838; DMR p678]",
        "Why is the patient immobilized?|The spine and joints become rigid [TOM p838; DMR p678]",
        "Three radiographic changes?|Dense bone, osteophytes, calcified tendons and ligaments [TOM p838; DMR p678]",
        "When may emetics be used?|If a gag reflex is present and the patient is not vomiting [TOM p838]",
        "Why give glucose?|To reverse hyperkalemia [TOM p838]",
        "Why give calcium gluconate?|To maintain calcium levels [TOM p838]",
        "Why give sodium bicarbonate?|To lower acidosis and increase fluoride excretion [TOM p838]",
        "Alternative to bicarbonate?|Ringer lactate [TOM p838]"]),

    _topic("generalized_cortical_hyperostosis", "Generalized Cortical Hyperostosis (Van Buchem Disease)", _SHORT, [
        "Excess endosteal bone through the skeleton (TOM p838; DMR p678).",
        "Autosomal recessive (TOM p838; DMR p678).",
        "Wide mandibular angles and nasal bridge (TOM p838; DMR p678).",
        "Closed foramina: loss of vision and sensation, facial palsy, deafness (TOM p839; DMR p678).",
        "Dense normal bone without remodeling; no treatment (TOM p839)."
    ], "The bone is normal but there is too much of it. The trouble comes from the foramina it closes (TOM p839).", [
        _lq([("L", "Describe the clinical and radiographic features of generalized cortical hyperostosis and compare it with Caffey's disease."),
             ("S", "(a) Van Buchem disease; (b) Cranial nerve effects."),
             ("B", "(1) Inheritance; (2) Site of new bone; (3) Biopsy.")],
            [("Generalized cortical hyperostosis", "Here there is excessive deposition of endosteal bone throughout the skeleton in a pattern that is suggestive of a hereditary condition, with an autosomal recessive characteristic.", "DMR p678")]),
        _sec("2. Clinical Features", """### Findings *(TOM p838-839; DMR p678)*
* **Swollen face**, wide at the **mandibular angles** and **nasal bridge**.
* **Cranial nerves** pressed as foramina close: loss of visual activity and facial sensation, **facial paralysis, deafness**.
* **Overgrowth of the alveolar process.**"""),
        _sec("3. Radiographs, Biopsy and Management", """### Findings *(TOM p839; DMR p678)*
* **Many bones denser** *(TOM)*; the entire skeleton *(DMR)*.
* **Diffuse sclerosis of the skull**, sometimes the jaws.
* **Biopsy:** normal dense bone with **no evidence of remodeling** *(TOM)*.
* **No treatment.** The patient may live a **normal life** *(TOM p839)*. DMR prints "may lead abnormal life", probably "a normal life" *(DMR p678)*."""),
        _sec("4. Viva Pearls & Must-Draw", """* **Endosteal** here, **subperiosteal** in Caffey's disease *(TOM p831, p838)*."""),
    ], [
        _cmp("Van Buchem versus Caffey's Disease (TOM p830-839)", "Feature|Van Buchem|Caffey's", "New bone|Endosteal|Subperiosteal", "Extent|Whole skeleton|Few bones", "Inheritance|Autosomal recessive|Autosomal dominant or sporadic", "Course|Persists|Swelling subsides, may recur"),
    ], "A long bone section with new bone filling inward, and a skull with narrowed nerve foramina and wide mandibular angles.", [
        "What is the eponym?|Van Buchem disease [TOM p838; DMR p678]",
        "Where is the extra bone laid?|On the endosteal side [TOM p838; DMR p678]",
        "Inheritance?|Autosomal recessive [TOM p838; DMR p678]",
        "Which parts of the face are wide?|Mandibular angles and nasal bridge [TOM p838; DMR p678]",
        "Why are cranial nerves affected?|Their foramina close [TOM p839; DMR p678]",
        "Which nerve deficits occur?|Loss of vision and facial sensation, facial paralysis, deafness [TOM p839; DMR p678]",
        "Intraoral finding?|Overgrowth of the alveolar process [TOM p839; DMR p678]",
        "Radiographic finding?|Increased density of many bones with skull sclerosis [TOM p839; DMR p678]",
        "Biopsy finding?|Normal dense bone without remodeling [TOM p839]",
        "Treatment?|None [TOM p839; DMR p678]",
        "Outlook?|The patient may live a normal life [TOM p839]",
        "How does Caffey's disease differ?|Its new bone is subperiosteal and it starts before 6 months [TOM p830-831]"]),

    _topic("massive_osteolysis", "Massive Osteolysis (Gorham Syndrome)", _SHORT, [
        "Vanishing, disappearing or phantom bone (TOM p839; DMR p679).",
        "Bone is replaced by fibrovascular tissue (TOM p839).",
        "Older children, young and middle aged adults; sexes equal (TOM p839; DMR p679).",
        "Mandible more than maxilla; pathological fracture; no ulcer (TOM p839; DMR p680).",
        "Resection and graft; moderate dose radiation (TOM p839)."
    ], "Bone that disappears between two films with no ulcer and no tumor should bring Gorham syndrome to mind (TOM p839).", [
        _lq([("L", "Describe the pathogenesis, clinical features, radiographic features and management of massive osteolysis."),
             ("S", "(a) Massive osteolysis; (b) Management of vanishing bone disease."),
             ("B", "(1) Phantom bone; (2) Gorham syndrome; (3) Biopsy.")],
            [("Massive osteolysis", "This is characterized by spontaneous, progressive resorption of the bone with ultimate total disappearance of the bone.", "DMR p679")]),
        _sec("2. Pathogenesis", """### Process *(TOM p839)*
A **proliferative vascular and connective tissue response** of unknown mechanism destroys bone and replaces it with **fibrovascular tissue**.

**Synonyms** *(TOM p839; DMR p679)*: vanishing bone, disappearing bone, phantom bone, progressive osteolysis, Gorham syndrome."""),
        _sec("3. Clinical Features", """### General *(TOM p839; DMR p679-680)*
* **Older children, young and middle aged adults**; no sex predilection.
* **Clavicle, scapula, humerus, ribs, ilium, ischium, sacrum.**
* **Sudden onset, rapid advance** until only a thin layer of fibrous tissue surrounds a cavity.
* **Pain:** may or may not be present *(TOM)*; "not painful", though patients "may present with pain" *(DMR p679-680)*.

### Oral Manifestations *(TOM p839; DMR p680)*
* **Mandible more than maxilla**; may be **completely destroyed**.
* Pain, facial asymmetry, gradual **recession of the lower jaw**, deviation to the affected side *(TOM)*.
* **Fracture after minor trauma. Ulceration usually absent** *(TOM)*."""),
        _sec("4. Radiographic Features and Biopsy", """### Findings *(TOM p839)*
* **Osteolytic**; complete destruction with **indistinct margins**.
* **Lamina dura absent**, cortical plates thin.
* DMR's films: **floating teeth**, lost alveolar processes and sinus walls; absent mandible and pterygoid plates *(DMR p679)*.

**Biopsy:** vascular proliferation with **osteoclastic reaction** *(TOM p839)*."""),
        _sec("5. Management", """### Treatment *(TOM p839)*
* **Intraperiosteal or extraperiosteal resection**, then **autogenous graft**. DMR: no specific treatment, but resection may stop the disease *(DMR p680)*.
* **Radiation, moderate dose:** one of the most successful treatments.
* **Zoledronic acid:** anti-angiogenic, inhibits osteoclasts.
* **Vitamin D 50,000 units/week, calcium glycerophosphate 6 g/day**, fluoride.
* Chemotherapy, calcitonin, mithramycin, diphosphonates: limited success."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Vanishes without pus, ulcer or tumor** *(TOM p839)*."""),
    ], [
        _cmp("Massive Osteolysis versus Osteopetrosis (TOM p831-839)", "Feature|Massive osteolysis|Osteopetrosis", "Bone|Disappears|Too dense", "Osteoclasts|Active|Deficient", "Fracture cause|No bone left|Brittle bone"),
    ], "Three stages of a mandible: normal, half dissolved, and almost gone with floating teeth; beside it vessels with osteoclasts.", [
        "Give three synonyms.|Vanishing bone, phantom bone and Gorham syndrome [TOM p839; DMR p679]",
        "What replaces the bone?|Fibrovascular tissue [TOM p839]",
        "Age group?|Older children, young and middle aged adults [TOM p839; DMR p679]",
        "Sex predilection?|None [TOM p839; DMR p679]",
        "Name three common bones.|Clavicle, scapula and humerus [TOM p839; DMR p680]",
        "Which jaw is affected more?|The mandible [TOM p839; DMR p680]",
        "Is ulceration present?|Usually not [TOM p839]",
        "Radiographic margins?|Indistinct [TOM p839]",
        "Lamina dura?|Absent [TOM p839]",
        "Biopsy finding?|Vascular proliferation with osteoclastic reaction [TOM p839]",
        "Which treatment is among the most successful?|Moderate dose radiation [TOM p839]",
        "Why zoledronic acid?|It is anti-angiogenic and inhibits osteoclasts [TOM p839]",
        "Weekly dose of vitamin D?|50,000 units [TOM p839]"]),
]
