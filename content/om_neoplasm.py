# -*- coding: utf-8 -*-
"""
TOM Reference Chapter 2 (Neoplasm, PDF p30-39).
Every fact carries its PDF page. Misprints and places where the chapter disagrees with itself are kept and marked.


Topics
 1. Neoplasm: Definition, Nomenclature, Benign versus Malignant
 2. Normal Cell Cycle and Biology of Tumor Growth
 3. Predisposing Epidemiologic Factors and Acquired Preneoplastic Conditions
 4. Carcinogenesis and Chemical Carcinogens
 5. Physical and Hormonal Carcinogenesis
 6. Biologic (Viral) and Oxidative Carcinogenesis
 7. Theories of Carcinogenesis
 8. Metastasis: Routes, Steps and Pattern
 9. Grading of Tumors: Broder, CIN and Warren
10. Staging of Tumors: TNM, AJC, Dukes and STNMP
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
_PRED = "### Likely Questions (Predicted - No Past University Papers in Workspace)"
_BOOK = "### Likely Questions (The Textbook's Own Questions, TOM p39, Marked TB; Others Predicted)"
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
        "id": "om_m02_" + tid, "title": title, "badge": badge, "category": _CAT,
        "reading_time": f"{max(5, round(words / 90))} min read",
        "key_points": points, "clinical_pearl": pearl, "sections": sections,
        "comparisons": comparisons, "must_draw": must_draw, "viva_questions": _vq(*viva),
    }


_LONG, _SHORT = "15-Mark Essay Model", "Short Essay Model"

CHAPTERS = [

    _topic("neoplasm_benign_malignant", "Neoplasm: Definition, Nomenclature, Benign versus Malignant", _LONG, [
        "Abnormal mass; growth exceeds, is uncoordinated and persists (TOM p30).",
        "Oncology: the study of neoplasm (TOM p30).",
        "Benign: suffix oma; sarcoma mesenchymal; carcinoma epithelial (TOM p30).",
        "Cancer: Latin for crab, any malignant tumor (TOM p30).",
        "Metastasis: absent in benign, frequent in malignant (TOM p31)."
    ], "Two signs settle it: invasion and metastasis. Benign tumors only compress (TOM p31).", [
        _lq([("L", "Define neoplasm. Differentiate between benign and malignant tumors."), ("S", "(a) Nomenclature of tumors; (b) Microscopic differences between benign and malignant tumors."), ("B", "(1) Define neoplasm; (2) Define oncology; (3) Sarcoma; (4) Carcinoma; (5) Why the word cancer.")],
            [("Neoplasm", "It is an abnormal mass of tissue, growth of which exceeds and is uncoordinated with that of normal tissues and persists in the same excessive manner, after cessation of the stimuli that evokes the changes.", "TOM p30"), ("Oncology", "Oncology is the study of neoplasm.", "TOM p30")]),
        _sec("2. Nomenclature", """### Naming *(TOM p30)*

| Tumor | Rule | Example |
| :--- | :--- | :--- |
| **Benign** | "oma" attached to the cell of the organ | |
| **Malignant, mesenchymal** | **Sarcoma** | Osteosarcoma |
| **Malignant, epithelial** | **Carcinoma** | Adenocarcinoma, squamous cell carcinoma |

**Cancer** is the term for malignant tumors. It stands for **crab** in Latin, because cancer adheres to any part and seizes it in an obstinate manner like a crab."""),
        _sec("3. Benign versus Malignant (Table 2.1)", """### Macroscopic *(TOM p31)*

| Feature | Benign | Malignant |
| :--- | :--- | :--- |
| **Boundaries** | Encapsulated or well circumscribed | Poorly circumscribed, irregular |
| **Surrounding tissue** | Often compressed | Usually invaded |
| **Size** | Usually small | Often large |
| **Growth** | Slow, expanding | Rapid, infiltrating |
| **Capsule** | Present | Absent |
| **Degeneration** | Rare | Common |
| **Recurrence** | Not common | Common |
| **Fixity** | Absent | Present |
| **Secondary changes** | Less often | More often |
| **End of growth** | May come to a standstill | Rarely ceases |

### Microscopic and Behavior *(TOM p31)*

| Feature | Benign | Malignant |
| :--- | :--- | :--- |
| **Pattern** | Usually resembles tissue of origin | Poor resemblance |
| **Basal polarity** | Retained | Lost |
| **Pleomorphism** | Usually not present | Often present |
| **Nucleo-cytoplasmic ratio** | Normal | Increased |
| **Anisonucleosis** | Absent | Present |
| **Hyperchromatism** | Absent | Often present |
| **Mitosis** | May be present, always typical | Increased, generally atypical and abnormal |
| **Tumor giant cells** | May be present, no nuclear atypia | Present with nuclear atypia |
| **Cytoplasm** | May show normal constituents | Normal elements decreased or lost |
| **Function** | Well maintained | Retained, lost or abnormal |
| **Growth rate** | Usually slow | Usually rapid |
| **Local invasion** | Compresses, usually without invading | Infiltrates and invades |
| **Metastasis** | Absent | Frequently present |"""),
        _sec("4. Viva Pearls & Must-Draw", """* **Definition in three verbs:** exceeds, is uncoordinated, persists *(TOM p30)*.
* **Typical mitosis may be seen in a benign tumor; atypical mitosis points to malignancy** *(TOM p31)*."""),
    ], [
        _cmp("Benign versus Malignant: Five to Say First (TOM p31)", "Feature|Benign|Malignant", "Capsule|Present|Absent", "Growth|Slow, expanding|Rapid, infiltrating", "Mitosis|Typical|Atypical, increased", "Polarity|Retained|Lost", "Metastasis|Absent|Frequent"),
        _cmp("Sarcoma versus Carcinoma (TOM p30)", "Point|Sarcoma|Carcinoma", "Tissue|Mesenchymal|Epithelial", "Example|Osteosarcoma|Squamous cell carcinoma"),
    ], "Two tumors side by side: round and encapsulated pushing the tissue, and ragged with claws, mitoses and a vessel invaded.", [
        "Define neoplasm?|Abnormal mass whose growth exceeds normal, is uncoordinated and persists after the stimulus stops [TOM p30]", "Study of neoplasm?|Oncology [TOM p30]", "Suffix of a benign tumor?|Oma [TOM p30]", "Malignant tumor of mesenchymal tissue?|Sarcoma [TOM p30]", "Malignant tumor of epithelium?|Carcinoma [TOM p30]", "Meaning of cancer in Latin?|Crab [TOM p30]", "Why crab?|It seizes the part in an obstinate manner [TOM p30]", "Capsule in malignancy?|Absent [TOM p31]", "Effect of a benign tumor on nearby tissue?|Compression [TOM p31]", "Mitosis in a benign tumor?|May be present but always typical [TOM p31]", "Nucleo-cytoplasmic ratio in malignancy?|Increased [TOM p31]", "What is lost at the basal layer?|Polarity [TOM p31]", "Can a malignant tumor keep its function?|Yes; it may be retained, lost or abnormal [TOM p31]", "Which feature is never found in a benign tumor?|Metastasis [TOM p31]", "Fixity is a sign of which tumor?|Malignant [TOM p31]"]),

    _topic("cell_cycle_tumor_growth", "Normal Cell Cycle and Biology of Tumor Growth", _LONG, [
        "Phases: G1, S, G2, M; G0 is rest (TOM p30).",
        "DNA is made in the S phase only (TOM p30).",
        "Two gene sets: proto-oncogenes and anti-oncogenes (TOM p34).",
        "30 doublings give 1 g, the smallest detectable mass (TOM p34).",
        "10 more doublings give 1 kg, the maximum with life (TOM p34)."
    ], "By the time a lump is felt, three quarters of its doublings (30 of 40) are over (TOM p34; the fraction is worked out here).", [
        _lq([("L", "Describe the normal cell cycle and the biology of tumor growth."), ("S", "(a) Cell cycle; (b) Kinetics of tumor cell growth; (c) Oncogenes and anti-oncogenes."), ("B", "(1) Growth fraction; (2) G0 phase; (3) Smallest clinically detectable mass; (4) Proto-oncogene; (5) S phase.")]),
        _sec("2. Normal Cell Cycle", """### Phases *(TOM p30)*
