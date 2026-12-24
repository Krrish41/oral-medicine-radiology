# -*- coding: utf-8 -*-
"""
Oral Medicine and Radiology Pro - Part B: Radiology
DMR Reference Chapter 6: Protection from Radiation (PDF pages 76-97)

Essay topics:
1. ALARA, Sources of Exposure, Dosimetry, Radiation Quantities and Units, and Dose Limits
2. Protection of the Operator and the Patient
3. Protection of the Environment and X-ray Room Layout
4. Radiation Monitoring: Survey Instruments and Personal Dosimeters (Film Badge and TLD)
"""

CHAPTERS = [
    {
        "id": "rad_r06_alara_dosimetry_units_limits",
        "title": "ALARA, Sources of Exposure, Dosimetry, Radiation Quantities and Units, and Dose Limits",
        "badge": "15-Mark Essay Model",
        "category": "Radiology: Physics and Biology",
        "reading_time": "14 min read",
        "key_points": [
            "ALARA - as low as reasonably achievable - recognizes that however small the dose, some stochastic effect may result (DMR Reference, p76).",
            "ALARA limits: occupational 50 mSv (5 rem) a year; women of reproductive age and pregnancy 10 mSv (1 rem); public 1 mSv (0.1 rem) annual effective dose, not more than 5 mSv (0.5 rem) in any one year (p76).",
            "Sources: natural (external - cosmic, terrestrial; internal - radon, food and water) and artificial (medical, consumer products); medical X-ray diagnosis is the largest artificial component (p76-77).",
            "Exposure: SI unit air kerma (Gy) replaced the roentgen; absorbed dose: gray replaced rad (1 Gy = 100 rad = 1 J/kg); equivalent dose: sievert replaced rem (1 Sv = 100 rem); effective dose: sievert; radioactivity: becquerel replaced curie (p77-79, Table 6.2).",
            "Equivalent dose HT = sum of WR x DT; WR photons 1, 5 keV neutrons and high energy protons 5, alpha 20. Effective dose E = sum of HT x WT (p79).",
            "In diagnostic radiology 1 R = 1 rad = 1 rem, except bony structures of the head where 1 R gives 3 rad (p79-80).",
            "MPD 0.05 Sv a year; weekly 0.001 Sv; 13-week maximum 0.05 Sv; public 0.005 Sv a year; OAD (MAD) = 5(N - 18) (p80).",
            "Table 6.4 (NCRP and ICRP): occupational 50 mSv a year; lens 150 mSv; skin and extremities 500 mSv; embryo 0.5 mSv per month (NCRP) or 2 mSv after declaration (ICRP) (p80)."
        ],
        "clinical_pearl": "Table 6.1 is the best argument for rectangular collimation and fast film: a 19-film survey with round collimation and D-speed film gives 150 microsievert, a 20-film survey with rectangular collimation and E-speed film gives 33 - almost a fifth of the dose for one more film.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Explain the ALARA principle. Describe the units of radiation measurement and the maximum permissible dose for radiation workers and the public.
* **Short Notes (5 Marks each):** (a) Equivalent dose and effective dose; (b) Sources of radiation exposure; (c) Maximum permissible dose and OAD; (d) Kerma and the roentgen; (e) NCRP and ICRP dose limits.
* **Brief Answers (2 Marks each):** (1) Expand ALARA; (2) Define gray; (3) Radiation weighting factor of alpha particles; (4) Formula for OAD; (5) Define erythema dose.

### Formal Verbatim Definitions *(DMR Reference)*
> **ALARA:** the concept "of keeping radiation exposure "as low as reasonably achievable"- The ALARA Principle, which recognizes the possibility that no matter how small the dose is, some stochastic effect may result." *(p76)*

> **Health Physics:** "The application of radiation protection principles is called Health Physics." *(p76)*

> **Radiation protection principle:** "to do those things that will minimize exposure of patient and dental personnel and still provide benefits for the patient from use of diagnostic radiography." *(p76)*

> **Background exposure:** "Exposure to radiation from natural sources is known as background exposure." *(p76)*

> **Dosimetry:** "Dosimetry is the determination of the quantity of radiation exposure or dose." *(p77)*

> **Radiation dosimetry:** "Deals with the measurement of the absorbed dose or dose rate resulting from the interaction of ionizing radiation with matter and particularly in different tissues of the body." *(p77)*

> **Dose:** "It is amount of radiation at a given point or the amount of energy absorbed per unit mass at the site of interest." *(p77)*

> **Erythema dose:** "It is that dose which produces in one sitting a reversible reddening of the skin (3-4 Gy)." *(p77)*

> **Exposure:** "It is a measure of radiation quantity, the capacity of the radiation to ionize air." *(p77)*

> **Kerma:** "Kerma is the sum of the initial kinetic energies of all the changed particles liberated by uncharged ionizing radiation (neutrons and photons) in a sample of matter, divided by the mass of the sample." *(p77)*

> **Roentgen (R):** "is the quantity of X or gamma radiation such that the associated corpuscular emission through 0.00123 gm of air at 0 degrees C or 760 mm of mercury produces in air ions carrying 1 electrostatic unit of electric charge of either positive or negative charge." *(p77)*

> **Absorbed dose:** "It is the measure of the energy absorbed by any type of ionizing radiation per unit mass of any type of matter." *(p79)*

> **Rad:** "It is the unit of absorbed radiation (Radiation Absorbed Dose). It is the production of 100 ergs of energy in 1 gm of tissue by any form of ionizing radiation." *(p79)*

> **Equivalent dose (HT):** "It is used to compare the biologic effects of different types of radiation to a tissue or organ. It is the sum of the products of the absorbed dose (DT) averaged over a tissue or organ and the radiation weighting factor (WR)." *(p79)*

> **Effective dose (E):** "It is used to estimate the risk in humans. It is the sum of the products of the equivalent dose to each organ or tissue (HT) and the tissue weighing factor (WT)." *(p79)*

> **Quality factor (QF):** "It relates all radiation to biologic systems in terms of its biological effects relative to standard exposure of X-rays." *(p79)*

> **Maximum Permissible Dose:** "This is the equivalent that a person or specified parts of the person shall be allowed to receive in a stated period of time." *(p80)*"""
            },
            {
                "title": "2. ALARA Limits and Sources of Radiation Exposure",
                "content": """### ALARA Limits *(DMR Reference, p76)*
| Group | Limit |
| :--- | :--- |
| **I. Radiation workers** - occupationally exposed person | **50 mSv (5 rem)** in any one year |
| Women of reproductive age and pregnancy | Not to exceed **10 mSv (1 rem)** |
| **II. Members of the public** - annual effective dose | Not to exceed **1 mSv (0.1 rem)** |
| Public - in any one year | Not more than **5 mSv (0.5 rem)** effective dose equivalent |

* Clinical cases of radiation damage from dental X-rays **have not been reported**, but no hazard cannot be proved - hence ALARA *(p76)*.
* Intensity is inversely proportional to the square of the distance and depends on the thickness of material passed *(p76)*.
* The average person receives an additional **0.76 to 1.01 mSv per year** from fallout, occupational, medical and miscellaneous sources *(p76)*.

### Classification of Sources (Fig. 6.1) *(p76-77)*
**A. Natural or background**
* **External:** (i) **cosmic** (non terrestrial) - primary cosmic radiation and secondary cosmic radiation from interaction with the atmosphere; includes **airline travel**; (ii) **terrestrial** - radionuclides in soil (**potassium-40**) and decay products of **uranium-238 and thorium-232**. National average in India printed as "much more than 13 mSv per year (102 mrem/year)".
* **Internal:** radionuclides inhaled or ingested - approximately **67 percent** of population exposure: (i) **radon** (uranium series decay product); (ii) other internal sources - **food and water**, the second largest natural source (**11 percent**).

**B. Artificial**
* **Medical:** (i) X-ray diagnosis; (ii) nuclear medicine.
* **Consumer products:** (i) occupational; (ii) nuclear fuel cycle fall out; (iii) miscellaneous.

Natural radiation contributes more than artificial; **medical X-ray diagnosis is the largest component of artificial radiation** (Fig. 6.1). Diagnostic radiation is a weak carcinogen, but risk rises because large numbers are exposed *(p77)*.

### Table 6.1: Effective Dose and Stochastic Risk *(p78)*
| Survey | E (microSv) | Days of natural exposure | Probability (x 10^-6) |
| :--- | :--- | :--- | :--- |
| Periapical - 15 films (round, D-speed) | 111 | 13.9 | 8.1 |
| Interproximal - 4 films (round, D-speed) | 38 | 4.8 | 2.8 |
| Complete mouth - 19 films (round, D-speed) | **150** | 18.8 | 11.0 |
| Complete mouth - 20 films (**rectangular, E-speed**) | **33** | 4.1 | 2.4 |
| Panoramic | **26** | 3.3 | 1.9 |
| CT maxilla | 104 to 1,202 | 13.0 to 150.3 | 7.6 to 87.7 |
| CT mandible | 761 to 3,324 | 95.1 to 415.5 | 55.6 to 242.7 |
| Lower GI | 4060 | 507.5 | 55.6 to 242.7 (as printed) |
| Upper GI | 2440 | 305.0 | 178.1 |
| Abdomen | 560 | 70.0 | 40.9 |
| Skull | 220 | 27.5 | 16.1 |
| Chest | 80 | 10.0 | 5.8 |"""
            },
            {
                "title": "3. Radiation Quantities and Units (Table 6.2)",
                "content": """### Table 6.2: Summary *(DMR Reference, p78)*
| Quantity | SI unit | Traditional unit | Conversion |
| :--- | :--- | :--- | :--- |
| **Exposure** | Air kerma | Roentgen (R) | 1 Gy = 100 rad; 1 rad = 0.01 Gy (1 cGy) |
| **Absorbed dose** | Gray (Gy) | Rad | 1 Gy = 100 rad; 1 rad = 0.01 Gy (1 cGy) |
| **Equivalent dose** | Sievert (Sv) | Rem | 1 Sv = 100 rem; 1 rem = 0.01 Sv (1 cSv) |
| **Effective dose** | Sievert (Sv) | - | - |
| **Radioactivity** | Becquerel (Bq) | Curie (Ci) | 1 Bq = 2.7 x 10^-11 Ci; 1 Ci = 3.7 x 10^10 Bq |

### Notes on Each *(p77-81)*
* **Kerma** (Kinetic Energy Released in Matter) - SI unit of exposure in air; measures kinetic energy transferred from photons to electrons, in **gray (1 Gy = 1 joule/kg)**; replaced the **roentgen**.
* The **roentgen** measured intensity and skin exposure in dentistry; it was unsuitable as a tissue dose unit because it is measured in **air**, and tissues are denser and vary in density.
* **Absorbed dose = Ed / m** (Ed = energy imparted to the volume element; m = mass). **Gray introduced 1975**; **1 Gy = 1 joule/kg = 100 rad**.
* **Equivalent dose HT = sum of WR x DT** - expressed as a sum to allow more than one radiation type. High-LET radiations have higher WR: **photons 1; 5 keV neutrons and high energy protons 5; alpha particles 20**. Unit **sievert**; **for diagnostic radiology 1 Sv = 1 Gy**. **Rem** = Rad Equivalent Mammal; 1 Sv = 100 rem.
* **Effective dose E = sum of HT x WT**; unit sievert.
* **Quality factor:** e.g. 0.1 rad of fast neutrons has the effect of 1.0 rad of X-rays, so **QF = 10**.
* **Dental approximation:** 1 R gives 1 rad and 1 rem - **in diagnostic radiology 1 R = 1 r = 1 rem**; exception - **bony structures of the head**, where 1 R gives **3 rad and 3 rem** because of greater absorption.
* **Relative Biological Effectiveness (RBE):** application only in laboratory studies. *(The printed paragraph then runs into the curie definition, as printed on p80.)*
* **Radioactivity:** based on decay rate; **curie = 3.7 x 10^10 disintegrations per second** (activity of 1 gram of radium); replaced by the **becquerel = one disintegration per second**."""
            },
            {
                "title": "4. Dose Limits: Tolerance Doses, MPD, OAD and NCRP/ICRP Recommendations",
                "content": """### Table 6.3: Tolerance Dose of Different Organs *(DMR Reference, p79)*
| Organ | Approximate tolerance dose |
| :--- | :--- |
| Skin | 60 Gy / 5 weeks (in 30 sittings) |
| Epiphysis (condyles) | 5 Gy / 3 weeks |
| Brain, liver, kidney, lungs | 40 Gy / 3 weeks |
| Eyes | Not more than 50 Gy / 3 weeks |
| Gonads | Not more than 4 Gy in a single dose; male gonads 0.003 Gy; female gonads 0.005 Gy |

### Maximum Permissible Dose *(p80)*
* **MPD = 0.05 Sv/year.**
* (i) Average **weekly** exposure for patient or operator **0.001 Sv**.
* (ii) Maximum **13 week** exposure **0.05 Sv** - an operator exceeding this avoids further exposure until the year's total falls below the 0.05 Sv/year rate.
* (iii) **General public** - 1/10th, **0.005 Sv/year**.

### Operator Accumulated Dose *(p80)*
* **OAD = 5(N - 18)**, N = age (printed "the age of the patient"); also called **MAD (Maximum Accumulated Dose)**.
* Higher occupational limits do not apply under 18; **dental assistants under 18** are limited to the public level, **0.005 Sv/year**.

**Answer: 1 mSv a year for the public.** *ALARA gives 1 mSv annual and 5 mSv in any one year (p76); MPD gives 0.005 Sv/year (p80).*

### Table 6.4: Annual Limits (NCRP Report 116, 1993; ICRP Publication 60, 1990) *(p80)*
| Recommendation | NCRP | ICRP |
| :--- | :--- | :--- |
| **Occupational - stochastic** | 50 mSv annual effective dose and [10 mSv] x [age in years] cumulative | 50 mSv annual effective dose and 100 mSv in 5 years cumulative |
| **Occupational - deterministic** | 150 mSv annual equivalent to lens of eye; 500 mSv annual to skin and extremities | 150 mSv to lens of eye; 500 mSv annual to skin and extremities |
| **Public - stochastic** | 5 mSv annual for infrequent exposure; 1 mSv annual for continuous exposure | 1 mSv annual and, if higher, not to exceed an annual average of 1 mSv over 5 years |
| **Public - deterministic** | 50 mSv annual to lens of eye, skin and extremities | 15 mSv annual to lens of eye; 50 mSv annual to lens of eye, skin and extremities |
| **Embryo-fetus** | 0.5 mSv per month after pregnancy is known | 2 mSv after the pregnancy has been declared |
| **Negligible individual dose** | 0.01 mSv annual effective dose | None established |

Negligible individual dose = the dose below which any effort to reduce exposure cannot be justified.

### Dental Doses Quoted in this Chapter *(p80-81)*
* Full mouth examination gonadal dose: **males about 1 mSv or less** (more from maxillary views angled caudally); **females 50 times less, about 0.02 mSv**.
* Mean skin exposure per film: **360 mR periapical; 325 mR bitewing**.
* Exposure to any area of the face is much less than total output at the cone tip; **long cone gives significantly less exposure than short cone** at the same kVp.
* **Panoramic dose is less than a full mouth IOPA series**; its bone marrow dose equals **one to two weeks of background**."""
            },
            {
                "title": "5. Comparison: Absorbed, Equivalent and Effective Dose",
                "content": """| Feature | Absorbed dose | Equivalent dose | Effective dose |
| :--- | :--- | :--- | :--- |
| Measures | Energy absorbed per unit mass *(p79)* | Biologic effect of different radiations in a tissue | Risk to the whole person |
| Formula | Ed / m | HT = sum WR x DT | E = sum HT x WT |
| SI unit | Gray (J/kg) | Sievert | Sievert |
| Old unit | Rad (100 ergs/g) | Rem | - |
| Weighting | None | Radiation weighting factor (photon 1, alpha 20) | Tissue weighting factor |"""
            },
            {
                "title": "6. High-Yield Viva Pearls & Rapid Review",
                "content": """* **ALARA:** 50 mSv workers; 10 mSv reproductive age and pregnancy; 1 mSv public (p76).
* **Internal sources 67 percent;** food and water 11 percent (p77).
* **Medical X-ray diagnosis = largest artificial source** (p77).
* **Erythema dose 3-4 Gy** (p77).
* **1 Gy = 1 J/kg = 100 rad; 1 Sv = 100 rem; 1 Ci = 3.7 x 10^10 Bq** (p78).
* **WR: photon 1, alpha 20** (p79).
* **Head bone: 1 R = 3 rad** (p80).
* **MPD 0.05 Sv; weekly 0.001 Sv; OAD = 5(N - 18)** (p80).
* **FMX: 150 microSv round D-speed versus 33 microSv rectangular E-speed; panoramic 26** (p78)."""
            },
            {
                "title": "7. Must-Draw Diagram: Radiation Units Ladder and Sources Pie",
                "content": """Draw a **ladder of quantities** - exposure (R -> air kerma) -> absorbed dose (rad -> Gy, x WR) -> equivalent dose (rem -> Sv, x WT) -> effective dose (Sv) - with conversions; beside it a **sources chart**: natural (cosmic, terrestrial, internal radon 67 percent, food and water 11 percent) and artificial (medical largest, consumer products). View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Table 6.2: Radiation Quantities and Units (DMR p78)",
                "headers": ["Quantity", "SI unit", "Traditional", "Conversion"],
                "rows": [
                    ["Exposure", "Air kerma", "Roentgen", "-"],
                    ["Absorbed dose", "Gray", "Rad", "1 Gy = 100 rad"],
                    ["Equivalent dose", "Sievert", "Rem", "1 Sv = 100 rem"],
                    ["Effective dose", "Sievert", "-", "-"],
                    ["Radioactivity", "Becquerel", "Curie", "1 Ci = 3.7 x 10^10 Bq"]
                ]
            }
        ],
        "must_draw": "Ladder of radiation quantities (exposure, absorbed, equivalent, effective dose) with SI and traditional units and weighting factors, and a natural versus artificial sources chart.",
        "viva_questions": [
            "Expand ALARA and state its basis. (Answer: As low as reasonably achievable; however small the dose, some stochastic effect may result [p76].)",
            "What is the annual limit for occupationally exposed persons? (Answer: 50 mSv (5 rem) [p76].)",
            "What is the limit for women of reproductive age and pregnancy? (Answer: 10 mSv (1 rem) [p76].)",
            "What is the public annual effective dose limit? (Answer: 1 mSv (0.1 rem); not more than 5 mSv in any one year [p76].)",
            "Define health physics. (Answer: The application of radiation protection principles [p76].)",
            "What fraction of population exposure is internal? (Answer: Approximately 67 percent [p77].)",
            "What is the largest artificial source? (Answer: Medical X-ray diagnosis [p77].)",
            "Define erythema dose. (Answer: The dose producing in one sitting a reversible reddening of the skin, 3-4 Gy [p77].)",
            "What is kerma? (Answer: Kinetic Energy Released in Matter; SI unit of exposure in air, measured in gray [p77].)",
            "Define the rad. (Answer: Production of 100 ergs of energy in 1 gm of tissue by any ionizing radiation [p79].)",
            "Give the relation of gray and rad. (Answer: 1 Gy = 1 J/kg = 100 rad [p79].)",
            "Give the radiation weighting factors. (Answer: Photons 1; 5 keV neutrons and high energy protons 5; alpha particles 20 [p79].)",
            "Define effective dose. (Answer: Sum of the products of equivalent dose to each organ and the tissue weighting factor; estimates risk in humans [p79].)",
            "When does 1 R not equal 1 rad in dentistry? (Answer: In bony structures of the head, where 1 R gives 3 rad [p80].)",
            "What is the MPD? (Answer: 0.05 Sv per year [p80].)",
            "Give the formula for OAD. (Answer: 5(N - 18), also called MAD [p80].)",
            "What is the embryo-fetus limit by NCRP and ICRP? (Answer: NCRP 0.5 mSv per month after pregnancy is known; ICRP 2 mSv after declaration [p80].)",
            "What is the effective dose of a full mouth survey with rectangular collimation and E-speed film? (Answer: 33 microsievert [p78].)"
        ]
    },
    {
        "id": "rad_r06_operator_patient_protection",
        "title": "Protection of the Operator and the Patient",
        "badge": "15-Mark Essay Model",
        "category": "Radiology: Physics and Biology",
        "reading_time": "12 min read",
        "key_points": [
            "Most protection depends on distance and barriers: the greater the distance, atomic number and thickness of the barrier, the smaller the exposure rate (DMR Reference, p81).",
            "Lead is the commonest barrier: higher atomic number, higher density, higher linear attenuation coefficient; used as leaded glass windows and lead plywood (p81).",
            "Five sources in a dental radiology department: primary beam, scatter from the patient, leakage from the tube housing, scatter from filters and cones, scatter from walls and furniture (p81).",
            "Position-distance rule: stand at least six feet from the source or at 90 to 135 degrees to the central ray (p82).",
            "The operator never holds the film or the tube head; film badge, TLD or pocket dosimeter for monitoring (p82).",
            "Patient protection: selection criteria, fast film, longer FSFD (32 percent less tissue volume), collimation to 2.75 inches, filtration, kVp of 60 or more, long open-ended PID, film holders, dead-man timers, lead apron (0.25 mm Pb) and thyroid collar (0.2 mm Pb) (p83-86).",
            "Minimum source to PID end distance: 10 cm (4 inch) below 50 kVp; 18 cm (7 inch) above 50 kVp (p83-84).",
            "Lead aprons are a secondary measure - never a substitute for fast films, lead collimation and aluminium filtration (p86)."
        ],
        "clinical_pearl": "If there is no barrier, the two numbers to remember are 6 feet and 90 to 135 degrees: at that position the inverse square law has cut the beam and the patient's own head is absorbing most of the scatter.",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Discuss the methods of radiation protection for the patient and the operator in dental radiography.
* **Short Notes (5 Marks each):** (a) Position and distance rule; (b) Lead apron and thyroid collar; (c) Role of collimation and filtration in patient protection; (d) Sources of radiation in a dental radiology department.
* **Brief Answers (2 Marks each):** (1) Lead equivalent of a lead apron; (2) Why is lead used as a barrier? (3) What is a dead-man timer? (4) Recommended beam diameter at the face; (5) Define leakage radiation.

### Verbatim Definitions *(DMR Reference)*
> **Primary beam:** "is defined as radiation originating from the focal spot." *(p81)* Also: "radiation emitted by the focal spot of the target." *(p82)*

> **Leakage or stray radiation:** "is defined as radiation emitted by any other part of the X-ray tube other than the focal spot." *(p82)*

> **Secondary radiation:** "is defined as the radiation emitted by a substance through which X-rays are passing." *(p82)*

> **Scattered radiation:** "is defined as that radiation that has under gone change in direction during passage through a substance." *(p82)*

> **Useful beam:** "that part of the primary radiation which is allowed to emerge through the collimating device." *(p84)*

> **Patient selection (high yield or referral criteria):** "the clinical or historical findings that identify patients for whom a high probability exists that a radiographic examination will provide information affecting their treatment and prognosis." *(p83)*"""
            },
            {
                "title": "2. Principles: Distance, Barriers and Lead",
                "content": """*(DMR Reference, p81)*
* Most protection schemes depend on **distance and barriers**; the greater the **distance, atomic number and thickness** of the barrier, the smaller the exposure rate.
* Barriers against **primary** radiation are **thicker**; against **secondary** radiation **thinner**.
* **Lead** is the commonest barrier because of its:
  1. Higher atomic number.
  2. Higher density.
  3. Higher linear coefficient of attenuation.
* Forms: **viewing windows** (lead incorporated into glass); **lead plywood** (lead sandwiched between wood).
* Before exposure the operator and patient should know the risks, and the operator must judge whether the radiograph is **justified**.

### Sources of Radiation in a Dental Radiology Department (Fig. 6.2) *(p81)*
1. **Primary beam** - from the focal spot.
2. **Scattered or secondary radiation** - from the irradiated tissues of the patient.
3. **Leakage or stray radiation** - from the tube head housing.
4. **Scattered radiation** from filters and cones.
5. **Scattered radiation** from objects other than the patient - walls and furniture.

**Means of protection:** A. operator; B. patient; C. environment."""
            },
            {
                "title": "3. Protection for the Operator",
                "content": """The two most important sources for the operator are the **primary beam** and **scatter from the patient's tissues**; lesser sources are leakage, scatter from filters and cones, and scatter from walls and furniture *(DMR Reference, p81-82)*.

### Against the Primary Beam *(p82)*
1. Leave the room or stand behind a barrier or wall during exposure.
2. Operatory designed to meet minimum shielding requirements.
3. **Position-distance rule:** stand **at least six feet** from the source, or at **90 to 135 degrees** to the central ray (uses the inverse square law; the patient's head absorbs most scatter) (Fig. 6.3).
4. Behind a barrier of suitable material.
5. With no barrier, wear a **lead apron**.
6. **Never hold the film**; use film holding devices; if needed a parent or responsible person holds it.
7. **No fluorescent mirrors** in the mouth during exposure.
8. **Never hold the tube head**; maintain suspension arms to prevent drift.

### Against Leakage Radiation *(p82)*
1. Neither tube housing nor cone is hand held during exposure.
2. Periodic **leakage checks** of the machine.

### Against Secondary and Scattered Radiation *(p82)*
1. **High speed films.**
2. Replace the short **plastic cone** with an **open ended lead lined cone**.
3. Adequate **filtration**.
4. **Collimator** to reduce beam diameter.
5. **Film badge / TLD badge / pocket dosimeter** for personnel monitoring."""
            },
            {
                "title": "4. Protection for the Patient: Target Organs, Selection and Image Receptor",
                "content": """### Target Organ Doses *(DMR Reference, p82-83)*
* Commonest measurement: **skin or surface exposure**; others - bone marrow, thyroid, gonads.
1. **Mean active bone marrow dose:** dose averaged over the entire marrow, relevant to a stochastic effect such as **leukaemia**.
2. **Thyroid dose:** proximity to the beam is crucial; the thyroid has one of the **highest radiation induced cancer rates**; dose from oral radiography is fairly low.
3. **Gonad dose:** highest from abdominal radiographs; dental examinations give a generally insignificant gonadal dose.

The decision to use radiography rests on **professional judgment**; awareness of risk is the first step; then right techniques, materials and equipment *(p83)*.

### Patient Selection *(p83)*
High yield or referral criteria (definition above).

### Conduct of the Examination
**i. Selection of image receptor** *(p83)*
* **High speed films** reduce exposure time; **E speed** films used routinely without loss of diagnostic information (Table 6.5, Fig. 6.4).
* **Screen films** with intensifying screens reduce exposure, but non-screen films give far superior diagnostic results.

**ii. Intensifying screens** - reduce exposure with some compromise in image quality.

### Table 6.5: mAs for D and E Speed Intraoral Film at 16 inch FSFD *(p83)*
| kVp | D low | D high | D mean | E low | E high | E mean |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 70 | 6.7 | 10.9 | 8.8 | 3.6 | 4.8 | 4.2 |
| 90 | 3.1 | 6.0 | 4.6 | 1.7 | 2.6 | 2.2 |
Half wave rectified machine with minimal HVL; **for an 8 inch FSFD divide by 4**."""
            },
            {
                "title": "5. Protection for the Patient: Distance, Collimation, Filtration, kVp, PID, Holders and Timers",
                "content": """### iii. Focal Spot Film Distance and Source Skin Distance *(DMR Reference, p83-84, Fig. 6.5)*
* Longer FSFD - less divergence, **32 percent reduction in exposed tissue volume**, smaller apparent focal spot and theoretically higher resolution.
* As **SSD** increases, collimation must be increased; operating SSD depends on kVp:
  * **Below 50 kVp:** minimum **10 cm (4 inch)** from PID end to focal spot.
  * **Above 50 kVp:** minimum **18 cm (7 inch)**.

### iv. Collimation *(p84, Figs 6.6, 6.7)*
* Fixed collimators intraorally; adjustable extraorally.
* Recommended beam **not more than 2 3/4 inch** diameter at the face when source-film distance is **18 cm or more** (US federal regulation, Fig. 6.6).
* Reduces risk, scatter and fog; sharper image, better contrast. Circular beam 2.75 inches is much larger than a size 2 film; rectangular is just larger.

### v. Filtration *(p84-85, Fig. 6.8)*
Removes low energy photons that add skin dose but do not form the image.
| Operating range | Filtration (as printed) |
| :--- | :--- |
| Below 50 kVp | 0.3 to 0.5 mm aluminium (half value layer) |
| 50-70 kVp | 1.2-1.5 mm aluminium |
| Above 70 kVp | 2.1-4.1 mm aluminium |
* **Rare earth filters** (samarium, yttrium, niobium) with aluminium reduce exposure by **20 percent**.
* Disadvantage of filters: longer exposure time and lower contrast.

*Filtration values differ from Chapter 4 (1.5 mm at or below 70 kVp, 2.5 mm above 70 kVp, p54). **Answer: 1.5 mm up to 70 kVp, 2.5 mm** above it.*

### vi. High kVp *(p85)*
Keeps incident skin dose acceptable; equipment should operate at **60 kVp or higher**.

### vii. Position Indicating Devices *(p85, Figs 6.9, 6.10)*
* **Long open ended cylinder** reduces divergent rays, improves image quality and lowers head and neck dose.
* When changing from short to long cone, **reduce the collimator aperture** at the same time.
* Open ended cylinders avoid the scatter produced by a **pointed plastic cone**.

### viii. Film Holding Devices *(p85-86)*
Fewer retakes; external guide to film position; fewer **cone cuts**; some collimate to film size; patient's fingers not exposed.

### ix. Timers *(p86)*
* **'Dead man' timers** - continuous pressure needed; release terminates exposure.
* Automatically reset; must not start another exposure until pressed again; no exposure at zero or off.
* Must be **accurate** and **reproducible**.
* **Electronic or synchronized timers** permit exposures as low as **1/20 to 1/30 second**."""
            },
            {
                "title": "6. Protection for the Patient: Barriers, Technique, Processing and Interpretation",
                "content": """### x. Protective Barriers *(DMR Reference, p86, Figs 6.11, 6.12)*
| Barrier | Detail |
| :--- | :--- |
| **a. Leaded apron** | For children, reproductive age and pregnant women; more benefit to **males**; protective equivalent **1/4 mm of lead**. A **secondary** measure - never a substitute for fast films, lead collimation and aluminium filtration, the **primary** means |
| **b. Gonadal shields** | - |
| **c. Leaded thyroid shield (collar)** | Especially for **cephalometric examinations in children** (greater thyroid sensitivity); lead thickness **0.2 mm** |
| **d. Film holders with facial shields** | - |

### xi to xiii *(p86-87)*
* **xi. Proper technique** for the patient's anatomy.
* **xii. Proper processing** - faulty processing means retakes, more exposure and cost.
* **xiii. Proper interpretation** under an illuminated viewer - avoids retakes."""
            },
            {
                "title": "7. Comparison Tables",
                "content": """### Primary versus Secondary versus Leakage Radiation *(p81-82)*
| Type | Origin | Key protection |
| :--- | :--- | :--- |
| Primary | Focal spot | Barrier, distance (6 ft, 90-135 degrees), never hold film |
| Secondary / scatter | Patient's tissues, filters, cones, walls | Fast film, lead lined cone, filtration, collimation, monitoring |
| Leakage (stray) | Tube housing other than focal spot | Do not hold housing or cone; periodic leakage checks |

### Short versus Long PID *(p84-85)*
| Feature | Short (8 inch) | Long (16 inch) |
| :--- | :--- | :--- |
| Divergence | More | Less |
| Tissue volume | Larger | 32 percent less (longer FSFD) |
| mAs for D-speed at 70 kVp | Divide 16 inch value by 4 | 8.8 mean |"""
            },
            {
                "title": "8. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Six feet; 90 to 135 degrees** (p82).
* **Lead: high atomic number, density and attenuation coefficient** (p81).
* **E-speed film** routine without loss of information (p83).
* **Longer FSFD: 32 percent less tissue volume** (p83).
* **PID to focal spot: 10 cm below 50 kVp; 18 cm above** (p83-84).
* **Beam at face: not more than 2 3/4 inch** (p84).
* **Rare earth filters: 20 percent less exposure** (p85).
* **At least 60 kVp** (p85).
* **Electronic timers to 1/20-1/30 s** (p86).
* **Apron 1/4 mm Pb; thyroid collar 0.2 mm Pb** (p86).

**Must draw:** a **plan view** of the patient chair with the central ray, a 6-foot circle around the tube head and the **90 to 135 degree** safe zone shaded behind the patient's head, with primary, scattered and leakage radiation arrows. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Patient Protection Measures (DMR p83-87)",
                "headers": ["Measure", "Key number / rule", "Benefit"],
                "rows": [
                    ["Fast film", "E-speed routine", "Shorter exposure"],
                    ["Long FSFD", "32 percent less tissue volume", "Less divergence, sharper"],
                    ["Collimation", "Not more than 2 3/4 inch at face", "Less scatter and fog"],
                    ["Filtration", "1.2-1.5 mm Al at 50-70 kVp", "Removes skin-dose photons"],
                    ["kVp", "60 kVp or more", "Acceptable skin dose"],
                    ["Lead apron / thyroid collar", "1/4 mm / 0.2 mm Pb", "Secondary protection"]
                ]
            }
        ],
        "must_draw": "Plan view of the position-distance rule: 6 feet from the source and 90 to 135 degrees to the central ray, with primary, scatter and leakage radiation marked.",
        "viva_questions": [
            "On what two things do most protection schemes depend? (Answer: Distance and barriers [p81].)",
            "Why is lead used as a barrier? (Answer: Higher atomic number, higher density, higher linear attenuation coefficient [p81].)",
            "List the five sources of radiation in a dental department. (Answer: Primary beam, scatter from patient, leakage from housing, scatter from filters and cones, scatter from walls and furniture [p81].)",
            "Define leakage radiation. (Answer: Radiation emitted by any part of the X-ray tube other than the focal spot [p82].)",
            "State the position-distance rule. (Answer: At least six feet from the source or at 90 to 135 degrees to the central ray [p82].)",
            "Who should hold the film if a holder fails? (Answer: A parent or individual responsible for the patient - never the operator [p82].)",
            "List protection measures against scatter. (Answer: High speed film, open ended lead lined cone, filtration, collimation, personnel monitoring [p82].)",
            "What is mean active bone marrow dose? (Answer: Dose averaged over the entire bone marrow, relevant to leukaemia [p82].)",
            "Define high yield referral criteria. (Answer: Clinical or historical findings identifying patients for whom a radiograph will probably affect treatment and prognosis [p83].)",
            "How much does a longer FSFD reduce exposed tissue volume? (Answer: 32 percent [p83].)",
            "What is the minimum PID end to focal spot distance above 50 kVp? (Answer: 18 cm (7 inch) [p84].)",
            "What is the recommended beam diameter at the face? (Answer: Not more than 2 3/4 inch [p84].)",
            "How much do rare earth filters reduce exposure? (Answer: 20 percent [p85].)",
            "What minimum kVp should dental equipment operate at? (Answer: 60 kVp or higher [p85].)",
            "What is a dead-man timer? (Answer: A timer needing continuous pressure; release terminates the exposure [p86].)",
            "What is the lead equivalent of a lead apron? (Answer: 1/4 mm of lead [p86].)",
            "What thickness of lead is used in a thyroid collar? (Answer: 0.2 mm [p86].)",
            "Why is the lead apron a secondary measure? (Answer: Fast films, lead collimation and aluminium filtration are the primary means of reducing exposure [p86].)"
        ]
    },
    {
        "id": "rad_r06_environment_room_layout",
        "title": "Protection of the Environment and X-ray Room Layout",
        "badge": "Short Notes Model",
        "category": "Radiology: Physics and Biology",
        "reading_time": "8 min read",
        "key_points": [
            "The primary beam is never directed at anyone but the patient, and is aimed at a wall, not through a door or opening (DMR Reference, p87).",
            "Walls of 3 inch concrete, steel or 1 mm lead protect adjacent rooms; barium plaster or barium concrete is an alternative; lead plywood has 0.25 mm lead (p87).",
            "Secondary barriers are half the thickness of the primary wall; lead glass windows out of the primary beam; doors as secondary barriers with interlock switches (p87).",
            "Quality assurance, continuing education and regular radiation surveys complete environmental protection (p87-88).",
            "Room layout: primary beam wall at least 35 cm brick, scatter wall 23 cm brick, doors and windows 23 cm brick or 1.7 mm lead (p96).",
            "Dental room at least 150 sq feet (printed 18 m2); CT gantry room at least 25 m2; no room less than 4 m2; one unit per room (p96-97).",
            "Unshielded openings above six feet (2 m); safe light 1.2 m away with a 15 watt bulb; control panel cable at least two metres; above 125 kV the control panel is in a separate room (p97).",
            "A red warning light or placard outside the room is on during exposure (p97)."
        ],
        "clinical_pearl": "Room design follows the beam: wherever the primary beam can point (walls, floor, ceiling) needs a primary barrier, everything else only a secondary barrier of half the thickness - so plan chair and tube positions before the walls go up.",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Short Notes (5 Marks each):** (a) Protection of the environment in dental radiology; (b) Layout of a dental X-ray room; (c) Primary and secondary barriers; (d) Quality assurance.
* **Brief Answers (2 Marks each):** (1) Thickness of a primary wall in brick; (2) Minimum dental X-ray room size; (3) Alternative to lead for walls; (4) Height of unshielded openings; (5) When must the control panel be in a separate room?

### Verbatim Definition *(DMR Reference)*
> **Quality assurance:** "may be defined as any planned activity to ensure that a dental office will consistently produce high quality images with the minimum exposure to patients and personnel." *(p87-88)*"""
            },
            {
                "title": "2. Protection for the Environment",
                "content": """*(DMR Reference, p87-88)*
1. **Primary beam** never directed at anyone other than the patient.
2. Patient positioned so the beam is aimed at a **wall**, not through a door or opening.
3. **Walls:** 3 inch of concrete, 3 inch x 16 inch of steel (as printed) or **1 mm of lead** suffice even with a high workload.
   * Alternative: **barium** (high atomic number, density and attenuation coefficient) as **barium plaster or barium concrete**.
   * Or line walls with **lead plywood - 0.25 mm lead** between wood.
   * **Primary barrier** in any floor or ceiling at which the beam is fired; take the wall below floor level or add protective material in the floor (Fig. 6.13).
   * **Secondary barrier** walls protect against scatter and leakage and are **half the thickness of the primary wall**.
4. **Windows:** placed so the primary beam is not directed at them; **lead glass** (Fig. 6.14: a megavoltage room with a 'maze' entrance and light beam cut-off; the window needs only a secondary barrier).
5. **Doors:** secondary barriers, may contain lead; **interlock switches** cut the beam when the door opens and prevent exposure until it is fully closed; overlapping protective material round door gaps (Fig. 6.15).
6. **Quality assurance** (defined above).
7. **Continuing education** on safety, equipment, materials and techniques.
8. **Regular radiation surveys**, as exposure depends on: (a) machine kilovoltage; (b) workload; (c) X-ray absorbing ability of walls; (d) time adjacent areas are occupied."""
            },
            {
                "title": "3. X-ray Room Layout: Location, Layout, Size and Shielding",
                "content": """### Location *(DMR Reference, p96)*
* As far as feasible from high occupancy and traffic areas such as **maternity and paediatric wards**.
* **Primary beam wall:** not less than **35 cm thick brick** or equivalent.
* **Scatter wall:** not less than **23 cm brick** or equivalent.
* **Doors and windows:** shielding of at least **23 cm brick or 1.7 mm lead**.

### Layout *(p96)*
* Minimum number of doors.
* Doors and passages permit safe transport of equipment and patients.
* **Dark room** placed so the primary beam cannot be directed on it.
* Operator **six feet** from the source or at **90 to 135 degrees**.

### Room Size *(p96-97)*
| Item | Minimum |
| :--- | :--- |
| Dental radiography room | **150 sq feet** (printed "or 18 m2") |
| CT gantry room | **25 m2** |
| Any room | One unit per room; **no room less than 4 m2** |

### Shielding *(p97)*
* Wall, ceiling and floor shielding so the MPD - **50 mSv occupational, 1 mSv public** - is not exceeded.
* **Nine inch brick wall** recommended.
* Dark room shielding: undeveloped films not exposed to more than **10 microG/week** (as printed)."""
            },
            {
                "title": "4. Openings, Illumination, Equipment, Control Panel and Warnings",
                "content": """*(DMR Reference, p97)*
| Item | Requirement |
| :--- | :--- |
| **Openings and ventilation** | Unshielded openings for ventilation or light above **six feet (2 m)** from the outside finished floor |
| **Illumination (safe light)** | Red safe light **1.2 m** from the work surface, **15 watt** bulb, filters suited to the films |
| **Equipment layout** | Useful beam never directed at control panel, doors, windows or high occupancy areas; **1 mm lead** sheet for the entrance door; **1.5 mm lead** barrier; **lead glass** windows |
| **Control panel** | Contiguous; stretchable cable of at least **two metres**; **above 125 kV** the panel is in a **separate room** |
| **Waiting area** | Outside the X-ray room |
| **Warning light and placard** | **Red warning light** at a conspicuous place outside, on when the exposure button is pressed, or a placard |"""
            },
            {
                "title": "5. Comparison: Primary versus Secondary Barrier",
                "content": """| Feature | Primary barrier | Secondary barrier |
| :--- | :--- | :--- |
| Protects against | Primary beam *(p87)* | Scattered and leakage radiation *(p87)* |
| Where | Any wall, floor or ceiling the beam is fired at | Other walls, doors, viewing windows |
| Thickness | Full; 35 cm brick in room layout *(p96)* | Half the primary; 23 cm brick *(p87, p96)* |"""
            },
            {
                "title": "6. High-Yield Viva Pearls & Must-Draw",
                "content": """* **1 mm lead, 3 inch concrete** walls suffice (p87).
* **Barium plaster or concrete** as lead alternative; **lead plywood 0.25 mm** (p87).
* **Secondary barrier = half primary** (p87).
* **35 cm / 23 cm brick; 1.7 mm lead for doors and windows** (p96).
* **150 sq ft dental room; 25 m2 CT; 4 m2 minimum** (p96-97).
* **Openings above 6 ft; safe light 1.2 m, 15 W; panel cable 2 m; above 125 kV separate room** (p97).

**Must draw:** a **room plan**: X-ray chair with the beam aimed at a 35 cm primary wall, 23 cm secondary walls, lead glass window out of the beam, interlocked door, operator position 6 feet away at 90-135 degrees, red warning light outside. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "X-ray Room Requirements (DMR p96-97)",
                "headers": ["Item", "Requirement"],
                "rows": [
                    ["Primary wall", "35 cm brick"],
                    ["Scatter wall", "23 cm brick"],
                    ["Doors and windows", "23 cm brick or 1.7 mm lead"],
                    ["Dental room size", "150 sq ft (printed 18 m2)"],
                    ["Openings", "Above 6 ft (2 m)"],
                    ["Control panel", "Separate room above 125 kV"]
                ]
            }
        ],
        "must_draw": "Plan of a dental X-ray room with primary (35 cm) and secondary (23 cm) walls, lead glass window, interlocked door, operator zone and warning light.",
        "viva_questions": [
            "Where should the primary beam be aimed? (Answer: At a wall, never at anyone other than the patient or through a door [p87].)",
            "What wall materials protect adjacent rooms? (Answer: 3 inch concrete, steel, or 1 mm lead [p87].)",
            "What is an alternative to lead in walls? (Answer: Barium, as barium plaster or barium concrete [p87].)",
            "How much lead is in lead plywood? (Answer: 0.25 mm [p87].)",
            "How thick is a secondary barrier? (Answer: Half the thickness of the primary wall [p87].)",
            "What do door interlock switches do? (Answer: Cut the beam when the door opens and prevent exposure until it is fully closed [p87].)",
            "Define quality assurance. (Answer: Any planned activity to ensure a dental office consistently produces high quality images with minimum exposure to patients and personnel [p87-88].)",
            "On what does the need for radiation surveys depend? (Answer: kV, workload, wall absorption and occupancy of adjacent areas [p88].)",
            "What thickness of brick is needed for the primary beam wall? (Answer: Not less than 35 cm [p96].)",
            "What shielding is needed for doors and windows? (Answer: 23 cm brick or 1.7 mm lead [p96].)",
            "What is the minimum room size for dental radiography? (Answer: 150 sq feet [p96].)",
            "At what height may unshielded openings be placed? (Answer: Above six feet (2 m) [p97].)",
            "Describe the safe light. (Answer: Red light 1.2 m from the work surface with a 15 watt bulb and suitable filter [p97].)",
            "When must the control panel be in a separate room? (Answer: Above 125 kV [p97].)"
        ]
    },
    {
        "id": "rad_r06_monitoring_dosimeters",
        "title": "Radiation Monitoring: Survey Instruments and Personal Dosimeters (Film Badge and TLD)",
        "badge": "15-Mark Essay Model",
        "category": "Radiology: Physics and Biology",
        "reading_time": "12 min read",
        "key_points": [
            "Radiation monitoring is measuring the X-ray exposure of operators or personnel as a protective measure (DMR Reference, p88).",
            "Monitoring devices: electrical (ionization chamber, thimble chamber, proportional counter, Geiger counter), chemical (film, chemical dosimeter), light (scintillation, Gerenkov counter), thermoluminescence (TLD) and heat (calorimeter) (p88).",
            "Ionization chambers are the most accurate and give direct readings, but no permanent record (p89).",
            "Personal devices: pocket dosimeter, digital electronic dosimeter, film badge and thermoluminescent dosimeter (p90).",
            "Notification levels: whole body 125 mrem per calendar quarter; extremities 1875 mrem per quarter (p91).",
            "Film badge: dental film with six filter areas (open, aluminium, cadmium, cuprous, cupric, lead); accuracy only 10 to 50 percent; changed every 2 (or 4) weeks (p93-94).",
            "TLD badge in India: CaSO4 embedded Teflon disks with open, copper and aluminium filters; read by heating to 200-300 degrees C; monitored every two months (p95-96).",
            "TLD is almost tissue equivalent and reusable, but readout is destructive (p96)."
        ],
        "clinical_pearl": "The film badge keeps a permanent record but is only 10 to 50 percent accurate; the TLD is accurate, tissue equivalent and reusable but its reading destroys the record - which is why the TLD has become the routine personal monitor.",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Classify radiation monitoring devices. Describe the film badge and the thermoluminescent dosimeter.
* **Short Notes (5 Marks each):** (a) TLD badge; (b) Film badge; (c) Pocket dosimeter; (d) Ionization chamber and Geiger counter; (e) Glow curve.
* **Brief Answers (2 Marks each):** (1) Principle of TLD; (2) Filters in a film badge; (3) Where is the film badge worn with a lead apron? (4) Accuracy of the film badge; (5) Parts of the TLD reader.

### Verbatim Definitions *(DMR Reference)*
> **Radiation monitoring:** "is measuring of the X-ray exposure of operators or associated personnel as a protective measure." *(p88)*

> **Thermoluminescence:** "Thermoluminescence is the property of a substance (e.g. Lithium fluoride) to emit light or energy which it has stored when it is heated." *(p95)*

> **TLD reader:** "The equipment used to heat the exposed material and measure the emitted light is called the TLD reader." *(p95)*"""
            },
            {
                "title": "2. Classification of Monitoring Devices",
                "content": """*(DMR Reference, p88)*
| Class | Devices |
| :--- | :--- |
| **I. Electrical** | Ionization chamber; thimble chamber; proportional counter; Geiger counter |
| **II. Chemical** | Film; chemical dosimeter |
| **III. Light** | Scintillation counter; Gerenkov counter (as printed) |
| **IV. Thermoluminescence** | Thermoluminescent dosimeter |
| **V. Heat** | Calorimeter |

### Personal Monitoring Devices *(p90)*
(a) Pocket dosimeter; (b) digital electronic dosimeter; (c) film badge; (d) thermoluminescent dosimeter."""
            },
            {
                "title": "3. Survey Instruments: Ionization Chamber, Thimble Chamber, Geiger and Scintillation Counters",
                "content": """### Ionization Chamber (Figs 6.16, 6.17) *(DMR Reference, p88-89)*
1. Pair of oppositely charged **collecting plates** separated by a standard volume of air, connected by an **electrometer** (sensitive galvanometer).
2. A standard charge is applied before use.
3. X-ray photons create **ion pairs** in the air; ions move to the oppositely charged plates and partially discharge them.
4. Exposure = function of ions produced, measured by the **drop in potential** between the plates.
* Survey meter (Fig. 6.16): ion chamber about **800 ml**, battery amplifier; most sensitive full scale about **3 mR per hour**.

### Thimble Chamber (Fig. 6.18) *(p89)*
Small thimble-shaped chamber filled with inert gas - **argon**; positively charged central plate, negatively charged walls; ionization gives exposure.

| Advantages of ionizing chambers | Disadvantages |
| :--- | :--- |
| **Most accurate** method of measuring dose | No permanent record |
| Direct readout - immediate information | No indication of type of energy |
| | Personal monitors insensitive to low energy radiation |
| | Fragile, easily damaged |

### Rate Meter *(p89)*
Ion collecting chamber continually charged by a battery; constantly measures ionization.

### Geiger Counter (Fig. 6.19) *(p89)*
Works on **'ionization by collision'**; detects much smaller amounts of ionization than ionization and thimble chambers (e.g. radioactive decay); **cannot discriminate** between radiations or energies.

### Scintillation Counter (Figs 6.20, 6.21) *(p89)*
X-rays fall on a phosphorescent substance releasing light proportional to exposure; angulated mirrors amplify it; light leaving the chamber gives impulses proportional to the X-rays (photomultiplier tube, Fig. 6.21).

### Potentiometer *(p89)*
Using aluminium, can determine radiation exposure."""
            },
            {
                "title": "4. Personal Dosimeters: Pocket, Electronic, Track Etch and Bubble Detectors; Placement",
                "content": """### The Dosimeter and Charger *(DMR Reference, p90)*
* A rugged **electrometer**: two like-charged electrodes repel; radiation neutralizes the charge and an electrode moves from zero, read through a magnifier. The **charger** steps battery voltage to several thousand volts.
* Ranges: peace-time occupational up to **500 mrem (5 mSv)** (normal US yearly dose 360 mrem, 3.6 mSv); war-time fallout meters up to **500 rem (5 Sv)**, roughly the lethal dose.

### Dosimeter Placement *(p91)*
1. **Film badge without TLD:** above protective clothing at **collar level**.
2. **Film badge with TLD:** film badge **under** the lead apron, TLD **above** the apron at collar level.
3. **Ring dosimeter:** name facing outwards.
* Avoid extreme heat or humidity; screened **monthly**.
* Notification above **whole body 125 mrem/calendar quarter; extremities 1875 mrem/calendar quarter**.

### a. Pocket Dosimeter (Figs 6.22A to G) *(p91-92)*
| Type | Working | Notes |
| :--- | :--- | :--- |
| **i. Minometer / condenser / indirect reading** | Ion chamber charged in a charger; radiation leaks the charge; voltage drop read in milliroentgen at day end | Two worn, the **lower** reading taken; recharge after every reading |
| **ii. Direct reading** | Fountain-pen size; ion chamber about **2 ml**; central wire anode with metal-coated **quartz fibre** deflected by charge; ionization lets the fibre return; read against a light through lenses | Full scale typically **200 milliroentgens**; check during shift, record at end |

* **Advantages:** immediate reading; reusable.
* **Disadvantages:** limited range; no permanent record; discharge and reading loss when dropped; recharge each shift; **drift (leakage) not more than 2 percent of full scale in 24 hours**.

### b. Digital Electronic Dosimeter (Figs 6.23A, B) *(p92-93)*
* Records dose and dose rate, usually with **Geiger-Muller counters**; displays digitally; some have an **audible alarm** (chirp per increment, or continuous at a preset dose).
* **Five to two hundred times more sensitive than a TLD.**
* **Arrow-Tech** dosimeters: pen-size conductive-fibre electroscopes with an ion chamber for gamma and X-radiation.

### Personal Alarm (Track Etch) Dosimeter *(p93)*
**CR-39 plastic** (Columbia resin 39, polymerized allyl diglycol carbonate); high-energy charged particles leave damage trails, etched by **sodium hydroxide** into countable pits; sensitive only to **high-energy neutrons**, used with other dosimeters.

### Bubble Detector Dosimeter *(p93)*
Superheated liquid droplets turn to gas bubbles on fast neutron interaction; pen-size tube holding about **8 cm3** polymer with about **10,000 droplets**; bubbles counted visually.

### Rate Meter (civil defence) *(p93)*
Same charger; heavy fallout timed over **thirty seconds**, light fallout over **ten minutes**; reads flux directly in rems."""
            },
            {
                "title": "5. The Film Badge",
                "content": """*(DMR Reference, p93-95, Figs 6.24, 6.25A)*
### Construction and Principle
* Plastic or metal housing about **50 mm square by 12 mm thick** with a clip; one or more **standard dental film packets**; developed in a standardized way, **optical density** measured by a **densitometer** and correlated to exposure (more exposure, darker).
* Filters of **lead, aluminium, copper, silver or cadmium** cover parts of the film; one part is left **open**.
* Film sandwiched between two **tin** sheets about **1 mm** gives more uniform blackening per unit exposure; tin barely affects high energy radiation but attenuates low energy radiation.
* **Open-to-tin blackening ratio** shows radiation quality: almost equal = hard gamma or high energy X-rays; open **four times** darker = low energy X-rays.
* Usual **six quadrants:** open, aluminium, cadmium, cuprous, cupric, lead.

| Advantages | Disadvantages |
| :--- | :--- |
| Any type and energy of radiation | **Accuracy only 10 to 50 percent** (low energy photons may not penetrate) |
| Continuous assessment | Smaller range of exposure |
| Accumulated dose calculated | Depends on processing, developer and film speed |
| **Permanent record** | No immediate indication - retrospective |
| Simple, robust, inexpensive | Darkening not linear to dose (scatter); affected by visible light; prone to filter loss |

### Wearing the Film Badge *(p94)*
* Monitored every **2 weeks**, or **4 weeks** where the hazard is very small; processed immediately if accidental high exposure is suspected.
* Worn at **chest or waist level** outside working clothes for whole body exposure; **under** a lead apron or lead rubber gloves if worn.
* Modified badges for the **wrist** (hand exposure) and **forehead** (eyes).

### Twin Film Service *(p95)*
A clip-on holder with two film packs; holder kept for a **13 week** period; a new coloured slide-in pack each week; used packs mailed weekly to the laboratory and compared in precision densitometers; films sensitive to **alpha, beta and gamma** radiation."""
            },
            {
                "title": "6. The Thermoluminescent Dosimeter (TLD)",
                "content": """*(DMR Reference, p95-96, Figs 6.25B, 6.26, 6.27)*
* Measures actual dose to operator or patient in radiography or radiotherapy; **most common personnel monitoring device**; small and attenuates like soft tissue, so can be placed on skin or in a body cavity.

### TLD Badge in India *(p95)*
* Cassette of high impact plastic holding a **nickel plated aluminium card** with **3 holes of 12 mm** diameter carrying **3 CaSO4 embedded Teflon disks** (**13.2 mm diameter, 0.8 mm thick, 280 mg**).
* **Three filters:** (1) open; (2) copper; (3) aluminium.

### Principle *(p95)*
1. X-ray energy absorbed by the phosphor produces **secondary electrons**.
2. These create **holes in the filled zone** by lifting electrons to the **conduction band**.
3. Electrons fall into **traps** in metastable states and are held.
4. On heating to **200-300 degrees C** trapped electrons escape to the conduction band, fall back into holes and on recombining emit **visible light - thermoluminescence**, **proportional to the dose**.

### TLD Reader *(p95)*
Three parts: (1) **heater**; (2) **photomultiplier tube**; (3) **electronic system**.

### Glow Curve (Fig. 6.27) *(p95-96)*
* Light intensity varies as the material is heated from room temperature to 300 degrees C; much light below **150-200 degrees C** (curve A).
* After storage the curve changes (curve B) from electron leakage from shallow traps - **fading**, mostly in the first **24 hours**, then fairly constant; stored signal can be read later.

### Wearing *(p96)*
Chest badge with metallic clip worn **outside working clothes and below the lead apron**; wrist badges with snap; monitored every **two months**.

### Applications *(p96)*
Radiotherapy (patient doses during treatment); radiodiagnosis (minimum dose); personnel monitoring (alternative to film).

| Advantages | Disadvantages |
| :--- | :--- |
| Small, light, chemically inert | **Readout destructive** - no permanent record, cannot be rechecked |
| **Almost tissue equivalent** (LiF low atomic weight) | Limited information on energy type |
| Wide range of qualities and doses; dose-rate independent | Dose gradients not detectable |
| Accurate, reproducible, automation compatible, no wet chemistry | Relatively expensive |
| **Reusable** after annealing; economical; quick readout; stores dose long; field use | |"""
            },
            {
                "title": "7. Comparison: Film Badge versus TLD versus Pocket Dosimeter",
                "content": """| Feature | Film badge | TLD | Pocket dosimeter |
| :--- | :--- | :--- | :--- |
| Principle | Film blackening under filters *(p93-94)* | Thermoluminescence of CaSO4 / LiF *(p95)* | Ion chamber discharge *(p91-92)* |
| Filters | Open, Al, Cd, cuprous, cupric, lead | Open, copper, aluminium | - |
| Accuracy | 10 to 50 percent | Accurate, reproducible | Drift up to 2 percent per 24 h |
| Record | **Permanent** | Destroyed at readout | None |
| Reading | Retrospective | After heating in reader | **Immediate** |
| Reusable | No | Yes (annealing) | Yes |
| Monitoring interval | 2 or 4 weeks | Two months | Each shift |"""
            },
            {
                "title": "8. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Five classes of monitors:** electrical, chemical, light, thermoluminescence, heat (p88).
* **Ionization chamber = most accurate; Geiger = ionization by collision** (p89).
* **Thimble chamber gas: argon** (p89).
* **Notification: 125 mrem whole body, 1875 mrem extremities per quarter** (p91).
* **Direct reading dosimeter: 2 ml chamber, quartz fibre, 200 mR full scale** (p92).
* **Electronic dosimeter 5-200 times more sensitive than TLD** (p93).
* **Film badge 6 quadrants; accuracy 10-50 percent** (p94).
* **TLD: CaSO4 Teflon disks; heated 200-300 degrees C; reader = heater, PMT, electronics** (p95).

**Must draw:** the **TLD energy band diagram** (filled band, traps, conduction band; irradiation lifts electrons into traps; heating releases them to emit light) beside a **film badge** face showing its six filter windows. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Film Badge versus TLD (DMR p93-96)",
                "headers": ["Feature", "Film badge", "TLD"],
                "rows": [
                    ["Detector", "Dental film", "CaSO4 Teflon disks (LiF example)"],
                    ["Filters", "Open, Al, Cd, cuprous, cupric, lead", "Open, copper, aluminium"],
                    ["Accuracy", "10-50 percent", "Accurate, tissue equivalent"],
                    ["Record", "Permanent", "Destroyed on readout"],
                    ["Interval", "2 or 4 weeks", "Two months"]
                ]
            }
        ],
        "must_draw": "TLD band diagram (filled band, traps, conduction band; heating releases light) with a film badge face showing six filter windows and the TLD reader (heater, photomultiplier, electronics).",
        "viva_questions": [
            "Define radiation monitoring. (Answer: Measuring the X-ray exposure of operators or associated personnel as a protective measure [p88].)",
            "Classify monitoring devices. (Answer: Electrical, chemical, light, thermoluminescence and heat [p88].)",
            "How does an ionization chamber work? (Answer: Ion pairs formed in air discharge oppositely charged plates; the drop in potential measures exposure [p88-89].)",
            "What gas fills a thimble chamber? (Answer: Argon [p89].)",
            "Give two advantages and two disadvantages of ionization chambers. (Answer: Most accurate, direct readout; no permanent record, fragile [p89].)",
            "On what principle does a Geiger counter work? (Answer: Ionization by collision [p89].)",
            "List the personal monitoring devices. (Answer: Pocket dosimeter, digital electronic dosimeter, film badge, TLD [p90].)",
            "Where is the film badge worn when a TLD is also worn? (Answer: Film badge under the lead apron; TLD above the apron at collar level [p91].)",
            "What are the notification levels per quarter? (Answer: Whole body 125 mrem; extremities 1875 mrem [p91].)",
            "What is the full scale of a direct reading pocket dosimeter? (Answer: Typically 200 milliroentgens [p92].)",
            "What is the acceptable drift of a pocket dosimeter? (Answer: Not more than 2 percent of full scale in 24 hours [p92].)",
            "How sensitive is an electronic dosimeter compared with a TLD? (Answer: Five to two hundred times more sensitive [p93].)",
            "Name the six filter areas of a film badge. (Answer: Open, aluminium, cadmium, cuprous, cupric, lead [p94].)",
            "What does an open part four times darker than under tin indicate? (Answer: Low energy X-rays [p94].)",
            "What is the accuracy of a film badge? (Answer: Only 10 to 50 percent [p94].)",
            "Describe the TLD badge used in India. (Answer: Nickel plated aluminium card with three CaSO4 Teflon disks under open, copper and aluminium filters [p95].)",
            "To what temperature is a TLD heated for reading? (Answer: 200-300 degrees C [p95].)",
            "What are the parts of a TLD reader? (Answer: Heater, photomultiplier tube and electronic system [p95].)",
            "What is fading in a TLD? (Answer: Loss of signal from shallow traps during storage, mostly in the first 24 hours [p96].)",
            "What is the main disadvantage of a TLD? (Answer: Readout is destructive, giving no permanent record [p96].)"
        ]
    }
]
