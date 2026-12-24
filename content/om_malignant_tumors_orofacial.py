# -*- coding: utf-8 -*-
"""
Oral Medicine and Radiology Pro - Part A: Oral Medicine
TOM Reference Chapter 13: Malignant Tumors of Orofacial Region (PDF pages 334-379)
merged with DMR Reference Chapter 27: Malignant Diseases of the Jaws (PDF pages 615-650)

Essay topics:

1. Characteristics, Classification and General Imaging
2. Etiology and Risk Factors for Oral Cancer
3. Oral Squamous Cell Carcinoma: Clinical Features by Site
4. Oral Squamous Cell Carcinoma: Radiology, Differential Diagnosis and Management
5. Diagnostic Aids in Early Detection
6. Malignant Odontogenic and Central Carcinomas
7. Metastatic Carcinoma
8. Basal Cell Carcinoma
9. Malignant Melanoma
10. Verrucous and Spindle Cell Carcinoma
11. Adenoid Squamous, Transitional Cell, Nasopharyngeal and Multicentric Carcinoma
12. Fibrosarcoma, Malignant Fibrous Histiocytoma, Synovial Sarcoma and Liposarcoma
13. Chondrosarcoma and Mesenchymal Chondrosarcoma
14. Osteosarcoma
15. Ewing's Sarcoma
16. Vascular and Neural Malignancies
17. Muscle Tumors and Alveolar Soft Part Sarcoma
18. Hodgkin's Lymphoma
19. Non-Hodgkin's Lymphoma, Primary Lymphoma of Bone and Mycosis Fungoides
20. Burkitt's Lymphoma
21. Leukemia: Classification, Etiology and Acute Leukemia
22. Chronic Leukemia, Radiology and Dental Care in Leukemia
23. Multiple Myeloma, Solitary Myeloma and Plasmacytoma
24. Radiotherapy I: Beams, Teletherapy, Brachytherapy and Isotopes
25. Radiotherapy II: Planning, Dose Strategy and Complications
26. Surgery, Reconstruction and Newer Therapies

Salivary gland malignancies belong to TOM Reference Chapter 23 and anticancer drugs to Chapter 41, as the book itself directs (p370, p376).
"""