All renewing cells pass through a series of events known as the cell cycle.

| Phase | Events |
| :--- | :--- |
| **G1** | After mitosis (**M phase**) a variable resting period: no DNA synthesis, but RNA and protein synthesis continue |
| **S** | Unknown signals start a burst of RNA synthesis, then **DNA synthesis**. Cells replicate, or remain "polypoid" (as printed; polyploid is meant) and eventually die |
| **G2** | DNA synthesis stops; DNA content fairly constant in normal growing cells |
| **G0** | Daughter cells may stay in the cycle and divide, or enter this resting phase |

**Growth fraction:** the proportion of the cell population that undergoes active proliferation in the cycle."""),
        _sec("3. Transformation", """### Phase 1: Malignant Change in the Target Cell *(TOM p34)*
The life cycle of a malignant tumor is said to have **four phases**; the text then gives transformation, growth of transformed cells, and local invasion with distant metastasis.

* **Effect on genes:** all causes finally act on two sets of genes: **proto-oncogenes or oncogenes**, and **anti-oncogenes or cancer suppressor genes**.
* **Binding with DNA:** most carcinogens are mutagens; they bind DNA directly, or indirectly after enzymatic activation, and cause **miscoding errors** in transcription and replication.
* **Growth factors:** oncogenes may code for growth factors to which only the tumor cells respond.
* **Encoding:** oncogenes may encode a **defective receptor** that keeps stimulating the cell without any growth factor.
* **Multiple mutations:** cancer is a **genetic disease** that results when many mutations accumulate in the DNA of a cell; specific chromosomal abnormalities predispose."""),
        _sec("4. Growth Kinetics and Spread", """### Phase 2: Numbers *(TOM p34)*

| Stage | Cells | Weight |
| :--- | :--- | :--- |
| One monoclonal cancer cell | 1 (10 micrometer wide) | |
| After about **30 doublings** | 10<sup>9</sup> (printed 109) | about **1 g**: smallest clinically detectable mass |
| After **10 further doublings** | 10<sup>12</sup> (printed 1012) | about **1 kg**: usually the maximum compatible with life |

So a detectable tumor has already completed a **major part of its life cycle**.

**Rate of growth depends on** the **growth fraction** and the degree of **imbalance between cell production and cell loss**.

### Phase 3: Local Invasion and Distant Metastasis *(TOM p34)*
* **Local invasion:** path of **least resistance** into surrounding tissue spaces.
* **Lymphatics:** the main route in **oral malignancy**, by permeation or embolism.
* **Blood vessels:** rare; tumor cells enter the lumen, emboli form, fragment and lodge in distant tissues."""),
        _sec("5. Viva Pearls & Must-Draw", """* **30 doublings to be found, 40 to kill** *(TOM p34)*.
* **G1 has RNA and protein but no DNA synthesis; S has DNA synthesis** *(TOM p30)*."""),
    ], [
        _cmp("G1 versus S versus G2 (TOM p30)", "Phase|DNA synthesis|Note", "G1|Absent|RNA and protein continue", "S|Present|Burst of RNA first", "G2|Stopped|DNA content constant"),
        _cmp("Oncogene versus Anti-oncogene (TOM p34-35)", "Gene|Normal task|Fault in cancer", "Proto-oncogene|Codes for growth control|Overexpression or point mutation", "Anti-oncogene|Suppresses proliferation|Inactivated or deleted"),
    ], "Clock of the cell cycle with G1, S, G2, M and a side door to G0; beside it a curve from one cell to 1 g and 1 kg.", [
        "Four phases of the cell cycle?|G1, S, G2 and M [TOM p30]", "What is absent in G1?|DNA synthesis [TOM p30]", "What continues in G1?|RNA and protein synthesis [TOM p30]", "In which phase is DNA made?|S phase [TOM p30]", "What is G0?|The resting phase of daughter cells [TOM p30]", "Define growth fraction?|Proportion of cells in active proliferation [TOM p30]", "Which two gene sets are affected by all carcinogens?|Oncogenes and cancer suppressor genes [TOM p34]", "How do carcinogens harm DNA?|They bind it and cause miscoding errors [TOM p34]", "How can a receptor cause growth without a growth factor?|A defective receptor sends signals all the time [TOM p34]", "Doublings needed for a detectable tumor?|About 30 [TOM p34]", "Weight of the smallest detectable mass?|About 1 g [TOM p34]", "Maximum tumor weight compatible with life?|About 1 kg [TOM p34]", "Diameter of a cancer cell?|10 micrometers [TOM p34]", "Two factors deciding rate of growth?|Growth fraction, and imbalance of production and loss [TOM p34]", "Main route of spread in oral malignancy?|Lymphatics [TOM p34]", "Two ways of lymphatic spread?|Permeation and embolism [TOM p34]"]),

    _topic("epidemiologic_factors_preneoplastic", "Predisposing Epidemiologic Factors and Acquired Preneoplastic Conditions", _LONG, [
        "Relatives of a cancer patient: risk three times higher (TOM p30).",
        "Genetic cancers: not more than 5 percent (TOM p30).",
        "Stomach cancer: five times more in Japanese than Americans (TOM p31).",
        "Betel nut: cancer of cheek and tongue (TOM p31).",
        "Usually past the fifth decade; men more than women (TOM p31-32)."
    ], "Five heads to remember: heredity, race and geography, environment and culture, sex, age (TOM p32).", [
        _lq([("L", "Discuss the predisposing factors for the development of neoplasm."), ("S", "(a) Environmental and cultural factors in cancer; (b) Acquired preneoplastic conditions."), ("B", "(1) Two hereditary cancers; (2) Cancers of betel nut chewers; (3) Cancers more common in women; (4) Name three industrial carcinogens; (5) A cancer of infancy.")]),
        _sec("2. Heredity, Race and Geography", """### Hereditary *(TOM p30)*
Risk in relatives of a known cancer patient is **three times** that of controls. Genetic cancers are **not more than 5 percent** of all: **retinoblastoma, familial polyposis coli, cancer of breast**.

### Racial and Geographic *(TOM p31)*
Largely environment: climate, water, diet, habit.

| Population | Common cancers |
| :--- | :--- |
| **Black Africans** | Skin, penis, cervix, liver |
| **Europeans and Americans** | Lung, breast, colon |
| **Japanese** | Stomach: **five times** the American rate |
| **South East Asians** | Nasopharynx |"""),
        _sec("3. Environment and Culture", """### What We Eat, Drink, Inhale and Touch *(TOM p31)*

| Factor | Cancer |
| :--- | :--- |
| **Cigarette smoking** | Oral cavity, pharynx, larynx, esophagus, lung, pancreas, urinary bladder |
| **Alcohol** | Esophagus, liver |
| **Alcohol with tobacco** | Together speed the risk: upper aerodigestive tract |
| **Betel nut chewing** | Cheek and tongue |
| **Industrial materials** | Arsenic, asbestos, benzene, naphthylamine are carcinogenic |
| **Diet** | Overweight, vitamin A deficiency, food rich in animal fat and low in fiber: such as colonic cancer |"""),
        _sec("4. Age, Sex and Preneoplastic Conditions", """### Age *(TOM p31)*
