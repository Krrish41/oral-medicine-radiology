# -*- coding: utf-8 -*-
"""
Oral Medicine and Radiology Pro - Part B: Radiology
DMR Reference Chapter 5: Radiation Biology (PDF pages 62-75)

Essay topics:
1. Radiation Biology: Deterministic and Stochastic Effects, Direct and Indirect Action, Molecular and Cellular Effects
2. Somatic and Genetic Effects, Radiosensitivity (Casarett), Factors Affecting Tissue Response and Critical Organs
3. Effects of Radiation on Tissues and Organs: Oral Complications, Acute Radiation Syndrome and Effects on the Embryo
4. Radiotherapy: Classification of Tumours, Modalities, Preparation, Fractionation, Advantages and Recent Developments
"""

CHAPTERS = [
    {
        "id": "rad_r05_mechanisms_direct_indirect",
        "title": "Radiation Biology: Deterministic and Stochastic Effects, Direct and Indirect Action, Molecular and Cellular Effects",
        "badge": "15-Mark Essay Model",
        "category": "Radiology: Physics and Biology",
        "reading_time": "11 min read",
        "key_points": [
            "Radiation biology is the study of the effects of ionizing radiation on living systems; the initial interaction occurs at the level of the electron (DMR Reference, p62).",
            "An X-ray photon striking matter undergoes coherent scattering, photoelectric effect, Compton scattering or passes through unaffected; energy transfer removes an electron and ionizes the atom (flowchart, p62).",
            "Deterministic effects: severity proportional to dose, with a threshold (e.g. oral changes after radiotherapy). Stochastic effects: probability, not severity, is dose dependent, with no threshold (e.g. radiation induced cancer) (p63).",
            "Dose-response curves: threshold, linear and linear non-threshold (Figs 5.1A to C, p63).",
            "Direct (target) action: photon or secondary electron ionizes macromolecules such as DNA or RNA (p63).",
            "Indirect (poison chemical) action: water is ionized and releases free radicals, which can combine into toxins such as hydrogen peroxide (p64).",
            "Cell kinetics: mitotic delay, cell death or recovery, depending on dose, period, fractionation and interval (p64).",
            "Acute exposure (large dose, short time, e.g. nuclear accident) is not seen with dental diagnostic radiation; chronic exposure is small repeated doses (p65)."
        ],
        "clinical_pearl": "Dental diagnostic radiation never produces acute exposure; its concern is stochastic - there is no threshold for cancer induction, which is why every unnecessary film is avoided even though no single film produces a visible effect.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Define radiation biology. Describe the direct and indirect theories of radiation injury and the effects of radiation at the molecular and cellular levels.
* **Short Notes (5 Marks each):** (a) Deterministic versus stochastic effects; (b) Radiolysis of water / indirect action; (c) Dose-response curves; (d) Effect of radiation on cell kinetics.
* **Brief Answers (2 Marks each):** (1) Define radiation biology; (2) Define stochastic effect; (3) What is mitotic delay? (4) Give an example of a deterministic effect; (5) What toxin can free radicals form?

### Formal Verbatim Definitions *(DMR Reference)*
> **Radiation Biology:** "Radiation Biology is defined as the study of the effects of ionizing radiation on living systems." *(p62)*

> **Deterministic effect:** "Is an effect in which the severity of the response is proportional to the dose. These effects have a dose threshold below which the response is not seen." *(p63)*

> **Stochastic effect:** "It is that effect for which the probability of the occurrence of a change, rather than its severity is dose dependent. These effects do not have a dose threshold." *(p63)*

> **Direct or Target Action Theory:** "is that effect which occurs when the energy of a photon or secondary electron ionizes biological macromolecules." *(p63)*

> **Indirect action:** "When the photon is absorbed by the water molecule, it is ionized and releases free radicals which further interact and produce changes in the biologic molecule, this effect is termed 'indirect'." *(p64)*

> **Mitotic delay:** "Inhibition of progression of cell through the cell cycle." *(p64)*

> **Acute exposure:** "This occurs when a large dose of radiation is absorbed in a short period of time, e.g. Nuclear accident." *(p65)*

> **Chronic exposure:** "This occurs when small amounts of radiations are absorbed repeatedly over a long period of time." *(p65)*"""
            },
            {
                "title": "2. Classification: The Two Flowcharts of the Chapter",
                "content": """### Sequence of Events When an X-ray Photon Strikes Matter *(DMR Reference, p62 flowchart)*
X-ray photon -> matter -> (1) coherent scattering; (2) photoelectric effect; (3) Compton scattering; (4) pass through unaffected -> **transfer of energy to the atom -> removal of electron -> ionization of the atom**.

### Effect of Radiation on the Biological Tissues *(p62 flowchart)*
* **Radiation effects:** 1. Deterministic; 2. Stochastic.
* **Mechanism:** 1. Direct; 2. Indirect.
* **Level:** 1. Effect on biological molecules - (a) proteins, (b) nucleic acid; 2. Effect at cellular levels - (a) intracellular: (i) nucleus, (ii) chromosomes, (iii) cytoplasm; (b) cell kinetics: (i) mitotic delay, (ii) cell death, (iii) recovery.
* **Exposure:** 1. Acute; 2. Chronic.
* **Outcome:** 1. Somatic changes; 2. Genetic mutation.
* **Somatic:** 1. Injured during life span - (i) immediate acute radiation syndrome, (ii) late chronic low exposure; 2. Shortening of life span.

### Dose-Response Curves (Figs 5.1A to C) *(p63)*
| Curve | Meaning |
| :--- | :--- |
| **A. Threshold** | Below a certain level (threshold) no response is seen |
| **B. Linear** | Response is proportional to dose |
| **C. Linear non-threshold** | Response is seen at any dose |

The initial changes at the electron are the basis for modification of biological molecules, then of cells and organism; changes may persist for hours, decades or generations, or kill the cell or organism *(p62-63)*."""
            },
            {
                "title": "3. Pathophysiology: Direct (Target) Action Theory",
                "content": """*(DMR Reference, p63, Fig. 5.2)*
### Changes occur due to:
1. **Absorption of energy** by biological molecules.
2. **Transfer of energy** between unstable intermediate molecules.
3. **Formation of stable damaged molecules** by dissociation or cross-linking - structurally different, so a biological change results.

### The Target
* Specific targets, probably **DNA or RNA in the nucleus**, take a **direct hit** from an X-ray photon or ejected high energy electron, breaking the relatively weak bonds between nucleic acids.
* **Subsequent effects:** (1) inability to pass on information; (2) abnormal replication; (3) cell death; (4) only temporary changes - DNA repaired before further division.
* Hit on **somatic cells** -> **radiation induced malignancy**; on **reproductive stem cells** -> **radiation induced congenital abnormalities**.

### What Decides the Outcome
1. Type and number of nucleic acid bonds broken.
2. Intensity and type of radiation.
3. Time between exposures.
4. Ability of the cell to repair the damage.

Fig. 5.2: the photon causes **ionization, excitation or breaking of molecular bonds**, all causing chemical changes that result in biological damage."""
            },
            {
                "title": "4. Pathophysiology: Indirect Action (Poison Chemical Theory)",
                "content": """*(DMR Reference, p64, Figs 5.3 and 5.4)*
1. **Water is the predominant molecule** of the biological system.
2. A photon absorbed by water **ionizes** it and releases **free radicals** (Fig. 5.3).
3. Free radicals interact with and change biologic molecules - the **'indirect'** effect.
4. Free radicals can **combine with each other to form toxins such as hydrogen peroxide** (Fig. 5.4).

In the radiobiology section: radiation kills cells by interaction with water producing charged molecules that disrupt biochemical processes; free radicals cause **most of the chemical damage to DNA**; damage is modified by **oxygen concentration, temperature** and other intracellular components *(p73-74)*."""
            },
            {
                "title": "5. Effects on Biological Molecules and Cells",
                "content": """### Effect on Biological Molecules *(DMR Reference, p64)*
| Molecule | Effects |
| :--- | :--- |
| **Proteins** | Denaturation; inter- and intramolecular cross-linking; enzymes inactivated - failure of conversion of substrate to product |
| **Nucleic acids** | Change or loss of base; disruption of hydrogen bonds between DNA strands; breakage of DNA strands; cross-linking of DNA strands |

### Intracellular Effects *(p64)*
* **Nucleus:** inhibition of cell division.
* **Chromosomes:** single or double armed aberrations (Fig. 5.5): irradiation **after DNA synthesis -> single-arm (chromatid)** aberration; **before DNA synthesis -> double-arm (chromosome)** aberration.
* **Cytoplasm:** increased plasma membrane permeability to **sodium and potassium**; swelling and disorganization of **mitochondria**; **focal cytoplasmic necrosis**.

### Effect on Cell Kinetics *(p64)*
Affects cell division and maturation; depends on:
1. **Dose** - high or low.
2. **Period** - acute or chronic.
3. **Nature of dose** - fractionalized or at one time.
4. **Interval** between doses.

**Effects seen:** (1) **mitotic delay**; (2) **cell death** - if damage is total, no recovery; (3) **recovery** - depends on the factors above. Fig. 5.6: the larger the dose, the greater the fall in mitotic activity and the longer the recovery.

### Acute versus Chronic Exposure *(p65)*
* **Acute:** large dose in a short time (nuclear accident); far more damage than chronic; **not seen with dental diagnostic radiation**.
* **Chronic:** small amounts absorbed repeatedly over a long period."""
            },
            {
                "title": "6. Differential Table: Deterministic versus Stochastic; Direct versus Indirect",
                "content": """| Feature | Deterministic | Stochastic |
| :--- | :--- | :--- |
| Dose relation | **Severity** proportional to dose *(p63)* | **Probability** dose dependent, not severity |
| Threshold | **Present** | **Absent** |
| Mechanism | Usually cell killing; occurs in all people with a large enough dose | - |
| Example | Oral changes after radiotherapy; developmental abnormalities in organogenesis *(p71)* | Radiation induced cancer |

| Feature | Direct (target) | Indirect (poison chemical) |
| :--- | :--- | :--- |
| Target | Macromolecules - DNA, RNA *(p63)* | Water *(p64)* |
| Mediator | Photon or secondary electron | Free radicals, hydrogen peroxide |
| Share of DNA damage | - | Most of the chemical damage to DNA *(p74)* |"""
            },
            {
                "title": "7. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Initial interaction is at the level of the electron** (p62).
* **Four fates of a photon:** coherent, photoelectric, Compton, pass through (p62).
* **Threshold, linear, linear non-threshold curves** (p63).
* **Cancer = stochastic; radiotherapy oral changes = deterministic** (p63).
* **Target = DNA/RNA;** somatic hit -> malignancy, stem cell hit -> congenital abnormality (p63).
* **Water -> free radicals -> hydrogen peroxide** (p64).
* **After DNA synthesis = chromatid (single arm); before = chromosome (double arm)** aberration (p64).
* **Acute exposure is not seen in dental radiography** (p65)."""
            },
            {
                "title": "8. Must-Draw Diagram: Direct and Indirect Action with Dose-Response Curves",
                "content": """Draw a **DNA double helix** with (a) a photon or electron breaking a strand directly and (b) a water molecule ionized to free radicals that attack the DNA, with H2O2 formation. Beneath it draw the **three dose-response curves** (threshold, linear, linear non-threshold). View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Deterministic versus Stochastic Effects (DMR p63)",
                "headers": ["Feature", "Deterministic", "Stochastic"],
                "rows": [
                    ["Dose dependence", "Severity", "Probability"],
                    ["Threshold", "Yes", "No"],
                    ["Example", "Oral changes after radiotherapy", "Radiation induced cancer"]
                ]
            }
        ],
        "must_draw": "Direct action (photon or electron breaking DNA) versus indirect action (radiolysis of water, free radicals, hydrogen peroxide) with threshold, linear and linear non-threshold dose-response curves.",
        "viva_questions": [
            "Define radiation biology. (Answer: The study of the effects of ionizing radiation on living systems [p62].)",
            "At what level does the initial interaction occur? (Answer: At the level of the electron [p62].)",
            "Define deterministic effect. (Answer: Severity proportional to dose, with a threshold below which no response is seen [p63].)",
            "Define stochastic effect. (Answer: Probability, not severity, is dose dependent; no threshold [p63].)",
            "Give an example of each. (Answer: Deterministic - oral changes after radiotherapy; stochastic - radiation induced cancer [p63].)",
            "Name the three dose-response curves. (Answer: Threshold, linear and linear non-threshold [p63].)",
            "What is the direct action theory? (Answer: Energy of a photon or secondary electron ionizes biological macromolecules [p63].)",
            "What is the target in direct action? (Answer: Probably DNA or RNA in the nucleus [p63].)",
            "What results from a hit on reproductive stem cells? (Answer: Radiation induced congenital abnormalities [p63].)",
            "What is the indirect action theory? (Answer: Water ionized to free radicals that change biologic molecules [p64].)",
            "Which toxin can free radicals form? (Answer: Hydrogen peroxide [p64].)",
            "List the effects on nucleic acids. (Answer: Change or loss of base, disrupted hydrogen bonds, strand breakage, cross-linking [p64].)",
            "When does a chromatid (single-arm) aberration occur? (Answer: Irradiation after DNA synthesis [p64].)",
            "What cytoplasmic changes occur? (Answer: Increased Na and K permeability, mitochondrial swelling, focal cytoplasmic necrosis [p64].)",
            "What are the three effects on cell kinetics? (Answer: Mitotic delay, cell death and recovery [p64].)",
            "Is acute exposure seen in dental radiography? (Answer: No [p65].)"
        ]
    },
    {
        "id": "rad_r05_somatic_genetic_radiosensitivity",
        "title": "Somatic and Genetic Effects, Radiosensitivity (Casarett), Factors Affecting Tissue Response and Critical Organs",
        "badge": "15-Mark Essay Model",
        "category": "Radiology: Physics and Biology",
        "reading_time": "13 min read",
        "key_points": [
            "Somatic damage occurs in the living organism and is not carried forward; the most important are radiation induced cancers - thyroid, oesophageal, brain, salivary gland, skin, sinus, marrow and leukaemia (DMR Reference, p65).",
            "Salivary tumour risk may apply only with a cumulative parotid dose of 500 mGy or more (p65).",
            "4 percent chance of mental retardation per 100 mSv at 8 to 15 weeks of gestation; a full set of dental films with a lead apron gives the embryo less than 3 mSv; cataract threshold 2 Gy to more than 5 Gy (p65).",
            "Genetic doubling dose for mutations resulting in death in humans is approximately 2 Sv (p65).",
            "Radiocurability, radiosensitivity and radioresponsiveness are distinct terms (p66).",
            "Casarett's five categories: vegetative intermitotic (most sensitive), differentiating intermitotic, multipotential connective tissue, reverting postmitotic, fixed postmitotic (most resistant) (p66).",
            "Fifteen factors affect the response of tissues, including oxygenation (hypoxia raises radioresistance 2 or 3 times) and chemical protectors (p67).",
            "Critical organs in dental radiography: bone marrow (13 mR per FMX), thyroid (40 mR), gonads (male 0.3 mR) and eye (a few mR) (p67)."
        ],
        "clinical_pearl": "The primary somatic risk from dental radiography is leukaemia in the young, because every bone holds red marrow at birth; and the thyroid lies in the primary beam only in cephalometry and curved surface tomography - which is where the thyroid collar earns its place.",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Classify cells according to radiosensitivity. Discuss the factors affecting the response of tissues to radiation and the critical organs in dental radiography.
* **Short Notes (5 Marks each):** (a) Casarett's classification; (b) Somatic versus genetic effects; (c) Doubling dose; (d) Radiosensitivity, radioresponsiveness and radiocurability.
* **Brief Answers (2 Marks each):** (1) Define doubling dose; (2) Most radiosensitive cells; (3) Bone marrow dose from FMX; (4) Effect of hypoxia on radioresistance; (5) Cataract threshold.

### Verbatim Definitions *(DMR Reference)*
> **Somatic damage:** "This damage occurs in the living cell/organism and is not carried forward once the cell/organism dies." *(p65)*

> **Doubling dose:** "It is the amount of radiation a population requires to produce in the next generation as many additional mutations as arise spontaneously." *(p65)*

> **Radiocurability:** "Is defined as the ability of radiations to reduce the number of malignant cells below a critical level such that no further clinical manifestation of their presence will occur during the remaining life time of the host." *(p66)*

> **Radiosensitivity:** "It is defined as the ability of radiations to biologically change, (i.e. cell killing or a destruction of reproduction integrity) cells comprising a tumor or other tissue." *(p66)*

> **Radioresponsiveness:** "This refers to the time required for any changes to occur and can be measured in terms of the rate at which the clinical manifestations of radiation induced biologic change take place." *(p66)*

> **Latent period:** "This is the period between the time of irradiation and the appearance of the effect." *(p67)*"""
            },
            {
                "title": "2. Somatic Damage and Genetic Damage",
                "content": """### Somatic Damage *(DMR Reference, p65)*
**A. Injuries during the life span**
* **Radiation induced cancers** (most important; believed to arise by modifying DNA, exact mechanism not well understood):
  1. Thyroid cancer.
  2. Oesophageal cancer.
  3. Brain and nervous system cancers.
  4. **Salivary gland cancers** - increased after head and neck treatment; risk was thought highest with full mouth examinations before age 20, but may be true only with a **cumulative parotid dose of 500 mGy or more**.
  5. Skin, paranasal sinuses and bone marrow cancers.
  6. **Leukaemia.**
* **Other late somatic changes:**
  1. **Retarded growth and development** (depends on age and amount).
  2. **Mental retardation** - estimated **4 percent per 100 mSv at 8 to 15 weeks** of gestation; embryo dose from a full set of dental radiographs with lead apron **less than 3 mSv**.
  3. **Cataracts** - threshold **2 Gy to more than 5 Gy**.

**B. Shortening of the life span.**

### Genetic Damage *(p65)*
* Genetic cells = **germ cells** in the reproductive organs (chromosomes, genes, DNA).
* Damage -> loss or rearrangement of genetic material -> **genetic mutations**, more commonly seen in the **next and subsequent generations**.
* **Doubling dose** in humans for mutations resulting in death = **approximately 2 Sv**.

### Short-term versus Long-term Effects on Tissues *(p65-66)*
* **Short-term:** decided by sensitivity of **parenchymal cells**. Continuously proliferating cells (bone marrow, oral mucous membrane) show effects quickly (**highly radiosensitive**); cells that rarely divide (muscle) show little hypoplasia (**low radiosensitivity**).
* **Long-term deterministic:** decided by damage to the **fine vasculature** (capillaries and connective tissue are of intermediate sensitivity): swelling, degeneration and necrosis -> increased permeability -> perivascular fibrosis -> narrowed lumens -> impaired oxygen and nutrient transport -> **progressive fibroatrophy**, loss of function, reduced resistance to infection and trauma."""
            },
            {
                "title": "3. Classification: Casarett's Categories and Organ Radiosensitivity",
                "content": """Different cells of the same individual respond differently; **Casarett** divided mammalian cells into **five categories** on the basis of histologic observation of early cell death *(DMR Reference, p66)*:

| Category | Radiosensitivity | Features | Examples |
| :--- | :--- | :--- | :--- |
| **1. Vegetative intermitotic** | **Most radiosensitive** | Divide regularly, long mitotic futures, no differentiation between mitoses, short life span | Early precursor stem cells of spermatogenic or erythroblastic series; **basal cells of oral mucous membrane** |
| **2. Differentiating intermitotic** | Less radiosensitive | Divide regularly but less often; some differentiation between divisions | **Inner enamel epithelium** of developing teeth; intermediate haematopoietic cells; spermatocytes and oocytes |
| **3. Multipotential connective tissue** | **Intermediate** | Divide regularly, limited differentiation | Vascular endothelial cells, fibroblasts, mesenchymal cells |
| **4. Reverting postmitotic** | Radioresistant | Divide infrequently, long life span, die without dividing; divide only under special conditions | **Acinar and ductal cells of salivary glands** and pancreas; parenchyma of liver, kidney, thyroid |
| **5. Fixed postmitotic** | **Most radioresistant** | Do not divide even on demand | **Neurons, striated muscle**, differentiated squamous cells near the surface of oral mucosa |

### Relative Radiosensitivity of Organs *(p66)*
| Sensitivity | Organs |
| :--- | :--- |
| **High** | Lymphoid organs, bone marrow, testes, intestines, mucous membrane |
| **Intermediate** | Fine vasculature, growing cartilage, growing bone, salivary glands, lungs, kidneys, liver |
| **Low** | Optic lens, mature erythrocytes, muscle cells, neurons |

### Radiocurability, Radiosensitivity, Radioresponsiveness *(p66)*
* Radiocurability of a tumour relates to its **radiosensitivity regardless of its radioresponsiveness**.
* A tumour that **shrinks rapidly** after any amount of radiation is **radioresponsive**.
* Context: in India around **40 percent of all cancers are oral cancers**; radiotherapy is used for nose, nasopharynx, sinus and oropharynx cancers and as adjuvant therapy in head and neck cancer, with oral sequelae causing considerable misery *(p66)*."""
            },
            {
                "title": "4. Fifteen Factors Affecting Biologic Tissues",
                "content": """*(DMR Reference, p67)*
1. **Nature of tissue** - radioresponsive or radioresistant.
2. **Area irradiated** - for the same dose, a smaller area gives less effect.
3. **Rate of dose** - a small dose spread over a long period gives less effect.
4. **Fractionization** - dividing the dose with gaps helps recovery.
5. **Latent period** - time between irradiation and appearance of effect.
6. **Age** - younger patient, greater chance of recovery.
7. **Recovery power** - undifferentiated cells recover better.
8. **Type of cell** - somatic: effect in the same generation; genetic: in the next generation.
9. **Type of irradiation** - low energy, high energy or linear energy transfer.
10. **Oxygenation** - greater oxygenation, greater recovery (hyperbaric oxygen treats radiation necrosis); but radioresistance of many systems **increases by a factor of 2 or 3 under hypoxia**.
11. **Chemical protectors** - amino compounds, disulphides and amino groups act as **free radical scavengers**.
12. **Stage of development** - primitive, undifferentiated, mitotic tissue is damaged more.
13. **Tissue threshold** - greater threshold, less damage; somatic changes need the threshold exceeded; **genetic changes occur with any dose**.
14. **Part of body exposed** - larger part, greater hazard; a local dose may be safe that would be lethal to the whole body.
15. **Species and individuals** - median lethal dose varies; individual variation of the Maximum Permissible Dose approximately **50 percent**."""
            },
            {
                "title": "5. Specialty Considerations: Critical Organs in Dental Radiography",
                "content": """*(DMR Reference, p67)*
| Critical organ | Dental dose (as printed) | Damaging dose / significance |
| :--- | :--- | :--- |
| **Bone marrow** | **13 mR** for full mouth IOPA | Maximum of **200 R** needed for marrow damage - risk small. **Primary somatic risk = leukaemia**, especially in the young (all bones have **red marrow at birth**; some turns to yellow fatty marrow with age) |
| **Thyroid** | **40 mR** for full mouth IOPA | **10 R** will produce thyroid cancer. All dental radiography gives scattered radiation to the thyroid **except cephalometry and curved surface tomography, where the thyroid is in the primary beam** |
| **Gonads** | A single intraoral film gives **100 to 900 mR** to the face; **male gonads 0.3 mR**; **female gonads 0.03 to 0.001 mR** (placed internally) | Average person receives 0.3 mR from the sun and other radioactive materials - gonadal exposure minimal; mainly via **scattered** radiation |
| **Eye** | A full mouth series gives **only a few mR** | **Cataract after 500 R** |

*Cataract threshold is given as **2 Gy to more than 5 Gy** (p65) and as **500 R** (p67). **Answer: about 2 Gy** for a single dose; newer guidance lowers it to 0.5 Gy (extra).*"""
            },
            {
                "title": "6. Comparison Tables",
                "content": """### Somatic versus Genetic Damage *(p65, p67)*
| Feature | Somatic | Genetic |
| :--- | :--- | :--- |
| Cells | Body cells | Germ cells in reproductive organs |
| Seen in | Same generation; not carried forward | Next and subsequent generations |
| Threshold | Needs tissue threshold exceeded | Occurs with any dose |
| Examples | Cancers, growth retardation, cataract, shortened life span | Mutations; doubling dose about 2 Sv |

### Radiosensitivity versus Radioresponsiveness versus Radiocurability *(p66)*
| Term | Meaning |
| :--- | :--- |
| Radiosensitivity | Ability of radiation to biologically change (kill) cells |
| Radioresponsiveness | Time / rate at which changes appear clinically |
| Radiocurability | Reduction of malignant cells below a critical level for the rest of life; follows radiosensitivity, not responsiveness |"""
            },
            {
                "title": "7. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Doubling dose about 2 Sv** (p65).
* **Mental retardation: 4 percent per 100 mSv at 8-15 weeks** (p65).
* **Parotid cumulative dose 500 mGy** for salivary tumour risk (p65).
* **Most sensitive: vegetative intermitotic (basal oral mucosa); most resistant: fixed postmitotic (neurons, muscle)** (p66).
* **Salivary acinar cells are reverting postmitotic** (p66).
* **Hypoxia raises radioresistance 2 or 3 times** (p67).
* **Bone marrow 13 mR, thyroid 40 mR per FMX; 200 R for marrow damage, 10 R for thyroid cancer, 500 R for cataract** (p67)."""
            },
            {
                "title": "8. Must-Draw Diagram: Casarett Radiosensitivity Ladder",
                "content": """Draw a **ladder from most sensitive to most resistant**: vegetative intermitotic -> differentiating intermitotic -> multipotential connective tissue -> reverting postmitotic -> fixed postmitotic, with one oral example on each rung (basal cells; inner enamel epithelium; fibroblasts; salivary acini; neurons and muscle). View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Casarett's Classification (DMR p66)",
                "headers": ["Category", "Sensitivity", "Example"],
                "rows": [
                    ["Vegetative intermitotic", "Most sensitive", "Basal cells of oral mucosa"],
                    ["Differentiating intermitotic", "Less sensitive", "Inner enamel epithelium"],
                    ["Multipotential connective tissue", "Intermediate", "Fibroblasts, endothelium"],
                    ["Reverting postmitotic", "Radioresistant", "Salivary acinar and ductal cells"],
                    ["Fixed postmitotic", "Most resistant", "Neurons, striated muscle"]
                ]
            }
        ],
        "must_draw": "Casarett radiosensitivity ladder with oral examples, plus a critical organ table (marrow, thyroid, gonads, eye) with dental doses.",
        "viva_questions": [
            "Define somatic damage. (Answer: Damage in the living cell or organism not carried forward once it dies [p65].)",
            "List radiation induced cancers. (Answer: Thyroid, oesophageal, brain and nervous system, salivary gland, skin, sinus, marrow cancers and leukaemia [p65].)",
            "What parotid dose is linked to salivary tumour risk? (Answer: A cumulative dose of 500 mGy or more [p65].)",
            "What is the risk of mental retardation from in utero exposure? (Answer: About 4 percent per 100 mSv at 8 to 15 weeks of gestation [p65].)",
            "Define doubling dose. (Answer: The radiation a population needs to produce in the next generation as many additional mutations as arise spontaneously [p65].)",
            "What is the human doubling dose for lethal mutations? (Answer: Approximately 2 Sv [p65].)",
            "On what do long-term deterministic effects depend? (Answer: Damage to the fine vasculature [p66].)",
            "Define radiocurability. (Answer: Ability of radiation to reduce malignant cells below a critical level so no further clinical manifestation occurs during the host's life [p66].)",
            "Differentiate radiosensitivity and radioresponsiveness. (Answer: Sensitivity is the ability to change or kill cells; responsiveness is the time or rate at which changes appear [p66].)",
            "Name Casarett's five categories. (Answer: Vegetative intermitotic, differentiating intermitotic, multipotential connective tissue, reverting postmitotic, fixed postmitotic [p66].)",
            "Which oral cells are most radiosensitive? (Answer: Basal cells of the oral mucous membrane [p66].)",
            "Where do salivary acinar cells fall? (Answer: Reverting postmitotic - radioresistant [p66].)",
            "How does hypoxia affect radioresistance? (Answer: Increases it by a factor of 2 or 3 [p67].)",
            "How do chemical protectors work? (Answer: Amino compounds and disulphides act as free radical scavengers [p67].)",
            "What is the bone marrow dose from a full mouth series? (Answer: 13 mR [p67].)",
            "Why is leukaemia the main somatic risk in the young? (Answer: At birth all bones contain red marrow [p67].)",
            "When is the thyroid in the primary beam? (Answer: Cephalometry and curved surface tomography [p67].)"
        ]
    },
    {
        "id": "rad_r05_tissue_effects_ars_embryo",
        "title": "Effects of Radiation on Tissues and Organs: Oral Complications, Acute Radiation Syndrome and Effects on the Embryo",
        "badge": "15-Mark Essay Model",
        "category": "Radiology: Physics and Biology",
        "reading_time": "13 min read",
        "key_points": [
            "Skin: early signs (chapping, intolerance to scrub, blunted finger ridges, brittle nails) and late signs (epilation, atrophy, pigmentation, telangiectasis, keratosis, ulcers, malignancy); early erythema from about 450 rads (DMR Reference, p68).",
            "Oral mucosa: mucositis, white-yellow pseudomembrane, sloughing, secondary infection; heals in about two months but stays atrophic and denture intolerant (p68).",
            "Taste loss in the second or third week: posterior two-thirds - bitter and acid; anterior third - sweet and salty (p68).",
            "Salivary glands: fibrosis, adiposis, reduced flow, altered composition, lower pH, xerostomia; xerostomia persisting beyond a year is less likely to recover (p68-69).",
            "Radiation caries has three clinical types: cervical (amputation of crown), generalized superficial, and dark pigmentation of the crown (p69).",
            "Osteoradionecrosis: hypovascular, hypocellular, hypomineralized bone; mandible more than maxilla; no periosteal reaction; follows extraction or denture sore (p69).",
            "Acute radiation syndrome (Table 5.1): 0.25 Sv nil; 1-2 Sv mild haematopoietic; 2-6 Sv severe; 6-10 Sv gastrointestinal; above 10 Sv cardiovascular and CNS (p69).",
            "Organogenesis (18 to 45 days) is the most sensitive period; fetal dose from FMX with apron less than 0.25 mGy (p70-71)."
        ],
        "clinical_pearl": "The oral sequence after head and neck radiotherapy is a chain: salivary parenchyma fails -> saliva scanty, viscous, acidic -> rampant radiation caries -> extraction in hypovascular bone -> osteoradionecrosis. Breaking the chain early (protecting the teeth and saliva) prevents the last, worst link.",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Describe the effects of radiation on oral tissues in a patient receiving radiotherapy for oral cancer.
* **Short Notes (5 Marks each):** (a) Radiation caries; (b) Osteoradionecrosis; (c) Acute radiation syndrome; (d) Effects of radiation on the embryo and fetus; (e) Effect of radiation on salivary glands.
* **Brief Answers (2 Marks each):** (1) Three types of radiation caries; (2) Why is ORN commoner in the mandible? (3) Dose for early skin erythema; (4) Most sensitive period of gestation; (5) Taste loss pattern.

### Terms as Used in the Source *(DMR Reference)*
> **Radiation caries:** "This is a rampant form of caries. These lesions occur secondary to changes in the salivary glands and saliva." *(p69)*

> **Osteoradionecrosis:** "The complication following irradiation is called osteoradionecrosis in this; the bone becomes hypovascular, hypocellular and hypomineralized, with decreased blood supply." *(p69)*

> **Radiation Otitis Media:** "Edema of the mucosa and collection of sterile fluid in the middle ear, which leads to obstruction of the eustachian tube." *(p68)*

> **Acute Radiation Syndrome:** When the whole body is exposed to low or moderate doses "there are characteristic changes seen, called Acute Radiation Syndrome (Table 5.1); which may be followed by death within one month." *(p69)*"""
            },
            {
                "title": "2. Clinical Presentation: Skin, Blood, Eyes, Ears and Gonads",
                "content": """*(DMR Reference, p68)*
### 1. Skin
| Early or acute signs | Late or chronic signs |
| :--- | :--- |
| Increased susceptibility to chapping | Loosening of hair and epilation |
| Intolerance to surgical scrub | Dryness and atrophy (sweat glands destroyed) |
| Blunting and levelling of finger ridges | Progressive pigmentation, telangiectasis, keratosis |
| Brittleness and ridging of finger nails | Indolent ulcerations; possible malignant change |

Due to trauma to **blood vessels, connective tissue and epithelium**. **Early erythema** from a single dose of about **450 rads**; lower doses give no erythema.

### 2. Haematopoietic Injury
**Leukopenia** (may progress to leukaemia), anaemia, lymphopenia, loss of specific immune response.

### 3. Eyes
Epilation of eyelashes; inflammation, fibrosis and reduced flexibility of the eyelid; lacrimal gland damage and dryness; corneal ulceration; **cataract starting from the periphery towards the centre**.

### 4. Ears
Desquamation of middle ear columnar epithelium; mucosal oedema and sterile fluid obstructing the eustachian tube - **Radiation Otitis Media**; deafness from rupture of the eardrums.

### 5. Testicles
Suppressed germinal activity; altered fertility; functional changes in offspring.

### 6. Ovary
Different cells respond differently; **increased haemangioma** in children irradiated in utero."""
            },
            {
                "title": "3. Clinical Presentation: Oral Mucosa, Taste and Salivary Glands",
                "content": """### 7. Oral Mucous Membrane *(DMR Reference, p68)*
1. Reddening and inflammation (**mucositis**).
2. Breakdown with a **white to yellow pseudomembrane**.
3. **Sloughing** of the mucosa.
4. **Secondary infection** very common.
5. Healing may be complete **about two months** after therapy, but the mucosa becomes **atrophic, thin and relatively avascular** (fine vessels obliterated, connective tissue fibrosed).
6. Prone to ulceration; **unable to tolerate dentures**.

### 8. Taste Buds *(p68)*
* Loss of taste in the **second or third week** of radiotherapy.
* **Posterior two-thirds** of tongue: **bitter and acid** flavours affected.
* **Anterior third**: **sweet and salty** flavours affected.
* Also attributed to salivary changes.

### 9. Salivary Glands *(p68-69)*
* Parenchyma is sensitive: **progressive fibrosis, adiposis, loss of fine vasculature, parenchymal degeneration**.
* **Marked decrease** in flow; composition changed with **increased sodium, chloride, calcium, magnesium and proteins**.
* Saliva loses its lubricating properties; mouth **dry and tender (xerostomia)**.
* **pH decreased** - may initiate decalcification of enamel.
* **Compensatory hypertrophy** may occur; xerostomia may subside **6 to 12 months** after therapy; xerostomia persisting **beyond a year** is less likely to return to normal."""
            },
            {
                "title": "4. Clinical Presentation: Teeth, Radiation Caries and Bone (Osteoradionecrosis)",
                "content": """### 10. Teeth *(DMR Reference, p69)*
* **Adult teeth are resistant**; developing teeth may be retarded.
* **Before calcification:** tooth buds destroyed.
* **After initiation of calcification:** inhibition of cellular differentiation - malformation or arrest of growth.
* **Pulp:** decreased vascularity and cellularity; more prone to **pulpitis**.

### Radiation Caries *(p69)*
**Rampant caries** secondary to salivary changes:
1. Decreased salivary flow.
2. Decreased pH.
3. Increased viscosity.
4. Decreased lubricating properties.
-> decalcification of enamel and accumulation of food debris.

**Three clinical types:**
| Type | Description |
| :--- | :--- |
| **i. Cervical** | Primarily cementum and dentin in cervical areas; progresses around the circumference, ultimately **amputating the crown** |
| **ii. Generalized superficial** | Attacks buccal, occlusal, incisal and palatal surfaces |
| **iii. Pigmented** | **Dark pigmentation of the crown** |

### 11. Bone and Osteoradionecrosis *(p69)*
* Primary damage to mature bone via the **fine vasculature**, already sparse in dense bone such as the mandible.
* Marrow replaced by **fatty marrow and fibrous connective tissue**; endosteum atrophic, lacking osteoblasts and osteoclastic activity.
* **Osteoradionecrosis:**
  * Bone **hypovascular, hypocellular, hypomineralized**, decreased blood supply.
  * **Mandible more than maxilla** - attributed to the mandible's **single blood supply**.
  * Radiographically **no periosteal reaction**, unlike osteomyelitis.
  * Usually follows **infection or necrosis after tooth extraction or a chronic denture sore**."""
            },
            {
                "title": "5. Whole Body Irradiation: Acute Radiation Syndrome",
                "content": """### Table 5.1: Main Acute Effects of Large Whole Body Doses *(DMR Reference, p69)*
| Dose | Whole body effect |
| :--- | :--- |
| **0.25 Sv** | Nil |
| **0.25-1.0 Sv** | Prodromal symptoms; slight blood changes, e.g. fall in WBC count |
| **1-2 Sv** | Mild haematopoietic symptoms; vomiting in three hours, fatigue, loss of appetite, blood changes; recovery in a few weeks |
| **2-6 Sv** | Severe haematopoietic symptoms; vomiting in two hours, severe blood changes, hair loss within two weeks; recovery in one month to one year for 70 percent |
| **6-10 Sv** | Gastrointestinal symptoms; vomiting in one hour, intestinal damage, severe blood changes; death in two weeks for 80-100 percent |
| **Above 10 Sv** | Cardiovascular and CNS symptoms; brain damage, coma, death |

### Phases and Syndromes in the Text *(p69-70)*
* **Prodromal syndrome (1-2 Gy):** nausea, vomiting, diarrhoea, anorexia shortly after exposure.
* **Latent period:** apparent well-being, dose related; symptoms follow in the **lethal range (about 2 to 5 Gy)** or **supralethal range (more than 5 Gy)**.
* **Bone marrow (haemopoietic) syndrome (2 to 7 Gy):** fall in granulocytes, platelets and erythrocytes - lymphopenia, granulocytopenia, haemorrhage (thrombocytopenia), anaemia (Fig. 5.7: survival of circulating cells set by their life span).
* **Gastrointestinal syndrome (7 to 15 Gy):** anorexia, nausea, vomiting, severe diarrhoea, malaise; denuded intestinal mucosa -> loss of plasma and electrolytes, haemorrhage, ulceration, dehydration, weight loss, **septicaemia**.
* **Cardiovascular and CNS syndrome (more than 50 Gy):** death within **one or two days**; intermittent stupor, incoordination, disorientation, convulsions.

*Dose bands differ between Table 5.1 (Sv) and the text (Gy). For x-rays 1 Gy equals 1 Sv, so the bands can be read together.*

### 13. Shortening of the Life Span *(p70)*
After brief whole body exposure or small doses over a long period - **accelerated ageing**."""
            },
            {
                "title": "6. Radiation Effects on the Embryo and Fetus; Comparative Risks",
                "content": """### 14. Embryo and Fetus *(DMR Reference, p70-71)*
* More radiosensitive than adults - cells relatively **undifferentiated and rapidly mitotic**.
* Fetus of a patient having dental radiography receives **less than 0.25 mGy** from a full mouth examination with a **leaded apron**.
* **Most sensitive period for developmental abnormalities: organogenesis, 18 to 45 days** of gestation - **deterministic** effects.
* **Fetal period (more than 50 days)**: no gross malformations, but general growth retardation may persist; **increased risk of childhood cancer** (leukaemia and solid tumours).

*Embryo dose from a full set of dental films with lead apron is given as **less than 3 mSv** on p65 and **less than 0.25 mGy** on p71. **Answer: far below 0.25 mGy**, too small to harm the embryo.*

### Table 5.2: Comparative Risks During Pregnancy *(p70)*
| Risk factor | Result | Rate of risk |
| :--- | :--- | :--- |
| Irradiation during gestation, 10 mGy | Death from childhood leukaemia | 1 in 3,333 |
| | Death from other childhood cancer | 1 in 3,571 |
| Maternal smoking, 1 pack or more per day | Infant death | 1 in 3 |
| Maternal alcohol, 2 to 4 drinks per day | Signs of fetal alcohol syndrome | 1 in 10 |
| | Major malformation at delivery | 3 in 100 |

### Table 5.3: Susceptibility to Radiation-Induced Cancer *(p70)*
| High | Moderate | Low |
| :--- | :--- | :--- |
| Colon, stomach, lung, bone marrow (leukaemia) | Breast (women), oesophagus | Bladder, liver, thyroid, skin, bone surface, brain, salivary glands |

*(Column placement checked against the page image of p70.)*

### Table 5.4: Estimated Risk per Million of a Fatal Cancer *(p70)*
| Examination | Risk per million |
| :--- | :--- |
| **Dental intraoral** | **0.2** |
| Chest (male / female) | 0.27 / 0.47 |
| **Dental panoramic tomograph** | **1.0** |
| **Skull** | **1.7** |
| Lumbar spine | 2.5 |
| Pelvis | 3.9 |
| Abdomen | 9.5 |
| Barium meal / barium enema | 26.0 / 37.0 |
| CT lung (male / female) | 198.0 / 395.0 |
(Dental intraoral, panoramic and skull are used routinely in dentistry.)"""
            },
            {
                "title": "7. Comparison: Osteoradionecrosis versus Osteomyelitis; Early versus Late Skin Signs",
                "content": """| Feature | Osteoradionecrosis | Osteomyelitis |
| :--- | :--- | :--- |
| Bone state | Hypovascular, hypocellular, hypomineralized *(p69)* | - |
| Periosteal reaction | **Absent** *(p69)* | **Present** *(p69)* |
| Site | Mandible more than maxilla (single blood supply) | - |
| Trigger | Extraction or chronic denture sore in irradiated bone | - |

*(Only the features stated in this chapter are compared.)*"""
            },
            {
                "title": "8. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Early skin erythema about 450 rads** (p68).
* **Cataract from periphery to centre** (p68).
* **Taste: posterior two-thirds bitter and acid; anterior third sweet and salty; loss in week 2-3** (p68).
* **Mucositis heals in about two months** but mucosa stays atrophic (p68).
* **Xerostomia beyond a year rarely recovers** (p69).
* **Radiation caries: cervical, generalized superficial, dark pigmentation** (p69).
* **ORN: mandible, no periosteal reaction** (p69).
* **Organogenesis 18-45 days most sensitive** (p71).
* **Dental intraoral 0.2, panoramic 1.0 per million fatal cancer risk** (p70)."""
            },
            {
                "title": "9. Must-Draw Diagram: Oral Sequelae Chain and ARS Dose Ladder",
                "content": """Draw a **flowchart**: radiotherapy -> salivary fibrosis -> scanty, viscous, acidic saliva -> radiation caries (three types) -> extraction / denture sore -> **osteoradionecrosis** (hypovascular, hypocellular, hypomineralized; no periosteal reaction). Beside it draw the **ARS dose ladder** from Table 5.1. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Table 5.1: Acute Radiation Syndrome (DMR p69)",
                "headers": ["Dose", "Effect", "Outcome"],
                "rows": [
                    ["0.25 Sv", "Nil", "-"],
                    ["0.25-1 Sv", "Prodromal, slight blood changes", "-"],
                    ["1-2 Sv", "Mild haematopoietic; vomiting in 3 h", "Recovery in weeks"],
                    ["2-6 Sv", "Severe haematopoietic; vomiting in 2 h; hair loss", "70 percent recover in 1 month to 1 year"],
                    ["6-10 Sv", "Gastrointestinal; vomiting in 1 h", "Death in 2 weeks for 80-100 percent"],
                    ["Above 10 Sv", "Cardiovascular and CNS", "Brain damage, coma, death"]
                ]
            }
        ],
        "must_draw": "Flowchart from radiotherapy through salivary damage and radiation caries to osteoradionecrosis, with the acute radiation syndrome dose ladder.",
        "viva_questions": [
            "List the early skin signs of radiation. (Answer: Chapping, intolerance to surgical scrub, blunted finger ridges, brittle ridged nails [p68].)",
            "What dose produces early erythema? (Answer: A single dose of about 450 rads [p68].)",
            "How does radiation cataract progress? (Answer: From the periphery towards the centre [p68].)",
            "What is radiation otitis media? (Answer: Mucosal oedema and sterile middle ear fluid obstructing the eustachian tube [p68].)",
            "Describe radiation mucositis. (Answer: Reddening, white-yellow pseudomembrane, sloughing and secondary infection; heals in about two months but atrophic [p68].)",
            "When is taste lost during radiotherapy? (Answer: In the second or third week [p68].)",
            "Which flavours are lost when the posterior two-thirds of the tongue is irradiated? (Answer: Bitter and acid [p68].)",
            "What happens to salivary composition? (Answer: Increased sodium, chloride, calcium, magnesium and proteins; lower pH [p68].)",
            "When is xerostomia unlikely to recover? (Answer: When it persists beyond a year [p69].)",
            "Name the three types of radiation caries. (Answer: Cervical with crown amputation, generalized superficial, and dark pigmentation of the crown [p69].)",
            "What are the salivary causes of radiation caries? (Answer: Decreased flow, decreased pH, increased viscosity, decreased lubrication [p69].)",
            "Describe osteoradionecrosis. (Answer: Hypovascular, hypocellular, hypomineralized bone with decreased blood supply [p69].)",
            "Why is ORN commoner in the mandible? (Answer: The mandible has a single blood supply [p69].)",
            "How does ORN differ from osteomyelitis radiographically? (Answer: No periosteal reaction [p69].)",
            "What dose causes the gastrointestinal syndrome in Table 5.1? (Answer: 6-10 Sv; death in two weeks for 80-100 percent [p69].)",
            "What is the most sensitive period for developmental abnormalities? (Answer: Organogenesis, 18 to 45 days of gestation [p71].)",
            "What is the fatal cancer risk per million for a dental panoramic radiograph? (Answer: 1.0 [p70].)"
        ]
    },
    {
        "id": "rad_r05_radiotherapy",
        "title": "Radiotherapy: Classification of Tumours, Modalities, Preparation, Fractionation, Advantages and Recent Developments",
        "badge": "15-Mark Essay Model",
        "category": "Radiology: Physics and Biology",
        "reading_time": "11 min read",
        "key_points": [
            "Radiotherapy is the treatment of diseases using ionizing radiation in the megavoltage range; it is based on the greater sensitivity of rapidly proliferating cells (DMR Reference, p71).",
            "Tumours are grouped as: radiotherapy the treatment of choice; radiotherapy and surgery both of value; radiotherapy indicated but of limited value; radiotherapy usually contraindicated (p71-72).",
            "Modalities: external (teletherapy), local (brachytherapy - surface, intracavitary, interstitial, direct roentgen therapy) and internal or systemic (32P, 131I) (p72-73).",
            "The lethal dose for normal and tumour tissue is the same, but normal tissue repairs sublethal damage better between doses (p74).",
            "Shielding is mandatory above tolerance: brainstem and spinal cord above 45 Gy, mandible and TMJ above 70 Gy, temporal lobe above 60 Gy (p74).",
            "Conventional fractionation: 180-200 cGy daily, 5 fractions per week, total 40-70 Gy; hyperfractionation 115-120 cGy two or more times a day (p74).",
            "The four R's: repair of sublethal damage, reoxygenation, repopulation, redistribution (p74).",
            "Radiotherapy is the treatment of choice in T1 and T2 tumours (p75)."
        ],
        "clinical_pearl": "Fractionation exploits the one difference between normal and tumour cells that radiation can use: both die at the same dose, but normal cells repair sublethal damage better between fractions - so many small doses leave the mucosa standing and the tumour falling.",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Classify malignant tumours according to their response to radiotherapy. Describe the modalities of radiotherapy and the types of fractionation.
* **Short Notes (5 Marks each):** (a) Brachytherapy; (b) Fractionation and the four R's; (c) Advantages and disadvantages of radiotherapy; (d) Preparation for external irradiation.
* **Brief Answers (2 Marks each):** (1) Define radiotherapy; (2) Curative versus palliative therapy; (3) Tolerance dose of the mandible; (4) Dose per fraction in conventional fractionation; (5) Uses of 131I and 32P.

### Verbatim Definitions *(DMR Reference)*
> **Radiotherapy:** "Radiotherapy (radiation therapy) is the treatment of diseases using ionizing radiation." *(p71)*

> **Curative therapy:** "Here the intention is to eradicate the disease permanently in the treated area." *(p72)*

> **Palliative therapy:** "Here the aim is to achieve temporary improvement in the patients' condition in circumstances where experience has shown that cure is rarely possible." *(p72)*

> **Conventional fractionation:** "It is the application of daily doses of 180-200 cGy and 5 fractions per week to a total dose of 40-70 Gy depending on the tumor type." *(p74)*"""
            },
            {
                "title": "2. Classification of Malignant Tumours in Relation to Radiotherapy",
                "content": """*(DMR Reference, p71-72)*
### 1. Radiotherapy the Treatment of Choice
**a. Tumours of limited sensitivity in accessible sites:** (i) carcinoma of the mouth including tongue and lip; (ii) skin of face and hands; (iii) maxillary antrum; (iv) ethmoidal sinus; (v) middle ear; (vi) intrinsic carcinoma of larynx. Cure rates reasonably good if limited; good radiotherapy offers higher expectation of cure and less mutilation than good surgery; valuable palliation later.
**b. Sensitive tumours:** (i) sensitive sarcomas - lymphosarcoma, reticulosarcoma; (ii) medulloblastoma of the cerebellum. Seldom a useful surgical alternative; children with medulloblastoma referred after surgical exploration; cure possible in a substantial percentage when limited to one region.
**c. Reticuloses and leukaemias:** (i) Hodgkin's disease (lymphoadenoma); (ii) lymphofollicular reticulosis; (iii) other reticuloses; (iv) chronic myeloid leukaemia; (v) chronic lymphoid leukaemia. Systemic from the beginning; radiation of major palliative and life prolonging value; may be linked with chemotherapy.

### 2. Radiation Therapy and Surgical Extirpation Both of Value
**a. Predominantly surgical:** (i) secondary carcinoma in lymph nodes; (ii) mixed tumour of the parotid; (iii) tumours of the brain - pre- or postoperative radiation; palliative for inoperable but not hopeless cases.
**b. Surgery and radiotherapy alternatives:** carcinoma of body of uterus, vulva, penis, skin of trunk and limbs - decided case by case.

### 3. Radiotherapy Indicated but of Limited Value
(i) Extrinsic carcinoma of larynx; (ii) carcinoma of pharynx; (iii) thyroid tumours; (iv) **malignant salivary gland tumours**. Neither surgery nor radiotherapy offers more than limited cure; radical radiotherapy in early cases with good general condition; palliation for distressing symptoms but contraindicated without symptoms.

### 4. Radiotherapy Usually Contraindicated
**a. Operable resistant growths:** (i) **osteogenic sarcoma**; (ii) **fibrosarcoma**; (iii) other resistant sarcomas (myosarcoma, liposarcoma); (iv) **melanoma** - radical surgical excision is the treatment of choice.
**b. Radiotherapy not of value:** carcinoma of stomach, intestine, colon or rectum, hypernephroma, carcinoma of prostate, secondary carcinoma in liver or lung."""
            },
            {
                "title": "3. Modalities of Clinical Radiation Therapy (Tables 5.5 and 5.6)",
                "content": """*(DMR Reference, p72-74)*
### 1. External (Transcutaneous) Irradiation
From sources at a distance: X-ray, teletherapy with **radium-226, cobalt-60 or cesium-137**.

### 2. Local Irradiation (Brachytherapy) - source in direct contact with the tumour
1. **Surface** - applicators (molds) loaded with radioactive material, e.g. carcinoma of hard palate and skin tumours.
2. **Intracavitary** - removable applicators (radium-226, cobalt-60, cesium-137) in uterus, vagina, nasopharynx or **maxillary sinus**.
3. **Interstitial** - removable needles (radium-226, cobalt-60, cesium-137); non-removable **seeds of gold-198 or radon**; **iridium** sources in nylon suture; **tantalum-182** wire; implanted into the tumour, e.g. **carcinoma of tongue and buccal mucosa**.
4. **Direct roentgen therapy** to epithelial lesions by cones (transvaginal, intraoral).

### 3. Internal or Systemic Irradiation
Radioactive sources given intravenously or parenterally: **131I for thyroid cancer**, **32P for polycythaemia vera**.

### Table 5.5: Modalities (read from the page image) *(p73)*
| External | Surface | Local intracavitary | Interstitial | Internal / systemic |
| :--- | :--- | :--- | :--- | :--- |
| See Table 5.6 | Radium-226 and strontium-90 in plaque (skin); needles and tubes in molds (skin, lip, floor of mouth) | Radium-226, cobalt-60, cesium-137 in needles and tubes in applicators for cervix, vagina, uterine cavity, bladder, paranasal sinuses; X-ray through a cone in vagina or oral cavity; colloidal 198Au or 32P instilled in serous cavities | Radium-226, cobalt-60, cesium-137 needles; tantalum-182 wire; iridium-191 seeds in a ribbon (temporary); radon and gold seeds (permanent) | 32P, 131I |

### Table 5.6: Modalities for External Irradiation *(p74)*
| Term | Voltage | HVL | Source |
| :--- | :--- | :--- | :--- |
| **Low voltage (superficial)** | 85-140 kV | 1-3 mm Al | X-ray |
| **Medium voltage (orthovoltage)** | 180-400 kV | 0.5-3 mm Cu | X-ray |
| **Super voltage** | 500 kV - 8 mV (as printed) | 4-15 mm Cu | X-ray; radium-226; cobalt-60; cesium-137 |
| **Mega voltage** | Above super voltage | Specific energy | Betatron, synchrotron, linear accelerator |

Fig. 5.9 (intraoral positioning device): nasal cavity, upper alveolus, wax impression, acrylic tube, acrylic tongue depressor, tongue, lower alveolus. Fig. 5.10: floor of mouth isodose distribution with anterior and posterior oblique fields."""
            },
            {
                "title": "4. Radiobiology of Treatment and Preparation for External Irradiation",
                "content": """### Radiobiology *(DMR Reference, p73-74)*
* Radiation affects both normal and tumour tissue by **direct** (DNA hit by secondary electrons) and **indirect** (free radicals - most chemical DNA damage) effects; chromosomal damage modified by **oxygen concentration, temperature** and other components.
* Aim: **destroy the tumour, preserve adjacent normal tissue**.
* **The lethal dose for normal and abnormal tissue is the same, but normal tissue has a greater ability to repair sublethal damage between doses.**

### Preparation Procedure for External Irradiation *(p74)*
1. **Mould and mould room** - immobilize the part and mark the field (head and neck).
2. **Simulation** - an X-ray machine with all mechanical functions of the therapy machine.
3. **Planning** - simulator and CT data in the planning computer; prescribed tumour dose with minimum normal tissue dose; site marked on the mould or **tattooed**.
4. **Anaemic patients** may be transfused to increase blood oxygen.
5. **Protection** - lead blocks and shields; **port films** and 3-D software verify targeting. **Shielding mandatory after tolerance dose:**

| Organ | Tolerance (shield above) |
| :--- | :--- |
| Brainstem and spinal cord | **45 Gy** |
| Mandible and TM joint | **70 Gy** |
| Temporal lobe | **60 Gy** |

6. Given as a **series of short daily treatments** with a teletherapy machine (telecobalt or linear accelerator)."""
            },
            {
                "title": "5. Fractionation of Radiotherapy",
                "content": """Fractionation minimizes normal tissue reaction. Its effects depend on **repair** of sublethal damage, **reoxygenation** of the tumour, **repopulation** of tumour and normal tissue, and **redistribution** of cells into a more sensitive phase - **the four "R's" of radiobiology** *(DMR Reference, p74)*.

| Type | Scheme *(p74-75)* | Purpose |
| :--- | :--- | :--- |
| **1. Conventional** | **180-200 cGy daily, 5 fractions per week, total 40-70 Gy** | Standard |
| **2. Hyperfractionation** | Two or more fractions per day of reduced dose (**115-120 cGy**), overall time similar to conventional | Increase total dose without increasing late reactions |
| **3. Accelerated** | Shorter overall duration | Reduce tumour repopulation in rapidly proliferating tumours |
| **4. Accelerated hyperfractionation** | Two or more fractions per day of normal dose per fraction | Shorter overall time without more late complications |
| **5. Concomitant boost** | Once daily for the first **three and a half weeks**, then twice daily for the remaining **two and a half weeks** | Variant of accelerated; counters faster late repopulation |
| **6. Hypofractionation** | **Less than four fractions per week**, higher dose per fraction | Selected cases, e.g. **melanoma** |
| **7. Split course** | Small courses with a rest period between | - |"""
            },
            {
                "title": "6. Advantages, Disadvantages and Recent Developments",
                "content": """### Advantages *(DMR Reference, p75)*
1. No tissue or functional loss.
2. Better cosmetic outcome than surgery.
3. Controls subclinical disease in regional nodes without added morbidity.
4. Treats multiple primaries simultaneously.
5. Better surgical salvage of radiotherapy failures than radiotherapy of surgical failures.
6. Rare treatment related mortality.
7. Lesion treated in situ without tissue removal - **treatment of choice in T1 and T2 tumours**.
8. External beams can protect adjacent tissue, with smaller boost fields or combined external and interstitial techniques.
9. Primary tumours of the **posterior third of tongue, oropharynx and tonsillar pillars** are easily treated; surgery only for nodes.

### Disadvantages *(p75)*
1. Acute side effects - painful mucositis, loss of taste, dry mouth.
2. Late complications of soft tissue and bone.
3. Secondary tumours.
4. Protracted treatment course.
5. Requires good infrastructure.

### Recent Developments *(p75)*
1. **Modification of tumour hypoxia** - hyperbaric oxygen; bioreductive **nitroimidazoles** (misonidazole, etanidazole) that mimic oxygen; **nicotinamide** (vasodilatation, reduces transient hypoxia).
2. Modified fractionation.
3. Combined chemotherapy and radiotherapy.
4. Modified fractionation with simultaneous chemotherapy.
5. **Conformal radiotherapy and intensity modulated radiotherapy (IMRT).**"""
            },
            {
                "title": "7. Comparison: Curative versus Palliative; External versus Brachytherapy",
                "content": """| Feature | Curative | Palliative |
| :--- | :--- | :--- |
| Aim | Eradicate disease permanently in the treated area *(p72)* | Temporary improvement where cure is rarely possible *(p72)* |

| Feature | External (teletherapy) | Brachytherapy (local) |
| :--- | :--- | :--- |
| Source position | At a distance from the body *(p72)* | In direct contact with the tumour |
| Sources | X-ray, radium-226, cobalt-60, cesium-137; linear accelerator | Molds, intracavitary applicators, needles, seeds, iridium wire, tantalum-182 |
| Oral examples | Daily fractions with telecobalt or linear accelerator | Hard palate (mold); tongue and buccal mucosa (interstitial); maxillary sinus (intracavitary) |"""
            },
            {
                "title": "8. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Megavoltage range** for therapy (p71).
* **Osteogenic sarcoma, fibrosarcoma, melanoma - radiotherapy contraindicated** (p71-72).
* **131I thyroid cancer; 32P polycythaemia vera** (p72).
* **Tolerance: cord 45 Gy, temporal lobe 60 Gy, mandible and TMJ 70 Gy** (p74).
* **Conventional: 180-200 cGy x 5 per week to 40-70 Gy** (p74).
* **Four R's: repair, reoxygenation, repopulation, redistribution** (p74).
* **T1 and T2 tumours: radiotherapy of choice** (p75).

**Must draw:** a fractionation time-line comparing conventional (one bar per weekday), hyperfractionation (two thin bars per day) and concomitant boost (single bars for 3.5 weeks then double bars for 2.5 weeks), with the four R's written beneath. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Types of Fractionation (DMR p74-75)",
                "headers": ["Type", "Scheme", "Aim"],
                "rows": [
                    ["Conventional", "180-200 cGy/day, 5 per week, 40-70 Gy", "Standard"],
                    ["Hyperfractionation", "2 or more per day at 115-120 cGy", "Higher total dose, same late effects"],
                    ["Accelerated", "Shorter overall time", "Limit tumour repopulation"],
                    ["Concomitant boost", "Daily 3.5 weeks, then twice daily 2.5 weeks", "Counter late repopulation"],
                    ["Hypofractionation", "Fewer than 4 per week, higher dose", "e.g. melanoma"],
                    ["Split course", "Courses with rest between", "-"]
                ]
            }
        ],
        "must_draw": "Fractionation timeline (conventional, hyperfractionation, concomitant boost) with the four R's, and a modalities tree (external, brachytherapy - surface, intracavitary, interstitial - and systemic).",
        "viva_questions": [
            "Define radiotherapy. (Answer: The treatment of diseases using ionizing radiation [p71].)",
            "On what principle is radiotherapy based? (Answer: Rapidly proliferating cells are more sensitive to ionizing radiation than normal cells [p71].)",
            "Name tumours for which radiotherapy is the treatment of choice. (Answer: Carcinoma of mouth, tongue and lip, skin, maxillary antrum, ethmoid, middle ear, intrinsic larynx; sensitive sarcomas; medulloblastoma; reticuloses and leukaemias [p71].)",
            "Name tumours for which radiotherapy is usually contraindicated. (Answer: Osteogenic sarcoma, fibrosarcoma, other resistant sarcomas and melanoma [p71-72].)",
            "Define curative and palliative therapy. (Answer: Curative - eradicate disease permanently; palliative - temporary improvement where cure is rarely possible [p72].)",
            "What are the types of brachytherapy? (Answer: Surface, intracavitary, interstitial and direct roentgen therapy by cones [p72].)",
            "Which isotopes are used for interstitial therapy? (Answer: Radium-226, cobalt-60, cesium-137 needles; gold-198 or radon seeds; iridium in nylon; tantalum-182 wire [p72].)",
            "What are 131I and 32P used for? (Answer: 131I for thyroid cancer; 32P for polycythaemia vera [p72].)",
            "Why does fractionation spare normal tissue? (Answer: Normal tissue repairs sublethal damage better between doses than tumour cells [p74].)",
            "What are the tolerance doses requiring shielding? (Answer: Brainstem and spinal cord 45 Gy, temporal lobe 60 Gy, mandible and TMJ 70 Gy [p74].)",
            "Describe conventional fractionation. (Answer: 180-200 cGy daily, 5 fractions per week, total 40-70 Gy [p74].)",
            "What is hyperfractionation? (Answer: Two or more fractions per day of reduced dose (115-120 cGy) over a similar overall time [p74].)",
            "List the four R's of radiobiology. (Answer: Repair, reoxygenation, repopulation, redistribution [p74].)",
            "Describe the concomitant boost technique. (Answer: Once daily for 3.5 weeks then twice daily for 2.5 weeks [p75].)",
            "When is hypofractionation used? (Answer: Selected cases such as melanoma [p75].)",
            "Give four advantages of radiotherapy. (Answer: No tissue loss, better cosmesis, treats subclinical nodal disease, treats multiple primaries; treatment of choice in T1 and T2 [p75].)",
            "Name drugs that modify tumour hypoxia. (Answer: Nitroimidazoles such as misonidazole and etanidazole, and nicotinamide [p75].)"
        ]
    }
]
