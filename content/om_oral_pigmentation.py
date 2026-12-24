# -*- coding: utf-8 -*-
"""
Oral Medicine and Radiology Pro - Part A: Oral Medicine
TOM Reference Chapter 17: Oral Pigmentation (PDF pages 479-503)

Essay topics:
1. Pigments, Melanin, Definitions and Classification
2. Hemangioma, Varix, Thrombus and Hereditary Hemorrhagic Telangiectasia
3. Kaposi's Sarcoma
4. Blue Nevus and Pigmented Nevus
5. Melanotic Macule, Melanoacanthoma and Melanoplakia
6. Smoker's Melanosis
7. Melanoma
8. Drug-induced, Physiologic, Postinflammatory and HIV Pigmentation
9. Addison's Disease
10. Peutz-Jegher's Syndrome
11. Neurofibromatosis, Albright's Syndrome, Pituitary and Pregnancy Pigmentation
12. Ecchymosis, Petechiae and Hematoma
13. Hemochromatosis, Carotenemia, Jaundice and Cyanosis
14. Exogenous Pigmentation and Amalgam Tattoo
15. Bismuthism and Plumbism
16. Mercurialism
17. Argyria, Arsenism, Gold, Copper, Chromium and Zinc
18. Hypopigmentation and Evaluation of a Pigmented Lesion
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


_CAT = "Oral Medicine: Mucosal Lesions"

CHAPTERS = [
    {
        "id": "om_m17_definitions_classification",
        "title": "Oral Pigmentation: Pigments, Melanin, Terminology and Classification",
        "badge": "15-Mark Essay Model",
        "category": _CAT,
        "reading_time": "11 min read",
        "key_points": [
            "Endogenous pigments: melanin, hemoglobin, hemosiderin and carotene (TOM p479).",
            "Melanin forms when tyrosinase catalyzes the oxidation of tyrosine to dihydroxyphenylalanine in melanocytes (TOM p479).",
            "Three melanins: eumelanin (brown-black), pheomelanin (yellow-red), neuromelanin (black) (TOM p480).",
            "Constitutive color is genetic and seen on sun-shielded skin; facultative color is the tan (TOM p480).",
            "Table 17.1 classifies by color and by focal, diffuse or multifocal distribution (TOM p481)."
        ],
        "clinical_pearl": "Oral pigmentation may be the first visible sign of a systemic disease. The range runs from racial pigmentation, through Addison's disease, to melanoma and Kaposi's sarcoma (TOM p480).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions (Long Essay is the Textbook's Own Question; Others Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Give the classification of oral pigmentation. Write in detail about the types, clinical features, oral manifestations, radiological features, differential diagnosis and management of melanoma *(TOM p503)*.
* **Short Notes (5 Marks each):** (a) Melanin and its types; (b) Endogenous pigmentation; (c) Classification of pigmentation by color; (d) Macule, papule, plaque and wheal.
* **Brief Answers (2 Marks each):** (1) Constitutive skin color; (2) Facultative skin color; (3) Poliosis and canities; (4) Petechiae and ecchymoses; (5) Leukoderma.

### Formal Verbatim Definitions *(TOM p479-481)*
> **Pigments:** "Pigments are the colored substances, some of which are normal constituents of cells (e.g. melanin), whereas others are abnormal and collect in cells only after under special circumstances."

> **Hypomelanosis:** "It refers to decrease in normal melanin pigmentation"

> **Amelanosis:** "It refers to total lack of melanin"

> **Depigmentation:** "It refers to loss of previously existing melanin"

> **Leukoderma:** "It is a generic term for skin relatively or absolutely lightened in color"

> **Poliosis:** "It refers to localized whitening of hair"

> **Canities:** "It refers to more generalized defect in whitening of hair"

> **Macule:** "Well-circumscribed, flat lesions that are noticeable because of their change from normal skin color. They may be red due to the presence of vascular lesions or inflammation, or pigmented due to presence of melanin, hemosiderin, and drugs"

> **Papules:** "Solid lesions raised above the skin surface that are smaller than 1 cm in diameter."

> **Plaques:** "Solid raised lesions that are over 1 cm in diameter; they are large papules"

> **Wheal:** "Itchy, transient, elevated lesion with variable blanching and erythema formed as the result of dermal edema"

> **Purpura:** "Reddish to purple flat lesions caused by blood from vessels leaking into the subcutaneous tissue." """
            },
            {
                "title": "2. Pigments and Melanin",
                "content": """### Exogenous and Endogenous *(TOM p479)*
* **Exogenous:** come from outside the body; commonly due to foreign body implantation in the oral mucosa.
* **Endogenous:** synthesized within the body: **melanin, hemoglobin, hemosiderin and carotene**.
* Blue, brown and black discolorations constitute the pigmented lesions of the oral mucosa.

### Melanin *(TOM p479-480)*
* The most important endogenous factor causing oral pigmentation; from the Greek *melas*, black.
* An endogenous, **non-hemoglobin derived**, brown-black pigment.
* Formed when **tyrosinase** (an aerobic oxidase) catalyzes the oxidation of **tyrosine to dihydroxyphenylalanine** in melanocytes.
* Synthesized in **melanosomes**, the specialized melanin-bearing organelles responsible for the color variation of human skin.
* **Melanocytes** are highly specialized dendritic cells of **neural crest origin**, found in skin, mucous membrane and uveal tract.

### Three Types of Melanin *(TOM p480)*
| Type | Color | Site |
| :--- | :--- | :--- |
| **Eumelanin** | Brown-black | Ellipsoid melanosomes; skin and hair |
| **Pheomelanin** | Yellow-red | Spherical melanosomes; basis of yellow-red hair |
| **Neuromelanin** | Black | Within the nerve cell, by a different enzymic pathway |

### Two Types of Normal Skin Color *(TOM p480)*
| Type | Meaning | Where seen |
| :--- | :--- | :--- |
| **Constitutive** | Genetically determined color of healthy unexposed skin | Sun-shielded areas: buttock, inner upper arm |
| **Facultative** | Genetic capacity of the skin to darken in response to ultraviolet exposure | Tanned skin |"""
            },
            {
                "title": "3. Endogenous Pigments in the Mucosa (Table 17.3)",
                "content": """### Table 17.3: Endogenous Pigmentation *(TOM p481)*
| Pigment | Color | Disease process |
| :--- | :--- | :--- |
| **Hemoglobin** | Blue, red, purple | Varix, hemangioma, Kaposi's sarcoma, angiosarcoma, hereditary hemorrhagic telangiectasia |
| **Hemosiderin** | Brown | Ecchymosis, petechiae, varix, hemorrhagic mucocele, hemochromatosis |
| **Melanin** | Brown, black, gray | Melanotic macule, nevus, melanoma, basilar melanoma |

### Why the Colors Differ *(TOM p480)*
* **Hemoglobin** gives a red or blue appearance: circulating erythrocytes coursing through **patent vessels** (vascular lesions).
* **Hemosiderin** is brown: deposited after **blood extravasation**, from trauma or a defect in hemostatic mechanisms.
* **Hemochromatosis** is generalized hemosiderin tissue deposition from a variety of pathologic states.

### Essence of Oral Pigmentation *(TOM p480)*
* Pigmentation of perioral and intraoral tissues is a **frequent** finding; it may be physiologic or pathologic.
* It ranges from physiologic (racial) changes, through systemic illness (Addison's disease), to malignant neoplasms (melanoma, Kaposi's sarcoma).
* **Gingival physiologic pigmentation** can be an esthetic problem, especially for female patients; the cosmetic disfigurement of **vitiligo** causes psychological problems in pigmented races."""
            },
            {
                "title": "4. Classifications",
                "content": """### Table 17.1: First Classification, According to Color *(TOM p481)*
| Color | Focal | Diffuse | Multifocal |
| :--- | :--- | :--- | :--- |
| **Blue or purple** | Varix, hemangioma | Hemangioma | Kaposi's sarcoma, hereditary hemorrhagic telangiectasia |
| **Brown** | Melanotic macules, nevus, melanoma | Ecchymosis, melanoma, drug induced, hairy tongue, petechiae | Physiologic pigmentation, neurofibromatosis, lichen planus, Addison's disease, drug induced, Peutz-Jegher's syndrome |
| **Gray black** | Amalgam tattoo, graphite tattoo, nevus, melanoma | Amalgam tattoo, hairy tongue | Metal ingestion |

### Table 17.2: Second Classification *(TOM p481)*
**Diffuse and bilateral**

| Onset | Conditions |
| :--- | :--- |
| **Early onset** | Physiologic pigmentation; Peutz-Jegher's syndrome |
| **Predominantly adult onset, with systemic signs and symptoms** | Addison's disease; Kaposi's sarcoma; heavy metal pigmentation |
| **Predominantly adult onset, no systemic signs and symptoms** | Smoker's melanosis; drug-induced pigmentation; postinflammatory pigmentation |

**Focal**

| Color | Conditions |
| :--- | :--- |
| **Red blue purple, blanching** | Hemangioma; varix |
| **Red blue purple, non-blanching** | Thrombus; hematoma |
| **Blue gray** | Amalgam tattoo; other foreign body tattoos; blue nevus |
| **Brown** | Oral melanotic macule; pigmented nevus; melanoacanthoma; melanoma |"""
            },
            {
                "title": "5. Other Terminologies & Must-Draw",
                "content": """### Terms Used in Pigmentation and Skin Lesions *(TOM p481)*
| Term | Meaning |
| :--- | :--- |
| **Papule: examples** | Erythema multiforme simplex, rubella, lupus erythematosus, sarcoidosis |
| **Hematoma** | Localized collection of blood, usually clotted, in a tissue or organ |
| **Purpura** | Classified by size as petechiae or ecchymoses; does not blanch when pressed |
| **Petechiae** | Purpuric lesions 1 to 2 mm in diameter |
| **Ecchymoses** | Greater than 3 mm (petechiae are smaller than 3 mm; the chapter later says larger than 2 cm, p494) |
| **Burrow** | Linear or curvilinear papule caused by a burrowing scabies mite |
| **Comedo** | Plug of keratin and sebum wedged in a dilated pilosebaceous orifice |
| **Telangiectasia** | Visible dilatation of small cutaneous blood vessels |
| **Scale** | Flake arising from the horny layer |
| **Crust** | Looks like scale, but composed of dried blood or tissue fluid |
| **Atrophy** | Thinning of skin from diminution of the epidermis, dermis, subcutaneous fat |
| **Stria** | Streak-like, linear, atrophic, pink, purple or white lesion due to changes in the connective tissue |

**Must-draw:** The tyrosine to melanin pathway inside a melanocyte beside the color classification of oral pigmentation. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            _cmp("Hemoglobin, Hemosiderin and Melanin (TOM p480-481)", "Feature|Hemoglobin|Hemosiderin|Melanin",
                 "Color|Blue, red, purple|Brown|Brown, black, gray",
                 "Mechanism|Blood in patent vessels|Extravasated blood|Tyrosinase activity in melanocytes",
                 "Example|Hemangioma, varix|Ecchymosis, hemochromatosis|Melanotic macule, nevus"),
            _cmp("Constitutive versus Facultative Skin Color (TOM p480)", "Feature|Constitutive|Facultative",
                 "Basis|Genetically determined color|Genetic capacity to darken",
                 "Stimulus|None, unexposed skin|Ultraviolet radiation",
                 "Seen on|Buttock, inner upper arm|Tanned skin"),
        ],
        "must_draw": "Melanocyte among basal cells with the pathway tyrosine, tyrosinase, dihydroxyphenylalanine, melanin in the melanosome, beside a three-row chart of blue or purple, brown and gray black lesions.",
        "viva_questions": _vq(
            "Name the endogenous pigments.|Melanin, hemoglobin, hemosiderin and carotene [TOM p479]",
            "Which enzyme starts melanin formation?|Tyrosinase, which oxidizes tyrosine to dihydroxyphenylalanine [TOM p479]",
            "What is the origin of melanocytes?|Neural crest [TOM p480]",
            "Where are melanocytes found?|Skin, mucous membrane and uveal tract [TOM p480]",
            "Name the three types of melanin.|Eumelanin, pheomelanin and neuromelanin [TOM p480]",
            "Which melanin gives yellow-red hair?|Pheomelanin, in spherical melanosomes [TOM p480]",
            "Define constitutive skin color.|The genetically determined color of healthy unexposed skin [TOM p480]",
            "What is facultative skin color?|The genetic capacity of the skin to darken in response to ultraviolet exposure [TOM p480]",
            "What color does hemosiderin give?|Brown, after blood extravasation [TOM p480]",
            "Define amelanosis.|Total lack of melanin [TOM p481]",
            "Differentiate poliosis and canities.|Poliosis is localized whitening of hair, canities is more generalized [TOM p481]",
            "Differentiate papule and plaque.|Papule is smaller than 1 cm, plaque is over 1 cm [TOM p481]",
            "Size of petechiae?|1 to 2 mm in diameter [TOM p481]",
            "Which purple focal lesions do not blanch?|Thrombus and hematoma [TOM p481]",
            "Name two early onset diffuse bilateral pigmentations.|Physiologic pigmentation and Peutz-Jegher's syndrome [TOM p481]",
            "What is a crust?|A scale-like deposit of dried blood or tissue fluid [TOM p481]"
        )
    },
    {
        "id": "om_m17_vascular_lesions",
        "title": "Blue and Purple Vascular Lesions: Hemangioma, Varix, Thrombus and Telangiectasia",
        "badge": "15-Mark Essay Model",
        "category": _CAT,
        "reading_time": "11 min read",
        "key_points": [
            "Hemangioma regresses as the patient ages; vascular malformation persists throughout life (TOM p481).",
            "Approximately 85 percent of childhood-onset hemangiomas regress spontaneously after puberty (TOM p482).",
            "Diascopy: blanching under a glass slide means the blood is within vascular spaces (TOM p482).",
            "Varix: trauma, seventh decade, does not regress; many sublingual varices form a caviar tongue (TOM p482-483).",
            "A varix containing a thrombus is a firm bluish purple nodule that does not blanch (TOM p483)."
        ],
        "clinical_pearl": "Lack of blanching does not exclude a vascular lesion: a thrombus in the vessel stops the blood from being displaced (TOM p482-483).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions (Hemangioma is a Textbook Short Question, p503; Others Predicted)
* **Long Essay (15 Marks):** Classify oral pigmentation. Describe the clinical features, differential diagnosis and management of hemangioma and varix.
* **Short Notes (5 Marks each):** (a) Hemangioma; (b) Varix; (c) Diascopy; (d) Hereditary hemorrhagic telangiectasia.
* **Brief Answers (2 Marks each):** (1) Caviar tongue; (2) Varix versus varices; (3) Thrombus; (4) Sodium tetradecyl sulfate; (5) Vascular malformation.

### Formal Verbatim Definitions *(TOM p481-483)*
> **Hemangioma:** "Hemangioma is a benign proliferation of the endothelial cells that line vascular channels."

> **Vascular malformation:** "Vascular malformation is a structural anomaly of blood vessels without endothelial proliferation."

> **Varices:** "Pathological dilatation of vein or venules are varices or varicosity"

> **Varix:** "Focal dilatation of group of venules or vein is known as varix."

> **Thrombus:** "Specifically, a thrombus is a blood clot in an intact blood vessel." """
            },
            {
                "title": "2. Hemangioma: Classification, Etiology and Clinical Features",
                "content": """### Occurrence *(TOM p481)*
* Head and neck hemangiomas represent **at least a third** of all hemangiomas in humans; **oral hemangioma is 14 percent**.
* Hemangioma and vascular malformation are both developmental abnormalities with onset in infancy.

### Classification of Watson and McCarthy *(TOM p481)*
1. Capillary hemangioma
2. Cavernous hemangioma
3. Angioblastic or hypertrophic hemangioma
4. Racemose hemangioma
5. Diffuse systemic hemangioma
6. Metastasizing hemangioma
7. Nevus vinosus or port-wine stain
8. Hereditary hemorrhagic telangiectases

### Etiology *(TOM p481)*
Often congenital and usually, but not invariably, benign in course. Some authorities regard the congenital form as a **developmental anomaly or hamartoma**, not a true neoplasm.

### Clinical Features *(TOM p482)*
* **Earliest sign:** blanching of the involved skin, often followed by fine telangiectases and then a red macule.
* **In children:** **rapid growth in the neonatal period is the hallmark**, beyond the growth rate of the infant. Found on the skin, in the scalp and within the connective tissue of mucous membranes. About **85 percent** regress spontaneously after puberty.
* **Color:** flat or raised mucosal lesion, deep red or bluish red, seldom well circumscribed.
* **Site:** **lips, tongue, buccal mucosa and palate**. Often traumatized, then ulcerated and secondarily infected.

### Diascopy *(TOM p482)*
Press gently on the lesion with a glass slide or a glass test tube. **Positive (blanching)** means the blood is within vascular spaces and is displaced by pressure. Lack of blanching does not exclude a vascular lesion."""
            },
            {
                "title": "3. Hemangioma: Differential Diagnosis and Management",
                "content": """### Differential Diagnosis *(TOM p482)*
| Lesion | How it differs from hemangioma |
| :--- | :--- |
| **Mucocele, ranula, superficial cyst** | Soft but **fluctuant and nonemptiable**; hemangioma blanches and is emptied by digital pressure |
| **Varicosity** | Elongated enlargement of a superficial vein, not a nodule or dome-shaped mass |
| **Arteriovenous shunt or aneurysm** | Rubbery, nonfluctuant, dome-like bluish nodule with discernible throbbing; **no pulse in hemangioma** |

### Management *(TOM p482)*
* **Sclerosing technique:** intralesional sodium tetradecyl sulfate.
* **Cryosurgery** can be useful.

The full account of hemangioma, with its radiographic features, is in the topic on hemangioma under Cysts and Tumors."""
            },
            {
                "title": "4. Varix",
                "content": """### Nature and Etiology *(TOM p482)*
* An enlarged and convoluted vein, artery or lymphatic vessel; an **acquired** benign vascular lesion, generally asymptomatic and not requiring treatment.
* Composed of one to three extensive, tortuous blood vessels lined by flat mature endothelium.
* **Trauma** probably damages and weakens the vascular wall and results in dilation.

### Clinical Features *(TOM p482)*
* **Location:** tongue, lip or cheek, mainly in the **seventh decade**.
* **Color:** red to purple papule or nodule.
* **Margins:** sharply delineated borders, smooth rounded surface.
* **Caviar tongue:** when many sublingual veins are involved.

### Differential Diagnosis *(TOM p483)*
| Lesion | Point of difference |
| :--- | :--- |
| **Hemangioma** | Congenital, tends to regress, hamartoma of unknown etiology; varix arises in older individuals, does not regress, has a finite growth potential and may follow lip or cheek biting |
| **Superficial non-keratotic cyst, ranula** | Cannot be emptied by digital pressure |
| **Aneurysm** | Rare; demonstrates a pulse |
| **Hereditary hemorrhagic telangiectases** | Multifocal and hemorrhagic |
| **Nevi** | Do not blanch on pressure; palpable |

### Management *(TOM p483)*
* **Surgical:** excision, electrosurgery or cryosurgery.
* **Sclerosing solution:** intralesional **1 percent sodium tetradecyl sulfate**, injected directly into the lumina with a tuberculin syringe, depositing **0.05 to 0.15 mL/cm3**. Effective, but usually more painful than simple excision."""
            },
            {
                "title": "5. Thrombus and Hereditary Hemorrhagic Telangiectasia",
                "content": """### Thrombus *(TOM p483)*
* Final product of the blood coagulation step in hemostasis: **platelet plug** plus activation of the humoral coagulation system (clotting factors).
* **Physiologic in injury, pathologic in thrombosis.** In a large vessel it decreases flow; in a small vessel flow may be cut off, with death of the tissue supplied. If it dislodges and floats free it is an **embolus**.
* **Etiology:** damage to the vessel (atheroma, varicose veins); changes in the plasma or cellular elements.
* **Clinical:** a varix containing a thrombus is a **firm bluish purple nodule that does not blanch under pressure**; commoner on the **lower lip and buccal mucosa**.
* **Management:** **heparin and warfarin** inhibit formation and growth of clots, allowing the body to shrink and dissolve them.

### Hereditary Hemorrhagic Telangiectasia *(TOM p484)*
* **Cause:** genetically transmitted, **autosomal dominant**.
* **Site:** there may be hundreds of papules on the vermilion border and mucosal surface of the lips, tongue and buccal mucosa.
* **Shape and size:** multiple, round or oval papules **less than 0.5 cm** in diameter.
* **Color:** the book first calls them purple papules, then says they are **red or brown rather than purple**. **Answer: red to brown.**
* **Management:** cauterized by **electrocautery**.

**Must-draw:** Diascopy: glass slide pressed on a hemangioma (blanches) and on a thrombosed varix (does not blanch). View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            _cmp("Hemangioma versus Varix (TOM p482-483)", "Feature|Hemangioma|Varix",
                 "Onset|Usually congenital|Older individuals, seventh decade",
                 "Etiology|Unknown; vascular hamartoma|Venous dilatation after trauma",
                 "Course|Tends to regress spontaneously|Does not regress; finite growth",
                 "Shape|Nodule or dome|Elongated or tortuous vein",
                 "Diascopy|Blanches|Blanches unless thrombosed"),
            _cmp("Hemangioma versus Vascular Malformation (TOM p481)", "Feature|Hemangioma|Vascular malformation",
                 "Nature|Endothelial proliferation|Structural anomaly, no proliferation",
                 "Course|Regresses with age|Persists throughout life"),
        ],
        "must_draw": "Two panels of diascopy: a glass slide pressed on a hemangioma empties and blanches it; pressed on a thrombosed varix the firm purple nodule stays unchanged. Add a caviar tongue sketch.",
        "viva_questions": _vq(
            "Define hemangioma.|A benign proliferation of the endothelial cells that line vascular channels [TOM p481]",
            "How does a vascular malformation differ?|It is a structural anomaly without endothelial proliferation and persists throughout life [TOM p481]",
            "What percentage of hemangiomas is oral?|14 percent [TOM p481]",
            "Who gave the simple classification of hemangioma?|Watson and McCarthy [TOM p481]",
            "What is the earliest sign of a hemangioma?|Blanching of the involved skin [TOM p482]",
            "What is the hallmark of childhood hemangioma?|Rapid growth during the neonatal period [TOM p482]",
            "How many childhood hemangiomas regress?|About 85 percent, after puberty [TOM p482]",
            "What is diascopy?|Pressing the lesion with a glass slide or test tube to see whether it blanches [TOM p482]",
            "How is a mucocele told from a cavernous hemangioma?|The mucocele is fluctuant and cannot be emptied [TOM p482]",
            "What is caviar tongue?|Varices of many sublingual veins [TOM p482]",
            "What causes a varix?|Trauma that weakens the vascular wall [TOM p482]",
            "Dose of sclerosing solution for varix?|1 percent sodium tetradecyl sulfate, 0.05 to 0.15 mL/cm3 [TOM p483]",
            "Which varix does not blanch?|One that contains a thrombus [TOM p483]",
            "What is an embolus?|A thrombus that dislodges and becomes free-floating [TOM p483]",
            "Inheritance of hereditary hemorrhagic telangiectasia?|Autosomal dominant [TOM p484]",
            "Size of its papules?|Less than 0.5 cm in diameter [TOM p484]"
        )
    },
    {
        "id": "om_m17_kaposi_sarcoma",
        "title": "Kaposi's Sarcoma: Types, Oral Manifestations and Management",
        "badge": "15-Mark Essay Model",
        "category": _CAT,
        "reading_time": "9 min read",
        "key_points": [
            "Described by Moritz Kaposi in 1872; multifocal angioproliferative neoplasm, now mostly seen with HIV (TOM p483).",
            "Four types: classic, endemic, iatrogenic and AIDS related (TOM p484).",
            "Oral sites: attached mucosa of the palate, gingiva and dorsum of tongue; does not blanch (TOM p484).",
            "Fractionated radiotherapy 25 to 30 Gy over 1 week; intralesional vinblastine 0.01 to 0.04 mg (TOM p484).",
            "CD4 above 500: local treatment. Below 200: systemic chemotherapy with antiretroviral treatment (TOM p484)."
        ],
        "clinical_pearl": "The change from the flat to the nodular form goes with increasing immune compromise, so the shape of the lesion hints at the patient's immune status (TOM p484).",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Synonyms & Nature",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Describe the etiology, types, oral manifestations, differential diagnosis and management of Kaposi's sarcoma.
* **Short Notes (5 Marks each):** (a) Kaposi's sarcoma; (b) Endemic Kaposi's sarcoma; (c) AIDS related Kaposi's sarcoma; (d) Intralesional chemotherapy.
* **Brief Answers (2 Marks each):** (1) Synonyms; (2) Four types; (3) Oral sites; (4) Dose of vinblastine; (5) Treatment by CD4 count.

### Synonyms *(TOM p483)*
**Multiple idiopathic hemorrhagic sarcoma of Kaposi's; angioreticuloendothelioma.**

### Nature *(TOM p483)*
> "Kaposi's is most accurately described as a multifocal angioproliferative neoplasm that primarily involves the skin in non-HIV infected person."

* Classical (sporadic) form described by **Moritz Kaposi in 1872** in central Europe, in elderly persons of Mediterranean or Jewish origin, as a multiple pigmented sarcoma of the skin.
* Now most commonly a manifestation of **HIV infection**, frequently affecting the oral cavity.
* Some investigators believe it is a **vascular hyperplasia** responding to endothelial growth factors, not a malignant neoplasm."""
            },
            {
                "title": "2. Suspected Etiology",
                "content": """### Factors Suspected *(TOM p483)*
* Human herpes virus type 6
* Cytomegalovirus
* Human immunodeficiency virus
* *Mycoplasma penetrans*
* Sex hormones
* Nitrate inhalants

Solid evidence of an etiologic association with AIDS or non-AIDS Kaposi's sarcoma has **not been established** for any of these agents, according to the text. (The chapter's own reading list on p502 cites papers on KSHV/HHV-8 DNA in oral Kaposi's sarcoma, but the text does not discuss it.)

* The epidemic occurrence in AIDS supports a causal relationship with **immune deficiency**.
* More frequent in homosexual and bisexual males than in other HIV risk groups.
* Increased in **transplant patients**; can resolve after immunosuppressive drug therapy is halted.
* May be cutaneous, oral or visceral, independently or synchronously."""
            },
            {
                "title": "3. Clinical Features and Four Clinical Presentations",
                "content": """### General Features *(TOM p483)*
* **Age and sex:** any age, most common in the **fifth, sixth and seventh decades**; male to female ratio **20 to 1**.
* **Appearance:** multicentric red or purple macules and, in advanced types, nodules, on skin or mucosa.
* **Progress:** enlarges, darkens, may coalesce or form clusters.
* **AIDS associated:** common in the head and neck; the **tip of the nose** is a peculiar but frequent site; face, scalp, periorbital and conjunctival involvement typical. Lymph nodes, soft tissue of the extremities and gastrointestinal tract may be involved.

### Four Clinical Presentations *(TOM p484)*
| Type | Patient | Features |
| :--- | :--- | :--- |
| **Classic (chronic)** | Late adult life; about 90 percent in men; Italian, Jewish or Slavic ancestry | Multiple bluish purple macules and plaques on the skin of the lower extremities |
| **Endemic (Africa)** | Four subtypes, below | Variable |
| **Iatrogenic** | Organ transplant recipients; 0.4 percent of renal transplants | Several months to a few years after the transplant; loss of cellular immunity |
| **AIDS related** | HIV infection | Frequently head and neck |

### Four Endemic Subtypes *(TOM p484)*
1. **Benign nodular:** similar to classic Kaposi's sarcoma.
2. **Aggressive:** progressive, locally invasive lesions that involve the underlying soft tissue and bone.
3. **Florid:** rapidly progressive, widely disseminated, with frequent visceral involvement.
4. **Lymphadenopathic:** primarily young black children; generalized, rapidly growing tumors of lymph nodes, occasional visceral lesions, sparse skin involvement."""
            },
            {
                "title": "4. Oral Manifestations and Differential Diagnosis",
                "content": """### Oral Manifestations *(TOM p484)*
* **Location:** any site, most frequently the **attached mucosa of the palate, gingiva and dorsum of tongue**.
* **Appearance:** red to purple nodules and macules, with ulceration in some mature cases; identical to the cutaneous nodules.
* **Symptoms:** pain, dysphagia, difficulty with mastication, bleeding, cosmetic displeasure, particularly as flat lesions become nodular.
* **Palpation:** does **not blanch** with pressure. Early lesions may resemble ecchymosis or hemangioma.

### Differential Diagnosis *(TOM p484)*
| Lesion | Point of difference |
| :--- | :--- |
| **Hemangioma** | Blanches on pressure |
| **Purpura** | Multiple papules on the soft palate |
| **Nevi** | Not so aggressive |
| **Melanoma** | Not a multicentric process |"""
            },
            {
                "title": "5. Management & Must-Draw",
                "content": """### Treatment Modalities *(TOM p484)*
* **Radiation therapy:** often used for skin lesions of the classic form. For oral lesions, fractionated to **25 to 30 Gy over 1 week**. Severe mucositis can follow, less with fractionation.
* **Surgical eradication:** difficult because of the multiplicity of lesions. The **carbon dioxide or argon laser** is effective for treatment or palliation in the upper aerodigestive tract.
* **Systemic chemotherapy:** vinblastine; the most common regimen is **alternating weekly vinblastine and vincristine**. Also low-dose doxorubicin, bleomycin, methotrexate, etoposide, and recombinant **interferon alpha-2a and alpha-2b**.
* **Intralesional injection:** vinblastine **0.01 to 0.04 mg** (multiple intralesional injections) for small oral lesions, repeated **every 2 to 4 weeks** until remission.

### AIDS Related Kaposi's Sarcoma by CD4 Count *(TOM p484)*
| CD4 T-lymphocyte count | Treatment |
| :--- | :--- |
| **More than 500 cells** | Circumscribed oral lesions: excision, cryotherapy or even sclerotherapy; rapid response |
| **Intermediate** | Interferon with zidovudine may be appropriate |
| **Fewer than 200 cells** | Systemic chemotherapy and antiretroviral treatment |

The unit of the count is printed as cells/ml in the book (normally given per microlitre; this note is extra). Prognosis is variable: it depends on the form of disease and the immune status.

**Must-draw:** Palate and gingiva with purple macules and nodules, beside the CD4 treatment ladder. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            _cmp("Classic versus AIDS Related Kaposi's Sarcoma (TOM p483-484)", "Feature|Classic|AIDS related",
                 "Patient|Elderly men, about 90 percent|HIV infected",
                 "Main site|Skin of the lower extremities|Head and neck, tip of nose, palate",
                 "Treatment|Radiation for skin lesions|By CD4 count",
                 "Immune status|Not the main factor|Decides treatment and prognosis"),
        ],
        "must_draw": "Palate and gingiva with multiple purple macules and nodules that do not blanch, beside a three-step ladder of treatment for CD4 above 500, intermediate, and below 200.",
        "viva_questions": _vq(
            "Who described Kaposi's sarcoma and when?|Moritz Kaposi in 1872 [TOM p483]",
            "Give two synonyms.|Multiple idiopathic hemorrhagic sarcoma of Kaposi's and angioreticuloendothelioma [TOM p483]",
            "What is the sex ratio?|20 males to 1 female [TOM p483]",
            "Name the four clinical presentations.|Classic, endemic, iatrogenic and AIDS related [TOM p484]",
            "Which nasal site is peculiar to the AIDS type?|The tip of the nose [TOM p483]",
            "Name the four endemic subtypes.|Benign nodular, aggressive, florid and lymphadenopathic [TOM p484]",
            "Who gets the lymphadenopathic type?|Primarily young black children [TOM p484]",
            "How many renal transplant patients are affected?|0.4 percent [TOM p484]",
            "Commonest oral sites?|Attached mucosa of the palate, gingiva and dorsum of tongue [TOM p484]",
            "Does the lesion blanch?|No, which separates it from hemangioma [TOM p484]",
            "Radiotherapy dose for oral lesions?|25 to 30 Gy, fractionated over 1 week [TOM p484]",
            "Intralesional dose of vinblastine?|0.01 to 0.04 mg, repeated every 2 to 4 weeks [TOM p484]",
            "Commonest chemotherapy regimen?|Alternating weekly vinblastine and vincristine [TOM p484]",
            "Treatment when CD4 is above 500?|Excision, cryotherapy or sclerotherapy of circumscribed lesions [TOM p484]",
            "Treatment when CD4 is under 200?|Systemic chemotherapy and antiretroviral treatment [TOM p484]"
        )
    },
    {
        "id": "om_m17_nevi",
        "title": "Blue Nevus and Pigmented Nevus",
        "badge": "Short Essay Model",
        "category": _CAT,
        "reading_time": "8 min read",
        "key_points": [
            "Blue nevus is a localized proliferation of dermal melanocytes: common and cellular variants (TOM p484).",
            "Its blue color is the Tyndall effect: long wavelengths absorbed, short blue wavelengths scattered by collagen (TOM p485).",
            "Cellular blue nevus is 1 to 3 cm, solitary, on the buttocks and sacral region (TOM p485).",
            "Oral nevi: intramucosal, junctional, compound and blue; they do not blanch (TOM p486).",
            "Junctional nevi in adults may evolve into melanoma, so all nevi should be excised (TOM p486)."
        ],
        "clinical_pearl": "The pigment in a blue nevus is brown melanin. It looks blue only because it lies deep and the overlying collagen scatters the short wavelengths back (TOM p485).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Define nevus. Describe the types, clinical features, differential diagnosis and management of intraoral nevi.
* **Short Notes (5 Marks each):** (a) Blue nevus; (b) Pigmented nevus; (c) Tyndall effect; (d) Cellular blue nevus.
* **Brief Answers (2 Marks each):** (1) Types of oral nevi; (2) Origin of nevus cells; (3) Why all nevi are excised; (4) Malignant blue nevus; (5) Diascopy of a nevus.

### Formal Verbatim Definitions *(TOM p484-486)*
> **Nevus (with blue nevus):** "Nevus is defined as a congenital, developmental tumor-like malformation of the skin or mucous membrane."

> **Nevus (with pigmented nevus):** "Nevus is the general term that may refer to any congenital lesion of various cell types or tissue types, such as epidermis, vessels, and pigment cells. It is a congenital or acquired benign tumor of melanocytes or nevus cell that occurs on skin."

> **Blue nevus:** "The blue nevus represents a localized proliferation of dermal melanocytes."

> **Tyndall effect:** "The Tyndall effect is the preferential absorption of long wavelengths of light by melanin and the scattering of shorter wavelengths, representing the blue end of the spectrum, by collagen bundles" """
            },
            {
                "title": "2. Blue Nevus: Nature and Etiology",
                "content": """### Nature *(TOM p484-485)*
* A true mesodermal structure composed of dermal melanocytes, which only rarely undergoes malignant transformation.
* Uncommon; classified into **common** and **cellular** variants.
* Usually a skin tumor of adults, but can appear in early childhood or be present at birth.
* **Malignant blue nevus:** rare melanocytic tumor arising from a pre-existing cellular blue nevus.

### Etiology *(TOM p485)*
* **Dermal arrest:** believed to represent arrest in the embryonal migration of neural crest melanocytes that fail to reach the epidermis.
* **Genetic predisposition:** suggested by variation between populations; familial cases are exceedingly rare."""
            },
            {
                "title": "3. Blue Nevus: Clinical Features and Management",
                "content": """### Clinical Features *(TOM p485)*
* **Sex and age:** **twice** as common in women as in men; any age, usually noticed in the second decade or later.
* **Site:** chiefly the buttocks, dorsum of feet and hands, the face and occasionally other areas.
* **Color:** smooth lesion with hair growing from its surface; brown to blue or bluish black.
* **Common blue nevus:** flat to slightly elevated, smooth surfaced macule, papule or plaque, gray-blue to bluish black.
* **Tyndall effect** explains the blue color.

### Cellular Blue Nevus *(TOM p485)*
* First described as a variant of melanoma, later as a variant of blue nevus; the line between an atypical cellular blue nevus and melanoma is still controversial.
* Less common, larger, usually **1 to 3 cm**; elevated, smooth-surfaced papule or plaque, gray-blue to bluish black.
* Usually solitary: buttocks, sacral region, occasionally dorsum of the hands and feet.

### Differential Diagnosis and Treatment *(TOM p485)*
* Traumatic tattoo, pigmented basal cell carcinoma and melanoma.
* **Simple excision** is the treatment of choice."""
            },
            {
                "title": "4. Pigmented Nevus",
                "content": """### Types and Origin *(TOM p486)*
* Oral nevi are rare; usually but not always pigmented, gray to light brown to blue to black.
* **Four types:** intramucosal, junctional, compound and blue nevus.
* Nevus cells are postulated to come from pigment cells that migrate from the neural crest to the epithelium and dermis (submucosa), or from altered resident melanocytes.

### Clinical Features *(TOM p486)*
* **Age:** usually appear shortly after birth and throughout childhood; intraoral nevi may occur at any age.
* **Site:** palate, gingiva, buccal mucosa and lip.
* **Appearance:** plaque or dome-shaped sessile nodule with blue or black pigmentation.
* **Signs:** do **not blanch** on pressure; reach a given size and then growth becomes static.

### Differential Diagnosis *(TOM p486)*
| Lesion | How it is ruled out |
| :--- | :--- |
| **Hematoma** | By history |
| **Varix, hemangioma** | By diascopy; these vascular lesions blanch on pressure |
| **Amalgam tattoo** | Amalgam restoration adjacent to the pigmentation |
| **Melanoma** | Rare in the oral cavity |

### Management *(TOM p486)*
**Excisional biopsy.** Junctional nevi in adults may evolve into malignant melanoma; for this reason **all nevi should be excised**. Their size is generally **less than 1 cm**, so excisional biopsy is usually indicated."""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **Depth decides color:** superficial melanin looks brown, deep dermal melanin looks blue *(TOM p485)*.
* **Hair on the surface** is described for the blue nevus *(TOM p485)*.
* **Junctional is the one to fear** in adults *(TOM p486)*.

**Must-draw:** Tyndall effect: white light striking deep melanocytes, long red wavelengths absorbed, blue scattered back by collagen. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            _cmp("Common versus Cellular Blue Nevus (TOM p485)", "Feature|Common|Cellular",
                 "Frequency|More common|Less common",
                 "Size|Small, flat to slightly elevated|Large, usually 1 to 3 cm, elevated",
                 "Site|Buttocks, feet, hands, face|Buttocks, sacral region",
                 "Malignancy|Only rarely|Malignant blue nevus arises from it"),
            _cmp("Pigmented Nevus versus Vascular Lesion (TOM p486)", "Feature|Nevus|Hemangioma or varix",
                 "Diascopy|Does not blanch|Blanches",
                 "Growth|Static after reaching a given size|May regress or stay",
                 "Treatment|Excisional biopsy|Sclerosing agent, cryosurgery"),
        ],
        "must_draw": "Section of mucosa with melanocytes deep in the collagen: incoming white light, red absorbed, blue scattered back to the eye. Add the positions of nevus cells in junctional, compound and intramucosal types.",
        "viva_questions": _vq(
            "Define nevus.|A congenital, developmental tumor-like malformation of the skin or mucous membrane [TOM p484]",
            "What cells make up a blue nevus?|Dermal melanocytes [TOM p484]",
            "Name its two variants.|Common and cellular [TOM p484-485]",
            "What is the Tyndall effect?|Absorption of long wavelengths by melanin and scattering of short blue wavelengths by collagen [TOM p485]",
            "Why do blue nevi form?|Dermal arrest of neural crest melanocytes that fail to reach the epidermis [TOM p485]",
            "Sex predilection of blue nevus?|Twice more common in women [TOM p485]",
            "Size of a cellular blue nevus?|Usually 1 to 3 cm [TOM p485]",
            "Treatment of blue nevus?|Simple excision [TOM p485]",
            "Differential diagnosis of blue nevus?|Traumatic tattoo, pigmented basal cell carcinoma and melanoma [TOM p485]",
            "Name the four oral nevi.|Intramucosal, junctional, compound and blue [TOM p486]",
            "Commonest oral sites of nevi?|Palate, gingiva, buccal mucosa and lip [TOM p486]",
            "Do nevi blanch?|No [TOM p486]",
            "Why should all nevi be excised?|Junctional nevi in adults may evolve into melanoma [TOM p486]",
            "How is hematoma ruled out?|By history [TOM p486]"
        )
    },
    {
        "id": "om_m17_macule_melanoacanthoma",
        "title": "Melanotic Macule, Melanoacanthoma and Melanoplakia",
        "badge": "Short Essay Model",
        "category": _CAT,
        "reading_time": "9 min read",
        "key_points": [
            "Melanotic macule is the most common oral pigmentation in light skinned individuals (TOM p485).",
            "Melanin rises without an increase in the number of melanocytes (TOM p485).",
            "Typical macule: lower lip vermilion, middle-aged female, under 1 cm (TOM p485).",
            "Melanoacanthoma: young black females, buccal mucosa, alarmingly rapid growth, reactive (TOM p486).",
            "Melanoplakia: flat black or brown patch; biopsy if recent, elevated, enlarging or ulcerated (TOM p486-487)."
        ],
        "clinical_pearl": "Rapid growth of a dark macule in a young black woman suggests melanoacanthoma, not melanoma; it may even disappear after the incisional biopsy (TOM p486).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Classify brown melanotic lesions of the oral cavity. Describe melanotic macule, melanoacanthoma and melanoplakia.
* **Short Notes (5 Marks each):** (a) Oral melanotic macule; (b) Melanoacanthoma; (c) Melanoplakia; (d) Differential diagnosis of a brown macule of the lip.
* **Brief Answers (2 Marks each):** (1) Ephelis; (2) Who coined melanoacanthoma; (3) Racial pigmentation; (4) When to biopsy melanoplakia; (5) Site of melanotic macule.

### Formal Verbatim Definitions *(TOM p485-486)*
> **Melanotic macule:** "The term 'melanotic macule' has been used to describe a benign pigmented lesion of the oral cavity, characterized by an increase in melanin pigmentation along the basal cell layer of the epithelium and the lamina propria."

> **Oral melanoacanthoma:** "Oral melanoacanthoma is a rare, benign pigmented lesion, similar to cutaneous melanoacanthoma, characterized by proliferation of dendritic melanocytes scattered throughout the thickness of an acanthotic and hyperkeratotic surface epithelium."

> **Melanoplakia:** "This term is applied to a flat, localized or widespread, black or brownish discoloration of the oral mucosa due to increased amount of melanin." """
            },
            {
                "title": "2. Melanotic Macule",
                "content": """### Other Names *(TOM p485)*
Ephelis, melanosis, lentigo, solitary labial lentigo, labial melanotic macule, oral melanotic macule.

### Etiology *(TOM p485)*
* Increased **synthesis** of melanin by basal layer melanocytes, **without increase in their number**. Not clear whether physiologic or reactive.
* **Genetic:** positive family history reported by some authors.
* **Racial:** in children it is most likely racial or physiologic pigmentation; no treatment is necessary.
* **Environmental:** in adults smoke-induced, drug-induced, hormone-induced or spontaneous; usually biopsied to be sure it is not melanoma. Some inherited diseases also show brown pigmentation of the oral membranes.

### Clinical Features *(TOM p485)*
* **Age and sex:** middle aged adults; females more than males.
* **Site:** **vermilion border of the lower lip** (attributed to actinic exposure); sometimes gingiva, palate and buccal mucosa.
* **Appearance:** well circumscribed flat area, brown, black, blue or gray; oval or irregular in outline.
* **Size:** mostly **less than 1 cm**, occasionally larger.

### Management *(TOM p486)*
**Surgical excision** with adequate borders."""
            },
            {
                "title": "3. Melanoacanthoma",
                "content": """### History and Etiology *(TOM p486)*
* Term first used by **Mishima and Pinkus in 1960** for a benign mixed skin tumor of basal and prickle cell keratinocytes and pigment-laden dendritic melanocytes.
* Pathogenesis is not clear; the behavior suggests a **reactive** origin.

### Clinical Features *(TOM p486)*
* **Patient:** almost exclusively blacks, female predilection, commonly **20 to 40 years**, though any age is possible.
* **Site:** **buccal mucosa** most often, perhaps from more frequent trauma; also lip, palate and gingiva.
* **Appearance:** single smooth, flat or slightly raised, dark brown to black macule.
* **Size:** **alarmingly rapid increase**, occasionally several centimeters within a few weeks.
* **Symptoms:** asymptomatic, not indurated.

### Differential Diagnosis and Management *(TOM p486)*
* **Melanoma** is suggested by the rapid enlargement, but is uncommon in young black females.
* **Incisional biopsy.** No malignant potential; some lesions disappear after the biopsy or removal of the offending stimulus."""
            },
            {
                "title": "4. Melanoplakia",
                "content": """### Mechanism *(TOM p486-487)*
Melanin is produced by dendritic melanocytes in the basal layer by oxidation of tyrosine, catalyzed by the **copper containing enzyme tyrosinase** and mediated by **melanocyte stimulating hormone** from the anterior pituitary.

### Etiology *(TOM p487)*
* Smoker's melanosis
* Racial pigmentation
* Systemic disorders: Peutz-Jegher's syndrome, Addison's disease, hemochromatosis
* Lead poisoning or cancer chemotherapy

### Clinical Features *(TOM p487)*
* **Race:** dark complexioned people frequently have macular pigmentation of various sizes.
* **Color:** light brown to blue, depending on the amount of melanin and the depth.

### Management: When to Biopsy *(TOM p487)*
Biopsy when the patch **appears recently** rather than from birth or childhood, becomes **elevated** in part or whole, **increases in size**, changes **color** or **ulcerates**."""
            },
            {
                "title": "5. Differential Diagnosis & Must-Draw",
                "content": """### Differential Diagnosis of Melanotic Macule *(TOM p485)*
| Lesion | Point of difference |
| :--- | :--- |
| **Melanoplakia** | Larger; occurs in black individuals |
| **Amalgam tattoo** | Juxtaposed amalgam filling |
| **Ecchymotic patch** | Brownish; usually disappears within a few days |
| **Superficial spreading melanoma** | Older age group, circumferential growth, men, palate |
| **Flat nevi and lentigo** | Very rare in the oral cavity |
| **Focal melanosis** | Not seen as a pigmented lesion |

### Differential Diagnosis of Melanoplakia *(TOM p487)*
| Lesion | Point of difference |
| :--- | :--- |
| **Amalgam tattoo** | Tooth with amalgam filling in close proximity |
| **Junctional nevus** | Very rare in the oral cavity |
| **Melanoma** | Older individuals; circumferential growth |
| **Local area of hemosiderin deposit** | Not seen as a pigmented lesion |

**Must-draw:** Three epithelial strips: melanotic macule (pigment in the basal layer), melanoacanthoma (dendritic melanocytes through the full thickness), and normal. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            _cmp("Melanotic Macule, Melanoacanthoma and Melanoplakia (TOM p485-487)", "Feature|Melanotic macule|Melanoacanthoma|Melanoplakia",
                 "Patient|Middle-aged, light skinned, female|Young black female, 20-40 years|Dark complexioned",
                 "Site|Lower lip vermilion|Buccal mucosa|Any oral mucosa, localized or widespread",
                 "Growth|Usually under 1 cm|Several cm within weeks|Stable from birth or childhood",
                 "Melanocytes|Number not increased|Dendritic, through full thickness|More melanin",
                 "Management|Excision|Incisional biopsy|Biopsy if it changes"),
            _cmp("Melanoacanthoma versus Melanoma (TOM p486, p488)", "Feature|Melanoacanthoma|Melanoma",
                 "Patient|Black females, 20-40 years|Men, 40-70 years",
                 "Site|Buccal mucosa|Palate, maxillary gingiva",
                 "Nature|Reactive|Malignant"),
        ],
        "must_draw": "Three strips of surface epithelium: normal, melanotic macule with a dark basal layer, and melanoacanthoma with dendritic melanocytes scattered through a thick epithelium.",
        "viva_questions": _vq(
            "What is the most common oral pigmentation in light skinned people?|The melanotic macule [TOM p485]",
            "Is the number of melanocytes increased in it?|No, only melanin synthesis is increased [TOM p485]",
            "Give synonyms of melanotic macule.|Ephelis, melanosis, lentigo, solitary labial lentigo [TOM p485]",
            "Commonest site of melanotic macule?|Vermilion border of the lower lip [TOM p485]",
            "Usual size?|Less than 1 cm [TOM p485]",
            "What is a melanotic macule in a child usually?|Racial or physiologic pigmentation, needing no treatment [TOM p485]",
            "Who coined the term melanoacanthoma?|Mishima and Pinkus in 1960 [TOM p486]",
            "Typical patient with melanoacanthoma?|Black female aged 20 to 40 years [TOM p486]",
            "What is alarming about it?|Rapid increase to several centimeters within a few weeks [TOM p486]",
            "Has it malignant potential?|No, it is a reactive lesion [TOM p486]",
            "Define melanoplakia.|Flat, localized or widespread, black or brownish discoloration of the oral mucosa due to increased melanin [TOM p486]",
            "Which metal does tyrosinase contain?|Copper [TOM p487]",
            "When is melanoplakia biopsied?|When recent, elevated, enlarging, changing color or ulcerated [TOM p487]",
            "How does an ecchymotic patch differ from a macule?|It disappears within a few days [TOM p485]"
        )
    },
    {
        "id": "om_m17_smokers_melanosis",
        "title": "Smoker's Melanosis",
        "badge": "Short Essay Model",
        "category": _CAT,
        "reading_time": "6 min read",
        "key_points": [
            "Occurs in 25 to 31 percent of tobacco users (TOM p487).",
            "Anterior mandibular labial attached gingiva is the usual site; pipe smoking adds palate and buccal mucosa (TOM p487).",
            "Nicotine and benzpyrenes stimulate melanocytes to make more melanosomes (TOM p487).",
            "1 to 3 cigarettes a day raise prevalence from 3 to 9 percent; more than 15 a day to 31 percent (TOM p487-488).",
            "Benign, not precancerous; improves over months to a year after stopping (TOM p488)."
        ],
        "clinical_pearl": "Females are affected more than males: estrogen, pregnancy and the birth control pill add to the effect of tobacco (TOM p487).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definition",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Discuss the effects of tobacco on oral pigmentation. Describe the etiology, clinical features and management of smoker's melanosis.
* **Short Notes (5 Marks each):** (a) Smoker's melanosis; (b) Role of nicotine in melanin production; (c) Differential diagnosis of gingival melanosis.
* **Brief Answers (2 Marks each):** (1) Prevalence; (2) Usual site; (3) Effect of cigarette number; (4) Role of estrogen; (5) Is it precancerous.

### Formal Verbatim Description *(TOM p487)*
> "Smoker's melanosis occurs in 25 to 31% of tobacco users and is characterized by discrete or coalescing multiple brown macules that usually involve the attached mandibular gingiva on the labial side, although pigmentation of the palate and buccal mucosa has also been associated with pipe smoking." """
            },
            {
                "title": "2. Etiopathogenesis",
                "content": """### Mechanism *(TOM p487)*
* Increased melanin production by melanocytes, with deposition in the basal cell layer and lamina propria. Microscopically similar to physiologic pigmentation or a melanotic macule.
* **Nicotine** (called a polycyclic compound) directly stimulates melanocytes to produce more melanosomes: basilar melanosis with varying melanin incontinence.
* **Polycyclic amines:** Araki et al reported that nicotine and benzpyrenes stimulate melanin production.
* Melanin may **protect** the mucosa by binding toxic agents from tobacco smoke."""
            },
            {
                "title": "3. Clinical Features",
                "content": """### Features *(TOM p487-488)*
* **Race:** most evident in whites, who lack physiologic pigmentation; dark-skinned smokers show more prominent pigmentation.
* **Sex:** females more than males, from the additive effect of estrogen. Raised estrogen in pregnancy and with birth control pills is linked to other hyperpigmentation such as melasma.
* **Age:** incidence rises with age, that is, with the duration of smoking. Gingival melanosis is increased in **children of parents who smoke**.
* **Location:** **anterior mandibular gingiva**; also palate, buccal and commissural mucosa, inferior surface of tongue and lip mucosa.
* **Color:** black-brown.

### Dose Relationship *(TOM p487-488)*
| Cigarettes per day | Prevalence of oral pigmentation |
| :--- | :--- |
| **None** | 3 percent |
| **1 to 3** | 9 percent |
| **More than 15** | 31 percent |"""
            },
            {
                "title": "4. Differential Diagnosis & Management",
                "content": """### Differential Diagnosis *(TOM p488)*
Racial melanosis, melanosis due to medications, Peutz-Jegher's syndrome, Addison's disease and early melanoma.

### Management *(TOM p488)*
* **Cessation of smoking:** improvement over months to a year.
* Of little significance, but may mask other lesions or be cosmetically objectionable.
* Benign, not precancerous; **biopsy** may be indicated to rule out melanoma."""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **Three, nine, thirty-one:** percent prevalence in non-smokers, light smokers and heavy smokers *(TOM p487-488)*.
* **Labial, mandibular, attached:** the three words of the site *(TOM p487)*.

**Must-draw:** Lower anterior labial gingiva with brown macules beside a bar chart of prevalence against cigarettes per day. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            _cmp("Smoker's Melanosis versus Physiologic Pigmentation (TOM p487-490)", "Feature|Smoker's melanosis|Physiologic pigmentation",
                 "Cause|Nicotine and polycyclic amines|Genetic; melanocyte activity",
                 "Sex|Females more|No predilection",
                 "Site|Anterior mandibular labial gingiva|Band on attached gingiva, symmetric",
                 "Course|Improves after stopping|Persistent"),
        ],
        "must_draw": "Lower anterior teeth with brown macules on the labial attached gingiva, beside three bars: 3 percent for none, 9 percent for 1 to 3 cigarettes, 31 percent for more than 15 cigarettes a day.",
        "viva_questions": _vq(
            "How common is smoker's melanosis?|25 to 31 percent of tobacco users [TOM p487]",
            "Usual site?|Attached mandibular gingiva on the labial side, anteriorly [TOM p487]",
            "Which sites are linked to pipe smoking?|Palate and buccal mucosa [TOM p487]",
            "How does nicotine act?|It directly stimulates melanocytes to produce more melanosomes [TOM p487]",
            "What protective role may melanin have?|It binds toxic agents from tobacco smoke [TOM p487]",
            "Which sex is affected more?|Females, from the additive effect of estrogen [TOM p487]",
            "In which race is it most evident?|Whites, who lack physiologic pigmentation [TOM p487]",
            "Prevalence in non-smokers?|3 percent [TOM p488]",
            "Prevalence with 1 to 3 cigarettes a day?|9 percent [TOM p487-488]",
            "Prevalence above 15 cigarettes a day?|31 percent [TOM p488]",
            "Is it precancerous?|No, it is benign [TOM p488]",
            "What is the treatment?|Cessation of smoking, with improvement over months to a year [TOM p488]",
            "Why might a biopsy be taken?|To rule out melanoma [TOM p488]"
        )
    },
    {
        "id": "om_m17_melanoma",
        "title": "Melanoma of the Oral Mucosa",
        "badge": "15-Mark Essay Model",
        "category": _CAT,
        "reading_time": "12 min read",
        "key_points": [
            "Oral mucosal melanoma is 0.2 to 8 percent of all melanomas; amelanotic type 2.3 percent (TOM p488).",
            "Radial growth stays in the epidermis; vertical growth enters the dermis (TOM p488).",
            "Superficial spreading 65-70, nodular 13-15, lentigo maligna 5-10 percent; acral lentiginous is the commonest oral type (TOM p488).",
            "Palate and maxillary gingiva account for 80 percent of oral lesions; average age 55 years (TOM p488).",
            "ABCD: asymmetry, border irregularity, color variation, diameter over 0.5 cm (TOM p489)."
        ],
        "clinical_pearl": "Nodular melanoma is invasive from the start and metastasizes early. It may be so poorly differentiated that it makes no melanin, so a pale nodule can still be a melanoma (TOM p488-489).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definition",
                "content": """### Likely Questions (Long Essay is the Textbook's Own Question, p503; Others Predicted)
* **Long Essay (15 Marks):** Give the classification of oral pigmentation. Write in detail about the types, clinical features, oral manifestations, radiological features, differential diagnosis and management of melanoma.
* **Short Notes (5 Marks each):** (a) Growth phases of melanoma; (b) Clinicopathologic types; (c) ABCD system; (d) Amelanotic melanoma.
* **Brief Answers (2 Marks each):** (1) Radial growth phase; (2) Hutchinson's freckle; (3) Oral sites; (4) Moth-eaten appearance; (5) First line chemotherapy.

### Formal Verbatim Definitions *(TOM p488)*
> **Melanoma:** "Melanoma is the malignant neoplasm of melanocytic origin that arises from a benign melanocytic lesion or de novo from melanocytes within otherwise normal skin or mucosa."

> **Amelanotic melanoma:** "Amelanotic malignant melanoma was defined as a tumor composed of nonpigmented melanocytes."

Also called **melanocarcinoma**; it is the **third most common cancer of skin**. A tumor without clinical pigmentation but with melanin on histopathology is also included as amelanotic in another report."""
            },
            {
                "title": "2. Growth Phases and Types",
                "content": """### Growth Phases *(TOM p488)*
| Phase | What happens | Seen in |
| :--- | :--- | :--- |
| **Radial** | Initial phase, may last many years; confined to the epidermis; cells spread horizontally through the basal layer | Lentigo-maligna, superficial spreading and acral lentiginous melanoma |
| **Vertical** | Neoplastic cells populate the underlying dermis | Predominates in nodular melanoma |

### Five Clinical Types *(TOM p488)*
1. Pigmented nodular
2. Nonpigmented nodular
3. Pigmented macular
4. Pigmented mixed
5. Nonpigmented mixed

### Four Clinicopathologic (Skin) Types *(TOM p488-489)*
| Type | Share | Growth and appearance |
| :--- | :--- | :--- |
| **Superficial spreading** | 65-70 percent; the commonest | Radial growth (premalignant melanosis or pagetoid melanoma in situ); sharply outlined, slightly elevated tan, brown, black or admixed patch, developing over several years; back of males (printed intercapsular), back of the legs of females |
| **Nodular** | 13-15 percent | Vertical growth only; deeply pigmented exophytic lesion, or amelanotic; metastasizes early, relatively poor prognosis |
| **Lentigo-maligna** | 5-10 percent | Radial phase (melanotic freckle of Hutchinson, printed Hutchins) up to 25 years; sun exposed skin of the elderly; flat, irregular patch with ill-defined margin; nodularity signals invasion |
| **Acral lentiginous** | Commonest in blacks and commonest **oral** type | Palms, soles, subungual area and mucous membrane; dark, irregular macule that becomes nodular |"""
            },
            {
                "title": "3. Clinical Features and Oral Manifestations",
                "content": """### Occurrence *(TOM p488)*
* Primary oral mucosal melanoma is extremely rare: **0.2 to 8 percent** of all melanomas; amelanotic type **2.3 percent**.
* **Age and sex:** extremely rare below 30; oral range **40 to 70 years**, average **55**; more common in men.
* **Site:** palate and maxillary gingiva, **80 percent** of oral lesions. In the head and neck, mucosal melanoma is most frequent in the conjunctiva, then the upper respiratory tract, then the oral cavity.

### Oral Manifestations *(TOM p489)*
* Begins as a **brown to black macule with irregular borders**, extends laterally, and a lobulated exophytic mass develops once vertical growth starts.
* **Ulceration** may develop early, but many lesions are dark, lobulated, exophytic masses without ulceration at diagnosis.
* **Pain** is not common except in ulcerated lesions; most lesions are relatively soft.

### Radiological Features *(TOM p489)*
* Usually only the soft tissues are affected; primary and secondary melanoma may rarely involve the jaw bone.
* **Moth-eaten**, irregular destruction, almost indistinguishable from **osteomyelitis**; patients have been treated for osteomyelitis until the error became apparent."""
            },
            {
                "title": "4. Diagnosis and Differential Diagnosis",
                "content": """### ABCD System *(TOM p489)*
| Letter | Sign | Reason |
| :--- | :--- | :--- |
| **A** | Asymmetry | Uncontrolled growth pattern |
| **B** | Border irregularity | Often with notching |
| **C** | Color variation | Brown to black, white, red and blue, with amount and depth of melanin |
| **D** | Diameter often greater than 0.5 cm | Large lesion |

### Differential Diagnosis *(TOM p489)*
| Lesion | Point of difference |
| :--- | :--- |
| **Oral melanotic macule, melanocytic nevus** | Lacks the ABCD features |
| **Melanotic neuroectodermal tumor of infancy** | Occurs in infants |
| **Ecchymotic patch** | Disappears within a few days |
| **Melanoplakia** | Firm; from infancy or puberty without change |
| **Intramucosal, compound or blue nevus** | As for oral melanotic macule |
| **Pigmented fibroma** | Histopathology needed |"""
            },
            {
                "title": "5. Management & Must-Draw",
                "content": """### Management *(TOM p489)*
* **Surgical excision** is the treatment for cutaneous melanoma. Regional node dissection when nodes are involved; **prophylactic node dissection is very controversial**.
* **Radiotherapy:** patients unable to have surgery, or as an adjuvant.
* **Preoperative chemotherapy:** occasionally, to reduce size. First line agent **dimethyltriazeno imidazole carboxamide**, alone or with vincristine or dactinomycin.
* **Immunotherapy:** interferon with cimetidine, believed to activate killer T-cells and inhibit suppressor T-cells.
* **Intralesional injection:** interferon and polyvalent melanoma antigen vaccine.

A further account is given in the topic on malignant melanoma under Cysts and Tumors (Chapter 13).

**Must-draw:** Radial and vertical growth phases, with the ABCD signs. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            _cmp("Radial versus Vertical Growth Phase (TOM p488)", "Feature|Radial|Vertical",
                 "Direction|Horizontal, through the basal layer|Down into the dermis",
                 "Meaning|Initial phase, may last many years|Invasive phase",
                 "Predominant type|Superficial spreading, lentigo-maligna, acral|Nodular",
                 "Clinical sign|Flat macule or patch|Nodularity, exophytic mass"),
            _cmp("Superficial Spreading versus Nodular Melanoma (TOM p488-489)", "Feature|Superficial spreading|Nodular",
                 "Share|65-70 percent|13-15 percent",
                 "Growth|Radial over several years|Vertical from the start",
                 "Appearance|Slightly elevated patch|Deeply pigmented or amelanotic nodule",
                 "Prognosis|Not stated|Relatively poor"),
        ],
        "must_draw": "Two sections of mucosa: radial growth with malignant melanocytes spreading along the basal layer, and vertical growth invading the connective tissue as a nodule. Label ABCD beside a lesion with an irregular border.",
        "viva_questions": _vq(
            "Define melanoma.|A malignant neoplasm of melanocytic origin arising from a benign melanocytic lesion or de novo from melanocytes [TOM p488]",
            "What proportion of melanomas is oral?|0.2 to 8 percent [TOM p488]",
            "What is the amelanotic share?|2.3 percent [TOM p488]",
            "What is the radial growth phase?|The initial phase, with the neoplasm confined to the epidermis and spreading horizontally [TOM p488]",
            "Which melanoma has almost no radial phase?|Nodular melanoma [TOM p488]",
            "Commonest melanoma of skin?|Superficial spreading, 65 to 70 percent [TOM p488]",
            "Commonest oral melanoma?|Acral lentiginous [TOM p488]",
            "Which type occurs on sun exposed skin of the elderly?|Lentigo-maligna melanoma [TOM p488]",
            "How long can its radial phase last?|Up to 25 years [TOM p488]",
            "Most frequent oral sites?|Palate and maxillary gingiva, 80 percent [TOM p488]",
            "Average age of oral melanoma?|55 years [TOM p488]",
            "Expand ABCD.|Asymmetry, border irregularity, color variation, diameter over 0.5 cm [TOM p489]",
            "Which disease does it mimic on a radiograph?|Osteomyelitis, by moth-eaten destruction [TOM p489]",
            "First line chemotherapy?|Dimethyltriazeno imidazole carboxamide [TOM p489]",
            "Why give interferon with cimetidine?|To activate killer T-cells and inhibit suppressor T-cells [TOM p489]",
            "What signals invasion in lentigo-maligna?|Appearance of nodularity [TOM p489]"
        )
    },
    {
        "id": "om_m17_drug_physiologic",
        "title": "Drug-induced, Physiologic, Postinflammatory and HIV Pigmentation",
        "badge": "Short Essay Model",
        "category": _CAT,
        "reading_time": "9 min read",
        "key_points": [
            "Antimalarials (quinacrine, chloroquine, hydroxychloroquine) give slate-gray pigment, usually on the hard palate (TOM p489).",
            "Minocycline alone among tetracyclines also pigments soft tissue (TOM p489).",
            "Drug pigment may persist up to one year after stopping the drug (TOM p490).",
            "Physiologic pigmentation: symmetric, persistent, stippling preserved, commonest on the gingiva (TOM p490).",
            "Dark and fair skin have the same number of melanocytes; the difference is activity (TOM p490)."
        ],
        "clinical_pearl": "Physiologic pigmentation does not alter normal architecture: stippling is still there. Loss of architecture or an atypical picture is the reason to biopsy (TOM p490).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Discuss diffuse melanin pigmentation of the oral cavity. Describe drug-induced and physiologic pigmentation.
* **Short Notes (5 Marks each):** (a) Drug-induced pigmentation; (b) Physiologic pigmentation of gingiva; (c) Postinflammatory pigmentation; (d) HIV oral melanosis.
* **Brief Answers (2 Marks each):** (1) Minocycline pigmentation; (2) Amodiaquine; (3) Dummett's view; (4) Cryotherapy for black gums; (5) Tongue in physiologic pigmentation.

### Formal Verbatim Definition *(TOM p490)*
> **Physiologic pigmentation:** "Physiologic pigmentation is one of these lesions and is defined as localized, symmetric hyperpigmentation which is commonly seen on attached gingiva." """
            },
            {
                "title": "2. Drug-induced Pigmentation",
                "content": """### Mechanisms *(TOM p489)*
Alone or in combination: **direct deposition** on oral surfaces; **local accumulation** after systemic absorption; **stimulation of melanin** related pathways; **bacterial metabolism**.

### Drugs and Their Pattern *(TOM p489-490)*
| Drug | Pattern |
| :--- | :--- |
| **Quinacrine, chloroquine, hydroxychloroquine** | Slate-gray, usually on the hard palate, after long term use; resembles silver arsphenamine pigmentation |
| **Amodiaquine** | Used in autoimmune disease; oral pigmentation in **10 percent** of long term users |
| **Minocycline** | Synthetic tetracycline for acne vulgaris; brown melanin deposits on hard palate, gingiva, mucous membranes and tongue. Tetracyclines pigment bones and teeth; minocycline alone also pigments soft tissue |
| **Birth control pill** | Brown pigmentation of facial skin and perioral region |
| **Phenolphthalein** | Well circumscribed hyperpigmentation of skin and oral mucosa |

### Differential Diagnosis and Treatment *(TOM p490)*
* Diffuse pattern is similar to **Addison's disease** and, in the palate, to **early superficial spreading melanoma**. History is of prime importance and biopsy is recommended.
* **Withdrawal of the drug;** pigmentation may persist for as long as **one year**."""
            },
            {
                "title": "3. Physiologic Pigmentation",
                "content": """### Etiopathogenesis *(TOM p490)*
* **Genetic:** probably genetically determined.
* **Dummett:** the degree is partially related to mechanical, chemical and physical stimulation.
* **Activity, not number:** no difference in the number of melanocytes between fair-skinned and dark-skinned individuals.
* **Age controversy:** Steigmann and Amir et al found all kinds of oral pigmentation in young children; Prinz claimed it is visible only after puberty.

### Clinical Features *(TOM p490)*
* Symmetric and persistent; does not alter normal architecture such as gingival **stippling**.
* Any age, no gender predilection.
* **Location:** any, most often the **gingiva** as a band on the attached gingiva; also buccal mucosa.
* **Color:** brown to black to blue, by amount and depth of melanin.
* **Tongue:** infrequent; at the tips of isolated groups of **filiform papillae**, rarely on the ventral surface.

### Differential Diagnosis and Treatment *(TOM p490)*
* Smoking associated melanosis, Peutz-Jegher's syndrome, Addison's disease and melanoma; biopsy if clinical features are atypical.
* **Gingival surgery** for the esthetic complaint of black gums.
* **Cryotherapy:** quick, simple, no bleeding and no scar compared with other methods."""
            },
            {
                "title": "4. Postinflammatory Pigmentation and HIV Oral Melanosis",
                "content": """### Postinflammatory Pigmentation *(TOM p490)*
* Follows mucosal reaction to injury or long-standing inflammatory disease, particularly **lichen planus**. Pathogenesis unclear.
* More frequent in dark-skinned individuals; multiple brown-black areas adjacent to reticular or erosive lesions of lichen planus.

### HIV Oral Melanosis *(TOM p491)*
* **Site:** buccal mucosa most frequently, then gingiva, palate and tongue.
* **Color:** diffuse, multifocal, macular brown pigmentation of the buccal mucosa."""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **Slate-gray palate:** ask about malaria tablets *(TOM p489)*.
* **Brown pigment in an acne patient:** ask about minocycline *(TOM p489)*.
* **Gingival band with intact stippling:** physiologic *(TOM p490)*.

**Must-draw:** Palate with slate-gray drug pigment, gingival band of physiologic pigment, and cheek with pigment around lichen planus lines. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            _cmp("Drug-induced versus Physiologic Pigmentation (TOM p489-490)", "Feature|Drug-induced|Physiologic",
                 "Site|Hard palate|Attached gingiva",
                 "Color|Slate-gray; brown with minocycline|Brown to black to blue",
                 "Onset|After long term drug use|Early life; age is debated",
                 "Course|May last one year after withdrawal|Persistent",
                 "Treatment|Stop the drug|None; gingival surgery or cryotherapy for esthetics"),
        ],
        "must_draw": "Three sketches: hard palate with slate-gray drug pigmentation, attached gingiva with a symmetric dark band and stippling, and cheek with brown areas beside reticular lichen planus.",
        "viva_questions": _vq(
            "Which antimalarials cause oral pigmentation?|Quinacrine, chloroquine and hydroxychloroquine [TOM p489]",
            "Usual site and color of drug pigmentation?|Hard palate, slate-gray [TOM p489]",
            "How often does amodiaquine pigment the mouth?|10 percent of long term users [TOM p489]",
            "What is special about minocycline?|It pigments soft tissue as well as bones and teeth [TOM p489]",
            "What do birth control pills cause?|Brown pigmentation of the facial skin and perioral region [TOM p490]",
            "How long can drug pigment persist?|As long as one year after stopping the drug [TOM p490]",
            "Define physiologic pigmentation.|Localized, symmetric hyperpigmentation commonly seen on attached gingiva [TOM p490]",
            "Do dark skinned people have more melanocytes?|No, their melanocytes are more active [TOM p490]",
            "What did Dummett suggest?|The degree is partly related to mechanical, chemical and physical stimulation [TOM p490]",
            "Which feature of the gingiva stays normal?|Stippling [TOM p490]",
            "Which tongue papillae are pigmented?|Filiform papillae, at their tips [TOM p490]",
            "Advantages of cryotherapy?|Quick, simple, no bleeding and no scar [TOM p490]",
            "Which disease classically leaves postinflammatory pigmentation?|Lichen planus [TOM p490]",
            "Commonest site of HIV melanosis?|Buccal mucosa [TOM p491]"
        )
    },
    {
        "id": "om_m17_addisons_disease",
        "title": "Addison's Disease: Oral Pigmentation of Adrenal Insufficiency",
        "badge": "15-Mark Essay Model",
        "category": _CAT,
        "reading_time": "9 min read",
        "key_points": [
            "Chronic adrenal insufficiency; about 1 in 100000 of the population (TOM p491).",
            "Tuberculosis was the leading cause; autoimmune destruction is the major cause now (TOM p491).",
            "Low glucocorticoid removes the feedback, ACTH stays high and stimulates melanocytes (TOM p491-492).",
            "Cheek is the commonest oral site; bluish black to pale brown or deep chocolate (TOM p492).",
            "Maintenance: 25 to 40 mg cortisone daily (TOM p492)."
        ],
        "clinical_pearl": "17-ketosteroids in the urine separate two dark patients: decreased in Addison's disease, elevated in hyperpituitarism (TOM p492).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definition",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Describe the etiology, pathogenesis, clinical features, oral manifestations, diagnosis and management of Addison's disease.
* **Short Notes (5 Marks each):** (a) Oral manifestations of Addison's disease; (b) Pathogenesis of pigmentation in Addison's disease; (c) Differential diagnosis of diffuse melanosis.
* **Brief Answers (2 Marks each):** (1) Causes; (2) Role of ACTH; (3) Oral site and color; (4) 17-ketosteroids; (5) Maintenance dose of cortisone.

### Formal Verbatim Definition *(TOM p491)*
> "Addison's disease is a hormonal disorder resulting from a severe or total deficiency of the hormones made in the adrenal cortex."

Also called **chronic adrenal insufficiency**. Relatively uncommon: **1 in 100000**. Characterized by **bronzing of the skin** and pigmentation of the mucous membrane. It is unclear how often oral pigmentation alone is the presenting feature."""
            },
            {
                "title": "2. Etiology and Pathogenesis",
                "content": """### Etiology *(TOM p491)*
* **Tuberculosis:** the leading cause until antibiotics were introduced.
* **Autoimmune:** the major cause now; antibodies attack the cells of the adrenal cortex and slowly destroy them over months to years.
* **Adrenocortical destruction:** bilateral destruction after tuberculosis or fungal infection, and idiopathic atrophy.
* **Others:** bilateral tumor metastasis, leukemic infiltration, amyloidosis, other chronic infections, CMV virus, surgical removal of the glands.
* Result: deficiency of both **glucocorticoids and mineralocorticoids**.

### Pathogenesis of the Pigment *(TOM p491-492)*
1. ACTH and **melanocyte stimulating hormone (MSH)** are similar in structure; ACTH has some melanocyte stimulating activity.
2. Normally, ACTH makes the cortex secrete glucocorticoids (such as hydrocortisone), which at a certain level stop ACTH production.
3. In Addison's disease the defective cortex produces little glucocorticoid, so the **feedback is not activated**.
4. The pituitary continues to produce ACTH; melanin increases; the skin becomes a **smoky tan or chestnut brown**."""
            },
            {
                "title": "3. Clinical Features",
                "content": """### General *(TOM p492)*
Fatigue, weakness, weight loss, nausea, abdominal pain, diarrhea, vomiting and mood disturbances, steadily worse with progressive loss of cortisol and aldosterone.

### Skin Signs *(TOM p492)*
* Generalized darkening that may look like an **inappropriate tan on a very ill person**.
* Most evident on light-exposed areas; also body folds, sites of pressure and friction, creases of palms and soles.
* Prominent on nipples, armpits, genitals and gums (buccal mucosa).
* Women may lose androgen-stimulated hair (pubic and underarm).

### Pigmentation *(TOM p492)*
* Usually early and one of the most prominent signs.
* Two forms: **deep tanning** of skin and mucous membrane, heavier over pressure points (usual); **distinct brownish macules** on oral mucosa and skin (infrequent).

### Oral Manifestations *(TOM p492)*
* **Cheek** is the commonest oral site.
* **Bluish black to pale brown or deep chocolate**, spreading over the buccal mucosa from the angle of the mouth, or on the gingiva, tongue and lips."""
            },
            {
                "title": "4. Diagnosis, Differential Diagnosis & Management",
                "content": """### Diagnosis *(TOM p492)*
* Tests of **cortisol and aldosterone** levels in blood and urine.
* Clinical signs with characteristic changes in blood **sodium and chloride** levels.

### Differential Diagnosis *(TOM p492)*
| Condition | Point of difference |
| :--- | :--- |
| **Hyperpituitarism** | Urinary 17-ketosteroids elevated; decreased in Addison's disease |
| **Argyria** | History of silver ingestion |
| **Peutz-Jegher's, Albright's, von Recklinghausen's** | Confused with the macular type; their attending features separate them |

### Management *(TOM p492)*
Adequate corticosteroid maintenance: average daily dose of **25 to 40 mg cortisone**."""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **Oral pigment can precede the crisis:** ask about weakness and weight loss *(TOM p492)*.
* **Pressure points and creases** are darker than the rest *(TOM p492)*.

**Must-draw:** The pituitary-adrenal feedback loop, normal and broken, leading to melanocyte stimulation. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            _cmp("Addison's Disease versus Hyperpituitarism (TOM p492, p494)", "Feature|Addison's disease|Hyperpituitarism",
                 "Fault|Adrenal cortex destroyed|Pituitary overactive",
                 "ACTH and MSH|High from lost feedback|High from over-secretion",
                 "Urinary 17-ketosteroids|Decreased|Elevated"),
            _cmp("Addison's Disease versus Peutz-Jegher's Syndrome (TOM p492-493)", "Feature|Addison's disease|Peutz-Jegher's syndrome",
                 "Pattern|Diffuse tanning|Freckle like macules, 1-10 mm",
                 "Main oral site|Buccal mucosa from the angle of the mouth|Lower lip and buccal mucosa",
                 "Systemic problem|Adrenal insufficiency|Intestinal polyps",
                 "Onset|Acquired|Birth or early childhood"),
        ],
        "must_draw": "Two feedback loops side by side: normal (pituitary, ACTH, adrenal, cortisol, inhibition) and Addison's disease (failed adrenal, no inhibition, high ACTH, melanocytes stimulated, dark cheek).",
        "viva_questions": _vq(
            "Define Addison's disease.|A hormonal disorder from severe or total deficiency of the hormones made in the adrenal cortex [TOM p491]",
            "How common is it?|1 in 100000 of the population [TOM p491]",
            "Leading cause before antibiotics?|Tuberculosis [TOM p491]",
            "Major cause now?|Autoimmune destruction of the adrenal cortex [TOM p491]",
            "Why does the skin darken?|Lost feedback keeps ACTH high, and ACTH stimulates melanocytes [TOM p491-492]",
            "Which hormone resembles ACTH in structure?|Melanocyte stimulating hormone [TOM p491]",
            "Commonest oral site?|The cheek [TOM p492]",
            "Color of oral pigment?|Bluish black to pale brown or deep chocolate [TOM p492]",
            "Where is skin pigment heaviest?|Over pressure points and light-exposed areas, folds and creases [TOM p492]",
            "Which blood electrolytes change?|Sodium and chloride [TOM p492]",
            "Which tests give a definitive diagnosis?|Cortisol and aldosterone levels in blood and urine [TOM p492]",
            "17-ketosteroids in Addison's disease?|Decreased [TOM p492]",
            "Maintenance dose?|25 to 40 mg cortisone daily [TOM p492]"
        )
    },
    {
        "id": "om_m17_peutz_jegher",
        "title": "Peutz-Jegher's Syndrome",
        "badge": "Short Essay Model",
        "category": _CAT,
        "reading_time": "8 min read",
        "key_points": [
            "Autosomal dominant: gastrointestinal polyps with pigmented macules of lip and skin (TOM p492).",
            "Described by Peutz in 1921 and Jegher in 1949; LKB1 gene on chromosome 19 (TOM p492).",
            "Polyps are commonest in the jejunum and become symptomatic between 10 and 30 years (TOM p492).",
            "Spots 1 to 10 mm, lower lip and buccal mucosa; skin spots fade but buccal spots remain (TOM p493).",
            "Precancerous syndrome: cancers in 50 percent of patients (TOM p493)."
        ],
        "clinical_pearl": "The spots matter only as a clue. A child with recurrent unexplained abdominal pain should have the lips and cheeks examined for them (TOM p493).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definition",
                "content": """### Likely Questions (Peutz-Jeghers Syndrome is a Textbook Short Question, p503; Others Predicted)
* **Long Essay (15 Marks):** Name the syndromes associated with oral pigmentation. Describe Peutz-Jegher's syndrome in detail.
* **Short Notes (5 Marks each):** (a) Peutz-Jeghers syndrome; (b) Circumoral pigmentation; (c) Clinical significance of perioral macules in a child.
* **Brief Answers (2 Marks each):** (1) Gene defect; (2) Commonest site of polyps; (3) Which spots fade; (4) Cancer risk; (5) How it differs from freckles.

### Formal Verbatim Definition *(TOM p492)*
> "Peutz-Jegher's syndrome (PJS) is a rare familial disease first described by Peutz in 1921 and Jegher 1949 is an autosomal dominant disorder featuring gastrointestinal polyp and the pigmented macule on the lip and skin."

Also called **hereditary intestinal polyposis syndrome**."""
            },
            {
                "title": "2. Etiology",
                "content": """### Genetics *(TOM p492)*
* Germline mutations of the **LKB1 (STK11) gene** on **chromosome 19p13.3**: nonsense, frameshift and missense mutations, all inactivating.
* The gene encodes a **threonine kinase** and behaves like a **tumor suppressor gene**; the text adds that it has not been possible to determine the gene conclusively to date.
* Loss of the normal allele can result in **hamartomatous polyps**.
* Beta-catenin, adenomatous polyposis coli, K-ras and p53 mutations have also been investigated.
* Mucocutaneous melanin spots are seen in **93 percent** of patients, even in infancy: around the mouth, nose, cheek mucosa, hand, foot, sometimes perianal and genital areas."""
            },
            {
                "title": "3. Clinical Features",
                "content": """### Intestinal *(TOM p492-493)*
* Childhood onset, no sex predilection.
* **Polyps** anywhere in the gastrointestinal tract, most often the small bowel, especially the **jejunum**; number and growth rate vary.
* Symptomatic between **10 and 30 years**: ulceration with bleeding, obstruction, diarrhea, **intussusception**; anemia from chronic blood loss.
* Usually benign, but malignant transformation may occur. Accepted as a precancerous syndrome: cancers in **50 percent** of patients.
* **Tuberous sclerosis** is described as a frequent neurologic problem: hamartomatous polyp, mental retardation, epilepsy and adenoma sebaceum (printed cebaceum).

### Pigmentation *(TOM p493)*
* Multifocal, macular, freckle like, about the hands and perioral skin; intraorally gingiva, buccal and labial mucosa.
* **1 to 10 mm** in diameter, asymptomatic.
* Particularly the **lower lip and buccal mucosa**; rarely upper lip, tongue, palate and gingiva.
* Appear at birth or in early childhood; may gradually disappear from the **skin** but **not from the buccal mucosa**.
* Bluish-black on skin, brownish in the mouth."""
            },
            {
                "title": "4. Differential Diagnosis, Significance & Management",
                "content": """### Differential Diagnosis *(TOM p493)*
| Condition | Distribution |
| :--- | :--- |
| **Peutz-Jegher's syndrome** | Acral, perioral and oral |
| **Freckles** | Usually on sun exposed areas |
| **Generalized lentigines** | Widely scattered |

### Clinical Significance *(TOM p493)*
* A diagnostic clue to the more serious intestinal problem.
* Patients with **ileus attacks and anemia** should be investigated for polyps and pigmentation.
* Diagnosed patients should be evaluated for **cancer**, and **family screening** considered.

### Management *(TOM p493)*
**Referral to a gastroenterologist.** No treatment is required for the oral lesions."""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **Skin fades, mouth stays** *(TOM p493)*.
* **Jejunum** is the favorite bowel site *(TOM p492)*.
* **Lower lip rather than upper** *(TOM p493)*.

**Must-draw:** Face with perioral and lower lip macules linked to small bowel polyps with intussusception. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            _cmp("Peutz-Jegher's Macules versus Freckles (TOM p493)", "Feature|Peutz-Jegher's syndrome|Freckles",
                 "Distribution|Acral, perioral, oral|Sun exposed areas",
                 "Buccal mucosa|Involved and persistent|Not described",
                 "Systemic link|Intestinal polyps, cancer|None"),
        ],
        "must_draw": "Lips and perioral skin with small dark macules, more on the lower lip, and an arrow to a loop of jejunum with polyps. Note autosomal dominant, LKB1 on chromosome 19.",
        "viva_questions": _vq(
            "Inheritance of Peutz-Jegher's syndrome?|Autosomal dominant [TOM p492]",
            "Who described it?|Peutz in 1921 and Jegher in 1949 [TOM p492]",
            "Which gene and chromosome?|LKB1 (STK11) on chromosome 19p13.3 [TOM p492]",
            "What does the gene normally do?|Encodes a threonine kinase that acts as a tumor suppressor [TOM p492]",
            "How many patients show pigmentation?|93 percent [TOM p492]",
            "Commonest site of the polyps?|Small bowel, especially the jejunum [TOM p492]",
            "When do polyps become symptomatic?|Between 10 and 30 years [TOM p492]",
            "Name three intestinal complications.|Bleeding, obstruction and intussusception [TOM p492]",
            "Cancer risk?|Cancers are seen in 50 percent of patients [TOM p493]",
            "Size of the spots?|1 to 10 mm [TOM p493]",
            "Which oral sites are typical?|Lower lip and buccal mucosa [TOM p493]",
            "Which spots persist?|Those of the buccal mucosa [TOM p493]",
            "Management of oral lesions?|None; refer to a gastroenterologist [TOM p493]"
        )
    },
    {
        "id": "om_m17_neurofibromatosis_albright",
        "title": "Neurofibromatosis, Albright's Syndrome and Hormonal Pigmentation",
        "badge": "Short Essay Model",
        "category": _CAT,
        "reading_time": "8 min read",
        "key_points": [
            "Neurofibromatosis triad: pigmentation, skin and mucosal tumors, tumors of nerves (TOM p493).",
            "Cafe-au-lait spots occur in both neurofibromatosis and Albright's syndrome (TOM p493-494).",
            "Intrinsic bone tumors look cyst like; extrinsic tumors erode or deform the bone surface (TOM p493-494).",
            "Albright's syndrome: fibrous dysplasia, skin lesions and endocrine disturbance (TOM p494).",
            "Chloasma gravidarum: third trimester, circumoral tissues and nipples, fades after delivery (TOM p494)."
        ],
        "clinical_pearl": "Cafe-au-lait spots with soft skin tumors point to neurofibromatosis; the same spots with bone lesions and endocrine disturbance point to Albright's syndrome (TOM p493-494).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions (Albright's Syndrome is a Textbook Short Question, p503; Others Predicted)
* **Long Essay (15 Marks):** Describe the clinical features, oral manifestations, radiographic features and management of neurofibromatosis.
* **Short Notes (5 Marks each):** (a) Albright's syndrome; (b) Von Recklinghausen's disease; (c) Cafe-au-lait spots; (d) Chloasma gravidarum.
* **Brief Answers (2 Marks each):** (1) Triad of neurofibromatosis; (2) Inheritance; (3) Intrinsic bone tumor; (4) Pigmentation with oral contraceptives; (5) Pituitary hyperfunction.

### Formal Verbatim Description *(TOM p494)*
> **Albright's syndrome:** "A type of fibrous dysplasia involving all the bones in the skeleton accompanied by the lesions of the skin and endocrine disturbances of varying types"

> **Chloasma gravidarum:** "Increased ACTH levels during pregnancy is the cause of abnormal pigmentation of circumoral tissues and nipples are seen in the third trimester of pregnancy, this is called as chloasma gravidarum." """
            },
            {
                "title": "2. Neurofibromatosis (Von Recklinghausen's Disease)",
                "content": """### Clinical Features *(TOM p493)*
* **Autosomal dominant;** multiple neurofibromas of the skin with brown spots.
* **Triad:** areas of pigmentation; sessile or pedunculated tumors of skin and mucous membrane; tumors of nerves.
* **Tumors:** plexiform, soft, smooth, fluctuant, flesh colored, nodular or pedunculated. Multiple cavernous neurofibroma and axillary folding (printed auxiliary) can be seen.
* **Cafe-au-lait spots:** cutaneous lesions characteristic of the disease.

### Oral Manifestations *(TOM p493)*
* Melanin pigmentation of the oral mucosa, **lips** being the common site.
* Intraoral growths.

### Radiographic Features *(TOM p493-494)*
| Bone tumor | Appearance |
| :--- | :--- |
| **Intrinsic** | Tumor mass within the bone: central cyst like radiolucency, subperiosteal bone blister, irregular areas of bone destruction |
| **Extrinsic** | Area of bone destruction, or prevents normal development of the bone contour; superficial depressions, elevations, pits and cavities |

### Differential Diagnosis and Management *(TOM p494)*
* **Basal cell syndrome:** tumor restricted to skin of face, neck and chest; pigmentation is not a feature.
* **Gardner's syndrome** (printed Gardener's): pigmentation is not seen.
* **Surgical excision** of individual lesions."""
            },
            {
                "title": "3. Albright's Syndrome",
                "content": """### Features *(TOM p494)*