Generally older persons **past the fifth decade**. Exceptions: **acute leukemia** in children, **neuroblastoma** in infancy.

### Sex *(TOM p32)*
More common in **men**, except cancer of **breast, gallbladder and thyroid**.

### Acquired Preneoplastic Conditions *(TOM p32)*
Inflammatory or hyperplastic conditions, or certain benign tumors:
* Chronic atrophic glossitis.
* Leukoplakia of oral cavity, vulva and penis.
* Cirrhosis of liver.
* Chronic irritation.
* Multiple neurofibromas."""),
        _sec("5. Viva Pearls & Must-Draw", """* **Heredity explains 5 percent at most; environment explains the map** *(TOM p30-31)*."""),
    ], [
        _cmp("Tobacco versus Alcohol versus Betel Nut (TOM p31)", "Habit|Site", "Cigarette|Mouth to lung, pancreas, bladder", "Alcohol|Esophagus, liver", "Betel nut|Cheek, tongue"),
        _cmp("Cancers Outside the Age Rule (TOM p31)", "Cancer|Age", "Most cancers|Past the fifth decade", "Acute leukemia|Children", "Neuroblastoma|Infancy"),
    ], "Body outline with habits on one side joined by arrows to the organs they harm; five heads listed below.", [
        "Risk of cancer in relatives of a patient?|Three times the control group [TOM p30]", "Share of genetic cancers?|Not more than 5 percent [TOM p30]", "Three hereditary cancers?|Retinoblastoma, familial polyposis coli and breast cancer [TOM p30]", "Cancer five times commoner in Japan than America?|Stomach [TOM p31]", "Cancer common in South East Asia?|Nasopharyngeal [TOM p31]", "Common cancers of Black Africans?|Skin, penis, cervix and liver [TOM p31]", "Cancers caused by alcohol?|Esophagus and liver [TOM p31]", "Cancers caused by betel nut?|Cheek and tongue [TOM p31]", "Which vitamin deficiency raises risk?|Vitamin A [TOM p31]", "Diet linked to colonic cancer?|High animal fat, low fiber [TOM p31]", "Usual age of cancer?|Past the fifth decade [TOM p31]", "Cancer of infancy?|Neuroblastoma [TOM p31]", "Cancers more common in women?|Breast, gallbladder and thyroid [TOM p32]", "Two oral preneoplastic conditions?|Leukoplakia and chronic atrophic glossitis [TOM p32]", "A liver condition that is preneoplastic?|Cirrhosis [TOM p32]"]),

    _topic("chemical_carcinogenesis", "Carcinogenesis and Chemical Carcinogens", _LONG, [
        "Four groups: chemical, physical, hormonal, biologic (TOM p32).",
        "Initiators act directly, or after activation as procarcinogens (TOM p32).",
        "Promoters: phorbol, phenols, phenobarbital, saccharine (TOM p32).",
        "Initiation mutates DNA and is mostly irreversible (TOM p32).",
        "Promotion does not damage DNA; it must follow initiation (TOM p32)."
    ], "Pyrrhic victory: an alkylating drug cures one cancer and later causes another, usually leukemia (TOM p32).", [
        _lq([("L", "What is carcinogenesis? Write types of carcinogenesis and write in detail about chemical carcinogenesis. (TB)"), ("S", "(a) Initiators of carcinogenesis; (b) Initiation and promotion; (c) Procarcinogens."), ("B", "(1) Define carcinogen; (2) Promoter; (3) Pyrrhic victory; (4) Cocarcinogen; (5) Aflatoxin.")],
            [("Carcinogenesis", "Carcinogenesis or oncogenesis or tumorigenesis means induction of tumors; agents which can induce tumors are called carcinogens.", "TOM p32"), ("Indirect-acting carcinogens or procarcinogens", "These are chemical substances requiring metabolic activation for becoming potent initial carcinogens", "TOM p32"), ("Promoter", "Certain chemical substances lacking the intrinsic carcinogenic potential but helping the initiated cell to proliferate further are called promoter of carcinogenesis.", "TOM p32")]),
        _sec("2. Classification", """### Four Groups of Carcinogens *(TOM p32)*
**Chemical; physical (radiation); hormonal; biologic (virus).**

### Initiators *(TOM p32)*

| Group | Agents | Cancer |
| :--- | :--- | :--- |
| **Direct-acting: alkylating** (no metabolic conversion needed) | Cyclophosphamide, chlorambucil, busulfan, melphalan, nitrosourea, beta-propiolactone, epoxides | A second cancer, usually **leukemia** |
| **Direct-acting: acylating** | Acetyl imidazole | |
| **Indirect: polycyclic aromatic hydrocarbons** (tobacco, smoke, animal foods, industrial oil, polluted air) | Benzanthracene, benzapyrene, methylcholanthrene | Lung, skin, oral cavity, sarcoma |
| **Indirect: aromatic amines and azo dyes** | Beta-naphthylamine, benzidine, azo dyes of food, acetyl aminofluorene | Bladder, hepatocellular carcinoma |
| **Indirect: natural products** | Aflatoxin, actinomycin-D, mitomycin-C, safrole, betel nut | Hepatocellular carcinoma |
| **Indirect: miscellaneous** | Nitroso compounds, vinyl chloride monomer, asbestos, arsenical compounds, nickel, lead, chromium, insecticides, fungicides | Gastric carcinoma, hemangiosarcoma of liver, bronchogenic carcinoma, epidermal hyperplasia, basal cell carcinoma, lung cancer |

**Pyrrhic victory:** alkylating drugs that cured, controlled or delayed one cancer later evoke a second form of cancer.

### Promoters *(TOM p32)*
Phorbol, phenols, drugs like **phenobarbital**, artificial sweetener like **saccharine**."""),
        _sec("3. Mechanism", """### How They Act *(TOM p32)*
* Most are **mutagens**: they bind directly to DNA and RNA, or cytoplasmic proteins, at specific sites and cause **miscoding error** in transcription and replication.
* **Dose:** effect is dose dependent. As printed, "multiple traditional doses have same oncogenicity as a single comparative dose" (fractional is probably meant).
* **Promoters** given afterwards greatly enhance the effect. The promoter **must follow** the initiator."""),
        _sec("4. Stages", """### Initiation *(TOM p32)*
The carcinogen interacts with the DNA of the target cell and causes a mutation that is **more or less irreversible**.
1. **Metabolic activation:** only for procarcinogens, chiefly by **mixed oxidases of cytochrome P-450** in the microsomes of the endoplasmic reticulum or in the nucleus.
2. **Reactive electrophiles:** electron deficient ("protons" as printed); bind electron rich parts of DNA, RNA or protein.
3. **Target molecule:** primarily **DNA**, giving mutagenesis.
4. **Initiated cell:** unrepaired damage becomes permanent only if the altered cell passes through **at least one cycle of proliferation**.

### Promotion *(TOM p32)*
Does **not** damage DNA; it enhances the effect of the carcinogen. Result: further **clonal proliferation** of the initiated cell.

