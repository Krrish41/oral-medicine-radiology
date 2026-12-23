# -*- coding: utf-8 -*-
"""
Oral Medicine and Radiology Pro - Part B: Radiology
DMR Reference Chapter 16: Specialized Imaging Techniques (PDF pages 340-351)

1. Scanography and Laser Optical Storage
2. Nuclear Medicine (Radionuclide Imaging)
3. Diagnostic Ultrasound
4. TMJ Arthrography and Arthroscopy
5. Xeroradiography
6. Sialography: Indications, Contraindications and Contrast Media
7. Sialography: Procedure, Projections and Evacuation Phase
"""

CHAPTERS = [
    {
        "id": "rad_r16_scanography",
        "title": "Scanography and Radiographic Image Storage via Laser Optical Technology",
        "badge": "Short Note Model",
        "category": "Radiology: Advanced Imaging",
        "reading_time": "5 min read",
        "key_points": [
            "Scanography: narrowly collimated, fan shaped beam scans the area and projects it onto a moving film (DMR Reference, p340).",
            "Gives higher contrast and greater detail than a standard transmission radiograph (p340).",
            "Soredex Scanora performs both rotational and linear scanography (p340).",
            "Rotational: two to four scanograms from different tube positions, viewed on a stereoscope (p340).",
            "Linear: panoramic radiography that has been straightened out; posteroanterior and lateral scans (p340).",
            "Laser optical disk: laser diode records and plays back radiographs (p351)."
        ],
        "clinical_pearl": "Rotational scanography is the form to name for periodontal disease and periapical lesions; linear scanography is for posteroanterior and lateral views of the whole maxillofacial complex.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Enumerate the specialized imaging techniques used in dentistry and describe any two.
* **Short Notes (5 Marks each):** (a) Scanography; (b) Rotational and linear scanography; (c) Laser optical storage of radiographs.
* **Brief Answers (2 Marks each):** (1) What is a scanogram; (2) Name a unit used for scanography; (3) Two uses of rotational scanography; (4) Advantages of laser optical storage.

### Formal Verbatim Definitions *(DMR Reference)*
> **Scanography:** "This is a technique that uses a narrowly collimated, fan shaped beam of radiation to scan an area of interest, sequentially projecting image data relative to this area onto a moving film" *(p340)*

> **Linear scanography:** "Linear scanography can be thought of as panoramic radiography that has been 'straightened out'." *(p340)*"""
            },
            {
                "title": "2. Techniques",
                "content": """### Principle *(DMR Reference, p340; Fig. 16.1)*
* A **narrowly collimated, fan shaped beam** scans the region while the **film moves**, similar to panoramic radiography.
* Scanographs have **higher contrast and greater details**, and so a better image quality than a standard transmission radiograph.
* The **Soredex Scanora** is a commercially available unit capable of both rotational and linear scanography.

### Two Types *(p340)*
| Type | Movement | Result and use |
| :--- | :--- | :--- |
| **Rotational** | Beam rotates about a **fixed axis** that is predetermined by the area imaged | **Two to four scanograms**, each with the tube in a different position; viewed on the **stereoscope**. Useful in **periodontal disease** and detection of **periapical lesions** |
| **Linear** | X-ray beam and film move in a **linear** fashion | **Posteroanterior and lateral** linear scanning of the maxillofacial complex |"""
            },
            {
                "title": "3. Laser Optical Image Storage",
                "content": """### Laser Optical Disk Technology *(DMR Reference, p351)*
* A **laser diode** is the light source for recording and play back of data.
* Laser optical disk memory can **store, retrieve and display** dental and medical radiographs.

### Advantages *(p351)*
1. Zoom magnification.
2. Brightness and contrast can be adjusted.
3. Image enhancement capability."""
            },
            {
                "title": "4. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Fan beam + moving film = scanography** (p340).
* **Rotational = stereoscope; linear = straightened panoramic** (p340).
* **Laser diode = light source of optical storage** (p351).

**Must-draw:** rotational scanography (beam rotating about a fixed axis) beside linear scanography (beam and film moving in a line). View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Rotational versus Linear Scanography (DMR p340)",
                "headers": ["Feature", "Rotational", "Linear"],
                "rows": [
                    ["Beam", "Rotates about a fixed axis", "Moves in a line with the film"],
                    ["Images", "Two to four scanograms, viewed on the stereoscope", "Posteroanterior or lateral scan"],
                    ["Use", "Periodontal and periapical disease", "Maxillofacial complex"]
                ]
            }
        ],
        "must_draw": "Rotational scanography about a fixed axis and linear scanography with beam and film moving together.",
        "viva_questions": [
            "What is scanography? (Answer: A narrow fan shaped beam scans an area and projects it onto a moving film [p340].)",
            "Which technique is it similar to? (Answer: Panoramic radiography, as the film moves [p340].)",
            "Why is the image better? (Answer: Higher contrast and greater detail than a transmission radiograph [p340].)",
            "Name a commercial unit. (Answer: Soredex Scanora [p340].)",
            "Two types of scanography? (Answer: Rotational and linear [p340].)",
            "How many scanograms does rotational scanography give? (Answer: Two to four [p340].)",
            "How are they viewed? (Answer: On a stereoscope [p340].)",
            "Uses of rotational scanography? (Answer: Periodontal disease and periapical lesions [p340].)",
            "What is linear scanography likened to? (Answer: Panoramic radiography that has been straightened out [p340].)",
            "Which views does linear scanography give? (Answer: Posteroanterior and lateral [p340].)",
            "Light source for laser optical storage? (Answer: A laser diode [p351].)",
            "Three advantages of laser optical storage? (Answer: Zoom magnification, adjustable brightness and contrast, image enhancement [p351].)"
        ]
    },
    {
        "id": "rad_r16_nuclear_medicine",
        "title": "Nuclear Medicine: Radionuclide Imaging, Tracers, Gamma Camera, Bone Scan and Salivary Scan",
        "badge": "15-Mark Essay Model",
        "category": "Radiology: Advanced Imaging",
        "reading_time": "10 min read",
        "key_points": [
            "Functional imaging: the only means of assessing physiologic change that is a direct result of biochemical alteration (DMR Reference, p340).",
            "The patient, rather than the machine, is the source of radiation (p341).",
            "Sensitivity is very great, specificity is very low (p342).",
            "99m Tc-pertechnetate: salivary gland, thyroid, bone, blood, liver, lung and heart (p342).",
            "Scintigraphy: a scintillation crystal fluoresces with gamma rays; photomultiplier tube amplifies (p342).",
            "Bone scan shows altered bone metabolism, not morphology; whole skeleton in one investigation (p342).",
            "Do the salivary scan before the sialogram, because sialography causes a mild inflammation (p342)."
        ],
        "clinical_pearl": "If both a salivary scan and a sialogram are planned, the scan goes first. The inflammation left by sialography raises tracer uptake and gives a false result.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Describe radionuclide imaging and its applications in the maxillofacial region.
* **Short Notes (5 Marks each):** (a) Scintigraphy; (b) Bone scan; (c) Salivary gland scan; (d) Radionuclide tracers; (e) Gamma camera.
* **Brief Answers (2 Marks each):** (1) What are target tissues; (2) Name two radionuclides; (3) Why is a salivary scan done before sialography; (4) Give two disadvantages of radioisotope imaging.

### Formal Verbatim Text *(DMR Reference)*
> **Radionuclide imaging:** "Radionuclide imaging (or functional imaging) provides the only means of assessing physiologic change that is a direct result of biochemical alteration." *(p340)*

> **Radioisotope imaging:** "Radioisotope imaging uses radioactive compounds that have an affinity for particular tissues so called target tissues." *(p340)*

> **Radiotracer method:** "Radionuclide imaging is based on the radiotracer method, which assumes that radioactive atoms or molecules in an organism behave in a manner identical to that of their stable counter parts because they are chemically indistinguishable." *(p342)*

> **Scintigraphy:** "Use of a scintillation crystal for obtaining data for image formation has led to this technique being labeled as scintigraphy." *(p342)*"""
            },
            {
                "title": "2. Principle and Difference from Diagnostic Radiology",
                "content": """### Basis *(DMR Reference, p340-342)*
* Disease can exist with **no specific anatomic changes**; those seen may be later effects of a biochemical process.
* Radioactive compounds are **injected**, concentrate in the **target tissue**, and their emissions are detected and imaged, usually with a **gamma camera**. Function and/or structure is examined under **static and dynamic** conditions.
* Tracers measure tissue function **in vivo** and are an early marker of disease. They are used in quantities well below amounts lethal to cells.

### Compared with Conventional Radiology *(p341-342)*
Both use ionizing radiation (**20 to 510 kilo electron volt**, as printed) and give a film. The major differences are:
1. The **patient**, rather than the machine, is the source of radiation.
2. The detection instrument is different.
3. **Sensitivities are very great.**
4. **Specificities are very low.**"""
            },
            {
                "title": "3. Indications and Tracers",
                "content": """### Indications *(DMR Reference, p341)*
1. Salivary gland functions.
2. **Tumor staging:** sites and extent of **bone metastases**.
3. Evaluation of **bone grafts**.
4. Continued growth in **condylar hyperplasia**.
5. Thyroid.
6. Brain scans and breakdown of the **blood-brain barrier**.

### Radionuclide-label Tracers *(p342)*
| Tracer | Target |
| :--- | :--- |
| **Technetium pertechnetate (99m Tc)** | Salivary gland, thyroid, bone, blood, liver, lung and heart |
| **Iodine (131 I)** | Thyroid |
| **Gallium (67 Ga)** | Tumors and inflammation |
| **Selenium (74 Se)** | No target printed |
| **Krypton (81 Kr)** | Lung |"""
            },
            {
                "title": "4. Instrument: From Gamma Ray to Image",
                "content": """### Steps *(DMR Reference, p342)*
Made possible by the **rectilinear scanner** and the **gamma scintillation camera**.
1. Patient injected with the tracer emits **gamma rays**.
2. A **scintillation crystal** fluoresces on interaction with them.
3. A **photomultiplier tube** detects, magnifies and amplifies the signal.
4. The signal is **digitized**; a computer algorithm produces the image.

**Newer procedures:** Single Photon Emission Computed Tomography (**SPECT**) and Positron Emission Computed Tomography (**PET**)."""
            },
            {
                "title": "5. Bone Scan and Salivary Scan",
                "content": """### Bone Scan *(DMR Reference, p342; Fig. 16.2B)*
* Gives **no information on morphology** of a lesion or adjacent bone.
* Shows **altered bone metabolism** within and around it: a reasonably accurate assessment of **growth and extent of borders**.
* The **entire skeleton** is seen with no additional radiation burden. A positive finding usually leads to conventional radiographs of the area.
* **Example in the book:** a dentigerous cyst with a mural ameloblastoma in a 14 year old: an ill-defined area of **diminished uptake** with a thin border of **increased uptake**, a somewhat typical appearance for a bony cyst.

### Salivary Scan *(p341-342; Fig. 16.2A)*
* A **functional** study; a sialogram is primarily an **anatomic** study. Used together they give more complete information.
* **Do the scan first:** sialography causes a mild diffuse inflammation, which may increase uptake of 99m TcO4 and give spurious results.
* **Example:** a sharply demarcated area of diminished uptake in the left parotid 30 minutes after the tracer proved to be a benign mixed tumor."""
            },
            {
                "title": "6. Advantages and Disadvantages",
                "content": """### Advantages *(DMR Reference, p342)*
1. Target tissue **function** is investigated.
2. All similar target tissue can be examined in one investigation, e.g. the whole skeleton.
3. Computer analysis and enhancement of results is available.

### Disadvantages *(p342)*
1. **Image resolution is poor**; often minimal information on anatomy.
2. Radiation dose to the **whole body** can be relatively high.
3. Images are not usually disease specific.
4. Some investigations take several hours.
5. Facilities are not widely available."""
            },
            {
                "title": "7. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Patient = source of radiation** (p341).
* **High sensitivity, low specificity** (p342).
* **Technetium for salivary gland and bone** (p342).
* **Scan first, sialogram later** (p342).

**Must-draw:** flow chart: tracer injected, target tissue, gamma rays, scintillation crystal, photomultiplier tube, computer image. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Salivary Scan versus Sialogram (DMR p342)",
                "headers": ["Feature", "Salivary scan", "Sialogram"],
                "rows": [
                    ["Study", "Primarily functional", "Primarily anatomic"],
                    ["Agent", "99m Tc-pertechnetate", "Radiopaque contrast medium"],
                    ["Order when both are planned", "First", "Second"]
                ]
            },
            {
                "title": "Radionuclide Imaging versus Conventional Radiology (DMR p341-342)",
                "headers": ["Feature", "Radionuclide imaging", "Conventional radiology"],
                "rows": [
                    ["Source of radiation", "Patient", "Machine"],
                    ["Shows", "Function and biochemical change", "Anatomy, morphology"],
                    ["Sensitivity and specificity", "Very great and very low", "Not rated in the book"]
                ]
            }
        ],
        "must_draw": "Gamma camera pathway: injected tracer in the target tissue, gamma rays, scintillation crystal, photomultiplier tube, computer and image.",
        "viva_questions": [
            "What is radionuclide imaging also called? (Answer: Functional imaging [p340].)",
            "What are target tissues? (Answer: Tissues for which the radioactive compound has an affinity [p340].)",
            "Who is the source of radiation in nuclear medicine? (Answer: The patient [p341].)",
            "Sensitivity and specificity? (Answer: Sensitivity very great, specificity very low [p342].)",
            "Tracer for salivary glands? (Answer: 99m Technetium pertechnetate [p342].)",
            "Tracer for the thyroid? (Answer: Iodine 131, also technetium [p342].)",
            "Use of Gallium 67? (Answer: Tumors and inflammation [p342].)",
            "Use of Krypton 81? (Answer: Lung [p342].)",
            "What does the scintillation crystal do? (Answer: Fluoresces on interaction with gamma rays [p342].)",
            "What does the photomultiplier tube do? (Answer: Detects the fluorescence and amplifies the signal [p342].)",
            "What does a bone scan show? (Answer: Areas of altered bone metabolism, not morphology [p342].)",
            "Use in condylar hyperplasia? (Answer: Assessment of continued growth [p341].)",
            "Why scan before sialography? (Answer: Sialography inflames the gland and increases uptake, giving spurious results [p342].)",
            "Name two newer procedures. (Answer: SPECT and PET [p342].)",
            "Main disadvantage? (Answer: Poor image resolution [p342].)"
        ]
    },
    {
        "id": "rad_r16_diagnostic_ultrasound",
        "title": "Diagnostic Ultrasound: Principle, Transducer, A-scan, B-scan, Continuous Ultrasound and Clinical Applications",
        "badge": "15-Mark Essay Model",
        "category": "Radiology: Advanced Imaging",
        "reading_time": "9 min read",
        "key_points": [
            "Ultrasound has a periodicity greater than 20 kHz; diagnostic range 1 to 20 MHz (DMR Reference, p343).",
            "The greater the difference in acoustic impedance, the greater the sound reflected (p343).",
            "Piezoelectric (quartz) crystal in the transducer is both transmitter and receiver (p343).",
            "A-scan: amplitude spikes; cystic versus solid, and measurements (p343).",
            "B-scan: brightness spots; time position scan and compound B-scan (p343).",
            "Investigation of choice for differentiating solid and cystic lesions (p344).",
            "Limited in the head and neck because sound is absorbed by bone (p344)."
        ],
        "clinical_pearl": "For a parotid or submandibular swelling, ultrasound is a harmless first investigation: it separates a cyst from a solid mass, finds a calculus and guides the biopsy.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Describe the principle, types and clinical applications of diagnostic ultrasound in the head and neck.
* **Short Notes (5 Marks each):** (a) Principle of ultrasonography; (b) A-scan and B-scan; (c) Applications of ultrasound in dentistry; (d) Piezoelectric transducer.
* **Brief Answers (2 Marks each):** (1) Define ultrasound; (2) What is acoustic impedance; (3) What is real time imaging; (4) Why is ultrasound of limited use in the jaws.

### Formal Verbatim Text *(DMR Reference)*
> **Ultrasound:** "By definition, ultrasound has a periodicity greater than 20 kHz." *(p343)*

> **Diagnostic ultrasonography:** "Diagnostic ultrasonography (sonography), the clinical application of ultrasound, uses vibratory frequencies in the range of 1 to 20 MHz." *(p343)*

> **Reflection:** "The greater the difference in acoustic impedance of the tissue, the greater is the sound reflected." *(p343)*

> **Real time imaging:** "Current techniques permit echoes to be processed at a sufficiently rapid rate to allow perception of motion; this is referred to as real time imaging." *(p343)*"""
            },
            {
                "title": "2. Principle and Equipment",
                "content": """### Acoustic Impedance *(DMR Reference, p342-343)*
* Sound passing through a material meets **acoustic impedance**. At a boundary between tissues of different impedance, some sound is **reflected**, some **penetrates** and some is transferred as **vibrational energy**.
* The book gives the acoustic impedance as a product of the tissue's **density and the beam's angle of incidence** (as printed).
* Each tissue has a characteristic **internal echo pattern**; changes can be correlated with pathology.

### Transducer *(p343)*
1. **Quartz, piezoelectric crystals** change shape when a voltage is applied and return when it is removed; the vibrations give a **short pulse of sound**.
2. The beam is attenuated by **absorption, reflection, refraction and diffusion**.
3. Reflected waves (**echoes**) change the **thickness of the crystal**, producing an electrical signal.
4. The signal is amplified, processed and displayed on the monitor.

The transducer is **both transmitter and receiver**."""
            },
            {
                "title": "3. Types of Scan",
                "content": """### Scans *(DMR Reference, p343-344)*
| Type | Display | Use |
| :--- | :--- | :--- |
| **A-scan** | **Amplitude** modulation: **spikes** extending towards the baseline; height related to the intensity of the echo | Amplitude against depth: distances between tissue boundaries; **cystic or solid**; dimensions such as the eye; may locate the **root apex** |
| **B-scan** | **Brightness** modulation: a **spot** of variable brightness on the cathode ray tube | See the two types below |
| B: **time position scan** | | Dynamic structures, e.g. the **cardiovascular system** |
| B: **compound B-scan** | Two dimensional image | Soft tissue swellings: **salivary gland or thyroid** |
| **Continuous ultrasound** | Change in frequency of echoes from a **moving interface**; **two transducers**, one producing the sound and one receiving | Heart sounds; **patterns of flow in blood vessels** |"""
            },
            {
                "title": "4. Clinical Applications",
                "content": """### Applications *(DMR Reference, p344)*
1. Thyroid and parathyroid glands, and **lymph nodes**.
2. **Extracranial vessels of the neck:** screening for atheromatous plaques in the carotid artery, carotid aneurysms, venous thrombosis, stenosis and tumors of the carotid sheath.
3. **Parotid glands:** cystic or solid lesions, localizing lesions for **biopsy**, locating **calculus** in ducts or parenchyma.
4. Congenital, inflammatory and neoplastic **neck masses**.
5. **Fractures of the orbital wall** and accompanying soft tissue.
6. **Ventricular systems in babies**, through the open fontanelles.

It is now regarded as the **investigation of choice for differentiating between solid and cystic lesions**."""
            },
            {
                "title": "5. Advantages and Disadvantages",
                "content": """### Advantages *(DMR Reference, p344)*
1. Sound waves are **not ionizing** radiations.
2. **No known harmful effects** at the energies and doses used.
3. Good differentiation between **soft tissues**.
4. Widely available and inexpensive.

### Disadvantages *(p344)*
1. Limited use in the head and neck because sound waves are **absorbed by bone**.
2. Very **operator dependent**.
3. Images can be difficult to interpret for inexperienced operators; resolution is often poor."""
            },
            {
                "title": "6. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Above 20 kHz; diagnostic 1-20 MHz** (p343).
* **A = amplitude spikes; B = brightness spots** (p343).
* **Best for solid versus cystic** (p344).
* **Bone absorbs sound** (p344).

**Must-draw:** transducer on the skin with the beam crossing a cyst, the echoes, the A-scan spikes and the B-scan spots. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "A-scan versus B-scan (DMR p343)",
                "headers": ["Feature", "A-scan", "B-scan"],
                "rows": [
                    ["Modulation", "Amplitude", "Brightness"],
                    ["Display", "Spikes on a baseline", "Spots of variable brightness"],
                    ["Information", "Distance and depth", "Two dimensional image (compound), motion (time position)"],
                    ["Example of use", "Eye dimensions, root apex, cyst or solid", "Salivary gland and thyroid swellings, heart"]
                ]
            }
        ],
        "must_draw": "Transducer with pulse and echoes through a cystic lesion, with the matching A-scan spikes and B-scan spots.",
        "viva_questions": [
            "Define ultrasound. (Answer: Sound with a periodicity greater than 20 kHz [p343].)",
            "Frequency range of diagnostic ultrasound? (Answer: 1 to 20 MHz [p343].)",
            "What determines how much sound is reflected? (Answer: The difference in acoustic impedance between tissues [p343].)",
            "Which crystal is in the transducer? (Answer: Quartz, a piezoelectric crystal [p343].)",
            "How can one transducer send and receive? (Answer: Voltage makes the crystal vibrate, and returning echoes change its thickness to give a voltage [p343].)",
            "What is an A-scan? (Answer: Amplitude modulation shown as spikes [p343].)",
            "What is a B-scan? (Answer: Brightness modulation shown as spots [p343].)",
            "Two types of B-scan? (Answer: Time position scan and compound B-scan [p343].)",
            "Which scan suits a salivary gland swelling? (Answer: Compound B-scan [p343].)",
            "Use of continuous ultrasound? (Answer: Heart sounds and blood flow patterns [p344].)",
            "What is ultrasound the investigation of choice for? (Answer: Differentiating solid from cystic lesions [p344].)",
            "Use in the parotid? (Answer: Cystic or solid lesions, biopsy localization and calculi [p344].)",
            "Why is it limited in the head and neck? (Answer: Bone absorbs sound waves [p344].)",
            "Is ultrasound ionizing? (Answer: No [p344].)"
        ]
    },
    {
        "id": "rad_r16_tmj_arthrography_arthroscopy",
        "title": "TMJ Arthrography and Arthroscopy: Technique, Indications, Information Obtained, Limitations and Advantages",
        "badge": "15-Mark Essay Model",
        "category": "Radiology: Advanced Imaging",
        "reading_time": "8 min read",
        "key_points": [
            "Arthrography shows the integrity and position of the disk and its posterior attachment (DMR Reference, p344).",
            "0.5 to 1 ml of contrast medium, first into the lower space and then the upper (p345).",
            "Contrast media are iodine compounds (p345).",
            "The disk is a radiolucent void between two opaque areas (p345).",
            "Opacification of both spaces after injecting only one is pathological (perforation) (p345).",
            "Contraindicated in acute joint infection and hypersensitivity to iodine (p345).",
            "Arthroscopy: direct visualization; the last line of investigation before full surgical exploration (p345)."
        ],
        "clinical_pearl": "Inject the lower joint space first. If contrast appears in the upper space as well, there is a communication, and the disk or its attachment is perforated.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Describe arthrography of the temporomandibular joint: indications, technique, interpretation and limitations.
* **Short Notes (5 Marks each):** (a) TMJ arthrography; (b) Arthroscopy of the TMJ; (c) Appearance of the disk in an arthrogram.
* **Brief Answers (2 Marks each):** (1) Volume of contrast medium in TMJ arthrography; (2) Sign of disk perforation; (3) Two contraindications of arthrography; (4) Interventional uses of arthroscopy.

### Formal Verbatim Text *(DMR Reference)*
> **Arthrography:** "Arthrography of the TM joint is basically a method that will supply information on soft tissue state of the TM joint, especially the integrity and position of the disk and its posterior attachment." *(p344)*

> **Sign of perforation:** "Opacification of both the joint spaces following injection of only one denotes a pathological condition." *(p345)*

> **Arthroscopy:** "Arthroscopy of the TM joint is a procedure where direct visualization of the internal joint structure can be done." *(p345)*"""
            },
            {
                "title": "2. Arthrography: Purpose and Indications",
                "content": """### Purpose *(DMR Reference, p344-345; Figs 16.4A and B)*
* Evidence of **internal disk derangement or disk perforation**.
* Most helpful when **little or no bony damage** is evident on prearthrographic tomograms and clinical evidence (clicking or popping, painful limitation of opening, locking) suggests derangement.
* Differentiates disk derangement from **capsulitis, myofascitis and myofacial pain dysfunction syndrome**.

### Indications *(p345)*
1. **Long standing TMJ pain dysfunction** unresponsive to simple treatments.
2. Persistent history of **locking**.
3. **Limited opening** of unknown etiology."""
            },
            {
                "title": "3. Arthrography: Technique and Interpretation",
                "content": """### Technique *(DMR Reference, p345)*
1. **Catheterize** the upper and lower joint spaces.
2. Inject **0.5 to 1 ml** of radiographic contrast medium **first into the lower** space and **then into the upper** space. Iodine compounds are most commonly used.
3. Take a **series of radiographs** with the jaws closed and in **graded stages of opening**.

### Interpretation *(p344-345)*
* The disk appears as a **radiolucent void between two opaque areas**. The spaces appear white and highlight the disk; its anterior and posterior bands can be seen.
* No normal communication exists between the superior and inferior spaces. **Both opaque after injecting only one = pathological.**

### Diagnostic Information Provided *(p345)*
1. **Dynamic** information on the joint components and disk as they move.
2. **Static** images with the mouth closed and open: **anterior or anteromedial displacement** of the disk.
3. The **integrity of the disk**, i.e. any perforations."""
            },
            {
                "title": "4. Limitations of Arthrography",
                "content": """### Limitations and Disadvantages *(DMR Reference, p345)*
1. **Very painful.**
2. Not indicated when the patient is **hypersensitive to iodine** or the contrast medium.
3. Iodine may bring about **fibrosis**.
4. Very strict **asepsis** has to be maintained.
5. The **capsule may rupture** if too much contrast medium is injected.
6. Contraindicated in **acute joint infection**."""
            },
            {
                "title": "5. Arthroscopy",
                "content": """### Procedure *(DMR Reference, p345)*
Direct visualization of the internal joint structure. It aids surgical and biopsy procedures under **visual control**. Usually considered the **last line of investigation before full surgical exploration**.

### Advantages *(p345)*
1. Safe procedure.
2. Yields information not achievable by other techniques.
3. **Minimal postoperative complications.**
4. **Color change** in inflamed tissues is clearly seen.
5. Biopsy and surgical procedures can be easily visualized.
6. Allows certain **interventional procedures**:
   * Washing out the joint with **saline**.
   * Introduction of **steroids** directly into the joint.
   * Division of **adhesions**.
   * Removal of **loose bodies**."""
            },
            {
                "title": "6. High-Yield Viva Pearls & Must-Draw",
                "content": """* **0.5 to 1 ml, lower space first** (p345).
* **Disk = radiolucent void** (p345).
* **Both spaces fill from one injection = pathological** (p345).
* **Arthroscopy = saline, steroid, adhesions, loose bodies** (p345).

**Must-draw:** sagittal section of the TMJ with contrast in the upper and lower spaces outlining the disk, normal and perforated. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Arthrography versus Arthroscopy (DMR p344-345)",
                "headers": ["Feature", "Arthrography", "Arthroscopy"],
                "rows": [
                    ["Method", "Radiographs after contrast injection", "Direct visualization of the joint"],
                    ["Shows", "Disk position, movement, perforation", "Inside of the joint, color change in inflamed tissue"],
                    ["Treatment possible", "Not described", "Lavage, steroid, adhesions, loose bodies"],
                    ["Main drawback", "Very painful, iodine hypersensitivity", "Last line before open surgery"]
                ]
            }
        ],
        "must_draw": "TMJ in sagittal section with contrast medium above and below the disk: normal joint and joint with a perforated disk.",
        "viva_questions": [
            "What does TMJ arthrography show? (Answer: Soft tissue state of the joint, mainly the position and integrity of the disk and posterior attachment [p344].)",
            "How much contrast medium is injected? (Answer: 0.5 to 1 ml [p345].)",
            "Which space is injected first? (Answer: The lower space [p345].)",
            "Which contrast media are used? (Answer: Iodine compounds [p345].)",
            "How does the disk look? (Answer: A radiolucent void between two opaque areas [p345].)",
            "Sign of a perforated disk? (Answer: Both joint spaces fill after injection of only one [p345].)",
            "Three indications? (Answer: Long standing pain dysfunction, persistent locking, limited opening of unknown cause [p345].)",
            "Which displacement of the disk can be seen? (Answer: Anterior or anteromedial [p345].)",
            "Two contraindications? (Answer: Iodine hypersensitivity and acute joint infection [p345].)",
            "What happens with too much contrast? (Answer: The capsule may rupture [p345].)",
            "What is arthroscopy? (Answer: Direct visualization of the internal joint structure [p345].)",
            "Name three procedures possible by arthroscopy. (Answer: Saline lavage, steroid injection, division of adhesions, removal of loose bodies [p345].)",
            "When is arthroscopy used? (Answer: As the last investigation before full surgical exploration [p345].)"
        ]
    },
    {
        "id": "rad_r16_xeroradiography",
        "title": "Xeroradiography: Principle, Plate, Latent Image, Development, Edge Enhancement, Uses, Advantages and Disadvantages",
        "badge": "15-Mark Essay Model",
        "category": "Radiology: Advanced Imaging",
        "reading_time": "10 min read",
        "key_points": [
            "Electrostatic process similar to xeroxing; no silver halide film (DMR Reference, p345).",
            "Two systems: Medical 125 and Dental 110 (p345).",
            "Receptor: selenium-coated plate with a uniform electrostatic charge (p347).",
            "Most charge remains beneath the thickest part of the object (p347).",
            "Positive voltage behind the plate gives a positive image: dense parts dark; negative voltage gives a negative image: dense parts white (p347).",
            "Hallmarks: pronounced edge enhancement, high contrast, wide latitude (p345).",
            "One third the exposure of conventional radiographs; image in about 20 seconds (p348)."
        ],
        "clinical_pearl": "Edge enhancement is both the strength and the weakness of xeroradiography: it shows fine bone, ducts and early caries well, but it can also create false edges.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Describe xeroradiography: principle, procedure, applications, advantages and disadvantages.
* **Short Notes (5 Marks each):** (a) Xeroradiography; (b) Edge enhancement; (c) Positive and negative xeroradiographs; (d) Dental 110 system.
* **Brief Answers (2 Marks each):** (1) What is a xerox plate; (2) What is toner; (3) Exposure compared with conventional radiographs; (4) Why is the image a mirror image.

### Formal Verbatim Text *(DMR Reference)*
> **Xeroradiography:** "This method is based on an electrostatic process similar to that used for xeroxing." *(p345)*

> **Charge pattern:** "The greatest amount of charge remains beneath the thickest part of the object where most radiation was absorbed." *(p347)*

> **Mirror image:** "When the latent image is transferred from plate to paper, the original image is reversed 180° and is seen as a mirror image." *(p347)*"""
            },
            {
                "title": "2. Features and Systems",
                "content": """### Attractive Features *(DMR Reference, p345)*
1. Pronounced **edge enhancement**.
2. **High contrast.**
3. A choice of **positive and negative** displays.
4. Good detail.
5. **Wide latitude.**
6. No silver halide containing films needed.

### Two Systems *(p345)*
1. The **Medical 125** System.
2. The **Dental 110** System."""
            },
            {
                "title": "3. Principle: Latent Image and Development",
                "content": """### From Charge to Picture *(DMR Reference, p346-347; Fig. 16.5A)*
1. A **conventional X-ray source** is used. The film is replaced by a **selenium-coated photoreceptor (Xerox plate)** with a uniform electrostatic charge, applied by a **conditioner** that also inserts the plate into a light-tight cassette.
2. X-rays absorbed by the selenium surface cause **selective discharging**, related to the radiation striking the plate. The charge pattern left is the **latent image**.
3. **Most charge remains beneath the thickest part**; where less absorption occurs, more charge is dissipated.
4. A cloud of charged powder particles (**toner**) is attracted to the charge pattern.
5. The visible image is **transferred to paper** in a machine called a developer. The image is reversed 180 degrees: a **mirror image**. It can be viewed in **reflected or transmitted light**.

### Edge Enhancement *(p347)*
At the borders between areas of different absorption, the electrostatic forces are distorted. More toner goes to the **higher charged side** and less to the lower charged side, so **boundaries are enhanced**. The effect is the same as **mach bands**, which arise from lateral extinction (as printed) in the retina.

### Positive and Negative Images *(p347)*
| Voltage at the back of the plate | Toner attracted | Image |
| :--- | :--- | :--- |
| **Positive** | Negative toner, to highly charged areas (dense parts) | **Positive image:** dense parts **darkest** |
| **Negative** | Positive toner, to discharged areas (least dense parts) | **Negative image:** dense objects **white**, less dense objects dark |"""
            },
            {
                "title": "4. The Dental System",
                "content": """### Procedure *(DMR Reference, p347)*
* Plates are the size of **no. 1 and 2 films** and fit into the mouth. Charging and processing are done in a **single piece of equipment**.
1. The photoreceptor is **charged** at the output station.
2. It is placed **intraorally, exposed**, and returned to the **input station**.
3. It passes over a **toner station**; charged toner particles suspended in a **liquid vehicle** are deposited.
4. The plate is **dried**.
5. A clear **adhesive tape** at the transfer station pulls off all the toner particles.
6. The adhesive with the image is applied to a **translucent backing strip** for protection."""
            },
            {
                "title": "5. Uses, Advantages and Disadvantages",
                "content": """### Uses *(DMR Reference, p347)*
Mammography; cephalometry; bone lesions in the mandible; sialography; study of a variety of dental and nondental structures; TM joint tomography.

### Indications in the Head and Neck Region *(p348)*
1. **Periodontal and periapical** assessment: good bony details.
2. **Cephalometric** radiography: hard and soft tissue landmarks on one film.
3. **Sialography:** fine duct structure.
4. Soft tissue shadows in the **pharynx and larynx**.

### Advantages *(p348)*
1. High contrast.
2. Greater ability to resolve fine structures.
3. **One third the exposure** of conventional radiographs.
4. Easy to use.
5. **Permanent dry images in about 20 seconds** after the photoreceptor is returned to the machine.
6. Image is easily reversible.
7. Excellent definition of thin, fine structures by edge enhancement: height of **alveolar crest** better visualized; **caries** seen more readily; useful in **endodontics**; detection of cancer; imaging biomaterials.

### Disadvantages *(p348)*
1. Edge enhancement **artifacts**.
2. Processors are expensive.
3. **High radiation dose** needed for **extraoral** techniques."""
            },
            {
                "title": "6. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Selenium plate, not film** (p347).
* **Positive voltage: bone dark; negative voltage: bone white** (p347).
* **One third exposure, 20 seconds** (p348).
* **Medical 125, Dental 110** (p345).

**Must-draw:** plate in four stages: uniform charge, exposure with selective discharge, toner attraction, edge enhancement at the border. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Xeroradiography versus Conventional Radiography (DMR p345-348)",
                "headers": ["Feature", "Xeroradiography", "Conventional"],
                "rows": [
                    ["Receptor", "Selenium-coated charged plate", "Silver halide film"],
                    ["Latent image", "Pattern of electric charge", "Silver atoms in the sensitivity specks"],
                    ["Processing", "Dry, about 20 seconds", "Chemical"],
                    ["Intraoral exposure", "One third", "Standard"],
                    ["Edges", "Enhanced", "Not enhanced"]
                ]
            },
            {
                "title": "Positive versus Negative Xeroradiograph (DMR p347)",
                "headers": ["Feature", "Positive", "Negative"],
                "rows": [
                    ["Back voltage", "Positive", "Negative"],
                    ["Toner attracted", "Negative particles", "Positive particles"],
                    ["Dense structures", "Dark", "White"]
                ]
            }
        ],
        "must_draw": "Xeroradiographic plate: uniform charge on selenium, selective discharge under the object, toner attracted, edge enhancement at the border.",
        "viva_questions": [
            "On what process is xeroradiography based? (Answer: An electrostatic process like xeroxing [p345].)",
            "Name the two systems. (Answer: Medical 125 and Dental 110 [p345].)",
            "What replaces the film? (Answer: A selenium-coated photoreceptor plate [p347].)",
            "Which X-ray source is used? (Answer: A conventional one [p347].)",
            "Where does most charge remain? (Answer: Beneath the thickest part of the object [p347].)",
            "What is toner? (Answer: Charged powder particles attracted to the charge pattern [p347].)",
            "What is edge enhancement due to? (Answer: Distorted electric fields at boundaries, with more toner on the higher charged side [p347].)",
            "How is a positive image made? (Answer: Positive voltage at the back of the plate attracts negative toner, so dense parts are dark [p347].)",
            "How is a negative image made? (Answer: Negative voltage attracts positive toner to the discharged parts, so dense parts are white [p347].)",
            "Why is the paper print a mirror image? (Answer: It is reversed 180 degrees on transfer from plate to paper [p347].)",
            "Sizes of the dental plate? (Answer: Those of no. 1 and 2 films [p347].)",
            "Exposure needed intraorally? (Answer: One third of conventional radiographs [p348].)",
            "How soon is the image ready? (Answer: About 20 seconds [p348].)",
            "Two disadvantages? (Answer: Edge enhancement artifacts and high dose for extraoral techniques; processors are expensive too [p348].)",
            "Why is it good for cephalometry? (Answer: Hard and soft tissue landmarks appear on one film [p348].)"
        ]
    },
    {
        "id": "rad_r16_sialography_indications_media",
        "title": "Sialography: Definition, Indications, Contraindications, and Water Soluble versus Fat Soluble Contrast Media",
        "badge": "15-Mark Essay Model",
        "category": "Radiology: Advanced Imaging",
        "reading_time": "9 min read",
        "key_points": [
            "Sialography fills the ductal and acinar system of the major salivary glands with a radiopaque agent (DMR Reference, p348).",
            "Detects radiopaque and radiolucent calculi, strictures, fistulae, tumors (p348-349).",
            "It can also be therapeutic, by dilating the ducts (p349).",
            "Contraindicated in iodine sensitivity and acute salivary inflammation (p349).",
            "Do thyroid function tests before sialography (p349).",
            "Water soluble: low viscosity, less pain, no granuloma, rapid excretion, weaker opacity (p349-350).",
            "Fat soluble: viscous, high pressure, good opacity, slow excretion, foreign body reaction if extravasated (p349-350)."
        ],
        "clinical_pearl": "Nausea and vomiting after an earlier intravenous contrast injection is not a contraindication; an asthmatic attack or anaphylaxis after iodine is.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Define sialography. Describe its indications, contraindications, contrast media and technique.
* **Short Notes (5 Marks each):** (a) Indications of sialography; (b) Contraindications of sialography; (c) Contrast media used in sialography; (d) Ideal requirements of a sialographic contrast medium.
* **Brief Answers (2 Marks each):** (1) Name two water soluble media; (2) Name a fat soluble medium; (3) Why should thyroid tests be done first; (4) Why is sialography therapeutic.

### Formal Verbatim Text *(DMR Reference)*
> **Sialography:** "Is a radiographic procedure that is a useful diagnostic adjunct for the detection and monitoring of salivary gland disease. This technique is used to examine the ductal and acinar systems of the major salivary glands. The glands are cannulated and filled with a radiopaque contrast agent to make them visible on the radiographs." *(p348)*"""
            },
            {
                "title": "2. Indications",
                "content": """### Indications *(DMR Reference, p348-349)*
1. Detection of **calculus or calculi or foreign bodies**, whether radiopaque or radiolucent.
2. Extent of **destruction of the gland** secondary to obstruction: helps decide between total excision and a simple lithotomy.
3. **Fistulae, diverticula or strictures.**
4. **Recurrent swellings** and inflammatory processes.
5. **Tumor:** location, size and origin; whether benign or malignant.
6. Selection of a **site for biopsy**.
7. Outline of the **plane of the facial nerve**, as a guide in planning a biopsy or dissection.
8. **Residual** stones, residual tumor, fistula, stenosis or retention cysts after lithotomy or other surgery.
9. As a **therapeutic procedure:** dilatation of the ducts may aid drainage of ductal debris, and iodinated media have a therapeutic effect in the ducts.

**Limit of a single film (Fig. 16.6B, p348):** slight rotation of the head can show that a calcification lies outside the gland."""
            },
            {
                "title": "3. Contraindications",
                "content": """### Contraindications *(DMR Reference, p349)*
1. **Known sensitivity to iodine**, or severe asthmatic attacks or anaphylaxis after iodine compounds. (Nausea and vomiting after an intravenous injection is **not** a contraindication.)
2. **Acute inflammation** of the salivary system: ductal epithelium may be disrupted; escape of medium into the parenchyma can produce a **severe foreign body reaction** with severe pain, specially with **oily** media. It has not been reported with water soluble media.
3. **Thyroid function tests:** retained iodine may interfere, so do these studies **before** sialography."""
            },
            {
                "title": "4. Ideal Contrast Medium and the Two Types",
                "content": """### Ideal Characteristics *(DMR Reference, p349)*
1. Physiological properties similar to saliva.
2. **Miscibility** with saliva.
3. Absence of local or systemic toxicity.
4. Pharmacological inertness.
5. Satisfactory **opacification**.
6. **Low surface tension and low viscosity**, to fill fine ducts.
7. Easy elimination, but durable enough for satisfactory radiographs.
8. Residual medium absorbed by the gland and detoxified by the **liver** or excreted by the **kidney**.

### Two Types *(p349-350)*
| Point | Water soluble | Fat soluble (oil based) |
| :--- | :--- | :--- |
| **a. Nature** | Principally **iodinated benzene or pyridone** derivatives | 1. Iodized oil; 2. Water insoluble organic iodine compounds |
| **b. Physical** | Low viscosity, less surface tension, more miscible with saliva | More viscous, more surface tension, less miscible |
| **c. Filling** | Fine ducts fill under **lower pressure**; prompt drainage | Needs **higher injection pressure**; poorly eliminated, causes ductal obstruction |
| **d. Reaction** | Less pain; **no granulomatous reaction** | Pain and discomfort; extravasation gives severe **foreign body reaction** with focal necrosis |
| **e. Opacity** | Not as good as oil media | Satisfactory; excellent if the ductal system is **intact** |
| **f. Excretion** | Very rapid | Slow; gives adequate time for the radiographs |
| **g. Examples** | **Hydropaque and Renografin** | **Ethidol** (as printed) |"""
            },
            {
                "title": "5. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Radiolucent stones are an indication** (p348).
* **Acute sialadenitis: never** (p349).
* **Water soluble = safer; oil = denser image** (p349).
* **Thyroid tests first** (p349).

**Must-draw:** normal parotid duct tree, and beside it a stricture, a filling defect (calculus) and displaced ducts around a mass, labelled as an added teaching sketch. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Water Soluble versus Fat Soluble Contrast Media (DMR p349-350)",
                "headers": ["Feature", "Water soluble", "Fat soluble"],
                "rows": [
                    ["Viscosity and surface tension", "Low", "High"],
                    ["Injection pressure", "Lower", "Higher"],
                    ["Pain", "Less", "Usual, a lot of discomfort"],
                    ["Foreign body reaction", "Not reported", "Severe if extravasated"],
                    ["Opacity", "Not as good", "Satisfactory to excellent"],
                    ["Excretion", "Very rapid", "Slow"],
                    ["Examples", "Hydropaque, Renografin", "Ethidol"]
                ]
            }
        ],
        "must_draw": "Duct tree filled with contrast medium, with the contrast media table beside it.",
        "viva_questions": [
            "What is sialography? (Answer: Radiographic examination of the ductal and acinar systems after filling the gland with a radiopaque agent [p348].)",
            "Can it detect radiolucent stones? (Answer: Yes, both radiopaque and radiolucent [p348].)",
            "How does it guide surgery for a stone? (Answer: It shows gland destruction, so one can choose total excision or simple lithotomy [p348].)",
            "Why is it used before a parotid dissection? (Answer: To outline the plane of the facial nerve [p349].)",
            "How is sialography therapeutic? (Answer: Dilatation helps drain debris and the iodinated medium has a therapeutic effect [p349].)",
            "Two main contraindications? (Answer: Iodine sensitivity and acute salivary inflammation [p349].)",
            "Is previous nausea after contrast a contraindication? (Answer: No [p349].)",
            "Why do thyroid tests first? (Answer: Retained iodinated medium interferes with them [p349].)",
            "Four ideal properties of the medium? (Answer: Miscible with saliva, non-toxic, inert, low viscosity [p349].)",
            "Chemical nature of water soluble media? (Answer: Iodinated benzene or pyridone derivatives [p349].)",
            "Two types of fat soluble media? (Answer: Iodized oil and water insoluble organic iodine compounds [p349].)",
            "Which gives better opacity? (Answer: Fat soluble [p349].)",
            "Which needs higher injection pressure? (Answer: Fat soluble [p349].)",
            "Danger of extravasated oil medium? (Answer: Severe foreign body reaction with focal necrosis [p349].)",
            "Name two water soluble media. (Answer: Hydropaque and Renografin [p350].)"
        ]
    },
    {
        "id": "rad_r16_sialography_procedure",
        "title": "Sialography: Equipment, Cannulation, Filling Phase, Radiographic Projections and Evacuation or Parenchymal Phase",
        "badge": "15-Mark Essay Model",
        "category": "Radiology: Advanced Imaging",
        "reading_time": "9 min read",
        "key_points": [
            "Three steps: preliminary plain film, injection or filling, evacuation or parenchymal phase (DMR Reference, p350-351).",
            "Cannula tip: side hole for the parotid, end terminal hole for the submandibular gland (p350).",
            "Parotid orifice: papilla in the buccal mucosa by the first or second molar (p350).",
            "Submandibular orifice: papilla at the side of the lingual frenum; probe passes about 5 cm (p350).",
            "Volume: parotid 0.76 to 1.00 ml; submandibular 0.0 to 0.75 ml, as printed (p350).",
            "Stop when the gland is full, the dye extravasates or there is mild discomfort (p350).",
            "Normal gland excretes 100 percent within 5 minutes of cannula removal (p351)."
        ],
        "clinical_pearl": "Turn the cheek outward before probing the parotid duct. This straightens its tortuous course and lowers the risk of perforating the duct at a sharp bend.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Describe the step by step procedure of sialography of the parotid and submandibular glands.
* **Short Notes (5 Marks each):** (a) Armamentarium for sialography; (b) Filling phase; (c) Evacuation phase; (d) Projections used in sialography.
* **Brief Answers (2 Marks each):** (1) Volume of contrast medium for the parotid; (2) Name two sialagogues; (3) What is plesioradiography; (4) When is the injection stopped.

### Formal Verbatim Text *(DMR Reference)*
> **Cardinal rule:** "The cardinal rule is that the injection should be stopped when the gland is full, if the dye is extravasated, or when the patient experiences mild discomfort." *(p350)*

> **Normal emptying:** "Normal salivary gland will excrete 100 percent of the contrast dye within 5 minutes after removal of the cannula." *(p351)*

> **Plesioradiography:** "Plesioradiography is a technique in which a small X-ray tube is placed in contact with the facial soft tissues contralateral to the gland being examined in an attempt to eliminate the obscuring overlying bony structures." *(p351)*"""
            },
            {
                "title": "2. Preparation and Equipment",
                "content": """### Before Starting *(DMR Reference, p350)*
* Collect data sheets: name, age, hospital identifying data, chief complaint, physical findings and clinical impression, **history of allergy**, prior radiologic study and reports, and the volume and type of contrast media previously used.
* Instruct the patient to **raise the right hand** if there is discomfort. The amount injected is governed by the **production of pain**.

### Three Main Steps *(p350-351)*
1. Preliminary **plain film** evaluation.
2. **Injection or filling** phase.
3. **Evacuation** (fat soluble medium) or **parenchymal** phase (water soluble medium).

### Equipment *(p350)*
* **Polyethylene tubing** with a special blunt end metallic tip: **side hole for the parotid**, **end terminal hole for the submandibular** gland.
* 5 or 10 cc syringe.
* **Lacrimal dilators.**
* Contrast media.
* **Sialagogue:** 5 lemon slices, lemon extract or chewing gum."""
            },
            {
                "title": "3. Finding and Cannulating the Duct",
                "content": """### Orifices and Probing *(DMR Reference, p350)*
| | Parotid | Submandibular |
| :--- | :--- | :--- |
| **Orifice** | Base of the papilla in the buccal mucosa adjacent to the **first or second molar** | Summit of the small papilla at the **side of the lingual frenum** (differentiate from the sublingual orifices) |
| **Aid** | Dry the mucosa; gentle pressure over the gland expresses a drop of saliva | |
| **Probe** | **Turn the cheek outward** first, because of the tortuous course | Passes the length of the floor of the mouth to the **posterior border of the mylohyoid**, about **5 cm** |
| **Volume** | **0.76 to 1.00 ml** | **0.0 to 0.75 ml** (as printed) |

### Steps *(p350)*
1. Explore the duct with the **lacrimal probe**. It should slide easily back and forth and rotate freely without dragging.
2. When the orifice is sized and enlarged, insert the **cannula** so that the **tissue stop presses firmly** into the orifice, to prevent reflux.
3. Hold the cannula by **taping the tubing** to the face or having the patient bite on it wrapped in sponge.
4. **Slowly** introduce the dye; the amount is best determined by **fluoroscopic observation**. The patient reports when the gland feels tight or full.
5. Stop when the gland is full, the dye extravasates, or there is mild discomfort."""
            },
            {
                "title": "4. Radiographic Projections",
                "content": """### Filming *(DMR Reference, p350-351)*
Patient **supine**; dentures removed. Several films are often taken during injection to monitor filling. Use the same procedure consistently.

| Projection | Purpose |
| :--- | :--- |
| **Lateral oblique** | Submandibular gland; duct pattern not distorted |
| **Mandibular occlusal** | Submandibular gland; **sialolith seen well** |
| **AP view of both glands** | Medial and lateral gland structures; mouth open for the parotid |
| **Panoramic** | Erosion or destruction of the mandible in salivary tumors |

### Additional Views *(p351)*
1. **Reverse basilar:** deep portion of the parotid.
2. **AP with the cheek blown out:** superficial portion of Stenson's duct.
3. **Occlusal:** distal part of Wharton's duct.
4. **Filling phase with the mouth open:** less superimposition of the mandible on the parotid.
5. **Stereoscopic studies:** spatial relationships of gland and duct.
6. **Subtraction views:** finer ducts and the sublingual ductal system.
7. **Plesioradiography:** small tube in contact with the opposite side of the face."""
            },
            {
                "title": "5. Evacuation or Parenchymal Phase",
                "content": """### Emptying *(DMR Reference, p351)*
1. Remove the cannula. The patient **chews gum or a lemon slice** and then rinses, to stimulate the gland.
2. Take **lateral jaw, lateral oblique or AP** radiographs **5 minutes** after removal of the cannula: information on **excretory function**.
3. A **normal gland excretes 100 percent within 5 minutes**.

**Name of the phase:** evacuation for fat soluble medium; parenchymal for water soluble medium."""
            },
            {
                "title": "6. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Side hole = parotid; end hole = submandibular** (p350).
* **Evert the cheek for Stenson's duct** (p350).
* **Fluoroscopy decides the volume** (p350).
* **5 minutes, 100 percent** (p351).

**Must-draw:** flow chart of the three phases, and the two duct orifices with their probe directions. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Parotid versus Submandibular Sialography (DMR p350-351)",
                "headers": ["Feature", "Parotid", "Submandibular"],
                "rows": [
                    ["Orifice", "Buccal mucosa by the first or second molar", "Papilla beside the lingual frenum"],
                    ["Cannula tip", "Side hole", "End terminal hole"],
                    ["Before probing", "Evert the cheek", "Distinguish from sublingual orifices"],
                    ["Volume", "0.76 to 1.00 ml", "0.0 to 0.75 ml, as printed"],
                    ["Useful views", "AP with mouth open, reverse basilar, blown out cheek", "Lateral oblique, occlusal"]
                ]
            }
        ],
        "must_draw": "Flow chart of the plain film, filling and evacuation phases, with the parotid and submandibular duct orifices.",
        "viva_questions": [
            "Three main steps of sialography? (Answer: Preliminary plain film, filling phase, evacuation or parenchymal phase [p350-351].)",
            "Difference in cannula tips? (Answer: Side hole for the parotid, end terminal hole for the submandibular gland [p350].)",
            "Name two sialagogues. (Answer: Lemon slices or extract, chewing gum [p350].)",
            "Where is the parotid orifice? (Answer: At the papilla in the buccal mucosa adjacent to the first or second molar [p350].)",
            "Where is the submandibular orifice? (Answer: On the papilla at the side of the lingual frenum [p350].)",
            "How far does the submandibular probe pass? (Answer: About 5 cm, to the posterior border of the mylohyoid [p350].)",
            "Why evert the cheek? (Answer: The parotid duct is tortuous; eversion lowers the risk of penetrating it [p350].)",
            "Volume for the parotid? (Answer: 0.76 to 1.00 ml [p350].)",
            "Best way to decide the volume? (Answer: Fluoroscopic observation [p350].)",
            "When do you stop injecting? (Answer: Gland full, dye extravasated, or mild discomfort [p350].)",
            "Best view for a submandibular sialolith? (Answer: Mandibular occlusal view [p351].)",
            "Which view shows the deep parotid? (Answer: Reverse basilar view [p351].)",
            "Purpose of the blown out cheek view? (Answer: Superficial part of Stenson's duct [p351].)",
            "When are emptying films taken? (Answer: 5 minutes after removing the cannula [p351].)",
            "Normal emptying? (Answer: 100 percent within 5 minutes [p351].)",
            "What is plesioradiography? (Answer: A small X-ray tube in contact with the soft tissues of the opposite side to remove overlying bone [p351].)"
        ]
    }
]
