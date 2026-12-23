# -*- coding: utf-8 -*-
"""
Oral Medicine and Radiology Pro - Part B: Radiology
DMR Reference Chapter 18: Radiographic Prescription, Quality Control and Infection Control (PDF pages 363-369)

1. Prescribing a Dental Radiograph: Importance, Examinations, Responsibilities and Goals
2. Quality Assurance: Tests for X-ray Machines, Films, Screens and Darkroom
3. Quality Control of Processing, Quality Administration and the Dosimetry Report
4. Infection Control in Dental Radiography
5. Film Handling during Processing with and without Barrier Envelopes
6. Legal Issues in Dental Radiography

General infection control in dental practice is covered in the Oral Medicine part of the portal (TOM Reference Chapter 3).
"""

CHAPTERS = [
    {
        "id": "rad_r18_prescription",
        "title": "Radiographic Prescription: Importance of Dental Radiographs, Common Examinations, Responsibilities and Professional Goals",
        "badge": "15-Mark Essay Model",
        "category": "Radiology: Films and Processing",
        "reading_time": "7 min read",
        "key_points": [
            "Radiographs identify conditions that would otherwise go undetected (DMR Reference, p363).",
            "The benefit of disease recognition far outweighs the risk of small doses (p363).",
            "Relative exposure: periapical 1, occlusal 2.5, panoramic 1-2, full mouth 14-17, skull 30, CT head 25-800 (p363).",
            "MRI has broad coverage and no relative exposure value (p363).",
            "D-speed film more than doubles the intraoral values compared with F-speed (p363).",
            "Round collimation raises periapical values 2.5 times compared with rectangular (p363).",
            "Six professional goals begin with patient protection (p364)."
        ],
        "clinical_pearl": "Choose the examination by the question asked: caries and bone level need high resolution intraoral films; unerupted teeth or jaw lesions need broad coverage from a panoramic view.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Discuss the importance of prescribing dental radiographs and compare the common dental radiographic examinations.
* **Short Notes (5 Marks each):** (a) Responsibilities of the dental professional in radiography; (b) Professional goals in dental radiography; (c) Relative exposure of dental radiographs.
* **Brief Answers (2 Marks each):** (1) Two reasons for taking dental radiographs; (2) Which intraoral view shows expansion of the jaw; (3) Effect of round collimation on exposure.

### Formal Verbatim Text *(DMR Reference)*
> **Benefit and risk:** "The benefit of the disease recognition far out weighs the risk of small doses of radiation." *(p363)*

> **Primary use:** "The primary use is to help in the detection of diseases, lesions and conditions of the teeth and bones." *(p363)*"""
            },
            {
                "title": "2. Why Dental Radiographs Are Essential",
                "content": """### Reasons *(DMR Reference, p363)*
1. **Diagnosis:** to identify conditions which would otherwise go **undetected**.
2. **Primary use:** detection of diseases, lesions and conditions of the teeth and bones.
3. The **benefit** of disease recognition far outweighs the risk of small doses.
4. Many diseases with **no clinical signs or symptoms** may be detected.

The dentist must have sufficient knowledge and technical skill to take a radiograph."""
            },
            {
                "title": "3. Common Examinations and Their Properties (Table 18.1)",
                "content": """### Intraoral *(DMR Reference, p363)*
| Examination | Coverage | Resolution | Relative exposure | Detectable disease |
| :--- | :--- | :--- | :--- | :--- |
| **Periapical** | Limited | High | **1** | Caries, periodontal disease, occult disease |
| **Bitewings** | Limited | High | **10** (as printed) | Caries, periodontal bone level |
| **Full mouth periapical** | Limited | High | **14-17** | Caries, periodontal disease, dental anomalies, occult disease |
| **Occlusal** | Moderate | High | **2.5** | Dental anomalies, occult disease, salivary stones, expansion of jaw |

### Extraoral *(p363)*
| Examination | Coverage | Resolution | Relative exposure | Detectable disease |
| :--- | :--- | :--- | :--- | :--- |
| **Panoramic** | Broad | Moderate | **1-2** | Dental anomalies, occult disease, extensive caries, periodontal and periapical disease, TMJ |
| **Conventional tomography, per slice** | Moderate | Moderate | **0.2-0.6** | TMJ, implant site assessment |
| **CT, head** | Broad | High | **25-800** | Extent of craniofacial pathology, fracture, implants |
| **MRI** | Broad | Moderate | None given | Soft tissue disease, TMJ |
| **Skull** | Broad | Moderate | **30** | Fracture, anatomic relation, jaw pathology |

**Basis of the values:** F-speed film; rectangular collimation for periapical films, round for bitewings and occlusal views; rare-earth screens for panoramic. With **D-speed film** the intraoral values are **more than doubled**. With **round collimation** the periapical values increase by **2.5 times**."""
            },
            {
                "title": "4. Responsibilities and Goals",
                "content": """### Responsibilities of the Dental Professional *(DMR Reference, p363-364)*
1. Positioning, exposure and processing of films.
2. Mounting and identification of radiographs.
3. Educating patients about dental radiographs.
4. Maintenance of darkroom facilities and processing equipment.
5. Implementing and monitoring **quality control** procedures.
6. Ordering X-ray equipment and supplies.

### Professional Goals *(p364)*
1. Patient protection.
2. Operator protection.
3. Patient education.
4. Operator competence.
5. Operator efficiency.
6. Production of high quality radiographs."""
            },
            {
                "title": "5. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Benefit far outweighs risk** (p363).
* **Periapical is the unit of exposure: 1** (p363).
* **CT head 25-800** (p363).
* **Occlusal: salivary stones and jaw expansion** (p363).

**Must-draw:** a ladder of relative exposure from a tomographic slice to CT of the head. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Periapical versus Panoramic (DMR p363)",
                "headers": ["Feature", "Periapical", "Panoramic"],
                "rows": [
                    ["Coverage", "Limited", "Broad"],
                    ["Resolution", "High", "Moderate"],
                    ["Relative exposure", "1", "1-2"],
                    ["Caries", "Yes", "Extensive caries only"],
                    ["TMJ", "Not listed", "Listed"]
                ]
            }
        ],
        "must_draw": "Ladder of relative exposure: tomographic slice, periapical, panoramic, occlusal, full mouth, skull, CT head.",
        "viva_questions": [
            "Why are dental radiographs essential? (Answer: They identify conditions that would otherwise go undetected [p363].)",
            "Does the benefit outweigh the risk? (Answer: Yes, far more than the risk of small doses [p363].)",
            "Relative exposure of a full mouth series? (Answer: 14-17 times a periapical film [p363].)",
            "Relative exposure of a panoramic view? (Answer: 1-2 [p363].)",
            "Relative exposure of CT of the head? (Answer: 25-800 [p363].)",
            "Which view shows salivary stones and expansion of the jaw? (Answer: Occlusal [p363].)",
            "Which films show the periodontal bone level? (Answer: Bitewings [p363].)",
            "Which examination is listed for implant site assessment? (Answer: Conventional tomography; CT also lists implants [p363].)",
            "Effect of D-speed film on dose? (Answer: Intraoral values more than double compared with F-speed [p363].)",
            "Effect of round collimation? (Answer: Periapical values rise 2.5 times [p363].)",
            "Three responsibilities of the dental professional? (Answer: Exposure and processing, mounting and identification, patient education [p363].)",
            "First professional goal? (Answer: Patient protection [p364].)",
            "List the six goals. (Answer: Patient protection, operator protection, patient education, operator competence, operator efficiency, high quality radiographs [p364].)"
        ]
    },
    {
        "id": "rad_r18_quality_control_tests",
        "title": "Quality Assurance and Quality Control Tests: X-ray Machines, Fresh Film Test, Screens and Cassettes, and Darkroom Lighting (Coin Test)",
        "badge": "15-Mark Essay Model",
        "category": "Radiology: Films and Processing",
        "reading_time": "8 min read",
        "key_points": [
            "Quality assurance = quality control tests plus quality administration procedures (DMR Reference, p364).",
            "X-ray machines are tested yearly (p364).",
            "Seven machine tests: output, focal spot, collimation, half value layer, timer, milliamperage, kilovoltage (p364).",
            "Fresh film test each time a new box is opened: clear with a slight blue tint = fresh (p364).",
            "Cassettes: closure, light leaks, warping, film screen contact (p364).",
            "Darkroom: light leak test and safelighting test, every six months (p364-365).",
            "Coin test: outline of the coin visible = safelight not safe (p365)."
        ],
        "clinical_pearl": "If every film from the clinic looks foggy, do two quick tests before blaming the machine: the fresh film test for the box, and the coin test for the safelight.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** What is quality assurance in dental radiography? Describe the quality control tests.
* **Short Notes (5 Marks each):** (a) Quality control tests for X-ray machines; (b) Fresh film test; (c) Coin test; (d) Tests for screens and cassettes.
* **Brief Answers (2 Marks each):** (1) Define quality control tests; (2) How often is an X-ray machine tested; (3) Appearance of a fresh film; (4) What does a coin outline mean.

### Formal Verbatim Text *(DMR Reference)*
> **Quality assurance:** "A quality assurance plan ensures the production of high quality radiographs and includes both quality control tests and quality administration procedures." *(p364)*

> **Quality control tests:** "Quality control tests are tests that are used to monitor dental X-ray equipment, supplies, and film processing." *(p364)*"""
            },
            {
                "title": "2. X-ray Machines",
                "content": """### What Is Looked For *(DMR Reference, p364)*
Minor malfunctions, output variations, collimation problems, tube head drift, timing errors, and inaccurate kilovoltage and milliamperage readings. **Frequency: yearly.**

### Quality Control Tests (Table 18.2) *(p364)*
1. X-ray **output**.
2. **Focal spot** size test.
3. **Collimation**-beam alignment test.
4. **Half value layer (HVL)** test.
5. **Timer** test.
6. **Milliamperage** test.
7. **Kilovoltage** test.

### Two Tests Illustrated *(Figs 18.1 and 18.2, p364)*
* **Output meter:** the aiming cylinder is centered on top of the device and an exposure made; the display gives the output in **Roentgens**.
* **Collimator alignment:** films are arranged in a **cross pattern**, the aiming cylinder is centered, the periphery marked with needles, and an exposure made. A dark exposed area **just inside the holes on all films** means good alignment."""
            },
            {
                "title": "3. X-ray Films: Fresh Film Test",
                "content": """### Fresh Film Test (Table 18.3) *(DMR Reference, p364)*
**When:** each time a new box of film is opened.
1. Take an **unexposed** film from the newly opened box.
2. Process it in **newly prepared** solutions.
3. View it.

| Result | Appearance | Meaning |
| :--- | :--- | :--- |
| **Fresh film** | Clear with a **slight blue tint** | Properly stored and protected |
| **Fogged film** | Fogged | Expired, improperly stored and/or exposed to radiation |"""
            },
            {
                "title": "4. Screens, Cassettes and Darkroom",
                "content": """### Screens and Cassettes *(DMR Reference, p364)*
* Examine **periodically** for adequate closure, **light leaks** and **warping**.
* **Film screen contact test** on a regular basis.

### Darkroom Lighting *(p364-365)*
* **Light leak test:** the darkroom for leaks.
* **Safelighting test:** proper use of safelights.
* **Frequency:** every **six months**.

### Coin Test *(Fig. 18.3, p365)*
1. Place a coin on an **unexposed film** under the safelight.
2. Develop the film.
3. If the **outline of the coin** is seen, the safelight intensity is **too great and not safe**."""
            },
            {
                "title": "5. Schedule of Tests",
                "content": """### Frequency *(DMR Reference, p364-365)*
| Item | Test | How often |
| :--- | :--- | :--- |
| X-ray machine | Seven tests of Table 18.2 | **Yearly** |
| X-ray film | Fresh film test | **Each new box** |
| Cassettes and screens | Closure, leaks, warping; film screen contact | Periodically; regular basis |
| Darkroom | Light leak and safelighting tests | **Every six months** |
| Processing equipment | Temperatures; test films | **Daily** |
| Processing solutions | Developer strength; clearing test for fixer | **Daily** |"""
            },
            {
                "title": "6. High-Yield Viva Pearls & Must-Draw",
                "content": """* **QA = QC tests + administration** (p364).
* **Machine yearly, darkroom six monthly, solutions daily** (p364-365).
* **Slight blue tint = fresh** (p364).
* **Coin seen = unsafe light** (p365).

**Must-draw:** the coin test in two steps with safe and unsafe results, beside the schedule of tests. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Fresh versus Fogged Film (DMR p364)",
                "headers": ["Feature", "Fresh", "Fogged"],
                "rows": [
                    ["Processed film", "Clear, slight blue tint", "Fogged"],
                    ["Cause", "Properly stored and protected", "Expired, badly stored or exposed to radiation"]
                ]
            },
            {
                "title": "Quality Control Tests versus Quality Administration (DMR p364-365)",
                "headers": ["Feature", "Quality control tests", "Quality administration"],
                "rows": [
                    ["What", "Technical tests", "Planning and record keeping"],
                    ["Examples", "Output, fresh film, coin and clearing tests", "Written plan, duties, schedule, logs, training"]
                ]
            }
        ],
        "must_draw": "Coin test for safelighting with safe and unsafe results, and a timetable of quality control tests.",
        "viva_questions": [
            "What does a quality assurance plan include? (Answer: Quality control tests and quality administration procedures [p364].)",
            "What do quality control tests monitor? (Answer: X-ray equipment, supplies and film processing [p364].)",
            "How often are X-ray machines tested? (Answer: Yearly [p364].)",
            "Name the seven tests of an X-ray machine. (Answer: Output, focal spot size, collimation-beam alignment, half value layer, timer, milliamperage, kilovoltage [p364].)",
            "When is the fresh film test done? (Answer: Each time a new box of film is opened [p364].)",
            "How does a fresh film look after processing? (Answer: Clear with a slight blue tint [p364].)",
            "What does a fogged film mean? (Answer: Expired, improperly stored or exposed to radiation [p364].)",
            "What is checked in a cassette? (Answer: Closure, light leaks and warping, and film screen contact [p364].)",
            "Two tests for the darkroom? (Answer: Light leak test and safelighting test [p364].)",
            "How often are darkroom tests done? (Answer: Every six months [p365].)",
            "What is the coin test? (Answer: A coin on an unexposed film under the safelight; a visible outline means the light is too strong [p365].)",
            "How is collimator alignment checked? (Answer: Films in a cross pattern, aiming cylinder centered and its edge marked with needles, then exposed [p364].)",
            "Unit shown by the output meter? (Answer: Roentgens [p364].)"
        ]
    },
    {
        "id": "rad_r18_processing_quality_admin",
        "title": "Quality Control of Film Processing (Reference and Stepwedge Radiographs, Clearing Test), Quality Administration and the Radiation Dosimetry Report",
        "badge": "15-Mark Essay Model",
        "category": "Radiology: Films and Processing",
        "reading_time": "8 min read",
        "key_points": [
            "Processing equipment and solutions are monitored daily (DMR Reference, p365).",
            "Developer strength: reference radiograph, step wedge radiographs or a normalizing device (p365).",
            "Fixer: clearing test (p365).",
            "Day 1: 20 stepwedge films are exposed and one is processed as the standard (p365).",
            "Replace solutions if stepwedge densities differ by more than two steps (p365).",
            "Quality administration: plan, duties, schedule, logs, evaluation, in service training (p365).",
            "The dentist is finally responsible for quality, whoever processes the film (p365)."
        ],
        "clinical_pearl": "Hang the day 1 stepwedge film beside the viewer. One film a day, compared in seconds, tells you when to change the developer before patient films start coming out pale.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Describe the quality control of film processing and the quality administration procedures in a dental office.
* **Short Notes (5 Marks each):** (a) Stepwedge radiograph; (b) Reference radiograph; (c) Quality administration procedures; (d) Radiation dosimetry report.
* **Brief Answers (2 Marks each):** (1) How is developer strength tested; (2) What is the clearing test; (3) When are processing solutions replaced; (4) Who is responsible for the quality assurance plan.

### Formal Verbatim Text *(DMR Reference)*
> **Final responsibility:** "The dentist is finally responsible for the overall quality assurance plan, and the diagnostic quality of all radiographs, regardless of who exposes and processes the film" *(p365)*"""
            },
            {
                "title": "2. Processing Equipment and Solutions",
                "content": """### Processing Equipment *(DMR Reference, p365)*
| Method | Daily check |
| :--- | :--- |
| **Manual** | Accurate **thermometer and timer**; temperatures of the water bath, developer and fixer |
| **Automatic** | **Test films** to check the functioning of the processor |

### Processing Solutions *(p365)*
* **Developer strength:** reference radiograph, step wedge radiographs or a normalizing device.
* **Fixer:** **clearing test**.
* Performed **daily**."""
            },
            {
                "title": "3. Reference and Stepwedge Radiographs (Table 18.4)",
                "content": """### Day by Day *(DMR Reference, p365)*
| Day | Solutions | Reference radiograph | Stepwedge radiograph |
| :--- | :--- | :--- | :--- |
| **1** | Fresh, full strength | Expose with correct factors and process one film: this is the reference | Expose **20** stepwedge films; process **one**: this is the standard |
| **2, 3 and so on** | Weaken with time and use | Expose and process one film; compare with the reference | Process one of the previously exposed films; compare with the standard |
| **Densities match** | | Continue processing | Continue processing |
| **Densities do not match** | Exhausted | **Replace** solutions | Replace if they differ by **more than two steps** |

Both day 1 films demonstrate **optimum film contrast and density**."""
            },
            {
                "title": "4. Quality Administration Procedures",
                "content": """### Components *(DMR Reference, p365)*
1. Description of the **quality assurance plan**.
2. **Assignment of duties.**
3. **Monitoring schedule.**
4. **Record keeping logs.**
5. Plan for **evaluation and revision**.
6. **In service training.**

The **dentist** is finally responsible for the plan and for the diagnostic quality of all radiographs."""
            },
            {
                "title": "5. Radiation Dosimetry Report (Table 18.5)",
                "content": """### What the Sample Report Shows *(DMR Reference, p366)*
The report gives totals for the calendar quarter, year to date, and permanent or lifetime exposure.

| Part of the report | Meaning in the sample |
| :--- | :--- |
| **Participant** | Number, name, identity number, birth date, sex |
| **Dosimeter and use** | Whole body, collar, waist, right finger; control badges |
| **Dose equivalent (mrem)** | **Deep (DDE), eye (LDE) and shallow (SDE)**, each for the monitoring period, year to date and lifetime |
| **M** | Minimal reporting |
| **Other entries** | Radiation quality, assigned or calculated dose, absent badge, records for the year, inception date |

The names and doses in the sample are not reproduced here."""
            },
            {
                "title": "6. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Developer: stepwedge; fixer: clearing test** (p365).
* **More than two steps = change the solutions** (p365).
* **20 films on day 1** (p365).
* **Dentist carries final responsibility** (p365).

**Must-draw:** a stepwedge film of day 1 beside a matching film and a film two or more steps lighter. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Reference versus Stepwedge Radiograph (DMR p365)",
                "headers": ["Feature", "Reference radiograph", "Stepwedge radiograph"],
                "rows": [
                    ["Day 1", "One film exposed and processed", "20 films exposed, one processed"],
                    ["Every later day", "A new film exposed and processed", "One stored exposed film processed"],
                    ["Name of the day 1 film", "Reference", "Standard"],
                    ["When to replace solutions", "Densities do not match", "Difference of more than two steps"]
                ]
            }
        ],
        "must_draw": "Stepwedge strips: day 1 standard, a later matching strip, and a strip more than two steps lighter that calls for new solutions.",
        "viva_questions": [
            "How often is processing equipment checked? (Answer: Daily [p365].)",
            "What must be accurate in manual processing? (Answer: Thermometer and timer [p365].)",
            "How is an automatic processor checked? (Answer: With test films [p365].)",
            "Three ways to monitor developer strength? (Answer: Reference radiograph, step wedge radiographs, normalizing device [p365].)",
            "How is the fixer checked? (Answer: By a clearing test [p365].)",
            "How many stepwedge films are exposed on day 1? (Answer: 20 [p365].)",
            "What is the standard radiograph? (Answer: The stepwedge film processed on day 1 [p365].)",
            "When are solutions replaced by the stepwedge method? (Answer: When densities differ by more than two steps [p365].)",
            "Why do solutions weaken? (Answer: With time and use [p365].)",
            "List four quality administration procedures. (Answer: Written plan, assignment of duties, monitoring schedule, record keeping logs [p365].)",
            "Who is finally responsible for film quality? (Answer: The dentist [p365].)",
            "What totals does a dosimetry report show? (Answer: Calendar quarter, year to date and lifetime exposure [p366].)",
            "Three dose equivalents reported? (Answer: Deep, eye and shallow [p366].)"
        ]
    },
    {
        "id": "rad_r18_infection_control_exposure",
        "title": "Infection Control in Dental Radiography: Routes of Transmission, Recommended Practices, and Checklist Before, During and After Exposure",
        "badge": "15-Mark Essay Model",
        "category": "Radiology: Films and Processing",
        "reading_time": "9 min read",
        "key_points": [
            "Primary purpose: to prevent the transmission of infectious diseases (DMR Reference, p367).",
            "Three routes: direct contact, indirect contact, airborne spatter or aerosol (p367).",
            "Three conditions: susceptible host, sufficient pathogen, portal of entry (p367).",
            "Same procedures for every patient; no exceptions and no extra precautions for select patients (p367).",
            "Cover or disinfect machine, chair, work area and lead apron (p367).",
            "Adjust the chair and place the apron before gloving (p367).",
            "Dry each exposed film with a paper towel and drop it into a disposable container (p367)."
        ],
        "clinical_pearl": "Do everything that needs clean hands first: chair, head rest, lead apron. After gloving, touch only covered surfaces, the film and the patient's mouth.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Describe infection control in dental radiography before, during and after exposure.
* **Short Notes (5 Marks each):** (a) Routes of disease transmission in dentistry; (b) Recommended infection control practices; (c) Preparation of the treatment area for radiography; (d) Handling of film holding devices.
* **Brief Answers (2 Marks each):** (1) Conditions needed for infection; (2) Purpose of infection control; (3) What is done after glove removal; (4) Who published the guidelines.

### Formal Verbatim Text *(DMR Reference)*
> **Purpose:** "The primary purpose of infection control procedures is to prevent the transmission of infectious diseases." *(p367)*

> **Same for all patients:** "The same infection control procedures must be used for each patient. There are no exceptions, and no extra precautions should be used on any select patients" *(p367)*"""
            },
            {
                "title": "2. How Infection Spreads",
                "content": """### Routes in Dentistry *(DMR Reference, p367)*
1. **Direct contact** with pathogens in saliva, blood, respiratory secretions or lesions.
2. **Indirect contact** with contaminated objects or instruments.
3. Direct contact with **airborne contaminants** in spatter or aerosols of oral and respiratory fluids.

### Three Conditions Needed *(p367)*
1. A **susceptible host**.
2. A **pathogen** with sufficient infectivity and numbers.
3. A **portal of entry**."""
            },
            {
                "title": "3. Recommended Infection Control Practices (Table 18.6)",
                "content": """### CDC Guidelines *(DMR Reference, p367)*
The Center for Disease Control and Prevention published **"Recommended Infection Control Practices for Dentistry"**. They apply to all settings in which dental treatment is provided.
1. **Vaccination** of dental professionals.
2. Protective attire and **barrier techniques**.
3. **Handwashing** and care of hands.
4. Proper use and care of **sharp instruments and needles**.
5. **Sterilization or disinfection** of instruments.
6. Cleaning and disinfection of the dental unit and environmental surfaces.
7. Disinfection of the **dental laboratory**.
8. Use and care of handpiece, anti-retraction valves and other intraoral devices attached to air and water lines.
9. **Single use** of disposable instruments.
10. Proper handling of **biopsy specimens**.
11. Proper use of **extracted teeth** in educational settings.
12. Proper disposal of **waste** materials.
13. Implementation of recommendations."""
            },
            {
                "title": "4. Checklist for Dental Radiography (Table 18.7)",
                "content": """### Before Exposure *(DMR Reference, p367)*
| Step | Items |
| :--- | :--- |
| **Treatment area:** cover or disinfect | X-ray machine, dental chair, work area, lead apron |
| **Supplies:** ready before seating the patient | Film, film-holding device, cotton rolls, paper towel, disposable container |
| **Patient preparation:** before wearing gloves | Adjust chair and head rest; place lead apron; remove objects |
| **Radiographer:** before exposure | Wash hands; put on gloves; prepare film holding devices |

### During Exposure *(p367)*
* **Film:** after exposure, **dry with a paper towel** and place in the **disposable container**.
* **Film holding device:** transfer from work area to mouth and back to the work area; **never place on an uncovered countertop**.

### After Exposure *(p367)*
* **Before glove removal:** dispose of all contaminated items; place film holding devices in the area designated for contaminated items.
* **After glove removal:** **wash hands**; remove the lead apron."""
            },
            {
                "title": "5. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Host + pathogen + portal of entry** (p367).
* **Same procedure for every patient** (p367).
* **Apron on before gloves, off after washing hands** (p367).
* **Dry the film, drop it in the container** (p367).

**Must-draw:** a three column checklist: before, during, after exposure. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Direct versus Indirect versus Airborne Transmission (DMR p367)",
                "headers": ["Route", "Source"],
                "rows": [
                    ["Direct contact", "Saliva, blood, respiratory secretions, lesions"],
                    ["Indirect contact", "Contaminated objects or instruments"],
                    ["Airborne", "Spatter or aerosols of oral and respiratory fluids"]
                ]
            },
            {
                "title": "Tasks Without Gloves versus With Gloves (DMR p367)",
                "headers": ["Without gloves", "With gloves"],
                "rows": [
                    ["Adjust chair and head rest", "Place and remove film and holder"],
                    ["Place lead apron", "Dry film with a paper towel"],
                    ["Wash hands and remove the apron at the end", "Dispose of contaminated items"]
                ]
            }
        ],
        "must_draw": "Three column infection control checklist for dental radiography: before, during and following exposure.",
        "viva_questions": [
            "Primary purpose of infection control? (Answer: To prevent the transmission of infectious diseases [p367].)",
            "Three routes of transmission in dentistry? (Answer: Direct contact, indirect contact, airborne spatter or aerosols [p367].)",
            "Three conditions for infection? (Answer: Susceptible host, sufficient pathogen, portal of entry [p367].)",
            "Who issued the guidelines? (Answer: The Center for Disease Control and Prevention [p367].)",
            "Should extra precautions be used for some patients? (Answer: No, the same procedures are used for each patient [p367].)",
            "Which surfaces are covered or disinfected? (Answer: X-ray machine, chair, work area and lead apron [p367].)",
            "What is done before wearing gloves? (Answer: Adjust the chair and head rest, place the lead apron, remove objects [p367].)",
            "What is done with a film after exposure? (Answer: Dry it with a paper towel and place it in a disposable container [p367].)",
            "Where should a film holder never be placed? (Answer: On an uncovered countertop [p367].)",
            "What is done before glove removal? (Answer: Dispose of contaminated items and place film holders in the contaminated area [p367].)",
            "What is done after glove removal? (Answer: Wash hands, then remove the lead apron [p367].)",
            "First recommended practice in the list? (Answer: Vaccination of dental professionals [p367].)",
            "Name five supplies to prepare. (Answer: Film, film-holding device, cotton rolls, paper towel, disposable container [p367].)"
        ]
    },
    {
        "id": "rad_r18_film_handling_barrier",
        "title": "Film Handling during Processing: With and Without Barrier Envelopes",
        "badge": "Short Note Model",
        "category": "Radiology: Films and Processing",
        "reading_time": "5 min read",
        "key_points": [
            "A barrier envelope is a commercial protective cover for dental film (DMR Reference, p368).",
            "With barrier: open envelopes with gloves in light, then remove gloves, then lights off (p368).",
            "Without barrier: lights off first, open packets with gloves, then remove gloves and process (p368).",
            "In both, the film drops on a paper towel and is never touched with gloved hands (p368).",
            "Lead foil is rotated away from the black paper and discarded (p368).",
            "Processed films go in a mount, cup or envelope labeled with the patient's name (p368)."
        ],
        "clinical_pearl": "One rule covers both methods: gloves touch the wrapper, clean hands touch the film.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Describe the infection control protocol for handling and processing dental films.
* **Short Notes (5 Marks each):** (a) Barrier envelopes; (b) Opening a contaminated film packet; (c) Film handling in the darkroom.
* **Brief Answers (2 Marks each):** (1) What is a barrier envelope; (2) When are the darkroom lights turned off with barrier envelopes; (3) What is done with the lead foil.

### Formal Verbatim Text *(DMR Reference)*
> **Rule for gloves:** "Do not touch film with gloved hands." *(p368)*

> **Collecting films:** "Label a film mount, paper cup, or envelope with the patient's name and use it to collect the processed films." *(p368)*"""
            },
            {
                "title": "2. Steps Compared (Table 18.8)",
                "content": """### Checklist *(DMR Reference, p368)*
| Step | With barrier envelopes | Without barrier envelopes |
| :--- | :--- | :--- |
| **1** | Disposable towel on the darkroom work surface | Disposable towel on the darkroom work surface |
| **2** | Place container with the towel | Container with contaminated films next to the towel |
| **3** | Put on gloves | Put on gloves |
| **4** | Take one contaminated film out | **Turn out the lights and secure the door** |
| **5** | **Tear open the barrier envelope** | Take one contaminated film out |
| **6** | Let the film drop on the paper towel | Open the film tab; slide out lead foil backing and black paper |
| **7** | Do not touch the film with gloved hands | Rotate the foil away from the black paper and discard |
| **8** | Dispose of the envelope | Without touching the film, open the black paper wrapping |
| **9** | After all are open, dispose of the container | Let the film drop on the paper towel; do not touch it with gloved hands |
| **10** | **Remove gloves and wash hands** | Discard the black paper wrapping |
| **11** | **Turn off the lights and secure the door** | **Remove gloves and wash hands** |
| **12** | Unwrap and process films | Process films |
| **13** | Collect in a labeled mount, cup or envelope | Collect in a labeled mount, cup or envelope |"""
            },
            {
                "title": "3. Figures Explained",
                "content": """### What the Figures Show *(DMR Reference, p368-369)*
* **Barrier envelopes (Fig. 18.4):** packaging, insertion of the film, protected and unprotected film, bitewing and periapical use, removal of the packet without contamination, uncontaminated film ready for processing.
* **Without a barrier (Fig. 18.5, size 2 packet):** open the tab and slide out the lead foil and black interleaf paper; rotate the foil away and discard; open the paper; let the film fall into a **clean cup**."""
            },
            {
                "title": "4. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Barrier: gloves off, then lights off** (p368).
* **No barrier: lights off, then gloves off** (p368).
* **Film drops; it is never handled with gloves** (p368).

**Must-draw:** two parallel flow charts of film handling, with the point at which lights go off and gloves come off marked. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "With versus Without Barrier Envelopes (DMR p368)",
                "headers": ["Feature", "With barrier", "Without barrier"],
                "rows": [
                    ["Opening of the cover", "In room light", "In the dark"],
                    ["Gloves come off", "Before the film packet is unwrapped", "After the film packet is unwrapped"],
                    ["Lights off", "After hand washing", "Before opening the first packet"],
                    ["Film packet surface", "Uncontaminated", "Contaminated"]
                ]
            }
        ],
        "must_draw": "Parallel flow charts of film handling with and without barrier envelopes, marking lights off and gloves off.",
        "viva_questions": [
            "What is a barrier envelope? (Answer: A commercial protective envelope into which the dental film is inserted [p368].)",
            "What is placed on the darkroom work surface? (Answer: A disposable towel [p368].)",
            "With barrier envelopes, when do the lights go off? (Answer: After gloves are removed and hands washed [p368].)",
            "Without barriers, when do the lights go off? (Answer: After gloving and before opening the first packet [p368].)",
            "Why is the film dropped on a towel? (Answer: So that gloved hands never touch it [p368].)",
            "What is done with the lead foil? (Answer: Rotated away from the black paper and discarded [p368].)",
            "What is done with the barrier envelope? (Answer: Disposed of after the film has dropped out [p368].)",
            "When are films processed without barriers? (Answer: After gloves are removed and hands washed [p368].)",
            "How are processed films collected? (Answer: In a mount, paper cup or envelope labeled with the patient's name [p368].)",
            "Can the film fall into a cup? (Answer: Yes, a clean cup is shown [p369].)",
            "Which layer lies next to the lead foil in the packet? (Answer: Black paper [p368].)",
            "Which method leaves the film packet uncontaminated? (Answer: With barrier envelopes [p368].)"
        ]
    },
    {
        "id": "rad_r18_legal_issues",
        "title": "Legal Issues in Dental Radiography: Responsibility, Informed Consent, Records, Ownership and Refusal",
        "badge": "Short Note Model",
        "category": "Radiology: Films and Processing",
        "reading_time": "4 min read",
        "key_points": [
            "The dentist is responsible for prescribing, interpreting, exposing and processing radiographs (DMR Reference, p369).",
            "Informed consent is obtained before exposure (p369).",
            "Record: consent, number and type of films, rationale, interpretation (p369).",
            "The radiograph is legally the property of the dentist (p369).",
            "The patient has reasonable access to the radiographs (p369).",
            "Refusal: in most cases the dentist cannot treat; no signed document removes liability (p369)."
        ],
        "clinical_pearl": "If a patient refuses radiographs, explain and record the discussion. A signed refusal does not protect the dentist who treats without the diagnosis.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Discuss the legal aspects of dental radiography.
* **Short Notes (5 Marks each):** (a) Informed consent in radiography; (b) Ownership of dental radiographs; (c) Patient refusal of radiographs.
* **Brief Answers (2 Marks each):** (1) Who owns the radiograph; (2) What must be recorded after exposure; (3) Is a signed refusal valid.

### Formal Verbatim Text *(DMR Reference)*
> **Ownership:** "Legally the dental radiograph is the property of the dentist. The patient, however, does have reasonable access to the dental radiographs." *(p369)*

> **Refusal:** "No document can be signed that releases the dentist from liability." *(p369)*"""
            },
            {
                "title": "2. Responsibilities of the Dentist",
                "content": """### The Dentist Is Responsible For *(DMR Reference, p369)*
1. **Prescribing and interpreting** dental radiographs.
2. **Exposure and processing** of the radiographs.
3. Disclosing requisite information and obtaining **informed consent before exposing**.
4. **Documentation** in the dental record."""
            },
            {
                "title": "3. Records, Ownership and Refusal",
                "content": """### The Dental Record Must Include *(DMR Reference, p369)*
* Documentation of **informed consent**.
* **Number and type** of films.
* **Rationale** of exposure.
* **Interpretation.**

### Ownership *(p369)*
The radiograph is legally the **property of the dentist**; the patient has **reasonable access**.

### Refusal *(p369)*
* In most cases the dentist **cannot treat** a patient who refuses radiographs, because diagnosis and treatment are compromised.
* **No document** can be signed that releases the dentist from liability.

**Related point:** the digital image can be manipulated, so its use as evidence is debatable *(p360)*."""
            },
            {
                "title": "4. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Consent first, then exposure** (p369).
* **Dentist owns; patient has access** (p369).
* **Refusal: no paper removes liability** (p369).

**Must-draw:** flow chart from prescription through consent, exposure, interpretation and record, with the refusal branch. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Rights of the Dentist versus the Patient (DMR p369)",
                "headers": ["Point", "Dentist", "Patient"],
                "rows": [
                    ["Radiograph", "Owner", "Reasonable access"],
                    ["Consent", "Must disclose information and obtain it", "Gives or refuses it"],
                    ["Refusal", "Stays liable; usually cannot treat", "Diagnosis and treatment compromised"]
                ]
            }
        ],
        "must_draw": "Flow chart: prescribe, inform, consent, expose, interpret, record; with the refusal branch.",
        "viva_questions": [
            "Who is responsible for prescribing and interpreting radiographs? (Answer: The dentist [p369].)",
            "Who is responsible for exposure and processing? (Answer: The dentist [p369].)",
            "When is informed consent obtained? (Answer: Before exposing the radiographs [p369].)",
            "What must be given before consent? (Answer: The requisite information [p369].)",
            "What must the record contain? (Answer: Consent, number and type of films, rationale and interpretation [p369].)",
            "Who legally owns the radiograph? (Answer: The dentist [p369].)",
            "What right does the patient have? (Answer: Reasonable access [p369].)",
            "Can a patient who refuses radiographs be treated? (Answer: In most cases no, as diagnosis and treatment are compromised [p369].)",
            "Does a signed refusal protect the dentist? (Answer: No, no document releases the dentist from liability [p369].)",
            "Why record the rationale? (Answer: The record must include why the exposure was made [p369].)",
            "Is the assistant liable for a poor film? (Answer: The dentist is finally responsible, regardless of who exposes and processes it [p365].)",
            "Legal doubt with digital radiographs? (Answer: They can be manipulated, so their use as evidence is debatable [p360].)"
        ]
    }
]