**Cocarcinogens:** two or more initiators (chemical, oncogenic virus, radiant energy) that act in concert to induce malignant transformation."""),
        _sec("5. Viva Pearls & Must-Draw", """* **Initiator loads the gun, promoter pulls the trigger; the order cannot be reversed** (image extra; rule *(TOM p32)*)."""),
    ], [
        _cmp("Initiation versus Promotion (TOM p32)", "Point|Initiation|Promotion", "DNA|Damaged, mutated|Not damaged", "Order|First|Must follow", "Change|More or less irreversible|Clonal proliferation", "Example|Benzapyrene|Phorbol"),
        _cmp("Direct versus Indirect Carcinogens (TOM p32)", "Point|Direct|Indirect (procarcinogen)", "Metabolic activation|Not needed|Needed: cytochrome P-450", "Example|Cyclophosphamide|Benzapyrene"),
    ], "Flow chart: procarcinogen, P-450, electrophile, DNA damage, one cell division, initiated cell, promoter, clone, tumor.", [
        "Define carcinogenesis?|Induction of tumors [TOM p32]", "Four groups of carcinogens?|Chemical, physical, hormonal and biologic [TOM p32]", "Two classes of direct-acting carcinogens?|Alkylating and acylating agents [TOM p32]", "Three alkylating drugs?|Cyclophosphamide, busulfan and melphalan [TOM p32]", "An acylating agent?|Acetyl imidazole [TOM p32]", "What is Pyrrhic victory?|A cancer drug later causes a second cancer, usually leukemia [TOM p32]", "What is a procarcinogen?|A substance that needs metabolic activation [TOM p32]", "Hydrocarbon of tobacco smoke?|Benzapyrene [TOM p32]", "Cancer from beta-naphthylamine?|Bladder cancer [TOM p32]", "Cancer from aflatoxin?|Hepatocellular carcinoma [TOM p32]", "Is phenol an initiator?|No, a promoter [TOM p32]", "Artificial sweetener that promotes?|Saccharine [TOM p32]", "Enzyme system of activation?|Mixed oxidases of cytochrome P-450 [TOM p32]", "Primary target molecule?|DNA [TOM p32]", "When does the damage become permanent?|After at least one cycle of proliferation [TOM p32]", "Does promotion damage DNA?|No [TOM p32]", "What are cocarcinogens?|Two or more initiators acting in concert [TOM p32]"]),

    _topic("physical_hormonal_carcinogenesis", "Physical and Hormonal Carcinogenesis", _LONG, [
        "Physical: radiation and non-radiation (TOM p32-33).",
        "Commonest radiation cancers: leukemia, thyroid, skin, breast, lung, salivary (TOM p33).",
        "Free radicals from water harm DNA (TOM p33).",
        "Estrogen: endometrial cancer; vaginal cancer in daughters (TOM p33).",
        "Anabolic steroids and pills: liver tumors (TOM p33)."
    ], "Even therapeutic irradiation can induce cancer, after a long latent period (TOM p33).", [
        _lq([("L", "Describe physical and hormonal carcinogenesis."), ("S", "(a) Radiation carcinogenesis; (b) Hormones and cancer; (c) Non-radiation physical carcinogenesis."), ("B", "(1) Three radiation induced cancers; (2) Latent period; (3) Estrogen and cancer; (4) Anabolic steroids in athletes; (5) Name four hormone sensitive tissues.")]),
        _sec("2. Radiation", """### Forms *(TOM p33)*
**Ultraviolet** light from sunlight, UV lamp, welder's arc; **ionizing** radiation: X-rays, alpha, beta and gamma rays, radioactive isotopes, protons, neutrons.

### Cancers *(TOM p33)*
Most frequent: **leukemia, thyroid, skin, breast, lung, salivary glands**. Therapeutic irradiation can also cause cancer.

### Facts *(TOM p33)*
1. Tumors appear only after a **long latent period**, in which successive generations of clones develop.
2. Initiation is generally **irreversible**, but at **low dosage** it is amenable to repair.
3. The effect depends on **type of radiation, dose, interval between doses, repair in the intervals**, and **host factors**: age, susceptibility, immune competence, hormones, type of cell."""),
        _sec("3. Mechanism of Radiation", """### Four Ways *(TOM p33)*
* **Alters cellular DNA** directly, and dislodges ions from water and other molecules to form highly reactive **free radicals**.
* Makes the cell vulnerable to other carcinogens: acts as a **co-carcinogen**.
* **Inhibits cell division** and inactivates enzymes.
* **Kills cells**; survivors proliferate and become open to oncogenic influence."""),
        _sec("4. Non-radiation Physical Causes", """### Injury and Implants *(TOM p33)*
* **Mechanical injury:** stones in the gall bladder or urinary tract, healed scars of burns or trauma: suggested to increase risk of carcinoma.
* **Inert implants:** plastic, glass in prosthesis, metal foils cause tumors in **experimental animals**."""),
        _sec("5. Hormonal Carcinogenesis", """### Principle *(TOM p33)*
Carcinoma tends to develop in organs that proliferate under **excessive hormonal stimulation**: breast, endometrium, myometrium, vagina, thyroid, liver, prostate, testis.

| Hormone | Effect |
| :--- | :--- |
| **Estrogen, animals** | Mice: breast, squamous carcinoma of cervix, connective tissue tumor of myometrium. Hamsters: kidney. Rats: benign and malignant liver tumors |
| **Estrogen, women** | Therapy, or an estrogen-secreting granulosa cell tumor of ovary: **endometrial carcinoma**. Mother treated in pregnancy: **adenocarcinoma of vagina** in the adolescent daughter |
| **Contraceptives** | Breast cancer, benign liver tumors, a few hepatocellular carcinomas |
| **Anabolic steroids** (athletes) | Benign and malignant liver tumors |
| **Adenohypophysis overactivity** (animals) | Hyperplasia, then neoplasia of the target organ |"""),
        _sec("6. Viva Pearls & Must-Draw", """* **Radiation both starts a cancer and helps another carcinogen** *(TOM p33)*."""),
    ], [
        _cmp("Radiation versus Non-radiation (TOM p33)", "Type|Agent|Evidence", "Radiation|UV and ionizing rays|Established carcinogens", "Mechanical injury|Stones, scars|Suggested", "Inert implants|Plastic, glass, metal foil|Experimental animals"),
        _cmp("Estrogen in Animals versus Women (TOM p33)", "Who|Tumor", "Mouse|Breast, cervix, myometrium", "Hamster|Kidney", "Rat|Liver", "Woman|Endometrium", "Daughter of treated mother|Vagina"),
    ], "Ray striking a cell: one arrow to DNA, one through water to free radicals; hormone sensitive organs on a body outline.", [
        "Two groups of physical carcinogenesis?|Radiation and non-radiation [TOM p32-33]", "Three sources of ultraviolet light?|Sunlight, UV lamp and welder's arc [TOM p33]", "Six frequent radiation induced cancers?|Leukemia, thyroid, skin, breast, lung and salivary glands [TOM p33]", "Do radiation tumors appear at once?|No, only after a long latent period [TOM p33]", "When can radiation initiation be repaired?|At low dosage [TOM p33]", "Which particles from water damage DNA?|Free radicals [TOM p33]", "What is radiation when it helps another carcinogen?|A co-carcinogen [TOM p33]", "Mechanical causes of cancer?|Gall and urinary stones, scars of burns and trauma [TOM p33]", "Which inert implants cause tumors in animals?|Plastic, glass and metal foils [TOM p33]", "Estrogen therapy raises which cancer in women?|Endometrial carcinoma [TOM p33]", "Daughter of a mother given estrogen in pregnancy?|Adenocarcinoma of the vagina [TOM p33]", "Tumor of an athlete on anabolic steroids?|Liver tumor [TOM p33]", "Contraceptive hormones and cancer?|Breast cancer and liver tumors [TOM p33]", "Ovarian tumor that secretes estrogen?|Granulosa cell tumor [TOM p33]", "Four hormone sensitive tissues?|Breast, endometrium, prostate and thyroid [TOM p33]"]),

    _topic("viral_oxidative_carcinogenesis", "Biologic (Viral) and Oxidative Carcinogenesis", _LONG, [
        "About 20 percent of cancers are virus associated (TOM p33).",
        "RNA viruses: retroviruses with reverse transcriptase (TOM p33).",
        "DNA viruses: papova, herpes, adeno, pox, hepadna (TOM p33).",
        "Provirus joins the host genome (TOM p34).",
        "Vitamins C and E scavenge free radicals (TOM p34)."
    ], "Replication kills the cell; integration transforms it (TOM p34).", [
        _lq([("L", "Describe oncogenic viruses and the mechanism of viral carcinogenesis."), ("S", "(a) Mechanism of biologic carcinogenesis (TB); (b) DNA oncogenic viruses; (c) Oxidative mechanism of carcinogenesis."), ("B", "(1) Provirus; (2) Reverse transcriptase; (3) HTLV; (4) Role of gag, env and pol genes; (5) Free radical scavengers.")]),
        _sec("2. Overview", """### History and Share *(TOM p33)*
