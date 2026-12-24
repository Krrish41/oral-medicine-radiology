# -*- coding: utf-8 -*-
"""
Oral Medicine and Radiology Pro - Part B: Radiology
DMR Reference Chapter 14: Computed Tomography (PDF pages 272-301)

Essay topics:
1. Conventional Tomography (Body Section Radiography)
2. Computed Tomography: Principle, Indications, Gantry, X-ray Tube and Detectors
3. CT Scanning Parameters, Patient Preparation, Positioning and Radiation Dose
4. CT Image Display: Pixel, Voxel, Hounsfield Units, Filters and Windowing
5. CT Image Generation, Artifacts, Advantages and Limitations
6. Generations of CT Scanners, Helical, Multislice and Newer Designs
7. Three-dimensional CT: MPR, SSD, MIP, VRT, Virtual Endoscopy and CT Angiography
8. Dentascan Imaging and Interactive CT
9. Cone Beam Computed Tomography (CBCT)
10. TACT, SPECT/CT, PET/CT and the CT Glossary
"""

CHAPTERS = [
    {
        "id": "rad_r14_conventional_tomography",
        "title": "Conventional Tomography (Body Section Radiography): Principle, Movements, Fulcrum Systems and Uses",
        "badge": "Short Note Model",
        "category": "Radiology: Advanced Imaging",
        "reading_time": "7 min read",
        "key_points": [
            "Tomography: Greek tomos (slice or section) and graphia (picture or describing); term adopted in 1962 by the International Commission on Radiological Units and Measurements for all forms of body section radiography (DMR Reference, p272).",
            "Film and tube move synchronously in opposite directions about a fulcrum, which is the plane of interest in the patient's body (p272).",
            "Short tube path and small angle give a thick image layer; as the angle increases the layer becomes thinner (p272).",
            "Sharpest image at the center of the image layer; greatest blurring at its periphery (p272).",
            "Movements: linear, circular, cross, spiral, hypocycloidal, trispiral and other multidirectional; compound movements blur best, simple movements least (p273).",
            "Two designs: adjustable fulcrum (variable magnification) and constant fulcrum distances (same magnification in all images) (p273).",
            "Parasite lines are the horizontal streaks of linear tomograms; they are absent in spiral tomograms (p272-273)."
        ],
        "clinical_pearl": "If a TMJ tomogram shows horizontal white streaks, suspect a linear movement: these parasite lines are blurred objects outside the focal plane whose long axis lies parallel with the tube path. A complex movement removes them.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Define tomography. Describe the principle, the types of tomographic movement and the applications of conventional tomography in the maxillofacial region.
* **Short Notes (5 Marks each):** (a) Body section radiography; (b) Fulcrum in tomography; (c) Tomography of the TMJ and sinuses.
* **Brief Answers (2 Marks each):** (1) Meaning of the word tomography; (2) What are parasite lines; (3) Relation of tube angle to layer thickness; (4) Name the tomographic movements; (5) Disadvantage of the adjustable fulcrum system.

### Formal Verbatim Definitions *(DMR Reference)*
> **Tomography:** "Tomography is a generic term formed from the Greek words tomos meaning 'slice' or 'section' and graphia meaning 'picture' or 'describing' that was adopted in 1962 by the International Commission on Radiological Units and Measurements to describe all forms of body section radiography." *(p272)*

> **Linear tomography (LT):** "Linear tomography (LT), a form of conventional tomography, is an alternative to the use of CT. This is a process by which an image layer of the body is produced, while the images of the structures above and below that layer are made invisible by blurring." *(p272)*

> **Body section radiography:** "Body section radiography is a special X-ray technique that enables visualization of a section of the patient's anatomy by blurring regions of the patient's anatomy above and below the section of interest." *(p272)*"""
            },
            {
                "title": "2. Why Tomography is Needed, and its Principle",
                "content": """### Need *(DMR Reference, p272)*
In normal radiography the pattern formed by the structures of interest is very often partially, or sometimes completely, **obscured by the shadows of over lying or under lying structures**. In many cases choosing an appropriate orientation of the patient is enough; in others 'body section radiography' or 'tomography' is necessary.

### Principle *(p272; Figs 14.1A to C)*
1. The **film and the tube make a synchronized movement in opposite directions about a fulcrum** (the plane of interest in the patient's body).
2. During the exposure, objects at the top (T) and the bottom (B) of the body **reverse their positions on the film**, so they are blurred. Objects at the center (C, the fulcrum) **stay constant**, so they are sharp (Fig. 14.1C).
3. **Objects closest to the film are seen most sharply and objects farthest away are completely blurred.**

### Image Layer *(p272)*
| Factor | Effect on the image layer |
| :--- | :--- |
| Short tube path and small angle | Relatively **thick** layer |
| Increasing angle of movement | Layer thickness **decreases** |
| Within the layer | Some degradation occurs; **greatest blurring at the periphery, sharpest at the center** |"""
            },
            {
                "title": "3. Classification of Movements and Fulcrum Systems",
                "content": """### Ways of Applying the Principle Mechanically *(DMR Reference, p272-273; Fig. 14.1D)*
1. Tube and film move synchronously **in a straight line** in opposite directions in parallel planes (linear).
2. Tube and film move synchronously in opposite directions in parallel planes but **not in a straight line**: circular, cross, spiral, hypocycloidal, trispiral and other multidirectional movements.
3. The X-ray tube moves **in arcs** rather than in flat planes.

**Blurring is most effective with compound movements of the tube and least effective with simple movements.** The more complex the motion, the smaller the likelihood that the beam strikes an object at the same tangent through the entire exposure, so the blurring depends less on the orientation of the object *(Fig. 14.1D, p273)*.

### Two Basic Design Options *(p273)*
| Design | How it works | Magnification |
| :--- | :--- | :--- |
| **Adjustable fulcrum system** | The plane of focus is changed by adjusting the point of rotation (fulcrum) | **Disadvantage:** differs between images, depending on the relative position of the fulcrum between tube and film |
| **Constant distance system** | Fulcrum to tube and fulcrum to film distances stay constant; film and tube pass in opposite directions through **proportional arcs**; the object is positioned to the focal plane | **Same degree in all images** |

### Linear versus Spiral Tomogram of the TMJ *(Figs 14.1A and B, p272-273)*
* **Linear tomogram:** horizontal radiopaque streaks called **parasite lines**. They are the blurred image of objects outside the focal plane, evident when the long axis of objects superficial or deep to the focal plane lies **parallel with the path of the tube and film movement**.
* **Spiral tomogram:** complex movement gives **maximal blurring** of superficial and deep images; the **parasite lines are absent**."""
            },
            {
                "title": "4. Applications in the Facial Region",
                "content": """### Tomographic Views of Facial Structures *(DMR Reference, p273-274)*
1. **Sinuses**, with these advantages:
   * More precise evaluation of sinus pathologies that are poorly visualized on routine radiography.
   * Useful when a pathology is strongly suspected clinically but plain films are negative.
   * **Sphenoid and ethmoidal sinuses** are more clearly visualized.
2. **Facial bones**, to study facial fractures, and the extent of **orbital blow-out fractures**.
3. **Mandible.**
4. **Temporomandibular joint**, especially when the patient is **unable to open the mouth**, or in conjunction with **arthrography**.
5. **Dental implant patients.**"""
            },
            {
                "title": "5. High-Yield Viva Pearls & Must-Draw",
                "content": """* **1962, ICRU:** the term tomography adopted (p272).
* **Fulcrum = plane of interest** (p272).
* **Wide angle = thin layer; narrow angle = thick layer** (p272).
* **Compound movement = best blurring** (p273).
* **Parasite lines = linear tomography** (p272).

**Must-draw:** tube and film moving in opposite directions about the fulcrum, with points T, C and B shown at the start and the end of the exposure. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Linear versus Complex Motion Tomography (DMR p272-273)",
                "headers": ["Feature", "Linear", "Complex (for example spiral)"],
                "rows": [
                    ["Path", "Straight line in parallel planes", "Circular, cross, spiral, hypocycloidal, trispiral"],
                    ["Blurring", "Least effective", "Most effective"],
                    ["Parasite lines", "Present", "Absent"],
                    ["Dependence on object orientation", "More", "Less"]
                ]
            }
        ],
        "must_draw": "Principle of tomography: tube and film moving in opposite directions about the fulcrum, center point constant, top and bottom points reversed and blurred; thick layer at a small angle, thin layer at a wide angle.",
        "viva_questions": [
            "What does tomography mean? (Answer: Greek tomos, slice or section, and graphia, picture or describing [p272].)",
            "Who adopted the term and when? (Answer: International Commission on Radiological Units and Measurements, 1962 [p272].)",
            "What is linear tomography? (Answer: A form of conventional tomography in which one layer is imaged and structures above and below are made invisible by blurring [p272].)",
            "What is the fulcrum? (Answer: The plane of interest in the patient's body, about which tube and film move [p272].)",
            "In which directions do tube and film move? (Answer: Synchronously in opposite directions [p272].)",
            "How does the angle affect layer thickness? (Answer: Greater angle gives a thinner layer; small angle and short path give a thick layer [p272].)",
            "Where in the layer is the image sharpest? (Answer: At the center; blurring is greatest at the periphery [p272].)",
            "Name the multidirectional movements. (Answer: Circular, cross, spiral, hypocycloidal, trispiral [p273].)",
            "Which movements blur best? (Answer: Compound movements of the X-ray tube [p273].)",
            "What are parasite lines? (Answer: Horizontal radiopaque streaks in a linear tomogram from objects outside the focal plane lying parallel with the tube movement [p272].)",
            "Disadvantage of the adjustable fulcrum system? (Answer: Images have different amounts of magnification [p273].)",
            "Advantage of constant fulcrum distances? (Answer: All images have the same degree of magnification [p273].)",
            "Which sinuses benefit most from tomography? (Answer: Sphenoid and ethmoidal sinuses [p273].)",
            "When is TMJ tomography specially useful? (Answer: When the patient cannot open the mouth, or with arthrography [p274].)"
        ]
    },
    {
        "id": "rad_r14_ct_principle_equipment",
        "title": "Computed Tomography: Principle, Indications, Gantry, X-ray Tube, Detectors and Scanning Geometry",
        "badge": "15-Mark Essay Model",
        "category": "Radiology: Advanced Imaging",
        "reading_time": "13 min read",
        "key_points": [
            "CT (also CAT scanning, Computed Axial Tomography) blends thin layer radiography (tomography) with computer synthesis (DMR Reference, p274).",
            "Collimated beam, exposures over an arc of 180 to 360 degrees; crystal or gas detectors replace film; data become a gray scale of tissue densities (p274).",
            "Equipment: X-ray gantry (tube, detector, ancillary components) and the computer system (p275).",
            "Gantry about 2-2.5 m high, 2-3 m wide, 0.5-1 m deep, 2000 kg; angles plus or minus 30 degrees; aperture usually 70 cm (p275).",
            "Focal spot 0.6-1.2 sq. mm; tube power 20-60 kW at 80-140 kV (p275-276).",
            "Detectors: scintillation (sodium iodide, caesium iodide) and gas ionization (xenon at 20-30 atm); source to detector distance usually 110 cm (p276).",
            "First scanner took hours per slice and days to reconstruct; multi-slice systems collect up to 4 slices in about 350 ms (p274)."
        ],
        "clinical_pearl": "Ask for CT when overlap hides the answer: orbit and nasoethmoidal fractures, skull base, tumor extent in the antrum or pterygoid region, and bone height and thickness before implants. It can separate tissues that differ in density by less than 1 percent.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Describe the principle, equipment, indications, advantages and limitations of computed tomography.
* **Short Notes (5 Marks each):** (a) CT gantry; (b) Detectors in CT; (c) Indications of CT in the maxillofacial region; (d) Shortcomings of conventional radiography overcome by CT.
* **Brief Answers (2 Marks each):** (1) What is CAT scanning; (2) Diameter of the gantry aperture; (3) Name two scintillation detectors; (4) Function of the detectors; (5) Who developed the first CT scanner.

### Formal Verbatim Text *(DMR Reference)*
> **CT as a blend:** "It is a radiographic technique that blends the concept of thin layer radiography (tomography) with computer synthesis." *(p274)*

> **CT:** "CT is a digital and mathematical imaging technique that creates tomographic sections where the tomographic layer is not contaminated by blurred structures from adjacent anatomy. It enables differentiation and quantification of both hard and soft tissues, and is a non invasive procedure." *(p274)*

> **Gantry:** "It is the moveable frame of the system having the X-ray tube, detectors and associated electronics. It is through the aperture in the gantry the patient passes backwards and forwards while lying on the table." *(p275)*"""
            },
            {
                "title": "2. Principle and Development",
                "content": """### Why Conventional Radiographs Fall Short *(DMR Reference, p274)*
Conventional radiography uses the attenuation of the beam to project a shadow onto an image receptor. These **shadowgraphs are a two-dimensional representation of a three-dimensional object**, so:
* Small lesions are not readily identified because of **overlapping and underlying anatomy**.
* **Image distortion** occurs because of unequal magnification effects.
* **Low contrast masses are poorly delineated**, since scatter contributes substantially to the image data.

### Principle of CT *(p274)*
1. CT combines two technologies: the existing **X-ray technology** and the sophisticated **technology of computers**.
2. The radiographic film is replaced by very sensitive **crystal or gas detectors**.
3. The patient lies between the X-ray source and the detectors. A series of exposures is made over an **arc of 180 to 360 degrees**, with the beam **collimated to determine the thickness of the slice**.
4. The detectors measure the intensity of the beam emerging from the patient and convert it into **digital data**, stored and manipulated by the computer.
5. The numerical information is converted into a **gray scale representing different tissue densities**, so a visual image is generated.
6. The image can be reformatted into tomographic sections and three dimensional planes, adjusted for optimal viewing, and gives highly accurate **quantitative information**.
7. The image scan is stored on **magnetic tape or optical discs**.

### Development *(p274)*
* The first scanner, developed by **Hounsfield** in his lab, took **several hours** to acquire the raw data for a single slice and **days to reconstruct** one image.
* The latest multi-slice systems (as stated in the book) collect **up to 4 slices in about 350 ms** and reconstruct a **512 x 512 matrix** image from millions of data points in **less than a second**. An entire chest (**forty 8 mm slices**) is scanned in **5 to 10 seconds**.
* During its **25-year history** CT has improved in speed, patient comfort and resolution. Faster scanning helps to eliminate motion artifacts such as breathing or peristalsis."""
            },
            {
                "title": "3. Indications",
                "content": """### Indications of CT *(DMR Reference, p274)*
1. Investigations of **intracranial diseases** including tumors, hemorrhage and infarcts.
2. Investigations of suspected **intracranial and spinal cord damage** following trauma to the head and neck.
3. Assessment of **fractures** involving the orbits and nasoethmoidal complex, the cranial base, the odontoid peg and the cervical spine.
4. **Tumor staging** - site, size and extent of benign and malignant tumors affecting the maxillary antra, the base of the skull, the pterygoid region, the pharynx and the larynx.
5. Investigations of tumors and tumor like discrete swellings, intrinsic and extrinsic to the **salivary glands**.
6. Investigation of the **TMJ**.
7. **Preoperative assessment of maxillary alveolar bone height and thickness** before inserting implants."""
            },
            {
                "title": "4. Equipment: Gantry, Table, Lights and Shielding",
                "content": """### Outline of Equipment *(DMR Reference, p275)*
* **The X-ray gantry**
  1. **X-ray tube:** stationary anode energized continuously, or rotating anode operated in impulse mode.
  2. **Radiation detector:** scintillation detectors or gas counters.
  3. **Ancillary components:** the mechanical system providing the motions required. CT sections are reconstructed from profile X-rays taken at different angles.
* **The computer system**

The X-ray unit functions as a **transmitter** and the data acquisition unit as a **receiver**; in commercial systems both are housed in the ring shaped gantry *(Fig. 14.2A)*.

### Gantry Data *(p275)*
| Item | Value | Why it matters |
| :--- | :--- | :--- |
| Height | 2-2.5 m | |
| Width | 2-3 m | |
| Depth | 0.5-1 m | |
| Weight | 2000 kg | |
| Angulation | **Plus or minus 30 degrees** off the perpendicular | Lets the operator achieve **coronal images** more readily |
| Aperture | Usually **70 cm** in diameter | A large aperture puts source and detectors farther apart, so the tube needs a significantly **higher output** for enough photon flux at the detectors (inverse square law) |

### Other Parts *(p275)*
| Part | Description |
| :--- | :--- |
| **Table** | Motorized, smooth movements; positions the patient to an exact anatomical position |
| **Patient alignment lights** | Usually high intensity **halogen bulbs** focussed as white light; nowadays **low intensity lasers** |
| **Shielding** | **Grids, collimators and filters**: shield against scattered radiation, define the scan slice, absorb the low-energy portion of the spectrum; protect patient and examiner |"""
            },
            {
                "title": "5. X-ray Production and Tube Alignment",
                "content": """### X-ray Production *(DMR Reference, p275-276)*
* The original **lathe cut bed scanner** of Hounsfield used an **isotope source (monochromatic beam)**. Its use was severely limited by the **low intensity beam**. Conventional stationary and rotating anode tubes overcame this. Rectification is similar to that of high powered conventional equipment.
* Contemporary **third and fourth generation** systems have scanning times **under 10 s**. Stationary anode tubes do not give sufficient output over such short exposures, so many manufacturers use a **rotating anode tube**, with a continuous beam or a **pulsed beam using the gating principle**.
* **Focal spot size: 0.6-1.2 sq. mm.** The reduced focal spot reduces the penumbra effect and the patient dose, with efficient cooling of the tube.
* **Variable focal spots:** volumes needing good **low-contrast resolution** are scanned with a **large focal spot and high power**; **high resolution images with thin slices** require a **small focal spot**.
* **Power rating 20-60 kW at 80-140 kV.** Maximum power can be used for a limited time only, limited by the anode and the generator; power is reduced for long scans to prevent overloading. **Multi-row detector systems** have practically excluded this limitation because they use the available tube power more efficiently.

### Tube Alignment *(p276)*
Critical in CT. Misalignment causes severe image degradation:
* **Rotating system:** concentric **rings** within the scan.
* **Translate/rotate system:** linear **streaks**."""
            },
            {
                "title": "6. Detectors and Scanning Geometry",
                "content": """### Detectors *(DMR Reference, p276-277; Figs 14.2B and C)*
* Situated **opposite the X-ray tube**; equivalent to the **cassette and film** in conventional radiography.
* They convert incident X-rays of varying intensity to **electric signals**. These analog signals are **amplified and converted to digital pulses**.
* The data from the patient is a very weak attenuated beam, which must be changed into a signal the computer can understand.
* **Source to detector distance is usually 110 cm.** The tube patient distance can be reduced so that all the detectors are used.

| Listing in the book | Members |
| :--- | :--- |
| **Types of detectors** | Sodium iodide; calcium fluoride (efficiency rate 80%); bismuth germinate (efficiency rate 80%) |
| **1. Scintillation detectors** | For example sodium iodide and caesium iodide |
| **2. Gas ionization** | For example **xenon gas**, may be pressurized to **20-30 atm** to improve sensitivity; used in **third generation** systems |
| **UFC (Ultra Fast Ceramic)** | Excellent material properties, dramatically improve image quality (Fig. 14.2B) |

**Multi-row detector:** uses the radiation from the tube more efficiently than single-row detectors. Several slices are scanned simultaneously, so scan time is reduced or the smallest details are scanned within practicable times. In **adaptive array detectors** the inner rows are very narrow and become wider towards the outer edges in the **z-direction (longitudinal axis of the body)**. Collimation with electronic interconnection gives flexible slice thickness, and the unused space taken by detector septa is minimized.

### Scanning *(p277)*
Scanning starts the CT image. Beams from one or several small sources pass through the body and are intercepted by detectors, which produce **electrical impulses proportional to the beam intensity**. That intensity depends on:
1. The energy of the X-ray source.
2. The distance between the source and the detector.
3. The attenuation of the beam by the material in the object.

In its simplest form a CT scanner is a radiographic tube emitting a **finely collimated, fan-shaped beam** directed to a series of scintillation detectors or ionization chambers.

### Mechanical Geometry *(p277; Figs 14.3A to C, 14.4A and B)*
| Type | Movement |
| :--- | :--- |
| **Rotate-rotate** | Tube and detector array revolve synchronously about the patient |
| **Incremental scanners** | Detectors form a continuous fixed ring (as many as **1000 detectors**); only the tube moves in a circle within it |
| **Spiral or helix scanners** | The gantry revolves while the table continuously advances: continuous spiral data, multiplanar reconstructions, **reduced examination time and reduced radiation dose** |"""
            },
            {
                "title": "7. High-Yield Viva Pearls & Must-Draw",
                "content": """* **CT = tomography + computer** (p274).
* **Gantry aperture 70 cm; tilt plus or minus 30 degrees; 2000 kg** (p275).
* **Focal spot 0.6-1.2 sq. mm; 80-140 kV; 20-60 kW** (p275-276).
* **Xenon at 20-30 atm** (p276). **Source to detector 110 cm** (p276).
* **Misaligned tube: rings (rotating), streaks (translate/rotate)** (p276).

**Must-draw:** gantry with tube and detector arc on either side of the patient, table, computer and console in a chain. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Conventional Radiography versus CT (DMR p274)",
                "headers": ["Feature", "Conventional radiograph", "CT"],
                "rows": [
                    ["Image", "Two-dimensional shadowgraph of a three-dimensional object", "Tomographic sections, not contaminated by adjacent anatomy"],
                    ["Receptor", "Film", "Sensitive crystal or gas detectors"],
                    ["Low contrast masses", "Poorly delineated because of scatter", "Hard and soft tissues differentiated and quantified"],
                    ["Magnification", "Unequal, causes distortion", "Accurate quantitative information"]
                ]
            },
            {
                "title": "Scintillation versus Gas Ionization Detectors (DMR p276)",
                "headers": ["Feature", "Scintillation", "Gas ionization"],
                "rows": [
                    ["Example", "Sodium iodide, caesium iodide", "Xenon"],
                    ["Special point", "Crystal detectors", "Pressurized to 20-30 atm to improve sensitivity"],
                    ["Use", "Listed first in the equipment outline", "Third generation systems"]
                ]
            }
        ],
        "must_draw": "CT system: gantry with X-ray tube, collimated fan beam, patient on the table, detector arc, then computer, console and storage.",
        "viva_questions": [
            "What is CAT scanning? (Answer: Computed Axial Tomography, another name for CT [p274].)",
            "What does CT blend? (Answer: Thin layer radiography, that is tomography, with computer synthesis [p274].)",
            "Over what arc are exposures made? (Answer: 180 to 360 degrees [p274].)",
            "What decides the slice thickness? (Answer: Collimation of the X-ray beam [p274].)",
            "Who developed the first CT scanner? (Answer: Hounsfield [p274].)",
            "List three CT indications in the maxillofacial region. (Answer: Fractures of the orbit and nasoethmoidal complex, tumor staging in the antrum, implant bone assessment [p274].)",
            "What is the gantry? (Answer: The moveable frame holding the X-ray tube, detectors and associated electronics [p275].)",
            "Gantry aperture diameter? (Answer: Usually 70 cm [p275].)",
            "How far can the gantry tilt and why? (Answer: Plus or minus 30 degrees, to achieve coronal images [p275].)",
            "Why is a very large aperture a problem? (Answer: Source and detectors are farther apart, so the tube needs a higher output, by the inverse square law [p275].)",
            "Functions of shielding in CT? (Answer: Shield against scatter, define the slice, absorb low-energy X-rays [p275].)",
            "Why did the isotope source fail? (Answer: Low intensity beam [p275].)",
            "Focal spot size? (Answer: 0.6-1.2 sq. mm [p275].)",
            "Which focal spot for low-contrast resolution? (Answer: Large focal spot with high power [p276].)",
            "Effect of tube misalignment? (Answer: Concentric rings in rotating systems, linear streaks in translate/rotate systems [p276].)",
            "Name two classes of detectors. (Answer: Scintillation and gas ionization [p276].)",
            "What is the source to detector distance? (Answer: Usually 110 cm [p276].)",
            "How do adaptive array detectors differ? (Answer: Rows are narrow at the center and wider towards the outer edges in the z-direction [p277].)",
            "What are incremental scanners? (Answer: A fixed detector ring with only the tube rotating [p277].)"
        ]
    },
    {
        "id": "rad_r14_ct_scan_parameters_dose",
        "title": "CT Scanning Parameters (Collimation, Increment, Pitch, Rotation Time, mAs), Patient Preparation, Positioning and Radiation Dose",
        "badge": "15-Mark Essay Model",
        "category": "Radiology: Advanced Imaging",
        "reading_time": "11 min read",
        "key_points": [
            "Parameters that determine image quality: collimation, increment, pitch, rotation time and mAs (DMR Reference, p277-280).",
            "Pitch = table feed per rotation / collimation (single-row); good quality between 1 and 2; pitch above 1 reduces the dose (p278).",
            "Clinically useful overlap 30-50%; overlap of up to 90% can be achieved in spiral CT without increasing the dose (p278).",
            "Ultra modern systems need 0.4 seconds for one rotation (p279).",
            "Higher mAs reduces image noise and improves detection of low contrast (p280).",
            "Patient fasts 4 hours before the scan to reduce vomiting; metal and dense articles are removed (p280).",
            "Routine axial head: 10 degrees to the scan plane, 1 cm below the skull base to the vertex, 10 mm slices (p280).",
            "CARE Dose can reduce the dose by as much as 56% (p281)."
        ],
        "clinical_pearl": "Take out dentures, earrings, hairpins and hearing aids before a head CT. One forgotten metal article can streak across the whole slice and make the scan diagnostically useless.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Discuss the scanner parameters that determine CT image quality, and the factors that decide radiation dose to the patient in CT.
* **Short Notes (5 Marks each):** (a) Pitch; (b) Collimation in CT; (c) Increment and overlapping reconstruction; (d) Preparation and positioning of the patient for head and neck CT; (e) CARE Dose.
* **Brief Answers (2 Marks each):** (1) Define pitch; (2) What is effective mAs; (3) What is Reid's base line; (4) Advantages of a short rotation time; (5) Why must the patient fast.

### Formal Verbatim Text *(DMR Reference)*
> **Pitch:** "pitch = table feed per rotation /collimation" *(p278, single-row systems)*

> **Increment:** "The increment determines the distance between images reconstructed from a data volume." *(p278)*

> **Rotation time:** "Rotation time is the time interval needed for a complete 360 degree rotation of the tube-detector system around the patient." *(p279)*

> **mAs:** "The mAs value (e.g. 100 mAs) is the product of the tube current (e.g. 200 mA) and the rotation time (e.g. 0.5 second)." *(p279)*

> **Radiographic base line:** "A line drawn from the outer canthus of the eye to the midpoint of the external auditory meatus." *(p280)*

> **Reid's base line:** "a line drawn from the lower border of the orbits to the superior border of the external auditory meatus" *(p280)*"""
            },
            {
                "title": "2. Collimation, Increment and Pitch",
                "content": """### Collimation *(DMR Reference, p278)*
The beam is shaped by special diaphragms called **collimators**.

| Collimator | Position | Function |
| :--- | :--- | :--- |
| **Source collimator** | Directly in front of the X-ray tube | Reduces the beam to the maximum required **fan beam**; determines the **emitted dose** |
| **Detector collimator** | Directly in front of the detectors | Shields the detector against **scattered radiation**, preventing artifacts |

* Collimation and focal size determine the **quality of the slice profile**.
* From multislice data, images can be reconstructed with a slice thickness **equal to or larger than the detector collimation**. Example: 5 mm collimation allows slices of 5 mm or more. The widest range of choices is offered by **spiral CT using multidetector systems**.

### Increment *(p278; Figs 14.4C and D)*
* **Sequential CT:** overlapping images are obtained only if the table feed between two sequences is **smaller than the collimated slice thickness**; this **increases the patient dose**.
* **Spiral CT:** the increment is freely selectable as a **reconstruction parameter**, so overlap is chosen retrospectively **without increasing the dose**.
* **Advantages of overlapping reconstructions:** better image quality due to **lower noise**, and easier and more accurate diagnosis of **small structures**.

**Worked example:** a 100 mm range acquired in spiral mode with 10 mm collimation.
| Increment | Result |
| :--- | :--- |
| 10 mm | Contiguous 10 mm slices reconstructed every 10 mm |
| 5 mm | 10 mm slices every 5 mm; **overlap 50%** |

With an appropriate increment, **90% overlap** can be achieved. **Clinically useful overlap is 30-50%.**

### Pitch *(p278-279; Fig. 14.4E)*
* An important factor in spiral scanning is the **table feed per rotation**. The larger the feed, the faster (fewer rotations) a region is scanned; **too large a feed impairs image quality**.
* **Single-row systems:** pitch = table feed per rotation / collimation. Good quality with a **pitch between 1 and 2**. **Dose is significantly reduced if pitch is above 1.**
* **Multi-row systems:** pitch cannot yet be defined clearly. With collimation 4 x 2.5 mm and table feed 10 mm:
  * First possibility: 10 mm / (4 x 2.5 mm) = **1**
  * Second possibility: 10 mm / 2.5 mm = **4**
  * To avoid misunderstanding, the term **"feed per rotation"** is used on the user interface."""
            },
            {
                "title": "3. Rotation Time and mAs",
                "content": """### Rotation Time *(DMR Reference, p279)*
It affects the spiral scan length, and so the coverage of the scan range in a given time. Ultra modern systems need only **0.4 seconds** for one rotation. **Advantages of a short rotation time:**
1. A longer spiral scan can be acquired in the same scan time.
2. The same volume and slice thickness can be scanned in less time.
3. Motion artifacts are eliminated.
4. Savings on contrast media through shorter examination times.
5. Reduced patient discomfort, since less contrast medium is required.

A **subsecond rotation time** is recommended for short examinations or large regions, and especially for constantly moving organs such as the **heart**.

### mAs *(p279-280)*
* **mAs = tube current x rotation time.** Example: 200 mA x 0.5 second = 100 mAs.
* **Effective mAs (multi-row systems):** tube current x exposure time for one slice, where exposure time = **rotation x collimation / feed per rotation**.
* The selected **mAs and tube voltage determine the dose**; the mAs chosen depends on the type of examination.
* **Higher mAs reduces image noise** and improves detectability of lower contrasts.

| Region | Examples | Needs |
| :--- | :--- | :--- |
| **Low contrast (soft tissue)** | Abdomen, brain | **Higher dose and larger slice thickness** |
| **High contrast** | Bones, lungs, contrast studies of vessels | **Lower dose and thinner slices** |"""
            },
            {
                "title": "4. Preparation and Positioning for Head and Neck CT",
                "content": """### Preparation *(DMR Reference, p280)*
* Often minimal. Remove outdoor coats and cardigans, **false teeth, wigs, earrings, hairpins and hearing aids**. Some of these produce **high density radiopaque streaking** that may make the scan diagnostically useless.
* The patient **fasts for 4 hours** before the scan to reduce vomiting.

### Four Basic Positions for CT of the Head *(p280)*
1. Posterior fossa
2. Pituitary fossa, orbits and internal auditory meatus
3. Routine head studies - **Axial** (Fig. 14.5A)
4. Routine head studies - **Coronal** (Fig. 14.5B)

### Reference Base Lines *(p280)*
| Line | From | To |
| :--- | :--- | :--- |
| **Radiographic base line** | Outer canthus of the eye | Midpoint of the external auditory meatus |
| **Reid's base line** | Lower border of the orbits | Superior border of the external auditory meatus |

### Routine Axial Head Study *(p280)*
1. Position at **10 degrees to the scan plane**.
2. Form a **scout view** of the area.
3. Start **1 cm below the base of the skull** and continue through the **vertex**.
4. **10 mm slice thickness and 10 mm increments**, pre- and postcontrast.

### Coronal Scans *(p280)*
1. Patient lies **prone or supine with the head flexed or extended** so that the beam falls **perpendicular to the orbitomeatal line**.
2. The position is uncomfortable for any length of time and impossible in some patients. Stabilize with **coronal head supports** or table or shoulder supports.
3. If neck stiffness, trauma or cervical spine degeneration prevents the correct base line, use **reformatted axials** or **gantry angulation**."""
            },
            {
                "title": "5. Radiation Dose and CARE Dose",
                "content": """### Factors Deciding Patient Dose *(DMR Reference, p280-281)*
| A. Inherent design feature | Effect |
| :--- | :--- |
| Type of X-ray tube | **Stationary anode gives a higher dose** |
| Collimation | Reduces the dose; less penumbra reduces overlap of the dose |
| Beam splitting device | Reduces the dose |
| Tube patient-detector distance | **Shorter distance, higher dose** |
| Detectors | Depends on their efficiency |

| B. Radiographic technique | Effect |
| :--- | :--- |
| High kVp | Increases the dose |
| Patient positioning | With some scanners the position within the scan field increases the dose |
| Slice thickness | Thin slices for high spatial resolution need an increase in kVp to keep enough photons, which **increases the dose** |
| Slice spacing | **A larger gap between slices reduces the dose** by reducing overlap |
| Specialized examinations | May increase the overall dose compared with routine scanning |

### CARE Dose Technical Measures Package *(p281)*
**CARE = Combined Applications to Reduce Exposure.** It guarantees shorter examinations, the lowest possible exposure and images of excellent quality. During **each rotation the radiation is continuously measured and modulated** according to the current attenuation level, so the dose varies with the patient's anatomy and is reduced by **as much as 56%**."""
            },
            {
                "title": "6. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Pitch 1 to 2 for good quality; above 1 saves dose** (p278).
* **Overlap 30-50% is clinically useful** (p278).
* **0.4 s rotation** (p279). **200 mA x 0.5 s = 100 mAs** (p279).
* **Fast for 4 hours** (p280).
* **Axial: 10 degrees, 1 cm below skull base to vertex, 10 mm / 10 mm** (p280).
* **CARE Dose: up to 56% less** (p281).

**Must-draw:** contiguous slices (10 mm increment) beside overlapping slices (5 mm increment), and helices of low and high pitch, with the pitch formula. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Overlap in Sequential versus Spiral CT (DMR p278)",
                "headers": ["Feature", "Sequential CT", "Spiral CT"],
                "rows": [
                    ["How overlap is obtained", "Table feed smaller than the collimated slice", "Increment chosen at reconstruction"],
                    ["When decided", "Before scanning", "Retrospectively, freely"],
                    ["Dose", "Increased", "Not increased"]
                ]
            },
            {
                "title": "Source versus Detector Collimator (DMR p278)",
                "headers": ["Feature", "Source collimator", "Detector collimator"],
                "rows": [
                    ["Position", "In front of the X-ray tube", "In front of the detectors"],
                    ["Main job", "Forms the fan beam and sets emitted dose", "Blocks scattered radiation, prevents artifacts"]
                ]
            }
        ],
        "must_draw": "Increment and pitch: 10 mm slices at 10 mm increment (contiguous) and 5 mm increment (50 percent overlap); two helices showing small and large table feed, with pitch = table feed per rotation / collimation.",
        "viva_questions": [
            "Define pitch. (Answer: Table feed per rotation divided by collimation, for single-row systems [p278].)",
            "What pitch gives good image quality? (Answer: Between 1 and 2 [p278].)",
            "What does pitch above 1 do to dose? (Answer: Reduces it significantly in single-row systems [p278].)",
            "Why is pitch ambiguous in multi-row CT? (Answer: 10 mm feed with 4 x 2.5 mm collimation can be read as 1 or 4 [p279].)",
            "What is the increment? (Answer: The distance between images reconstructed from a data volume [p278].)",
            "Clinically useful overlap? (Answer: 30-50 percent [p278].)",
            "Benefit of overlapping reconstruction? (Answer: Lower noise and better diagnosis of small structures [p278].)",
            "What does the source collimator do? (Answer: Shapes the fan beam and determines the emitted dose [p278].)",
            "What does the detector collimator do? (Answer: Shields the detectors from scattered radiation [p278].)",
            "Rotation time of ultra modern CT? (Answer: 0.4 seconds [p279].)",
            "How is effective mAs calculated? (Answer: Tube current x rotation time x collimation / feed per rotation [p279].)",
            "What does higher mAs do? (Answer: Reduces noise and improves detection of lower contrasts [p280].)",
            "Which tissues need larger slice thickness and a higher dose? (Answer: Low contrast soft tissue such as abdomen and brain [p280].)",
            "Why fast 4 hours? (Answer: To reduce vomiting [p280].)",
            "What is the radiographic base line? (Answer: Outer canthus of the eye to the midpoint of the external auditory meatus [p280].)",
            "What is Reid's base line? (Answer: Lower border of the orbits to the superior border of the external auditory meatus [p280].)",
            "How does the beam meet the orbitomeatal line in coronal scans? (Answer: Perpendicular [p280].)",
            "Does a shorter tube to patient distance reduce dose? (Answer: No, it raises the dose [p280].)",
            "Expand CARE Dose. (Answer: Combined Applications to Reduce Exposure; reduces dose by as much as 56 percent [p281].)"
        ]
    },
    {
        "id": "rad_r14_ct_display_hounsfield",
        "title": "CT Image Display: Consoles, Pixel, Voxel, Hounsfield Units, Partial Volume Effect, Filters and Windowing",
        "badge": "15-Mark Essay Model",
        "category": "Radiology: Advanced Imaging",
        "reading_time": "12 min read",
        "key_points": [
            "Pixel = square of the image matrix (about 0.1 mm); voxel = volume element (length about 1 to 2 mm, set by beam width) (DMR Reference, p282).",
            "CT number: air -1000, water 0, dense bone +1000 (p282).",
            "H = 1000 x (mu tissue - mu water) / mu water (p283).",
            "Partial volume effect: two densities in one slice are averaged in the voxel (p282).",
            "Table 14.2 bone quality: D1 1250, D2 850-1250, D3 350-850, D4 150-350, D5 below 150 HU (p282).",
            "Window width = range of CT numbers displayed; window level = usually the central CT number (p283).",
            "Three consoles: operating, reporting, independent. Three function buttons: scan, display, manage (p281)."
        ],
        "clinical_pearl": "Before placing an implant, read the Hounsfield value of the site against Table 14.2: 850-1250 HU is D2 bone, 150-350 HU is D4. Remember that values vary between machines and that a voxel straddling bone and soft tissue gives a false average.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** What are Hounsfield units? Describe how a CT image is displayed and manipulated.
* **Short Notes (5 Marks each):** (a) Hounsfield units; (b) Pixel and voxel; (c) Partial volume effect; (d) Windowing; (e) CT consoles; (f) Reconstruction filters.
* **Brief Answers (2 Marks each):** (1) CT number of air, water and dense bone; (2) Define window width; (3) Define window level; (4) CT number of D2 bone; (5) What is an algorithm in CT.

### Formal Verbatim Text *(DMR Reference)*
> **CT numbers:** "CT numbers, also known as Hounsfield units, may range from -1000 to + 1000, each constituting a different level of optical density. The scale of relative densities is based on air (-1000), water (0) and dense bone (+1000)." *(p282)*

> **Voxel and pixel:** "The CT image is recorded and displayed as a matrix of individual blocks called 'voxels' (volume elements). Each square of the image matrix is a pixel." *(p282)*

> **Partial volume effect:** "When the tissue is scanned (cut) two different densities may occur in one single slice; the average of these two densities is represented on the displayed image. Therefore, the voxel, in this case, is the average of two densities - this is termed the partial volume effect - and may lead to discrepancies when studying CT numbers." *(p282)*

> **Algorithm:** "The algorithm can be defined as the mathematical formula used to process the scan data into the final image. The term kernel is also used." *(p282)*

> **Windowing:** "'Windowing' is the term used for the method of varying the density and the contrast." *(p283)*

> **Window width and level:** "The window width is the range of CT-numbers we select for display and the window level is, usually but not always, the central CT-number about which the window is chosen." *(p283)*"""
            },
            {
                "title": "2. Computer, Consoles and Function Buttons",
                "content": """### Computer and Subsystems *(DMR Reference, p281)*
* The CT image is a **digital image**, reconstructed by the computer from the transmission data of multiple projections.
* Several microprocessors (for example for the generator, imaging cameras and viewing consoles) work under the **central processing unit**, which communicates with the radiographer through the operator's console. It performs **input, storage, control, processing and output**.
* The subsystem most closely associated with it is the **disc drive**, which stores the programs for day to day running.

### Three Consoles *(p281)*
| Console | Function |
| :--- | :--- |
| **1. Operating** | The operator controls the overall system |
| **2. Reporting** | Displays the image for the radiologist or physician |
| **3. Independent** | Has its own central processing unit and disc drive; may be linked to the main system for image transfer. The operating and reporting consoles are usually linked to the main system |

### Three Main Function Buttons: Scan, Display, Manage *(p281-284)*
**Scan**
* **Patient's identification:** patient's name, referring person, radiologist, radiographer, area under investigation.
* **Radiographic technique factors:** kVp (**120-140 kVp**), mA, scan speed, slice thickness, pixel and matrix size, partial volume effect, scan field size (**for head 25 cm**), algorithm used.

**Display** facilities:
| Facility | Use |
| :--- | :--- |
| a. Grid application | Centers the patient exactly in the scan field |
| b. Region of interest | Quantifies the CT value over a specific area |
| c. Image flip | View the image conventionally with left and right clearly indicated |
| d. Magnification | Closer view of an area under suspicion |
| e. Multiple image | Many images at once; compares pre and post intravenous contrast |
| f. Annotated display | Text on the image for teaching or a subtle finding |
| g. Measure | Accurate measurement of organs or pathology |
| h. Dual window level | Tissues of different densities on the same image |
| i. Image location | Marks slices on the scout view |
| j. Histograms | Plot blood flow through an organ, or check patency of an artery |

**Manage** controls the "housekeeping" routines. **Storage:** the system disc may hold **in excess of 1000 images**, short-term only; full discs are discarded or moved to **magnetic tape, floppy disk or hard copy film** *(p284)*."""
            },
            {
                "title": "3. Pixels, Voxels and Hounsfield Units",
                "content": """### Pixel *(DMR Reference, p281-282)*
The penetration profile is stored in the computer, which calculates the density or absorption at points on a grid formed by the intersections of penetrating profiles. **Pixel size is determined by:** the geometry of the scan; the frequency and spacing of measurements; the number of penetration profiles; the size of the X-ray source and detector.

| Element | Size | Determined by |
| :--- | :--- | :--- |
| **Pixel** | About **0.1 mm** | Partly the computer program |
| **Voxel (length)** | About **1 to 2 mm** | Width of the X-ray beam, controlled by the **prepatient and postpatient collimators**; analogous to the tomographic layer in film tomography |

### Hounsfield Unit *(p282-283)*
Each number represents the **linear attenuation coefficient** of that volume of tissue. The computer normalises the value to **water** and scales it:

**H = 1000 x (mu m - mu water) / mu water**

where mu m and mu water are the linear attenuation coefficients of the tissue and of water; the CT number of water is therefore **zero**. Numbers may vary from one machine to another.

### Table 14.1: Tissue Characterization *(p282)*
| Tissue | Hounsfield units | Tissue | Hounsfield units |
| :--- | :--- | :--- | :--- |
| Air | -1000 | Dentine | 1600-2400 |
| Water | 0 | Enamel | 2500-3000 |
| Muscle | 35-70 (first entry); 50 (second entry) | Lung | -300 |
| Fibrous tissue | 60-90 | Fat | -90 |
| Cartilage | 80-130 | White matter | 30 |
| Trabecular bone | 300-500 | Gray matter | 40 |
| Cortical bone | 600-3000 | | |

The text gives the scale as -1000 to +1000, while the table lists cortical bone, dentine and enamel above +1000. **Answer:** air -1000, water 0, dense bone about +1000; enamel goes higher.

### Table 14.2: Bone Quality *(p282)*
| Density | Hounsfield units |
| :--- | :--- |
| **D1** | 1250 (printed without a "greater than" sign) |
| **D2** | 850-1250 |
| **D3** | 350-850 |
| **D4** | 150-350 |
| **D5** | <150 |"""
            },
            {
                "title": "4. Filters (Algorithms, Kernels)",
                "content": """### Filters *(DMR Reference, p282; Figs 14.6A and B)*
* The operator can choose a filter to enhance **soft tissue features or bone detail**. The image can be post-processed with a different filter after the scan **without rescanning the patient**. Filter choice has a **major impact on image quality**.
* **X-ray CT:** Ramachandran and Lakshminarayanan (**Ram-Lak**), and **Shepp and Logan**.
* **SPECT:** **Butterworth, Hanning and Metz**.
* The **ramp filter** compensates for artefacts of simple back projection, but not for increasing noise with increasing spatial frequency. The **Ram-Lak** is a ramp filter that leaves all frequencies unchanged except those above a cut-off, which are eliminated. Most other filters suppress higher frequencies to varying degrees.
* **Bone filter:** subtle **edge enhancement**. **Soft tissue filter:** smoother image *(Fig. 14.6)*.
* The same reconstruction algorithms can be applied to gamma camera images (**SPECT**) and positron-emitting radioisotopes (**PET**)."""
            },
            {
                "title": "5. Windowing",
                "content": """### Window Width and Window Level *(DMR Reference, p283-284; Figs 14.7 and 14.8)*
The highest number is assigned to **white** and the lowest to **black**, with a linear scale between. Air is displayed black and cortical bone relatively bright.

| Change | Effect as described in the book |
| :--- | :--- |
| **Low window level** | Bone appears white and air black; high contrast image, mostly black and white with very little grey scale; **gas/air filled structures seen in greater detail** |
| **Raising the window level** | Visualisation of fat, then water; some soft tissue structures become apparent |
| **Raising it further** | Image darkens; soft tissue appears dark and **dense bone appears at a level that can be viewed** |
| **Increasing the window width** | **Less contrast** within the image |
| **Narrow window** | High contrast; image appears **noisier** because the gray scale is spread over a narrow range of CT numbers |

### Printed Examples *(p284)*
| Figure | Level | Width | Shows |
| :--- | :--- | :--- | :--- |
| 14.7A (liver) | 50 | 200 | Greater contrast, noisier |
| 14.7B (liver) | 50 | 400 | Less contrast, less noisy |
| 14.8A (chest) | -600 | 1700 | Lung tissue more clearly |
| 14.8B (chest) | -60 | 400 | Highlights pulmonary metastases |"""
            },
            {
                "title": "6. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Air -1000, water 0, dense bone +1000** (p282).
* **Fat -90, lung -300, muscle 35-70, trabecular bone 300-500** (p282).
* **D1 1250; D2 850-1250; D3 350-850; D4 150-350; D5 <150** (p282).
* **Pixel 0.1 mm; voxel 1-2 mm** (p282).
* **Wide window = low contrast; narrow window = high contrast and noise** (p284).

**Must-draw:** Hounsfield scale from air to enamel with a window bracket marked "width" and its center marked "level", beside a pixel and a voxel. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Pixel versus Voxel (DMR p282)",
                "headers": ["Feature", "Pixel", "Voxel"],
                "rows": [
                    ["Meaning", "Square of the image matrix", "Volume element, individual block"],
                    ["Size", "About 0.1 mm", "Length about 1 to 2 mm"],
                    ["Determined by", "Partly the computer program", "Width of the X-ray beam (collimators)"]
                ]
            },
            {
                "title": "Window Width versus Window Level (DMR p283-284)",
                "headers": ["Feature", "Window width", "Window level"],
                "rows": [
                    ["Meaning", "Range of CT numbers displayed", "Usually the central CT number"],
                    ["Increase it", "Less contrast", "Image darkens; dense bone becomes viewable"],
                    ["Decrease it", "More contrast, noisier", "Air filled structures seen in greater detail"]
                ]
            }
        ],
        "must_draw": "Hounsfield scale with air, lung, fat, water, muscle, trabecular bone, cortical bone and enamel; window width and level bracket; pixel and voxel blocks.",
        "viva_questions": [
            "What is a Hounsfield unit? (Answer: The CT number, the linear attenuation coefficient of a tissue scaled relative to water [p282-283].)",
            "CT numbers of air, water and dense bone? (Answer: -1000, 0 and +1000 [p282].)",
            "Write the formula of the CT number. (Answer: H = 1000 x (mu tissue - mu water) / mu water [p283].)",
            "What is a pixel? (Answer: Each square of the image matrix, about 0.1 mm [p282].)",
            "What is a voxel? (Answer: A volume element; length about 1 to 2 mm, set by beam width [p282].)",
            "What is the partial volume effect? (Answer: Two densities in one slice are averaged in the voxel, giving misleading CT numbers [p282].)",
            "CT number of fat? (Answer: -90 [p282].)",
            "CT number of enamel? (Answer: 2500-3000 [p282].)",
            "CT number of D3 bone? (Answer: 350-850 [p282].)",
            "Name two filters used in X-ray CT. (Answer: Ram-Lak and Shepp and Logan [p282].)",
            "Name filters used in SPECT. (Answer: Butterworth, Hanning and Metz [p282].)",
            "What does a bone filter do? (Answer: Subtle edge enhancement [p283].)",
            "Define windowing. (Answer: The method of varying the density and the contrast [p283].)",
            "What happens when the window width increases? (Answer: Less contrast is apparent [p284].)",
            "Why does a narrow window look noisier? (Answer: The gray scale is spread over a narrow range of CT numbers [p284].)",
            "Name the three consoles. (Answer: Operating, reporting and independent [p281].)",
            "Name the three main function buttons. (Answer: Scan, display and manage [p281].)",
            "Scan field size for the head? (Answer: 25 cm [p281].)",
            "Use of region of interest? (Answer: Quantifies the CT value over a specific area [p283].)"
        ]
    },
    {
        "id": "rad_r14_ct_generation_artifacts",
        "title": "CT Image Generation (Back Projection and Convolution), CT Artifacts, Advantages and Limitations",
        "badge": "15-Mark Essay Model",
        "category": "Radiology: Advanced Imaging",
        "reading_time": "9 min read",
        "key_points": [
            "Acquisition: a needle-like beam scans linearly to give an attenuation profile (projection), repeated through 180 degrees (DMR Reference, p285).",
            "Simple back projection blurs the image; a high-pass filter (kernel) applied before back projection, called convolution, gives a sharp image (p285).",
            "Artifacts are system related (tube, detectors, operator's fault) or patient related (motion, high density, poor positioning) (p285-286).",
            "CT distinguishes tissues that differ in density by less than 1 percent (p286).",
            "Limitations: blurring, resolution limited by pixel size, metal streaks, very expensive (p286)."
        ],
        "clinical_pearl": "Fillings, surgical clips, shunts, hairpins and hearing aids all streak a head CT. For this reason the book advises against using CT for long-term monitoring of implant prostheses.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Describe how a CT image is generated. Add a note on CT artifacts, advantages and limitations.
* **Short Notes (5 Marks each):** (a) CT artifacts; (b) Filtered back projection; (c) Advantages of CT; (d) Limitations of CT.
* **Brief Answers (2 Marks each):** (1) Define a CT artifact; (2) What is convolution; (3) Name three high density artifacts; (4) What is an attenuation profile; (5) Why is bolus material packed around the patient.

### Formal Verbatim Definition *(DMR Reference)*
> **CT artifacts:** "CT artifacts can be defined as image degradation due to either physical, mechanical or computer malfunction or to the physical state or condition of the patient." *(p285)*"""
            },
            {
                "title": "2. Image Generation",
                "content": """### Acquisition *(DMR Reference, p285; Fig. 14.9)*
1. The object (in the simplest case a round cylinder) is **linearly scanned by a thin, needle-like beam**.
2. This gives a shadow image, the **"attenuation profile" or "projection"**, recorded by the detector and image processor.
3. The tube and detector rotate by a small angle and the object is scanned again from another direction.
4. The procedure is repeated until the object has been scanned for a **180 degree rotation**.

### Display *(p285)*
1. **Simple back projection:** each attenuation profile is added up in the image memory along the scanning direction. The image is **blurred**, because each object contributes to its own display and also influences the image as a whole. This is visible after only **3 projections**.
2. **High-pass filter (kernel):** each profile is filtered **before** back projection, producing overshoot and undershoot at the edges of the object. The mathematical operation is called **convolution**.
3. The convolved profiles are added up in the image memory to give a **sharp image**."""
            },
            {
                "title": "3. Artifacts: Causes and Corrections",
                "content": """### I. System Related Artifacts *(DMR Reference, p285)*
| Source | Cause |
| :--- | :--- |
| **X-ray tube** | Quality or quantity of photons varies, mainly from **ageing of the tube**; physical damage to rotor bearings, glass insert, anode surface or filament |
| **Detectors** | Elements not geometrically aligned with the tube, so only part of the attenuated beam is collected; incorrect calibration; circuit malfunction |
| **Operator's fault** | Incorrect technique, for example **wrong size wedges** on second generation scanners |

### II. Patient Related Artifacts *(p285-286)*
| Source | Examples | Prevention |
| :--- | :--- | :--- |
| **Patient motion** | Patient movement; cardiac motion; peristalsis; breathing or swallowing | Faster scanning helps (p274) |
| **High density artifacts** (head or brain) | Fillings in the teeth; surgical flaps or clips; surgical shunts; hair pins or grips; hearing aids | Remove removable articles before the scan (p280) |
| **Poor patient positioning** | Patient too far left, right, high or low in the scan field | The computer ideally needs a **circular subject**: pack **bolus material** around the patient; keep the patient in the **isocentre** |"""
            },
            {
                "title": "4. Advantages and Limitations of CT",
                "content": """### Advantages *(DMR Reference, p286)*
1. Structural relationships of hard and soft tissues are observed directly; tissues differing in physical density by **less than 1 percent** are distinguished.
2. Images can be rotated and structural components added or subtracted, so relationships can be studied.
3. Contiguous structures can be separated and normally hidden surfaces examined in detail.
4. Accurate **linear and volumetric measurements**.
5. Changes in these measurements are followed by sequential scans (for example **remodeling of bone**).
6. Eliminates superimposition of structures outside the area of interest.
7. One procedure (multiple contiguous or one helical scan) can be viewed in the **axial, coronal or sagittal planes** (multiplanar reformatted imaging).

### Limitations *(p286)*
1. Pixels are discrete subdivisions of space, so **blurring is much greater** than in conventional radiographic systems.
2. Resolution is limited by the pixel, generally larger than the silver specks of conventional radiographs.
3. Detail is not as fine as on other radiographs.
4. Use in **longitudinal monitoring of implant prosthesis is limited and contraindicated**, because metal artifact would obscure the information.
5. Metallic objects such as fillings produce marked **streak artifacts**.
6. The equipment is **very expensive**."""
            },
            {
                "title": "5. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Back projection alone = blur; convolution first = sharp** (p285).
* **Two artifact groups: system and patient related** (p285).
* **Bolus material and isocentre prevent positioning artifacts** (p286).
* **Less than 1 percent density difference is detectable** (p286).

**Must-draw:** a flow chart: scan, attenuation profile, rotate and repeat through 180 degrees, filter (convolution), back project, sharp image; with simple back projection leading to a blurred image. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Simple versus Filtered Back Projection (DMR p285)",
                "headers": ["Feature", "Simple back projection", "Filtered (convolved) back projection"],
                "rows": [
                    ["Step before adding profiles", "None", "High-pass filter (kernel)"],
                    ["Edges", "Object influences the whole image", "Overshoot and undershoot at the edges"],
                    ["Result", "Blurred", "Sharp"]
                ]
            },
            {
                "title": "Advantages versus Limitations of CT (DMR p286)",
                "headers": ["Point", "Advantage", "Limitation"],
                "rows": [
                    ["Contrast and detail", "Tissues differing by less than 1 percent are separated", "Detail not as fine as on other radiographs"],
                    ["Superimposition", "Eliminated", "Metal still streaks across the image"],
                    ["Implants", "Accurate linear and volumetric measurements", "Contraindicated for longitudinal monitoring"]
                ]
            }
        ],
        "must_draw": "Flow chart of CT image generation with attenuation profile, convolution and back projection, and an artifact tree (system related and patient related).",
        "viva_questions": [
            "What is an attenuation profile? (Answer: The shadow image, or projection, recorded as the beam scans the object [p285].)",
            "Through what rotation is the object scanned in the simplest case? (Answer: 180 degrees [p285].)",
            "Why does simple back projection blur? (Answer: Each object also influences the image as a whole [p285].)",
            "What is convolution? (Answer: Applying a high-pass filter, or kernel, to each profile before back projection [p285].)",
            "Define CT artifacts. (Answer: Image degradation due to physical, mechanical or computer malfunction or the physical state of the patient [p285].)",
            "Classify CT artifacts. (Answer: System related and patient related [p285].)",
            "Major cause of tube related artifact? (Answer: Ageing of the tube [p285].)",
            "Example of an operator's fault? (Answer: Wrong size wedges on second generation scanners [p285].)",
            "Name four causes of motion artifact. (Answer: Patient movement, cardiac motion, peristalsis, breathing or swallowing [p285].)",
            "Name high density artifacts in head CT. (Answer: Fillings, surgical flaps or clips, shunts, hair pins, hearing aids [p285].)",
            "Why use bolus material? (Answer: The computer ideally requires a circular subject [p286].)",
            "What density difference can CT detect? (Answer: Less than 1 percent [p286].)",
            "Why is CT detail poorer than film? (Answer: The pixel is generally larger than the silver specks [p286].)",
            "Why not use CT for monitoring implants? (Answer: Metal artifact obscures the information [p286].)",
            "What is multiplanar reformatted imaging? (Answer: Viewing one scan in axial, coronal or sagittal planes [p286].)"
        ]
    },
    {
        "id": "rad_r14_ct_generations",
        "title": "Generations of CT Scanners; Electron Beam, Helical, Multislice, Dual Source, 256 Slice, Inverse Geometry CT and Volume Imaging",
        "badge": "15-Mark Essay Model",
        "category": "Radiology: Advanced Imaging",
        "reading_time": "14 min read",
        "key_points": [
            "First: pencil beam, rotate translate, 1-2 detectors, 2.5 min. Second: narrow fan, 3-52 detectors, 10 sec (DMR Reference, p286).",
            "Third: rotate-rotate, wide fan (50-55 degrees), 256-1000 detectors, 0.5 sec, ring artifacts (p286-287).",
            "Fourth: rotate-fixed, 600-4800 stationary detectors, 1 sec, more scatter, streak artifacts, very high cost (p286, p288).",
            "Fifth: electron beam, 1284 detectors, 33 ms (p286).",
            "All current CT scanners are of the 3rd generation design (p288).",
            "Helical CT: early 1990s, Kalender and Katada; needs slip rings and a switched mode power supply (p288-289).",
            "Multislice: first CT TWIN by Elscint (1993); up to 64 detector rings; 0.35 mm isotropic voxels (p289).",
            "Dual source CT: Siemens, RSNA 2005; dual energy separates calcium from iodine or titanium (p289)."
        ],
        "clinical_pearl": "A ring on the image points to a third generation scanner with one faulty detector; in a fourth generation scanner the same fault only fogs the image slightly, because the fixed detectors can be calibrated as the beam approaches.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Describe the generations of CT scanners with diagrams, and add a note on recent advances in CT.
* **Short Notes (5 Marks each):** (a) Spiral CT; (b) Multislice CT; (c) Third generation CT; (d) Electron beam CT; (e) Dual source CT; (f) Adaptive array detector.
* **Brief Answers (2 Marks each):** (1) What are ring artifacts; (2) What are slip rings; (3) Beam shape in first and second generation CT; (4) Who introduced helical CT; (5) Which generation are current scanners.

### Terminology *(DMR Reference)*
> **Profile or view:** "The 180 measurements made during one complete translation are called a profile or view." *(p287)*

> **Helical CT, the name:** "During a scan, the table moves the patient smoothly through the scanner; the name derives from the helical path traced out by the X-ray beam." *(p288-289)*"""
            },
            {
                "title": "2. Classification: Table of Generations",
                "content": """### Generations *(DMR Reference, p286)*
| Generation | Configuration | Detectors | Beam | Minimum scan time |
| :--- | :--- | :--- | :--- | :--- |
| **First** | Rotate translate | 1-2 | Pencil thin | 2.5 min |
| **Second** | Rotate translate | 3-52 | Narrow fan | 10 sec |
| **Third** | Rotate-rotate | 256-1000 | Wide fan | 0.5 sec |
| **Fourth** | Rotate-fixed | 600-4800 | Wide fan | 1 sec |
| **Fifth** | Electron beam | 1284 detectors | Wide fan electron beam | 33 ms |

The 3rd and 4th generation designs developed at approximately the same time. Electron beam CT, called 5th generation by some authors, followed later. Some authors have described **up to 7 generations**."""
            },
            {
                "title": "3. First and Second Generation Systems",
                "content": """### First Generation *(DMR Reference, p286; Fig. 14.10A)*
* **Parallel beam geometry** with a **rotate translate** principle.
* Beam collimated to roughly **2 x 13 mm** (13 mm = slice thickness or voxel length).
* Small detectors measured the incident intensity (I0) before the beam entered the body. After the body, a **collimated scintillation crystal** received primarily the photons that were not scattered or absorbed. The intensity (I) was recorded and stored in the computer memory.
* **Disadvantages:** long scanning time; image quality suffered from patient motion; limited to body parts such as the **head**, which can be made immobile.

### Second Generation *(p287; Fig. 14.10B)*
* **Fan beam** with a **linear detector array**; diverging angle **3-10 degrees**.
* More detectors, so fewer angular rotations and more views.

### Movement in the First and Second Generations *(p287)*
The beam was not wide enough to cover the whole slice, so source and detector were moved horizontally across the field of view. After a sweep the assembly was **rotated by 1 degree** and swept again, repeated to **180 translations: 180 x 180 measurements**."""
            },
            {
                "title": "4. Third, Fourth and Fifth Generation Systems",
                "content": """### Third Generation *(DMR Reference, p287; Fig. 14.10C)*
* **Wide angle fan beam (50-55 degrees)**; an arc of detectors and the tube **rotate continuously around the patient for 360 degrees**.
* Detectors are fixed radially and do not view the scan area uniformly: only the center detectors "see" the pixels at the center of the **field of view (FOV)**.
* The fixed relation allows high collimation, which greatly **reduces scatter and image noise**.
* **Highly sensitive to detector performance:** a miscalibrated or faulty detector appears as a **ring** in the image. Moving detectors were exposed to physical stress, so **ring artifacts were commonplace**.
* **Disadvantage:** limited spatial resolution.

### Fourth Generation *(p288; Fig. 14.10D)*
* Wide angle fan beam (50-55 degrees); the **tube rotates within a 360 degree arc of stationary detectors**. Several data samples are acquired per detector.
* **Very high spatial resolution**, but wider detector collimation can increase detection of scattered rays.
* Fixed detectors are more reliable and could be **calibrated automatically as the beam approached**. A malfunction gave only subtle loss of contrast (**fogging**), not a visible ring.
* **Disadvantages:** increased scatter; very high cost (large number of detectors); very high susceptibility to **streak artifacts** due to Compton scattering.
* **All current CT scanners are of the 3rd generation design.**

### Fifth Generation *(p288)*
* Developed by **Dr. E Woods of Mayo clinic**. Multiple X-ray tubes (printed "multiplex rays tubes") and detectors.
* Primarily used to image **3D sections of the heart**; reduces artifacts caused by cardiac rhythm."""
            },
            {
                "title": "5. Electron Beam CT and Helical (Spiral) CT",
                "content": """### Electron Beam CT (EBCT) *(DMR Reference, p288)*
* Introduced in the **early 1980s** by medical physicist **Andrew Castagnini** to improve temporal resolution. A source that must rotate over 180 degrees cannot capture events quicker than the rotation time.
* Instead of a rotating tube, a **huge vacuum tube** houses an electron beam steered **electromagnetically** towards an array of **tungsten anodes** arranged circularly around the patient. Each anode is hit in turn and emits X-rays, collimated and detected as in conventional CT.
* **No moving parts: single slice in 50-100 ms** (the table of generations gives 33 ms). Ideal for the heart, particularly **coronary artery disease**.
* **Very high cost and poor flexibility** (essentially single-purpose cardiac scanners): fewer than **150** installed worldwide. High-speed multi-detector CT is rapidly supplementing it, with near-equivalent temporal resolution and faster z-axis coverage.

### Helical or Spiral CT *(p288-289)*
* Introduced in the **early 1990s**; development led by **Willi Kalender and Kazuhiro Katada**.
* **Older scanners:** the source moved in a circle for one slice, the table moved to the next position, and the source and detectors reversed direction to avoid tangling their cables.
* **Helical:** the source (and detectors in 3rd generation designs) are on a **freely rotating gantry** while the table moves the patient smoothly through.
* **Two enabling technologies:** **slip rings**, which transfer power and data on and off the rotating gantry; and the **switched mode power supply**, powerful enough for the tube but small enough for the gantry.
* **Advantages:**
  1. Speed.
  2. The patient can often hold the breath for the entire study, reducing motion artifacts.
  3. More optimal use of intravenous contrast enhancement.
  4. Quicker than the equivalent conventional CT, permitting higher resolution in the z-axis.
  5. Less misregistration between consecutive axial slices.
  6. Enhanced multiplanar (MPR) or three dimensional renderings."""
            },
            {
                "title": "6. Multislice, Dual Source, 256 Slice and Inverse Geometry CT",
                "content": """### Multislice Spiral CT *(DMR Reference, p289)*
* Like helical CT but with **more than one detector ring**. Began with two rings: **CT TWIN by Elscint (Haifa)**, one second rotation (**1993**). Later **4, 8, 16, 32, 40 and 64** detector rings.
* **2007 models:** up to **3 rotations per second**, isotropic resolution of **0.35 mm voxels**, z-axis speed up to **18 cm/s**. Image noise and radiation exposure significantly limit the use of such resolutions.
* **Major benefit:** speed of volume coverage at the optimal time after intravenous contrast, which particularly benefits **CT angiography**.
* Workstations allow bone suppression, real time volume rendering and automated volume reconstruction. Isotropic resolution means studies can be viewed in **any desired plane**.

### Dual Source CT *(p289)*
* **Siemens**, **2005** Radiological Society of North America (RSNA) meeting: **dual X-ray tube and dual array of 64 slice detectors**.
* Less rotation is needed for a complete image, so temporal resolution improves. Cardiac studies are possible **without heart rate lowering medication**, and in **systole**.
* **Dual energy imaging** estimates the average atomic number in a voxel as well as total attenuation. It differentiates **calcium** (bone, diseased arteries) from **iodine** (contrast medium) or **titanium** (stents), and may improve tumor differentiation.

### 256 Slice CT *(p289)*
Prototype by **Toshiba Medical Systems**, in a development phase according to the book. Potential to reduce exposure by removing the need for a helical examination in **cardiac CT angiography and whole brain perfusion** studies for stroke.

### Inverse Geometry CT (IGCT) *(p290)*
* A refinement of the third generation design, shown only on a laboratory proof-of-concept device.
* **Reverses the shapes:** an array of highly collimated sources acts on a **point detector**. Sources are activated in turn by steering an electron beam, as in EBCT.
* **Rationale:** in cone-beam geometry, a wider z-axis beam increases scatter and degrades z-axis resolution. IGCT has extremely high intrinsic **resistance to scatter**, needs fewer detectors per slice (so better ones, such as ultrafast photon counting detectors, become practical), and replaces the cone with an **array of fans**, preserving z-axis resolution."""
            },
            {
                "title": "7. Volume Imaging: Matrix and Adaptive Array Detectors",
                "content": """### Volume Imaging *(DMR Reference, p298; Figs 14.16A to D)*
Several slices per rotation are possible when the fan beam is broadened along the **z-axis** and **two-dimensional detectors** are used; the beam can be formed into a **cone**. "Multi-detector CT" is probably a more appropriate term than "multi-slice CT".

| Detector | Structure | Modes |
| :--- | :--- | :--- |
| **Matrix array** | Say **912 columns by 16 rows** of identical detectors, each **1.25 mm square**, curved to fit an arc of the tube rotation | Beam 6 mm wide: four 1.25 mm slices. Summing 2, 3 or 4 rows: four **2.5, 3.75 or 5 mm** slices |
| **Adaptive array** | Two central columns narrow (for example **1 mm**), widening to **1.5, 2.5 and 5 mm** at the periphery | 1 mm beam: two 0.5 mm slices. 4 mm beam: four 1 mm slices. Coupled outputs: four 2.5 mm or four 5 mm slices |

**Second advantage of the adaptive array:** elements per row fall from **16 to 8**. Data are generated faster and fewer computations are needed for uniformity and other corrections. Interpolation in a 4-slice helical system uses a **360 degree multi-slice filtered interpolation (MFI) algorithm**."""
            },
            {
                "title": "8. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Pencil, narrow fan, wide fan, wide fan, electron beam** (p286).
* **Ring artifact = third; streak artifact = fourth** (p287-288).
* **Current scanners = third generation design** (p288).
* **Slip rings + switched mode power supply = helical CT** (p289).
* **CT TWIN 1993; dual source 2005** (p289).

**Must-draw:** four panels showing the tube, beam shape and detectors of the first four generations with movement arrows. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Third versus Fourth Generation CT (DMR p286-288)",
                "headers": ["Feature", "Third generation", "Fourth generation"],
                "rows": [
                    ["Motion", "Tube and detectors rotate", "Tube rotates, detectors stationary"],
                    ["Detectors", "256-1000", "600-4800"],
                    ["Scatter", "Greatly reduced by high collimation", "Increased"],
                    ["Typical artifact", "Ring", "Streak; malfunction gives only fogging"],
                    ["Spatial resolution", "Limited", "Very high"],
                    ["Cost", "Design of all current scanners", "Very high"]
                ]
            },
            {
                "title": "First versus Second Generation CT (DMR p286-287)",
                "headers": ["Feature", "First", "Second"],
                "rows": [
                    ["Beam", "Pencil thin, 2 x 13 mm", "Fan, 3-10 degrees"],
                    ["Detectors", "1-2", "3-52, linear array"],
                    ["Minimum scan time", "2.5 min", "10 sec"],
                    ["Motion", "Rotate translate", "Rotate translate"]
                ]
            },
            {
                "title": "Conventional (Sequential) versus Helical CT (DMR p288-289)",
                "headers": ["Feature", "Conventional CT", "Helical CT"],
                "rows": [
                    ["Table", "Stops for each slice", "Moves smoothly during the scan"],
                    ["Gantry", "Reverses direction to avoid tangling cables", "Freely rotating, slip rings"],
                    ["Breath hold", "Not for the entire study", "Often for the entire study"],
                    ["Misregistration", "More", "Less"]
                ]
            }
        ],
        "must_draw": "Four panel diagram of first to fourth generation CT geometry with beam shape, detectors and motion arrows.",
        "viva_questions": [
            "Which beam does first generation CT use? (Answer: Pencil thin beam, parallel geometry [p286].)",
            "Minimum scan time of the first generation? (Answer: 2.5 minutes [p286].)",
            "Fan angle of the second generation? (Answer: 3-10 degrees [p287].)",
            "Fan angle of the third generation? (Answer: 50-55 degrees [p287].)",
            "What moves in third generation CT? (Answer: Both the tube and the detector arc, through 360 degrees [p287].)",
            "Cause of ring artifacts? (Answer: Miscalibration or malfunction of an individual detector in the third generation [p287].)",
            "What moves in fourth generation CT? (Answer: Only the tube; the detectors are stationary in a 360 degree arc [p288].)",
            "Two disadvantages of the fourth generation? (Answer: Increased scatter with streak artifacts, and very high cost [p288].)",
            "Which generation are current scanners? (Answer: Third generation design [p288].)",
            "Main use of the fifth generation? (Answer: Imaging the heart [p288].)",
            "Who introduced electron beam CT? (Answer: Andrew Castagnini, early 1980s [p288].)",
            "Why is EBCT so quick? (Answer: No moving parts; the electron beam is steered electromagnetically [p288].)",
            "Who led the development of helical CT? (Answer: Willi Kalender and Kazuhiro Katada [p288].)",
            "What two technologies made helical CT practical? (Answer: Slip rings and the switched mode power supply [p289].)",
            "What was the first multislice scanner? (Answer: CT TWIN by Elscint, 1993 [p289].)",
            "Isotropic resolution of 2007 multislice models? (Answer: 0.35 mm voxels [p289].)",
            "What is dual source CT? (Answer: Dual X-ray tubes with dual 64 slice detector arrays, Siemens 2005 [p289].)",
            "What can dual energy imaging separate? (Answer: Calcium from iodine or titanium [p289].)",
            "What is inverse geometry CT? (Answer: An array of collimated sources acting on a point detector [p290].)",
            "Matrix array versus adaptive array? (Answer: Identical detectors versus rows widening towards the periphery [p298].)"
        ]
    },
    {
        "id": "rad_r14_three_dimensional_ct",
        "title": "Three-dimensional CT: Multiplanar Reformatting, SSD, MIP, Volume Rendering, Virtual Endoscopy and CT Angiography",
        "badge": "15-Mark Essay Model",
        "category": "Radiology: Advanced Imaging",
        "reading_time": "10 min read",
        "key_points": [
            "3D CT groups: MPR and dental MPR, shaded surface display, volume rendering, maximum intensity projection, model production and virtual reality (DMR Reference, p290).",
            "Interpolation converts each rectangular voxel into multiple cuboidal voxels (cuberilles) (p290-291).",
            "SSD uses a threshold (for example 150 HU); density information is lost, so hardly suitable for diagnosis (p291).",
            "MIP shows the voxel with the highest density along each virtual beam; calcification and contrast stay distinguishable (p291-292).",
            "VRT assigns opacity and color to each CT number; the entire Hounsfield scale can be included (p292).",
            "Virtual endoscopy is perspective volume rendering (pVR) for cavities such as bronchi, vessels, colon and paranasal sinuses (p292-293)."
        ],
        "clinical_pearl": "Do not grade a vascular stenosis on a shaded surface display. Raising the threshold exaggerates the narrowing and lowering it hides it; use MIP, where calcification and contrast medium stay clearly separate.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Describe three-dimensional CT, its techniques and its applications in maxillofacial surgery.
* **Short Notes (5 Marks each):** (a) Shaded surface display; (b) Maximum intensity projection; (c) Volume rendering technique; (d) Virtual endoscopy; (e) CT angiography.
* **Brief Answers (2 Marks each):** (1) What is interpolation; (2) What are cuberilles; (3) Drawback of SSD; (4) What is a MinIP image; (5) Two uses of 3D CT.

### Formal Verbatim Text *(DMR Reference)*
> **Interpolation:** "Three-dimensional reformatting requires that each original voxel, shaped as a rectangle parallel piped or rectangular solid, be dimensionally altered into multiple cuboidal voxels. This process is called interpolation, and this creates sets of evenly spaced cuboidal voxels that occupy the same volume as the original voxel." *(p290)*

> **Volume Rendering Technique:** "Volume Rendering Technique (VRT) refers to the process of reconstructing a 3D model from a 2D image stack." *(p292)*

> **CT-Angiography:** "CT-Angiography (CTA) enables the display of vascular structures aided by injections of contrast medium." *(p293)*"""
            },
            {
                "title": "2. Principle, Classification and Programs",
                "content": """### Need *(DMR Reference, p290)*
Multiplanar CT images are two-dimensional and require **mental integration by the viewer**. Computer programs therefore reformat axial CT data into three-dimensional images.

### Groups of 3D CT Imaging Techniques *(p290)*
1. **Multiplanar reformatting (MPR) and dental MPR** (Figs 14.11A and B)
2. **Shaded surface display (SSD)**
3. **Volume rendering**
4. **Maximum intensity projection (MIP)**
5. **Model production and virtual reality**

**Two types of reformatting program:**
| Runs on | Examples named in the book |
| :--- | :--- |
| Scanner's on line computer or a second operator's console | Dentascan; 3D/Dental (Siemens); MPR/MPD (Siemens, Erlangen) |
| Free standing independent workstation | Tooth Pix (Cermax Inc); Allegro workstation (ISG Technologies) |

### How the 3D Image is Built *(p290-291)*
1. **Interpolation** makes evenly spaced cuboidal voxels, so the image can be reconstructed in any plane **without loss of resolution**.
2. Only **cuberilles representing the surface** of the object are projected on the monitor.
3. The surface appears as if lit by a light source **behind the viewer**. Pixels facing the light or closer to it are **brighter**; those turned away or farther are darker.
4. The image can be **rotated about any axis**, and external surfaces **removed electronically** to reveal deeper anatomy."""
            },
            {
                "title": "3. Uses and Advantages",
                "content": """### Uses *(DMR Reference, p291)*
* **Craniofacial reconstructive surgery**: treatment of congenital and acquired deformities.
* Evaluation of intracranial tumors, benign and malignant lesions of the maxillofacial complex, **cervical spine injuries**, pelvic fractures, and deformities of the hands and feet.
* **Life sized models** for trial surgeries, **surgical stents** to guide dental implants, and accurate implanted prostheses.

### Advantages of Three-dimensional Displays *(p293)*
1. Realistic display of volumes.
2. The entire volume in one single image.
3. Improved recognition of diagnostically relevant details.
4. Helpful for more precise surgical planning.
5. CT image data as a basis for three-dimensional models.
6. Possible free rotation of 3D objects."""
            },
            {
                "title": "4. Shaded Surface Display and Maximum Intensity Projection",
                "content": """### Shaded Surface Display (SSD) *(DMR Reference, p291; Fig. 14.12A)*
1. A CT number, for example **150 HU**, is predefined as a **threshold**.
2. All voxels exceeding it contribute. From the viewer's position these are the pixels along each beam that **first exceed** the threshold.
3. The surface is reconstructed and lit by an artificial light source; shading intensifies the **depth impression**.

**Drawbacks:**
* The **original density information is lost**; gray values are no longer related to the density of the structures.
* Only the structure **closest to the front** is displayed, even if those behind have considerably higher CT numbers.
* The display **depends on the threshold**: raising it gives a **higher degree of stenosis**, lowering it may **obscure stenosis**. Calcifications and contrast medium can no longer be differentiated.
* SSD images are therefore **hardly suitable for diagnosis**; used to **document results or for 3D displays**.

### Maximum Intensity Projection (MIP) *(p291-292; Fig. 14.12B)*
* Based on the **voxels with the highest density (CT number)** along a virtual beam from the viewer through the volume. Each MIP image is a **2D projection image**.
* Several MIP images run in fast sequence, with the viewing angle varied in small steps, give a **realistic spatial impression**.
* A **minimum of density information is retained**. The densest voxels are used wherever they lie, front or back. **Calcifications and contrast medium are clearly differentiated.**
* **MinIP images** display the pixels of **lowest intensity**, for structures such as the **bronchial tree**."""
            },
            {
                "title": "5. Volume Rendering, Virtual Endoscopy and CT Angiography",
                "content": """### Volume Rendering Technique (VRT) *(DMR Reference, p292; Fig. 14.12C)*
* Not limited to a threshold or maximum density. **All density values along a virtual beam** with a suitable weighting can contribute, so the **entire Hounsfield scale** can be included.
* Each CT number is assigned an **opacity and color** via freely selectable, interactively modifiable **transfer functions**.
* An extremely wide variety of tissues of different HU values is displayed in a single volume data set.

### Virtual Endoscopy (VE) *(p292-293; Fig. 14.12D)*
* A special type of VRT: **perspective Volume Rendering (pVR)**.
* Mainly for anatomical cavities: **bronchial tree, large vessels, colon and paranasal sinuses**. Also for areas not directly accessible to conventional endoscopy, such as the **cisternae of the brain** or the gastrointestinal region.
* Gives the impression of **"flying through"** the region (virtual flight).

### CT-Angiography (CTA) *(p293; Fig. 14.12E)*
* Displays vascular structures with injected contrast medium. **Multislice scanners** allow the entire vascular system to be displayed with maximum enhancement in extremely short scan times.
* Even small vascular exits and branches, **embolisms or dissection membranes** can be displayed.
* Any projection can be selected retrospectively, and 3D images generated for surgical planning."""
            },
            {
                "title": "6. High-Yield Viva Pearls & Must-Draw",
                "content": """* **SSD = threshold, first voxel, density lost** (p291).
* **MIP = highest density voxel, density partly retained** (p291-292).
* **VRT = all voxels, opacity and color** (p292).
* **VE = perspective VRT, virtual flight** (p292-293).
* **MinIP = bronchial tree** (p292).

**Must-draw:** one virtual beam crossing voxels of different HU, showing which voxel SSD, MIP and VRT use. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "SSD versus MIP versus VRT (DMR p291-292)",
                "headers": ["Feature", "SSD", "MIP", "VRT"],
                "rows": [
                    ["Voxels used", "First to exceed a threshold (for example 150 HU)", "Highest density along the beam", "All with suitable weighting"],
                    ["Density information", "Lost", "Minimum retained", "Entire Hounsfield scale can be included"],
                    ["Calcification versus contrast", "Not differentiated", "Clearly differentiated", "Shown by opacity and color"],
                    ["Use", "Documentation, 3D display", "Realistic spatial impression when run in sequence", "Many tissues at once; basis of virtual endoscopy"]
                ]
            }
        ],
        "must_draw": "A virtual beam through voxels of 40, 180, 90 and 900 HU: SSD takes the first above 150 HU, MIP takes 900 HU, VRT uses all with opacity and color.",
        "viva_questions": [
            "Why was 3D CT developed? (Answer: Two-dimensional images need mental integration by the viewer [p290].)",
            "List the 3D CT techniques. (Answer: MPR and dental MPR, SSD, volume rendering, MIP, model production and virtual reality [p290].)",
            "What is interpolation? (Answer: Altering each rectangular voxel into multiple evenly spaced cuboidal voxels [p290].)",
            "What are cuberilles? (Answer: The cuboidal units whose surface members are projected on the monitor [p291].)",
            "Example of an SSD threshold? (Answer: 150 HU [p291].)",
            "Main loss in SSD? (Answer: The original density information from the CT numbers [p291].)",
            "Effect of raising the SSD threshold on a stenosis? (Answer: A higher degree of stenosis results [p291].)",
            "On what is MIP based? (Answer: The voxels with the highest density [p291].)",
            "What is MinIP used for? (Answer: Structures such as the bronchial tree [p292].)",
            "What does VRT assign to each CT number? (Answer: An opacity and a color [p292].)",
            "What is virtual endoscopy? (Answer: Perspective volume rendering giving endoscopic views of cavities [p292-293].)",
            "Name cavities viewed by virtual endoscopy. (Answer: Bronchial tree, large vessels, colon, paranasal sinuses [p293].)",
            "What does CTA show? (Answer: Vascular structures with contrast, including small branches, embolisms and dissection membranes [p293].)",
            "Dental use of life sized 3D models? (Answer: Trial surgery and surgical stents for implants [p291].)"
        ]
    },
    {
        "id": "rad_r14_dentascan",
        "title": "Dentascan Imaging: Procedure, Indications, Advantages and Limitations; Interactive CT",
        "badge": "Short Note Model",
        "category": "Radiology: Advanced Imaging",
        "reading_time": "7 min read",
        "key_points": [
            "Dentascan: dental CT reformatting software developed in 1987 by Schwarz; reformats axial CT into panoramic and paraxial images (DMR Reference, p293).",
            "Parameters: contiguous axial 1 mm slices, bone algorithm, dynamic mode, 15 cm field of view, 512 x 512 matrix, 140 kV, 70 mA (p293).",
            "A curved line along the center of the jaw defines the plane; 5 to 7 panoramic images and perpendicular paraxial images (p294).",
            "Indications: implants, inflammatory disease, tumors and cysts, oro-antral fistula, vertical root fracture, sinus-lift planning, foreign body (p294-295).",
            "Gives bone quantity, volume and quality at the implant site (p295).",
            "Interactive CT passes information between radiologist and clinician as a computer file (p295)."
        ],
        "clinical_pearl": "For an oro-antral fistula or a suspected vertical root fracture that plain films and conventional CT do not settle, ask for a Dentascan: it gives the exact size and site of the fistula and is the best assessment of the fracture in this book.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Discuss Dentascan imaging and its role in implant planning and oral diagnosis.
* **Short Notes (5 Marks each):** (a) Dentascan; (b) Role of Dentascan in implantology; (c) Interactive CT.
* **Brief Answers (2 Marks each):** (1) Who developed Dentascan; (2) Slice thickness used; (3) What are paraxial images; (4) Two limitations of Dentascan; (5) What is bone quantity.

### Formal Verbatim Text *(DMR Reference)*
> **Dentascan:** "It was Developed in 1987 by Schwarz, this is a Dental CT reformatting software programme which reformats axial CT images of jaw into panoramic and paraxial images and provides programmed reformation, organization and display of the imaging study." *(p293)*

> **Interactive computed tomography (ICT):** "is a technique that has been developed to bridge the gap in information transfer between the radiologist and the clinician, in the form of a computer file." *(p295)*"""
            },
            {
                "title": "2. Procedure",
                "content": """### Steps *(DMR Reference, p293-294; Figs 14.12F and G)*
1. Prepare the patient as for CT. The **scan plane must be parallel to the mandible or maxilla**: take a **lateral scout image** to check this and adjust the patient.
2. **Scan parameters:** contiguous axial **1 mm slices**, **bone algorithm**, **dynamic mode**, **15 cm** field of view, **512 x 512** matrix, **140 kV** and **70 mA**.
3. Select an **axial scout image at the level of the roots** showing the full contour of the jaw.
4. The radiologist draws a **curved line along the center of the jaw**, which defines the plane of reformation.
5. The computer generates:
   * **Panoramic images**, buccal and lingual to this plane (**5 to 7 images**).
   * **Paraxial (cross-sectional) images**, perpendicular to the plane.
   * Three dimensional images of the arch.
6. A **diagnostic template** is very useful for implant imaging."""
            },
            {
                "title": "3. Indications",
                "content": """### Indications *(DMR Reference, p294-295; Figs 14.12H to N)*
1. **Pre-operative evaluation for implants.**
2. **Post implantation complications:** encroachment of the canal, maxillary sinus or nasal cavity, and **peri-implantitis**.
3. **Inflammatory diseases:** apical periodontitis, sclerosing osteitis, periosteal reaction, reactive sinusitis.
4. **Tumors and cysts:** extent of the lesion; cortical involvement; relationship with the tooth, mandibular canal and maxillary sinus; differentiates benign from malignant lesions.
5. **Oro-antral fistulas**, difficult to image on conventional CT: exact size and location, helping surgical repair.
6. **Root fractures:** vertical root fractures are best assessed by Dentascan.
7. **Planning surgery** such as the **sinus-lift** procedure.
8. **Foreign body in the jaw**, located in the caudo-cranial and bucco-lingual directions."""
            },
            {
                "title": "4. Advantages, Limitations and Interactive CT",
                "content": """### Advantages *(DMR Reference, p295)*
1. Minimum additional cost.
2. Low radiation dosage.
3. Multiplanar reformation.
4. Eliminates streak artifacts.
5. Exact information about the alveolar bone dimensions.
6. Location of the mandibular canal and maxillary sinus.
7. Images in **1:1 ratio**.
8. In implant imaging it measures:

| Measurement | Term |
| :--- | :--- |
| Height and bucco-lingual dimension of the ridge at the implant site | **Bone quantity** |
| Extent of bone resorption | **Bone volume** |
| Relative amount of bone and fat at the implant site | **Bone quality** |
| Precise location of the vital structures | |

### Limitations *(p295)*
1. The image may **not be of the true size** and may require compensation for magnification. (The advantages list says 1:1 ratio; both statements are kept as printed.)
2. Limited range of diagnostic gray scale.
3. Determination of bone quality requires other aids. (The advantages list includes bone quality; it gives a guide, not a measurement.)

### Interactive CT *(p295)*
Bridges the gap in information transfer between radiologist and clinician, in the form of a **computer file**."""
            },
            {
                "title": "5. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Schwarz, 1987** (p293).
* **1 mm slices, 140 kV, 70 mA, 15 cm FOV** (p293).
* **Panoramic images 5 to 7; paraxial perpendicular to the curve** (p294).
* **Vertical root fracture: best on Dentascan** (p295).

**Must-draw:** axial view of the mandible with the curved reference line, parallel panoramic lines and perpendicular paraxial lines. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Panoramic versus Paraxial Dentascan Images (DMR p293-294)",
                "headers": ["Feature", "Panoramic", "Paraxial"],
                "rows": [
                    ["Direction", "Along the curved reference line, buccal and lingual to it", "Perpendicular to the curved line"],
                    ["Number", "5 to 7", "Referenced cross-sections of the arch"],
                    ["Shows", "Planes along the curve of the jaw", "Height and bucco-lingual width of the ridge"]
                ]
            }
        ],
        "must_draw": "Dentascan reformatting: axial mandible with the curved center line, panoramic planes parallel to it and paraxial cuts perpendicular to it, and one cross-section with ridge height, width and canal.",
        "viva_questions": [
            "What is Dentascan? (Answer: Dental CT software that reformats axial images into panoramic and paraxial images [p293].)",
            "Who developed it and when? (Answer: Schwarz, 1987 [p293].)",
            "Slice thickness and algorithm? (Answer: Contiguous 1 mm axial slices with a bone algorithm [p293].)",
            "Exposure factors? (Answer: 140 kV and 70 mA [p293].)",
            "Matrix and field of view? (Answer: 512 x 512 and 15 cm [p293].)",
            "Why take a lateral scout image? (Answer: To check that the scan plane is parallel to the mandible or maxilla [p293].)",
            "What does the curved line do? (Answer: Defines the plane of reformation of the panoramic images [p294].)",
            "How are paraxial images oriented? (Answer: Perpendicular to the curved plane [p294].)",
            "How does Dentascan help in oro-antral fistula? (Answer: Gives exact size and location for surgical repair [p294].)",
            "Which root fractures are best assessed? (Answer: Vertical root fractures [p295].)",
            "What is bone quantity? (Answer: Height and bucco-lingual dimension of the ridge at the implant site [p295].)",
            "What is bone quality in this context? (Answer: Relative amount of bone and fat at the implant site [p295].)",
            "State two limitations. (Answer: May not be true size, limited gray scale; bone quality needs other aids [p295].)",
            "What is interactive CT? (Answer: Information transfer between radiologist and clinician as a computer file [p295].)"
        ]
    },
    {
        "id": "rad_r14_cone_beam_ct",
        "title": "Cone Beam Computed Tomography (CBCT): Principle, Exposure, Comparison with CT and Dental Applications",
        "badge": "15-Mark Essay Model",
        "category": "Radiology: Advanced Imaging",
        "reading_time": "8 min read",
        "key_points": [
            "Round or rectangular cone shaped beam on a two-dimensional sensor, 360 degree rotation about the head; CT uses a linear fan beam (DMR Reference, p295).",
            "360 projections, one for each degree, with short X-ray pulses (p295-297).",
            "Scan time 17 seconds to approximately more than a minute; an arch image at 80 kVp and 5 mA in 12-24 seconds (p297).",
            "Dose only 3-20 percent of a conventional CT scan (p297).",
            "Resolving power up to about 2 line pairs/mm, four times that of CT; 1:1 prints accurate to about 2 percent or less (p297).",
            "Voxels 0.1-0.5 mm; slice 0.1 mm versus 1-2 mm in CT; lower contrast than CT (p297).",
            "Positioning is similar to that for OPG (p297)."
        ],
        "clinical_pearl": "Choose CBCT when the question is about hard tissue (canal, sinus floor, implant site, periapical bone) and CT when soft tissue contrast matters: CBCT images are lower in contrast but show hard tissue well at a fraction of the dose.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay (15 Marks):** Describe cone beam computed tomography. Compare it with conventional CT and discuss its applications in dentistry.
* **Short Notes (5 Marks each):** (a) CBCT; (b) CBCT versus CT; (c) Applications of CBCT in dentistry.
* **Brief Answers (2 Marks each):** (1) Beam geometry of CBCT; (2) Radiation dose of CBCT relative to CT; (3) Number of projections; (4) Slice thickness of CBCT; (5) Patient position for CBCT.

### Formal Verbatim Text *(DMR Reference)*
> **CBCT:** "Cone Beam CT (CBCT) uses a round or rectangular cone shaped X-ray beam centered on a two-dimensional X-ray sensor to scan a 360 degree rotation about the patient's head, as compared to a CT which uses a linear fan beam." *(p295)*"""
            },
            {
                "title": "2. Principle and Image Formation",
                "content": """### Steps *(DMR Reference, p295-297; Figs 14.13 to 14.15)*
1. The patient is positioned **as for an OPG** *(p297)*.
2. A cone shaped beam centered on a **two-dimensional sensor** scans **360 degrees** about the head.
3. A series of **360 exposures or projections**, one for each degree of rotation, gives the raw digital data.
4. Each image is made with a **short X-ray pulse** instead of continuous radiation.
5. A computer algorithm reconstructs the exposed volume.
6. **Multiplanar reformatting** gives three-dimensional images and two dimensional images of any selected plane.
7. Final images may be printed on a **1:1 scale**, with geometric accuracy of about **2 percent or less**.

### Exposure and Resolution *(p297)*
| Parameter | Value |
| :--- | :--- |
| Scan time | **17 seconds to approximately more than a minute**, depending on equipment |
| Exposure factors | **80 kVp and 5 mA within 12-24 seconds** |
| Visual resolving power | Up to about **2 line pairs/mm**, four times that of CT |
| Voxel | **0.1-0.5 mm** |
| Slice thickness | **0.1 mm** |
| Radiation dose | **3-20 percent** of a conventional CT scan |"""
            },
            {
                "title": "3. Advantages and Limitation",
                "content": """### Advantages *(DMR Reference, p295-297)*
1. More efficient and economical than conventional tomography or CT for oral diagnosis.
2. Considerably reduced patient dose.
3. The pulsed exposure forms a **stroboscopic X-ray effect**, which together with the shortened scan **virtually eliminates artifacts**.
4. Less expensive than CT, and comparatively free of labor-intensive, costly service.
5. Hard tissues are well visualized with a **relatively high signal-to-noise ratio** and good spatial resolution.

### Limitation *(p297)*
CBCT images are **lower in contrast than CT**."""
            },
            {
                "title": "4. Applications",
                "content": """### Uses *(DMR Reference, p297)*
* Evaluates clinical cases, **bone quality, maxillary sinus, TM joint, incisive foramen and mandibular canal**.
* Meets the diagnostic requirements of **endodontics, periodontics, orthodontics, implantology, dental and maxillofacial surgery**.
* An excellent tool in diagnosing **ear and respiratory tract diseases**.

**Examples in the figures** *(Figs 14.13A and B, p296)*: lateral cephalometric view post processed to reveal soft tissue, facial bones and developing dentition; a maxillary first molar with periapical disease at the apex of the mesiobuccal root, thickened PDL and thickened mucoperiosteal lining of the maxillary sinus."""
            },
            {
                "title": "5. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Cone beam + 2D sensor + 360 degrees + 360 projections** (p295).
* **Dose 3-20 percent of CT** (p297).
* **80 kVp, 5 mA, 12-24 s versus 150 kVp, 200 mA for CT** (p297).
* **0.1 mm slice versus 1-2 mm** (p297).
* **Positioned like an OPG** (p297).

**Must-draw:** fan beam with a detector arc beside a cone beam with a flat two-dimensional sensor, with the numbers under each. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "CBCT versus Conventional CT (DMR p295-297)",
                "headers": ["Feature", "CBCT", "CT"],
                "rows": [
                    ["Beam", "Round or rectangular cone", "Linear fan"],
                    ["Exposure", "80 kVp, 5 mA, 12-24 seconds", "150 kVp, 200 mA, 1 slice per second (40 slices for an implant surgery)"],
                    ["Slice thickness", "0.1 mm", "Usually 1-2 mm"],
                    ["Dose", "3-20 percent of CT", "Reference (100 percent)"],
                    ["Resolving power", "Up to about 2 line pairs/mm", "One fourth of CBCT"],
                    ["Contrast", "Lower; hard tissue well seen", "Higher"],
                    ["Cost", "Less expensive", "More expensive, costly service"]
                ]
            }
        ],
        "must_draw": "Beam geometry: CT fan beam and detector arc against CBCT cone beam and flat two-dimensional sensor, with exposure factors, slice thickness and dose.",
        "viva_questions": [
            "What beam does CBCT use? (Answer: A round or rectangular cone shaped beam on a two-dimensional sensor [p295].)",
            "What beam does CT use? (Answer: A linear fan beam [p295].)",
            "How many projections are taken? (Answer: 360, one for each degree of rotation [p295-297].)",
            "Is the radiation continuous? (Answer: No, each image uses a short X-ray pulse [p297].)",
            "Scan time of CBCT? (Answer: 17 seconds to approximately more than a minute [p297].)",
            "Dose compared with CT? (Answer: Only 3-20 percent [p297].)",
            "Exposure factors for an arch? (Answer: 80 kVp and 5 mA in 12-24 seconds [p297].)",
            "Slice thickness of CBCT and CT? (Answer: 0.1 mm and 1-2 mm [p297].)",
            "Resolving power of CBCT? (Answer: About 2 line pairs/mm, four times CT [p297].)",
            "Geometric accuracy of a 1:1 print? (Answer: About 2 percent or less [p297].)",
            "Main limitation of CBCT images? (Answer: Lower contrast than CT [p297].)",
            "Why are artifacts virtually eliminated? (Answer: Stroboscopic effect of pulses with a shortened scan [p297].)",
            "How is the patient positioned? (Answer: Similar to an OPG [p297].)",
            "Name five structures evaluated by CBCT. (Answer: Bone quality, maxillary sinus, TM joint, incisive foramen, mandibular canal [p297].)"
        ]
    },
    {
        "id": "rad_r14_tact_hybrid_glossary",
        "title": "Tuned Aperture Computed Tomography (TACT), SPECT/CT and PET/CT Hybrid Scanners, and the CT Glossary",
        "badge": "Short Note Model",
        "category": "Radiology: Advanced Imaging",
        "reading_time": "6 min read",
        "key_points": [
            "TACT is based on optical aperture theory; iterative deconvolution (three iterations) reduces blur (DMR Reference, p299).",
            "Unlike tomosynthesis, the projection geometry need not be fixed or known before acquisition; it is derived afterwards from a fiducial point (p299).",
            "A TACT slice is generated in six steps, ending in averaging the laterally shifted images (p299).",
            "SPECT/CT and PET/CT use X-ray CT to generate attenuation maps and blend physiological with anatomical images (p299).",
            "Glossary: supine = dorsal surface against the bed; prone = ventral surface against the bed (p300)."
        ],
        "clinical_pearl": "In a hybrid SPECT/CT the nuclear image shows activity and the CT shows where it is. Some units carry only a low resolution CT for attenuation correction, so do not report diagnostic anatomy from it.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Short Notes (5 Marks each):** (a) TACT; (b) SPECT/CT and PET/CT; (c) Hybrid scanners.
* **Brief Answers (2 Marks each):** (1) Expand TACT; (2) Difference between TACT and tomosynthesis; (3) Why is CT combined with SPECT; (4) Define matrix; (5) Define resolution.

### CT Glossary, Verbatim *(DMR Reference, p300)*
> **Artifact:** "A portion of the CT image that does not represent anything really present in the patient."

> **Attenuation:** "The loss of X-rays from the X-ray beam."

> **Gray scale:** "Range of gray tones used in a CT scan display."

> **Image reconstruction:** "The production of a spatial image based on the X-ray attenuation data obtained during a scan."

> **Matrix:** "A mathematical grid that divides the scan into many small individual picture elements."

> **Patient position:** "The orientation of the subject in space." Supine: "The dorsal surface of the patient is against the bed." Prone: "The ventral surface of the patient is against the bed." Lateral decubitus: "The stated side of the patient is against the bed."

> **Resolution:** "A measure of the ability of an imaging system to distinguish and discriminate between small structures."

> **Tomogram:** "An image of a body slice in a specific plane. The tomogram is like a slice pulled from a loaf of bread." """
            },
            {
                "title": "2. Tuned Aperture Computed Tomography",
                "content": """### Basis *(DMR Reference, p299)*
* Only conventional CT can provide adequate cross sectional images for vital anatomic structures and available bone dimensions. **TACT is an alternative based on optical aperture theory.**
* **Iterative deconvolution** (printed "interative") reduces blur artifact. **Three iterations** (printed "interactions") for tomosynthetic deblurring appear optimal: more sharpness without excessive noise.
* **Difference from tomosynthesis:** the projection geometry does not have to remain fixed or known before acquisition. It is extrapolated afterwards, generally from a fixed **fiduciary point** on the object.

### Six Steps to Generate a Slice *(p299)*
1. **Identify the location of a fiducial reference point** on each projected image.
2. **Compute the center of gravity** of the two-dimensional distribution of all the point positions.
3. **Draw lines** between each point projection and the center of gravity.
4. **Determine the desired slice position** as a fraction of the depth from the fiducial reference point to the detector plane.
5. **Laterally shift each projection** by this fraction of the total distance between the image of its reference point and the center of gravity.
6. **Average** all the laterally shifted images."""
            },
            {
                "title": "3. SPECT/CT and PET/CT Hybrid Scanners",
                "content": """### Hybrid Scanners *(DMR Reference, p299-300; Figs 14.17A to C)*
* An X-ray CT scanner generates the **attenuation maps** for nuclear medicine images.
* **Added benefit:** nuclear medicine and CT images are blended, so **physiological images are colocalized with patient anatomy**, improving diagnostic utility.
* **Blending** includes image magnification, contrast enhancement, a colour look-up table and layering one image over the other with appropriate transparency.
* **Design:** generally a **single patient couch**, with the gamma camera gantry moulded to the front of a CT unit. The patient passes into the X-ray beam before or after the SPECT acquisition.

| CT unit in the hybrid | Capability |
| :--- | :--- |
| **Low resolution design** | Crude, single slice images; accurate enough for SPECT attenuation correction but **insufficient for diagnosis** on their own |
| **Higher resolution design** | For example **16-slice helical** scans; can compete with dedicated CT scanners |"""
            },
            {
                "title": "4. High-Yield Viva Pearls & Must-Draw",
                "content": """* **TACT = optical aperture theory + fiducial point** (p299).
* **Three iterations are optimal** (p299).
* **Hybrid scan = function + anatomy** (p299).
* **Supine dorsal, prone ventral** (p300).

**Must-draw:** flow chart of the six TACT steps, with a small panel showing SPECT + CT = blended image. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "TACT versus Tomosynthesis (DMR p299)",
                "headers": ["Feature", "TACT", "Tomosynthesis"],
                "rows": [
                    ["Projection geometry", "Need not be fixed or known beforehand", "Fixed and known before acquisition"],
                    ["How geometry is found", "Extrapolated afterwards from a fiduciary point", "Set by the equipment"]
                ]
            }
        ],
        "must_draw": "Six step flow chart of TACT slice generation, and the SPECT plus CT blend.",
        "viva_questions": [
            "Expand TACT. (Answer: Tuned Aperture Computed Tomography [p299].)",
            "On what theory is it based? (Answer: Optical aperture theory [p299].)",
            "How is blur reduced in TACT? (Answer: By iterative deconvolution; three iterations appear optimal [p299].)",
            "How does TACT differ from tomosynthesis? (Answer: Projection geometry need not be fixed or known before acquisition [p299].)",
            "What is the first step in TACT? (Answer: Identify the fiducial reference point on each projected image [p299].)",
            "What is the last step? (Answer: Average all the laterally shifted images [p299].)",
            "Why combine CT with SPECT or PET? (Answer: To generate attenuation maps and colocalize physiology with anatomy [p299].)",
            "Limit of low resolution hybrid CT? (Answer: Insufficient quality on its own for diagnosis [p299].)",
            "Define attenuation. (Answer: The loss of X-rays from the X-ray beam [p300].)",
            "Define matrix. (Answer: A mathematical grid that divides the scan into many small picture elements [p300].)",
            "Define resolution. (Answer: Ability of an imaging system to distinguish and discriminate between small structures [p300].)",
            "What is the supine position? (Answer: Dorsal surface of the patient against the bed [p300].)",
            "What is a tomogram like? (Answer: A slice pulled from a loaf of bread [p300].)"
        ]
    }
]