* Fibrous dysplasia with skin lesions and endocrine disturbances. (The book says all the bones of the skeleton are involved.)
* Skin lesions are irregularly pigmented melanotic spots, **cafe-au-lait** because of their light brown color.
* More common on the **lips**.

### Differential Diagnosis *(TOM p494)*
* **Addison's disease:** discrete macules are seen in adrenal insufficiency.
* **Peutz-Jegher's syndrome:** pigmented macules restricted to areas around the body orifices and on the fingers."""
            },
            {
                "title": "4. Pituitary Hyperfunction, Pregnancy and Sex Hormones",
                "content": """### Hyperfunction of the Pituitary *(TOM p494)*
Increased secretion of **ACTH and MSH** raises the melanization rate.

### Pregnancy and Female Sex Hormones *(TOM p494)*
* **Chloasma gravidarum:** raised ACTH in pregnancy; circumoral tissues and nipples; third trimester.
* Also with **oral contraceptives** containing large doses of sex hormones; the function of the pituitary gland is increased.
* Occasionally diffuse browning of the oral mucosa, which slowly **disappears after delivery**."""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **Spots plus lumps:** neurofibromatosis. **Spots plus bone plus hormones:** Albright's *(TOM p493-494)*.
* **ACTH is the common thread** in Addison's disease, pituitary hyperfunction, pregnancy and hemochromatosis *(TOM p491-495)*.

**Must-draw:** Two body outlines comparing the two cafe-au-lait diseases. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            _cmp("Neurofibromatosis versus Albright's Syndrome (TOM p493-494)", "Feature|Neurofibromatosis|Albright's syndrome",
                 "Basic lesion|Neurofibromas, nerve tumors|Fibrous dysplasia",
                 "Skin|Cafe-au-lait spots and soft tumors|Cafe-au-lait spots",
                 "Endocrine disturbance|Not listed|Present, of varying types",
                 "Oral pigment|Lips|Lips"),
            _cmp("Intrinsic versus Extrinsic Bone Tumor in Neurofibromatosis (TOM p493-494)", "Feature|Intrinsic|Extrinsic",
                 "Position|Within the bone|Against the surface",
                 "Appearance|Cyst like radiolucency, bone blister|Pits, depressions, loss of contour"),
        ],
        "must_draw": "Two body outlines: neurofibromatosis with cafe-au-lait spots and soft pedunculated tumors, Albright's syndrome with cafe-au-lait spots and expanded bone lesions, with a strip for chloasma of pregnancy.",
        "viva_questions": _vq(
            "Other name of neurofibromatosis?|Von Recklinghausen's disease [TOM p493]",
            "Inheritance?|Autosomal dominant [TOM p493]",
            "Give the clinical triad.|Pigmentation, tumors of skin and mucous membrane, and tumors of nerves [TOM p493]",
            "What are cafe-au-lait spots?|Light brown irregular melanotic skin spots [TOM p493-494]",
            "Common oral site of pigment in neurofibromatosis?|Lips [TOM p493]",
            "Radiographic picture of an intrinsic bone tumor?|Central cyst like radiolucency, subperiosteal bone blister, irregular destruction [TOM p493]",
            "What does an extrinsic tumor do?|Destroys the surface or prevents normal contour of the bone [TOM p494]",
            "How does basal cell syndrome differ?|No pigmentation; tumors on face, neck and chest [TOM p494]",
            "Components of Albright's syndrome?|Fibrous dysplasia, skin pigmentation and endocrine disturbances [TOM p494]",
            "What is chloasma gravidarum?|Pigmentation of circumoral tissues and nipples in the third trimester [TOM p494]",
            "Which hormone causes it?|Raised ACTH [TOM p494]",
            "What happens after delivery?|The pigmentation slowly disappears [TOM p494]",
            "How is neurofibromatosis treated here?|Surgical excision of individual lesions [TOM p494]"
        )
    },
    {
        "id": "om_m17_ecchymosis_hematoma",
        "title": "Brown Heme Associated Lesions: Petechiae, Ecchymosis and Hematoma",
        "badge": "Short Essay Model",
        "category": _CAT,
        "reading_time": "10 min read",
        "key_points": [
            "Petechiae are pinpoint; ecchymosis is larger than 2 cm here, greater than 3 mm on p481 (TOM p481, p494).",
            "Color runs from bright red to brown as hemoglobin degrades to hemosiderin; no blanching (TOM p494).",
            "Hematoma clots within 24 hours and becomes a hard, black, painless mass (TOM p495).",
            "Lingual or floor of mouth hematoma can obstruct the airway (TOM p495).",
            "Observe for 2 weeks; failure to resolve needs a biopsy (TOM p496)."
        ],
        "clinical_pearl": "A hematoma without significant trauma is a blood dyscrasia until proved otherwise (TOM p496).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Define hematoma. Describe the etiology, clinical features, differential diagnosis and treatment of oral hematoma.
* **Short Notes (5 Marks each):** (a) Petechiae and ecchymoses; (b) Lingual hematoma; (c) Color changes of a bruise; (d) Management of a contusion.
* **Brief Answers (2 Marks each):** (1) Why a hematoma does not blanch; (2) Palatal petechiae in infectious mononucleosis; (3) Self-limiting nature; (4) Cold packs; (5) Hematoma without trauma.

### Formal Verbatim Definitions *(TOM p494-495)*
> **Ecchymoses and petechiae:** "They are purpuric submucosal and subcutaneous hemorrhages. Petechiae are minute pinpoint hemorrhages while ecchymosis is larger than 2 cm in diameter."

> **Hematoma:** "Hematoma is a localized collection of blood, usually clotted, in a tissue or organ." """
            },
            {
                "title": "2. Ecchymoses and Petechiae",
                "content": """### Clinical Features *(TOM p494)*
* **Site:** common on lips and face.
* **Cause:** immediately follows a traumatic event, with erythrocyte extravasation into the submucosa.
* **Color:** bright red macule, or swelling if a hematoma forms; brown after hemoglobin is degraded to **hemosiderin**. Does **not blanch**.
* **Fluctuance:** the hemorrhage is slow and there is not sufficient blood to pool.

### Differential Diagnosis *(TOM p494)*
| Possibility | How it is separated |
| :--- | :--- |
| **Amalgam tattoo, oral melanotic macule, junctional nevus, melanoma, telangiectasia of Rendu-Osler-Weber syndrome** | Recent trauma, change from bluish brown to green to yellow, and disappearance within 4 to 5 days indicate petechiae |
| **Trauma from fellatio** | Blue to green to yellow, gone in a few days; careful history |
| **Trauma from vomiting and coughing** | Broad linear red or bluish bruise |
| **Infectious mononucleosis** | Malaise, enlarged neck nodes, positive monospot, then positive Paul Bunnell heterophil test |
| **Hemostatic disease** | Complete blood examination |

**Management:** surgery, after detection of the disease."""
            },
            {
                "title": "3. Hematoma: Etiology and Clinical Features",
                "content": """### Etiology *(TOM p495)*
* Internal bleeding; exists as bruises (ecchymoses) but can develop in organs.
* **Lingual hematoma:** maxillofacial trauma with tongue laceration, post-extraction complication, severe hypertension, anticoagulant therapy, surgical implant placement; periodontal flap procedures may also cause it.
* Traumatized capillary beds extravasate blood into perivascular connective tissue; poor circulation pools blood, releases prostaglandin and deepens the inflammation.

### Clinical Features *(TOM p495)*
| Stage | Features |
| :--- | :--- |
| **Early** | Brown or blue, macular or swollen; fluctuant, rubbery, discrete; overlying mucosa readily movable, slightly warm; digital pressure induces stinging |
| **Within 24 hours** | Completely clotted: hard, black, painless mass |
| **Following days** | Black to blue to green to yellow, if superficial |
| **Infected** | Painful; with a pyogenic infection the firm clot softens and becomes fluctuant as pus accumulates |

* Does **not blanch**: the blood is extravasated. (The sentence is printed as "intraluminal but extravasated".)
* **Tongue:** swallowing and speech are affected. Extension below the tongue **obstructs the airway**. Floor of mouth hematoma is more problematic because fascial planes are involved."""
            },
            {
                "title": "4. Hematoma: Differential Diagnosis and Treatment",
                "content": """### Differential Diagnosis *(TOM p496)*
* A history of accident, surgery or local anesthetic injection can almost always be elicited.
* Hemorrhagic mucocele, tattoo, hemangioma or varix, nevus, melanoma.
* **Ecchymosis of blood dyscrasia:** identical, but trauma is minor and lesions are usually multifocal.

### Treatment *(TOM p496)*
1. **Self-limiting:** rising tissue pressure equalizes with the hydrostatic pressure in the injured vessel.
2. **Large arteriole damaged:** pressure bandage over the accessible area.
3. **Expanding or painful:** evacuate with an aspirating syringe, then a pressure bandage to prevent re-formation.
4. **Respiratory problem:** hospitalize; establish and maintain the airway.
5. **Antibiotic** may be given to prevent secondary infection.
6. **Contusion:** ice or cold packs a few times a day for vasoconstriction, which decreases hemorrhage and edema; the summary box adds heat therapy later.
7. **Observe for 2 weeks;** failure to resolve means the impression was incorrect and a **biopsy** is needed.
8. **Intracranial hematoma:** immediate specialized medical attention."""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **Color clock:** red, blue or brown, black, blue, green, yellow *(TOM p494-495)*.
* **No trauma, think blood:** suspect purpura of a blood dyscrasia *(TOM p496)*.

**Must-draw:** Hematoma timeline from fluctuant to clotted to resolving, with the airway warning. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            _cmp("Petechiae, Ecchymosis and Hematoma (TOM p481, p494-495)", "Feature|Petechiae|Ecchymosis|Hematoma",
                 "Size|Pinpoint, 1 to 2 mm|Over 3 mm (p481) or over 2 cm (p494)|A swelling of any size",
                 "Blood|Extravasated|Extravasated|Pooled and clotted",
                 "Feel|Flat|Flat|Fluctuant, then hard",
                 "Blanching|No|No|No"),
            _cmp("Traumatic versus Dyscrasia Bleeding (TOM p496)", "Feature|Trauma|Blood dyscrasia",
                 "Injury|Significant|Minor or absent",
                 "Number|Usually one|Multifocal",
                 "Action|Observe 2 weeks|Blood examination"),
        ],
        "must_draw": "Three-stage timeline of a tongue hematoma: fluctuant blue swelling, hard black mass at 24 hours, green and yellow resolution, with an arrow showing the airway narrowed by a floor of mouth hematoma.",
        "viva_questions": _vq(
            "Define hematoma.|A localized collection of blood, usually clotted, in a tissue or organ [TOM p495]",
            "Differentiate petechiae and ecchymosis.|Petechiae are pinpoint; ecchymosis is larger than 2 cm [TOM p494]",
            "Why does an ecchymosis turn brown?|Hemoglobin is degraded to hemosiderin [TOM p494]",
            "In how many days do petechiae disappear?|4 to 5 days [TOM p494]",
            "Which tests confirm infectious mononucleosis?|Monospot, then Paul Bunnell heterophil test [TOM p494]",
            "Name causes of lingual hematoma.|Trauma, extraction, severe hypertension, anticoagulants, implant surgery [TOM p495]",
            "When does a hematoma clot completely?|Usually within 24 hours [TOM p495]",
            "Why does it not blanch?|The blood is extravasated [TOM p495]",
            "Danger of a sublingual hematoma?|Airway obstruction [TOM p495]",
            "Why is a hematoma self-limiting?|Tissue pressure equalizes with the pressure in the vessel [TOM p496]",
            "What do cold packs do?|Vasoconstriction, reducing hemorrhage and edema [TOM p496]",
            "How long do you observe?|2 weeks, then biopsy if unresolved [TOM p496]",
            "What does hematoma without trauma suggest?|Purpura associated with a blood dyscrasia [TOM p496]",
            "How is an expanding hematoma treated?|Aspiration, then a pressure bandage [TOM p496]"
        )
    },
    {
        "id": "om_m17_hemochromatosis",
        "title": "Hemochromatosis, Carotenemia, Jaundice and Cyanosis",
        "badge": "Short Essay Model",
        "category": _CAT,
        "reading_time": "6 min read",
        "key_points": [
            "Hemochromatosis tetrad: liver cirrhosis, diabetes, cardiac failure and bronze skin (TOM p495).",
            "The tan is melanin, not hemosiderin: iron destroys the adrenal cortex and ACTH rises (TOM p495).",
            "Intraoral site: junction of the hard and soft palate, diffuse black brown (TOM p495).",
            "Carotenemia: orange to yellow, palms, soles and soft palate, from carrots, sweet potatoes and egg (TOM p495).",
            "Cyanosis: generalized bluish cast from reduced hemoglobin (TOM p491)."
        ],
        "clinical_pearl": "Bronze diabetes is a trap question: the bronze is melanin, driven by ACTH after iron destroys the adrenal cortex, exactly as in Addison's disease (TOM p495).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definition",
                "content": """### Likely Questions (Hemochromatosis is a Textbook Short Question, p503; Others Predicted)
* **Long Essay (15 Marks):** Discuss pigmentation of the oral mucosa derived from blood and its breakdown products.
* **Short Notes (5 Marks each):** (a) Hemochromatosis or bronze diabetes; (b) Carotenemia; (c) Cyanosis; (d) Jaundice.
* **Brief Answers (2 Marks each):** (1) Tetrad; (2) Organs involved; (3) Palatal site; (4) Foods causing carotenemia; (5) Causes of cyanosis.

### Formal Verbatim Description *(TOM p495)*
> "Bronze diabetes (hemochromatosis) is a disorder in which excess iron is deposited in the body and results in eventual sclerosis and dysfunction of the tissue and organ involved." """
            },
            {
                "title": "2. Hemochromatosis or Bronze Diabetes",
                "content": """### Features *(TOM p495)*
* **Tetrad:** liver cirrhosis, diabetes, cardiac failure and bronze skin.
* **Organs:** liver, skin, pancreas and adrenal gland.
* **Sex:** **80 percent** in men.
* **Color:** blue gray skin, especially over genitals, face and arms.
* **Intraoral:** diffuse black brown pigmentation at the **junction of hard and soft palate**.

### Mechanism of the Tan *(TOM p495)*
Heavy iron deposits **destroy the adrenal cortex**, ACTH rises, and **melanin** production increases. It is not deposition of hemosiderin in the skin."""
            },
            {
                "title": "3. Carotenemia and Jaundice",
                "content": """### Carotenemia *(TOM p495)*
* Chronic excessive carotene from long, continuous consumption of **carrots, sweet potatoes and egg**.
* Orange to yellow pigmentation of skin and oral mucosa, most intense on the **palms, soles and soft palate**.

### Jaundice *(TOM p495)*
* Yellow or green discoloration of skin and mucous membrane with **bile pigments**.
* Oral mucosa yellowish; tongue heavily coated."""
            },
            {
                "title": "4. Cyanosis",
                "content": """### Cause and Features *(TOM p491)*
* Caused by a change in the proportion of reduced to oxygenated hemoglobin in blood. The book prints a *decrease* in reduced hemoglobin, apparent when reduced Hb is *less* than **5 g/100 mL**. Recorded as printed; the direction appears to be a misprint, since cyanosis is due to an increase in reduced hemoglobin above that figure (this correction is extra, not from the source).
* Generalized **bluish cast** to the skin in light skinned individuals.
* A generalized **green** cast may be caused by congenital heart defect, right ventricular failure and ventricular fibrillation, and is associated with **clubbing**.
* **Cold weather** may cause peripheral cyanosis of the lip."""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **Four organs, four signs:** liver, pancreas, heart, skin *(TOM p495)*.
* **Orange palms with the soft palate:** carotene. **Yellow mucosa with a coated tongue:** bile *(TOM p495)*.

**Must-draw:** Chain from iron deposit to adrenal damage to ACTH to melanin, with the palatal junction marked. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            _cmp("Carotenemia versus Jaundice (TOM p495)", "Feature|Carotenemia|Jaundice",
                 "Pigment|Carotene from diet|Bile pigments",
                 "Color|Orange to yellow|Yellow or green",
                 "Site|Palms, soles, soft palate|Skin and mucous membrane; coated tongue"),
            _cmp("Hemochromatosis versus Addison's Disease (TOM p491-495)", "Feature|Hemochromatosis|Addison's disease",
                 "Primary fault|Iron overload|Autoimmune or tuberculous destruction",
                 "Pigment|Melanin from raised ACTH|Melanin from raised ACTH",
                 "Oral site|Junction of hard and soft palate|Buccal mucosa"),
        ],
        "must_draw": "Flow chart: iron overload, deposits in liver, pancreas, heart, adrenal and skin; adrenal damage, ACTH up, melanin up; with a palate sketch pigmented at the hard and soft palate junction.",
        "viva_questions": _vq(
            "Give the tetrad of hemochromatosis.|Liver cirrhosis, diabetes, cardiac failure and bronze skin [TOM p495]",
            "Which pigment causes the tan?|Melanin, from raised ACTH [TOM p495]",
            "Why does ACTH rise?|Heavy iron deposits destroy the adrenal cortex [TOM p495]",
            "Which sex is affected?|80 percent are men [TOM p495]",
            "Where is the oral pigment?|At the junction of hard and soft palate [TOM p495]",
            "Which organs are involved?|Liver, skin, pancreas and adrenal gland [TOM p495]",
            "What causes carotenemia?|Long consumption of carrots, sweet potatoes and egg [TOM p495]",
            "Where is its color most intense?|Palms, soles and soft palate [TOM p495]",
            "What is the tongue like in jaundice?|Heavily coated [TOM p495]",
            "Which pigment stains in jaundice?|Bile pigments [TOM p495]",
            "Which hemoglobin matters in cyanosis?|Reduced hemoglobin, about 5 g/100 mL [TOM p491]",
            "What causes peripheral cyanosis of the lip?|Cold weather [TOM p491]"
        )
    },
    {
        "id": "om_m17_amalgam_tattoo",
        "title": "Exogenous Pigmentation: Graphite and Amalgam Tattoo",
        "badge": "Short Essay Model",
        "category": _CAT,
        "reading_time": "8 min read",
        "key_points": [
            "Exogenous pigmentation: accidental, iatrogenic and heavy metal (TOM p496).",
            "Graphite tattoo: broken pencil point, palate, does not blanch (TOM p496).",
            "Amalgam tattoo or localized argyrosis: estimated incidence 8 percent (TOM p496).",
            "Gingiva and alveolar mucosa, mandible more than maxilla, female to male 1.8 to 1 (TOM p496).",
            "Blue black macule; the radiograph may show the metal; no malignant potential (TOM p496-497)."
        ],
        "clinical_pearl": "Lesions visible on a radiograph are usually not biopsied; a blue black spot without visible metal is, because melanoma must be ruled out (TOM p497).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definition",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Define and classify exogenous pigmentation of the oral cavity. Describe amalgam tattoo.
* **Short Notes (5 Marks each):** (a) Amalgam tattoo; (b) Graphite tattoo; (c) Accidental pigmentation; (d) Iatrogenic pigmentation.
* **Brief Answers (2 Marks each):** (1) Localized argyrosis; (2) Metals in the amalgam tattoo; (3) Commonest site; (4) How to separate it from hemangioma; (5) When to biopsy.

### Formal Verbatim Definition *(TOM p496)*
> **Exogenous pigmentation:** "It is defined as a pigmentation which arises as a result of introduction of metal/drugs into the body via mucous membrane, intestinal tract and skin." """
            },
            {
                "title": "2. Classification and Accidental Pigmentation",
                "content": """### Classification *(TOM p496)*
| Type | Cause |
| :--- | :--- |
| **Accidental** | Accidental implantation of material in the gingival tissue |
| **Iatrogenic** | Dental procedure |
| **Heavy metal** | Ingestion of metal |

### Accidental Pigmentation *(TOM p496)*
* **Childhood accident:** particles of road surface embedded in gingiva.
* **Charcoal tooth powder:** black permanent discoloration.
* **Graphite tattoo:** pencil points broken off in the tissue; tends to occur on the **palate**; macular, focal, gray or black; does not blanch. It usually happens in the classroom, and many patients may not recall it. History confirms the diagnosis."""
            },
            {
                "title": "3. Amalgam Tattoo: Etiology and Clinical Features",
                "content": """### Nature *(TOM p496)*
Also called **localized argyrosis**. Relatively common, estimated incidence **8 percent**. Restorative debris (silver, mercury, tin, zinc and copper) in the subepithelial connective tissue.

### How Amalgam Gets In *(TOM p496)*
1. **Restorative work:** condensed into abraded gingiva.
2. **Removal of old fillings:** enters mucosa lacerated by rotary instruments, or during crown and bridge preparation.
3. **Extraction:** broken pieces fall into the socket or beneath the periosteum.
4. **Retrograde filling:** particles enter the surgical cut; the filling may also corrode.

### Clinical Features *(TOM p496)*
* **Site:** gingiva and alveolar mucosa; mandible more than maxilla.
* **Age and sex:** any age, rarely below 12 years; females to males **1.8 to 1**.
* **Appearance:** flat macule, sometimes slightly raised; margins well defined or diffuse.
* **Color:** **blue black**; may gradually increase in size.
* **Radiograph:** demonstrates the presence of the metal."""
            },
            {
                "title": "4. Differential Diagnosis & Management",
                "content": """### Differential Diagnosis *(TOM p496)*
| Lesion | Point of difference |
| :--- | :--- |
| **Superficial hemangioma** | Blanches on pressure |
| **Nevus and melanoma** | Rare in the oral cavity; brown rather than blue black |

### Management *(TOM p496-497)*
* Remains indefinitely; some enlarge slowly, presumably as amalgam-laden **histiocytes** try to move the material.
* **No treatment is necessary**, but excisional biopsy is often performed to rule out melanoma.
* Lesions visible on radiographs are usually **not biopsied**.
* Lesions on the visible **vermilion border** are usually removed for esthetic reasons.
* No malignant potential."""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **Pencil in the palate, amalgam on the gingiva** *(TOM p496)*.
* **Diascopy negative, radiograph positive** is amalgam *(TOM p496)*.

**Must-draw:** Restored molar with a blue black macule on the adjacent gingiva, metal granules in the connective tissue and radiopaque flecks. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            _cmp("Graphite versus Amalgam Tattoo (TOM p496)", "Feature|Graphite|Amalgam",
                 "Cause|Broken pencil point|Dental procedure",
                 "Site|Palate|Gingiva and alveolar mucosa",
                 "Color|Gray or black|Blue black",
                 "Confirmation|History|Adjacent restoration; metal on the radiograph"),
        ],
        "must_draw": "Mandibular molar with amalgam and a blue black macule on the nearby gingiva; inset of metal granules in the subepithelial connective tissue and a film showing radiopaque particles.",
        "viva_questions": _vq(
            "Define exogenous pigmentation.|Pigmentation arising from introduction of metal or drugs via mucous membrane, intestinal tract and skin [TOM p496]",
            "Name its three types.|Accidental, iatrogenic and heavy metal [TOM p496]",
            "Usual site of a graphite tattoo?|Palate [TOM p496]",
            "What does charcoal tooth powder cause?|Black permanent discoloration of the gingiva [TOM p496]",
            "Other name of amalgam tattoo?|Localized argyrosis [TOM p496]",
            "Estimated incidence?|8 percent [TOM p496]",
            "Which metals are deposited?|Silver, mercury, tin, zinc and copper [TOM p496]",
            "Sex ratio?|Females to males 1.8 to 1 [TOM p496]",
            "Why is it rare below 12 years?|Amalgam restorations are not used before that age, according to the book [TOM p496]",
            "Color of the lesion?|Blue black [TOM p496]",
            "How is hemangioma separated?|It blanches on pressure [TOM p496]",
            "Why may the tattoo enlarge?|Amalgam-laden histiocytes try to move the material out [TOM p496]",
            "Has it malignant potential?|No [TOM p497]",
            "When is biopsy not needed?|When metal is visible on the radiograph [TOM p497]"
        )
    },
    {
        "id": "om_m17_bismuth_lead",
        "title": "Bismuthism and Plumbism",
        "badge": "Short Essay Model",
        "category": _CAT,
        "reading_time": "9 min read",
        "key_points": [
            "Bismuth sulfide forms from hydrogen sulfide made by bacteria on food debris (TOM p497).",
            "Blue black bismuth line on the gingival papillae; the paper test confirms it is in the tissue (TOM p497).",
            "Burtonian line: gray black lead line along the gingival margin, more diffuse than the bismuth line (TOM p498).",
            "Lead blocks enzymes of hemoglobin synthesis; anemia gives an ashen face (TOM p497-498).",
            "Chelation: EDTA earlier; DMSA and DMPS now (TOM p498)."
        ],
        "clinical_pearl": "Both lines appear in mouths with poor oral hygiene, so establishing hygiene is part of the treatment (TOM p497-498).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definition",
                "content": """### Likely Questions (Bismuthism is a Textbook Short Question, p503; Others Predicted)
* **Long Essay (15 Marks):** Discuss heavy metal pigmentation of the oral cavity. Describe bismuthism and plumbism.
* **Short Notes (5 Marks each):** (a) Bismuthism; (b) Plumbism; (c) Burtonian line; (d) Chelating agents.
* **Brief Answers (2 Marks each):** (1) Bismuth line; (2) Paper test; (3) Lead line in bone; (4) Sources of lead; (5) DMSA and DMPS.

### Formal Verbatim Definition *(TOM p497)*
> **Bismuthism:** "It is systemic metallic intoxication due to bismuth compound." """
            },
            {
                "title": "2. Bismuthism",
                "content": """### Etiopathogenesis *(TOM p497)*
* **Medicinal:** now rare; formerly for venereal disease. Many proprietary drugs contain bismuth salts; bismuth pastes may pigment.
* **Occupational:** bismuth factory workers.
* **Mechanism:** hydrogen sulfide from bacterial degradation of retained food acts on the bismuth compound.

### Clinical Features *(TOM p497)*
* Vague gastrointestinal disturbances, nausea, bloody diarrhea, **bismuth grippe** and jaundice.
* **Bismuth line of bone:** white bands of increased density at the ends of the diaphyses, next to the epiphyseal lines.

### Oral Manifestations *(TOM p497)*
* Metallic taste, increased salivation, burning sensation.
* **Ulcerative gingivostomatitis** is very common.
* Large, extremely painful, shallow ulcers of the cheek mucosa in the molar region; regional lymphadenopathy may be present.
* Tongue enlarged and sore.
* **Bismuth line:** blue black, well demarcated, on the gingival papillae, in areas of poor hygiene.
* **Paper test:** insert a small piece of white paper in the gingival sulcus. If the pigmentation persists, it is in the gingival tissue.

### Management *(TOM p497)*
Stop bismuth; establish and maintain oral hygiene; topical **lignocaine hydrochloride gel** for painful ulcers."""
            },
            {
                "title": "3. Plumbism: Sources and Mechanism",
                "content": """### Sources *(TOM p497)*
* **Lead based paint:** children ingest chips; dust from renovation and sanding.
* **Illicit alcohol:** moonshine distilled in car radiators causes acute poisoning.
* **Gasoline:** tetraethyl lead, an antiknock compound.
* **Occupational:** automobile exhaust and dust.

### Mechanism *(TOM p497)*
1. Absorbed from the alimentary tract, lungs and gut, modulated by vitamin D and calcium status.
2. Taken up by erythrocytes and bound to reactive **sulfhydryl groups** of proteins.
3. Transferred to all soft tissues, where high concentrations inhibit metabolic pathways.
4. In red cells it inhibits enzymes of **hemoglobin synthesis**."""
            },
            {
                "title": "4. Plumbism: Features and Management",
                "content": """### Clinical Features *(TOM p497)*
* **Nervous system:** demyelination and axon degeneration in acute poisoning; lead encephalopathy, cerebral palsy, mental retardation, seizures, **wrist or foot drop**, fatigue.
* **Gastrointestinal:** nausea, constipation, vomiting and **colic**.
* **Bone:** altered rate of resorption and apposition.

### Oral Manifestations *(TOM p498)*
* Metallic taste, excessive salivation, dysphagia.
* **Burtonian line:** gray black, along the gingival margin, with very high exposure and very poor hygiene; **more diffuse than the bismuth line**.
* Pallor of lip, poor muscle tone, **ashen face** from anemia; tremor of the tongue on thrusting.
* **Bilateral parotid hypertrophy.**

### Radiological Features *(TOM p498)*
**Lead line** in long bones and skull, from deranged calcium metabolism: lead acts on osteoclastic activity and calcium resorption.

### Management *(TOM p498)*
**Chelating agents:** EDTA (calcium disodium ethylene diaminetetraacetate); nowadays **DMSA** (2,3-dimercaptosuccinic acid) and **DMPS** (2,3-dimercaptopropane-1-sulfonate).

**Must-draw:** Bismuth line on the papillae beside the lead line along the margin, with the paper test. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            _cmp("Bismuth Line versus Lead Line (TOM p497-498)", "Feature|Bismuth line|Burtonian lead line",
                 "Color|Blue black|Gray black",
                 "Site|Gingival papillae|Gingival margin",
                 "Outline|Well demarcated|More diffuse",
                 "Needs|Poor oral hygiene|High exposure and very poor hygiene",
                 "Bone sign|White bands at diaphyseal ends|Lead line in long bones and skull",
                 "Treatment|Stop bismuth, hygiene, lignocaine gel|Chelation: EDTA, DMSA, DMPS"),
        ],
        "must_draw": "Two gingival strips: a sharp blue black line on the papillae (bismuth) and a diffuse gray black line along the margin (lead), with a white paper slip in the sulcus showing the paper test.",
        "viva_questions": _vq(
            "Define bismuthism.|Systemic metallic intoxication due to bismuth compound [TOM p497]",
            "How is the bismuth pigment formed?|Hydrogen sulfide from bacteria acts on bismuth to give bismuth sulfide [TOM p497]",
            "Where is the bismuth line?|On the gingival papillae [TOM p497]",
            "What is the paper test?|White paper placed in the sulcus shows whether the pigment is within the gingival tissue [TOM p497]",
            "Which stomatitis is common in bismuthism?|Ulcerative gingivostomatitis [TOM p497]",
            "What was bismuth used for?|Venereal disease [TOM p497]",
            "What is the bismuth line of bone?|White dense bands at the diaphyseal ends next to the epiphyseal lines [TOM p497]",
            "Name sources of lead.|Paint, illicit alcohol, gasoline and occupational dust [TOM p497]",
            "To which group does lead bind?|Reactive sulfhydryl groups of proteins [TOM p497]",
            "What is the Burtonian line?|Gray black line along the gingival margin in lead poisoning [TOM p498]",
            "Which line is more diffuse?|The lead line [TOM p498]",
            "Which salivary gland enlarges in plumbism?|The parotid, bilaterally [TOM p498]",
            "Name a nerve sign of lead poisoning.|Wrist or foot drop [TOM p497]",
            "Name the current chelating agents.|DMSA and DMPS [TOM p498]"
        )
    },
    {
        "id": "om_m17_mercurialism",
        "title": "Mercurialism: Pink Disease or Acrodynia",
        "badge": "Short Essay Model",
        "category": _CAT,
        "reading_time": "7 min read",
        "key_points": [
            "Synonyms: pink disease, Swift's disease, dermatopolyneuritis, acrodynia (TOM p498).",
            "Infants before 2 years; occasionally up to five or six years (TOM p498).",
            "Raw beef skin: clammy red or pink hands, feet, nose, ears and cheeks (TOM p498).",
            "Profuse ropy saliva, painful gingiva, premature loss of sound teeth, bruxism (TOM p498).",
            "Atropine or belladonna for saliva; BAL earlier, DMSA and DMPS now (TOM p499)."
        ],
        "clinical_pearl": "Sound teeth found on the bed in the morning, in a pink, sweating, irritable infant, is acrodynia (TOM p498).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definition",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Describe the etiology, clinical features, oral manifestations, radiographic features and management of mercurialism.
* **Short Notes (5 Marks each):** (a) Acrodynia; (b) Oral manifestations of mercury poisoning; (c) Raw beef appearance; (d) Causes of premature loss of teeth in infants.
* **Brief Answers (2 Marks each):** (1) Synonyms; (2) Sources of mercury; (3) Age; (4) Chelating agents; (5) Atropine in mercurialism.

### Formal Verbatim Description *(TOM p498)*
> "It is an uncommon disease caused due to a mercurial toxicity reaction, either actual mercury poisoning or, more likely, an idiosyncrasy to the metal."

Also called **pink disease, Swift's disease, dermatopolyneuritis and acrodynia**."""
            },
            {
                "title": "2. Etiology",
                "content": """### Sources of Mercury *(TOM p498)*
* **Medicinal:** teething powder, cathartic agents, anthelmintic preparations.
* **Dental amalgam:** improper use of the alloy; the book adds that there is no documented literature of mercury toxicity from dental amalgam.
* **Paint:** mercurial salts such as phenylmercuric propionate.
* **Mercurial diuretics:** prolonged administration.
* **Night cream:** inorganic salts give a distinctive discoloration.
* **Occupational:** industrial fumes; bone changes in the jaws if inhaled in quantity."""
            },
            {
                "title": "3. General Clinical Features",
                "content": """### Features *(TOM p498)*
| System | Findings |
| :--- | :--- |
| **Age** | Young infants before 2 years; occasionally up to five or six years |
| **Gastrointestinal** | Intestinal colic, diarrhea, pharyngitis, dysphagia, nausea, abdominal pain |
| **Nervous** | Headache, insomnia, tremors of fingers and tongue, mental depression; permanent changes after long exposure to vapor |
| **Renal** | Severe intoxication; can be the cause of death |
| **Color** | Hands, feet, nose and cheeks pink |
| **Raw beef appearance** | Skin of hands, feet, nose, ears and cheek red or pink, cold and clammy |
| **Skin** | Peels frequently; very pruritic maculopapular rash |
| **Hair and nails** | Nails shed; alopecia; children tear out hair in patches |
| **Others** | Severe sweating, extreme irritability, photophobia with lacrimation, muscular weakness, tachycardia, hypertension |"""
            },
            {
                "title": "4. Oral and Radiographic Features",
                "content": """### Oral Manifestations *(TOM p498)*
* **Saliva:** marked flow of ropy viscid saliva, dribbling; itching sensation, metallic taste; painful mastication.
* **Gingiva:** extremely sensitive or painful, may ulcerate; blue gray to black.
* **Ulcerative stomatitis** spreading to palate, throat and pharynx.
* **Salivary glands and lymph nodes** may be swollen.
* **Tongue:** enlarged, painful, ulcerated, tremors.
* **Lips:** dry, cracked and swollen.
* **Teeth:** sound teeth exfoliate from marked **periostitis** with loosening; children may extract their own teeth with their fingers.
* **Bone:** necrosis and sequestrum may follow the loss of teeth.
* **Bruxism** is common.

### Radiographic Features *(TOM p498-499)*
* Similar to **osteomyelitis**, but may be localized at first and gradually extend until a large portion of bone is involved.
* Irregular bone destruction with **loss of the cortex of the follicle** of the affected tooth."""
            },
            {
                "title": "5. Management & Must-Draw",
                "content": """### Management *(TOM p499)*
* **Supportive:** bed rest; dietary regimen adjusted for renal damage.
* **Saliva:** atropine or belladonna.
* **Chelation:** BAL, British anti-lewisite (2,3-dimercaptopropanol); because of its side effects, **DMSA** and **DMPS** are used now.

**Must-draw:** Infant outline with pink hands, feet, nose and cheeks, dribbling and lost teeth. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            _cmp("Mercurialism versus Plumbism (TOM p497-499)", "Feature|Mercurialism|Plumbism",
                 "Typical patient|Infant under 2 years|Child eating paint; worker",
                 "Skin|Pink, raw beef|Pale, ashen",
                 "Saliva|Profuse, ropy|Excessive",
                 "Gingiva|Painful, blue gray to black|Gray black Burtonian line",
                 "Teeth|Premature exfoliation|Not described",
                 "Salivary gland|May be swollen|Bilateral parotid hypertrophy"),
        ],
        "must_draw": "Infant outline with pink hands, feet, nose and cheeks; arrows to alopecia, photophobia, dribbling saliva, exfoliated teeth and shed nails.",
        "viva_questions": _vq(
            "Give synonyms of mercurialism.|Pink disease, Swift's disease, dermatopolyneuritis and acrodynia [TOM p498]",
            "At what age does it occur?|Mostly before 2 years [TOM p498]",
            "Name medicinal sources of mercury.|Teething powder, cathartics and anthelmintics [TOM p498]",
            "What is the raw beef appearance?|Cold, clammy, red or pink skin of hands, feet, nose, ears and cheek [TOM p498]",
            "How is the saliva?|Profuse, ropy and viscid, with dribbling [TOM p498]",
            "Why do sound teeth exfoliate?|Marked periostitis loosens them [TOM p498]",
            "Which habit is common?|Bruxism [TOM p498]",
            "What happens to nails and hair?|Nails are shed and there is alopecia [TOM p498]",
            "Which eye symptom occurs?|Photophobia with lacrimation [TOM p498]",
            "What does the jaw radiograph resemble?|Osteomyelitis, with loss of the follicle cortex [TOM p498-499]",
            "What reduces salivary flow?|Atropine or belladonna [TOM p499]",
            "Expand BAL.|British anti-lewisite, 2,3-dimercaptopropanol [TOM p499]",
            "Why is BAL less used now?|Its side effects; DMSA and DMPS are preferred [TOM p499]"
        )
    },
    {
        "id": "om_m17_silver_arsenic_gold",
        "title": "Argyria, Arsenism, Gold, Copper, Chromium and Zinc Pigmentation",
        "badge": "Short Essay Model",
        "category": _CAT,
        "reading_time": "9 min read",
        "key_points": [
            "Argyria: slate gray skin, pigmented nail-beds, slate blue silver line on the gingival margin (TOM p499).",
            "Arsenism: arsenical keratosis is premalignant; oral tissues deep red (TOM p499).",
            "Gold: chrysiasis is slate blue skin; stomatitis is the commonest complaint on gold therapy (TOM p499-500).",
            "Copper: bluish green Clapton line on gingiva and teeth (TOM p500).",
            "Chromium: deep orange teeth. Zinc: bluish gray gingival line (TOM p500)."
        ],
        "clinical_pearl": "Learn the metals by color: silver slate blue, copper bluish green, chromium deep orange, zinc bluish gray, lead gray black, bismuth blue black (TOM p497-500).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions (Argyria is a Textbook Short Question, p503; Others Predicted)
* **Long Essay (15 Marks):** Describe the oral manifestations of heavy metal poisoning and their management.
* **Short Notes (5 Marks each):** (a) Argyria; (b) Arsenism; (c) Auric stomatitis; (d) Gingival lines in metal poisoning.
* **Brief Answers (2 Marks each):** (1) Chrysiasis; (2) Clapton line; (3) Arsenical keratosis; (4) Silver line; (5) Chromium and the nasal septum.

### Formal Verbatim Description *(TOM p499)*
> **Argyria:** "It is also called as 'argyrosis' which occurs due to chronic exposure to silver compound."

> **Chrysiasis:** "Slate blue discoloration of skin occurs in gold poisoning. This is called as chrysiasis." """
            },
            {
                "title": "2. Argyria or Silver Poisoning",
                "content": """### Etiology *(TOM p499)*
* **Medicinal:** nasal drops or sprays; silver-arsphenamine injections for syphilis; some treatments of aphthous ulcer.
* **Photographic films** chewed over an extended period.
* **Occupational** exposure.
* **Mechanism:** silver is disseminated and accumulates as **subepithelial deposits** in the skin.

### Clinical Features *(TOM p499)*
* Exposed body surfaces and nail-beds; nails deeply pigmented.
* Skin **slate gray, violet or cyanotic**; metallic luster in marked cases.

### Oral Manifestations and Management *(TOM p499)*
* Diffuse pigmentation throughout gingival and mucosal tissue.
* **Slate blue silver line** along the gingival margins; diffuse bluish black mucosa.
* **Eliminate the source of contact.**"""
            },
            {
                "title": "3. Arsenism",
                "content": """### Etiology and Clinical Features *(TOM p499)*
* Industrial exposure; medicinal use for asthma and dermatoses such as psoriasis.
* Chronic gastritis and colitis; keratosis of palms and soles.
* Diffuse macular hyperpigmentation from increased **melanin** production.
* **Arsenical keratosis** is a premalignant skin lesion.
* Complications: palmar and plantar hyperkeratosis, basal cell carcinoma, cutaneous squamous cell carcinoma.

### Oral Manifestations *(TOM p499)*
* Extremely painful tissues, excessive salivation, severe gingivitis; tissues **deep red**.
* **Necrotizing ulcerative stomatitis** from local contact with arsenic trioxide.
* **Dorsal hyperkeratosis of the tongue** in patients formerly given arsenic for syphilis.

### Management *(TOM p499)*
* Surface anesthetic ointment or rinse: lidocaine or dyclonine solution.
* **Chelation:** BAL initially; DMSA and DMPS now because BAL has more side effects."""
            },
            {
                "title": "4. Auric Stomatitis or Gold Poisoning",
                "content": """### Etiology and Clinical Features *(TOM p499)*
* Gold is used for rheumatoid arthritis, lupus erythematosus and leprosy.
* **Dermatitis** is the most common complaint, preceded by pruritus.
* Purpura, alopecia, loss of nails and malignant neutropenia.
* **Chrysiasis:** slate blue skin.

### Oral Manifestations and Management *(TOM p500)*
* **Site:** buccal mucosa, lateral border of tongue, palate and pharynx.
* Metallic taste precedes the stomatitis; **stomatitis** is the most common oral complaint; vesiculation and ulceration.
* Stop gold therapy; **alkaline mouthwash**."""
            },
            {
                "title": "5. Copper, Chromium, Zinc & Must-Draw",
                "content": """### Three Metals *(TOM p500)*
| Metal | Source | Oral and other features |
| :--- | :--- | :--- |
| **Copper** | Chronic intake of copper salts | Anemia; **Clapton line**, bluish green on gingiva and teeth; tooth discoloration permanent because enamel is etched |
| **Chromium** | Chromic acid spray, chrome platers | Burning, soreness and dryness of mouth, swollen tongue; ulceration and **perforation of the nasal septum**; etched teeth, persistent **deep orange** |
| **Zinc** | Molten brass and electric arc workers | Chills, fever, sweating, rapid pulse; nausea, vomiting, dryness, metallic taste; congested, suppurating gingiva, painful submaxillary nodes, salivary gland involvement; **bluish gray line** |

**Must-draw:** Gingival color chart of the metals. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            _cmp("Gingival Lines and Colors in Metal Poisoning (TOM p497-500)", "Metal|Name|Color|Key companion sign",
                 "Bismuth|Bismuth line|Blue black|Ulcerative gingivostomatitis",
                 "Lead|Burtonian line|Gray black|Parotid hypertrophy, wrist drop",
                 "Silver|Silver line|Slate blue|Pigmented nail-beds",
                 "Copper|Clapton line|Bluish green|Etched enamel, anemia",
                 "Zinc|Zinc line|Bluish gray|Chills and fever",
                 "Chromium|No line; teeth stained|Deep orange|Perforated nasal septum"),
            _cmp("Argyria versus Chrysiasis (TOM p499)", "Feature|Argyria|Chrysiasis",
                 "Metal|Silver|Gold",
                 "Skin|Slate gray, violet or cyanotic|Slate blue",
                 "Mouth|Silver line, bluish black mucosa|Stomatitis, vesicles, ulcers"),
        ],
        "must_draw": "Chart of gingival segments, one for each metal, colored blue black (bismuth), gray black (lead), slate blue (silver), bluish green (copper), bluish gray (zinc) and a tooth in deep orange (chromium).",
        "viva_questions": _vq(
            "What is argyria?|Pigmentation from chronic exposure to silver compounds [TOM p499]",
            "Color of the silver line?|Slate blue [TOM p499]",
            "Which drug given for syphilis contained silver?|Silver-arsphenamine [TOM p499]",
            "Which nails sign occurs in argyria?|Deeply pigmented nail-beds [TOM p499]",
            "Which arsenic lesion is premalignant?|Arsenical keratosis [TOM p499]",
            "Which cancers follow arsenism?|Basal cell and cutaneous squamous cell carcinoma [TOM p499]",
            "Tongue change after arsenic for syphilis?|Dorsal hyperkeratosis [TOM p499]",
            "What is chrysiasis?|Slate blue discoloration of skin in gold poisoning [TOM p499]",
            "For what is gold therapy used?|Rheumatoid arthritis, lupus erythematosus and leprosy [TOM p499]",
            "Commonest complaint in gold poisoning?|Dermatitis on the skin and stomatitis in the mouth [TOM p499-500]",
            "What is the Clapton line?|Bluish green line of copper on gingiva and teeth [TOM p500]",
            "Why is copper discoloration of teeth permanent?|Enamel is etched [TOM p500]",
            "What does chromic acid do to the nose?|Ulcerates and perforates the septum [TOM p500]",
            "Color of the zinc line?|Bluish gray [TOM p500]",
            "Color of teeth in chrome platers?|Deep orange [TOM p500]"
        )
    },
    {
        "id": "om_m17_hypopigmentation_evaluation",
        "title": "Hypopigmentation and Clinical Evaluation of a Pigmented Lesion",
        "badge": "Short Essay Model",
        "category": _CAT,
        "reading_time": "7 min read",
        "key_points": [
            "Albinism is defined by its eye problems; the main test is an eye examination (TOM p500).",
            "Skin or hair color is not diagnostic of albinism (TOM p500).",
            "Vitiligo: localized, symmetric, complete pigment loss, chalk white, around mouth, lip, nose, nipples and anus (TOM p501).",
            "Vitiligo: topical glucocorticoids and PUVA therapy (TOM p501).",
            "Biopsy focal oral pigmented lesions that cannot be explained by local factors (TOM p500)."
        ],
        "clinical_pearl": "Regular border, small, symmetric, uniform color: probably benign. Irregular border, color variation, ulceration: suspect malignancy (TOM p500).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions (Albinism is a Textbook Short Question, p503; Others Predicted)
* **Long Essay (15 Marks):** How would you evaluate a patient who presents with a pigmented lesion of the oral mucosa?
* **Short Notes (5 Marks each):** (a) Albinism; (b) Vitiligo; (c) Benign versus malignant pigmented lesion; (d) Investigations in oral pigmentation.
* **Brief Answers (2 Marks each):** (1) Test for albinism; (2) Cause of low vision in albinism; (3) Sites of vitiligo; (4) PUVA; (5) When to biopsy.

### Formal Verbatim Descriptions *(TOM p500-501)*
> **Albinism:** "The word 'albinism' refers to a group of inherited conditions. People with albinism have little or no pigment in their eyes, skin, or hair."

> **Vitiligo:** "It is localized type of hypopigmentation. It is progressive symmetric areas of complete pigment loss." """
            },
            {
                "title": "2. Albinism",
                "content": """### Nature *(TOM p500)*
* Altered inherited genes do not make the usual amount of melanin.
* All races; most affected children have parents with normal hair and eye color. Some people do not recognize that they have it.

### Clinical Features *(TOM p500)*
* **Vision:** low vision from abnormal development of the **retina** and abnormal nerve connections between the eye and the brain. The eye problems **define the diagnosis**; the main test is an **eye examination**.
* **Skin:** mostly fair; cream-colored hair and skin in less pigmented types. Skin or hair color is not diagnostic.
* **Facial skin** may show depigmented areas.
* **Skin cancer:** life-threatening cancers may develop without protection.
* **Social:** risk of isolation, because race or paternity may be questioned.

### Management *(TOM p500)*
* **Skin protection:** sunscreen lotions, hats, opaque sun-protective clothing.
* **Avoid social stigma:** families and schools should include the child in group activities."""
            },
            {
                "title": "3. Vitiligo",
                "content": """### Features *(TOM p501)*
* Localized, progressive, symmetric, complete pigment loss.
* Around the **mouth, lip, nose, nipples and anus**.
* **Chalk white.**
* **Management:** topical glucocorticoids, PUVA therapy."""
            },
            {
                "title": "4. Evaluation of a Pigmented Lesion",
                "content": """### Steps *(TOM p500)*
1. **History:** full medical and dental; onset and duration; associated skin hyperpigmentation; systemic signs and symptoms (malaise, fatigue, weight loss); prescription and nonprescription drugs; smoking.
2. **Extraoral examination:** pigmented lesions of the face, perioral skin and lips.
3. **Intraoral examination:** number, distribution, size, shape and color.
4. **Tests:** diascopy, radiography and laboratory investigations such as blood tests.
5. **Biopsy:** for focal lesions that cannot be explained by local factors, because an early melanoma cannot always be told from a benign lesion clinically.

### Benign or Malignant *(TOM p500)*
| Feature | Benign | Suggests malignancy |
| :--- | :--- | :--- |
| **Border** | Regular | Irregular |
| **Size and symmetry** | Small, symmetric | Not symmetric |
| **Color** | Uniform | Varied |
| **Surface** | Flat or slightly elevated | Ulcerated |"""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **Albinism is an eye diagnosis** *(TOM p500)*.
* **Albinism is inherited and generalized; vitiligo is progressive and localized** *(TOM p500-501)*.
* **Most oral pigmentation is physiologic**, but it can be a precursor of severe disease *(TOM p500)*.

**Must-draw:** Decision chart for a pigmented lesion: history, diascopy, radiograph, blood tests, biopsy. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            _cmp("Albinism versus Vitiligo (TOM p500-501)", "Feature|Albinism|Vitiligo",
                 "Nature|Inherited lack of melanin|Progressive loss of existing pigment",
                 "Extent|Eyes, skin and hair|Localized symmetric patches",
                 "Eyes|Low vision, defines the disease|Not described",
                 "Treatment|Sun protection|Topical glucocorticoids, PUVA"),
        ],
        "must_draw": "Decision chart: history and examination, then does it blanch (vascular), is there metal on the film (amalgam), is it diffuse with systemic signs (blood tests), otherwise unexplained focal lesion (biopsy).",
        "viva_questions": _vq(
            "What is albinism?|A group of inherited conditions with little or no pigment in eyes, skin or hair [TOM p500]",
            "What defines its diagnosis?|The eye problems [TOM p500]",
            "Main test for albinism?|An eye examination [TOM p500]",
            "Why is vision low?|Abnormal retinal development and eye to brain nerve connections [TOM p500]",
            "Main risk to the skin?|Skin cancer without sun protection [TOM p500]",
            "Define vitiligo.|Progressive symmetric areas of complete pigment loss [TOM p501]",
            "Color of vitiligo?|Chalk white [TOM p501]",
            "Treatment of vitiligo?|Topical glucocorticoids and PUVA therapy [TOM p501]",
            "Common sites of vitiligo?|Around the mouth, lip, nose, nipples and anus [TOM p501]",
            "Which features suggest malignancy?|Irregular borders, color variation and surface ulceration [TOM p500]",
            "Which three tests help in a pigmented lesion?|Diascopy, radiography and blood tests [TOM p500]",
            "When is biopsy recommended?|For focal lesions not explained by local factors [TOM p500]",
            "Which habits are asked in the history?|Smoking and drug use [TOM p500]"
        )
    },
]