* About **20 percent of all cancers** worldwide are virus associated. Biological carcinogenesis is largely **viral oncogenesis**.
* **Sanarelli, Italian physician, 1889:** linked myxomatosis of rabbit with poxvirus (year as printed).
* Two groups: **RNA** and **DNA** oncogenic viruses."""),
        _sec("3. Viruses", """### RNA Oncogenic Viruses *(TOM p33)*
Retroviruses: they hold **reverse transcriptase**, which makes viral DNA from viral RNA.

| Group | Examples |
| :--- | :--- |
| **Acute transforming** | Rous sarcoma virus of chickens; leukemia-sarcoma viruses of avian, feline, bovine, primate |
| **Slow transforming** | Mouse mammary tumor virus: breast cancer in daughter mice |
| **Human T-cell lymphotropic (HTLV)** | Adult T-cell leukemia-lymphoma syndrome, and AIDS |

### DNA Oncogenic Viruses *(TOM p33)*

| Group | Members and effect |
| :--- | :--- |
| **Papovavirus** | Human papilloma virus, polyoma virus, SV-40 (simian vacuolating) |
| **Herpes virus** | Epstein-Barr, human herpes virus, cytomegalovirus, Lucke's frog virus, Marek's disease virus |
| **Adenovirus** | Upper respiratory infection, pharyngitis; no known tumor in man; sarcoma in hamsters |
| **Poxvirus** | Myxomatosis in rabbits; molluscum contagiosum in humans, may induce squamous cell papilloma |
| **Hepadnavirus** | Hepatitis B: acute hepatitis, carrier, chronic hepatitis, cirrhosis, **hepatocellular carcinoma** |"""),
        _sec("4. Mechanism", """### RNA Virus *(TOM p34)*
1. Reverse transcriptase makes a **single strand** of matching viral DNA.
2. DNA dependent DNA synthetase copies it: **double stranded DNA, the provirus**.
3. Provirus **integrates** into the host genome and may transform the cell.
4. Proviral genes are transcribed to messenger RNA, which forms the parts of the virus:

| Gene | Product |
| :--- | :--- |
| **gag** | Core proteins |
| **env** | Envelope glycoprotein |
| **pol** | Reverse transcriptase |

5. Parts assemble at the plasma membrane; the virus leaves by **budding**.

### DNA Virus *(TOM p34)*
* **Replication:** the host cell is lysed and virions are released.
* **Integration:** viral DNA joins host DNA: **neoplastic transformation**."""),
        _sec("5. Oxidative Mechanism", """### Free Radicals *(TOM p34)*
* Active oxygen species and other free radicals are **mutagenic** and mediate later phenotypic and genotypic changes toward neoplasia.
* Made in **all respiring organisms**; increased by disease, carcinogen exposure and stress.
* Scavengers **vitamins C and E** protect in animal models."""),
        _sec("6. Viva Pearls & Must-Draw", """* **gag core, env coat, pol polymerase** *(TOM p34)*.
* **Adenovirus is an oncogenic virus, but not in man** *(TOM p33)*."""),
    ], [
        _cmp("RNA versus DNA Oncogenic Viruses (TOM p33-34)", "Point|RNA|DNA", "Enzyme|Reverse transcriptase|Not needed", "Groups|Three|Five", "Example|HTLV|Human papilloma virus", "Cell|Virus buds out|Lysis or integration"),
        _cmp("Two Fates of a DNA Virus (TOM p34)", "Event|Result", "Replication|Cell lysis", "Integration|Neoplastic transformation"),
    ], "Virus entering a cell: RNA to single DNA strand to double strand provirus, joined into the nucleus, new viruses budding out.", [
        "Share of cancers linked to viruses?|About 20 percent [TOM p33]", "Who first linked a virus and a neoplasm?|Sanarelli, 1889 [TOM p33]", "What was the disease?|Myxomatosis of rabbits [TOM p33]", "Enzyme of retroviruses?|Reverse transcriptase [TOM p33]", "An acute transforming virus?|Rous sarcoma virus [TOM p33]", "A slow transforming virus?|Mouse mammary tumor virus [TOM p33]", "Disease of HTLV?|Adult T-cell leukemia-lymphoma syndrome [TOM p33]", "Five groups of DNA oncogenic viruses?|Papova, herpes, adeno, pox and hepadna [TOM p33]", "Three papovaviruses?|Papilloma, polyoma and SV-40 [TOM p33]", "Is adenovirus oncogenic in man?|Not known to be [TOM p33]", "Poxvirus disease in humans?|Molluscum contagiosum [TOM p33]", "Cancer of hepatitis B virus?|Hepatocellular carcinoma [TOM p33]", "What is the provirus?|Double stranded viral DNA [TOM p34]", "Product of the env gene?|Envelope glycoprotein [TOM p34]", "How does the new virus leave?|By budding from the plasma membrane [TOM p34]", "Which vitamins scavenge free radicals?|C and E [TOM p34]"]),

    _topic("theories_carcinogenesis", "Theories of Carcinogenesis", _LONG, [
        "Embryonic cell rests: Cohnheim, 1875 (TOM p34).",
        "Tissue tension: Ribbert, 1911 (TOM p35).",
        "Genetic theory: the most popular (TOM p35).",
        "Immune surveillance: supported by cancer in AIDS (TOM p35).",
        "Monoclonal: G6PD study in leiomyoma (TOM p35)."
    ], "Epigenetic theory blames the switches of the gene, genetic theory the gene itself (TOM p35).", [
        _lq([("L", "Describe the theories of carcinogenesis."), ("S", "(a) Theories of carcinogenesis (TB); (b) Genetic theory; (c) Immune surveillance theory; (d) Monoclonal hypothesis."), ("B", "(1) Cohnheim's theory; (2) Proto-oncogene; (3) v-onc; (4) Feedback deletion; (5) Multistep theory.")]),
        _sec("2. Tissue and Cell Theories", """### Named Theories *(TOM p34-35)*

| Theory | Author | Idea |
| :--- | :--- | :--- |
| **Embryonic cell rests** | Cohnheim (printed Conheim), **1875** | Islets of cells misplaced in early development stay among other tissues and proliferate later in life |
| **Epithelial and connective tissue balance** | Waldeyer and Thiersch | With age connective tissue loses its checking power; epithelium proliferates to carcinoma |
| **Tissue tension** | Ribbert, **1911** | Tension of the part holds proliferation in check; overactive neighbors, irritation or trauma free the cells, which attain autonomy |
| **Cellular change** | Boveri | Altered nucleus or abnormal chromosome complex; normal cells use oxygen, malignant cells live on **anaerobic glycolysis** |
| **Anaplasia** | Hansmann | Cells revert to embryonic type; more anaplasia, more malignancy |
| **Cell variation** | Haddow | Carcinogen inhibits normal function; growth is an **adaptation** to a bad environment. It is an enzyme poison creating a new enzyme for unlimited growth |
| **Virus** | Gye and Barnand (as printed), **1925** | A virus takes part at some stage |"""),
        _sec("3. Genetic and Epigenetic Theories", """### Epigenetic *(TOM p35)*