CHAPTERS = [
    {
        "id": "om_m13_characteristics_classification",
        "title": "Malignant Tumors of the Orofacial Region: Characteristics, Classification and General Imaging",
        "badge": "15-Mark Essay Model",
        "category": "Oral Medicine: Cysts and Tumors",
        "reading_time": "14 min read",
        "key_points": [
            "Malignant lesions have ill-defined ragged borders, grow rapidly, destroy cortex rather than expand it, and metastasize (TOM p335).",
            "Squamous cell carcinoma is the commonest oral carcinoma; 95 percent of cases are in people older than 40 years (TOM p334).",
            "DMR divides malignancy into primary (central or peripheral) and secondary or metastatic (DMR p615).",
            "No visible radiographic sign does not rule out malignancy (DMR p615).",
            "Floating teeth, finger-like extensions and widened periodontal space or canal are the general signs (DMR p616)."
        ],
        "clinical_pearl": "Pain and rapid swelling with no demonstrable dental cause, or teeth that loosen over a short time, is malignancy until proved otherwise. A clean radiograph does not exclude it (DMR p615).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions
* **Long Essay (from the chapter's own question list, TOM p378):** Classify malignant tumors of jaw. Write in detail about clinical features, radiological features, differential diagnosis and management of peripheral squamous cell carcinoma.
* **Short Notes (5 Marks each, predicted):** (a) Characteristics of a malignant lesion; (b) General radiographic features of jaw malignancy; (c) CT findings in oropharyngeal malignancy; (d) Benign versus malignant lesion on the radiograph.
* **Brief Answers (2 Marks each, predicted):** (1) Define cancer; (2) Meaning of the word cancer; (3) Floating teeth appearance; (4) Hair-on-end appearance.

### Formal Verbatim Definitions
> **Cancer:** "Cancer may be defined as an uncontrolled tissue growth in susceptible patient, which result from imbalance between cell division and programmed cell death." *(TOM p334)*

> **Tumor:** "Tumor is an autonomous new growth of tissue or it is an abnormal mass of tissue, the growth of which exceeds and is uncoordinated with that of normal tissue and persists in the same excessive manner even after the cessation of stimuli which evoked the changes." *(TOM p334)*

> **Malignant tumors:** "Malignant tumors represent uncontrolled growth of tissue which exceeds and is uncoordinated with the normal tissue and persists in the same excessive manner even after the cessation of stimuli which evoked the changes." *(DMR p615)*

> **Malignant tumors (second wording):** "They may be defined as tumors with lack of differentiation which have slow to rapid rate of growth with invasion without encapsulation." *(DMR p615)*

In Latin, cancer means **crab**, because the enlarged veins resembled the legs of a crab *(TOM p334)*. Oral carcinoma is one of the ten major causes of death and a disease of increasing age: **95 percent of cases are in people older than 40 years** *(TOM p334)*."""
            },
            {
                "title": "2. Classification in the Oral Medicine Textbook",
                "content": """### Table 13.1: Classification of Malignant Tumors *(TOM p335)*
| Tissue | Members |
| :--- | :--- |
| **Epithelial** | Squamous cell carcinoma; metastatic carcinoma; basal cell carcinoma; transitional cell carcinoma; malignant melanoma; verrucous carcinoma; spindle cell carcinoma; primary intra-alveolar carcinoma; intraepidermoid carcinoma; adenoid squamous cell carcinoma |
| **Fibrous connective tissue** | Fibrosarcoma; malignant fibrous histiocytoma |
| **Adipose tissue** | Liposarcoma |
| **Cartilage** | Chondrosarcoma |
| **Bone** | Osteosarcoma; osteochondrosarcoma; Ewing's sarcoma |
| **Vascular** | Hemangioendothelioma; angiosarcoma |
| **Neural tissue** | Neurosarcoma; neurofibrosarcoma; neuroblastoma; ganglioneuroma |
| **Muscle** | Leiomyosarcoma; rhabdomyosarcoma; malignant granular cell myoblastoma |
| **Lymphoid tissue** | Hodgkin's lymphoma; non-Hodgkin's lymphoma; primary reticular cell sarcoma; Burkitt's lymphoma; leukemia |
| **Myeloma** | Multiple myeloma; plasmacytoma |
| **Tumor of salivary gland** | Mucoepidermoid carcinoma; adenoid cystic carcinoma; adenocarcinoma; acinic cell carcinoma; malignant changes in pleomorphic adenoma |

The text of the chapter also describes nasopharyngeal carcinoma, multicentric oral carcinoma, synovial sarcoma, mesenchymal chondrosarcoma, alveolar soft part sarcoma, mycosis fungoides and solitary myeloma *(TOM p334)*."""
            },
            {
                "title": "3. Classification in the Radiology Textbook",
                "content": """**Broad division** *(DMR p615)*: **primary tumors** arise de novo and may be central or peripheral; **secondary or metastatic malignancy** originates from distant primary tumors.

### Table 27.2: Classification of Malignant Tumors of the Jaws *(DMR p620)*
| Group | Members |
| :--- | :--- |
| **A. Odontogenic carcinoma** | Malignant ameloblastoma; primary intraosseous carcinoma; malignant variant of other odontogenic epithelial tumors; malignant changes in odontogenic cysts |
| **A. Odontogenic sarcoma** | Ameloblastic fibrosarcoma; ameloblastic fibrodentinosarcoma; odontogenic fibrosarcoma |
| **B. Epithelial** | Squamous cell; metastatic; basal cell; transitional cell; malignant melanoma; verrucous; spindle cell; primary intra-alveolar; intraepidermoid; adenoid squamous cell carcinoma |
| **B. Fibrous connective tissue** | Fibrosarcoma; malignant fibrous histiocytomas; miscellaneous locally aggressive fibrous lesions |
| **B. Adipose, cartilage** | Liposarcoma; chondrosarcoma |
| **B. Bone** | Osteosarcoma; osteochondrosarcoma; Ewing's sarcoma |
| **B. Vascular** | Hemangioendothelioma; hemangiopericytoma; angiosarcoma |
| **B. Neural** | Neurosarcoma; neurofibrosarcoma (malignant schwannoma); neuroblastoma; ganglioneuroma |
| **B. Muscle** | Leiomyosarcoma; rhabdomyosarcoma; malignant granular cell myoblastoma |
| **B. Lymphoid tissue, R-E system** | Hodgkin's lymphoma; non-Hodgkin's lymphoma; primary reticular cell sarcoma; Burkitt's lymphoma; leukemia; lymphosarcoma; giant cell follicle lymphoma; multiple idiopathic hemorrhagic sarcoma of Kaposi |
| **B. Myeloma** | Multiple myeloma; plasmacytoma |
| **B. Salivary gland** | Mucoepidermoid carcinoma; adenocystic carcinoma (cylindroma); adenocarcinoma; acinic cell adenocarcinoma; malignant pleomorphic adenoma; central mucoepidermoid carcinoma of the jaws; adenocarcinoma of miscellaneous form; epidermoid carcinoma; stromal salivary gland tumor |"""
            },
            {
                "title": "4. Characteristics of a Malignant Lesion",
                "content": """### Characteristics *(TOM p335)*
| Character | Detail |
| :--- | :--- |
| **Lesion borders** | Ill-defined, very irregular and ragged |
| **Growth** | Increases in size very rapidly |
| **Metastasis** | Always, by direct spread, by lymphatics or through the bloodstream |
| **Adjacent cortical bone** | Grows by invasion; the cortex is destroyed rather than expanded |
| **Radiodensity** | Radiolucent, or mixed with radiopacity |
| **Dental involvement** | Root intact and tooth in position |

### General Clinical Characteristics *(DMR p615)*
* Any age, either gender; oral cancers are seen more in **men aged 50 years and older**.
* **Primary carcinomas:** tongue, floor of the mouth, tonsillar area, lip, soft palate or gingiva, and may invade the jaws from these sites.
* **Sarcomas:** more common in the mandible and in the posterior region of both jaws.
* **Metastatic tumors:** posterior mandible and maxilla; some grow at the apices of teeth or in the follicles of developing teeth.
* Pain and rapid swelling with **no demonstrable dental cause**; displaced or loosened teeth over a short period.
* Foul smell, ulceration, indurated border, exposure of the underlying bone.
* Sensory or motor neural deficits; lymphadenopathy.
* Weight loss, dysgeusia, dysphagia, dysphonia, hemorrhage and/or lack of normal healing.
* More locally invasive, a greater degree of anaplasia, and able to metastasize to regional nodes or distant sites."""
            },
            {
                "title": "5. General Radiographic Features",
                "content": """> "The absence of visible radiographic signs does not preclude malignancy; it only implies that no visible radiographic signs exist." *(DMR p615)*

### Primary Lesions *(DMR p616)*
| Feature | Appearance |
| :--- | :--- |
| **Periphery** | Ill-defined osteolytic lesion, no cortication, no encapsulation (no soft tissue or radiolucent periphery); infiltrative border with uneven extensions |
| **Finger-like extensions** | In many directions, followed by osseous destruction and radiolucency |
| **Soft tissue mass** | Destruction with an adjacent soft tissue mass is highly suggestive; smooth or ulcerated edge against a radiolucent background |
| **Shape** | Irregular |
| **Internal structure** | Most produce no bone and are radiolucent; residual islands give patchy destruction |
| **Osteogenic sarcoma** | Produces abnormal bone: sclerotic, radiopaque |
| **Peripheral lesions** | Cupped out with ragged borders on the alveolar crest |
| **Teeth** | Floating in space in rapidly growing lesions; occasional root resorption, more so in sarcomas |
| **Cortical boundaries** | Sinus floor, inferior border of the mandible, follicular cortices and canal cortex are destroyed |
| **Path of least resistance** | Maxillary sinus; periodontal ligament space (irregular widening, lamina dura lost); inferior alveolar canal (widened) |
| **Periosteum** | No new bone when the outer cortex is destroyed, except osteosarcoma: thin straight spicules, **hair-on-end or sun burst** |
| **Added inflammation** | Onion skin periosteal reaction may be seen |

### Metastatic Carcinoma *(DMR p616)*
* Not uniformly or concentrically destructive; may look **multicentric**.
* May be well defined and mimic a benign lesion, or show **unilateral widening of the periodontal space** without periodontal disease or local factors.
* From the **prostate, thyroid and breast**: radiopaque or mixed dense lesion. Prostate or breast deposits can induce bone formation.
* May also give a hair-on-end or sun burst appearance."""
            },
            {
                "title": "6. General CT Findings in Oropharyngeal Malignancy",
                "content": """CT can be reformatted in various planes, the gray scale can be adjusted for hard and soft tissue, and contrast shows the exact extent of the lesion *(DMR p616)*. The common findings are:

1. Palatal perforation.
2. Asymmetry and/or thickening of the tonsillar pillars.
3. Exophytic masses.
4. Ulcerations.
5. Deep infiltration with thickening of adjacent soft tissues and/or loss of facial planes.
6. Asymmetric or symmetric narrowing of the oropharyngeal airway.
7. Extension into the adjacent parapharyngeal airway.
8. Extension superiorly into the nasopharynx, inferiorly into the base of the tongue and hypopharynx, and anteriorly into the oral cavity.
9. Adenopathy in the draining lymph node chains.

Oral squamous cell carcinoma is the commonest of these neoplasms *(DMR p616)*."""
            },
            {
                "title": "7. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Cortex:** malignant destroys, benign expands *(TOM p335)*.
* **Carcinoma from the mucosa, sarcoma from the posterior mandible, metastasis from below the clavicle** *(DMR p615, p631)*.
* **Dental involvement:** TOM prints "root intact and tooth in position" *(p335)*; DMR prints floating teeth and occasional root resorption *(p616)*. Keep both.

**Must-draw:** Mandible showing the general radiographic signs of malignancy: ragged border, finger-like extensions, floating teeth, widened canal and sun burst spicules. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Benign versus Malignant Jaw Lesion (TOM p289, p335; DMR p616)",
                "headers": ["Feature", "Benign", "Malignant"],
                "rows": [
                    ["Growth", "Slow", "Very rapid"],
                    ["Border", "Well defined, smooth", "Ill-defined, irregular, ragged"],
                    ["Capsule", "Fibrous capsule", "None"],
                    ["Cortex", "Expanded", "Destroyed"],
                    ["Teeth", "Displaced", "Floating, in position"],
                    ["Metastasis", "Never", "Always"]
                ]
            },
            {
                "title": "Primary versus Metastatic Malignancy (DMR p615-616)",
                "headers": ["Feature", "Primary", "Metastatic"],
                "rows": [
                    ["Origin", "De novo, central or peripheral", "Distant primary tumor"],
                    ["Site", "Tongue, floor, lip, gingiva; sarcomas in posterior mandible", "Posterior mandible and maxilla"],
                    ["Pattern", "Single infiltrating lesion", "Multicentric appearance"],
                    ["Bone formation", "Osteosarcoma only", "Prostate and breast deposits"]
                ]
            }
        ],
        "must_draw": "Mandible with the general radiographic signs of malignancy: ragged border, finger-like extensions, floating teeth, widened inferior alveolar canal, sun burst spicules.",
        "viva_questions": [
            "Define cancer. (Answer: An uncontrolled tissue growth in susceptible patient, which result from imbalance between cell division and programmed cell death [TOM p334].)",
            "Why is it called cancer? (Answer: Latin for crab; the enlarged veins resembled the legs of a crab [TOM p334].)",
            "What share of oral carcinoma occurs after 40 years? (Answer: 95 percent [TOM p334].)",
            "How does a malignant lesion affect the cortex? (Answer: It destroys it rather than expanding it [TOM p335].)",
            "By which three routes does it spread? (Answer: Direct spread, lymphatics and bloodstream [TOM p335].)",
            "Name two adipose or cartilage malignancies. (Answer: Liposarcoma and chondrosarcoma [TOM p335].)",
            "Does a normal radiograph exclude malignancy? (Answer: No, it only implies that no visible radiographic signs exist [DMR p615].)",
            "Where are sarcomas commoner? (Answer: Mandible and posterior region of both jaws [DMR p615].)",
            "Why do teeth float? (Answer: Rapid destruction of the supporting alveolar bone [DMR p616].)",
            "Which malignancy stimulates new periosteal bone? (Answer: Osteosarcoma, giving hair-on-end or sun burst spicules [DMR p616].)",
            "Which metastases are radiopaque? (Answer: Prostate, thyroid and breast [DMR p616].)",
            "How does a peripheral lesion affect the alveolar crest? (Answer: Cupped out appearance with ragged borders [DMR p616].)",
            "When is an onion skin reaction seen with a malignancy? (Answer: When a secondary inflammatory lesion coexists [DMR p616].)",
            "Name four CT findings. (Answer: Palatal perforation, tonsillar pillar thickening, exophytic mass and airway narrowing [DMR p616].)"
        ]
    },
    {
        "id": "om_m13_etiology_risk_factors",
        "title": "Etiology and Risk Factors for Oral Cancer",
        "badge": "Short Essay Model",
        "category": "Oral Medicine: Cysts and Tumors",
        "reading_time": "10 min read",
        "key_points": [
            "Tobacco, heavy alcohol and poor diet probably explain over 90 percent of oral cancers (TOM p335).",
            "Smokeless tobacco carries nitrosamine, polycyclic hydrocarbons and polonium (TOM p335).",
            "Alcohol dehydrates the mucosa and raises its permeability to carcinogens (TOM p335).",
            "Actinic radiation is a minor factor, for the lip (TOM p335).",
            "The five S to remove: smoking, spices, spirit, sepsis and syphilis (TOM p342)."
        ],
        "clinical_pearl": "Ask where the quid is kept. The cancer usually sits where the tobacco sits: buccal sulcus, labial vestibule, or the palate in reverse smokers (TOM p339, p347).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted)
* **Long Essay (15 Marks):** Discuss the etiology and risk factors of oral cancer, with emphasis on tobacco and alcohol.
* **Short Notes (5 Marks each):** (a) Smokeless tobacco; (b) Role of alcohol in oral cancer; (c) Intraoral lesions that precede oral cancer; (d) Viruses and oral cancer.
* **Brief Answers (2 Marks each):** (1) Carcinogens in smokeless tobacco; (2) Constituents of pan; (3) Five S; (4) Sideropenic dysphagia and cancer."""
            },
            {
                "title": "2. Tobacco",
                "content": """Tobacco is the **major etiological factor**. Tobacco use, heavy alcohol consumption and poor diet can probably explain **over 90 percent** of cases *(TOM p335)*.

### Smokeless Tobacco
Much of the world's tobacco is consumed without combustion, placed in contact with mucous membrane through which nicotine is absorbed. It contains potent carcinogens: **nitrosamine, polycyclic hydrocarbons and polonium**, and the metabolites of these *(TOM p335)*.

| Form (TOM p335) | Contents |
| :--- | :--- |
| **Pan, paan, betal quid** | Areca nut, betel leaf, slaked lime, catechu, condiments, with or without tobacco |
| **Khaini** | Tobacco and lime |
| **Mishri** | Burned tobacco |
| **Zarda** | Boiled tobacco |
| **Gudakhu** | Tobacco and molasses |
| **Mawa** | Tobacco, lime and areca |
| **Nass** | Tobacco, ash, cotton or sesame oil |
| **Naswar, niswar** | Tobacco, lime, indigo, cardamom, oil and menthol |
| **Shammah** | Tobacco, ash and lime |
| **Toombak** | Tobacco and sodium bicarbonate |

### Smoking *(TOM p335)*
* Tobacco smoke contains carbon monoxide, an important factor in the development of oral cancer.
* **Cigar and pipe smoking** increase the risk more than cigarette smoking.
* Pooling of carcinogens in saliva gives rise to cancer in the **floor of mouth and the ventral and lateral tongue**.
* Smoking is more strongly associated with soft palate cancer than with anterior sites."""
            },
            {
                "title": "3. Alcohol, Radiation, Heredity and Pollution",
                "content": """| Factor | Detail |
| :--- | :--- |
| **Alcohol, forms** | All forms: hard liquor, wine and beer *(TOM p335)* |
| **Alcohol, mechanism** | Dehydrates the mucosa, which raises mucosal permeability and the effect of carcinogens; beverage congeners include nitrosamines and impurities that can act as carcinogens *(TOM p335)* |
| **Alcohol, associated habit** | Most heavy consumers also use tobacco, so the ill effects are hard to separate *(TOM p335)* |
| **Actinic radiation** | Minor factor, for lip cancer; fair skinned people in outdoor work such as farming and fishing *(TOM p335)* |
| **Familial and genetic** | Little evidence of predisposition; lip cancer shows the strongest family clustering, but families tend to share the same outdoor occupation. More prevalent in blacks than whites *(TOM p335)* |
| **Atmospheric pollution** | Sulfur dioxide and smoke correlate with squamous cancer of the larynx and pharynx; the effect on the mouth is likely to be less. Blue collar workers exposed to dust or inhaled organic and inorganic agents are at increased risk of cancer of the mouth *(TOM p336)* |
| **Ionizing radiation** | Carcinoma of buccal mucosa may complicate long-term radiotherapy *(TOM p336)* |"""
            },
            {
                "title": "4. Local, Nutritional, Immune and Infective Factors",
                "content": """| Factor (TOM p336) | Detail |
| :--- | :--- |
| **Orodental** | Poor oral hygiene, faulty restorations, sharp teeth, ill fitting dentures, syphilitic glossitis |
| **Vitamin A deficiency** | Excessive keratinization of skin and mucous membrane predisposes to carcinoma |
| **Immunity** | Age-related fall in immune surveillance; immunosuppression after organ and bone marrow transplantation; HIV/AIDS |
| **Syphilis** | Malignancy is commonly found in the tertiary stage; the arsenic and heavy metal once used in treatment are potential carcinogens |
| **Diet and deficiency** | Nutritional deficiency and liver dysfunction; the link of **sideropenic dysphagia** with oral cancer is well established |
| **Trauma** | With other factors (chronic cheek biting, denture use, irregular teeth) it may act as a co-carcinogen |
| **Virus** | Herpes simplex virus type I, human papillomavirus, human immunodeficiency virus |

DMR lists the same causes: infections (viruses, syphilis), actinic and ionizing radiation, genetic defects, pollution and carcinogenic chemicals (tobacco, alcohol), chronic infections, intraoral lesions, orodental factors, immunity, trauma, and dietary and other deficiency states *(DMR p615)*. It names **HPV** as a virus associated with the etiology of oral cancer *(DMR p631)*."""
            },
            {
                "title": "5. Intraoral Lesions That May Lead to Cancer",
                "content": """| Lesion (TOM p336) | Link with cancer |
| :--- | :--- |
| **Chronic ulceration and fissure** | Particularly of the lip |
| **Lichen planus** | Carcinoma supervening in some cases |
| **Candidiasis** | Possible precursor; often with acanthosis and parakeratosis |
| **Leukoplakia** | Common premalignant lesion; nodular type shows higher rates of epithelial dysplasia |
| **Median rhomboid glossitis** | Followed by cancer in some cases |
| **Plummer Vinson's syndrome** | Atrophy of the mucosa of the upper alimentary tract predisposes |
| **Submucous fibrosis** | Precancerous condition |
| **Oral melanosis** | Appears to be associated with oral cancers in India |
| **Discoid lupus erythematosus** | Carcinoma of lip developing in the lesion |
| **Epidermolysis bullosa** | Occasionally followed by carcinoma |"""
            },
            {
                "title": "6. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Five S:** smoking, spices, spirit, sepsis, syphilis *(TOM p342)*.
* **Pipe and cigar are worse than cigarettes** *(TOM p335)*.
* **Reverse smoking** gives cancer of the palate, seen more in females *(TOM p339)*.

**Must-draw:** Wheel of etiological factors of oral cancer around a central mouth (tobacco, alcohol, sunlight, diet, virus, trauma and dental factors, immunity, premalignant lesions). View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Tobacco versus Alcohol in Oral Cancer (TOM p335)",
                "headers": ["Point", "Tobacco", "Alcohol"],
                "rows": [
                    ["Rank", "Major etiological factor", "Contributing factor"],
                    ["Agent", "Nitrosamine, polycyclic hydrocarbons, polonium, carbon monoxide", "Dehydration; congeners with nitrosamines"],
                    ["Action", "Direct contact or salivary pooling", "Raises mucosal permeability"],
                    ["Site", "Where the quid is held; floor and lateral tongue in smokers", "Hard to separate, as most drinkers use tobacco"]
                ]
            }
        ],
        "must_draw": "Wheel of etiological factors of oral cancer around a central mouth.",
        "viva_questions": [
            "What is the major etiological factor? (Answer: Tobacco use [TOM p335].)",
            "What explains over 90 percent of cases? (Answer: Tobacco, heavy alcohol consumption and poor diet [TOM p335].)",
            "Name the carcinogens in smokeless tobacco. (Answer: Nitrosamine, polycyclic hydrocarbons and polonium [TOM p335].)",
            "What does pan contain? (Answer: Areca nut, betel leaf, slaked lime, catechu and condiments, with or without tobacco [TOM p335].)",
            "What is khaini? (Answer: Tobacco and lime [TOM p335].)",
            "What is mishri? (Answer: Burned tobacco [TOM p335].)",
            "Which smoking carries more risk? (Answer: Cigar and pipe smoking [TOM p335].)",
            "Why are the floor of mouth and ventral tongue affected? (Answer: Carcinogens pool in the saliva there [TOM p335].)",
            "How does alcohol act? (Answer: It dehydrates the mucosa and increases its permeability [TOM p335].)",
            "Which oral cancer is linked to sunlight? (Answer: Lip cancer in fair skinned outdoor workers [TOM p335].)",
            "Which vitamin deficiency predisposes? (Answer: Vitamin A [TOM p336].)",
            "Name three viruses linked with oral cancer. (Answer: Herpes simplex type I, HPV and HIV [TOM p336].)",
            "Why might treated syphilis lead to cancer? (Answer: Arsenic and heavy metals used in treatment are potential carcinogens [TOM p336].)",
            "Name the five S. (Answer: Smoking, spices, spirit, sepsis and syphilis [TOM p342].)"
        ]
    },
    {
        "id": "om_m13_oscc_clinical",
        "title": "Oral Squamous Cell Carcinoma: Clinical Features by Site",
        "badge": "15-Mark Essay Model",
        "category": "Oral Medicine: Cysts and Tumors",
        "reading_time": "13 min read",
        "key_points": [
            "Also called epidermoid carcinoma or epithelioma; 90 percent of malignant tumors of the mouth and jaws (TOM p336).",
            "Males 2:1, older than 50 years, average about 60 (TOM p336).",
            "Posterior and lateral borders of the tongue and the lower lip are the commonest sites (TOM p336).",
            "The ulcer is irregular and indurated with raised everted edges (TOM p336).",
            "Field cancerization is the tendency to develop multiple mucosal cancers (TOM p337)."
        ],
        "clinical_pearl": "A carcinoma of the floor of the mouth may present as earache and slurred speech. Because it lies near the midline, look for nodes on the opposite side too (TOM p337-338).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions
* **Long Essay (from the chapter's own question list, TOM p378):** Write in detail about clinical features, radiological features, differential diagnosis and management of peripheral squamous cell carcinoma.
* **Short Notes (5 Marks each, predicted):** (a) Carcinoma of the floor of the mouth; (b) Carcinoma of the buccal mucosa; (c) Carcinoma of the palate and reverse smoking; (d) Exophytic versus endophytic growth.
* **Brief Answers (2 Marks each, predicted):** (1) Field cancerization; (2) Two synonyms of squamous cell carcinoma; (3) Nodes in carcinoma; (4) Significance of fixation.

### Formal Verbatim Definitions
> **Squamous cell carcinoma:** "It is defined as a malignant tumor originating from the surface epithelium, characterized initially by invasion of the epithelial cells into the underlying connective tissue with subsequent spread into deeper soft tissue, adjacent bone, local regional lymph nodes and ultimately to distant sites such as lung, liver and skeleton." *(DMR p622)*

> **Field cancerization:** "Tendency of development of multiple mucosal cancers, is called as field cancerization." *(TOM p337)*

Synonyms: **epidermoid carcinoma, epithelioma**. It represents **90 percent** of all malignant tumors of the mouth and jaws *(TOM p336; DMR p622)*. It arises in gingival tissue, buccal sulcus, floor of mouth and other oral mucosa, and often invades the jaw *(TOM p336)*."""
            },
            {
                "title": "2. General Clinical Features",
                "content": """| Feature | Detail |
| :--- | :--- |
| **Age and sex** | Males **2:1**, older than 50 years, average about **60 years** *(TOM p336)*. Fatal if untreated *(DMR p623)* |
| **Site** | Most: posterior and lateral borders of the tongue, lower lip. Less: floor of mouth, alveolar mucosa, palate, buccal mucosa. Solitary or multifocal *(TOM p336)* |
| **Symptoms** | Mass in mouth and neck; small lesion asymptomatic; large lesion pain, paresthesia, swelling; persistent ulcer; function of the organ impaired *(TOM p336)* |
| **Early look** | White, red or mixed irregular patch that slowly develops central ulceration *(DMR p623)* |
| **Ulcer** | Irregular shape, **indurated, raised everted edges** *(TOM p336)* |
| **Base** | Broad, dome-like or nodular, firm on palpation *(TOM p336)* |
| **Surface** | Granular to pebbly to deeply creviced; may be entirely necrotic, ragged whitish gray *(TOM p336)* |
| **Color** | Completely red, or red sprinkled with white necrotic or keratin areas *(TOM p336)* |
| **Lymph nodes** | Superficial and deep cervical; enlarged, firm to hard, **non-tender** unless secondarily infected; fixed to adjacent tissues later *(TOM p336-337)*. DMR: rubber-hard nodes, tethered or fixed *(p623)* |
| **Fixation of the primary** | To overlying bone suggests involvement of periosteum and possible spread to bone *(TOM p337)* |
| **Other signs** | Paresthesia, anesthesia, dysesthesia, foul smell, trismus, grossly loose teeth with spontaneous exfoliation, hemorrhage, weight loss *(DMR p623)* |
| **Obstruction** | Large lesions may block the airway, the eustachian tube opening (decreased hearing) or the nasopharynx *(DMR p623)* |

### Growth Forms *(TOM p336)*
* **Exophytic:** irregular, fungating, papillary and verruciform; surface ulcerated, base hard.
* **Endophytic:** depressed, irregular ulcerated centre with a surrounding **rolled border**, which results from invasion of tumor in the tissue."""
            },
            {
                "title": "3. Floor of the Mouth and Buccal Mucosa",
                "content": """### Carcinoma of the Floor of the Mouth *(TOM p337-338)*
* **Site:** most frequently the anterior portion of the floor.
* **Appearance:** indurated ulcer of varying size on **one side of the midline**; may be wart-like, spreading superficially rather than in depth.
* **Symptoms:** may or may not be painful; pain may be referred to the ears. Nearness to the tongue restricts its movement and causes a peculiar **thickening or slurring of speech**. Excessive salivation.
* **Teeth:** loosening, exfoliation and root resorption.
* **Extent:** deeper tissues, submaxillary and sublingual glands.
* **Metastasis:** submaxillary nodes; **contralateral metastasis** is often present because of lymphatic cross drainage near the midline.

### Carcinoma of the Buccal Mucosa *(TOM p338-339)*
* **Site:** along or inferior to a line opposite the plane of occlusion, usually opposite the **third molar**.
* **Symptoms:** often painful.
* **Appearance:** small nodules that enlarge to a wart-like growth, which ultimately ulcerates.
* **Extent:** induration and infiltration of deeper tissues; into the muscle of the neck, alveolar mucosa and ultimately bone.
* **Exophytic or verrucous growth:** some grow outward from the surface rather than invading.
* **Metastasis:** submaxillary lymph nodes."""
            },
            {
                "title": "4. Labial Mucosa, Palate and Oropharynx",
                "content": """### Carcinoma of the Labial Mucosa *(TOM p339)*
* **Cause:** tobacco lime mixture kept habitually in the labial vestibule.
* **Site:** lower labial mucosa more than the upper.
* **Symptoms:** growth or swelling, soreness and ulceration.
* **Extent:** the advanced lesion may be ulcerative-infiltrative, showing exophytic growth.
* **Nodes:** unilateral or bilateral.

### Carcinoma of the Palate *(TOM p339)*
* **Cause:** common where **reverse smoking** is practiced; in that case seen more in females.
* **Appearance:** poorly defined, ulcerated, painful lesion on one side of the midline.
* **Base:** most are exophytic with a broad base and nodular surface.
* **Extent:** frequently crosses the midline; may reach the tonsillar pillars or the uvula. Hard palate tumors may invade bone or the nasal cavity; soft palate lesions may extend into the nasopharynx.
* DMR: uncommon on the hard palate except with reverse smoking *(p623)*.

### Carcinoma of the Oropharynx *(TOM p339)*
* **Site:** soft palate and oropharyngeal mucosa.
* **Symptoms:** **dysphagia** is the commonest complaint; dull and sharp pain referred to the ear.
* **Size:** always greater than other carcinomas of the oral cavity.

Carcinomas of the gingiva, tongue, lip and maxillary sinus are described in their own chapters *(TOM p340)*."""
            },
            {
                "title": "5. Which Part of the Jaw Is Invaded",
                "content": """| Primary site (DMR p623) | Jaw involved |
| :--- | :--- |
| **Lateral border of tongue** | Posterior mandible |
| **Lip and floor of mouth** | Anterior mandible |
| **Attached gingiva** | Underlying bone; may mimic periodontal disease |
| **Tonsils, soft palate, buccal vestibule** | Also involved |
| **Hard palate** | Anterior maxilla in reverse smokers |"""
            },
            {
                "title": "6. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Points to remember:** epithelioma, indurated, raised or everted edges, granular to pebbly surface, field cancerization, contralateral metastasis *(TOM p342)*.
* **Non-tender hard node** is malignant; a tender one suggests infection *(TOM p336)*.
* **Referred ear pain** occurs in floor of mouth and oropharyngeal cancer *(TOM p337, p339)*.

**Must-draw:** Section through a carcinomatous ulcer showing the raised everted (rolled) edge, indurated base and tumor islands, beside an exophytic growth, with an open mouth map of the sites. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Exophytic versus Endophytic Carcinoma (TOM p336)",
                "headers": ["Feature", "Exophytic", "Endophytic"],
                "rows": [
                    ["Direction", "Outward", "Into the tissue"],
                    ["Surface", "Fungating, papillary, verruciform", "Depressed, ulcerated centre"],
                    ["Border", "Irregular", "Rolled, from tumor invasion"],
                    ["Base", "Hard on palpation", "Indurated"]
                ]
            },
            {
                "title": "Carcinoma by Site (TOM p337-339)",
                "headers": ["Site", "Key sign", "Spread"],
                "rows": [
                    ["Floor of mouth", "Slurred speech, ulcer beside the midline", "Submaxillary nodes, often contralateral"],
                    ["Buccal mucosa", "Opposite third molar, painful, wart-like", "Submaxillary nodes"],
                    ["Labial mucosa", "Tobacco lime in the vestibule, lower lip", "Unilateral or bilateral nodes"],
                    ["Palate", "Reverse smoking, females", "Tonsillar pillar, uvula, nasal cavity"],
                    ["Oropharynx", "Dysphagia, ear pain, large size", "Nasopharynx"]
                ]
            }
        ],
        "must_draw": "Section through a carcinomatous ulcer (rolled everted edge, indurated base, tumor islands) beside an exophytic growth, with a mouth map of common sites.",
        "viva_questions": [
            "Give two synonyms of squamous cell carcinoma. (Answer: Epidermoid carcinoma and epithelioma [TOM p336].)",
            "What share of oral malignancy is it? (Answer: 90 percent [TOM p336].)",
            "Sex ratio and average age? (Answer: Males 2:1, about 60 years [TOM p336].)",
            "Name the commonest sites. (Answer: Posterior and lateral borders of the tongue and the lower lip [TOM p336].)",
            "Describe the carcinomatous ulcer. (Answer: Irregular, indurated, with raised everted edges [TOM p336].)",
            "Why is the border rolled? (Answer: From invasion of tumor in the tissue [TOM p336].)",
            "How do the nodes feel? (Answer: Enlarged, firm to hard and non-tender [TOM p336].)",
            "What does fixation to bone suggest? (Answer: Involvement of periosteum and possible spread to bone [TOM p337].)",
            "What is field cancerization? (Answer: Tendency of development of multiple mucosal cancers, from diffuse exposure to a local carcinogen [TOM p337].)",
            "Why is speech slurred in floor of mouth cancer? (Answer: The tumor restricts tongue movement [TOM p337].)",
            "Why does floor of mouth cancer spread to the opposite side? (Answer: It lies near the midline, where lymphatics cross drain [TOM p337-338].)",
            "Where does buccal carcinoma usually start? (Answer: At or below the occlusal line, opposite the third molar [TOM p338].)",
            "Which habit causes palatal cancer? (Answer: Reverse smoking, more in females [TOM p339].)",
            "What is the commonest complaint in oropharyngeal cancer? (Answer: Dysphagia [TOM p339].)",
            "Which jaw area does tongue cancer invade? (Answer: Posterior mandible [DMR p623].)"
        ]
    },
    {
        "id": "om_m13_oscc_radiology_management",
        "title": "Oral Squamous Cell Carcinoma: Radiology, Differential Diagnosis and Management",
        "badge": "15-Mark Essay Model",
        "category": "Oral Medicine: Cysts and Tumors",
        "reading_time": "14 min read",
        "key_points": [
            "Erosion is saucer shaped and smooth; invasion is ragged with bays and finger-like extensions (TOM p340; DMR p623).",
            "Bone invasion occurs in more than 50 percent of cases (DMR p623).",
            "Teeth float in soft tissue, unlike benign lesions which displace them (TOM p340; DMR p623).",
            "No periosteal reaction, which separates it from osteomyelitis (TOM p341).",
            "Puffed cheek CT separates cheek from gingiva: 1 mm sections, within 10 seconds (DMR p617)."
        ],
        "clinical_pearl": "Bone loss around one group of teeth that does not fit the patient's plaque and has a ragged edge is not periodontitis. The atlas case of floor of mouth carcinoma was easily mistaken for terminal marginal periodontitis (DMR p624).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions
* **Long Essay (from the chapter's own question list, TOM p378):** Radiological features, differential diagnosis and management of peripheral squamous cell carcinoma.
* **Short Notes (5 Marks each, predicted):** (a) Radiographic appearance of carcinoma of the mandible; (b) Floating teeth; (c) Puffed cheek CT technique; (d) Carcinoma versus osteomyelitis.
* **Brief Answers (2 Marks each, predicted):** (1) Bays of bone destruction; (2) Saucer-shaped erosion; (3) Two conditions with floating teeth; (4) Histological grades."""
            },
            {
                "title": "2. Radiographic Features",
                "content": """| Feature | Appearance |
| :--- | :--- |
| **Site** | Along the entire border of the tumor or a small area; an irregular spicule of bone may be left behind *(TOM p340)*. May erode bone in any direction, giving a polymorphous, irregular radiolucency *(DMR p623)* |
| **Erosion** | Roughly semicircular or **saucer shaped**; the border may look smooth without a cortex, meaning erosion rather than invasion *(TOM p340; DMR p623)* |
| **Margins of invasion** | Ragged, ill-defined, uneven osteolytic invasion; **over 50 percent** of cases *(TOM p340; DMR p623)* |
| **Finger-like extensions** | Precede a zone of impressive osseous destruction *(TOM p340)* |
| **Infiltration (bays)** | Little bays of destruction extend into the bone, leaving irregular, jagged promontories *(TOM p340)* |
| **Internal structure** | Totally radiolucent, with occasional islands of residual trabecular bone *(DMR p625)* |
| **Sclerosis** | May accompany erosion, likely from secondary inflammation *(DMR p623)* |
| **Pathological fracture** | When the lower border is involved *(TOM p340)*; sharpened thin bone ends with displaced segments *(DMR p623)* |
| **Soft tissue mass** | Faintly increased density above the general level of the bone *(TOM p340; DMR p625)* |
| **Canal** | Growth along the inferior neurovascular canal and through the mental foramen: widened, then cortex lost *(TOM p340)* |
| **Adjacent structures** | Floor of nose, maxillary sinus, buccal or lingual plate destroyed; inferior border thinned or destroyed; posterior maxilla effaced *(TOM p340; DMR p625)* |
| **Teeth** | Widened periodontal ligament space, lamina dura lost; **floating or hanging teeth**. In extensive tumors the teeth travel as **passengers** and are grossly displaced *(TOM p340; DMR p625)* |

**Floor of mouth and buccal sulcus lesions** destroy bone from the sides. Islands of slightly greater density are finger-like projections of unaffected bone seen end on between the bays *(TOM p340)*.

In the palate, the incisors may seem to hang in the osteolysis in their normal position, unlike benign lesions, which displace teeth (eosinophilic granuloma is the exception) *(DMR p623)*."""
            },
            {
                "title": "3. CT and the Puffed Cheek Technique",
                "content": """**Indication:** after a quiet respiration examination, when the buccal and gingival surfaces lie in contact and hide the site and extent of an oral tumor; also when tongue and gingiva are apposed *(DMR p617)*.

**Method** (Weissman and Carrau): the patient blows uniformly through **pursed lips**, and moves the tongue away from the hard palate and teeth *(DMR p617)*.

**Parameters:** hard palate to the inferior edge of the mandible; **1 mm** section thickness; pitch and table speed chosen to finish **within 10 seconds** *(DMR p617)*.

**What it shows:** buccinator muscle, pterygomandibular raphe and retromolar trigone; whether the tumor is on the buccal or the gingival mucosa; whether a retromolar tumor involves the cheek; tongue apart from floor of mouth and gingiva *(DMR p617)*.

**MRI alternative:** its temporal resolution is too poor for puffing, but a **cannula** placed in the mouth separates the surfaces *(DMR p617)*.

### Table 27.1: Multidetector Row CT Protocol, Head and Neck Malignancy *(DMR p617)*
| Parameter | Global examination | Puffed cheek | Modified Valsalva | Phonation | Open mouth |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Upper section** | Skull base | Hard palate | Hyoid bone | Hyoid bone | Maxillary teeth |
| **Lower section** | Upper mediastinum | Inferior edge of mandible *(printed "interior")* | Upper part of trachea | Upper part of trachea | Mandibular teeth |
| **Collimation, 4 row (mm)** | 1 | 1 | 1 | 1 | 3 |
| **Collimation, 16 row (mm)** | 0.75 | 0.75 | 0.75 | 0.75 | 3 |
| **Pitch, 4 row (mm per rotation)** | 4-6 | 4-6 | 4-6 | 4-6 | 4-6 |
| **Pitch, 16 row (mm per rotation)** | 15-20 | 15-20 | 15-20 | 15-20 | 15-20 |
| **Kilovoltage (kV)** | 120 | 120 | 120 | 120 | 120 |
| **Effective current (mAs)** | 150 | 150 | 150 | 150 | 150 |
| **Window (printed HLI)** | 50-250 | 50-250 | 50-250 | 50-250 | 50-250 |
| **Reformation** | Sagittal or coronal, with or without volume rendering | Coronal for cheek lesions; sagittal for lip lesions | Coronal for pyriform sinus lesions; sagittal for postcricoid lesions | Coronal, with or without volume rendering | Sagittal or coronal |

**Contrast:** global examination uses 2 ml/kg intravenous contrast at 2 ml/sec with a scanning delay of 50-70 seconds; none is added for the dynamic maneuvers *(DMR p617)*."""
            },
            {
                "title": "4. Diagnosis",
                "content": """* **Clinical:** ulcerative growth with indurated base and rolled margin *(TOM p340)*.
* **Radiological:** ill-defined radiolucency with infiltrative margin *(TOM p340)*.
* **Laboratory** *(TOM p341)*: increased mitotic figures; hyperchromatism with prominent and multiple nucleoli; increased nucleocytoplasmic ratio; pleomorphism; keratinization and **keratin pearls** deep to the epithelial surface; loss of intercellular bridges.
* **Grades:** well, moderately and poorly differentiated *(TOM p341)*."""
            },
            {
                "title": "5. Differential Diagnosis",
                "content": """### Clinical *(TOM p341)*
| Condition | How it differs |
| :--- | :--- |
| **Ulcerated benign tumor** | Heals in one to two weeks after the mechanical agent is removed |
| **Basal cell carcinoma** | Slower; commoner with exposure to sunlight |
| **Ulceration of systemic disease** | Usually multiple and painful; generalized poor condition |
| **Primary syphilitic lesion** | Known cause; painless; indurated, reddish brown with copper color halo |
| **Necrotizing sialometaplasia** | Posterior hard palate; usually painful; no raised border, no hardening; characteristic histology |
| **Peripheral metastatic tumor** | Low frequency |
| **Malignant salivary gland tumor** | Posterior hard palate, women; keeps its dome shape |
| **Verrucous carcinoma** | Slow; prolonged tobacco use; papillomatous and white from retained keratin |
| **Pyogenic granuloma** | Moderately soft; bleeds easily |

### Radiological
| Condition | How it differs |
| :--- | :--- |
| **Osteomyelitis** | Produces periosteal reaction; carcinoma does not *(TOM p341; DMR p629)* |
| **Osteoradionecrosis** | History of radiation therapy and prior malignancy *(TOM p342; DMR p629)* |
| **Periodontitis** | Margins smooth and well defined; usually generalized, or a specific local cause *(TOM p342; DMR p629)* |
| **Papillon Lefevre syndrome** | Infection and sequestration *(TOM p342)*; other clinical findings *(DMR p629)* |
| **Osteosarcoma, osteolytic** | Starts within bone, no soft tissue involvement; deeper, concentric destruction with early fracture and loss of continuity *(DMR p629-630)* |"""
            },
            {
                "title": "6. Management",
                "content": """1. **Remove the cause:** the five S, smoking, spices, spirit, sepsis and syphilis *(TOM p342)*.
2. **Excisional biopsy** if the lesion is small *(TOM p342)*.
3. **Surgery:** cryosurgery, laser surgery, radical surgery *(TOM p342)*.
4. **Radiation** *(TOM p342)*.
5. **Chemotherapy:** usually for patients who cannot undergo surgery or radiation *(TOM p342)*. DMR: combination of surgery, chemotherapy and radiation *(p630)*. Intra-arterial **cisplatin in high doses** has shown very high remission rates *(DMR p630)*.
6. **Newer modalities:** photodynamic, intralesional and intra-arterial chemotherapy, IMRT, immunotherapy, gene therapy and vaccines, described in the last topic of this chapter *(TOM p376; DMR p630-631)*."""
            },
            {
                "title": "7. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Smooth saucer = erosion; jagged bays = invasion** *(TOM p340)*.
* **Carcinoma spreads along the surface, sarcoma goes deep** *(TOM p356)*.
* **Radiographic points:** floating teeth, finger-like extension, soft tissue mass *(TOM p342)*.

**Must-draw:** Three mandibles: saucer-shaped erosion, bays with finger-like extensions, and floating teeth with a pathological fracture; with a coronal sketch of the cheek before and after puffing. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Squamous Cell Carcinoma versus Osteomyelitis versus Periodontitis (TOM p341-342; DMR p629)",
                "headers": ["Feature", "Carcinoma", "Osteomyelitis", "Periodontitis"],
                "rows": [
                    ["Radiographic key", "Ragged, ill-defined margin", "Periosteal reaction", "Smooth, well-defined margin"],
                    ["Periosteal reaction", "Not produced", "Usually produced", "Not described"],
                    ["Clue", "Indurated ulcer with rolled margin", "Infection", "Usually generalized; a localized lesion has a specific cause"]
                ]
            },
            {
                "title": "Peripheral Carcinoma versus Osteolytic Osteosarcoma (TOM p356; DMR p629-630, p638)",
                "headers": ["Feature", "Carcinoma", "Osteosarcoma"],
                "rows": [
                    ["Start", "Surface epithelium", "Within the bone"],
                    ["Spread", "Along the surface of bone", "Deep and concentric"],
                    ["Soft tissue", "Clinically apparent", "Absent at first"],
                    ["Fracture and loss of continuity", "Rare, takes longer", "Frequent, quick"]
                ]
            }
        ],
        "must_draw": "Mandibles showing saucer erosion, bays with finger-like extensions, and floating teeth with fracture; coronal sketch of the puffed cheek technique.",
        "viva_questions": [
            "What does a smooth saucer-shaped defect mean? (Answer: Erosion rather than invasion [TOM p340].)",
            "What are bays of destruction? (Answer: Little inlets of bone loss leaving jagged promontories; this is infiltration of the bone [TOM p340].)",
            "How often is bone invaded? (Answer: More than 50 percent of cases [DMR p623].)",
            "Why do teeth appear to float? (Answer: Loss of all bony support in a mass of radiolucent soft tissue [TOM p340].)",
            "What are passenger teeth? (Answer: Teeth carried within a growing soft tissue mass and grossly displaced [DMR p625].)",
            "How is the soft tissue mass seen? (Answer: Faintly increased density above the level of the bone [TOM p340].)",
            "What happens to the canal? (Answer: It widens and then loses its cortical boundary [TOM p340].)",
            "How do you separate it from osteomyelitis? (Answer: Osteomyelitis gives a periosteal reaction, carcinoma does not [TOM p341].)",
            "How soon should a traumatic ulcer heal? (Answer: One to two weeks after the cause is removed [TOM p341].)",
            "What are the histological hallmarks? (Answer: Pleomorphism, hyperchromatism, mitoses, keratin pearls and loss of intercellular bridges [TOM p341].)",
            "What is the puffed cheek technique? (Answer: CT while the patient blows uniformly through pursed lips to separate cheek from gingiva [DMR p617].)",
            "Section thickness and time? (Answer: 1 mm, within 10 seconds [DMR p617].)",
            "How is the same result obtained in MRI? (Answer: By a cannula placed in the mouth [DMR p617].)",
            "What is the CT contrast dose? (Answer: 2 ml/kg at 2 ml/sec, scanning after 50-70 seconds [DMR p617].)",
            "Who gets chemotherapy alone? (Answer: Usually the patient who cannot undergo surgery or radiation [TOM p342].)"
        ]
    },
    {
        "id": "om_m13_early_detection_aids",
        "title": "Diagnostic Aids in Early Detection of Oral Cancer",
        "badge": "15-Mark Essay Model",
        "category": "Oral Medicine: Cysts and Tumors",
        "reading_time": "10 min read",
        "key_points": [
            "Four groups: clinical, photodiagnosis, histopathologic and molecular methods (DMR p626-629).",
            "Toluidine blue stains cells rich in DNA; retest a positive in 10 to 14 days (DMR p626).",
            "Lugol's iodine stains normal tissue brown and leaves malignant tissue pale (DMR p626).",
            "Vizilite: abnormal epithelium reflects light and looks white (DMR p628).",
            "Cytology has five classes; class IV and V make biopsy mandatory (DMR p628)."
        ],
        "clinical_pearl": "Every aid here only guides the biopsy. A scalpel biopsy with histology makes the diagnosis (DMR p628-629).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions (Predicted)
* **Long Essay (15 Marks):** Discuss the diagnostic aids in the early detection of oral carcinoma.
* **Short Notes (5 Marks each):** (a) Vital staining; (b) Vizilite; (c) Exfoliative cytology; (d) Oral CDx brush biopsy; (e) Tumor markers.
* **Brief Answers (2 Marks each):** (1) Principle of toluidine blue; (2) Lugol's iodine; (3) Two photosensitizers for diagnosis; (4) Class III smear.

### Formal Verbatim Definitions
> **Exfoliative cytology:** "This is the microscopic examination of shed cells from an epithelial surface." *(DMR p628)*

> **Biopsy:** "A biopsy is a controlled and deliberate removal of tissue from a living organism for the purpose of microscopic examination." *(DMR p629)*

> **Tumor markers:** "These are biochemical substances (hormones, enzymes or proteins) synthesized and released by cancer cells or produced by the host in response to cancerous substances and are used to monitor or identify the presence of cancerous growth." *(DMR p629)*

> **Fluorescence:** "fluorescence is the re-emmision of energy in the form of light by a drug at the moment of its return to the fundamental energy level after energy absorption (excitation)." *(DMR p628)*"""
            },
            {
                "title": "2. Clinical Methods",
                "content": """### Vital Staining
**Toluidine blue** *(DMR p626)*

* Acidophilic metachromatic dye; selectively stains acidic tissue components, especially cells with more than normal DNA or altered DNA, as in dysplastic and malignant cells.
* Malignant epithelium may have wider intracellular canals, which helps the dye penetrate.
* Stains **two types of lesion**: squamous cell carcinoma and inflamed traumatic lesions.
* A positive case is **retested in 10 to 14 days**, when traumatic lesions would have healed. A second positive makes biopsy mandatory.
* TOM uses it in verrucous carcinoma to know the malignant potential *(TOM p348)*.

**Lugol's iodine** *(DMR p626)*

* Iodine reacts with **glycogen** to give a brown black stain. Normal tissue stains brown; proliferating epithelium is unstained or poorly stained.
* Malignant lesions hold little glycogen. Glycogen is inversely related to the degree of keratosis, so it varies with the area of mucosa.

### Vizilite *(DMR p626-628)*
* Nontoxic **chemiluminescent light** shone in the mouth; makes abnormal tissue more visible but cannot confirm malignancy.
* **Kit:** rinse (1 percent acetic acid), capsule (chemiluminescent light stick) and retractor (sheath and handle) for single use.
* Normal epithelium **absorbs** the light and looks dark; abnormal epithelium **reflects** it and looks white, because the nucleus becomes comparatively larger as the cell becomes dysplastic."""
            },
            {
                "title": "3. Photodiagnosis",
                "content": """A non-cytotoxic **photosensitizer** localizes in neoplastic tissue and becomes toxic on light excitation *(DMR p628)*.

| Method (DMR p628) | Key point |
| :--- | :--- |
| **Light induced fluorescence (LIF) spectroscopy** | Detects endogenous autofluorescence, or exogenous fluorescence of photosensitizers gathered in tumor tissue |
| **Fluorescent markers** | Two of high specificity: **m-THPC (Foscan)** and **delta aminolevulinic acid (Levulan)** |
| **5-ALA fluorescence endoscopic imaging** | Detects neoplasms and dysplastic tissue |
| **5-ALA digitized fluorescence endoscopic imaging** | Directs biopsies and assesses resection margins |
| **Autofluorescence spectroscopy** | Noninvasive; detects structural and chemical change in cells; guides the best biopsy site |
| **Fluorescence photography** | Intensity and area rise as the carcinoma progresses; rapid, simple and reproducible, but biopsy is still necessary |"""
            },
            {
                "title": "4. Histopathologic Methods",
                "content": """### Exfoliative Cytology: The Five Classes *(DMR p628)*
| Class | Meaning | Action |
| :--- | :--- | :--- |
| **I** | Normal cells only | None |
| **II, Atypical** | Minor atypia, no malignant changes | None stated |
| **III, Indeterminate** | Wider atypia; may suggest cancer, precancer or carcinoma in situ | Biopsy recommended |
| **IV, Suggestive of cancer** | Few malignant cells or many borderline cells | Biopsy mandatory |
| **V, Positive for cancer** | Obvious malignant cells | Biopsy mandatory |

### Oral CDx System *(DMR p628-629)*
* Computer assisted analysis of an **oral brush biopsy**, done in the dental office with a kit.
* A neural network based (printed "neutral network") image processor looks for abnormal morphology together with abnormal keratinization. It can detect as few as **two abnormal cells among more than one hundred thousand** normal cells.
* **Negative:** no epithelial abnormality.
* **Positive:** definite cellular evidence of dysplasia or carcinoma; refer for scalpel biopsy and histology to grade and stage.
* **Atypical:** abnormal epithelial changes, from a precancerous or cancerous lesion or a benign one such as lichen planus; all need scalpel biopsy.

### Scalpel Biopsy *(DMR p629)*
Incision, punch and excision biopsy."""
            },
            {
                "title": "5. Molecular Methods",
                "content": """* **Quantification of nuclear DNA:** DNA content depends on the number of chromosomes. Atkins and Richards established that it can distinguish malignant from normal cells. Flow cytometers detect **DNA aneuploid** populations in mild, moderate and severe dysplasias *(DMR p629)*.
* **Tumor markers:** found in the circulation, body cavity fluids, cell membranes and cytoplasm. Three classes: **genomic, proliferative and differentiation markers** *(DMR p629)*.
* **Microsatellite markers:** polymerase chain-based analysis of allelic loss; one of the most sensitive techniques for clonal changes in tumors and premalignant lesions *(DMR p629)*."""
            },
            {
                "title": "6. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Toluidine blue stains the bad tissue; Lugol's iodine stains the good tissue** *(DMR p626)*.
* **Vizilite:** normal dark, abnormal white *(DMR p628)*.
* **Class III recommended, IV and V mandatory** *(DMR p628)*.

**Must-draw:** Flowchart from suspicious lesion through toluidine blue, retest at 10 to 14 days, and biopsy, beside the staining behaviour of the three clinical tests. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Three Chairside Tests (DMR p626-628)",
                "headers": ["Test", "Acts on", "Normal mucosa", "Malignant mucosa"],
                "rows": [
                    ["Toluidine blue", "Nuclear DNA", "Unstained", "Blue"],
                    ["Lugol's iodine", "Glycogen", "Brown", "Unstained or poorly stained"],
                    ["Vizilite", "Light reflection by large nuclei", "Dark", "White"]
                ]
            },
            {
                "title": "Exfoliative Cytology versus Oral CDx (DMR p628-629)",
                "headers": ["Feature", "Exfoliative cytology", "Oral CDx"],
                "rows": [
                    ["Sample", "Shed surface cells", "Brush biopsy"],
                    ["Reading", "Microscope", "Microscope and computer"],
                    ["Report", "Five classes", "Negative, positive, atypical"],
                    ["Next step", "Biopsy from class III", "Scalpel biopsy if positive or atypical"]
                ]
            }
        ],
        "must_draw": "Flowchart: suspicious lesion, toluidine blue, retest at 10-14 days, biopsy; with a table of how each test marks normal and malignant tissue.",
        "viva_questions": [
            "What does toluidine blue bind? (Answer: Acidic tissue components, especially cells with increased or altered DNA [DMR p626].)",
            "Which lesions stain with it? (Answer: Squamous cell carcinoma and inflamed traumatic lesions [DMR p626].)",
            "When is the test repeated? (Answer: In 10 to 14 days [DMR p626].)",
            "What does a second positive mean? (Answer: Biopsy is mandatory [DMR p626].)",
            "What is the basis of Lugol's iodine? (Answer: Iodine stains glycogen brown black; malignant lesions have little glycogen [DMR p626].)",
            "What is in the Vizilite rinse? (Answer: 1 percent acetic acid solution [DMR p628].)",
            "Why does abnormal tissue look white under Vizilite? (Answer: The larger nucleus reflects light [DMR p628].)",
            "Name two photosensitizers for diagnosis. (Answer: m-THPC (Foscan) and delta aminolevulinic acid (Levulan) [DMR p628].)",
            "Define exfoliative cytology. (Answer: Microscopic examination of shed cells from an epithelial surface [DMR p628].)",
            "What is a class III smear? (Answer: Indeterminate, wider atypia; biopsy is recommended [DMR p628].)",
            "What is Oral CDx? (Answer: Computer assisted analysis of an oral brush biopsy [DMR p628].)",
            "How sensitive is its image processor? (Answer: As few as two abnormal cells among more than one hundred thousand [DMR p629].)",
            "Name the three classes of biomarkers. (Answer: Genomic, proliferative and differentiation markers [DMR p629].)",
            "What does flow cytometry detect? (Answer: DNA aneuploid populations in dysplasia [DMR p629].)",
            "Name three oral mucosal biopsy techniques. (Answer: Incision, punch and excision biopsy [DMR p629].)"
        ]
    },
    {
        "id": "om_m13_odontogenic_central_carcinomas",
        "title": "Malignant Odontogenic and Central Carcinomas of the Jaws",
        "badge": "Short Essay Model",
        "category": "Oral Medicine: Cysts and Tumors",
        "reading_time": "11 min read",
        "key_points": [
            "Malignant ameloblastoma looks benign histologically; metastasis makes the diagnosis (DMR p620).",
            "Primary intraosseous carcinoma has no original connection with the surface epithelium (DMR p621).",
            "It arises only in tooth bearing parts, and the surface epithelium stays normal (DMR p621).",
            "Carcinoma in a cyst starts corticated and round, then becomes ill-defined (DMR p622).",
            "Central mucoepidermoid carcinoma looks benign and lies above the mandibular canal (DMR p649)."
        ],
        "clinical_pearl": "A socket that will not heal, with a numb lip and normal looking mucosa, points to a carcinoma that started inside the bone (DMR p621).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions (Predicted)
* **Long Essay (15 Marks):** Describe the radiographic features and differential diagnosis of squamous cell carcinoma originating in bone.
* **Short Notes (5 Marks each):** (a) Malignant ameloblastoma; (b) Carcinoma arising in an odontogenic cyst; (c) Central mucoepidermoid carcinoma; (d) Clear cell odontogenic carcinoma.
* **Brief Answers (2 Marks each):** (1) Types of primary intraosseous carcinoma; (2) Cysts that turn malignant; (3) Central mucoepidermoid site; (4) How malignant ameloblastoma is proved.

### Formal Verbatim Definitions
> **Malignant ameloblastoma:** "This is a rare type of tumor, with typical benign histological features and the diagnosis depends upon the presence of metastases, which in some cases is seen in the lymph nodes and lungs." *(DMR p620)*

> **Primary intraosseous carcinoma:** "This is a squamous cell carcinoma arising within the jaw that has no original connection with the surface epithelium of the oral mucosa. It is presumed to arise from the intraosseous remnants of odontogenic epithelium." *(DMR p621)*

> **Clear cell odontogenic tumor or carcinoma:** "This is a rare odontogenic tumor with potential for lymphatic or pulmonary metastasis." *(DMR p622)*

> **Central mucoepidermoid carcinoma:** "It is an epithelial tumor originated in bone and is believed to be derived from salivary gland." *(DMR p649)*

TOM describes the odontogenic malignancies in Chapter 11; those facts are in the odontogenic tumor topics of this portal. Here they are given from the radiology textbook."""
            },
            {
                "title": "2. Malignant Ameloblastoma",
                "content": """| Point (DMR p620-621) | Detail |
| :--- | :--- |
| **Age, sex, site** | Males, 1st to 6th decades; mandible, premolar-molar area |
| **Clinical** | Swelling with pain that rapidly enlarges; loose, displaced teeth; tender overlying soft tissue |
| **Spread** | Local: bone, connective tissue, salivary gland. Distant: cervical nodes, lungs, spleen, kidney, spine, ileum |
| **Border** | Well defined and corticated, with crenations or scalloping; cortex may be lost with spread into soft tissue |
| **Internal** | Unilocular or multilocular; robust thick septa; honeycomb or soap bubble |
| **Teeth** | Displaced, root resorption, lamina dura lost |
| **Adjacent** | Floor of nose and maxillary sinus displaced; canal displaced or eroded |
| **Management** | En bloc resection, then radiation and chemotherapy as necessary |

**Differential diagnosis** *(DMR p621)*: benign ameloblastoma (no metastasis); central giant cell granuloma (anterior to the premolars, young patients); malignant change in odontogenic cysts (locally invasive on the film); odontogenic myxoma (missing tooth); odontogenic keratocyst (aspirate); central mucoepidermoid tumor."""
            },
            {
                "title": "3. Squamous Cell Carcinoma Originating in Bone",
                "content": """**Synonyms** *(DMR p621)*: primary intraosseous carcinoma, intra-alveolar carcinoma, primary intra-alveolar epidermoid carcinoma, primary epithelial tumor of the jaw, central squamous cell carcinoma, odontogenic carcinoma, central mandibular carcinoma.

**Classification** *(DMR p621)*

1. Originating from odontogenic cysts.
2. Arising from ameloblastoma: well differentiated (malignant ameloblastoma) or poorly differentiated (ameloblastic carcinoma).
3. Arising de novo from odontogenic epithelial residues: keratinizing or non-keratinizing.

**Clinical features** *(DMR p621)*

* Rare; silent until fairly large. Males, **fourth to eighth decade** (TOM Chapter 11 gives the 6th and 7th decades, 2:1, p284).
* Mandible more than maxilla; first molar region, then the anterior jaws; only in **tooth bearing parts**.
* Pain, pathological fracture, lip paresthesia, lymphadenopathy. **Surface epithelium invariably remains normal.**
* The pulp may be invaded. The socket does not heal after extraction, and tumor may protrude from it.

**Radiographic features** *(DMR p621)*

* Diffuse radiolucency, ill-defined to well-defined, rounded or irregular. **Raggedness of the border reflects aggressiveness.**
* Wholly radiolucent; no bone production. In a small lesion the overlying plates may mimic internal trabeculae.
* Expansion, distortion or fracture with step defects, thinned cortices and a soft tissue mass.
* Antral or nasal floor destroyed; canal outline lost.
* Lamina dura effaced; **floating teeth**. Root resorption is unusual.

**Differential diagnosis** *(DMR p621-622)*: periapical cyst or granuloma (smooth border; tooth nonvital in a cyst); odontogenic tumors (well-defined margins); metastatic carcinoma, multiple myeloma, fibrosarcoma and carcinoma arising in a dental cyst (as printed: margins not infiltrative, no extensive destruction); peripheral squamous cell carcinoma (surface epithelium involved).

**Management:** en bloc resection with chemotherapy and radiation *(DMR p622)*."""
            },
            {
                "title": "4. Squamous Cell Carcinoma Originating in a Cyst",
                "content": """Also called epidermoid cell carcinoma or **carcinoma ex-odontogenic cyst**. It may arise from inflammatory periapical, residual, dentigerous and odontogenic keratocysts, once invasion from the surface, metastasis and primary intraosseous tumor are ruled out. The squamous lining of the cyst gives rise to the neoplasm *(DMR p622)*.

* **Clinical:** mandible, tooth bearing areas; **dull pain of several months**; occasional swelling; fracture, fistula, regional lymphadenopathy; in the upper jaw a sinus or swelling may be present (the printed line is garbled).
* **Early film:** small, round or oval, smooth and corticated.
* **Later:** malignant tissue replaces the lining; the border becomes ill-defined, infiltrative and without cortication; the shape becomes **less hydraulic** and more diffuse.
* **Internal:** wholly radiolucent, more so than surface carcinoma, owing to prior osteolysis by the cyst.
* **Effects:** lamina dura thinned and lost; inferior border or nasal floor thinned and destroyed; the alveolar process may be completely destroyed.
* **Differential diagnosis:** infected dental cyst (reactive peripheral sclerosis); metastatic tumor (multifocal, history of primary); multiple myeloma (multiple separate radiolucencies).
* **Management:** en bloc resection with chemotherapy and radiation."""
            },
            {
                "title": "5. Clear Cell and Central Mucoepidermoid Carcinoma",
                "content": """### Clear Cell Odontogenic Tumor or Carcinoma *(DMR p622)*
Origin unknown; some consider it a clear cell variant of the ameloblastoma. **Women over 60 years**; both jaws equally; asymptomatic or painful bony swelling. Unilocular or multilocular radiolucency with ill-defined margins. Extensive resection with chemotherapy and radiotherapy.

### Central Mucoepidermoid Carcinoma *(DMR p649-650)*
| Point | Detail |
| :--- | :--- |
| **Origin** | Believed to derive from salivary gland; likely from pluripotential odontogenic epithelium or a cyst lining |
| **Age, sex, site** | Females; premolar-molar region of the mandible, rarely anterior; commonly **above the mandibular canal** |
| **Clinical** | Painless swelling for several years, facial asymmetry; tenderness, paresthesia, regional nodes; teeth feel as if they have moved, or a denture no longer fits |
| **Film** | **Very similar to a benign lesion**: unilocular or multilocular expansile mass, thick or thin septa, honeycomb or soap bubble; well corticated, crenated or undulating border |
| **Effects** | Buccal and lingual plates and inferior border expanded; alveolar crest intact but thinned and displaced; canal pushed down, laterally or medially; teeth largely unaffected except for loss of lamina dura |
| **Differential** | Ameloblastoma (histopathology decides); odontogenic myxoma (missing tooth); central giant cell granuloma (often crosses the midline) |
| **Management** | Surgical en bloc resection |"""
            },
            {
                "title": "6. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Benign microscope, malignant behaviour:** malignant ameloblastoma *(DMR p620)*.
* **Ragged border, aggressive lesion** *(DMR p621)*.
* **Reactive sclerosis** at the edge of a cyst means infection, not cancer *(DMR p622)*.

**Must-draw:** Four outlines side by side: scalloped honeycomb malignant ameloblastoma, ragged primary intraosseous carcinoma with floating teeth, cyst losing its cortex, and soap bubble mucoepidermoid carcinoma above the canal. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Central versus Peripheral Squamous Cell Carcinoma (DMR p621-623)",
                "headers": ["Feature", "Central (primary intraosseous)", "Peripheral"],
                "rows": [
                    ["Origin", "Odontogenic epithelial remnants", "Surface epithelium"],
                    ["Mucosa", "Remains normal", "Ulcerated, indurated"],
                    ["Site", "Tooth bearing parts, first molar", "Tongue, lip, floor of mouth"],
                    ["Early film", "Destruction inside the bone", "Saucer erosion from outside"]
                ]
            },
            {
                "title": "Central Lesions That Look Alike (DMR p620-622, p649)",
                "headers": ["Lesion", "Border", "Clue"],
                "rows": [
                    ["Malignant ameloblastoma", "Corticated, scalloped", "Metastasis in nodes and lungs"],
                    ["Primary intraosseous carcinoma", "Ragged", "Non-healing socket, lip numbness"],
                    ["Carcinoma in a cyst", "Cortex being lost", "Dull pain for months"],
                    ["Central mucoepidermoid carcinoma", "Corticated, undulating", "Female, above the canal"]
                ]
            }
        ],
        "must_draw": "Four outlines: malignant ameloblastoma, primary intraosseous carcinoma, carcinoma in a cyst and central mucoepidermoid carcinoma.",
        "viva_questions": [
            "How is malignant ameloblastoma diagnosed? (Answer: By the presence of metastases; the histology is typically benign [DMR p620].)",
            "Where does it metastasize? (Answer: Cervical nodes, lungs, spleen, kidney, spine and ileum [DMR p620].)",
            "Define primary intraosseous carcinoma. (Answer: Squamous cell carcinoma arising within the jaw with no original connection with the surface epithelium [DMR p621].)",
            "Name its three groups. (Answer: From cysts, from ameloblastoma, and de novo from epithelial residues [DMR p621].)",
            "In which part of the jaw does it arise? (Answer: Only the tooth bearing parts [DMR p621].)",
            "What does the raggedness of the border show? (Answer: The aggressiveness of the lesion [DMR p621].)",
            "What happens to the socket? (Answer: It does not heal and tumor may protrude from it [DMR p621].)",
            "Is root resorption usual? (Answer: No, it is unusual [DMR p621].)",
            "Which cysts may turn malignant? (Answer: Periapical, residual, dentigerous and odontogenic keratocyst [DMR p622].)",
            "What is the common complaint in carcinoma ex cyst? (Answer: Dull pain of several months [DMR p622].)",
            "How does an infected cyst differ? (Answer: It shows reactive peripheral sclerosis [DMR p622].)",
            "Who gets clear cell odontogenic carcinoma? (Answer: Women over 60 years [DMR p622].)",
            "Where is the central mucoepidermoid carcinoma? (Answer: Mandibular premolar-molar region above the canal [DMR p649].)",
            "Why is it misdiagnosed? (Answer: It looks like a benign, corticated, soap bubble lesion [DMR p649].)"
        ]
    },
    {
        "id": "om_m13_metastatic_carcinoma",
        "title": "Metastatic Carcinoma of the Jaws",
        "badge": "Short Essay Model",
        "category": "Oral Medicine: Cysts and Tumors",
        "reading_time": "10 min read",
        "key_points": [
            "Also called secondary carcinoma; the most common malignant tumor in the skeleton (TOM p342).",
            "Common primaries: breast, lung, kidney, thyroid, prostate and colon (TOM p342).",
            "Mandible far more than maxilla, near premolars and molars, where hemopoietic marrow is rich (TOM p342).",
            "Numb chin syndrome and an unhealed extraction socket are the clues (TOM p342).",
            "Osteolytic (moth eaten) and osteoblastic (salt and pepper) types (TOM p342-343)."
        ],
        "clinical_pearl": "Send every curetting from an extraction socket for histology, even without clinical suspicion. A jaw deposit may be the first sign of a hidden cancer (DMR p631).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions
* **Short Answer (from the chapter's own question list, TOM p379):** Metastatic carcinoma.
* **Long Essay (15 Marks, predicted):** Describe the clinical features, radiographic features and differential diagnosis of metastatic carcinoma of the jaws.
* **Brief Answers (2 Marks each, predicted):** (1) Numb chin syndrome; (2) Salt and pepper appearance; (3) Five common primary sites; (4) Why the posterior mandible is affected.

### Formal Verbatim Definitions
> **Metastatic carcinoma:** "This tumor is transported to an area distant from its origin and establishes a new foot holds and are said to have metastasized." *(TOM p342)*

> **Metastatic carcinoma:** "These represent the establishment of new foci of malignant disease from a distant tumor usually by way of blood vessels." *(DMR p631)*

* Synonyms: secondary carcinoma *(TOM p342)*; metastatic tumor, secondary malignancies *(DMR p631)*.
* Jaw metastases are **less than 1 percent** of metastatic malignancies found elsewhere, and usually arise from sites **inferior to the clavicle** *(DMR p631)*.
* The jaw tumor may be the **first indication** of malignant disease *(TOM p342; DMR p631)*."""
            },
            {
                "title": "2. Primary Sites and Why the Mandible",
                "content": """* **TOM:** breast, lung, kidney, thyroid, prostate and colon *(p342)*.
* **DMR:** breast, kidneys, lung, colon, rectum, prostate, thyroid, stomach, melanoma, testes, bladder, ovary and cervix. **In children:** neuroblastoma, retinoblastoma and Wilms' tumor *(p631)*.

**Why the posterior mandible:** tumor metastasizes to bones rich in **hemopoietic marrow**. Blood flow rate is decreased there, which lets tumor emboli settle and grow *(TOM p342)*."""
            },
            {
                "title": "3. Clinical Features",
                "content": """| Feature | Detail |
| :--- | :--- |
| **Age** | 40 to 60 years *(TOM p342)*; fifth to seventh decade *(DMR p631)*; often a history of primary tumor |
| **Site** | Mandible much more than maxilla, premolar-molar region; also maxillary sinus, anterior hard palate and mandibular condyle *(TOM p342)*. Bilateral mandibular involvement favored; may lie in the periodontal ligament space at the apex or the papilla of a developing tooth *(DMR p631)* |
| **Symptoms** | Pain, swelling, paresthesia *(TOM p342)* |
| **Numb chin syndrome** | Unexplained loss of sensation in the lower lip and chin when the inferior alveolar nerve is involved *(TOM p342)* |
| **Appearance** | Early: smooth nodule or dome; may ulcerate from trauma *(TOM p342)* |
| **Teeth** | Loose or exfoliated; root resorption may occur *(TOM p342)*; resorption is rare *(DMR p632)* |
| **Swelling** | May breach the outer cortical plate into soft tissue or present as an intraoral mass *(TOM p342; DMR p631)* |
| **Unhealed socket** | Often how the tumor is found *(TOM p342; DMR p631)* |
| **Muscle** | Function impaired if invaded *(TOM p342)* |
| **Fracture, hemorrhage** | Pathological fracture or bleeding from the tumor site *(TOM p342)* |"""
            },
            {
                "title": "4. Radiographic Features",
                "content": """### Osteolytic Type *(TOM p342)*
* Ill-defined radiolucent destructive lesion, single or multiple, of variable size; mandible, often bilateral; may lie in the periodontal ligament space.
* Highly suggestive: destruction with **very irregular margins and islands of bone** within the radiolucency.
* **Moth eaten:** resembles osteomyelitis; one area or two or more separated areas, each with an infiltrative margin.
* **Punched out:** multiple, when several nests of tumor cells lie close together.
* **Margins:** may be well demarcated but without cortication or encapsulation, or ill-defined and invasive.
* **Periodontal ligament** widened; lamina dura lost; crypt cortices partly or totally destroyed if seeded in a papilla; neurovascular canal, sinus and nasal fossa cortices destroyed.

### Osteoblastic Type *(TOM p342-343)*
* Depends on whether the tumor cells produce significant acid or alkaline phosphatase.
* **Salt and pepper appearance:** nests of tumor are small radiolucent foci (pepper) that induce sclerosis about themselves (salt).

### Additional Points from the Radiology Textbook *(DMR p631-632)*
* Generally radiolucent with residual normal trabeculae; moderately well demarcated, no cortication; **polymorphous, not round**.
* Sclerotic metastases (prostate, breast): patchy sclerosis from stimulated surrounding bone, ill-defined invasive margins.
* Starts as a few zones of destruction separated by normal bone. Multiple seeding gives multifocal small radiolucencies with normal bone between, **which DMR calls the salt and pepper appearance** *(p632)*.
* Foci coalesce into a larger ill-defined mass, and the jaw may enlarge. Wide spread gives a general radiolucency like osteopenia.
* **Spiculated periosteal reaction:** prostate and neuroblastoma.
* Irregular widening of the periodontal space; teeth floating in soft tissue.
* In one figure legend, areas of calcification are called pathognomonic for mammary carcinoma *(DMR p631)*."""
            },
            {
                "title": "5. Diagnosis and Differential Diagnosis",
                "content": """* **Clinical:** unexplained mobility of teeth, unhealed socket with numb chin syndrome *(TOM p343)*.
* **Radiological:** salt and pepper in the osteoblastic, ill-defined radiolucency in the osteolytic variety *(TOM p343)*.
* **Laboratory:** biopsy features similar to squamous cell carcinoma *(TOM p343)*.

| Condition | How it differs |
| :--- | :--- |
| **Exophytic squamous cell carcinoma** | Clinically well distinguishable; metastasis has a history of primary tumor *(TOM p343; DMR p632)* |
| **Multiple myeloma** | Borders better circumscribed *(TOM p343)*; causes root resorption *(DMR p632)* |
| **Periapical inflammatory lesion** | Widening is greatest and centred at the apex; malignant widening is irregular and may extend up the side of the root *(TOM p343; DMR p632)* |
| **Malignant salivary gland tumor** | Not common in the mandible *(TOM p343; DMR p633)* |
| **Secondarily infected odontogenic cyst** | Listed without detail *(DMR p633)* |
| **Chondrosarcoma** | Causes root resorption *(DMR p633)* |"""
            },
            {
                "title": "6. Management",
                "content": """* **Combination therapy:** chemotherapy, radiation therapy, surgery, immunotherapy and hormone therapy *(TOM p343)*.
* DMR: the current trend is to add **concomitant chemotherapy** to radiation or surgery *(p633)*.
* **Prognosis is poor**; death occurs within a short time *(TOM p343)*."""
            },
            {
                "title": "7. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Below the clavicle, through the blood, into the posterior mandible** *(DMR p631; TOM p342)*.
* **Numb chin without a cause** is metastasis until excluded *(TOM p342)*.
* **Salt and pepper** has two explanations: TOM, sclerosis around osteoblastic nests; DMR, multifocal lucencies with normal bone between.

**Must-draw:** Body outline with arrows from breast, lung, kidney, thyroid, prostate and colon to the posterior mandible, beside a moth eaten and a salt and pepper lesion. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Osteolytic versus Osteoblastic Metastasis (TOM p342-343; DMR p616, p631)",
                "headers": ["Feature", "Osteolytic", "Osteoblastic"],
                "rows": [
                    ["Density", "Radiolucent", "Mixed or radiopaque"],
                    ["Appearance", "Moth eaten, punched out", "Salt and pepper, patchy sclerosis"],
                    ["Basis", "Bone destruction", "Phosphatase from tumor cells; stimulated bone"],
                    ["Typical primary", "Most carcinomas", "Prostate, breast; also thyroid"]
                ]
            },
            {
                "title": "Periodontal Ligament Widening: Inflammation versus Metastasis (DMR p632)",
                "headers": ["Feature", "Periapical inflammation", "Metastatic tumor"],
                "rows": [
                    ["Greatest width", "At the apex, centred", "Irregular"],
                    ["Extent", "Around the apex", "Up the side of the root"]
                ]
            }
        ],
        "must_draw": "Body outline with arrows from the six common primaries to the posterior mandible, with moth eaten and salt and pepper lesions.",
        "viva_questions": [
            "What is the most common malignant tumor in the skeleton? (Answer: Metastatic carcinoma [TOM p342].)",
            "Name the common primary sites. (Answer: Breast, lung, kidney, thyroid, prostate and colon [TOM p342].)",
            "What share of metastases reach the jaws? (Answer: Less than 1 percent [DMR p631].)",
            "Why is the posterior mandible favored? (Answer: It is rich in hemopoietic marrow with slow blood flow [TOM p342].)",
            "What is numb chin syndrome? (Answer: Unexplained loss of sensation in the lower lip and chin from inferior alveolar nerve involvement [TOM p342].)",
            "Name three childhood primaries. (Answer: Neuroblastoma, retinoblastoma and Wilms' tumor [DMR p631].)",
            "What is the salt? (Answer: Sclerosis induced around the tumor nests [TOM p343].)",
            "What is the pepper? (Answer: The small radiolucent tumor nests [TOM p343].)",
            "What decides an osteoblastic deposit? (Answer: Significant acid or alkaline phosphatase from the tumor cells [TOM p342].)",
            "Which metastases give spiculated periosteal reaction? (Answer: Prostate and neuroblastoma [DMR p632].)",
            "How does malignant widening of the ligament differ? (Answer: It is irregular and extends up the side of the root [DMR p632].)",
            "What should be done with socket curettings? (Answer: Submit all of them for histology [DMR p631].)",
            "What is the prognosis? (Answer: Poor; death within a short time [TOM p343].)"
        ]
    },
    {
        "id": "om_m13_basal_cell_carcinoma",
        "title": "Basal Cell Carcinoma (Rodent Ulcer)",
        "badge": "Short Essay Model",
        "category": "Oral Medicine: Cysts and Tumors",
        "reading_time": "7 min read",
        "key_points": [
            "Arises from the basal layer of epidermis or the hair follicle (TOM p343).",
            "Ultraviolet radiation is the main cause (TOM p343).",
            "Middle third of the face; upper lip more than the lower (TOM p343).",
            "Never seen in the mouth unless it invades from skin (TOM p344).",
            "Mohs micrographic surgery suits the sclerosing type (TOM p344)."
        ],
        "clinical_pearl": "An ulcer on sun exposed facial skin that crusts, heals and breaks down again, with a smooth rolled edge, is a rodent ulcer (TOM p344).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definition",
                "content": """### Likely Questions
* **Short Answer (from the chapter's own question list, TOM p379):** Rodent ulcer.
* **Short Notes (5 Marks each, predicted):** (a) Clinical types of basal cell carcinoma; (b) Mohs micrographic surgery.
* **Brief Answers (2 Marks each, predicted):** (1) Why it is called rodent ulcer; (2) Origin; (3) Pearly opalescence; (4) Lip most involved.

### Formal Verbatim Definition
> **Origin:** "It arises from basal layer of epidermis or from the hair follicle." *(TOM p343)*

Synonyms: **basal cell epithelioma, rodent ulcer** *(TOM p343)*."""
            },
            {
                "title": "2. Etiology",
                "content": """* **Prolonged sunlight:** ultraviolet radiation appears to be the responsible factor *(TOM p343)*.
* **Others:** burn scars, ionizing radiation, and the general atrophy of aging skin *(TOM p343)*."""
            },
            {
                "title": "3. Types",
                "content": """### Clinical Types *(TOM p343-344)*
| Type | Features |
| :--- | :--- |
| **Nodular (noduloulcerative)** | Firm painless papule with central depression, umbilicated; pearly opalescent quality when pressed |
| **Pigmented** | Colonized by benign melanocytes; tan, brown, black, sometimes bluish |
| **Sclerosing (morpheaform)** | Mimics scar tissue; skin pale, atrophic, firm; margins poorly demarcated |
| **Superficial** | Skin of the trunk; multiple well demarcated erythematous scaly patches, sometimes mistaken for psoriasis |
| **Nevoid** | Associated with a syndrome |

### Histological Types *(TOM p343)*
| Type | Features |
| :--- | :--- |
| **Adenoid** | Mimics glandular formation |
| **Cystic** | Many cysts in the lesion |
| **Keratotic** | Parakeratotic cells and horn cysts; attempted hair structures like trichoepithelioma |
| **Solid or primordial** | Cells with little tendency to differentiate |"""
            },
            {
                "title": "4. Clinical Features",
                "content": """* **Age and sex:** middle aged or elderly, usually in the 4th decade; men much more than women, from greater exposure to the elements *(TOM p343)*.
* **Site:** exposed skin, **middle third of the face** and scalp; upper lip more than lower *(TOM p343)*.
* **Race:** blond people of fair complexion who live outdoors *(TOM p344)*.
* **Appearance:** small, slightly elevated papule that ulcerates, heals over, then breaks down to a crusted ulcer *(TOM p344)*.
* **Margin:** smooth **rolled border**, from tumor cells spreading laterally beneath the skin *(TOM p344)*.
* **Rodent ulcer:** untreated, it infiltrates deeply and may erode cartilage or bone, hence the name *(TOM p344)*.
* **Intraoral:** never, unless by invasion from a skin surface *(TOM p344)*.
* **Lymph nodes:** occasional metastasis *(TOM p344)*."""
            },
            {
                "title": "5. Diagnosis and Management",
                "content": """**Clinical:** rolled margin with an ulcer and destruction of facial skin. **Biopsy:** cell nests of usually well polarized cells, strongly suggestive of the basal cell layer *(TOM p344)*.

| Treatment (TOM p344) | Indication |
| :--- | :--- |
| **Simple surgical excision** | Small lesion, **less than 1 cm**; also laser ablation, electrodesiccation and curettage |
| **Radical excision and radiotherapy** | Extensive and aggressive lesion |
| **Mohs micrographic surgery** | Sclerosing lesion; frozen section shows whether tumor is left, and removal is repeated until the patient is free of disease |

An **electron beam** suits a tumor on or just under the skin such as basal cell carcinoma *(TOM p372)*."""
            },
            {
                "title": "6. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Upper lip = basal cell; lower lip = squamous cell** *(TOM p343, p336)*.
* **Pearly on pressure** is the nodular type *(TOM p344)*.

**Must-draw:** Face with the middle third shaded, and a section of a rodent ulcer with a rolled edge, crusted centre and basaloid nests. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Basal Cell versus Squamous Cell Carcinoma (TOM p336, p341-344)",
                "headers": ["Feature", "Basal cell carcinoma", "Squamous cell carcinoma"],
                "rows": [
                    ["Origin", "Basal layer or hair follicle", "Surface epithelium"],
                    ["Site", "Middle third of face, upper lip", "Tongue, lower lip"],
                    ["In the mouth", "Never arises there", "Commonest oral malignancy"],
                    ["Growth", "Slower", "Faster"],
                    ["Metastasis", "Occasional", "Cervical nodes commonly"],
                    ["Main cause", "Sunlight", "Tobacco"]
                ]
            }
        ],
        "must_draw": "Face with the middle third shaded and a section of a rodent ulcer: rolled edge, crusted centre, basaloid nests.",
        "viva_questions": [
            "What is a rodent ulcer? (Answer: Basal cell carcinoma, named for its invading and destructive infiltration [TOM p344].)",
            "From where does it arise? (Answer: Basal layer of epidermis or the hair follicle [TOM p343].)",
            "What is the main cause? (Answer: Prolonged exposure to sunlight, ultraviolet radiation [TOM p343].)",
            "Name the clinical types. (Answer: Nodular, pigmented, sclerosing, superficial and nevoid [TOM p343].)",
            "Name the histological types. (Answer: Adenoid, cystic, keratotic and solid [TOM p343].)",
            "Which site is typical? (Answer: Middle third of the face [TOM p343].)",
            "Which lip is affected more? (Answer: The upper lip [TOM p343].)",
            "Does it arise in the mouth? (Answer: Never, unless by invasion from skin [TOM p344].)",
            "Which type mimics a scar? (Answer: Sclerosing or morpheaform [TOM p343].)",
            "Which type may be mistaken for psoriasis? (Answer: Superficial [TOM p344].)",
            "What causes the rolled border? (Answer: Tumor cells spreading laterally beneath the skin [TOM p344].)",
            "When is simple excision enough? (Answer: Lesion under 1 cm in diameter [TOM p344].)",
            "What is Mohs surgery? (Answer: Excision with immediate frozen section, repeated until no tumor is left [TOM p344].)"
        ]
    },
    {
        "id": "om_m13_malignant_melanoma",
        "title": "Malignant Melanoma",
        "badge": "15-Mark Essay Model",
        "category": "Oral Medicine: Cysts and Tumors",
        "reading_time": "10 min read",
        "key_points": [
            "A neoplasm of epidermal melanocytes, among the most unpredictable and deadly in man (TOM p345).",
            "Four types: superficial spreading, nodular, lentigo maligna, acral lentiginous (TOM p345).",
            "Radial then vertical growth phase (TOM p345).",
            "Mouth: palate and maxillary gingiva, men, about 55 years, painless (TOM p346).",
            "Graded I to V by depth of invasion (TOM p346-347)."
        ],
        "clinical_pearl": "Focal pigmentation of the palate may precede oral melanoma by months to years. A dark patch that enlarges, ulcerates or bleeds needs a biopsy (TOM p346).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definition",
                "content": """### Likely Questions
* **Long Essay (from the chapter's own question list, TOM p379):** What is malignant melanoma? Write in detail about etiology, types, clinical features, radiological features, histological grading, and management of it.
* **Short Notes (5 Marks each, predicted):** (a) Growth phases of melanoma; (b) Oral melanoma; (c) Histological grading.
* **Brief Answers (2 Marks each, predicted):** (1) Amelanotic melanoma; (2) Pagetoid spread; (3) Commonest oral site; (4) Lentigo maligna.

### Formal Verbatim Definition
> **Malignant melanoma:** "It is a neoplasm of epidermal melanocytes. It is one of the biologically unpredictable and deadly of all human neoplasms." *(TOM p345; DMR p633 in the same sense)*

Synonym: **melanosarcoma** *(TOM p345)*."""
            },
            {
                "title": "2. Etiology and Growth Pattern",
                "content": """* **Sunlight:** very important in cutaneous melanoma; acute sun damage more than chronic *(TOM p345)*.
* **Genetic:** higher risk when a relative has a history of cancer *(TOM p345)*.
* **Others:** fair complexion, blistering sunburns, indoor occupation with outdoor recreation, dysplastic or congenital nevus *(TOM p345)*.

| Phase (TOM p345) | What happens |
| :--- | :--- |
| **Radial** | Several months to several years; melanocytes spread horizontally through the basal layer |
| **Vertical** | Larger, change in color, nodular, at times ulcerated; cells invade the underlying connective tissue |"""
            },
            {
                "title": "3. Types",
                "content": """| Type | Clinical features (TOM p345-346) |
| :--- | :--- |
| **Superficial spreading** | Most common cutaneous melanoma. 5th to 7th decade, males 2:1. Tan, brown, black or admixed lesion on sun exposed skin; face, head and neck, chest, abdomen, extremities. Begins as a pigmented macule; later an ulcerated, fungating, bleeding growth |
| **Nodular** | Head and neck of men. Pink through brown and blue to black; firm; erythematous border; rapid infiltration; ulcerates and bleeds; a sharply delineated nodule, later diffuse with hypo- and hyperpigmented foci |
| **Lentigo maligna** | Develops from lentigo maligna. Women more than men; exposed parts, **malar area**; pigmented macule with ill-defined margins; slow radial growth; invasion and metastasis frequent as it advances |
| **Acral lentiginous (mucosal lentiginous)** | Commonest melanoma in black people and **most common in the oral cavity**. Palms, soles, sublingual area and mucous membrane; dark macule with an irregular margin |

**Amelanotic melanoma** has no pigmentation *(TOM p345)*. DMR lists three types: superficial spreading, nodular and lentigo maligna *(p633)*."""
            },
            {
                "title": "4. Oral Manifestations",
                "content": """* Uncommon; men more than women; overall age 55, most between **40 and 70 years** *(TOM p346; DMR p633)*.
* **Site:** palate and maxillary gingiva or alveolar ridge, then buccal mucosa, mandibular mucosa, tongue, lips and floor of mouth *(TOM p346; DMR p633)*.
* **Preceding pigmentation:** focal, months to years before symptoms *(TOM p346)*.
* **Symptoms:** generally **painless** soft, dark brown or black mass with nodular or papillary surface *(TOM p346)*.
* **Appearance:** deeply pigmented, at times ulcerated and hemorrhagic, progressively larger *(TOM p346)*.
* **Signs:** extensive destruction of underlying bone, loose teeth, bleeding *(TOM p346)*.
* **Base:** minimum induration and **no rolled margins** *(TOM p346)*."""
            },
            {
                "title": "5. Radiology, Histology and Grading",
                "content": """**Radiographic features:** some look indistinguishable from osteomyelitis; a small radiolucency with irregular border may be seen; not specific *(TOM p346)*. Extensive bone destruction *(DMR p633)*.

**Histology** *(TOM p346)*

* Superficial spreading: melanocytes arranged in **pagetoid manner**.
* Nodular: large epithelioid melanocytes within the connective tissue; small ovoid and spindle cells.
* Lentigo maligna: more atypical melanocytes in the basal epithelial layer.

### Histological Grading *(TOM p346-347)*
| Grade | Depth of malignant cells |
| :--- | :--- |
| **I** | Confined within the epithelium |
| **II** | Papillary dermis |
| **III** | To the level of the reticular dermis |
| **IV** | Completely invaded the reticular dermis |
| **V** | Subcutaneous fat |"""
            },
            {
                "title": "6. Diagnosis and Management",
                "content": """* **Clinical diagnosis:** darkly pigmented lesion with ulceration *(TOM p346)*.
* **Surgical excision** with removal of regional lymph nodes *(TOM p347)*.
* **Others:** irradiation, immunotherapy and chemotherapy, alone or combined *(TOM p347; DMR p633)*.
* **Prognosis:** survival is very poor and is worse with metastasis *(TOM p347)*."""
            },
            {
                "title": "7. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Radial is sideways, vertical is down** *(TOM p345)*. The summary box prints "radical" for radial *(p347)*.
* **Skin: superficial spreading. Mouth: acral lentiginous** *(TOM p345)*.
* **No induration, no rolled edge**, unlike squamous cell carcinoma *(TOM p346)*.

**Must-draw:** Section of skin with grades I to V marked by depth, and arrows for the radial and vertical growth phases. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Four Types of Melanoma (TOM p345-346)",
                "headers": ["Type", "Who", "Where", "Look"],
                "rows": [
                    ["Superficial spreading", "Males 2:1, 5th-7th decade", "Sun exposed skin", "Tan to black macule"],
                    ["Nodular", "Men", "Head and neck", "Delineated nodule"],
                    ["Lentigo maligna", "Women", "Malar area", "Ill-defined macule"],
                    ["Acral lentiginous", "Black people", "Palms, soles, oral mucosa", "Dark irregular macule"]
                ]
            },
            {
                "title": "Oral Melanoma versus Squamous Cell Carcinoma (TOM p336, p346)",
                "headers": ["Feature", "Melanoma", "Squamous cell carcinoma"],
                "rows": [
                    ["Color", "Dark brown or black", "Red, white or mixed"],
                    ["Site", "Palate, maxillary gingiva", "Tongue, lower lip"],
                    ["Base", "Minimum induration", "Indurated"],
                    ["Margin", "No rolled margin", "Raised, everted"]
                ]
            }
        ],
        "must_draw": "Skin section with histological grades I to V by depth, and arrows for radial and vertical growth phases.",
        "viva_questions": [
            "Define malignant melanoma. (Answer: A neoplasm of epidermal melanocytes [TOM p345].)",
            "Name its four types. (Answer: Superficial spreading, nodular, lentigo maligna and acral lentiginous [TOM p345].)",
            "Which type is commonest on skin? (Answer: Superficial spreading [TOM p345].)",
            "Which type is commonest in the mouth? (Answer: Acral lentiginous [TOM p345].)",
            "What is the radial phase? (Answer: Horizontal spread through the basal layer over months to years [TOM p345].)",
            "What marks the vertical phase? (Answer: Increase in size, change in color, nodularity and invasion of connective tissue [TOM p345].)",
            "What is amelanotic melanoma? (Answer: A lesion devoid of pigmentation [TOM p345].)",
            "Where is lentigo maligna melanoma seen? (Answer: Malar area, more in women [TOM p345].)",
            "Which oral sites are favored? (Answer: Palate and maxillary gingiva or alveolar ridge [TOM p346].)",
            "Is oral melanoma painful? (Answer: Generally painless [TOM p346].)",
            "What does pagetoid refer to? (Answer: The arrangement of melanocytes in superficial spreading melanoma [TOM p346].)",
            "What is grade II? (Answer: Invasion into the papillary dermis [TOM p346].)",
            "What is grade V? (Answer: Extension into the subcutaneous fat [TOM p347].)",
            "Which bone disease does it mimic on film? (Answer: Osteomyelitis [TOM p346; DMR p633].)"
        ]
    },
    {
        "id": "om_m13_verrucous_spindle_carcinoma",
        "title": "Verrucous Carcinoma and Spindle Cell Carcinoma",
        "badge": "Short Essay Model",
        "category": "Oral Medicine: Cysts and Tumors",
        "reading_time": "9 min read",
        "key_points": [
            "Verrucous carcinoma: slow growing, low grade, Ackerman 1948, snuff dipper cancer (TOM p347).",
            "Buccal mucosa and gingiva of tobacco chewers, 60 to 70 years (TOM p347).",
            "White pebbly papillary surface with deep clefts; pushing margin (TOM p347-348).",
            "Nodes are enlarged from inflammation, not metastasis, so prognosis is very good (TOM p348).",
            "Spindle cell carcinoma: Lane tumor; often a recurrence after radiotherapy, called dedifferentiation (TOM p348)."
        ],
        "clinical_pearl": "Tender enlarged nodes beside a verrucous carcinoma are usually inflammatory. Hard non-tender nodes should make you doubt the diagnosis and think of squamous cell carcinoma (TOM p336, p348).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions
* **Short Answer (from the chapter's own question list, TOM p379):** Verrucous carcinoma.
* **Short Notes (5 Marks each, predicted):** (a) Ackerman's tumor; (b) Spindle cell carcinoma; (c) Verrucous carcinoma versus verrucous hyperplasia.
* **Brief Answers (2 Marks each, predicted):** (1) Dedifferentiation; (2) Pushing margin; (3) Synonyms of spindle cell carcinoma.

### Formal Verbatim Definitions
> **Verrucous carcinoma:** "It is a slow growing low-grade carcinoma." *(TOM p347)*

> **Spindle cell carcinoma:** "It is a variant of squamous cell carcinoma. There is proliferation of spindle cells believed to be arising from the surface epithelium." *(TOM p348)*"""
            },
            {
                "title": "2. Verrucous Carcinoma: Clinical Features",
                "content": """Synonyms: **snuff dipper cancer, Ackerman's tumor**. Reported by Ackerman in **1948** as a spit tobacco associated malignancy *(TOM p347)*.

| Feature | Detail |
| :--- | :--- |
| **Etiology** | Tobacco chewing; quid held in the buccal sulcus *(TOM p347)* |
| **Age and sex** | Mean 60 to 70 years; men more *(TOM p347)* |
| **Sites, body** | Larynx, external auditory meatus, lacrimal duct, skin, scrotum, penis, vulva, vagina, uterine cervix, perineum, leg, odontogenic cyst linings *(TOM p347)* |
| **Sites, mouth** | Buccal mucosa, gingiva or alveolar ridge *(TOM p347)* |
| **Symptoms** | Pain and difficulty in mastication *(TOM p347)* |
| **Surface** | Papillary and pebbly, sometimes under a white leukoplakic film; **rugae-like folds with deep clefts**; may be a warty fungating mass *(TOM p347)* |
| **Base, margin** | Broad; well-defined margin with a rim of slightly elevated normal mucosa *(TOM p347)* |
| **Color** | Usually white; may be erythematous or pink *(TOM p347)* |
| **Lymph nodes** | Often tender and enlarged, simulating metastasis, but usually **inflammatory** *(TOM p348)* |
| **Extent** | Mandibular lesions fix to the periosteum and gradually destroy the mandible *(TOM p348)* |
| **Progress** | Slow, chiefly exophytic, superficially invasive until late; low metastatic potential *(TOM p348)* |
| **Prognosis** | Very good; metastasis absent or late *(TOM p348)* |"""
            },
            {
                "title": "3. Verrucous Carcinoma: Diagnosis and Management",
                "content": """* **Clinical:** verrucous papillary surface with clefts, at the place where tobacco is kept *(TOM p348)*.
* **Biopsy:** marked epithelial proliferation, **parakeratin plugging and pushing margin** *(TOM p348)*.
* **Toluidine blue** to know the malignant potential *(TOM p348)*.

| Differential diagnosis (TOM p348) | Point of difference |
| :--- | :--- |
| **Verrucous hyperplasia** | Folds extend **above** the surrounding mucosa; in carcinoma they invade **below** it |
| **Chronic hyperplastic candidiasis** | Epithelial hyperplasia is less extensive, without the cleft-like spaces between heaped up epithelium |
| **Well-differentiated squamous cell carcinoma** | Extensive lymph node metastasis; histopathology confirms |

**Management:** excision radical enough to remove the entire lesion *(TOM p348)*."""
            },
            {
                "title": "4. Spindle Cell Carcinoma",
                "content": """Synonyms: **Lane tumor, polypoid squamous cell carcinoma, carcinosarcoma**. Chiefly respiratory and alimentary tracts. Many cases are a recurrence after radiotherapy of squamous cell carcinoma, a phenomenon called **dedifferentiation** *(TOM p348)*.

* **Age and sex:** males, mean 57 years.
* **Site:** lower lip, tongue, alveolar ridge or gingiva.
* **Symptoms:** swelling, pain, non-healing ulcer.
* **Appearance:** polypoid, exophytic or endophytic; fleshy.
* **Progress:** rapid; diagnosed at a later stage.
* **Biopsy:** proliferation and **dropping off** of basal cells to spindle cells *(TOM p349)*.
* **Management:** radical surgery with or without radical neck dissection; radiotherapy in some cases *(TOM p349)*."""
            },
            {
                "title": "5. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Verrucous pushes, squamous infiltrates** *(TOM p348)*.
* **Dropping off** is used twice in this chapter: basal cells in spindle cell carcinoma *(p349)* and cells from collagen in alveolar rhabdomyosarcoma *(p359)*.

**Must-draw:** Verrucous hyperplasia above the mucosal level beside verrucous carcinoma with folds pushing below it, and a polypoid spindle cell growth. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Verrucous Carcinoma versus Squamous Cell Carcinoma (TOM p336, p347-348)",
                "headers": ["Feature", "Verrucous carcinoma", "Squamous cell carcinoma"],
                "rows": [
                    ["Growth", "Slow, exophytic", "Faster, invasive"],
                    ["Surface", "White, pebbly folds with clefts", "Red or mixed, ulcerated"],
                    ["Margin", "Pushing, well defined", "Infiltrating, indurated"],
                    ["Nodes", "Inflammatory", "Metastatic"],
                    ["Prognosis", "Very good", "Fatal if untreated"]
                ]
            },
            {
                "title": "Verrucous Hyperplasia versus Verrucous Carcinoma (TOM p348)",
                "headers": ["Feature", "Hyperplasia", "Carcinoma"],
                "rows": [
                    ["Folds", "Above the surrounding mucosa", "Below the surrounding mucosa"],
                    ["Connective tissue", "Not invaded", "Invaded by the folds"]
                ]
            }
        ],
        "must_draw": "Verrucous hyperplasia above the mucosal level beside verrucous carcinoma pushing below it, and a polypoid spindle cell growth.",
        "viva_questions": [
            "Who reported verrucous carcinoma, and when? (Answer: Ackerman in 1948 [TOM p347].)",
            "Give two synonyms. (Answer: Snuff dipper cancer and Ackerman's tumor [TOM p347].)",
            "Which oral sites are affected? (Answer: Buccal mucosa and gingiva or alveolar ridge [TOM p347].)",
            "Describe the surface. (Answer: Papillary, pebbly, rugae-like folds with deep clefts, usually white [TOM p347].)",
            "What are the enlarged nodes due to? (Answer: Usually inflammation [TOM p348].)",
            "Why is the prognosis good? (Answer: Metastasis is absent or late [TOM p348].)",
            "What does biopsy show? (Answer: Epithelial proliferation, parakeratin plugging and a pushing margin [TOM p348].)",
            "How does verrucous hyperplasia differ? (Answer: Its folds lie above the surrounding mucosa [TOM p348].)",
            "How is it treated? (Answer: Excision radical enough to remove the entire lesion [TOM p348].)",
            "Give three synonyms of spindle cell carcinoma. (Answer: Lane tumor, polypoid squamous cell carcinoma and carcinosarcoma [TOM p348].)",
            "What is dedifferentiation? (Answer: Spindle cell carcinoma developing as a recurrence after radiotherapy of squamous cell carcinoma [TOM p348].)",
            "Mean age of spindle cell carcinoma? (Answer: 57 years [TOM p348].)",
            "What does its biopsy show? (Answer: Dropping off of basal cells to spindle cells [TOM p349].)"
        ]
    },
    {
        "id": "om_m13_adenoid_transitional_nasopharyngeal",
        "title": "Adenoid Squamous, Transitional Cell, Nasopharyngeal and Multicentric Carcinoma",
        "badge": "Short Essay Model",
        "category": "Oral Medicine: Cysts and Tumors",
        "reading_time": "8 min read",
        "key_points": [
            "Adenoid squamous cell carcinoma or adenoacanthoma: vermilion of the lower lip, good prognosis (TOM p349).",
            "Transitional cell carcinoma: tonsil, base of tongue and nasopharynx; hidden primary, early death (TOM p344-345).",
            "Nasopharyngeal carcinoma: Epstein-Barr virus and salt fish with N-nitrosamines (TOM p349).",
            "Its first sign is an enlarged firm to hard cervical node (TOM p349).",
            "Multiple primaries occur in about 10 percent of oral cancer patients (TOM p349)."
        ],
        "clinical_pearl": "An adult with a hard neck node and hearing loss should have the nasopharynx examined: the primary there is small and hard to see (TOM p349).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions (Predicted)
* **Long Essay (15 Marks):** Enumerate the uncommon carcinomas of the oral and pharyngeal region and describe nasopharyngeal carcinoma.
* **Short Notes (5 Marks each):** (a) Adenoid squamous cell carcinoma; (b) Transitional cell carcinoma; (c) Nasopharyngeal carcinoma; (d) Multicentric oral carcinoma.
* **Brief Answers (2 Marks each):** (1) Causes of nasopharyngeal carcinoma; (2) Origin of adenoacanthoma; (3) Presenting signs of nasopharyngeal carcinoma.

### Formal Verbatim Definitions
> **Adenoid squamous cell carcinoma:** "It arises from pilosebaceous structures or senile keratosis with acantholysis." *(TOM p349)*

> **Nasopharyngeal carcinoma:** "It is tumor which arises from lining epithelium of lymphoid tissue rich nasopharynx." *(TOM p349)*"""
            },
            {
                "title": "2. Adenoid Squamous Cell Carcinoma",
                "content": """Synonym: **adenoacanthoma** *(TOM p349)*.

* **Age and sex:** females more; 20 to 50 years and older.
* **Site:** lip, also head and neck; lower lip more than upper, on the **vermilion border**.
* **Appearance:** elevated nodules that may crust and scale; usually no surface ulceration; sometimes elevated or rolled borders.
* **Biopsy:** solid and tubular ductal structures lined by cuboidal cells, often enclosing acantholytic or dyskeratotic cells.
* **Management:** surgical excision. **Prognosis:** good; metastasis rare."""
            },
            {
                "title": "3. Transitional Cell Carcinoma",
                "content": """* **Origin:** chiefly tonsil, base of the tongue and nasopharynx, due to the stratified epithelium there. Extremely malignant, rapid course, wide metastasis and very early death *(TOM p344)*.
* **Age:** mean 44 years *(TOM p344)*.
* **Symptoms:** sore throat, nasal obstruction, defective hearing or ear pain, headache, dysphagia, epistaxis, ocular symptoms *(TOM p344)*.
* **Primary lesion:** very small, often completely hidden, slightly elevated; may be ulcerated with a granular eroded surface *(TOM p345)*.
* **Advanced:** rapid growth, indurated base; sometimes exophytic or fungating *(TOM p345)*.
* **Nodes:** swelling of a regional node is the most common occurrence *(TOM p345)*.
* **Biopsy:** solid sheets, cords and nests; moderately large round or polyhedral cells, lightly basophilic cytoplasm, indistinct outlines, large nuclei, mitoses *(TOM p345)*.
* **Management:** X-ray radiation is the most commonly accepted treatment *(TOM p345)*."""
            },
            {
                "title": "4. Nasopharyngeal Carcinoma",
                "content": """* **Causes:** environmental factors, **Epstein-Barr virus**, vitamin C deficient diet, and salt-fish containing the carcinogen **N-nitrosamines** *(TOM p349)*.
* **Age and sex:** older age group; men more than women.
* **Onset:** small lesion, difficult to detect.
* **Symptoms:** serous otitis media, otalgia and hearing loss from obstruction of the eustachian tube; nasal obstruction; pharyngeal pain; neurological symptoms if the brain is involved.
* **First sign:** firm to hard, enlarged cervical lymph nodes.
* **Biopsy:** squamous cell carcinoma, differentiated non-keratinizing carcinoma, or undifferentiated non-keratinizing carcinoma.
* **Management:** inaccessible, so more often treated with **radiotherapy** *(TOM p349)*."""
            },
            {
                "title": "5. Multicentric Oral Carcinoma",
                "content": """Multiple primary tumors occur in about **10 percent** of patients with oral cancer, usually **alcoholics and heavy smokers**, because the whole mucosa is abnormal for long periods before cancer develops. The commonest finding is an area of **atrophy**, either adjacent to a carcinoma or randomly distributed *(TOM p349)*. This is the clinical result of field cancerization *(TOM p337)*."""
            },
            {
                "title": "6. High-Yield Viva Pearls & Must-Draw",
                "content": """* **EBV** links nasopharyngeal carcinoma, Burkitt's lymphoma and infectious mononucleosis *(TOM p363)*.
* **Hidden primary, visible node:** transitional cell and nasopharyngeal carcinoma *(TOM p345, p349)*.

**Must-draw:** Sagittal head marking nasopharynx, tonsil and base of the tongue, the blocked eustachian tube and the cervical node. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Four Less Common Carcinomas (TOM p344-345, p349)",
                "headers": ["Carcinoma", "Who", "Where", "Treatment"],
                "rows": [
                    ["Adenoid squamous", "Females 20-50 and older", "Lower lip vermilion", "Surgical excision"],
                    ["Transitional cell", "Mean 44 years", "Tonsil, tongue base, nasopharynx", "Radiation"],
                    ["Nasopharyngeal", "Older men", "Nasopharynx", "Radiotherapy"],
                    ["Multicentric", "Alcoholics, heavy smokers", "Whole oral mucosa", "Not stated"]
                ]
            }
        ],
        "must_draw": "Sagittal head: nasopharynx, tonsil and base of tongue, blocked eustachian tube, cervical node.",
        "viva_questions": [
            "What is adenoacanthoma? (Answer: Adenoid squamous cell carcinoma [TOM p349].)",
            "What does it arise from? (Answer: Pilosebaceous structures or senile keratosis with acantholysis [TOM p349].)",
            "Where is it commonest? (Answer: Vermilion border of the lower lip [TOM p349].)",
            "What does its biopsy show? (Answer: Solid and tubular ductal structures lined by cuboidal cells with acantholytic cells [TOM p349].)",
            "Where does transitional cell carcinoma arise? (Answer: Tonsil, base of the tongue and nasopharynx [TOM p344].)",
            "What is its mean age? (Answer: 44 years [TOM p344].)",
            "Why is the primary missed? (Answer: It is very small and often completely hidden [TOM p345].)",
            "How is it treated? (Answer: X-ray radiation [TOM p345].)",
            "Which virus causes nasopharyngeal carcinoma? (Answer: Epstein-Barr virus [TOM p349].)",
            "Which food is linked with it? (Answer: Salt-fish containing N-nitrosamines [TOM p349].)",
            "Why is there hearing loss? (Answer: Obstruction of the eustachian tube [TOM p349].)",
            "What is the first sign? (Answer: Firm to hard enlarged cervical lymph nodes [TOM p349].)",
            "How often are oral cancers multiple? (Answer: About 10 percent of patients [TOM p349].)"
        ]
    },
    {
        "id": "om_m13_fibrosarcoma_soft_tissue",
        "title": "Fibrosarcoma, Malignant Fibrous Histiocytoma, Synovial Sarcoma and Liposarcoma",
        "badge": "Short Essay Model",
        "category": "Oral Medicine: Cysts and Tumors",
        "reading_time": "12 min read",
        "key_points": [
            "Fibrosarcoma arises from periosteal tissue or after therapeutic radiation; mandible more than maxilla (TOM p349).",
            "It elongates through the marrow, causes saucer erosion and floating teeth (TOM p350; DMR p633).",
            "Malignant fibrous histiocytoma: storiform or pinwheel pattern, six types (TOM p351).",
            "Synovial sarcoma: young adults, mean 19 years, biphasic pattern (TOM p351).",
            "Liposarcoma: cheek, then tongue; soft yellow growth (TOM p352)."
        ],
        "clinical_pearl": "The film underestimates fibrosarcoma: its infiltrative border runs along the marrow, so the true extent is larger than it looks (DMR p633).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions
* **Short Answer (from the chapter's own question list, TOM p379):** Fibrosarcoma.
* **Long Essay (15 Marks, predicted):** Describe the clinical and radiographic features and differential diagnosis of fibrosarcoma of the jaws.
* **Short Notes (5 Marks each, predicted):** (a) Malignant fibrous histiocytoma; (b) Synovial sarcoma; (c) Liposarcoma.
* **Brief Answers (2 Marks each, predicted):** (1) Storiform pattern; (2) Biphasic pattern; (3) Saucer-shaped depression.

### Formal Verbatim Definitions
> **Fibrosarcoma:** "It is malignant neoplasm composed of malignant fibroblast that produces collagen and elastin." *(TOM p349)*

> **Fibrosarcoma:** "This is a neoplasm composed of malignant fibroblasts that produce collagen and elastin." *(DMR p633)*

> **Histiocytoma:** "Neoplasm that exhibits both histiocytic and fibrocytic features are referred to as histiocytomas." *(TOM p351)*

> **Liposarcoma:** "It is extremely uncommon malignant tumor of head and neck region." *(TOM p352)*"""
            },
            {
                "title": "2. Fibrosarcoma: Clinical Features",
                "content": """| Feature | Oral medicine textbook | Radiology textbook |
| :--- | :--- | :--- |
| **Origin** | Periosteal tissue; secondary to therapeutic radiation; one of the most common soft tissue sarcomas *(TOM p349)* | Periosteal, endosteal, or secondary to therapeutic radiation *(DMR p633)* |
| **Age and sex** | Any age, mean **50 years, male** predominance *(TOM p349)* | **Equal** in both sexes, **fourth decade** *(DMR p633)* |
| **Site** | Cheek, maxillary sinus, pharynx, palate, lip, periosteum; mandible more than maxilla *(TOM p349)* | Mandible, premolar-molar region *(DMR p633)* |
| **Symptoms** | Fleshy bulky mass; pain, loose teeth *(TOM p349)* | Painful slow to rapidly enlarging mass within bone *(DMR p633)* |
| **Special signs** | Trismus from the TMJ and paramandibular muscles; sensory neural change if a peripheral nerve is involved *(TOM p349)* | The same; displaced mobile teeth; erythematous or ulcerated mucosa *(DMR p633)* |
| **Growth** | At first like a benign fibrous outgrowth, then rapid; ulceration, hemorrhage, secondary infection, sometimes fracture *(TOM p350)* | Bulky when it leaves the bone; fracture if large *(DMR p633)* |

Maxillary lesions are destructive and invade the antrum. The tumor tends to penetrate the cortex and spread along the periosteum *(TOM p350)*."""
            },
            {
                "title": "3. Fibrosarcoma: Radiology, Diagnosis and Management",
                "content": """**Radiographic features**

* Destructive lesion that may simulate osteolytic osteosarcoma *(TOM p350)*. Ill-defined, ragged, non-corticated, no capsule *(TOM p350; DMR p633)*.
* **Elongated** along the marrow space *(TOM p350; DMR p633)*. Sclerosis may occur in adjacent normal bone; residual or reactive bone if not overly aggressive *(DMR p633)*.
* Soft tissue lesion beside bone: **saucer-like depression** or invasion like squamous cell carcinoma *(TOM p350)*. From the periosteum: smooth pressure resorption *(TOM p350)*.
* **Teeth:** displaced, floating; lamina dura and follicular cortices lost; periodontal space widened *(TOM p350)*. No resorption of the tooth *(DMR p634)*.
* **Lost structures:** inferior border and posterior wall of the maxillary sinus, nasal floor, inferior border of the mandible, neurovascular canal *(TOM p350)*.
* **Periosteal reaction** uncommon; if the periosteum is disrupted, Codman's triangle or sunray spiculation *(DMR p634)*.

**Histology:** proliferating fibroblasts, collagen and reticular fibers; prominent mitoses in poorly differentiated tumors *(TOM p350)*.

| Differential diagnosis | Point |
| :--- | :--- |
| **Metastatic carcinoma** | History of primary; usually no jaw enlargement *(TOM p350)*. DMR gives the same for multiple myeloma and intraosseous carcinoma *(p634)* |
| **Osteosarcoma** | Typical sunray appearance *(TOM p350; DMR p634)* |
| **Liposarcoma** | Very rare in jaws *(TOM p350)* |
| **Neurogenic sarcoma** | Difficult to differentiate *(TOM p350)* |
| **Peripheral invasive squamous cell carcinoma** | Ulcerative surface clinically obvious *(DMR p634)* |
| **Infected odontogenic cyst, chondrosarcoma, Ewing's sarcoma** | Listed without detail *(DMR p634)* |

**Management:** radical surgical excision *(TOM p350)*; surgery with radiation and/or chemotherapy *(DMR p634)*."""
            },
            {
                "title": "4. Malignant Fibrous Histiocytoma",
                "content": """Synonym: **malignant fibroxanthoma**; one of the most common soft tissue sarcomas *(TOM p351)*.

* **Types:** giant cell, inflammatory, myxoid, storiform, pleomorphic, angiomatoid *(TOM p351; DMR p634)*.
* **Who:** adults, slight male predilection *(TOM p351)*; adult males *(DMR p634)*.
* **Site:** paranasal sinuses or centrally in the jaw; also oral cavity and lateral neck. Indurated swelling *(TOM p351)*.
* **Metastasis:** nearly one fourth of cases *(TOM p351)*; "usually metastasizes" *(DMR p634)*.
* **Film:** unilocular or multilocular radiolucency, ill-defined *(TOM p351; DMR p634)*.
* **Histology:** spindle cells in fascicles with a **pinwheel or storiform** pattern; deep tumors hold epithelioid histiocytes and spindle fibroblasts; hyperchromatism, pleomorphism, atypical mitoses, multinucleated cells with angulated borders *(TOM p351)*.
* **Management:** surgical excision or radiation; 5 year survival 20 to 60 percent *(TOM p351)*; excision followed by radiation *(DMR p634)*."""
            },
            {
                "title": "5. Synovial Sarcoma and Liposarcoma",
                "content": """### Synovial Sarcoma *(TOM p351)*
* From articular or para-articular sites, bursae or tendon sheath; rare in head and neck.
* Young adults, mean **19 years**, slight male predilection; cheek, tongue, floor of mouth, soft palate.
* Painless deep seated swelling; difficulty in breathing or swallowing.
* **Biphasic** pattern: cleft-like or slit-like spaces lined by cuboidal epithelial-like cells, with PAS positive mucoid material, and fibrosarcoma-like proliferation.
* Early radical resection; adjunct radiotherapy; poor prognosis as it has often metastasized.

### Liposarcoma *(TOM p352)*
* Over 40 years, males 2:1. Thigh, retroperitoneum, inguinal region; in the mouth, **cheek** then tongue.
* Slow, silent, submucosal or deep; firm, resilient, sometimes lobulated; normal or **yellow** color; pain in advanced cases.
* **Histology:** myxoid, round cell, adult and pleomorphic types; fat cells and lipoblasts in varying differentiation.
* Surgical excision with or without radiation."""
            },
            {
                "title": "6. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Pinwheel = histiocytoma; biphasic = synovial sarcoma; lipoblast = liposarcoma** *(TOM p351-352)*.
* **Fibrosarcoma may follow radiotherapy** *(TOM p349)*.

**Must-draw:** Elongated ragged fibrosarcoma in the mandible with floating teeth, a saucer depression from a soft tissue lesion, the storiform pattern and the biphasic pattern. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Four Soft Tissue Sarcomas (TOM p349-352)",
                "headers": ["Tumor", "Age and sex", "Oral site", "Histology"],
                "rows": [
                    ["Fibrosarcoma", "Mean 50, males", "Cheek, sinus, palate, mandible", "Fibroblasts, collagen"],
                    ["Malignant fibrous histiocytoma", "Adults, slight male", "Paranasal sinuses, jaw", "Storiform, pinwheel"],
                    ["Synovial sarcoma", "Mean 19, slight male", "Cheek, tongue, floor, soft palate", "Biphasic clefts"],
                    ["Liposarcoma", "Over 40, males 2:1", "Cheek, tongue", "Lipoblasts"]
                ]
            },
            {
                "title": "Fibrosarcoma versus Osteosarcoma (TOM p349-355; DMR p633-636)",
                "headers": ["Feature", "Fibrosarcoma", "Osteosarcoma"],
                "rows": [
                    ["Bone formation", "None by tumor", "Osteoid by malignant stroma"],
                    ["Periosteal reaction", "Uncommon", "Sunray, Codman's triangle"],
                    ["Shape", "Elongated along the marrow", "Unicentric"]
                ]
            }
        ],
        "must_draw": "Elongated ragged fibrosarcoma with floating teeth, saucer depression, storiform pattern and biphasic pattern.",
        "viva_questions": [
            "What do the cells of fibrosarcoma produce? (Answer: Collagen and elastin [TOM p349].)",
            "How may it arise secondarily? (Answer: In tissue that has received therapeutic radiation [TOM p349].)",
            "How do the books differ on its age and sex? (Answer: TOM mean 50 years with male predominance; DMR fourth decade, equal sexes [TOM p349; DMR p633].)",
            "Why is there trismus? (Answer: Involvement of the TMJ and paramandibular musculature [TOM p349].)",
            "What shape does it take in bone? (Answer: Elongated, through the marrow space [DMR p633].)",
            "What is the saucer-like depression? (Answer: Erosion of bone by an adjacent soft tissue lesion [TOM p350].)",
            "Does it resorb the tooth? (Answer: No [DMR p634].)",
            "Name the types of malignant fibrous histiocytoma. (Answer: Giant cell, inflammatory, myxoid, storiform, pleomorphic and angiomatoid [TOM p351].)",
            "What is a storiform pattern? (Answer: Spindle cells in fascicles like a pinwheel [TOM p351].)",
            "Its 5 year survival? (Answer: 20 to 60 percent [TOM p351].)",
            "Mean age of synovial sarcoma? (Answer: 19 years [TOM p351].)",
            "What is its biphasic pattern? (Answer: Slit-like spaces lined by cuboidal cells with fibrosarcoma-like proliferation [TOM p351].)",
            "Which oral site is commonest for liposarcoma? (Answer: Cheek, then tongue [TOM p352].)",
            "What color is it? (Answer: Normal or yellow [TOM p352].)"
        ]
    },
    {
        "id": "om_m13_chondrosarcoma",
        "title": "Chondrosarcoma and Mesenchymal Chondrosarcoma",
        "badge": "15-Mark Essay Model",
        "category": "Oral Medicine: Cysts and Tumors",
        "reading_time": "11 min read",
        "key_points": [
            "Primary arises directly from cartilage; secondary from a benign cartilaginous tumor (TOM p352; DMR p634).",
            "Slow growing; may look benign and delay the diagnosis (TOM p352; DMR p635).",
            "Flocculent or snow-like calcification, speckled, soap bubble, ground glass or sunray (TOM p352-353).",
            "Spreads by blood; lung is the common site (TOM p352).",
            "Mesenchymal type: 10 to 30 years, maxilla, poor prognosis (TOM p353-354)."
        ],
        "clinical_pearl": "Widened periodontal ligament space beside a ground glass lesion points to chondrosarcoma. Fibrous dysplasia thins that space (TOM p353; DMR p635).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions
* **Short Answer (from the chapter's own question list, TOM p379):** Chondrosarcoma.
* **Long Essay (15 Marks, predicted):** Describe the clinical features, radiographic features and differential diagnosis of chondrosarcoma of the jaws.
* **Short Notes (5 Marks each, predicted):** (a) Mesenchymal chondrosarcoma; (b) Radiographic appearances of chondrosarcoma; (c) Chondrosarcoma versus fibrous dysplasia.
* **Brief Answers (2 Marks each, predicted):** (1) Flocculent; (2) Primary and secondary types; (3) Site of metastasis.

### Formal Verbatim Definitions
> **Chondrosarcoma:** "This is a malignant tumor of cartilaginous origin." *(DMR p634)*

> **Chondrosarcoma:** "It develops from natural cartilage or a benign cartilaginous tumor." *(TOM p352)*

> **Mesenchymal chondrosarcoma:** "This is aggressive form of chondrosarcoma showing biphasic histopathological pattern." *(TOM p353)*

Synonym: **chondrogenic sarcoma**. Most arise in bone, either centrally (medullary cavity) or peripherally from the cartilage cap of an osteochondroma *(TOM p352, printed "cup")*."""
            },
            {
                "title": "2. Types",
                "content": """* **Primary:** directly from cartilage. **Secondary:** within a pre-existing benign cartilaginous tumor *(TOM p352; DMR p634)*.
* **Craniofacial histologic subtypes:** clear cell, dedifferentiated, myxoid and mesenchymal *(DMR p634)*.
* **Histological grades:** I, II and III *(TOM p353)*."""
            },
            {
                "title": "3. Clinical Features",
                "content": """| Feature | Oral medicine textbook | Radiology textbook |
| :--- | :--- | :--- |
| **Age** | 3rd to 6th decades; **secondary** type occurs earlier *(TOM p352)* | Any age; **primary** type in the younger group *(DMR p634)* |
| **Sex** | Male to female **2:1** *(TOM p352)* | **Equal** *(DMR p634)* |
| **Maxilla** | Anterior alveolar process *(TOM p352)* | Anterior region; equal frequency with the mandible *(DMR p634)* |
| **Mandible** | Angle; alveolar ridge of the premolar-molar region *(TOM p352)* | Coronoid, condylar head and neck, occasionally the symphysis *(DMR p634)* |

* **Course:** slow growing and less malignant; painless at first with facial asymmetry, later bony hard and painful; headache *(TOM p352)*.
* **Teeth:** resorbed, loosened, exfoliated; hemorrhage from the necks of the teeth *(TOM p352)*.
* **Other signs:** sensory nerve deficit, proptosis, visual disturbances *(TOM p352; DMR p634)*. Through the cortex it is a tender, smooth, firm mass.
* **Surface:** normal mucosa early; later ulcerated and necrotic if traumatized *(TOM p352)*.
* **TMJ:** trismus and abnormal joint function *(TOM p352; DMR p634)*.
* **Metastasis:** vascular; cells extend along the inside of venules without adhering to the wall; **lung** is common *(TOM p352)*."""
            },
            {
                "title": "4. Radiographic Features",
                "content": """**Margins, both statements kept:** TOM, lytic lesion with **poorly defined** borders *(p352)*. DMR, usually **well-defined and corticated**, sometimes merging with bone; some aggressive lesions are infiltrative *(p634-635)*. Shape is round, ovoid or lobulated in both.

| Sign | Meaning |
| :--- | :--- |
| **Sclerotic or mixed density** | Calcification of neoplastic tissue *(TOM p352)* |
| **Flocculent, snow-like** | Central radiopaque structure *(TOM p352; DMR p635)* |
| **Speckled** | Central radiolucent nidus, probably cartilage, surrounded by calcification *(TOM p353; DMR p635)* |
| **Soap bubble** | Large lobules of cartilage *(TOM p352)* |
| **Ground glass, granular** | Diffuse calcification superimposed on bone *(TOM p353; DMR p635)* |
| **Moth eaten** | Alternates with islands of unaffected residual bone *(DMR p635)* |
| **Sunray, hair-on-end** | Peripheral periosteal bone perpendicular to the cortex, occasional *(TOM p353; DMR p634)* |

**Effects**

* **Teeth:** band-like widening of the periodontal ligament space, displacement, root resorption *(TOM p353; DMR p635)*.
* **Mandible:** inferior border or alveolar process grossly expanded, **cortex maintained** *(TOM p353; DMR p635)*.
* **Maxilla:** pushes sinus or nasal walls; impinges on the infratemporal fossa *(TOM p353)*.
* **Condyle:** expansion with remodeling of the fossa and eminence *(TOM p353)*; the fossa may erode *(DMR p635)*.
* **Articular disc region:** widened joint space, remodeled condylar neck *(TOM p353)*.
* **3D CT** shows the lesion very clearly *(TOM p353)*."""
            },
            {
                "title": "5. Diagnosis, Differential Diagnosis and Management",
                "content": """**Biopsy:** hyaline cartilage, more cells with plump nuclei *(TOM p353)*.

| Condition | How it differs |
| :--- | :--- |
| **Osteosarcoma** | Lacks the typical calcification of chondrosarcoma *(TOM p353; DMR p635)* |
| **Fibrous dysplasia** | Better defined periphery; periodontal ligament space normal or thin; its opacity is abnormal bone, not calcification *(TOM p353; DMR p635)* |

Its benign look misleads and delays the diagnosis, endangering the patient's life *(DMR p635)*.

**Management:** surgery is the only treatment of choice; complete resection to avoid recurrence *(TOM p353)*. TOM states "there is 5 years survival rate" without a figure."""
            },
            {
                "title": "6. Mesenchymal Chondrosarcoma",
                "content": """* Aggressive and biphasic; metastasizes to **unusual locations after a long period**. Most arise in bone, an appreciable number in soft tissue *(TOM p353)*.
* **Age:** 10 to 30 years *(TOM p353)*.
* **Site:** maxilla, skull, mandible, ribs; tubular bones and pelvis *(TOM p353; DMR p635)*.
* **Signs:** pain from nerve compression, swelling, pathological fracture *(TOM p353)*.
* **Film:** same as chondrosarcoma *(TOM p353; DMR p635)*.
* **Biopsy:** sheets of small, round or ovoid undifferentiated cells with small islands of well-differentiated cartilage, often calcified, and metaplastic bone *(TOM p353)*.
* **Management:** excision with wide margin; prognosis poor, most die of metastasis *(TOM p354; DMR p635)*."""
            },
            {
                "title": "7. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Flocculent = snow** *(TOM p352)*.
* **Expands more than it destroys**, unlike most malignancies *(DMR p635)*.
* **Chondrosarcoma in one line:** an adult of 30 to 60, slightly more often male, most often the anterior maxilla, with an ill-defined margin (extra).

**Must-draw:** Condylar chondrosarcoma with flocculent snow and a remodeled fossa, a speckled focus with a lucent nidus, and band-like ligament widening. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Chondrosarcoma versus Osteosarcoma versus Fibrous Dysplasia (TOM p352-356; DMR p634-639)",
                "headers": ["Feature", "Chondrosarcoma", "Osteosarcoma", "Fibrous dysplasia"],
                "rows": [
                    ["Growth", "Slow", "Rapid", "Not discussed here"],
                    ["Radiopacity", "Flocculent calcification", "Tumor bone, sunray", "Abnormal bone, uniform"],
                    ["Periodontal space", "Band-like widening", "Symmetrical widening", "Normal or thin"],
                    ["Periphery", "Defined or ill-defined", "Ill-defined", "Better defined"]
                ]
            },
            {
                "title": "Conventional versus Mesenchymal Chondrosarcoma (TOM p352-354)",
                "headers": ["Feature", "Conventional", "Mesenchymal"],
                "rows": [
                    ["Age", "3rd to 6th decades", "10 to 30 years"],
                    ["Behaviour", "Slow, less malignant", "Aggressive"],
                    ["Histology", "Hyaline cartilage, plump nuclei", "Small round cells with cartilage islands"],
                    ["Metastasis", "Lung", "Unusual sites, late"]
                ]
            }
        ],
        "must_draw": "Condylar chondrosarcoma with flocculent snow and remodeled fossa, speckled focus with lucent nidus, band-like periodontal ligament widening.",
        "viva_questions": [
            "What is chondrogenic sarcoma? (Answer: Chondrosarcoma [TOM p352].)",
            "What are primary and secondary types? (Answer: Directly from cartilage, and within a pre-existing benign cartilaginous tumor [TOM p352].)",
            "Name the four craniofacial subtypes. (Answer: Clear cell, dedifferentiated, myxoid and mesenchymal [DMR p634].)",
            "What does flocculent mean? (Answer: Snow-like radiopaque features [TOM p352].)",
            "What is the speckled appearance? (Answer: Calcification around a central radiolucent cartilage nidus [TOM p353].)",
            "What gives the soap bubble look? (Answer: Large lobules of cartilage [TOM p352].)",
            "How does it affect the periodontal ligament? (Answer: Band-like widening [TOM p353].)",
            "How does fibrous dysplasia differ there? (Answer: The space is normal or thin [DMR p635].)",
            "What happens in condylar lesions? (Answer: The condyle expands and the fossa and eminence remodel [TOM p353].)",
            "Where does it metastasize? (Answer: Lung, by vascular channels [TOM p352].)",
            "How do the books differ on sex ratio? (Answer: TOM males 2:1; DMR equal [TOM p352; DMR p634].)",
            "Treatment of choice? (Answer: Complete surgical resection [TOM p353].)",
            "Who gets the mesenchymal type? (Answer: Ages 10 to 30 years, commonly the maxilla [TOM p353].)",
            "Describe its histology. (Answer: Small undifferentiated cells with islands of well-differentiated cartilage [TOM p353].)"
        ]
    },
    {
        "id": "om_m13_osteosarcoma",
        "title": "Osteosarcoma (Osteogenic Sarcoma)",
        "badge": "15-Mark Essay Model",
        "category": "Oral Medicine: Cysts and Tumors",
        "reading_time": "15 min read",
        "key_points": [
            "The most common malignant tumor originating within bone; osteoid is produced directly by malignant stroma (TOM p354; DMR p635).",
            "Jaw lesions are 7 percent of all osteosarcomas; mean age in the jaws 33 years, males (TOM p354).",
            "Earliest film sign: symmetrical widening of the periodontal ligament space (TOM p354; DMR p636).",
            "Sunray spicules, Codman's triangle and rarely onion peel (TOM p355).",
            "Serum alkaline phosphatase is raised; doubling time is 32 days (TOM p354, p356)."
        ],
        "clinical_pearl": "Even widening of the periodontal ligament space around a tooth in a young man with a painful, fast swelling or a numb lip is osteosarcoma until a biopsy says otherwise (TOM p354).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions
* **Long Essay (from the chapter's own question list, TOM p379):** What is osteosarcoma? Write in detail about etiology, clinical features, oral manifestations, radiological features, differential diagnosis, and management of it.
* **Short Notes (5 Marks each, predicted):** (a) Codman's triangle; (b) Sunray appearance; (c) Variants of osteosarcoma; (d) Osteosarcoma versus carcinoma.
* **Brief Answers (2 Marks each, predicted):** (1) Earliest radiographic sign; (2) Serum marker; (3) Doubling time; (4) Predisposing bone diseases.

### Formal Verbatim Definitions
> **Osteosarcoma:** "It is the most common malignant tumor originated within the bone. It is derived from osteoblasts in which tumor cells contain high level of alkaline phosphatase." *(TOM p354)*

> **Osteosarcoma:** "This is a malignant neoplasm of the bone where osteoid is produced directly by malignant stroma as apposed to adjacent reactive bone formation." *(DMR p635)*"""
            },
            {
                "title": "2. Etiology and Classification",
                "content": """**Etiology** *(TOM p354; DMR p635)*

* Previous **radiation therapy**.
* Traumatic irritation *(TOM)*.
* **Fibrous dysplasia and Paget's disease**.
* Genetic mutation and some viral causes. DMR: the cause is unknown.

**Classification** *(DMR p635-636)*

| Basis | Types |
| :--- | :--- |
| **Histological** | Fibroblastic, osteoblastic, chondroblastic, telangiectatic |
| **Radiological** | Sclerosing, mixed, osteolytic |
| **Location** | Parosteal (juxta), periosteal, extraosseous |"""
            },
            {
                "title": "3. Clinical Features",
                "content": """* **Age and sex:** mean 33 years in the jaws, males *(TOM p354)*; third and fourth decade, males *(DMR p636)*.
* **Site, body:** femur and tibia, and jawbone *(TOM p354)*.
* **Site, jaws:** TOM, equal in maxilla and mandible; body of the mandible, antrum or alveolar ridge of the maxilla *(p354)*. DMR, **posterior mandible** (tooth bearing region, angle, ramus) more commonly; posterior maxilla (ridge, antrum, palate); may cross the midline *(p636)*.
* **Progress:** doubling time of **32 days**, recurrence, early metastasis by blood to the lungs *(TOM p354)*.
* **Symptoms:** short history of swelling with pain; displaced or loose tooth; **numb lip and chin**; trismus; hemorrhage *(TOM p354)*. DMR also lists tenderness and erythema *(p636)*.
* **General signs:** exophthalmos, blindness, nasal obstruction, epistaxis *(TOM p354; DMR p636)*.
* **Socket sign:** after extraction, a nodular or polypoid reddish granulomatous mass grows from the socket *(TOM p354; DMR p636)*.
* **Surface:** very firm expansion; smooth with normal mucosa at first, then mucositis from trauma, later ulcerated and whitish gray *(TOM p354)*."""
            },
            {
                "title": "4. Radiographic Features",
                "content": """**Early:** symmetrical widening of the periodontal ligament space *(TOM p354; DMR p636)*. The border is ill-defined, without peripheral sclerosis or encapsulation *(DMR p636)*.

| Type | Features |
| :--- | :--- |
| **Frankly osteolytic** | Unicentric, ill-defined, **moth-eaten**; cortex perforated and expanded into subperiosteal bone; canal cortex destroyed, or canal symmetrically widened; lamina dura destroyed; fracture occurs readily; no demarcation from the air cavity near the antrum or nose; **spiking resorption** of the root (tapered narrowing) *(TOM p354; DMR p636-637)* |
| **Mixed** | Destruction with some bone formation; margins usually not well defined, sometimes partly corticated; bone strands give a **honeycomb** look; antrum or nasal fossa invaginated rather than infiltrated because a complete bony covering remains *(TOM p354-355; DMR p637)* |
| **Frankly osteoblastic (sclerotic)** | Ragged, ill-defined; excessive bone mixed with lucent foci; trabecular pattern obliterated, giving a dense **granular** look; sunray, Codman's triangle, onion peel *(TOM p355; DMR p637)* |

### Periosteal Signs
| Sign | Mechanism |
| :--- | :--- |
| **Sunray or hair-on-end** | Periosteum invaded: thin irregular spicules perpendicular to the surface *(TOM p355)*; it is displaced, partly destroyed and disorganized *(DMR p636)* |
| **Codman's triangle** | Two triangular opacities at the lateral ends of the lesion, where the tumor breaks through and the lifted periosteum ossifies the space *(TOM p355)*; periosteum elevated with osteogenic potential kept but breached in the centre *(DMR p636)* |
| **Onion peel** | Subperiosteal bone laid down in layers, on rare occasions *(TOM p355)* |

**Alveolar ridge:** TOM, distortion of the alveolar ridge is present *(p355)*. DMR, there is **no** distortion *(p636)*."""
            },
            {
                "title": "5. Variants",
                "content": """| Variant | Oral medicine textbook (p355) | Radiology textbook (p635-636) |
| :--- | :--- | :--- |
| **Parosteal (juxtacortical)** | Attached to the cortex by a short stalk; no periosteal elevation; extremely rare in jaws; slow; **good prognosis, low tendency for metastasis**; radical excision | Extremely rare in the jaws, commoner in the femur; on the external surface; slow growing and **often metastasizes** |
| **Periosteal** | Arises within the cortex and elevates the periosteum; aggressive variant of parosteal; new bone; may perforate into soft tissue; radical excision with wide margin | Aggressive variant of parosteal, but better prognosis than intramedullary |
| **Extraosseous** | Soft tissue of breast, liver and kidney without a skeletal primary; highly malignant | Same |
| **Post-irradiation** | Can develop after 3 years of radiation; dose-related | Listed under etiology |"""
            },
            {
                "title": "6. Diagnosis and Differential Diagnosis",
                "content": """* **Clinical:** rapidly growing painful swelling of bone *(TOM p355)*.
* **Radiological:** ligament space widening, sunray, Codman's triangle *(TOM p355)*.
* **Laboratory:** raised **serum alkaline phosphatase** *(TOM p356; DMR p636)*; atypical osteoblasts, spindle-shaped or polyhedral, pleomorphic *(TOM p356)*.

| Condition | How it differs |
| :--- | :--- |
| **Carcinoma** | Extends along the surface; soft tissue lesion apparent; fractures rare; loss of continuity slower *(TOM p356; DMR p638)* |
| **Metastatic carcinoma** | History of a primary *(DMR p638)* |
| **Peripheral fibroma with calcification** | Benign, slow *(TOM p356; DMR p638)* |
| **Ossifying subperiosteal hematoma** | Recent trauma *(TOM p356; DMR p638)* |
| **Chondrosarcoma** | Older age, maxilla *(TOM p356; DMR p638)* |
| **Ossifying fibroma** | Better demarcated, uniform internal structure *(DMR p639)* |
| **Fibrous dysplasia** | Well demarcated, more uniform *(TOM p356; DMR p639)* |
| **Osteomyelitis** | Signs of infection *(TOM p356; DMR p639)* |
| **Ewing's sarcoma** | Alike on film; histopathology decides *(DMR p639)* |
| **Solitary plasmacytoma** | Listed without detail *(DMR p639)* |"""
            },
            {
                "title": "7. Management",
                "content": """* **Radical resection** with amputation of bone; adjuvant chemotherapy sometimes *(TOM p356)*.
* Radical resection with chemotherapy and radiation therapy *(DMR p639)*.
* Osteogenic sarcoma is hard to cure with radiation: lymphoma is easier than carcinoma, which is easier than osteogenic sarcoma *(TOM p373)*."""
            },
            {
                "title": "8. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Symmetrical widening = osteosarcoma; irregular widening = infiltrating carcinoma or metastasis** *(TOM p354; DMR p616, p632)*.
* **Sarcoma is deep and concentric** because it starts inside the bone *(TOM p356)*.
* **Canal** may be destroyed or evenly widened *(TOM p354)*.

**Must-draw:** Four mandible sketches: symmetrical ligament widening, sunray spicules, Codman's triangle and onion peel layers. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Three Radiographic Types (TOM p354-355; DMR p636-637)",
                "headers": ["Feature", "Osteolytic", "Mixed", "Osteoblastic"],
                "rows": [
                    ["Bone formation", "None", "Some", "Excessive"],
                    ["Look", "Moth eaten", "Honeycomb strands", "Dense, granular"],
                    ["Antrum", "No demarcation", "Invaginated", "Not described"],
                    ["Root", "Spiking resorption", "Displaced, resorbed", "Not described"]
                ]
            },
            {
                "title": "Parosteal versus Periosteal Osteosarcoma (TOM p355; DMR p635-636)",
                "headers": ["Feature", "Parosteal", "Periosteal"],
                "rows": [
                    ["Attachment", "Short stalk on the cortex", "Arises within the cortex"],
                    ["Periosteum", "Not elevated", "Elevated, new bone"],
                    ["Behaviour", "Slow", "Aggressive"]
                ]
            }
        ],
        "must_draw": "Four sketches: symmetrical periodontal ligament widening, sunray spicules, Codman's triangle, onion peel layers.",
        "viva_questions": [
            "What is the most common malignant tumor originating within bone? (Answer: Osteosarcoma [TOM p354].)",
            "What does malignant stroma produce? (Answer: Osteoid, directly [DMR p635].)",
            "What share of osteosarcomas are in the jaws? (Answer: 7 percent [TOM p354; DMR p635].)",
            "Mean age in the jaws? (Answer: 33 years [TOM p354].)",
            "Which bone diseases predispose? (Answer: Fibrous dysplasia and Paget's disease [TOM p354].)",
            "What is the doubling time? (Answer: 32 days [TOM p354].)",
            "What is the earliest radiographic sign? (Answer: Symmetrical widening of the periodontal ligament space [TOM p354].)",
            "How is sunray appearance formed? (Answer: Spicules of new bone perpendicular to the surface when the periosteum is invaded [TOM p355].)",
            "What is Codman's triangle? (Answer: Triangular new bone at the edge of the lesion where elevated periosteum ossifies [TOM p355].)",
            "What is spiking resorption? (Answer: Tapered narrowing of the root [TOM p354].)",
            "Which enzyme is raised? (Answer: Serum alkaline phosphatase [TOM p356].)",
            "Name the radiological types. (Answer: Osteolytic, mixed and osteoblastic or sclerosing [TOM p354-355].)",
            "How do the books differ on parosteal type? (Answer: TOM says low tendency for metastasis; DMR says it often metastasizes [TOM p355; DMR p636].)",
            "When does post-irradiation sarcoma appear? (Answer: After 3 years of radiation; it is dose-related [TOM p355].)",
            "How does carcinoma differ? (Answer: It extends along the bone surface with an obvious soft tissue lesion [TOM p356].)"
        ]
    },
    {
        "id": "om_m13_ewings_sarcoma",
        "title": "Ewing's Sarcoma",
        "badge": "Short Essay Model",
        "category": "Oral Medicine: Cysts and Tumors",
        "reading_time": "9 min read",
        "key_points": [
            "Described by James Ewing in 1921; round cell sarcoma, endothelial myeloma (TOM p356).",
            "Ages 5 to 25 years, males 2:1; 10 to 15 percent occur in the jaw, usually the mandible (TOM p356).",
            "Pain with fever and leukocytosis mimics infection (TOM p356; DMR p639).",
            "Ill-defined, never corticated; onion skin or sunray reaction (TOM p356-357).",
            "Surgery with multidrug chemotherapy (TOM p357)."
        ],
        "clinical_pearl": "A child with jaw pain, fever, leukocytosis and a warm swelling but no dental cause and no sequestrum needs a biopsy (TOM p356-357).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definition",
                "content": """### Likely Questions
* **Short Answer (from the chapter's own question list, TOM p379):** Ewing's sarcoma.
* **Short Notes (5 Marks each, predicted):** (a) Radiographic features of Ewing's sarcoma; (b) Ewing's sarcoma versus osteomyelitis; (c) Onion skin appearance.
* **Brief Answers (2 Marks each, predicted):** (1) Synonyms; (2) Theories of origin; (3) Age range.

### Formal Verbatim Definitions
> **Ewing's sarcoma:** "It is derived from mesenchymal connective tissue of bone marrow." *(TOM p356)*

> **Ewing's sarcoma:** "This is of intermediate histogenesis. It is relatively rare in the jaws and considered a tumor of the long bones. Lesions arise in the medullary portion of the bone and spread to the endosteal and periosteal surface." *(DMR p639)*"""
            },
            {
                "title": "2. Theories of Origin",
                "content": """1. **Endothelial** elements in the marrow.
2. Secondary deposit of **neuroblastoma**.
3. **Reticulum cell** lining of the marrow spaces.
4. **Metastatic** tumor with a primary elsewhere, including the bronchus *(TOM p356)*."""
            },
            {
                "title": "3. Clinical Features",
                "content": """* **Age and sex:** 5 to 25 years, males 2:1 *(TOM p356)*; males, second decade *(DMR p639)*.
* **Site:** long bones of the extremities; also skull, clavicle, ribs, shoulder and pelvic girdles. **10 to 15 percent in the jaw**, usually the mandible *(TOM p356)*; posterior area *(DMR p639)*.
* **Progress:** very rapid, highly invasive, early widespread metastasis, usually to other bones *(TOM p356)*; may be multicentric *(DMR p639)*.
* **Pain:** intermittent, then continuous; the tumor **enlarges visibly during attacks**, with fever and leukocytosis *(TOM p356)*.
* **Swelling:** hard, occasionally soft and fluctuant; warm and tender; a soft mass that may ulcerate once the cortex is broken *(TOM p356)*. Overlying **hyperemia** suggests inflammation *(TOM p356)*.
* **Others in descending frequency** *(DMR p639)*: swelling, pain, loose teeth, paresthesia, exophthalmos, ptosis, epistaxis, ulceration, shifted teeth, trismus, sinusitis, cervical lymphadenopathy. Facial neuralgia is seen *(TOM p356; DMR p639)*."""
            },
            {
                "title": "4. Radiographic Features",
                "content": """| Feature | Detail |
| :--- | :--- |
| **Density** | Ill-defined destructive radiolucency, unilocular or multilocular *(TOM p356)*; little induction of bone *(DMR p639)* |
| **Site, shape** | Posterior mandible *(TOM p356)*; solitary, round or ovoid, generally no typical shape *(DMR p639)* |
| **Margin** | Ill-defined, **never corticated**, ragged when advanced; sclerosis around the margin with mottled rarefaction *(TOM p356)* |
| **Onion skin** | Thin layers of periosteal bone parallel to the shaft once the cortex is penetrated *(TOM p357)*; sometimes reported *(DMR p639)* |
| **Sunray, Codman's triangle** | Sunray in advanced cases with osteophytes *(TOM p357)*; Codman's triangle or hair-on-end *(DMR p639)* |
| **Teeth** | Lamina dura and supporting bone destroyed *(TOM p357)*; follicle cortices lost; **no root resorption** usually *(DMR p639-640)* |
| **Adjacent** | Canal, inferior border and alveolar cortical plate destroyed; pathological fracture *(TOM p357; DMR p639)* |"""
            },
            {
                "title": "5. Diagnosis, Differential Diagnosis and Management",
                "content": """**Biopsy:** solid sheets or masses of **small round cells** with very little stroma and few connective tissue septa *(TOM p357)*.

| Condition | How it differs |
| :--- | :--- |
| **Osteomyelitis** | Sequestra within the lesion *(TOM p357; DMR p640)*; internal or peripheral sclerosis from reactive bone; different periosteal bone *(DMR p640)* |
| **Eosinophilic granuloma** | Laminar periosteal reaction. TOM states that Ewing's does **not** produce it *(p357)*; DMR that it is **quite rare** in Ewing's *(p640)* |
| **Osteosarcoma, chondrosarcoma** (DMR: osteochondroma, fibrosarcoma) | Difficult on film; histopathology is conclusive *(TOM p357; DMR p640)* |

**Onion skin points to Ewing's sarcoma first**, though osteosarcoma can show it. The same TOM page gives onion skin as the radiological sign of Ewing's sarcoma *(p357)*.

**Management:** surgery with multidrug chemotherapy gives a better survival rate *(TOM p357)*. Poor prognosis; surgery, radiotherapy and chemotherapy alone or combined *(DMR p640)*."""
            },
            {
                "title": "6. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Child, fever, onion skin** *(TOM p356-357)*.
* **Never corticated** *(TOM p356)*.

**Must-draw:** Posterior mandible with a ragged lucency and parallel onion skin layers, beside a field of small round cells. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Ewing's Sarcoma versus Osteomyelitis versus Osteosarcoma (TOM p354-357; DMR p636-640)",
                "headers": ["Feature", "Ewing's sarcoma", "Osteomyelitis", "Osteosarcoma"],
                "rows": [
                    ["Age", "5 to 25 years", "Not stated here", "Mean 33 years"],
                    ["Fever", "Febrile attacks", "Signs of infection", "None described"],
                    ["Internal", "Lucent, no sequestra", "Sequestra", "Tumor bone in mixed and blastic types"],
                    ["Classic sign", "Onion skin", "Sequestrum", "Sunray, Codman's triangle"],
                    ["Laboratory", "Leukocytosis", "Not stated here", "Alkaline phosphatase raised"]
                ]
            }
        ],
        "must_draw": "Posterior mandible with ragged lucency and parallel onion skin layers, beside a field of small round cells.",
        "viva_questions": [
            "Who described it, and when? (Answer: James Ewing in 1921 [TOM p356].)",
            "Give two synonyms. (Answer: Round cell sarcoma and endothelial myeloma [TOM p356].)",
            "What is the age range? (Answer: 5 to 25 years [TOM p356].)",
            "How often is it in the jaw? (Answer: 10 to 15 percent [TOM p356].)",
            "Name the four theories of origin. (Answer: Endothelial, neuroblastoma deposit, reticulum cell lining and metastatic [TOM p356].)",
            "Why does it mimic infection? (Answer: Fever, leukocytosis, warm tender swelling and hyperemia [TOM p356].)",
            "What happens during a pain attack? (Answer: The tumor enlarges visibly [TOM p356].)",
            "Is the margin ever corticated? (Answer: Never [TOM p356].)",
            "What is onion skin? (Answer: Thin layers of periosteal bone parallel to the shaft [TOM p357].)",
            "Does it resorb roots? (Answer: Not usually; lamina dura and bone are destroyed [DMR p639-640].)",
            "What does biopsy show? (Answer: Sheets of small round cells with very little stroma [TOM p357].)",
            "What separates osteomyelitis? (Answer: Sequestra within the lesion [TOM p357].)",
            "How is it treated? (Answer: Surgery combined with multidrug chemotherapy [TOM p357].)"
        ]
    },
    {
        "id": "om_m13_vascular_neural_malignancies",
        "title": "Vascular and Neural Malignancies",
        "badge": "Short Essay Model",
        "category": "Oral Medicine: Cysts and Tumors",
        "reading_time": "11 min read",
        "key_points": [
            "Malignant hemangioendothelioma: endothelial, slight female predilection, bleeds easily (TOM p357).",
            "Angiosarcoma: 2 percent of soft tissue sarcomas; rapid, ulcerates, bleeds spontaneously (TOM p357).",
            "Neuroblastoma: children under 5, commonest childhood malignancy after leukemia (TOM p357-358).",
            "Neuroblastoma film signs: sunburst, spoke wheel, mottled decalcification (TOM p358).",
            "Neurofibrosarcoma may arise in neurofibromatosis and dilate the mandibular canal (TOM p358; DMR p640)."
        ],
        "clinical_pearl": "In a patient with neurofibromatosis, a lump that starts to grow quickly or becomes painful suggests sarcomatous change (TOM p358; DMR p640).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions (Predicted)
* **Long Essay (15 Marks):** Describe the malignant tumors of neural tissue seen in the jaws.
* **Short Notes (5 Marks each):** (a) Malignant hemangioendothelioma; (b) Angiosarcoma; (c) Neuroblastoma; (d) Neurofibrosarcoma.
* **Brief Answers (2 Marks each):** (1) Spoke wheel appearance; (2) Rosettes; (3) Synonyms of neurofibrosarcoma.

### Formal Verbatim Definitions
> **Malignant hemangioendothelioma:** "It is a neoplasm of mesenchymal origin which is angiomatous in origin and derived from the endothelial cells." *(TOM p357)*

> **Neuroblastoma:** "It is a rare malignant tumor of the adrenal gland. It sometimes arises in the nerves or ganglia of the sympathetic system in the neck, thorax or abdomen." *(TOM p357)*

> **Neurofibrosarcoma:** "It arises from nerve tissue, especially from nerve sheath cells." *(TOM p358)*"""
            },
            {
                "title": "2. Malignant Hemangioendothelioma",
                "content": """*(TOM p357)*

* **Age and sex:** any age, even at birth; slight female predilection.
* **Site:** skin and subcutaneous tissue; in the mouth lips, palate, gingiva, tongue and centrally in the jaws.
* **Signs:** flat or slightly raised, dark red or bluish red; localized painful swelling; ulcerates; **bleeds after slight trauma**. May destroy bone.
* **Biopsy:** endothelial cells in columns; poorly defined capillaries, anastomosing channels; pleomorphic large polyhedral or flattened cells; round nucleus with multiple minute nucleoli.
* **Management:** surgical excision; surgery with X-ray radiation."""
            },
            {
                "title": "3. Angiosarcoma",
                "content": """*(TOM p357)*

* Only **2 percent** of soft tissue sarcomas; very rare in the mouth.
* **Site:** scalp; lip, palate, tongue, floor of mouth, cheek, gingivae; mandible more than maxilla.
* **Signs:** rapid growth, ulceration, ill-defined margins, firm surface, **spontaneous bleeding**; regional nodes usually enlarged.
* **Film:** ill-defined ragged destruction. **CT** shows the soft tissue extension.
* **Biopsy:** irregular vascular channels lined by pleomorphic endothelial cells with numerous mitoses.
* **Management:** surgery with radiation."""
            },
            {
                "title": "4. Neuroblastoma",
                "content": """*(TOM p357-358)*

* **Commonest malignancy of children after leukemia**; usually under 5 years.
* **Site:** oral cavity and nasal sinuses; oral involvement is usually **metastatic**, in either jaw. The skull is one of the commonest sites of metastasis; bone deposits tend to be multiple.
* **Symptoms:** swelling, displaced teeth, neurological symptoms.

| Radiographic sign (TOM p358) | Description |
| :--- | :--- |
| **New bone** | Destruction with new bone within and beneath the periosteum |
| **Sunburst** | Spicules roughly perpendicular to the bone within the soft tissue mass |
| **Spoke wheel** | Spicules or trabeculae arranged radially; irregular uncorticated margin |
| **Mottled decalcification** | In metastases; localized or diffuse, later clearly osteolytic |

* **Biopsy:** small round cells in diffuse masses; differentiating cells form **rosettes** and neurofibrillary processes.
* **Management:** surgery and radiation."""
            },
            {
                "title": "5. Neurofibrosarcoma",
                "content": """**Synonyms:** malignant schwannoma, malignant peripheral nerve sheath tumor, neurogenic sarcoma *(TOM p358)*.

* Rare in the mouth. May arise in **neurofibromatosis** *(TOM p358)*, usually from deep seated lesions *(DMR p640)*.
* **Age and sex:** 3rd and 6th decade, no sex predilection *(TOM p358)*.
* **Site:** lips, gingiva, palate, buccal mucosa; central tumor more in the mandible *(TOM p358; DMR p640)*.
* **Symptoms:** a mass; sometimes pain or paresthesia; sometimes rapid growth *(TOM p358)*.
* **Film:** diffuse radiolucency with infiltrating borders; sometimes smooth; **dilatation of the mandibular canal** when it arises from the inferior alveolar nerve *(TOM p358; DMR p640)*.
* **Biopsy:** plump spindle cells in streams and cords with random nuclei (printed "plumps of spindle-shaped cells"); cellular tumors show pleomorphism and bizarre mitoses *(TOM p358)*.
* **Management:** radical resection with adjuvant radiotherapy and chemotherapy *(TOM p358)*; surgery and radiation *(DMR p640)*."""
            },
            {
                "title": "6. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Bleeds on slight trauma:** hemangioendothelioma. **Bleeds by itself:** angiosarcoma *(TOM p357)*.
* **Sunburst in a small child** is neuroblastoma, not osteosarcoma *(TOM p354, p358)*.

**Must-draw:** Neuroblastoma with sunburst and spoke wheel patterns, and a neurofibrosarcoma dilating the mandibular canal. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Hemangioendothelioma versus Angiosarcoma (TOM p357)",
                "headers": ["Feature", "Hemangioendothelioma", "Angiosarcoma"],
                "rows": [
                    ["Growth", "Localized swelling", "Rapid"],
                    ["Color", "Dark red or bluish red", "Not stated"],
                    ["Bleeding", "After slight trauma", "Spontaneous"],
                    ["Nodes", "Not stated", "Usually enlarged"],
                    ["Histology", "Endothelial cells in columns", "Irregular vascular channels"]
                ]
            },
            {
                "title": "Neuroblastoma versus Neurofibrosarcoma (TOM p357-358)",
                "headers": ["Feature", "Neuroblastoma", "Neurofibrosarcoma"],
                "rows": [
                    ["Age", "Under 5 years", "3rd and 6th decade"],
                    ["Origin", "Adrenal, sympathetic ganglia", "Nerve sheath"],
                    ["Jaw lesion", "Usually metastatic", "Primary, mandible"],
                    ["Film", "Sunburst, spoke wheel", "Diffuse lucency, dilated canal"]
                ]
            }
        ],
        "must_draw": "Neuroblastoma with sunburst and spoke wheel patterns; neurofibrosarcoma dilating the mandibular canal.",
        "viva_questions": [
            "From which cells does hemangioendothelioma arise? (Answer: Endothelial cells [TOM p357].)",
            "What is its color? (Answer: Dark red or bluish red [TOM p357].)",
            "What share of soft tissue sarcomas is angiosarcoma? (Answer: Only 2 percent [TOM p357].)",
            "Where on the head does it occur? (Answer: The scalp [TOM p357].)",
            "What does CT show in angiosarcoma? (Answer: Extension into soft tissue [TOM p357].)",
            "Where does neuroblastoma arise? (Answer: Adrenal gland, or sympathetic nerves and ganglia [TOM p357].)",
            "What is its usual age? (Answer: Under 5 years [TOM p358].)",
            "Is the jaw lesion primary? (Answer: Usually metastatic [TOM p358].)",
            "What is spoke wheel appearance? (Answer: Spicules or trabeculae arranged radially [TOM p358].)",
            "What are rosettes? (Answer: Groupings formed by differentiating cells in neuroblastoma [TOM p358].)",
            "Give three synonyms of neurofibrosarcoma. (Answer: Malignant schwannoma, malignant peripheral nerve sheath tumor and neurogenic sarcoma [TOM p358].)",
            "With which disease is it associated? (Answer: Neurofibromatosis [TOM p358].)",
            "What happens to the mandibular canal? (Answer: It is dilated when the tumor arises from the inferior alveolar nerve [TOM p358; DMR p640].)"
        ]
    },
    {
        "id": "om_m13_muscle_alveolar_sarcomas",
        "title": "Leiomyosarcoma, Rhabdomyosarcoma and Alveolar Soft Part Sarcoma",
        "badge": "Short Essay Model",
        "category": "Oral Medicine: Cysts and Tumors",
        "reading_time": "8 min read",
        "key_points": [
            "Rhabdomyosarcoma is the most common soft tissue sarcoma of children and adolescents (TOM p359).",
            "Its types: pleomorphic, alveolar, embryonal and botryoid (TOM p359).",
            "In the mouth the tonsils and soft palate are most involved (TOM p359).",
            "Racquet, strap-like and ribbon cells mark the pleomorphic type (TOM p359).",
            "Leiomyosarcoma: smooth muscle, cheek and floor of mouth, spreads by blood (TOM p358)."
        ],
        "clinical_pearl": "A child with a rapidly growing fleshy polyp of the soft palate, a changed voice and dysphagia has rhabdomyosarcoma until proved otherwise (TOM p359).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions (Predicted)
* **Long Essay (15 Marks):** Describe the types, clinical features, histology and management of rhabdomyosarcoma.
* **Short Notes (5 Marks each):** (a) Leiomyosarcoma; (b) Alveolar soft part sarcoma; (c) Embryonal rhabdomyosarcoma.
* **Brief Answers (2 Marks each):** (1) Racquet cells; (2) Botryoid type; (3) Multiagent chemotherapy.

### Formal Verbatim Definitions
> **Leiomyosarcoma:** "It is a malignant tumor of smooth muscle origin." *(TOM p358)*

> **Rhabdomyosarcoma:** "It is a malignant neoplasm of skeletal muscle origin and it is uncommon in oral cavity." *(TOM p359)*

> **Alveolar soft part sarcoma:** "It is rare neoplasm of uncertain histogenesis. It is thought to be of striated muscle origin." *(TOM p359)*"""
            },
            {
                "title": "2. Leiomyosarcoma",
                "content": """*(TOM p358)*

* Any age, no sex predilection.
* **Site:** uterine wall and gastrointestinal tract; very rare in the mouth: cheeks and floor of mouth.
* **Signs:** painful swelling, nonspecific mass, secondary ulceration.
* **Metastasis:** hematogenous.
* **Biopsy:** interlacing bands or cords of smooth muscle cells; mitoses, pleomorphism, hyperchromatism, bizarre forms.
* **Management:** radical surgical excision; adjuvant radiotherapy in some cases."""
            },
            {
                "title": "3. Rhabdomyosarcoma",
                "content": """### Types and Histology *(TOM p359)*
| Type | Where and who | Microscopy |
| :--- | :--- | :--- |
| **Pleomorphic** | Extremities, older individuals | Haphazard spindle cells, nuclei in an expanded end: **racquet, strap-like and ribbon** cells with streaming cytoplasm |
| **Alveolar** | Head and neck, extremities; early age | Cells appear to be **dropping off** from collagen |
| **Embryonal** | Genitourinary tract, nasopharynx; upper and lower labial folds | Four cells: eosinophilic spindle, round eosinophilic, broad elongated eosinophilic, small round or spindle with dark nuclei |
| **Botryoid** | Vagina, prostate and base of bladder in young children | Not described |

### Clinical Features *(TOM p359)*
* Commonest soft tissue sarcoma of children and adolescents; TOM prints that it is **exclusively found in males**.
* **Site:** wherever striated muscle or its progenitor cells exist; tonsils and soft palate in the mouth.
* **Symptoms by size:** divergence of the eyes, abnormal phonation, dysphagia, cough, aural discharge, deviation of the jaw.
* **Appearance:** rapidly growing polypoid fleshy mass beneath the mucosa with club-like extensions; overlying skin erythematous or telangiectatic.
* **Spread:** lymphatic or hematogenous; may ulcerate, invade bone and metastasize.

### Management *(TOM p359)*
1. Local surgical excision.
2. Multiagent chemotherapy: **vincristine, actinomycin D and cyclophosphamide**.
3. Postoperative radiation therapy.

Prognosis was poor but has improved dramatically with multimodal therapy."""
            },
            {
                "title": "4. Alveolar Soft Part Sarcoma",
                "content": """*(TOM p359)*

* **Females**, teens or early twenties; occasionally older.
* **Site:** head and neck; orbit and tongue most often.
* **Appearance:** slow growing, well circumscribed; cannot be suspected clinically.
* **Biopsy:** large polygonal cells around **alveolar spaces**, abundant granular eosinophilic cytoplasm.
* **Management:** radical excision because of high recurrence."""
            },
            {
                "title": "5. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Racquet cell = pleomorphic rhabdomyosarcoma; dropping off = alveolar** *(TOM p359, p378)*.
* **Slow, circumscribed, yet recurs:** alveolar soft part sarcoma *(TOM p359)*.

**Must-draw:** Racquet, strap and ribbon cells, the alveolar dropping off pattern, and a soft palate polyp. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Three Tumors Compared (TOM p358-359)",
                "headers": ["Feature", "Leiomyosarcoma", "Rhabdomyosarcoma", "Alveolar soft part sarcoma"],
                "rows": [
                    ["Muscle", "Smooth", "Skeletal", "Thought to be striated"],
                    ["Who", "Any age, either sex", "Children, males", "Females, teens and twenties"],
                    ["Oral site", "Cheek, floor of mouth", "Tonsil, soft palate", "Tongue"],
                    ["Growth", "Painful swelling", "Rapid, polypoid", "Slow, circumscribed"],
                    ["Key treatment", "Radical excision", "Excision, chemotherapy, radiation", "Radical excision"]
                ]
            }
        ],
        "must_draw": "Racquet, strap and ribbon cells, the alveolar dropping off pattern, and a soft palate polyp.",
        "viva_questions": [
            "What is the origin of leiomyosarcoma? (Answer: Smooth muscle [TOM p358].)",
            "Where is it seen in the mouth? (Answer: Cheeks and floor of mouth [TOM p358].)",
            "How does it metastasize? (Answer: Hematogenous route [TOM p358].)",
            "What is the commonest soft tissue sarcoma in children? (Answer: Rhabdomyosarcoma [TOM p359].)",
            "Name its four types. (Answer: Pleomorphic, alveolar, embryonal and botryoid [TOM p359].)",
            "Which oral sites are commonest? (Answer: Tonsils and soft palate [TOM p359].)",
            "Which cells are seen in the pleomorphic type? (Answer: Racquet, strap-like and ribbon cells [TOM p359].)",
            "Which type shows dropping off? (Answer: Alveolar [TOM p359].)",
            "How many cell types are in the embryonal form? (Answer: Four [TOM p359].)",
            "Name the drugs used. (Answer: Vincristine, actinomycin D and cyclophosphamide [TOM p359].)",
            "Why has the prognosis improved? (Answer: Multimodal therapy [TOM p359].)",
            "Who gets alveolar soft part sarcoma? (Answer: Females in their teens or early twenties [TOM p359].)",
            "Why is its excision radical? (Answer: High recurrence rate [TOM p359].)"
        ]
    },
    {
        "id": "om_m13_hodgkins_lymphoma",
        "title": "Hodgkin's Lymphoma",
        "badge": "15-Mark Essay Model",
        "category": "Oral Medicine: Cysts and Tumors",
        "reading_time": "12 min read",
        "key_points": [
            "First described by Thomas Hodgkin in 1832; painless enlargement of lymphoid tissue (TOM p359).",
            "Reed-Sternberg cells with paired mirror nuclei are diagnostic (TOM p361).",
            "Bimodal age incidence; cervical nodes first, discrete and rubbery (TOM p360).",
            "Pel-Ebstein fever and pruritus; Ann Arbor stages I to IV with A and B (TOM p360).",
            "Radiotherapy for stage I and II; MOPP or ABVD for stage III and IV (TOM p361)."
        ],
        "clinical_pearl": "Rubbery, discrete, painless and freely mobile cervical nodes in a young adult suggest lymphoma. Hard fixed nodes suggest carcinoma (TOM p336, p360).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions
* **Long Essay (from the chapter's own question list, TOM p379):** What is Hodgkin's lymphoma? Write in detail about types, clinical features, clinical staging, oral manifestation, radiological features, differential diagnosis and management of it.
* **Short Notes (5 Marks each, predicted):** (a) Ann Arbor staging; (b) Histological types; (c) MOPP and ABVD regimens.
* **Brief Answers (2 Marks each, predicted):** (1) Reed-Sternberg cell; (2) Pel-Ebstein fever; (3) B symptoms.

### Formal Verbatim Definitions
> **Hodgkin's lymphoma:** "It is lymphoproliferative disorder arising from lymph nodes and from lymphoid components of various organs. It is neoplastic proliferation of lymhopoietic portion of reticuloendothelial system. It involves the cells of either the lymphocytic or histiocytic series, in varying degrees of differentiation and occurs in an essentially homogenous population of a single cell type." *(TOM p359)*

DMR gives the same wording as the definition of **malignant lymphoma**, with two types, Hodgkin's and non-Hodgkin's *(p640)*. The exact cause is not known; herpes and oncorna viruses have been suggested *(TOM p359; DMR p640)*."""
            },
            {
                "title": "2. Histological Types",
                "content": """| Type | Features (TOM p359) |
| :--- | :--- |
| **Lymphocyte predominance** | Abundant lymphocytes, few plasma cells, occasional Reed-Sternberg cell; localized to one side of the diaphragm; **most favorable prognosis** |
| **Mixed cellularity** | Lymphocytes, plasma cells, eosinophils; easily identified Reed-Sternberg cell |
| **Nodular sclerosis** | Sparse lymphocytes, stromal cells, fibrosis, numerous but bizarre Reed-Sternberg cells; poor prognosis |
| **Lymphocyte depletion** | Lymphocytes, plasma cells, eosinophils with localized involvement *(as printed)* |"""
            },
            {
                "title": "3. Clinical Features",
                "content": """* **Age and sex:** bimodal. Young adults, then the 5th decade *(TOM p360)* or fifth to sixth decade *(DMR p640)*; equal in the sexes.
* **Onset:** insidious enlargement of one superficial group; **cervical** first, or mediastinal, axillary, abdominal, pelvic, inguinal *(TOM p360)*.
* **Nodes:** painless, **discrete, rubbery**, skin freely mobile *(TOM p360; DMR p640)*.
* **Symptoms:** weakness, weight loss, cough, dyspnea, anorexia; back and abdominal pain from splenic enlargement, node pressure or vertebral involvement *(TOM p360)*.
* **Splenomegaly** in later stages; pruritus *(TOM p360)*.
* **Pel-Ebstein fever:** cyclic spiking of high fever, with generalized severe pruritus of unknown etiology *(TOM p360)*. DMR suggests that it may be due to splenomegaly *(p641)*.
* **Pressure effects:** dyspnea, dysphagia, venous obstruction, jaundice, paraplegia *(TOM p360)*."""
            },
            {
                "title": "4. Ann Arbor Staging",
                "content": """| Stage (TOM p360; DMR p640) | Involvement |
| :--- | :--- |
| **I** | Single lymph node region or extralymphatic site |
| **II** | Two or more node regions, or an extralymphatic site and node region, on the **same side** of the diaphragm |
| **III** | Node regions on **both sides**, with or without extralymphatic involvement, or spleen, or both |
| **IV** | Diffuse involvement of one or more extralymphatic tissues, such as liver or bone marrow |

**A:** no systemic signs. **B:** weight loss, fever, night sweats."""
            },
            {
                "title": "5. Oral and Radiographic Features",
                "content": """**Oral** *(TOM p360)*

* Primary jaw lesions are uncommon.
* Secondary infection from reduced host immunity.
* Ulcer, swelling, or an intrabony lesion presenting as a hard swelling.

**Radiographic**

* Rare in jaws; posterior maxilla and mandible *(TOM p360)*.
* Oral lymphoma spreads to bone and causes irregular bone loss: radiolucent areas separated by normal bone, later **confluent** *(TOM p360; DMR p641)*.
* Diffuse ill-defined margins *(TOM p360; DMR p641)*.
* **Osteoblastic type:** uncommon in jaws, seen in vertebrae and pelvis; frank sclerosis filling the marrow, gray or white, margin sharp or trailing off *(TOM p360)*."""
            },
            {
                "title": "6. Diagnosis and Differential Diagnosis",
                "content": """* **Biopsy:** normal node architecture replaced by malignant lymphoid cells and non-neoplastic inflammatory cells; **Reed-Sternberg cells**; multinucleated giant cells *(TOM p360-361)*.
* **Blood:** normocytic normochromic anemia, raised ESR, raised lactate dehydrogenase (LDH) *(TOM p361)*.
* **Non-Hodgkin's lymphoma:** no Reed-Sternberg cells, which have paired mirror nuclei and prominent nuclei (as printed) *(TOM p361; DMR p641)*."""
            },
            {
                "title": "7. Management",
                "content": """**Radiotherapy** *(TOM p361)*: stage I and II, printed as 3500-4000 rads/week over the involved region plus all adjacent sites; also after chemotherapy to sites of bulk disease.

**Chemotherapy** *(TOM p361)*: stage III and IV, in combination.

| Regimen | Drug | Dose and days (as printed, TOM p361) |
| :--- | :--- | :--- |
| **MOPP** | Mechlorethamine | 6 mg/m² IV, day 1 and 8 |
| | Oncovin (vincristine) | 1.4 mg/m² IV, day 1 and 8 |
| | Procarbazine | 100 mg/m² orally, day 1 to 14 |
| | Prednisone | 40 mg/m² orally, day 1 to 14 |
| **ABVD** | Adriamycin | 25 mg/m² IV bolus, day 1, 8 and 14 |
| | Bleomycin | 10 mg/m² bolus, day 1 and 14 |
| | Vinblastine | 6 mg/m² IV bolus, day 1 and 14 |
| | Dacarbazine (printed "decarbazine") | 375 mg/m² IV bolus, day 1 and 14 |

* MOPP is given in **six courses**, with no drugs from day 15 to 28. The ABVD cycle is repeated on the 20th day.
* **Combined** radiotherapy and chemotherapy improves survival but may cause leukemia, gonadal atrophy and avascular necrosis of bone.
* **Splenectomy** in many patients, except in stage IV."""
            },
            {
                "title": "8. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Same side II, both sides III, diffuse IV** *(TOM p360)*.
* **Best prognosis:** lymphocyte predominance *(TOM p359)*.
* **MOPP** gives a rest from day 15 to 28 *(TOM p361)*.

**Must-draw:** Four body outlines for Ann Arbor stages I to IV with the diaphragm marked, and a Reed-Sternberg cell with mirror image nuclei. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Hodgkin's versus Non-Hodgkin's Lymphoma (TOM p359-362; DMR p640-642)",
                "headers": ["Feature", "Hodgkin's", "Non-Hodgkin's"],
                "rows": [
                    ["Hallmark cell", "Reed-Sternberg cell", "Absent"],
                    ["Age", "Bimodal", "All ages, commonest in middle age"],
                    ["Sex", "Equal", "Males more"],
                    ["At diagnosis", "Starts in one node group", "Frequently widespread"],
                    ["Bone marrow", "Stage IV", "Early involvement"],
                    ["Oral lesion", "Uncommon", "Rare; tonsil, palate"]
                ]
            },
            {
                "title": "MOPP versus ABVD (TOM p361)",
                "headers": ["Point", "MOPP", "ABVD"],
                "rows": [
                    ["Drugs", "Mechlorethamine, oncovin, procarbazine, prednisone", "Adriamycin, bleomycin, vinblastine, dacarbazine"],
                    ["Oral drugs", "Procarbazine, prednisone", "None"],
                    ["Cycle", "Six courses, rest day 15 to 28", "Repeated on the 20th day"]
                ]
            }
        ],
        "must_draw": "Body outlines for Ann Arbor stages I to IV with the diaphragm marked, and a Reed-Sternberg cell.",
        "viva_questions": [
            "Who described Hodgkin's lymphoma? (Answer: Thomas Hodgkin in 1832 [TOM p359].)",
            "What is the diagnostic cell? (Answer: Reed-Sternberg cell with paired mirror nuclei [TOM p361].)",
            "Name the four histological types. (Answer: Lymphocyte predominance, mixed cellularity, nodular sclerosis and lymphocyte depletion [TOM p359].)",
            "Which has the best prognosis? (Answer: Lymphocyte predominance [TOM p359].)",
            "Which nodes are involved first? (Answer: Usually cervical [TOM p360].)",
            "How do the nodes feel? (Answer: Discrete, rubbery and painless with mobile skin [TOM p360].)",
            "What is Pel-Ebstein fever? (Answer: A cyclic spiking of high fever [TOM p360].)",
            "What is stage II? (Answer: Two or more node regions on the same side of the diaphragm [TOM p360].)",
            "What is stage IV? (Answer: Diffuse involvement of extralymphatic tissues such as liver or bone marrow [TOM p360].)",
            "What does B mean? (Answer: Systemic signs: weight loss, fever and night sweats [TOM p360].)",
            "What are the blood changes? (Answer: Normocytic normochromic anemia, raised ESR and LDH [TOM p361].)",
            "Expand MOPP. (Answer: Mechlorethamine, oncovin, procarbazine and prednisone [TOM p361].)",
            "Expand ABVD. (Answer: Adriamycin, bleomycin, vinblastine and dacarbazine [TOM p361].)",
            "What are delayed complications of combined therapy? (Answer: Leukemia, gonadal atrophy and avascular necrosis of bone [TOM p361].)",
            "When is splenectomy avoided? (Answer: Stage IV disease [TOM p361].)"
        ]
    },
    {
        "id": "om_m13_non_hodgkins_mycosis",
        "title": "Non-Hodgkin's Lymphoma, Primary Lymphoma of Bone and Mycosis Fungoides",
        "badge": "15-Mark Essay Model",
        "category": "Oral Medicine: Cysts and Tumors",
        "reading_time": "14 min read",
        "key_points": [
            "Non-Hodgkin's lymphoma is a B-lymphocyte proliferation, often widespread at diagnosis with early marrow involvement (TOM p361).",
            "In the mouth: tonsils first, and a slow painless bluish palatal mass (TOM p361).",
            "It grows in the periodontal space and may push developing teeth occlusally (DMR p642).",
            "Primary lymphoma of bone: single bone, long pain, moth eaten, very loose teeth (TOM p362).",
            "Mycosis fungoides: T cell lymphoma with eczematous, plaque and tumor stages (TOM p362-363)."
        ],
        "clinical_pearl": "A slow, bluish, painless swelling of the palate is not always a salivary gland tumor. Feel for nodes and think of non-Hodgkin's lymphoma (TOM p361; DMR p641-642).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions
* **Short Answer (from the chapter's own question list, TOM p379):** Non-Hodgkin's lymphoma.
* **Long Essay (15 Marks, predicted):** Describe the clinical, oral and radiographic features and management of non-Hodgkin's lymphoma.
* **Short Notes (5 Marks each, predicted):** (a) Primary reticular cell sarcoma; (b) Mycosis fungoides; (c) Extracorporeal photopheresis.
* **Brief Answers (2 Marks each, predicted):** (1) Sezary syndrome; (2) Epidermotropism; (3) Histological types.

### Formal Verbatim Definitions
> **Non-Hodgkin's lymphoma:** "In this group, there is neoplastic proliferation of lymphoid cells, usually affecting the B-lymphocytes." *(TOM p361)*

> **Non-Hodgkin's lymphoma:** "This is a neoplastic proliferation of the B-lymphocytes. The term Non-Hodgkin's lymphoma describes a family of heterogeneous tumors of varying type and severity." *(DMR p641)*

> **Mycosis fungoides:** "It is derived from T lymphocytes. It is also called as 'T cell lymphoma'." *(TOM p362)*"""
            },
            {
                "title": "2. Non-Hodgkin's Lymphoma: Types and Clinical Features",
                "content": """Synonyms: **lymphosarcoma** *(TOM p361)*, malignant lymphoma *(DMR p641)*. Often widespread at diagnosis: nodes, bone marrow, spleen; early marrow involvement is typical *(TOM p361)*.

* **Histological types:** **nodular** (large clusters of cells) and **diffuse** (monotonous, no nodularity or germinal center) *(TOM p361)*; or low, intermediate and high grade *(DMR p641)*.
* **Etiology:** herpes virus and Epstein-Barr virus suggested; an immunologic effect permitting a malignant clone *(TOM p361)*.
* **Age and sex:** infants to elderly, commonest in middle age; males more *(TOM p361)*.
* **Onset:** insidious; painless abdominal and mediastinal nodes; first group often cervical, axillary or inguinal *(TOM p361)*.
* **Symptoms:** tiredness, weight loss, fever, sweating; **pain** means bone involvement, which may present as a fracture; abdominal pain, nausea, vomiting, diarrhea or obstruction *(TOM p361)*; pruritus *(DMR p641)*.
* **Pressure effects:** dysphagia, breathlessness, vomiting, intestinal obstruction, ascites, paraplegia *(TOM p361)*.
* **Signs:** hepatosplenomegaly; fleshy growth prone to ulceration *(TOM p361)*."""
            },
            {
                "title": "3. Non-Hodgkin's Lymphoma: Oral and Radiographic Features",
                "content": """**Oral**

* Rare; from the **tonsils**, also palate, buccal mucosa and gingiva *(TOM p361)*. Extranodal head and neck sites: maxillary sinus, posterior mandible, palate, tonsillar area *(DMR p641)*.
* **Palate:** slow, painless, bluish soft mass, mistaken for a minor salivary gland tumor; may ulcerate and discolor; rarely necrotic proliferation *(TOM p361)*.
* **Nerves:** mental nerve paresthesia; pain and neuralgia in the 2nd and 3rd divisions of the fifth nerve *(TOM p361)*. Teeth become mobile *(DMR p641)*.

**Radiographic**

| Feature | Detail |
| :--- | :--- |
| **Pattern** | Small foci that coalesce into a large multilocular **moth eaten** radiolucency *(TOM p361)*; round or multiloculated, occasionally patchy radiopacity *(DMR p642)* |
| **Margin** | Blends imperceptibly with normal bone *(TOM p361)*; ill-defined, invasive, finger-like in the buccal or lingual direction *(DMR p642)* |
| **Expansion** | Marked expansion; erosion and perforation *(TOM p361)*. DMR: usually takes the **shape of the host bone**; destroys cortex if untreated *(p642)* |
| **Maxillary sinus** | Opacified with breached walls *(TOM p362)*; may have a smooth periphery; better seen on CT *(DMR p642)* |
| **Teeth** | Tooth bud cortices and lamina dura lost; may be resorbed *(TOM p362)*; grows in the **periodontal ligament space**; developing teeth displaced **occlusally** and exfoliated *(DMR p642)* |
| **Canal** | Cortex destroyed *(DMR p642)* |
| **Periosteum** | Reaction uncommon; laminated or spiculated *(DMR p642)* |
| **MRI** | Shows growth along fat layers and the bone surface *(DMR p643)* |"""
            },
            {
                "title": "4. Non-Hodgkin's Lymphoma: Diagnosis and Management",
                "content": """**Blood:** hypersplenism or hemolytic anemia; low WBC, RBC and hemoglobin; reticulocytosis *(TOM p362; DMR p642)*. Lymphocytes slightly raised with **thrombocytopenia** *(TOM p362)*; DMR prints **increased** lymphocytes and thrombocytes *(p642)*. Very high urate in aggressive high-grade disease can precipitate renal failure *(TOM p362)*.

| Differential diagnosis | Point |
| :--- | :--- |
| **Multiple myeloma** | Bence Jones protein in urine; well-defined borders *(TOM p362; DMR p643)* |
| **Metastatic carcinoma** | History of primary *(TOM p362; DMR p643)* |
| **Ewing's sarcoma** | Younger age *(TOM p362; DMR p643)* |
| **Osteosarcoma** | Clinical features *(TOM p362; DMR p643)* |
| **Langerhans histiocytosis** | Younger; also displaces teeth occlusally *(DMR p643)* |
| **Leukemia** | Also displaces teeth occlusally *(DMR p643)* |
| **Central squamous cell carcinoma** | Listed without detail *(DMR p643)* |
| **Apical rarefying osteitis** | Well defined, no destruction of adjacent bone *(DMR p643)* |

**Management** *(TOM p362)*

* **Chemotherapy** in late stages: single agent **chlorambucil**, with prednisolone; or cyclophosphamide, doxorubicin, vincristine, bleomycin and prednisolone.
* **Radiotherapy** for local disease: total dose printed as **150 rads over five weeks**.
* **Transplantation:** autologous stem cells, under study."""
            },
            {
                "title": "5. Primary Reticular Cell Sarcoma (Primary Lymphoma of Bone)",
                "content": """* Most arise from non-Hodgkin's lymphoma; immunosuppression and viral agents; usually seen in **AIDS** patients *(TOM p362)*.
* **Age and sex:** any age, commonest under **40 years**; males *(TOM p362)*.
* **Site:** femur, tibia, humerus; mandible more than maxilla *(TOM p362; DMR p643)*.
* **Symptoms:** pain, often for years, with localized swelling; weight loss, fever, night sweats *(TOM p362)*. DMR: usually asymptomatic except for localized swelling, though persistent pain and regional nodes are usually present *(p643)*.
* **Mucosa:** **seldom** ulcerated *(TOM p362)*; **never** ulcerated *(DMR p643)*; may be diffusely inflamed.
* **Teeth:** exceedingly loose. **Maxilla:** expansion, nasal obstruction *(TOM p362; DMR p643)*.
* **Film:** diffuse moth eaten radiolucency, infiltrative margins; periosteal bone linear, amorphous or as radiating spicules *(TOM p362; DMR p643)*.
* **Histology:** mature looking lymphocytes and large histiocytoid lymphoblasts; inflammatory infiltrate may confuse; raised LDH *(TOM p362)*.
* **Management:** surgical ablation; X-ray radiation is the treatment of choice; 5 year survival 50 to 60 percent *(TOM p362)*. DMR: excision with radiotherapy *(p643)*."""
            },
            {
                "title": "6. Mycosis Fungoides",
                "content": """T cell lymphoma with a propensity to invade the epidermis, printed as **epidermotrophism**. Middle-aged adults, males; a few millimeters to centimeters; involves nodes, spleen and liver *(TOM p362)*.

| Stage (TOM p362-363) | Features |
| :--- | :--- |
| **Eczematous** | Well-demarcated scaly erythematous patches, pruritus |
| **Plaque** | Patches become elevated red lesions |
| **Tumor** | Papules and nodules; visceral involvement |

* **Sezary syndrome:** dermatopathic T cell leukemia with exfoliative erythroderma, lymphadenopathy, hepatomegaly and splenomegaly *(TOM p363)*.
* **Oral:** tongue, palate, buccal mucosa, lip, gingiva, tonsils; indurated areas, nodules or erythematous ulceration; may be the first sign or follow treated skin lesions *(TOM p363)*.
* **Biopsy:** dense lymphoid infiltrate with irregular, convoluted nuclei described as cribriform *(TOM p363)*.
* **Early treatment:** topical nitrogen mustard, electron beam therapy, photochemotherapy (PUVA) *(TOM p363)*.
* **Extracorporeal photopheresis:** 8-methoxypsoralen is ingested; blood is removed and white cells separated, irradiated with ultraviolet light and re-infused, which raises an immune response to the abnormal lymphocytes *(TOM p363)*."""
            },
            {
                "title": "7. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Teeth pushed occlusally:** lymphoma, leukemia, Langerhans histiocytosis *(DMR p643)*.
* **B cell:** non-Hodgkin's and Burkitt's. **T cell:** mycosis fungoides *(TOM p361-363)*.

**Must-draw:** Developing molar pushed occlusally by lymphoma in its crypt, the bluish palatal mass, and the three stages of mycosis fungoides. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Three Lymphomas (TOM p361-363)",
                "headers": ["Feature", "Non-Hodgkin's", "Primary lymphoma of bone", "Mycosis fungoides"],
                "rows": [
                    ["Cell", "B-lymphocyte", "Mostly from non-Hodgkin's", "T-lymphocyte"],
                    ["Starts in", "Lymph nodes", "A single bone", "Skin"],
                    ["Oral clue", "Bluish palatal mass", "Very loose teeth, mucosa intact", "Indurated nodule or ulcer"],
                    ["Main treatment", "Chemotherapy", "Radiation", "PUVA, photopheresis"]
                ]
            }
        ],
        "must_draw": "Developing molar pushed occlusally by lymphoma, bluish palatal mass, and the three stages of mycosis fungoides.",
        "viva_questions": [
            "Which cell is affected in non-Hodgkin's lymphoma? (Answer: Usually the B-lymphocyte [TOM p361].)",
            "What is typical at diagnosis? (Answer: Widespread disease with early bone marrow involvement [TOM p361].)",
            "Name its histological types. (Answer: Nodular and diffuse [TOM p361].)",
            "Where does it usually arise in the mouth? (Answer: The tonsils [TOM p361].)",
            "Describe the palatal lesion. (Answer: Slow, painless, bluish soft tissue mass [TOM p361].)",
            "How are developing teeth affected? (Answer: Displaced in an occlusal direction and exfoliated [DMR p642].)",
            "Which three diseases displace teeth occlusally? (Answer: Lymphoma, leukemia and Langerhans histiocytosis [DMR p643].)",
            "Why may renal failure occur? (Answer: Very high urate levels in aggressive disease [TOM p362].)",
            "Which single drug is used? (Answer: Chlorambucil [TOM p362].)",
            "What is primary reticular cell sarcoma? (Answer: Primary lymphoma of bone [TOM p362].)",
            "What is its survival? (Answer: 50 to 60 percent at 5 years [TOM p362].)",
            "Name the stages of mycosis fungoides. (Answer: Eczematous, plaque and tumor [TOM p362-363].)",
            "What is Sezary syndrome? (Answer: Dermatopathic T cell leukemia with erythroderma, lymphadenopathy and hepatosplenomegaly [TOM p363].)",
            "What is the photoactive drug in photopheresis? (Answer: 8-methoxypsoralen [TOM p363].)"
        ]
    },
    {
        "id": "om_m13_burkitts_lymphoma",
        "title": "Burkitt's Lymphoma (African Jaw Lymphoma)",
        "badge": "15-Mark Essay Model",
        "category": "Oral Medicine: Cysts and Tumors",
        "reading_time": "10 min read",
        "key_points": [
            "B-cell neoplasm described by Dennis Burkitt in 1950 and linked to Epstein-Barr virus (TOM p363).",
            "African form: jaw in 75 percent; American form: abdomen (TOM p363).",
            "Peak age 6 to 9 years; doubling time under 24 hours (TOM p363).",
            "Balloon-like expansion, displaced tooth buds, lamina dura loss (TOM p364; DMR p644).",
            "Starry sky histology; dramatic response to chemotherapy (TOM p364)."
        ],
        "clinical_pearl": "A child whose jaw swells rapidly with loose teeth needs urgent referral: untreated Burkitt's lymphoma kills within 6 months, yet teeth can return to position within 1 to 2 weeks of chemotherapy (TOM p363-364).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions
* **Short Answer (from the chapter's own question list, TOM p379):** Burkitt's lymphoma.
* **Long Essay (15 Marks, predicted):** Describe the types, clinical features, radiographic features and management of Burkitt's lymphoma.
* **Short Notes (5 Marks each, predicted):** (a) Endemic versus non-endemic form; (b) Radiographic features; (c) Chemotherapy.
* **Brief Answers (2 Marks each, predicted):** (1) Starry sky appearance; (2) Causative virus; (3) Doubling time.

### Formal Verbatim Definitions
> **Burkitt's lymphoma:** "It is a lymphoreticular cell malignancy." *(TOM p363)*

> **Burkitt's lymphoma:** "This is a high grade B-cell lymphoma that differs from other B-cell lymphomas with respect to its histological appearance and clinical behavior." *(DMR p643)*

**Etiology:** Epstein-Barr virus, which also causes nasopharyngeal carcinoma and infectious mononucleosis; antibody levels are higher in patients *(TOM p363)*."""
            },
            {
                "title": "2. Endemic and Non-endemic Forms",
                "content": """### Table 13.2 *(TOM p363)*
| Feature | Endemic (African) | Non-endemic (American) |
| :--- | :--- | :--- |
| **Age** | Young children | Adolescents and young adults |
| **Nodal tissue** | Secondarily involves the extranodal tissue | Lymph nodes, lymphoid tissue and bone marrow |
| **Sex** | No sex predilection | Male predilection |
| **Jaw** | Rapidly growing mass; destroys bone, loosens teeth | Uncommon |
| **Visceral involvement** | Less frequent | Common *(abdominal viscera, testes, DMR p644)* |
| **Nerve involvement** | Maxillary and mandibular nerves not involved | Not common |
| **Antibody titer** | Negative | Positive |

**Answer:** males **2:1**, **raised EBV antibodies** in the African form, and paresthesia **may** occur. The TOM text gives males 2:1 and paresthesia of the inferior alveolar nerve as common, and higher EBV antibody levels *(p363)*; its table gives no sex predilection in the endemic form, nerves not involved and a negative titer. DMR also notes that paresthesia may occur although the nerves are not involved *(p644)*."""
            },
            {
                "title": "3. Clinical Features",
                "content": """* **Age and sex:** children, peak **6 to 9 years**; males 2:1 *(TOM p363)*.
* **Site:** maxilla more than mandible, spreading to the orbital floor; almost always the **molar area**. More than one quadrant in the African form, one in the American *(TOM p363)*.
* **Growth:** hallmark; doubling time **less than 24 hours** *(TOM p363)*.
* **Presentation:** painless swelling of the jaws, abdomen, and paraplegia; peripheral lymphadenopathy *(TOM p363)*.
* **Prognosis:** rapidly fatal untreated, death within **6 months** *(TOM p363)*.

**Oral** *(TOM p363-364; DMR p643-644)*

* Loose permanent teeth; gross facial distortion; maxillary, ethmoid and sphenoid sinuses and orbit involved.
* Gingiva and mucosa swollen, ulcerated and necrotic; teeth pushed out of their sockets; arch and occlusion deranged.
* A large mass may protrude into the mouth carrying **rootless developing permanent teeth** on its surface.
* May block the nasal passage, displace the orbital contents and erode through skin.
* After perforating bone it is held by periosteum, then spreads quickly; skin becomes tense and shiny."""
            },
            {
                "title": "4. Radiographic Features",
                "content": """| Feature | Detail |
| :--- | :--- |
| **Early** | Small scattered radiolucent foci, darker and sharper than marrow spaces *(TOM p364)* |
| **Later** | Coalesce into a multilocular **moth eaten** area *(TOM p364)* |
| **Margin** | Ill-defined, non-corticated *(TOM p364; DMR p644)* |
| **Shape** | Expands rapidly, **balloon-like** *(TOM p364; DMR p644)* |
| **Periosteum** | Sunray appearance if elevated *(TOM p364)* |
| **Teeth** | Lamina dura lost; crypts enlarged; erupted teeth and crypts grossly displaced *(TOM p364)*. Tooth bud pushed to one side of its crypt; an apical tumor makes it look as if erupting; **root development ceases** *(DMR p644)* |
| **Bone** | Outer cortex breached; inferior border thinned then destroyed; soft tissue mass beside the lesion *(TOM p364)* |
| **Maxilla** | Blurred antral shadow *(TOM p364)*; sinus, nasal floor and orbital walls destroyed, orbital contents displaced *(DMR p644)* |"""
            },
            {
                "title": "5. Diagnosis and Differential Diagnosis",
                "content": """**Histology:** monotonous sea of undifferentiated monomorphic lymphoreticular cells, abundant mitoses, hyperchromatosis, loss of cohesiveness, **starry sky** appearance *(TOM p364)*.

| Condition | How it differs |
| :--- | :--- |
| **Non-Hodgkin's lymphoma** | Older age *(TOM p364; DMR p644)* |
| **Cherubism** | Does not breach bony borders *(TOM p364)*; more internal structure, bilateral, much slower *(DMR p644)* |
| **Osteosarcoma** | Osteoblastic activity visible on film *(TOM p364; DMR p644)* |
| **Metastatic neuroblastoma, Ewing's tumor** | Listed without detail *(DMR p644)* |"""
            },
            {
                "title": "6. Management",
                "content": """* **Cyclophosphamide 40 mg/kg** as a single IV dose, repeated about **2 weeks** later. Vincristine and methotrexate have succeeded in some cases *(TOM p364)*.
* **Multiagent:** cyclophosphamide, vincristine and methotrexate are better than any single drug *(TOM p364)*.
* **Response:** dramatic; the swelling regresses and teeth return to normal position within **1 to 2 weeks** *(TOM p364)*."""
            },
            {
                "title": "7. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Under 24 hours, 6 to 9 years, 6 months, 1 to 2 weeks** *(TOM p363-364)*.
* **African jaw, American abdomen** *(TOM p363)*.

**Must-draw:** Child's jaw with ballooned expansion and displaced tooth buds, and the starry sky field. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Burkitt's Lymphoma versus Cherubism versus Osteosarcoma (TOM p354, p364; DMR p644)",
                "headers": ["Feature", "Burkitt's lymphoma", "Cherubism", "Osteosarcoma"],
                "rows": [
                    ["Growth", "Doubles in under 24 hours", "Much slower", "Doubles in 32 days"],
                    ["Cortex", "Breached", "Not breached", "Perforated"],
                    ["Internal", "Moth eaten", "More internal structure", "Tumor bone"],
                    ["Age", "6 to 9 years", "First or second decade (TOM p369)", "Mean 33 years"]
                ]
            }
        ],
        "must_draw": "Child's jaw with ballooned expansion and displaced tooth buds, and the starry sky field.",
        "viva_questions": [
            "Who described it? (Answer: Dennis Burkitt, in 1950 as printed [TOM p363].)",
            "Which cell is involved? (Answer: B-cell [TOM p363].)",
            "Which virus is implicated? (Answer: Epstein-Barr virus [TOM p363].)",
            "How often is the jaw involved in the African form? (Answer: 75 percent [TOM p363].)",
            "What dominates in the American form? (Answer: Abdominal involvement [TOM p363].)",
            "What is the peak age? (Answer: 6 to 9 years [TOM p363].)",
            "What is the doubling time? (Answer: Less than 24 hours [TOM p363].)",
            "Which part of the jaw is affected? (Answer: Almost always the molar area, maxilla more [TOM p363].)",
            "What happens to root development? (Answer: It ceases once the tumor involves the tooth [DMR p644].)",
            "What is the histological picture? (Answer: Starry sky appearance [TOM p364].)",
            "What is the cyclophosphamide dose? (Answer: 40 mg/kg IV, repeated about 2 weeks later [TOM p364].)",
            "How soon do teeth return to position? (Answer: Within 1 to 2 weeks [TOM p364].)",
            "What if untreated? (Answer: Death within 6 months [TOM p363].)",
            "How does cherubism differ? (Answer: It is bilateral, slower and does not breach the bony borders [DMR p644].)"
        ]
    },
    {
        "id": "om_m13_leukemia_acute",
        "title": "Leukemia: Classification, Etiology and Acute Leukemia",
        "badge": "15-Mark Essay Model",
        "category": "Oral Medicine: Cysts and Tumors",
        "reading_time": "15 min read",
        "key_points": [
            "Neoplastic proliferation of white cells in bone marrow with anemia, granulocytopenia and thrombocytopenia (TOM p364).",
            "Acute lymphoblastic L1 to L3; acute myeloid M1 to M7 (TOM p364; DMR p645).",
            "Acute leukemia: abrupt stormy onset, males 3:2 (TOM p365).",
            "Gingiva is boggy, hypertrophic, cyanotic and bleeds easily (TOM p365).",
            "Treatment runs in three phases: induction, consolidation and maintenance (TOM p365-366)."
        ],
        "clinical_pearl": "Boggy, bleeding gingival enlargement with pallor and petechiae is not plaque gingivitis. Signs of anemia and thrombocytopenia with gingival hypertrophy should raise suspicion of leukemia, so ask for the blood picture (TOM p365).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions
* **Long Essay (from the chapter's own question list, TOM p379):** Define leukemia. Classify and write about etiology and types. Write in detail about etiopathogenesis, clinical features, oral manifestation, radiological features, and management of acute leukemia.
* **Short Answer (same list, TOM p379):** Oral manifestations of leukemia.
* **Brief Answers (2 Marks each, predicted):** (1) Chloroma; (2) Aleukemia; (3) Leukemoid reaction; (4) Auer rods; (5) Philadelphia chromosome.

### Formal Verbatim Definitions
> **Leukemia:** "It is defined as a neoplastic proliferation of WBC in bone marrow, usually in circulating blood and sometimes in other organs such as liver, spleen and lymph nodes." *(TOM p364)*

> **Leukemia:** "It is a malignant tumor of the hematopoietic stem cells. The malignant cells displace the normal bone marrow constituents and spill out into the peripheral blood, with resultant anemia, granulocytopenia and thrombocytopenia." *(DMR p644)*

> **Acute leukemia:** "Acute leukemia is a disorder in which there is a failure of maturation of leukocytes." *(TOM p365)*

Synonym: **leucosis**. Progressive and fatal; death comes from hemorrhage and infection *(TOM p364; DMR p644)*. Abnormal cells fill the peripheral blood, but it is a **primary disorder of bone marrow** *(TOM p364)*.

Frequency, as printed: acute leukemia is "the most common type of leukemia, except in children (in whom acute lymphoblastic leukemia is more common)" *(TOM p365)*."""
            },
            {
                "title": "2. Types by Blood Picture",
                "content": """| Term | Meaning |
| :--- | :--- |
| **Stem or blast cell leukemia** | Cells too immature to be classified *(TOM p364)* |
| **Subleukemia** | Total WBC normal, leukemic cells in the peripheral blood *(TOM p364)* |
| **Aleukemia** | No abnormal leukocytes in the peripheral blood; found only in the marrow *(TOM p364)* |
| **Leukemoid reaction** | TOM: peripheral blood of a **non-leukemic patient** resembles leukemia *(p364)*. DMR: peripheral picture is non-leukemic but the patient gives clinical signs of leukemia *(p644)*. Absolute neutrophil count stays above **30,000/mm3** in both |"""
            },
            {
                "title": "3. Classification",
                "content": """### Acute Lymphoblastic *(TOM p364; DMR p645)*
| Class | Features |
| :--- | :--- |
| **L1** | Principally pediatric; small cells, round nuclei |
| **L2** | Principally adult; cells of varied size, sharp in features, nuclei often cleft |
| **L3 (Burkitt's)** | Homogenous large cells; round to oval nuclei, prominent nucleoli |

### Acute Non-lymphoblastic or Myeloid *(TOM p364; DMR p645)*
| Class | Features |
| :--- | :--- |
| **M1 Myeloblastic, without maturation** | Myeloblasts with distinct nucleoli (printed "distant"), few granules |
| **M2 Myeloblastic, with maturation** | Myeloblasts and promyelocytes; **Auer rods** |
| **M3 Promyelocytic** | Hypergranular promyelocytes, often with Auer rods |
| **M4 Myelomonocytic** | Myelocytic and monocytic differentiation; peripheral monocytosis |
| **M5 Monocytic** | Promonocytes or undifferentiated blasts |
| **M6 Erythroleukemia** | Bizarre, multinucleated, megaloblastic erythroblasts |
| **M7 Megakaryocytic** | Pleomorphic undifferentiated blasts with anti-platelet antibodies; myelofibrosis |

### Chronic *(TOM p364-365; DMR p645)*
* **Lymphatic** (lymphogenous, lymphocytic): lymphocyte series.
* **Myeloid** (myelogenous, myelocytic): granulocyte series."""
            },
            {
                "title": "4. Etiology",
                "content": """| Factor (TOM p365) | Detail |
| :--- | :--- |
| **Virus** | Epstein-Barr, herpes-like virus, HTLV (human T-cell leukemia virus) |
| **Radiation** | Over **100 rads** significantly raises the risk; radiologists, Japanese exposed to the atomic blast, X-radiation for rheumatoid spondylitis |
| **Chemicals** | Aniline dyes, benzene, phenylbutazone; pancytopenia precedes leukemia (printed as "due to marrow hyperplasia") |
| **Anticancer drugs** | Melphalan and chlorambucil; usually acute myelocytic |
| **Genetic** | Philadelphia chromosome in about **15 percent** of acute lymphocytic leukemia; if one identical twin develops leukemia before 6 years, the risk to the other is **20 percent** |
| **Immunological deficiency syndromes** | Wiskott-Aldrich, Down's, Bloom, Schwabach (as printed), Klinefelter's |

DMR adds that most cases are associated with **nonrandom chromosomal abnormalities** *(p644)*."""
            },
            {
                "title": "5. Acute Leukemia: Etiopathogenesis",
                "content": """1. A **block in differentiation** of leukemic and stem cells; blasts accumulate from failure of maturation.
2. Blasts in the marrow **suppress normal hematopoietic stem cells**, partly by physical replacement; the mechanism is not fully understood.
3. Clinical signs result from the **paucity of normal red cells, white cells and platelets** *(TOM p365)*."""
            },
            {
                "title": "6. Acute Leukemia: Clinical Features",
                "content": """* **Age and sex:** children and young adults, 15 to 39 years; males 3:2; the lymphoblastic type is seen in children *(TOM p365)*.
* **Onset:** abrupt and stormy, pyrexia, splenic enlargement *(TOM p365)*.
* **Symptoms:** weakness, fever, headache, generalized node swelling, petechiae; bone pain and tenderness from marrow expansion with infiltration of the subperiosteum *(TOM p365)*.
* **Central nervous system:** headache, vomiting, nerve palsies from meningeal spread; more in children and in the lymphoblastic type *(TOM p365)*.
* **Signs:** pallor, dyspnea, fatigue, ecchymosis, epistaxis, melena; later hepatosplenomegaly; cervical lymphadenopathy secondary to pharyngeal sepsis *(TOM p365)*.
* **Leukostasis:** intravascular clumping of blasts in the small vessels of the brain; with thrombocytopenia it can cause intracranial and subarachnoid hemorrhage *(TOM p365)*.
* **Infection:** lungs, urinary tract, skin, mouth, rectum, upper respiratory tract *(TOM p365)*.
* **Chloroma:** localized tumor of leukemic cells whose surface turns **green** on exposure to light because of myeloperoxidase *(TOM p365; DMR p645)*."""
            },
            {
                "title": "7. Oral Manifestations",
                "content": """* **Nodes:** submental, cervical, pre- and postauricular; enlarged and tender *(TOM p365)*.
* **Symptoms:** numb lower lip and chin; **toothache** from leukemic infiltration of the pulp *(TOM p365)*.
* **Mucosa:** pallor, ulceration with necrosis, petechiae, ecchymosis, bleeding; massive necrosis of lingual mucosa with sloughing *(TOM p365)*.
* **Gingiva:** hypertrophy and cyanosis, from leukemic infiltration or local irritants; **boggy, edematous, deep red**, bleeds easily from ulcerated sulcus epithelium *(TOM p365)*.
* **Teeth:** mobile. **Lip:** crusting *(TOM p365)*.
* **Infection:** candidal, viral and bacterial; serious and potentially fatal *(TOM p365)*."""
            },
            {
                "title": "8. Diagnosis and Management",
                "content": """**Laboratory** *(TOM p365)*: total WBC printed as under 1 × 10⁶ to 5000 × 10⁶ per cu mm or more; many immature granulocytes, lymphatic precursors or stem cells; hypercellular marrow replaced by blasts; normochromic anemia, thrombocytopenia, fewer working neutrophils.

### Table 13.3: Drugs Used in Leukemia *(TOM p366)*
| Phase | Lymphoblastic | Myeloid |
| :--- | :--- | :--- |
| **Induction** | Vincristine (IV), prednisone (oral), L-asparaginase (IV, printed "A-"), daunorubicin (IV), methotrexate (intrathecal) | Daunorubicin (IV), cytosine arabinoside (IV), etoposide (IV), thioguanine (oral) |
| **Consolidation** | Daunorubicin (IV), cytosine arabinoside (IV), etoposide (IV) | Cytosine arabinoside (IV), amsacrine (IV), mitoxantrone (IV) |
| **Maintenance** | Prednisone (oral), vincristine (IV), mercaptopurine (oral), methotrexate (oral) | None listed |

### Phases
1. **Induction** *(TOM p365)*: vincristine **1.4 mg/m² every week for 1 month**, L-asparaginase **600 units/m² biweekly for 1 month**, prednisone **40 mg/m² orally daily for 1 month**. Non-lymphoblastic type: daunorubicin, cytarabine and 6-thioguanine. Given in pulses to reduce toxicity.
2. **Consolidation** *(TOM p366)*: daunorubicin, mercaptopurine, cytarabine and methotrexate, the last two also intrathecally, with cranial irradiation to clear the central nervous system; radiation with methotrexate lowers the risk of relapse there.
3. **Maintenance** *(TOM p366)*: repeating cycles at lower dose until **two or three years** are completed.

### Supportive Care *(TOM p366)*
* **Transplantation:** allogenic marrow from an HLA identical twin after ablative irradiation and chemotherapy.
* **Allopurinol** prevents hyperuricemia; given before anti-leukemic agents.
* Red cell and platelet transfusion; aminoglycosides with cephalosporin.
* **Gingival bleeding:** remove irritants by scaling; direct pressure with absorbable gelatin or collagen sponge, topical thrombin.
* **Oral ulcers:** povidone iodine solution, chlorhexidine or tetracycline rinses.
* **Psychological support:** delusion, hallucination and paranoia are not uncommon in marrow failure."""
            },
            {
                "title": "9. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Three failures:** anemia (pallor), granulocytopenia (infection), thrombocytopenia (bleeding) *(TOM p364)*.
* **Green tumor** = chloroma *(TOM p365)*.
* **Auer rods** = M2, M3 *(TOM p364)*.

**Must-draw:** Marrow filled with blasts leading to three failures and their oral signs, with a classification tree. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Acute versus Chronic Leukemia (TOM p365-367; DMR p645)",
                "headers": ["Feature", "Acute", "Chronic"],
                "rows": [
                    ["Age", "Children and young adults", "Older age group"],
                    ["Onset", "Abrupt, stormy", "Insidious; found on routine examination"],
                    ["Cells", "Immature blasts", "Differentiated white cells"],
                    ["Course", "Abrupt and stormy; needs three phases of treatment", "Prolonged even without therapy"]
                ]
            },
            {
                "title": "Subleukemia, Aleukemia and Leukemoid Reaction (TOM p364)",
                "headers": ["Term", "Total WBC", "Leukemic cells in blood"],
                "rows": [
                    ["Subleukemia", "Normal", "Present"],
                    ["Aleukemia", "Not stated", "Absent, only in marrow"],
                    ["Leukemoid reaction", "Neutrophils above 30,000/mm3", "Patient is non-leukemic"]
                ]
            }
        ],
        "must_draw": "Marrow filled with blasts leading to anemia, granulocytopenia and thrombocytopenia with their oral signs, and a classification tree.",
        "viva_questions": [
            "Define leukemia. (Answer: Neoplastic proliferation of WBC in bone marrow, usually in circulating blood and sometimes in other organs [TOM p364].)",
            "What is aleukemia? (Answer: No abnormal leukocytes in the peripheral blood, only in the marrow [TOM p364].)",
            "What is subleukemia? (Answer: Normal total WBC with leukemic cells in the blood [TOM p364].)",
            "What is the neutrophil count in a leukemoid reaction? (Answer: Above 30,000/mm3 [TOM p364].)",
            "Which class is Burkitt's type? (Answer: L3 [TOM p364].)",
            "Where are Auer rods seen? (Answer: M2 and often M3 [TOM p364].)",
            "What radiation dose raises the risk? (Answer: Over 100 rads [TOM p365].)",
            "What is the twin risk? (Answer: 20 percent if one identical twin is affected before 6 years [TOM p365].)",
            "What is chloroma? (Answer: A localized tumor of leukemic cells that turns green in light from myeloperoxidase [TOM p365].)",
            "Why is there toothache? (Answer: Leukemic infiltration of the pulp [TOM p365].)",
            "Describe the gingiva. (Answer: Hypertrophic, boggy, edematous, deep red or cyanotic, and bleeds easily [TOM p365].)",
            "What is leukostasis? (Answer: Clumping of leukemic blasts in small vessels of the brain [TOM p365].)",
            "Name the three phases of treatment. (Answer: Induction, consolidation and maintenance [TOM p365-366].)",
            "Why is allopurinol given? (Answer: To prevent hyperuricemia from leukemic cell breakdown [TOM p366].)",
            "Why is the cranium irradiated? (Answer: To eradicate disease from the central nervous system [TOM p366].)"
        ]
    },
    {
        "id": "om_m13_chronic_leukemia_dental",
        "title": "Chronic Leukemia, Radiographic Features and Dental Care in Leukemia",
        "badge": "Short Essay Model",
        "category": "Oral Medicine: Cysts and Tumors",
        "reading_time": "11 min read",
        "key_points": [
            "Chronic myeloid leukemia: 35 to 60 years, Philadelphia chromosome, splenomegaly (TOM p366).",
            "Chronic lymphatic leukemia: B lymphocytes, males over 45, stages A, B and C (TOM p367).",
            "Gingival hypertrophy is the commonest oral finding in the lymphatic type (TOM p367).",
            "Film: patchy ill-defined radiolucency, lamina dura loss, displaced developing teeth (TOM p367-368; DMR p646).",
            "Platelet transfusion and intravenous antibiotics before dental treatment (TOM p368)."
        ],
        "clinical_pearl": "Generalized bone loss with loose teeth and lost lamina dura, but no matching local cause, calls for a blood picture before periodontal surgery (TOM p368; DMR p646).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions
* **Short Answer (from the chapter's own question list, TOM p379):** Oral manifestations of leukemia.
* **Short Notes (5 Marks each, predicted):** (a) Chronic myeloid leukemia; (b) Chronic lymphatic leukemia; (c) Radiographic features of leukemia; (d) Dental management of a leukemic patient.
* **Brief Answers (2 Marks each, predicted):** (1) Hairy cell leukemia; (2) Stages of chronic lymphatic leukemia; (3) Busulfan dose.

### Formal Verbatim Definitions
> **Chronic leukemia:** "Chronic leukemia is characterized by the presence of large leukemic cells and differentiated WBCs in the bone marrow, peripheral blood and other tissues. It has a prolonged clinical course even without therapy." *(TOM p366)*

> **Chronic lymphatic leukemia:** "It is a slowly progressing malignancy involving lymphocytes. It is characterized by the accumulation of long-lived, non-functional B lymphocytes." *(TOM p367)*"""
            },
            {
                "title": "2. Chronic Myeloid Leukemia",
                "content": """* **Marker:** Philadelphia chromosome. **Age:** 35 to 60 years *(TOM p366)*.
* **Onset:** often found on routine examination as splenomegaly or a raised count *(TOM p366)*.
* **Symptoms:** slowly advancing anemia, weight loss, prominent abdomen, left upper quadrant discomfort; acute pain from **splenic infarction** *(TOM p366-367)*.
* **Signs:** petechiae, ecchymosis, hemorrhage; liver may be enlarged, **lymph nodes normal** *(TOM p367)*.
* **Blood** *(TOM p367)*: normocytic normochromic anemia; WBC printed as 50 × 10⁶ to 500 × 10⁶ per cu mm; mature leukocytes with few immature; platelets often high at first, falling with treatment.

**Management** *(TOM p367)*

* **Busulfan 4 mg daily orally**, or 50-100 mg spaced 2 to 3 weeks apart; for 12 to 18 weeks. Stop when WBC is between 10 × 10⁶ and 20 × 10⁶ per cu mm (as printed), or marrow aplasia may follow.
* **Combination:** busulfan 2 mg daily with mercaptopurine 50 mg daily or thioguanine 80 mg daily.
* Radiotherapy and splenectomy."""
            },
            {
                "title": "3. Chronic Lymphatic Leukemia",
                "content": """* **Age and sex:** males, mostly over 45 years; very insidious *(TOM p367)*.
* **Symptoms:** tiredness, ill health or none; pallor, weakness, dyspnea, purpura *(TOM p367)*.
* **Signs:** moderate, firm, rubbery, discrete nodes (cervical, axillary, inguinal); palpable liver and spleen; infection as the B cells are non-functional; skin nodules, malabsorption, pulmonary obstruction, nervous system compression *(TOM p367)*.

| Stage (TOM p367) | Lymphoid areas | Anemia or thrombocytopenia |
| :--- | :--- | :--- |
| **A** | Less than three | No |
| **B** | More than three | No |
| **C** | Any number | Yes |

**Oral** *(TOM p367)*

* **Gingival hypertrophy** is commonest; ulceration, necrosis, gangrenous degeneration, dark brown exudate, foul fetor oris.
* Tongue swollen and dark; regional lymphadenopathy.
* Rapid loosening of teeth from necrosis of the periodontal ligament; alveolar bone destruction in some.

**Blood:** mild anemia, many small lymphocytes, rare lymphoblasts that increase terminally; WBC up to 1000 × 10⁶ per cu mm as printed *(TOM p367)*.

**Management** *(TOM p367)*

* Rest, good food and exercise.
* **Chlorambucil 6-10 mg/day** for 14 days with a break of 14 days; **cyclophosphamide 2-3 mg/kg IV** for 6 days.
* Combination: cyclophosphamide, doxorubicin, vincristine and prednisone.
* Radiotherapy for large granular masses that cause symptoms: very small doses, printed as only 150 rads over five weeks, are very effective and may induce remission.
* **Prednisone 40 mg daily**, then 25-50 mg daily, if the marrow is severely involved."""
            },
            {
                "title": "4. Radiographic Features of Leukemia",
                "content": """| Feature | Detail |
| :--- | :--- |
| **Distribution** | Whole body, a marrow malignancy *(TOM p367)*; jaws mostly near **developing teeth**, usually bilateral; may sit around an apex like rarefying osteitis *(DMR p645-646)* |
| **Margins** | Ill-defined patchy radiolucencies that coalesce *(TOM p367; DMR p646)* |
| **Alveolar bone** | Commonest manifestation: transverse lucent lines or irregular loss, **moth eaten** *(TOM p368)* |
| **Sclerosis** | Alone or with destruction *(TOM p368)* |
| **Periosteum** | Thin white line parallel to the shaft, separated by a dark line, **onion peel** *(TOM p368)*; a single layer, without expansion *(DMR p646)* |
| **Teeth** | Developing teeth displaced *(TOM p368)*, occlusally or into the mouth before root formation, with premature loss *(DMR p646)*; stand out against osteopenic bone *(DMR p646)* |
| **Lamina dura** | Lost, with loose teeth *(TOM p368)*; follicle outlines and crestal bone lost *(DMR p646)* |
| **Chloroma** | Mass that may behave like a localized malignant tumor *(TOM p367; DMR p646)*; rare in the jaws *(DMR p646)* |
| **Skull** | Rarely involved; may show areas of bone destruction *(TOM p368)* |
| **Jawbone** | Generalized bone loss *(TOM p368)* |
| **MRI** | The additional imaging listed. In the figured case, a 42 year old with numbness of the left jaw, contrast MRI showed diffuse enhancement also in the surrounding soft tissue and high signal in the maxillary marrow *(DMR p646)* |

**Differential diagnosis:** metabolic disorders and lymphoma, by blood picture *(TOM p368; DMR p646)*; neuroblastoma; rarefying osteitis, where leukemia shows no apparent local cause *(DMR p646)*."""
            },
            {
                "title": "5. Variants",
                "content": """* **Hairy cell leukemia:** variant of the lymphatic type; massive splenomegaly (hepatomegaly less common), severe neutropenia, monocytopenia; hairy cells look like a cross between lymphocytes and monocytes; adult males *(TOM p368)*.
* **Prolymphocytic leukemia:** massive splenomegaly, little lymphadenopathy, very high WBC; large lymphocyte with a prominent nucleus *(TOM p368)*.
* **Aleukemic leukemia:** peripheral WBC normal or subnormal; immature leukocytes may be present *(TOM p368)*."""
            },
            {
                "title": "6. Dental Considerations",
                "content": """1. **Gingival bleeding:** remove local irritants; direct pressure; absorbable gelatin, collagen sponge, topical thrombin, microfibrillar collagen *(TOM p368)*.
2. **Platelet transfusion** if local measures fail *(TOM p368)*.
3. **Before any dental treatment:** platelet transfusion and an intravenous combination of antibiotics *(TOM p368)*.

DMR: chemotherapy with or without allogenic or autologous bone marrow transplantation *(p646)*."""
            },
            {
                "title": "7. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Myeloid: big spleen, normal nodes. Lymphatic: rubbery nodes** *(TOM p367)*.
* **Units:** the WBC counts are printed "10⁶ per cu mm"; quote them with the page.

**Must-draw:** Jaw with patchy lucencies, lost lamina dura, a tooth germ pushed occlusally and a single periosteal line, beside a chart of stages A, B and C. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Chronic Myeloid versus Chronic Lymphatic Leukemia (TOM p366-367)",
                "headers": ["Feature", "Myeloid", "Lymphatic"],
                "rows": [
                    ["Age", "35 to 60 years", "Over 45 years, males"],
                    ["Cell", "Granulocyte series", "Non-functional B lymphocytes"],
                    ["Marker", "Philadelphia chromosome", "Small lymphocytes"],
                    ["Nodes", "Normal", "Enlarged, rubbery"],
                    ["First drug", "Busulfan", "Chlorambucil"]
                ]
            }
        ],
        "must_draw": "Jaw with patchy lucencies, lost lamina dura, a tooth germ pushed occlusally and a single periosteal line; chart of stages A, B and C.",
        "viva_questions": [
            "Which chromosome marks chronic myeloid leukemia? (Answer: Philadelphia chromosome [TOM p366].)",
            "What causes the acute left abdominal pain? (Answer: Infarction of the spleen [TOM p367].)",
            "State the busulfan dose. (Answer: 4 mg daily orally, or 50-100 mg spaced 2 to 3 weeks apart [TOM p367].)",
            "Which cell accumulates in the lymphatic type? (Answer: Long-lived, non-functional B lymphocytes [TOM p367].)",
            "What is stage C? (Answer: Anemia or thrombocytopenia regardless of the number of lymphoid areas [TOM p367].)",
            "What is the commonest oral finding? (Answer: Hypertrophy of the gingiva [TOM p367].)",
            "Why do teeth loosen quickly? (Answer: Necrosis of the periodontal ligament [TOM p367].)",
            "State the chlorambucil dose. (Answer: 6-10 mg/day for 14 days, then 14 days off [TOM p367].)",
            "What is the commonest film manifestation? (Answer: Destruction of alveolar bone [TOM p368].)",
            "Where in the jaws is it seen most? (Answer: Areas of developing teeth [DMR p646].)",
            "Does leukemia expand bone? (Answer: No [DMR p646].)",
            "What is hairy cell leukemia? (Answer: A variant of chronic lymphatic leukemia with splenomegaly, neutropenia and hairy cells [TOM p368].)",
            "What is needed before dental treatment? (Answer: Platelet transfusion and combined intravenous antibiotics [TOM p368].)"
        ]
    },
    {
        "id": "om_m13_multiple_myeloma_plasmacytoma",
        "title": "Multiple Myeloma, Solitary Myeloma and Plasmacytoma",
        "badge": "15-Mark Essay Model",
        "category": "Oral Medicine: Cysts and Tumors",
        "reading_time": "14 min read",
        "key_points": [
            "Malignant neoplasm of plasma cells of the bone marrow with widespread skeletal involvement (TOM p368; DMR p646).",
            "Age 40 to 70 years, male to female 4:1 (TOM p368).",
            "Punched-out radiolucencies without cortication; angle of the mandible (TOM p368-369).",
            "Bence Jones protein in urine; Russell bodies; cartwheel nuclei (TOM p368-369).",
            "Renal failure is the common cause of death; oral amyloidosis is a complication (TOM p368-369)."
        ],
        "clinical_pearl": "An older man with low back pain, anemia, a numb jaw and an enlarged tongue studded with small garnet nodules should have his serum proteins, urine and skull film checked for myeloma (TOM p369; DMR p647).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions
* **Short Answer (from the chapter's own question list, TOM p379):** Multiple myeloma.
* **Long Essay (15 Marks, predicted):** Describe the clinical features, oral manifestations, radiographic features, investigations and management of multiple myeloma.
* **Short Notes (5 Marks each, predicted):** (a) Plasmacytoma; (b) Bence Jones protein; (c) Punched-out lesions, differential diagnosis.
* **Brief Answers (2 Marks each, predicted):** (1) Russell bodies; (2) Oral amyloidosis; (3) Solitary myeloma; (4) Paraprotein.

### Formal Verbatim Definitions
> **Multiple myeloma:** "It is a malignant neoplasm of plasma cells of the bone marrow with widespread involvement of the skeletal system, including the skull and jaws." *(TOM p368; DMR p646)*

> **Plasmacytoma:** "Plasmacytoma is unifocal, monoclonal and neoplastic proliferation of plasma cell arising within the bone." *(TOM p370)*

> **DMR distinction:** "Single lesions are called plasmacytoma, and multiple lesions are called multiple myeloma." *(DMR p646)*

Synonym: **myelomatosis** *(TOM p368)*. Thought to be multicentric in origin *(TOM p368)*. A fatal systemic malignancy *(DMR p646)*."""
            },
            {
                "title": "2. Origin",
                "content": """* Plasma cells come from B-cells and make immunoglobulin with heavy and light chains. In myeloma a **single clone** of abnormal cells makes one monoclonal protein, the **paraprotein** *(TOM p368)*.
* Sometimes only light chains are produced, and appear in urine as **Bence Jones proteinuria** *(TOM p368)*."""
            },
            {
                "title": "3. Clinical Features",
                "content": """| Feature | Detail |
| :--- | :--- |
| **Age and sex** | 40 to 70 years, 4:1 males *(TOM p368)*; 35 to 70 years, men *(DMR p646)* |
| **Bones** | Skull, clavicle, vertebrae, ribs, pelvis, femur, jaws *(TOM p368; DMR p646)* |
| **Pain** | Early; on motion or pressure; worse with exercise, better with rest *(TOM p368)*; lower back pain *(DMR p647)* |
| **Fracture** | Spontaneous *(TOM p368)* |
| **Bleeding** | From anemia and thrombocytopenia; abnormal globulins bind coagulation factors and raise blood viscosity *(TOM p368)* |
| **Infection** | Abnormal immunoglobulin *(TOM p368)* |
| **Hypercalcemia** | Vomiting, nephrocalcinosis, lethargy, drowsiness, coma *(TOM p368)* |
| **Death** | Commonly **renal failure** from abnormal protein in renal tissue *(TOM p368)* |
| **General** | Fatigue, weight loss, fever *(DMR p647)* |"""
            },
            {
                "title": "4. Oral Manifestations",
                "content": """* **Site:** mandible more than maxilla, especially the **angle**, with its greater marrow content; TMJ lesions reported *(TOM p368)*; ramus, angle and posterior body; also posterior maxilla *(DMR p647)*.
* **Symptoms:** pain, swelling, numb jaw; epulis formation; unexplained tooth mobility *(TOM p368)*.
* **Swelling:** ulcerated, rounded, bluish red, like a peripheral giant cell lesion; rubbery expansion; tender; **eggshell crackling** *(TOM p368; DMR p647)*. Chronic trauma leaves an inflamed, ulcerated necrotic surface *(TOM p368)*.
* **Marrow signs:** pallor, intraoral hemorrhage, infection *(TOM p368)*.
* **Hemorrhage:** TOM, caused by thrombocytopenia *(p369)*; DMR prints that excessive hemorrhage may cause thrombocytopenia *(p647)*.
* **Oral amyloidosis:** tongue enlarged and studded with small **garnet-colored** enlargements, also lips and cheeks; speech, mastication and swallowing impaired; gingival soreness, dentures not tolerated *(TOM p369)*.
* **Hairy leukoplakia and candidiasis** in rare cases, as the disease is immunosuppressive *(TOM p369)*."""
            },
            {
                "title": "5. Radiographic Features",
                "content": """| Feature | Detail |
| :--- | :--- |
| **Site** | Usually bilateral; mandibular posterior region and ramus; may become confluent *(TOM p369)* |
| **Punched-out lesion** | Small, rounded, discrete radiolucency, typically in the skull *(TOM p369)* |
| **Margin** | Well defined, no circumferential sclerosis; some with a thin sclerotic rim or opacification *(TOM p369)*; not corticated, sometimes ragged or infiltrative *(DMR p647)* |
| **Shape, size** | Oval or cystic; few millimeters to centimeters *(TOM p369)*; merging gives multilocularity *(DMR p647)* |
| **Teeth** | Look **too opaque** against osteopenic bone *(TOM p369; DMR p647)*. A periapical lesion may resemble inflammatory disease *(DMR p647)* |
| **Lamina dura** | Lost with follicle cortex, as in hyperparathyroidism *(TOM p369; DMR p647)* |
| **Cortex** | Lower border thinned; **endosteal scalloping** *(TOM p369)*; canal cortex lost *(DMR p647)* |
| **Periosteum** | Reaction uncommon; a single opaque line, rarely sunray *(DMR p648)* |
| **Soft tissue** | Smooth bordered masses in jaws and nasopharynx *(TOM p369; DMR p647)* |"""
            },
            {
                "title": "6. Laboratory Diagnosis",
                "content": """* **Biopsy:** round or ovoid plasma cells, eccentric nuclei with chromatin in a **cartwheel or checkerboard** pattern; **Russell bodies** *(TOM p369)*.
* **Urine:** Bence Jones protein, which coagulates when urine is heated at **40 degrees Celsius** *(TOM p369)*.
* **Blood** *(DMR p647)*: anemia with normal WBC and platelet count; raised ESR; monoclonal immunoglobulin; reversed albumin globulin ratio; serum protein **8 to 16 gm percent**. TOM instead lists thrombocytopenia *(p368)*.
* **Marrow:** more plasma cells *(DMR p647)*."""
            },
            {
                "title": "7. Differential Diagnosis",
                "content": """| Condition | How it differs |
| :--- | :--- |
| **Metastatic carcinoma** | Less common; no definitive serum findings; history of an earlier tumor *(TOM p369; DMR p648)* |
| **Histiocytosis X** | Children; ragged, vague margins *(TOM p369; DMR p648)* |
| **Cherubism** | First or second decade; multilocular or unilocular, elliptical, without well circumscribed or hyperostotic borders *(TOM p369; DMR p648)* |
| **Advanced osteomyelitis** | Visible cause *(TOM p369)*; sclerosis of adjacent bone *(DMR p648)* |
| **Simple bone cyst** | May be bilateral; partly corticated, interdigitates between roots, younger *(TOM p369; DMR p648)* |
| **Hyperparathyroidism** | Abnormal blood chemistry; brown tumors look very similar *(DMR p648)* |
| **Thalassemia, Gaucher's disease, oxalosis** | Medical history *(DMR p648)* |"""
            },
            {
                "title": "8. Management",
                "content": """* **Chemotherapy:** melphalan and cyclophosphamide *(TOM p369)*.
* **Anemia, hypercalcemia, renal damage (urgent):** alkalinize urine with oral bicarbonate, high fluid intake, corticosteroids, possibly mithramycin *(TOM p369)*.
* **Blood transfusion** if hemoglobin is less than **10 g/dL** *(TOM p369)*.
* **Stem cell autotransplant** *(TOM p369)*; autologous or allogenic marrow *(DMR p648)*.
* **Radiotherapy** for localized pain and fractures *(TOM p369)*, and palliation *(DMR p648)*.
* **Bisphosphonates** reduce bone pain and skeletal events; alpha-interferon may prolong the plateau phase; inorganic fluoride phosphate reduces bone pain *(TOM p369)*."""
            },
            {
                "title": "9. Solitary Myeloma and Plasmacytoma",
                "content": """**Solitary myeloma:** usually a single bone, for a long period; the blood and biochemical changes are absent, no anemia, normal serum protein. Other symptoms are the same as in multiple myeloma *(TOM p369)*.

### Plasmacytoma
* Also called plasma cell myeloma; least aggressive of the plasma cell neoplasms *(TOM p370)*.
* **Extramedullary:** nasopharynx, nasal cavity, paranasal sinuses, rarely the mouth *(TOM p370; DMR p648)*.
* **Age and sex:** mean 51 years, males *(TOM p370)*; fifth decade *(DMR p648)*.
* **Site:** nares, tonsil, palate, tongue, gingivae, floor of mouth; pleura, mediastinum, thyroid, ovary, intestine, kidney, skin *(TOM p370)*.
* **Signs:** pain, swelling, fractures; sessile or polypoid **reddish** masses that become lobulated and ulcerate; regional metastasis in a few *(TOM p370; DMR p648)*.
* **Oral:** rare in the jaws; pain is not prominent unless bone is invaded; bleeding and ulceration of the mucosa *(TOM p370)*.
* **Laboratory:** densely packed plasma cells, indistinguishable from the bony lesion of multiple myeloma, Russell bodies, Bence Jones protein, hyperglobulinemia and anemia *(TOM p370; DMR p648)*.

| Radiographic form | Features |
| :--- | :--- |
| **Destructive** (like metastasis) | No new bone. Margin clear or infiltrative; flat bone lesion **saucer-shaped** with undulating margins *(TOM p370)*; infiltrative, printed **sausage shaped** *(DMR p648)* |
| **Expansile** (like giant cell tumor) | Well demarcated, sometimes corticated; complete subperiosteal bony cover; trabeculae thin to coarse *(TOM p370; DMR p648)* |

* **Management:** radiotherapy **4000 cGy**; conservative excision in some *(TOM p370)*. DMR: surgery *(p648)*."""
            },
            {
                "title": "10. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Punched out, no rim, too opaque teeth** *(TOM p369)*.
* **Light chains in urine** are Bence Jones protein *(TOM p368)*.
* **Solitary myeloma: blood normal** *(TOM p369)*.

**Must-draw:** Lateral skull with punched-out lesions, a plasma cell with a cartwheel nucleus, and an M-protein to urine flow. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Multiple Myeloma versus Solitary Myeloma versus Plasmacytoma (TOM p368-370)",
                "headers": ["Feature", "Multiple myeloma", "Solitary myeloma", "Plasmacytoma"],
                "rows": [
                    ["Lesions", "Many bones", "Single bone", "Unifocal, bone or soft tissue"],
                    ["Age", "40 to 70 years", "Not stated", "Mean 51 years"],
                    ["Blood", "Anemia, paraprotein", "Normal", "Hyperglobulinemia, anemia"],
                    ["Treatment", "Melphalan, cyclophosphamide", "Not stated", "4000 cGy radiotherapy"]
                ]
            },
            {
                "title": "Multiple Myeloma versus Metastatic Carcinoma (TOM p343, p369; DMR p632, p648)",
                "headers": ["Feature", "Multiple myeloma", "Metastatic carcinoma"],
                "rows": [
                    ["Margin", "Better circumscribed, punched out", "Irregular, invasive"],
                    ["Serum", "Monoclonal protein", "No definitive finding"],
                    ["Urine", "Bence Jones protein", "Not mentioned"],
                    ["History", "Bone pain, anemia", "Treatment of an earlier tumor"],
                    ["Frequency", "More common", "Less common"]
                ]
            }
        ],
        "must_draw": "Lateral skull with punched-out lesions, a plasma cell with cartwheel nucleus, and the flow from paraprotein to Bence Jones proteinuria and renal failure.",
        "viva_questions": [
            "Which cell is neoplastic in myeloma? (Answer: Plasma cell of the bone marrow [TOM p368].)",
            "Age and sex ratio? (Answer: 40 to 70 years, males 4:1 [TOM p368].)",
            "What is Bence Jones protein? (Answer: Light chains excreted in the urine [TOM p368].)",
            "At what temperature does it coagulate? (Answer: 40 degrees Celsius [TOM p369].)",
            "What is the usual cause of death? (Answer: Renal failure [TOM p368].)",
            "Which jaw site is commonest and why? (Answer: Angle of the mandible, for its greater marrow content [TOM p368].)",
            "Describe the classic film sign. (Answer: Small rounded discrete punched-out radiolucencies [TOM p369].)",
            "What is oral amyloidosis? (Answer: Enlarged tongue studded with small garnet-colored enlargements [TOM p369].)",
            "Describe the nucleus. (Answer: Eccentric, with cartwheel or checkerboard chromatin [TOM p369].)",
            "What is the serum protein level? (Answer: 8 to 16 gm percent [DMR p647].)",
            "Why do teeth look too opaque? (Answer: The surrounding bone has lost mineral [TOM p369].)",
            "When is blood transfused? (Answer: Hemoglobin less than 10 g/dL [TOM p369].)",
            "How does solitary myeloma differ? (Answer: Single bone, with normal blood and serum protein [TOM p369].)",
            "What are the two forms of plasmacytoma on film? (Answer: Destructive and expansile [TOM p370].)",
            "What is the radiotherapy dose for plasmacytoma? (Answer: 4000 cGy [TOM p370].)"
        ]
    },
    {
        "id": "om_m13_radiotherapy_equipment",
        "title": "Radiotherapy of Oral Cancer I: Beams, Teletherapy, Brachytherapy and Isotopes",
        "badge": "15-Mark Essay Model",
        "category": "Oral Medicine: Cysts and Tumors",
        "reading_time": "15 min read",
        "key_points": [
            "Three modalities: teletherapy, brachytherapy and radioactive isotopes (TOM p371).",
            "Cobalt 60 gives gamma rays of 1.17 to 1.33 MeV with a half life of 5.27 years (TOM p371).",
            "Megavoltage spares skin, has a sharper penumbra and less osteoradionecrosis than orthovoltage (TOM p371-372).",
            "Electrons deposit a uniform dose to a set depth, then almost none (TOM p372).",
            "Brachytherapy obeys the inverse square law: mould, interstitial, intracavitary (TOM p373)."
        ],
        "clinical_pearl": "Orthovoltage dose is taken up preferentially by bone, so a patient treated that way carries a higher risk of osteoradionecrosis of the mandible than one treated by megavoltage (TOM p371-372).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted)
* **Long Essay (15 Marks):** Discuss the role of radiotherapy in oral cancer. Describe the equipment and types of radiation used.
* **Short Notes (5 Marks each):** (a) Megavoltage versus orthovoltage; (b) Cobalt 60 unit; (c) Brachytherapy; (d) Radioactive isotopes; (e) Electron beam therapy.
* **Brief Answers (2 Marks each):** (1) Bragg's peak; (2) Skin sparing; (3) Penumbra; (4) Half life of iodine-131.

**Before treatment** *(TOM p370)*: histological confirmation; delineate the extent; assess fitness, as patients are often elderly with other chronic illness and at risk of malignant disease of the respiratory or digestive tract; record details, with photographs to judge response; palpate adjacent structures. Oral cancer is treated by surgery, radiotherapy, chemotherapy or a combination; laser, hormonal therapy and hyperthermia are developing."""
            },
            {
                "title": "2. Advantages, Disadvantages and Indications",
                "content": """| Advantages (TOM p370) | Disadvantages (TOM p370) |
| :--- | :--- |
| Avoids a major surgical procedure | Risk of post-irradiation osteoradionecrosis |
| No cosmetic or functional defect | Harms soft tissue and salivary glands |
| Treats early spread to cervical nodes | Re-treatment after failure is not very successful |
| Treats multiple lesions at different sites together | |

**Indications** *(TOM p370)*

1. Early, well-vascularized lesion.
2. Elective irradiation of the cervical lymph nodes.
3. After surgery, to destroy malignant cells peripheral to a large lesion.
4. Palliation of a large lesion that is not surgically treatable."""
            },
            {
                "title": "3. Types of Beams",
                "content": """| Beam | Key facts |
| :--- | :--- |
| **X-ray photons (under "electron beam")** | Electrons are accelerated and strike a target, losing energy as photons directed at the patient; photon energy depends on electron speed *(TOM p370-371)* |
| **Proton beam** | Heavier than electrons, positive charge, finite range; maximum dose at the end of the range, **Bragg's peak**; virtually no side scatter; spares tissue proximal and distal to the tumor *(TOM p371)* |
| **Neutron beam** | Much denser ionization; kills hypoxic cells, resistant cell cycle stages and cells good at repair *(TOM p371)* |
| **Electrons, 4-20 MeV** | Negative charge; uniform dose for a certain distance, then virtually none; suits a tumor on or just under the skin (basal cell carcinoma) or cervical node metastases. Produced by passing electrons through a **scattering foil** instead of a target *(TOM p372)* |

Photons have no charge and deposit dose exponentially, so tissue beyond the tumor is also irradiated. Combining photons and electrons often gives the best distribution *(TOM p372)*."""
            },
            {
                "title": "4. Teletherapy Equipment",
                "content": """| Unit (TOM p371) | Energy | Depth and features | Use |
| :--- | :--- | :--- | :--- |
| **Superficial X-ray** | 50-140 kV | Tissue deeper than 5 cm gets less than 20 percent; photoelectric effect; aluminum filter; lead cutout | Superficial skin lesions |
| **Orthovoltage** | 250-350 kV | About 60 percent at 5 cm; maximum dose at the skin; deeper tissue needs multiple fields (printed "multiple therapies") | Palliative therapy, where poor penetration matters little |
| **Cobalt 60** | Gamma rays 1.17-1.33 MeV | Half life **5.27 years**, so times are adjusted monthly; source about 2 cm, large penumbra; 55 percent of dose at 10 cm | Not specified |
| **Megavoltage: linear accelerator, betatron** | Normally 4-8 MeV | Small target, narrow penumbra; skin sparing; **Compton effect**, so bone, cartilage and soft tissue get the same dose | Deep tumors |

* Cobalt depth of maximum dose is printed as 5 cm beneath the skin *(TOM p371, recorded as unsure)*.
* **Cobalt compared with the linear accelerator:** less penetration, less skin sparing, wider penumbra *(TOM p371)*.
* **Linear accelerator:** more expensive to maintain, needs staff trained in physics and daily calibration *(TOM p371)*."""
            },
            {
                "title": "5. Megavoltage over Orthovoltage",
                "content": """1. **Less osteoradionecrosis:** orthovoltage is preferentially absorbed in bone, so healthy bone gets more than the tumor. With megavoltage, bone gets no more than the tumor *(TOM p371-372)*.
2. **Skin sparing:** maximum dose lies deeper than the skin; the higher the energy, the deeper *(TOM p372)*.
3. **Sharper penumbra:** orthovoltage photons scatter sideways into healthy tissue; megavoltage scatters minimally. Important near the eyes and brainstem *(TOM p372)*."""
            },
            {
                "title": "6. Brachytherapy",
                "content": """The source is close to the body, in a custom fabricated carrier placed directly on the tumor *(TOM p373)*.

| Type (TOM p373) | Method |
| :--- | :--- |
| **Mould treatment** | Source in a plastic mould on skin or mucosa: **iridium-192, cobalt-60, caesium-137, gold-198**. Superficial tumors only |
| **Interstitial** | Source inserted into the tumor |
| **Intracavitary** | Source placed in a body cavity |

Dose falls off rapidly by the **inverse square law**, so deep lesions cannot be treated by the mould."""
            },
            {
                "title": "7. Radioactive Isotopes",
                "content": """Isotopes not confined in a protective container; useful when the target organ concentrates them. Colloids hold the dose within a body cavity *(TOM p373)*.

| Isotope (TOM p373) | Use | Facts |
| :--- | :--- | :--- |
| **Iodine-131** | Thyrotoxicosis, follicular adenocarcinoma of thyroid | Physical half life 8 days, biological 3 days; oral; maximum **200 mCi**; isolate above **30 mCi**; public contact only below **15 mCi**; special toilet facilities |
| **Phosphorus-32** | Polycythemia vera; taken up by bone | Pure beta emitter, not readily excreted in body fluids, so radioprotection is easier; over 10 mCi rarely needed |
| **Yttrium-90** (symbol printed 99Y) | Malignant effusion, injected into the cavity | Pure beta emitter, silicate colloid; falls to 50 percent at 1 mm |"""
            },
            {
                "title": "8. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Photoelectric = superficial; Compton = megavoltage** *(TOM p371)*.
* **Proton stops, photon goes through** *(TOM p371-372)*.
* **5.27 years, 1.17 and 1.33 MeV** for cobalt 60 *(TOM p371)*.

**Must-draw:** Depth-dose curves for orthovoltage, megavoltage, electron and proton beams, with skin, tumor and Bragg's peak marked. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Orthovoltage versus Cobalt 60 versus Linear Accelerator (TOM p371-372)",
                "headers": ["Feature", "Orthovoltage", "Cobalt 60", "Linear accelerator"],
                "rows": [
                    ["Energy", "250-350 kV", "1.17-1.33 MeV", "4-8 MeV"],
                    ["Maximum dose", "Skin surface", "Below the skin", "Deeper, best skin sparing"],
                    ["Penumbra", "Sideways scatter", "Large", "Narrow"],
                    ["Bone dose", "Higher than tumor", "Not stated", "Same as soft tissue"]
                ]
            },
            {
                "title": "Teletherapy versus Brachytherapy (TOM p371-373)",
                "headers": ["Feature", "Teletherapy", "Brachytherapy"],
                "rows": [
                    ["Source", "External beam", "On, in or beside the tumor"],
                    ["Depth", "Deep tumors with megavoltage", "Limited by the inverse square law"],
                    ["Examples", "Cobalt 60, linear accelerator", "Mould, interstitial, intracavitary"]
                ]
            }
        ],
        "must_draw": "Depth-dose curves for orthovoltage, megavoltage, electron and proton beams with skin, tumor and Bragg's peak marked.",
        "viva_questions": [
            "Name the three modalities of radiation therapy. (Answer: Teletherapy, brachytherapy and radioactive isotopes [TOM p371].)",
            "Give two advantages of radiotherapy. (Answer: It avoids major surgery and leaves no cosmetic or functional defect [TOM p370].)",
            "Give its main bone risk. (Answer: Osteoradionecrosis [TOM p370].)",
            "What is Bragg's peak? (Answer: Maximum dose delivered by protons at the end of their range [TOM p371].)",
            "Why are neutrons useful? (Answer: Dense ionization kills hypoxic and repair-proficient cells [TOM p371].)",
            "What is the energy of superficial X-rays? (Answer: 50 to 140 kV [TOM p371].)",
            "What is the half life of cobalt 60? (Answer: 5.27 years [TOM p371].)",
            "Which effect dominates in megavoltage? (Answer: Compton effect [TOM p371].)",
            "What is skin sparing? (Answer: Maximum dose is deposited deeper than the skin with high energy photons [TOM p372].)",
            "Why does megavoltage cause less osteoradionecrosis? (Answer: Bone receives no more dose than the tumor [TOM p372].)",
            "Which beam suits basal cell carcinoma? (Answer: Electron beam [TOM p372].)",
            "How is an electron beam obtained from a linear accelerator? (Answer: By a scattering foil instead of a target [TOM p372].)",
            "Name the sources used in moulds. (Answer: Iridium-192, cobalt-60, caesium-137 and gold-198 [TOM p373].)",
            "Physical and biological half life of iodine-131? (Answer: 8 days and 3 days [TOM p373].)",
            "Which isotope treats polycythemia vera? (Answer: Phosphorus-32 [TOM p373].)"
        ]
    },
    {
        "id": "om_m13_radiotherapy_planning",
        "title": "Radiotherapy of Oral Cancer II: Planning, Dose Strategy and Complications",
        "badge": "15-Mark Essay Model",
        "category": "Oral Medicine: Cysts and Tumors",
        "reading_time": "15 min read",
        "key_points": [
            "Immobilize with a thin transparent plastic shell and verify on a simulator (TOM p372).",
            "Isodose variation across the tumor should be less than 5 percent (TOM p373).",
            "Tumor control depends on histology, primary site and size (TOM p373).",
            "Oxygen enhancement ratio is 2.5 to 3.5 (TOM p374).",
            "Osteoradionecrosis is easier to prevent than treat; mucositis starts in the second week (TOM p374-375)."
        ],
        "clinical_pearl": "Teeth in the direct line of radiation should be made healthy enough to need little or no treatment for 5 years. Remove the unhealthy ones before radiation, never after (TOM p374).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions (Predicted)
* **Long Essay (15 Marks):** Describe the planning of radiotherapy for head and neck cancer and its oral complications with their management.
* **Short Notes (5 Marks each):** (a) Osteoradionecrosis; (b) Radiation mucositis; (c) Fractionation; (d) Hyperthermia and hyperbaric oxygen; (e) Field arrangements.
* **Brief Answers (2 Marks each):** (1) Oxygen enhancement ratio; (2) Hypofractionation; (3) Wedge compensator; (4) Shrinking field.

### Formal Verbatim Definitions
> **Oxygen enhancement ratio:** "the ratio of dose required for equivalent cell killing, in absence of oxygen, compared with presence of oxygen ranges from about 2.5 to 3.5 for given survival rate." *(TOM p374)*

> **Hyperfractionation:** "If the same total dose is delivered with an increased number of fractions, it is called as hyperfractionation." *(TOM p374)*

> **Radiation mucositis:** "It is the inflammation of the oral mucosal membrane following radiotherapy." *(TOM p375)*"""
            },
            {
                "title": "2. Field Arrangements",
                "content": """| Arrangement (TOM p372) | Description |
| :--- | :--- |
| **Single field** | One field; quick, reproducible, palliative. Wax build up if the maximum dose is needed at the skin. A **wedge compensator** of high density metal shifts the isodose |
| **Parallel opposed** | Two opposite fields; fairly even dose |
| **Wedge lateral** | Two right angled fields with a wedge; discrete tumor volume |
| **Multiple field** | Two fields suffice in head and neck; thorax and abdomen need 3 to 4. Commonest: 4 fields, two parallel opposed pairs (**4 field brick**) |
| **Rotational** | Source rotates around the tumor isocentrically; dose falls toward the periphery; all tissues lie in the primary beam |
| **Arc** | Part of a rotation, to spare a selected tissue; wedges usually required; time consuming and less used now |"""
            },
            {
                "title": "3. Planning Steps",
                "content": """1. **Positioning** *(TOM p372)*: supine, prone or sitting. Supine or prone gives better accuracy; sitting suits palliation of bronchial tumors when lying flat hurts. Same position, support and device for all fields.
2. **Immobilization** *(TOM p372)*: the planning couch must match the treatment couch, with head rest, arm rest and mouth bites. A **thin transparent plastic shell** moulded to the skin carries the field marks. Essential near brainstem, eye and cervical cord.
3. **Simulation and beam verification** *(TOM p372-373)*: a simulator is an isocentrically mounted diagnostic X-ray unit that copies the geometry of the therapy machine. Anterior and posterior fields are aligned clinically or by fluoroscopy; contrast and metallic markers help; a radiopaque ruler or ring gives magnification.
4. **Tumor volume** *(TOM p373)*: outline with a **pliable lead strip**; orthogonal films give the volume (anteroposterior for coronal, lateral for sagittal).
5. **Isodose distribution** *(TOM p373)*: add the isodose curves of all fields; even dose with **less than 5 percent variation**; surrounding dose as small as possible. Tumor volume also depends on the experience and philosophy of the radiotherapist."""
            },
            {
                "title": "4. Factors That Influence the Dose for Tumor Control",
                "content": """| Factor (TOM p373) | Effect |
| :--- | :--- |
| **Histology** | Lymphoma is easier to cure than carcinoma, which is easier than osteogenic sarcoma |
| **Primary site** | Hard near the glottis, brainstem or spinal cord; hard in a region of rich lymphatic drainage |
| **Size** | Larger tumor needs a higher dose: more cells (tumor burden), more hypoxic foci, more mutation and heterogeneity |"""
            },
            {
                "title": "5. Improving the Therapeutic Ratio",
                "content": """### Altering the Degree of Injury *(TOM p373-374)*
* **Hyperthermia:** injures hypoxic cells and cells in the late **S phase**; by radiofrequency, microwaves and ultrasound. Eliminating cold and hot spots is the problem.
* **Hyperbaric oxygen:** oxygen is the most important modifier; about **three times** as much radiation is needed under hypoxia.
* **Neutron therapy:** denser ionization injures resistant hypoxic cells (page 374 misprints these cells as resistant to the neutron beam; page 371 says less resistant).
* **Radiation protector:** a compound printed as **WR-2712** is the most promising.

### Optimizing the Distribution *(TOM p374)*
* Electron beams for skin and cervical node lesions (page 374 prints "deep situated tumors located in skin"; page 372 says on or just under the skin); supervoltage photons for deep tumors.
* **Multiple field technique** for deeper tissues.
* **Shrinking field:** the oxygenated periphery needs less dose; as the mass regresses the field shrinks to the hypoxic core, where dose is raised.
* **Radiolabelled antibodies:** carry a radionuclide to the tumor; a protein specific only to the tumor is hard to find.

### Optimizing the Timing *(TOM p374)*
| Schedule | Meaning | Comment |
| :--- | :--- | :--- |
| **Hypofractionation** | Same total dose, fewer fractions: 6000 rads as 10 × 600 instead of 30 × 200 | More injury to late reacting tissue; for palliation or limited life expectancy |
| **Hyperfractionation** | Same total dose, more fractions | At least **5-6 hours** between fractions |
| **Accelerated** | Several conventional fractions a day, 5-6 hours apart; fraction size unchanged | Over 200 rads a day in a single fraction injures late reacting tissue |
| **Combined** | Mixtures | Under investigation |

### Reducing Tumor Burden *(TOM p374)*
Surgery, or chemotherapy when the tumor cannot be resected or resection carries more morbidity."""
            },
            {
                "title": "6. Osteoradionecrosis",
                "content": """* **Cause:** damage to bone and impaired vascularity after irradiation; ready access of a varied microbial flora is an important factor *(TOM p374)*.
* **Start:** always in the **interdental papilla of the mandibular molar** at the centre of the field, then cervical gingiva, attached gingiva and cheek mucosa.
* **Symptoms:** thermal sensitivity or dull toothache; spontaneous death of the pulp; continuous severe jaw pain; radiographic changes appear later.
* **Prevention:** shield jaws, teeth and mucosa where possible; remove unhealthy teeth before radiation; teeth in the direct line to need little or no treatment for **5 years**; avoid all trauma.
* **Contraindicated after radiation:** deep gingival curettage and extraction.
* **Treatment:** no surgery except careful removal of sequestra; antibiotics for secondary infection; **hyperbaric oxygen** *(TOM p374)*."""
            },
            {
                "title": "7. Radiation Mucositis",
                "content": """* **Basis:** the basal layer holds radiosensitive differentiating intermitotic cells.
* **Onset:** **second week**; redness and inflammation.
* **Then:** mucosa breaks down to a **pseudomembrane**; later atrophic and thin.
* **Management:** topical anesthetic, most commonly dyclonine hydrochloride (printed "dyclocine") *(TOM p375)*."""
            },
            {
                "title": "8. High-Yield Viva Pearls & Must-Draw",
                "content": """* **5-6 hours** lets healthy tissue recover between fractions *(TOM p374)*.
* **Hypo = fewer; hyper = more; accelerated = faster** *(TOM p374)*.
* **Before, not after:** extractions *(TOM p374)*.

**Must-draw:** Fractionation timeline (conventional, hypo-, hyper- and accelerated) and the field arrangements around a head outline. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Fractionation Schedules (TOM p374)",
                "headers": ["Schedule", "Total dose", "Fractions", "Gap", "Use"],
                "rows": [
                    ["Conventional", "6000 rads", "30 of 200 rads", "Not stated", "Standard"],
                    ["Hypofractionation", "Same", "Fewer, 10 of 600 rads", "Not stated", "Palliation"],
                    ["Hyperfractionation", "Same", "More, smaller", "5-6 hours", "Spares healthy tissue"],
                    ["Accelerated", "Same fraction size", "Several a day", "5-6 hours", "Avoids large single fractions"]
                ]
            },
            {
                "title": "Osteoradionecrosis versus Radiation Mucositis (TOM p374-375)",
                "headers": ["Feature", "Osteoradionecrosis", "Mucositis"],
                "rows": [
                    ["Tissue", "Bone", "Oral mucosa"],
                    ["Basis", "Bone damage, poor vascularity, microbes", "Sensitive basal cells"],
                    ["Time", "After a varying period", "Second week"],
                    ["Care", "Sequestra removal, antibiotics, hyperbaric oxygen", "Topical anesthetic"]
                ]
            }
        ],
        "must_draw": "Fractionation timeline (conventional, hypo-, hyper- and accelerated) and the field arrangements around a head outline.",
        "viva_questions": [
            "How is a head and neck patient immobilized? (Answer: With a thin transparent plastic shell moulded to the skin [TOM p372].)",
            "What is a simulator? (Answer: An isocentrically mounted diagnostic X-ray unit that mimics the geometry of the therapy machine [TOM p372].)",
            "How is the patient outline taken? (Answer: With a pliable lead strip [TOM p373].)",
            "What isodose variation is allowed? (Answer: Less than 5 percent [TOM p373].)",
            "What is a wedge compensator? (Answer: A high density metal wedge that shifts the isodose [TOM p372].)",
            "Which is easiest to cure, lymphoma, carcinoma or osteogenic sarcoma? (Answer: Lymphoma [TOM p373].)",
            "What is the oxygen enhancement ratio? (Answer: About 2.5 to 3.5 [TOM p374].)",
            "Which cells does hyperthermia injure? (Answer: Hypoxic cells and cells in the late S phase [TOM p373].)",
            "What is hypofractionation? (Answer: The same total dose in fewer fractions [TOM p374].)",
            "What gap is needed between fractions in a day? (Answer: 5 to 6 hours [TOM p374].)",
            "What is the shrinking field technique? (Answer: The field is reduced to the hypoxic core as the tumor regresses [TOM p374].)",
            "Where does osteoradionecrosis begin? (Answer: Interdental papilla of the mandibular molar in the centre of the field [TOM p374].)",
            "Name two contraindicated procedures. (Answer: Deep gingival curettage and extraction [TOM p374].)",
            "When does mucositis develop? (Answer: In the second week of radiotherapy [TOM p375].)",
            "How long should teeth in the field need no treatment? (Answer: 5 years after radiation [TOM p374].)"
        ]
    },
    {
        "id": "om_m13_surgery_new_therapies",
        "title": "Surgery, Reconstruction and Newer Therapies for Oral Cancer",
        "badge": "15-Mark Essay Model",
        "category": "Oral Medicine: Cysts and Tumors",
        "reading_time": "14 min read",
        "key_points": [
            "Primary surgery is ablative: resection, then reconstruction (TOM p375).",
            "Radical neck resection removes nodes, sternocleidomastoid, omohyoid, jugular veins, accessory nerve and submandibular gland (TOM p375).",
            "Commando operation: primary tumor, involved bone and radical neck dissection en bloc (TOM p375).",
            "Photodynamic therapy: porphyrin 2 mg/kg, then 628-635 nm laser after 48 hours (TOM p376).",
            "IMRT or tomotherapy reduces xerostomia (TOM p376)."
        ],
        "clinical_pearl": "The first operation is the best chance. Scarring hides the edge of residual tumor, so a second attempt at clearance usually fails (TOM p375).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions (Predicted)
* **Long Essay (15 Marks):** Discuss the surgical management of oral cancer and the newer therapies available.
* **Short Notes (5 Marks each):** (a) Commando operation; (b) Radical neck dissection; (c) Photodynamic therapy; (d) IMRT; (e) Gene therapy; (f) Cancer vaccines.
* **Brief Answers (2 Marks each):** (1) En bloc resection; (2) Photosensitizers; (3) Suicide gene therapy; (4) Advantages of intralesional chemotherapy.

### Formal Verbatim Definitions
> **Gene therapy:** "It is defined as introduction of functional genetic material into target cells to replace or supplement defective gene." *(TOM p376)*

> **Commando operation:** "It includes en bloc resection of primary tumor with the involved adjacent osseous structures and total radical neck dissection." *(TOM p375)*

> **En bloc resection:** "In it, removal of the entire tumor along with adequate margins of surrounding normal tissue in continuity, as one intact specimen is carried out, without incision through the involved tissue." *(TOM p375)*"""
            },
            {
                "title": "2. Types of Surgery",
                "content": """**Principle:** all clinically detectable tumor is excised with adequate margins so that no microscopic disease remains. Two phases: **resection and reconstruction** *(TOM p375)*.

| Operation (TOM p375) | What is done | When |
| :--- | :--- | :--- |
| **En bloc resection** | Whole tumor with normal margins as one specimen, along anatomical planes; margins are never spared to help reconstruction | Localized tumor without cervical node involvement |
| **Radical neck resection** | Cervical lymphatic system, **sternocleidomastoid and omohyoid muscles, internal and external jugular veins, accessory nerve, submandibular gland and inferior lobe of the parotid** | Suspected or proven cervical involvement |
| **Commando operation** | Primary tumor with involved adjacent bone and total radical neck dissection | Bone and nodes involved |
| **Palliative (debulking)** | Deliberate subtotal removal for pain, infection or airway obstruction; benefit is temporary | Non-resectable tumor |

### Advantages of Surgery *(TOM p375)*
* **Frozen section** checks margins during surgery.
* Defects can be reconstructed, primarily or secondarily, or restored by prosthesis.
* A newly discovered primary, residual or recurrent tumor can be excised.
* Works as an adjunct to chemotherapy or radiotherapy.
* Reduces a bulky tumor with a necrotic, hypoxic core before radiotherapy; also used for debridement of osteoradionecrosis."""
            },
            {
                "title": "3. Reconstruction and Prosthodontics",
                "content": """**Aim:** repair the cosmetic defect and restore the functions of the lost tissue *(TOM p375)*.

* Conserve the **lower border of the mandible** whenever feasible.
* **Bone:** blocks from hip or rib. Metal implants suffer rejection and instability where they abut the bone. **Free bone graft with microvascular anastomosis** stays viable and may include periosteum, muscle and skin.
* **Hemimandibulectomy:** direct soft tissue closure if the patient accepts the deformity. Deviation from scar contraction is limited by intermaxillary fixation, then interdental traction with **training elastic bands**.
* **Maxilla:** split thickness skin graft, later an **obturator**.
* **Soft tissue:** local, regional or distant tissue.
* **Maxillofacial prosthodontics:** speech, mastication and appearance rely on the prosthodontist. Two phases: surgical splints first, then the definitive prosthesis after healing."""
            },
            {
                "title": "4. Photodynamic Therapy",
                "content": """First described in **1904** by Von Tappener and Jadlbaner, as printed *(TOM p376)*.

**Principle:** a photosensitizer is selectively taken up and retained by tumor, then irradiated with laser of a particular wavelength; **singlet oxygen** causes necrosis *(TOM p376; DMR p630)*.

**Agents:** porphyrins, a product of hemoglobin: **photofrin, 5-aminolevulinic acid, foscan** *(TOM p376)*.

**Technique** *(TOM p376)*

1. Inject porphyrin **2 mg/kg** into the bloodstream.
2. All cells absorb it, but it stays longer in tumor cells.
3. After **48 hours**, activate with laser of **628-635 nm**, with an interval of 4-6 hours.
4. Porphyrin absorbs the light and produces oxygen.
5. Oxygen destroys cancer cells and damages vessels, cutting blood supply.

| Indications | Advantages | Disadvantages |
| :--- | :--- | :--- |
| Superficial premalignant and malignant oral lesions; adjunct for poorly resected tumors | Cost effective; avoids systemic treatment; usable where surgery is not possible | Necrosis only to **0.5-1 cm**; cannot treat metastasis |"""
            },
            {
                "title": "5. Regional Chemotherapy, IMRT and Immunotherapy",
                "content": """* **Intralesional chemotherapy:** injected directly into the tumor; stays concentrated, less toxicity *(TOM p376)*; an adjuvant therapy *(DMR p630)*.
* **Intra-arterial chemotherapy:** injected into the arteries supplying the tumor; high remission, low toxicity *(TOM p376)*; a neoadjuvant therapy; high dose **cisplatin** *(DMR p630)*.
* Other drugs are in TOM Chapter 41, Anticancer Drugs *(TOM p376)*.

**Intensity modulated radiation therapy (IMRT, tomotherapy)** *(TOM p376)*

* Software delivers a precise beam to a particular area of tumor.
* **Components:** image acquisition software, treatment planning software, treatment simulator, platinum medical linear accelerator (as printed), dynamic multileaf collimator.
* **Advantages:** less xerostomia, less risk of myopathy, better tumor control.

**Immunotherapy:** repairs, stimulates and enhances the immune response *(TOM p376; DMR p630)*. Immunologic gene therapy and radioimmunotherapy are under trial *(TOM p376; DMR p630)*.

* Interferon and interleukins gave limited benefit *(TOM p376)*.
* **Immunologic gene therapy:** raises the immunogenic potential of tumor cells or the patient's response; interleukins 2, 4, 6 and 12, interferon alpha and gamma, tumor necrosis factor alpha, and granulocyte-monocyte colony stimulating factor *(DMR p630)*.
* **Radioimmunotherapy (targeted radiotherapy):** **yttrium-90 and iodine-131** linked to antibodies; effective for lymphoma *(TOM p376)*."""
            },
            {
                "title": "6. Gene Therapy and Cancer Vaccines",
                "content": """Oral cancer is an attractive target for gene therapy: frequent mutations and easy access for injection *(DMR p630)*.

| Strategy | How it works |
| :--- | :--- |
| **Gene addition** | **p53** tumor suppressor gene transfer, safe and well tolerated *(TOM p376)*; adenoviral p53 as a surgical adjuvant *(DMR p630)* |
| **Antisense RNA** | RNA complementary to the DNA strand blocks oncogenes *(TOM p376)*: myc, ras; also inhibits HSV-1, HPV and HTLV-1 *(DMR p630)* |
| **Suicide gene** | Introduced gene converts a prodrug to a cytotoxic drug; **herpes simplex virus thymidine kinase** targets dividing cells *(TOM p376; DMR p630)* |

### Cancer Vaccines *(TOM p376; DMR p630-631)*
* **Principle:** certain proteins or carbohydrates on cancer cells act as antigens for a specific immune response.
* **Therapeutic:** stops growth of existing cells and prevents recurrence; also eliminates cells not killed by earlier treatment *(DMR p630)*.
  * Antigen or adjuvant vaccine: protein fragments or peptides.
  * Whole cell tumor vaccine: autologous (patient's own) or allogenic (another patient).
  * Viral vector and DNA vaccine: nucleic acid sequence of the tumor antigen.
* **Preventive (prophylactic):** given to healthy individuals against cancer causing viruses, using coat proteins; **HPV** is linked with oral cancer."""
            },
            {
                "title": "7. High-Yield Viva Pearls & Must-Draw",
                "content": """* **2 mg/kg, 48 hours, 628-635 nm, 0.5-1 cm** *(TOM p376)*.
* **Commando = tumor + bone + neck** *(TOM p375)*.
* **p53 is added; oncogenes are silenced; thymidine kinase kills** *(TOM p376)*.

**Must-draw:** Neck showing the structures removed in radical neck dissection, and the four steps of photodynamic therapy. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Surgery versus Radiotherapy (TOM p370, p375)",
                "headers": ["Point", "Surgery", "Radiotherapy"],
                "rows": [
                    ["Main aim", "Excise all clinically detectable tumor with margins", "Lethal dose to tumor, least to healthy tissue"],
                    ["Defect", "Cosmetic and functional; needs reconstruction", "No cosmetic or functional defect"],
                    ["Repeat", "Recurrent tumor can be excised", "Re-treatment not very successful"],
                    ["Osteoradionecrosis", "Used for its debridement", "The main bone complication"],
                    ["Bulky hypoxic tumor", "Can reduce it before radiotherapy", "Larger tumor needs a higher dose"]
                ]
            },
            {
                "title": "Intralesional versus Intra-arterial Chemotherapy (TOM p376; DMR p630)",
                "headers": ["Point", "Intralesional", "Intra-arterial"],
                "rows": [
                    ["Route", "Into the tumor", "Into the feeding arteries"],
                    ["Role", "Adjuvant", "Neoadjuvant"],
                    ["Benefit", "Low toxicity to normal tissue", "High remission rate"]
                ]
            }
        ],
        "must_draw": "Structures removed in radical neck dissection, and the four steps of photodynamic therapy.",
        "viva_questions": [
            "What are the two phases of surgical treatment? (Answer: Resection of the tumor and reconstruction of the defect [TOM p375].)",
            "What is en bloc resection? (Answer: Removal of the entire tumor with normal margins as one intact specimen [TOM p375].)",
            "What is removed in radical neck resection? (Answer: Cervical lymphatics, sternocleidomastoid, omohyoid, internal and external jugular veins, accessory nerve, submandibular gland and inferior lobe of the parotid [TOM p375].)",
            "What is the Commando operation? (Answer: En bloc resection of the primary with involved bone and total radical neck dissection [TOM p375].)",
            "Why must the first attempt succeed? (Answer: Scarring and distortion obscure residual tumor at a second operation [TOM p375].)",
            "What is palliative surgery for? (Answer: Relief of pain, infection or airway obstruction in non-resectable tumors [TOM p375].)",
            "What replaces lost maxillary tissue? (Answer: Split thickness skin graft, later an obturator [TOM p375].)",
            "How is mandibular deviation limited? (Answer: Intermaxillary fixation, then training elastic bands [TOM p375].)",
            "What destroys the tumor in photodynamic therapy? (Answer: Singlet oxygen [TOM p376].)",
            "Dose and wavelength in photodynamic therapy? (Answer: 2 mg/kg and 628-635 nm after 48 hours [TOM p376].)",
            "What limits it? (Answer: Penetration of only 0.5-1 cm; it cannot treat metastasis [TOM p376].)",
            "Another name for IMRT? (Answer: Tomotherapy [TOM p376].)",
            "Which gene is added in gene addition therapy? (Answer: p53 [TOM p376].)",
            "What is suicide gene therapy? (Answer: A gene that converts a prodrug into a cytotoxic drug in the cell [TOM p376].)",
            "Name the two types of cancer vaccine. (Answer: Therapeutic and preventive [TOM p376].)"
        ]
    }
]