Agents act on the **activators or suppressors** of genes, not on genes themselves: abnormal expression.

### Genetic: the Most Popular *(TOM p35)*
* Cells become neoplastic because of **alteration in the DNA**. The secret lies in normal cells, as **proto-oncogenes (c-oncs)**. Mutated cells pass their characters to the next progeny.
* **Overexpression or point mutation** makes the cell produce growth factors or damages normal control. Cause: chemicals, viruses, radiation or random mutation.
* **Oncogenes:** transforming genes present in many tumor cells. Related genes in normal cells: **proto-oncogenes** or cellular oncogenes.
* **v-oncs:** copies of cellular oncogenes in the genome of acute transforming retroviruses.
* **Anti-oncogenes:** genes that normally suppress proliferation are inactivated or deleted.
* **Feedback deletion:** the **repressor molecule** (RNA or protein) is modified; its orderly inhibition is lost and growth is unrestricted."""),
        _sec("4. Viral and Immune Theories", """### How a Virus May Act (Gye) *(TOM p35)*
1. **Parasite** in all tumor cells, passed from cell to cell, stimulating extreme hyperplasia without affecting the genome.
2. **Biologic carcinogen** that releases neoplastic potential already present in cells.
3. **Auto-synthesis:** carcinogens create a self-made cytoplasmic protein that excites unlimited growth.

### Immune Surveillance *(TOM p35)*
* A **competent** host attacks and destroys developing tumor cells; an incompetent host fails.
* Normal cells carry a **self-marker** protein. A chemical carcinogen (**hapten**) joins it; the complex antigen triggers antibody, which eliminates it. The new race of cells has **lost its self-markers** and escapes notice.
* **Support:** high incidence of cancer in **AIDS**."""),
        _sec("5. Clonal and Multistep Theories", """### Monoclonal *(TOM p35)*
Most cancers arise from a **single clone** of transformed cell. Proof: women heterozygous for **G6PD** isoenzymes A and B; all cells of a uterine **leiomyoma** contain either A or B.

### Polyclonal *(TOM p36)*
Preneoplastic events involve **several clones**; two or more cells interact to initiate a tumor.

### Multistep *(TOM p36)*
Shown in vitro and in vivo. Chemical: **initiation, then promotion**. Many tumors combine activation of **oncogenes** with inactivation of **anti-oncogenes**. In some: **dysplasia, carcinoma in situ, invasive carcinoma**."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Names and years:** Cohnheim 1875, Ribbert 1911, Gye 1925 *(TOM p34-35)*."""),
    ], [
        _cmp("Genetic versus Epigenetic Theory (TOM p35)", "Point|Genetic|Epigenetic", "Acts on|DNA of the gene|Activators or suppressors", "Result|Mutation, passed on|Abnormal expression"),
        _cmp("Monoclonal versus Polyclonal (TOM p35-36)", "Point|Monoclonal|Polyclonal", "Origin|One cell|Two or more cells", "Support|G6PD in leiomyoma|Several clones proliferate before cancer"),
        _cmp("c-onc versus v-onc (TOM p35)", "Gene|Place", "c-onc|Normal host cell", "v-onc|Genome of acute transforming retrovirus"),
    ], "Tree of theories: tissue, cell, gene, virus, immune, clone; with author and year on each branch.", [
        "Author of the embryonic cell rest theory?|Cohnheim, 1875 [TOM p34]", "Whose is the epithelium and connective tissue balance theory?|Waldeyer and Thiersch [TOM p35]", "Tissue tension theory?|Ribbert, 1911 [TOM p35]", "Boveri blamed what?|An abnormal chromosome complex [TOM p35]", "How do malignant cells respire?|By anaerobic glycolysis [TOM p35]", "Hypothesis of anaplasia?|Hansmann [TOM p35]", "Haddow hypothesis in one line?|Tumor growth is adaptation to an unfavorable environment [TOM p35]", "Most popular theory?|Genetic theory [TOM p35]", "What is c-onc?|Proto-oncogene in normal cells [TOM p35]", "What is feedback deletion?|Loss of growth control when the repressor molecule is modified [TOM p35]", "Virus theory and year?|Gye and Barnand, 1925 [TOM p35]", "Evidence for immune surveillance?|High incidence of cancer in AIDS [TOM p35]", "What is a chemical carcinogen in that theory?|A hapten [TOM p35]", "Which enzyme proved monoclonal origin?|G6PD [TOM p35]", "In which tumor?|Uterine leiomyoma [TOM p35]", "Sequence in the multistep theory?|Dysplasia, carcinoma in situ, invasive carcinoma [TOM p36]"]),

    _topic("metastasis", "Metastasis: Routes, Steps and Pattern", _LONG, [
        "Discontinuous secondary mass at the site of lodgment (TOM p36).",
        "Fundamentally an embolic process (TOM p36).",
        "Six steps from breaking loose to multiplying (TOM p36).",
        "Lymph for carcinoma; gut veins to liver, body veins to lung (TOM p36).",
        "Seed and soil: Ewing (TOM p37)."
    ], "Mouth goes to the neck nodes, gut goes to the liver, the rest goes to the lung (TOM p36).", [
        _lq([("L", "Define metastasis? describe in detail about routes, steps & pattern of metastasis. (TB)"), ("S", "(a) Routes of metastasis; (b) Steps of metastasis; (c) Seed and soil hypothesis."), ("B", "(1) Define metastasis; (2) Factors controlling metastasis; (3) Transcelomic spread; (4) Mechanistic theory; (5) Lymphatic permeation.")],
            [("Metastasis", "Metastasis is defined as spread of tumor by invasion in such a way that discontinuous secondary tumor mass/masses are formed at the site of lodgment. This metastasis is the transfer of the disease from one organ or part to another not directly connected with it.", "TOM p36"), ("Behavior of metastatic cells", "the tendency to cross the tissue compartment/boundary and intermix with other cell types", "TOM p36")]),
        _sec("2. Principles", """### Why It Matters *(TOM p36)*
Without metastasis, surgical removal of the primary would completely cure the patient. It is fundamentally an **embolic process**.

* **Invasiveness needs:** motility (change of shape and adhesiveness) and ability to **degrade the matrix**.
* **Controlling factors:** proteolysis, cell adhesion, tumor angiogenesis, cell mediated immunity, genetic factors."""),
        _sec("3. Steps", """### Six Steps *(TOM p36)*
1. **Breaking** loose of neoplastic cells from the parent tumor.
2. **Invasion** of the matrix (sarcoma); penetration of the **basement membrane** and connective tissue (carcinoma).
3. **Entry** through the wall of blood and lymphatic vessels.
4. **Survival** in the bloodstream and in compatible tissue; growth factor brings **new vessels** for nutrition.
5. **Emergence** from the vessels as emboli and lodgment in other tissues.
6. **Multiplication** to form a secondary neoplasm.

**Control:** each step probably has its own molecular mechanism. Cells of one tumor differ in ability to spread: a **sub-population** able to metastasize pre-exists, and its size varies with time."""),
        _sec("4. Routes", """### Four Routes *(TOM p36-37)*

| Route | Typical | Example |
| :--- | :--- | :--- |
| **Lymphatics** | Carcinoma, lymphosarcoma | Mouth to **neck nodes**; breast to axillary nodes |
| **Bloodstream** | Veins | Gut by portal vein to **liver**; systemic sites by right heart to **lung**; left heart to any site |
| **Cavities** | Epithelium lined | Respiratory tract, gut, urinogenital tract |
| **Others** | | Transcelomic, cerebrospinal fluid, tissue planes, nerve sheath |

The tumor biology section names three: local invasion, blood vessels, lymphatics *(TOM p34)*. In oral malignancy lymph spread is the main route and blood spread is rare *(TOM p34)*."""),
        _sec("5. Pattern", """### Where Will It Settle *(TOM p37)*
* **Mechanistic theory:** the capillary bed of the **first organ** met is the preferred site.
* **Seed and soil hypothesis (Ewing):** compatible tumor cells (seed) thrive in fertile sites (soil) but not in others.
* **Cell interaction:** surface protein of the malignant cell with an organ specific protein, such as **fibronectin receptor**."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Break, invade, enter, survive, emerge, multiply** *(TOM p36)*."""),
    ], [
        _cmp("Lymphatic versus Blood Spread (TOM p34, p36)", "Point|Lymph|Blood", "Tumor|Carcinoma, lymphosarcoma|Through veins", "Oral cancer|Main route|Rare", "First stop|Regional node|Liver or lung"),
        _cmp("Mechanistic versus Seed and Soil (TOM p37)", "Theory|Site is decided by", "Mechanistic|First capillary bed met", "Seed and soil|Fertile organ for that cell"),
    ], "Six step strip from primary tumor through a vessel to the new site; body map with mouth to neck, gut to liver, veins to lung.", [
        "Define metastasis?|Spread that forms discontinuous secondary masses at the site of lodgment [TOM p36]", "What kind of process is it?|Embolic [TOM p36]", "Why does metastasis matter to the surgeon?|Without it removal of the primary would cure [TOM p36]", "Five controlling factors?|Proteolysis, adhesion, angiogenesis, cell immunity and genes [TOM p36]", "First step?|Breaking loose of cells [TOM p36]", "What does carcinoma penetrate?|The basement membrane [TOM p36]", "Why are new vessels formed?|To give nutrition to the surviving cells [TOM p36]", "Usual first route of carcinoma?|Lymphatics [TOM p36]", "Oral cancer spreads first to?|Neck nodes [TOM p36]", "Breast cancer spreads first to?|Axillary nodes [TOM p36]", "Gut cancer reaches the liver by?|Portal circulation [TOM p36]", "Systemic cancer reaches the lung by?|The right heart [TOM p36]", "Four other routes?|Transcelomic, cerebrospinal fluid, tissue planes and nerve sheath [TOM p37]", "Who supported seed and soil?|Ewing [TOM p37]", "Which is the seed?|The tumor cell [TOM p37]", "Mechanistic theory?|First capillary bed met is the preferred site [TOM p37]"]),

    _topic("grading_of_tumors", "Grading of Tumors: Broder, CIN and Warren", _LONG, [
        "Grading: degree of differentiation (TOM p37).",
        "Two features: anaplasia and rate of growth (TOM p37).",
        "Broder: below 25, 25-50, 50-75, over 75 percent anaplastic (TOM p37).",
        "CIN I, II, III by thirds of the epithelium (TOM p37).",
        "Warren: 1-2, 3-5, 6 or more abnormal mitoses (TOM p37)."
    ], "Keratin pearls mean Broder grade I; no keratin and no visible origin mean grade IV (TOM p37).", [
        _lq([("L", "Discuss grading of tumors with Broder's classification."), ("S", "(a) Broder's classification; (b) CIN grading; (c) Low, intermediate and high grade tumors."), ("B", "(1) Define grading; (2) Warren's grading; (3) CIN III; (4) Broder's grade I; (5) Two histologic features used in grading.")],
            [("Grading", "macroscopic and microscopic degree of differentiation of tumor", "TOM p37")]),
        _sec("2. Meaning and Types", """### Why Grade and Stage *(TOM p37)*
So that different clinicians can **standardize, plan and organize** treatment.

### Grading *(TOM p37)*
How abnormal the cells look under a microscope, and how quickly the tumor is likely to grow and spread. Features are those of **proliferation and differentiation**: the **degree of anaplasia** and the **rate of growth**.

| Grade | Cells | Name |
| :--- | :--- | :--- |
| **Low** | Much like normal, slight change | Well-differentiated |
| **Intermediate** | Between the two | Moderately-differentiated |
| **High** | Very abnormal, little or no resemblance | Poorly-differentiated |"""),
        _sec("3. Broder's Classification", """### Four Grades *(TOM p37)*

| Grade | Anaplastic cells | Picture |
| :--- | :--- | :--- |
| **I** well differentiated | Less than **25 percent** | Mature cells, few nuclear aberrations, **keratin pearls**, individual cell keratinization |
| **II** moderately differentiated | **25 to 50 percent** | Wide range of differentiation, keratin **occasional**, nuclear aberrations moderately abundant; invasion poorly delineated from stroma |
| **III** moderately differentiated (as printed, same name as II) | **50 to 75 percent** | Disorderly, poorly differentiated cells, **no tendency to keratinize**, nuclear aberrations abundant |
| **IV** poorly differentiated | More than **75 percent** | Epithelial origin **cannot be identified** by histology alone; nuclear aberrations abundant, no keratin |"""),
        _sec("4. CIN and Warren", """### Cervical Intraepithelial Neoplasia *(TOM p37)*
Grades dysplasia and carcinoma in situ together.

| Grade | Thickness of epithelium involved |
| :--- | :--- |
| **CIN I** | Less than one third |
| **CIN II** | One third to two thirds |
| **CIN III** | Full thickness, equivalent to **carcinoma in situ** |

### Warren's Grading *(TOM p37)*

| Grade | Abnormal mitoses per high power field |
| :--- | :--- |
| **I** | 1 to 2 |
| **II** | 3 to 5 |
| **III** | 6 or more |"""),
        _sec("5. Viva Pearls & Must-Draw", """* **Grade is read under the microscope, stage in the patient** *(TOM p37)*."""),
    ], [
        _cmp("Grading versus Staging (TOM p37)", "Point|Grading|Staging", "Measures|Differentiation|Extent of spread", "Tool|Microscope|Clinical examination, imaging, pathology", "System|Broder|TNM"),
        _cmp("Broder I versus IV (TOM p37)", "Point|I|IV", "Anaplastic cells|Below 25 percent|Above 75 percent", "Keratin|Pearls|None", "Origin|Clear|Cannot be identified"),
    ], "Four microscope fields for Broder I to IV with fewer pearls and more dark cells; three epithelial strips for CIN I to III.", [
        "Define grading?|Macroscopic and microscopic degree of differentiation of tumor [TOM p37]", "Two histologic features used?|Degree of anaplasia and rate of growth [TOM p37]", "Low grade means?|Well differentiated [TOM p37]", "High grade means?|Poorly differentiated [TOM p37]", "Broder I: anaplastic cells?|Less than 25 percent [TOM p37]", "Hallmark of Broder I?|Keratin pearls [TOM p37]", "Broder II?|25 to 50 percent, keratin occasional [TOM p37]", "Broder III?|50 to 75 percent, no tendency to keratinize [TOM p37]", "Broder IV?|More than 75 percent; origin not identifiable by histology alone [TOM p37]", "Full form of CIN?|Cervical intraepithelial neoplasia [TOM p37]", "CIN I?|Less than one third of the epithelium [TOM p37]", "CIN III equals?|Carcinoma in situ [TOM p37]", "Warren's grading counts what?|Abnormal mitoses per high power field [TOM p37]", "Warren's grade III?|Six or more [TOM p37]", "Purpose of grading and staging?|To standardize, plan and organize treatment [TOM p37]"]),

    _topic("staging_of_tumors", "Staging of Tumors: TNM, AJC, Dukes and STNMP", _LONG, [
        "Staging: extent of spread within the patient (TOM p37).",
        "TNM: Pierre Denoix, 1940s; developed by UICC (TOM p38).",
        "T1 to 2 cm, T2 to 4, T3 over 4, T4 invades (TOM p38).",
        "N1 under 3 cm, N2 to 6 cm, N3 over 6 cm (TOM p38).",
        "Dukes A, B, C: cure 100, 70, 30 percent (TOM p38)."
    ], "Any node takes the patient to stage 3 at least; any metastasis to stage 4C (TOM p38).", [
        _lq([("L", "Discuss staging of tumors. Describe the TNM system and stage grouping."), ("S", "(a) TNM staging of tumor grading (TB, wording as printed); (b) STNMP system; (c) Objectives of staging."), ("B", "(1) Define staging; (2) T4; (3) N2c; (4) Dukes staging; (5) S6 site.")],
            [("Staging", "It is the extent of spread of tumor within patients.", "TOM p37")]),
        _sec("2. Assessment and Objectives", """### How It Is Assessed *(TOM p38)*
Clinical examination (size and extent); investigations (radiology, sonography); **pathology** (biopsy, cytology: very important); degree of **infiltration**; **metastasis** to regional nodes, same side or opposite, fixed or not, and distant.

### Objectives *(TOM p38)*
Treatment planning; prognosis; evaluation of treatment; exchange of information between centers; continuing investigation of human cancer."""),
        _sec("3. TNM", """### System *(TOM p38)*
First reported by **Pierre Denoix in the 1940s**; universally accepted; developed by **UICC** (Union Internationale Centre of Cancer, as printed).

| T | Primary tumor |
| :--- | :--- |
| **Tx** | Cannot be assessed |
| **T0** | No evidence of primary |
| **Tis** | Carcinoma in situ |
| **T1** | 2 cm or less |
| **T2** | 2 to 4 cm |
| **T3** | More than 4 cm |
| **T4** | Any size, invades adjacent structure: cortical bone, inferior alveolar nerve, floor of mouth, skin of face |

| N | Regional lymph nodes |
| :--- | :--- |
| **Nx** | Cannot be assessed |
| **N0** | None |
| **N1** | Single ipsilateral, less than 3 cm. **N1a:** considered not to contain growth; **N1b:** considered to contain growth |
| **N2** | Not more than 6 cm. **N2a:** single ipsilateral, 3 to 6 cm; **N2b:** multiple ipsilateral, under 6 cm; **N2c:** bilateral or contralateral, under 6 cm |
| **N3** | More than 6 cm and fixed. **N3a:** ipsilateral; **N3b:** bilateral; **N3c:** contralateral |

| M | Distant metastasis |
| :--- | :--- |
| **Mx, M0, M1** | Cannot be assessed; none; present |

**M1 notation:** PUL lung, OSS bone, HEP liver, BRA brain, LYM nodes, MAR marrow, PLE pleura, PER peritoneum, SKI skin, OTH other."""),
        _sec("4. AJC Stage Grouping", """### Stages 0 to 4 *(TOM p38)*

| Stage | TNM |
| :--- | :--- |
| **0** | T0 N0 M0 (as printed; carcinoma in situ is not mentioned) |
| **1** | T1 N0 M0 |
| **2** | T2 N0 M0 |
| **3** | T3 N0 M0; T1, T2 or T3 with N1 M0 |
| **4A** | T4 N0 M0; T4 N1 M0; any T N2 M0 |
| **4B** | Any T N3 M0 |
| **4C** | Any T, any N, M1 |"""),
        _sec("5. Dukes and STNMP", """### Dukes ABC: Cancer of Bowel *(TOM p38)*

| Stage | Extent | Cure |
| :--- | :--- | :--- |
| **A** | Submucosa and muscle | 100 percent |
| **B** | Entire wall into pericolic or perirectal tissue | 70 percent |
| **C** | Lymph node metastasis | 30 percent |

### STNMP *(TOM p38-39)*

| Letter | Grades |
| :--- | :--- |
| **S** site | S1 lip and skin; S2 lip mucosa; S3 tongue; S4 cheek; S5 palate; S6 floor of mouth; S7 alveolar process; S8 antrum; S9 central carcinoma of bone |
| **T** size | T1 under 2 cm; T2 2 to 4 cm; T3 4 to 6 cm, beyond the primary region and through adjacent periosteum; T4 over 6 cm, into adjacent structures |
| **N** nodes | N0 none palpable; N1 equivocal enlargement (printed equifocal); N2 palpable homolateral, not fixed; N3 same, fixed; N4 contralateral or bilateral, not fixed; N5 same, fixed |
| **M** | M0 none; M1 clinical evidence without definite histological or radiographic proof; M2 proven beyond regional nodes |
| **P** pathology | P0 hyperkeratotic lesion with atypia; P1 carcinoma in situ; P2 basal cell carcinoma; P3 verrucous carcinoma; then well, moderately and poorly differentiated squamous cell carcinoma (printed without numbers) |"""),
        _sec("6. Viva Pearls & Must-Draw", """* **2, 4 for the tumor; 3, 6 for the node** *(TOM p38)*.
* **T3 differs:** over 4 cm in TNM, 4 to 6 cm in STNMP *(TOM p38)*."""),
    ], [
        _cmp("TNM versus STNMP (TOM p38-39)", "Point|TNM|STNMP", "Adds|None|Site and pathology", "T3|Over 4 cm|4 to 6 cm", "T4|Any size with invasion|Over 6 cm with invasion", "Nodes|By size, N0 to N3|By fixity, N0 to N5"),
        _cmp("N2a, N2b and N2c (TOM p38)", "Class|Nodes", "N2a|One, same side, 3 to 6 cm", "N2b|Many, same side, under 6 cm", "N2c|Both or opposite side, under 6 cm"),
    ], "Three rulers: T with 2 and 4 cm, N with 3 and 6 cm, M yes or no; beside them a stage ladder 1 to 4C.", [
        "Define staging?|The extent of spread of tumor within patients [TOM p37]", "Who first reported TNM?|Pierre Denoix in the 1940s [TOM p38]", "Which body developed it?|UICC [TOM p38]", "T1?|2 cm or less [TOM p38]", "T2?|2 to 4 cm [TOM p38]", "T3?|More than 4 cm [TOM p38]", "T4?|Any size invading adjacent structures [TOM p38]", "Tis?|Carcinoma in situ [TOM p38]", "N1?|Single ipsilateral node under 3 cm [TOM p38]", "N2c?|Bilateral or contralateral nodes under 6 cm [TOM p38]", "N3?|Node over 6 cm and fixed [TOM p38]", "Stage of T2 N1 M0?|Stage 3 [TOM p38]", "Stage of T4 N0 M0?|Stage 4A [TOM p38]", "Stage of any M1?|Stage 4C [TOM p38]", "Notation for lung metastasis?|PUL [TOM p38]", "Dukes staging is for which cancer?|Bowel [TOM p38]", "Cure rate in Dukes C?|30 percent [TOM p38]", "What do S and P stand for in STNMP?|Site and pathology [TOM p38-39]", "S3?|Tongue [TOM p38]", "Three objectives of staging?|Treatment planning, prognosis and exchange of information [TOM p38]"]),
]
