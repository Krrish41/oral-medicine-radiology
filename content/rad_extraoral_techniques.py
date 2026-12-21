# -*- coding: utf-8 -*-
"""
Oral Medicine and Radiology Pro - Part B: Radiology
DMR Reference Chapter 12: Extraoral Radiographic Techniques (PDF pages 224-251)

Essay topics:
1. Extraoral Radiography: Indications, Drawbacks, Landmarks, Parameters, Equipment and Classification of Views
2. Projections for the Paranasal and Maxillary Sinuses (Granger, Caldwell, Occipitomental, Bregma Menton, Water's)
3. Projections for the Mandible (PA, Rotated PA, Lateral Oblique)
4. Base of Skull, Zygomatic Arch and TMJ Projections (Submentovertex, Jug Handle, Transcranial, Transpharyngeal, Transorbital, Reverse Towne's)
5. Skull Projections: Lateral Cephalogram, True Lateral, PA Cephalogram, PA Skull and Towne's
"""

_EXPOSURE_NOTE = "*Exposure footnote (p249): the given exposure parameters are used with **E-speed extraoral films compatible with green screens**; they are not fixed and may vary with the X-ray machine, type of film, processing methods, the patient's physical parameters, the specific region and pathology.*"

CHAPTERS = [
    {
        "id": "rad_r12_extraoral_principles",
        "title": "Extraoral Radiography: Indications, Drawbacks, Landmarks, Parameters, Equipment and Classification of Views",
        "badge": "15-Mark Essay Model",
        "category": "Radiology: Techniques",
        "reading_time": "11 min read",
        "key_points": [
            "Extraoral techniques: the film is placed outside the oral cavity, against the side of the face to be radiographed, and the beam is directed towards it (DMR Reference, p224).",
            "Seven indications: trismus, large lesions, jaw and facial bone disease, skeletal growth, impacted teeth, trauma, TMJ (p224).",
            "Three drawbacks: magnification (greater object film distance), poorly defined detail (cassettes and screens), reduced contrast (soft tissue scatter) (p224).",
            "Head immobilization by compression bands, head clamps, craniostat (p224).",
            "Landmarks: midsagittal plane, infraorbital line, orbitomeatal (canthomeatal, radiological base) line, Frankfort horizontal (p224-225).",
            "Film focus distance about three feet (90 cm) for skull; five to six feet (150-180 cm) in cephalometry; it does not affect contrast (p225).",
            "Lead apron without a thyroid collar - the collar blocks part of the beam and obscures diagnostic information (p226)."
        ],
        "clinical_pearl": "For extraoral films the thyroid collar that is routine intraorally is left off: it sits in the path of the beam and hides the very anatomy being examined. The apron is double sided and placed low at the back of the neck instead.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Enumerate the extraoral radiographic projections used in dentistry. Give the indications and drawbacks of extraoral radiography and the landmarks used for positioning.
* **Short Notes (5 Marks each):** (a) Indications of extraoral radiography; (b) Frankfort horizontal versus orbitomeatal line; (c) Film focus distance in extraoral radiography; (d) Patient preparation for extraoral films.
* **Brief Answers (2 Marks each):** (1) Define the orbitomeatal line; (2) Film focus distance in cephalometry; (3) Why no thyroid collar for extraoral films; (4) Devices for head immobilization; (5) Define the Frankfort horizontal line.

### Formal Verbatim Definitions *(DMR Reference)*
> **Extraoral techniques:** "These techniques imply that the film is placed outside the oral cavity, against the side of the face to be radiographed and the X-ray beam is directed towards it." *(p224)*

> **Median plane of the head (midsagittal plane):** "This is determined by a line that is coincident with the sagittal suture between the upper margins of the parietal bones, running from the top of the skull backwards." *(p224)*

> **Infraorbital line:** "This line runs across the face from one infraorbital margin to the other." *(p224)*

> **Orbitomeatal line (canthomeatal line):** "This is an imaginary line from the outer canthus of the eye to the tragus of the ear. This is known as the radiological base line and joins the upper edge of the auditory meatus with the outer canthus of the eye." *(p224)*

> **Frankfort horizontal line:** "Is the line which runs from the most inferior portion of the infraorbital margin of the orbit to the highest point on the superior surface of the external auditory meatus." *(p225)*"""
            },
            {
                "title": "2. Indications, Drawbacks and Immobilization",
                "content": """### Indications *(DMR Reference, p224)*
1. When the film cannot be placed intraorally - **trismus**.
2. Extent of **large lesions** - pathology greater than an intraoral periapical film can cover.
3. Jaws or other facial bones examined for **disease lesions** and pathology.
4. **Skeletal growth and development.**
5. Status of **impacted teeth**.
6. **Trauma.**
7. **Temporomandibular joint** area.

### Drawbacks *(p224)*
1. **Magnification** - greater object to film distance.
2. **Details not well defined** - cassettes and intensifying screens. For the best balance between loss of detail and reduced exposure, **medium or high speed screen film combinations** should be used.
3. **Contrast reduced** - more secondary radiation from the soft tissues.

### Immobilization *(p224)*
* An important aspect is **immobilization of the head**: **compression bands, head clamps, craniostat**."""
            },
            {
                "title": "3. Extraoral Landmarks for Patient Positioning (Fig. 12.1)",
                "content": """| Landmark | What it is | Significance in positioning |
| :--- | :--- | :--- |
| **Median (midsagittal) plane** | Line coincident with the sagittal suture between the upper margins of the parietal bones (p224) | **Lateral views:** kept **parallel** to the cassette. **PA and AP views:** kept at **right angles** to the cassette |
| **Infraorbital line** | Across the face from one infraorbital margin to the other (p224) | In the **true lateral** position it is **at right angles to the film**; used in lieu of the **interorbital line**, which is not definite as the pupillary plane varies |
| **Orbitomeatal (canthomeatal) line** | Outer canthus of the eye to the tragus; joins the upper edge of the auditory meatus with the outer canthus (p224) | **Radiological base line**; it **differs from the Frankfort horizontal** |
| **Frankfort horizontal line** | Most inferior point of the infraorbital margin to the highest point of the superior surface of the external auditory meatus (p225) | Anatomical horizontal reference |

* **Fig. 12.1 guide lines (p225):** 1. Glabellomeatal line; 2. Orbitomeatal line; 3. Inframeatal line; 4. Acanthomeatal line."""
            },
            {
                "title": "4. Important Parameters: Film Focus Distance and Centering Point",
                "content": """### Film Focus Distance *(DMR Reference, p225)*
* Of **paramount importance**. Increasing it **improves image sharpness**, but adequate **collimation** is needed to prevent scatter.
* Longer distance - image formed by more of the **central rays** - minimum alteration of true anatomical size.
* It has **no effect on radiographic contrast**.
* Most skull techniques: **approximately three feet (90 cm)**. Cephalometry: **five to six feet (150-180 cm)**.

### Centering Point *(p225)*
* The direction and angle of the central ray determine clarity and distortion.
* Relate it to prominent recognizable anatomical features; direct the beam to **project away from dense structures** that would overshadow the required details."""
            },
            {
                "title": "5. Required Equipment and Procedure",
                "content": """### Required Equipment *(DMR Reference, p225)*
* **A. X-ray unit:** (i) intraoral X-ray machine; (ii) extraoral X-ray machine; (iii) panoramic X-ray unit; (iv) cephalometry X-ray unit.
* **B. Films:** (i) extraoral non-screen films; (ii) extraoral screen films - (a) sensitive to **blue** light, (b) sensitive to **green** light; (iii) OPG films.
* **C. Intensifying screens:** (i) blue light; (ii) green light.
* **D. Film cassettes.**
* **E. Grids.**

### Procedure *(p225-226)*
**a. Equipment preparation**
1. Load the cassette in the **darkroom under safe light**: one film **between two intensifying screens**; close securely.
2. Set **kV, mA, time** as the manufacturer recommends.
3. Load the cassette into the **cassette carrier**.
4. Print the **date, patient's name, age, sex and case number**.

**b. Patient preparation**
1. Explain the procedure.
2. Lead apron **without a lead collar**; a **double sided apron** is recommended, placed **low around the back of the neck** so it does not block the beam. A **thyroid collar is not recommended** - it blocks part of the beam and obscures diagnostic information.
3. Remove eyeglasses, earrings, necklaces, napkin chains, hearing aids, hairpins, complete or partial dentures and any removable appliance."""
            },
            {
                "title": "6. Classification: Most Commonly Used Views for Maxillofacial Imaging",
                "content": """*(DMR Reference, p226)*
| Region | Views |
| :--- | :--- |
| **A. Paranasal sinuses** | 1. Posteroanterior (occipitofrontal) projection - (a) Posteroanterior (**Granger**); (b) modified inclined posteroanterior (**Caldwell**) |
| **B. Maxillary sinuses** | 1. Standard occipitomental (**0 degree OM**); 2. Modified (**30 degree OM**); 3. **Bregma menton**; 4. **PA Water's** |
| **C. Mandible** | 1. **PA mandible**; 2. **Rotated PA mandible**; 3. **Lateral oblique** - (a) anterior body, (b) posterior body, (c) ramus |
| **D. Base of skull** | 1. **Submentovertex** |
| **E. Zygomatic arches** | 1. **Jug handle view** (modification of submentovertex) |
| **F. TMJ** | 1. **Transcranial**; 2. **Transpharyngeal**; 3. **Transorbital**; 4. **Reverse Towne's** |
| **G. Skull** | 1. **Lateral cephalogram**; 2. **True lateral**; 3. **PA cephalogram**; 4. **PA skull**; 5. **Towne's** |"""
            },
            {
                "title": "7. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Orbitomeatal = canthomeatal = radiological base line**; differs from the **Frankfort horizontal** (p224-225).
* **Midsagittal plane parallel to the cassette in laterals, perpendicular in PA/AP** (p224).
* **FFD: skull about 3 feet (90 cm); ceph 5-6 feet (150-180 cm)**; FFD does not change contrast (p225).
* **Film between two intensifying screens** (p225).
* **No thyroid collar** for extraoral films (p226).

**Must-draw:** lateral profile of the head with the four guide lines - glabellomeatal, orbitomeatal, inframeatal, acanthomeatal - and the Frankfort horizontal. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Orbitomeatal Line versus Frankfort Horizontal (DMR p224-225)",
                "headers": ["Feature", "Orbitomeatal (canthomeatal)", "Frankfort horizontal"],
                "rows": [
                    ["Front point", "Outer canthus of the eye", "Lowest point of the infraorbital margin"],
                    ["Back point", "Tragus / upper edge of auditory meatus", "Highest point of the external auditory meatus"],
                    ["Use", "Radiological base line", "Anatomical horizontal"]
                ]
            }
        ],
        "must_draw": "Lateral head profile with external guide lines for positioning: glabellomeatal, orbitomeatal (radiographic base line), inframeatal and acanthomeatal lines, and the Frankfort horizontal.",
        "viva_questions": [
            "Define extraoral radiographic techniques. (Answer: The film is placed outside the oral cavity against the side of the face and the beam directed towards it [p224].)",
            "Give four indications of extraoral radiography. (Answer: Trismus, large lesions, skeletal growth, trauma and TMJ [p224].)",
            "What are the drawbacks of extraoral radiography? (Answer: Magnification, poorly defined detail from screens, reduced contrast from soft tissue scatter [p224].)",
            "How is the head immobilized? (Answer: Compression bands, head clamps, craniostat [p224].)",
            "Define the orbitomeatal line. (Answer: Imaginary line from the outer canthus to the tragus; the radiological base line [p224].)",
            "Define the Frankfort horizontal line. (Answer: Most inferior point of the infraorbital margin to the highest point of the external auditory meatus [p225].)",
            "How is the midsagittal plane kept in lateral views? (Answer: Parallel to the cassette; at right angles in PA and AP views [p224].)",
            "Why is the infraorbital line used instead of the interorbital line? (Answer: The interorbital line is not definite as the pupillary plane varies [p224].)",
            "What film focus distance is used for skull radiography? (Answer: About three feet (90 cm) [p225].)",
            "What film focus distance is used in cephalometry? (Answer: Five to six feet (150-180 cm) [p225].)",
            "Does film focus distance affect contrast? (Answer: No [p225].)",
            "Why is a thyroid collar not used for extraoral films? (Answer: It blocks part of the beam and obscures diagnostic information [p226].)",
            "Name the two types of extraoral screen film. (Answer: Blue sensitive and green sensitive [p225].)",
            "Name the TMJ views listed in the chapter. (Answer: Transcranial, transpharyngeal, transorbital, reverse Towne's [p226].)"
        ]
    },
    {
        "id": "rad_r12_sinus_projections",
        "title": "Projections for the Paranasal and Maxillary Sinuses (Granger, Caldwell, Occipitomental, Bregma Menton, Water's)",
        "badge": "15-Mark Essay Model",
        "category": "Radiology: Techniques",
        "reading_time": "13 min read",
        "key_points": [
            "Paranasal sinuses are radiographed erect to show fluid and to tell fluid shadows from other pathology (DMR Reference, p227).",
            "Granger PA: forehead and nose touch; baseline 90 degrees to film; ray through the canthomeatal plane - petrous pyramid seen through the orbits (p227).",
            "Caldwell: ray 23 degrees to the canthomeatal line, entering 3 cm above the external occipital protuberance, exiting at the glabella; petrous ridge in the lower third of the orbit (p228).",
            "0 degree OM: nose and chin touch, baseline 45 degrees to film, ray horizontal through the occiput - middle third fractures (p229).",
            "30 degree OM: same position, ray 30 degrees to the horizontal through the lower border of the orbit (p230).",
            "Bregma menton: cassette parallel to the floor, only the chin touches, ray enters bregma and exits menton (p231).",
            "PA Water's: only the chin touches, canthomeatal line 37 degrees to the film, ray from vertex to acanthion; mouth open shows the sphenoid sinus (p232).",
            "Extraoral machine exposure for these views: 70-80 kVp, 60-50 mA, 1.6 s with Bucky grid (p227-232)."
        ],
        "clinical_pearl": "Water's view is a balancing act with the petrous shadows: extend the head too little and they fall on the lower antrum; too much and the antra are foreshortened and the floor is lost. The quick check is a line from the external auditory meatus to the mental protuberance standing perpendicular to the cassette.",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Describe the radiographic projections used to examine the maxillary sinus. Add a note on the Water's view.
* **Short Notes (5 Marks each):** (a) PA Water's view; (b) Occipitomental projections; (c) Caldwell projection; (d) Radiographic views for middle third fractures.
* **Brief Answers (2 Marks each):** (1) Angle of canthomeatal line in Water's; (2) Why are sinuses radiographed erect; (3) Point of entry in the Caldwell view; (4) How to show the sphenoid sinus on a Water's; (5) What touches the cassette in the bregma menton view.

### Purpose *(DMR Reference, p227)*
* Radiography of the paranasal sinuses "is used to study the relationship of the sinuses to each other and to the surrounding structures". Lateral and/or anteroposterior views may be taken.
* Routinely taken **erect**, to demonstrate the **presence or absence of fluid** and to differentiate **fluid shadows** from other pathology."""
            },
            {
                "title": "2. Posteroanterior Projections: Granger and Caldwell",
                "content": """| Item | A. Posteroanterior (Granger) - Figs 12.2A, B (p227) | B. Inclined posteroanterior (Caldwell) - Fig. 12.3 (p228) |
| :--- | :--- | :--- |
| **Structures shown** | Excellent for the **inner and middle ear** - petrous pyramid viewed **through the orbits**; frontal sinuses above the frontonasal suture; anterior ethmoidal cells either side of the nasal fossa; sphenoid sinuses projected through the nasal fossa below or between the ethmoids; upper antrum superimposed by the petrosae | Petrous ridges superimposed on the maxillary sinuses, allowing more accurate examination of the **orbits and ethmoidal air cells**; superior border of the petrous ridge projected in the **lower third of the orbit** |
| **Film placement** | Cassette perpendicular to the floor, long axis vertical | Same |
| **Patient** | Midsagittal plane vertical and perpendicular to the cassette; **only forehead and nose touch**; radiographic baseline **at 90 degrees** to the film | Same; canthomeatal line perpendicular to the cassette |
| **Central ray** | To the midline of the skull, through the **canthomeatal plane perpendicular** to the film | **23 degrees to the canthomeatal line**, entering about **3 cm above the external occipital protuberance**, exiting at the **glabella** |
| **Exposure (extraoral machine)** | **kVp 70-80, mA 60-50, 1.6 s (Bucky grid)** | **kVp 70-80, mA 60-50, 1.6 s (Bucky grid)** |

### Landmarks on the Granger View (Fig. 12.2B, p227)
1. Maxillary tuberosity; 2. Petrous pyramid (houses inner ear); 3. Coronoid process; 4. Crista galli; 5. Dorsum sella; 6. Ethmoid air cells; 7. Sphenoid air cells; 8. Floor of the sphenoid sinus; 9. Floor of the nasal fossa; 10. Floor of the posterior cranial fossa; 11. Frontal process of zygoma; 12. Mandibular condyle; 13. Floor of the anterior cranial fossa; 14. Temporal surface of greater wing of sphenoid (linea innominata); 15. Mandibular neck; 16. Foramen rotundum; 17. Superior orbital fissure; 18. Inferior orbital fissure; 19. Maxillary antrum; 20. Mandibular ramus; 21. Mandibular angle; 22. Anterior nasal spine; 23. Nasal septum; 24. Supraorbital rim; 25. Infraorbital rim; 26. Anterior maxilla."""
            },
            {
                "title": "3. Maxillary Sinus Projections: Occipitomental, Bregma Menton and Water's",
                "content": """| View | Structures shown | Film and patient | Central ray |
| :--- | :--- | :--- | :--- |
| **1. Standard occipitomental (0 degree OM)** (Figs 12.4A, B, p229) | Facial skeleton and maxillary antra, avoiding the dense skull base; **middle third fractures** (Le Fort I, II, III, zygomatic complex, naso-ethmoidal complex, orbital blow out) and **coronoid fractures** | Cassette vertical; midsagittal plane vertical and perpendicular; **only nose and chin touch**; head tipped back, baseline **45 degrees** to the film | **Horizontally through the occiput** (beam perpendicular to the film) |
| **2. Modified (30 degree OM)** (Figs 12.5A, B, p230) | Facial skeleton from a different angle - detects bony displacements; middle third fractures (Le Fort I, II, III) and coronoid fractures | As above; **nasion centred** on the cassette; baseline 45 degrees | **30 degrees to the horizontal**, through the **lower border of the orbit** (aimed downwards) |
| **3. Bregma menton** (Figs 12.6A, B, p231) | Walls of the maxillary sinus (especially **posterior**), orbits, zygomatic arches, nasal septum; medial or lateral deviation of any part of the mandible | Cassette **parallel to the floor** (holder or table); midsagittal plane vertical and perpendicular; chin extended so the lower border of the mandible is as parallel to the cassette as possible; **only the chin touches**; canthomeatal line approximately parallel to the film | **Enters at the bregma, exits at the menton** |
| **4. PA Water's** (Figs 12.7A to C, p232-233) | **Maxillary, frontal and ethmoidal sinuses**; **sphenoid sinus** if the mouth is open (projected on the palate); orbit, frontozygomatic suture, nasal cavity, coronoid process, zygomatic arch | Cassette vertical; midsagittal plane vertical and perpendicular; head extended so **only the chin touches**; cassette centred on the **acanthion**; **canthomeatal line 37 degrees** to the film; line from **external auditory meatus to mental protuberance perpendicular** to the film | Perpendicular to the midpoint of the film; **enters at the vertex, exits at the acanthion** |

**Exposure for all four (extraoral machine):** **kVp 70-80, mA 60-50, 1.6 s (Bucky grid)** *(p229-232)*.

### Water's Positioning Detail *(p232)*
* Aim: extend the head just enough to place the dense **petrosal shadows immediately below the antral floors**.
* **Too little** extension - petrosal shadows on the **lower part of the antrum**.
* **Too much** extension - antral shadows **foreshortened**, antral floor not shown.
* **Water's (1915):** tip of the nose **0.5 to 1.5 cm** from the cassette.
* **Mahoney (1930):** orbitomeatal line at **37 degrees to the horizontal** places the petrosal shadows correctly.
* Easy visual check: line from the **external auditory meatus to the mental protuberance perpendicular** to the cassette.

### Landmarks on the Water's View (Fig. 12.7C, p233)
1. Frontal sinus; 2. Orbital roof (anterior margin); 3. Ethmoidal air cells; 4. Crista galli; 5. Sphenoid ridge (posterior portion of orbital roof); 6. Orbital floor (anterior margin); 7. Linea innominata; 8. Zygomatic process of frontal bone; 9. Frontozygomatic suture; 10. Zygoma; 11. Zygomatic arch; 12. Infraorbital foramen; 13. Superior orbital fissure; 14. Foramen rotundum; 15. Maxillary sinus; 16. Anterior nasal spine; 17. Nasal septum; 18. Hard palate; 19. Coronoid process; 20. Mandibular condyle; 21. Mandibular angle; 22. Inferior border of mandible; 23. Foramen magnum.

""" + _EXPOSURE_NOTE
            },
            {
                "title": "4. Selection Tables: Antra, Air Sinuses and Middle Third Fractures",
                "content": """### Table 12.1: Radiographic Investigations to Examine the Antra *(DMR Reference, p250 - read from the page image)*
| Radiographic view | Area of the antrum shown |
| :--- | :--- |
| **Periapical** | Floor, base of the antral cavity, relationship with upper posterior teeth |
| **OPG** | Floor, posterior wall, base of the antral cavity, relationship with posterior teeth, allows comparison of both sides |
| **Standard occipitomental** | Main antral cavity, lateral wall, roof or upper border, medial wall, allows comparison of both sides |
| **Posterior topographic occlusal** | Floor, lower half of the antral cavity, relationship with upper posterior teeth |
| **True lateral skull** | Main antral cavity, posterior wall, anterior wall (antral shadows superimpose each other) |
| **Linear tomography (coronal or sagittal plane)** | Main antral cavity, floor, anterior wall, lateral wall, posterior wall, medial wall, roof or upper border, allows comparison of both sides |
| **Computed tomography (CT)** | Main antral cavity, floor, all walls, roof or upper border, surrounding structures, comparison of both sides, images hard and soft structures |

### Table 12.2: Radiographic Investigations for the Paranasal Air Sinuses *(p250)*
| Air sinus | Radiographic views |
| :--- | :--- |
| **Frontal** | Standard occipitomental; PA skull; true lateral skull; tomography; CT |
| **Sphenoidal** | Standard occipitomental (**mouth open**); true lateral skull; submentovertex (SMV); tomography; CT |
| **Ethmoidal** | Standard occipitomental; 30 degree occipitomental; true lateral skull; PA skull; tomography; CT |

### Table 12.5: Radiographic Investigations for Fractures of the Middle Third of the Face *(p251 - read from the page image)*
| Fracture type/site | Radiographic views |
| :--- | :--- |
| **Dentoalveolar** | Periapical; upper true occlusal; upper topographic occlusal |
| **Le Fort I** | Standard OM; 30 degree OM; true lateral skull (brow up) |
| **Le Fort II** | Standard OM; 30 degree OM; true lateral skull (brow up) |
| **Le Fort III** | Standard OM; 30 degree OM; true lateral skull (brow up); coronal section tomography; CT |
| **Zygomatic complex** | Standard OM; 30 degree OM; submentovertex (SMV); jug handle view |
| **Naso-ethmoidal complex** | True lateral skull (brow up); standard OM; 30 degree OM; soft tissue lateral view of the nose; PA Caldwell; CT |
| **Orbit** | Standard OM; true lateral (brow-up); PA Caldwell; coronal section tomography; CT |"""
            },
            {
                "title": "5. Comparison: Granger, Caldwell, OM and Water's",
                "content": """| View | What touches the cassette | Baseline to film | Central ray |
| :--- | :--- | :--- | :--- |
| Granger PA | Forehead and nose | 90 degrees | Through the canthomeatal plane, perpendicular |
| Caldwell | Forehead and nose | Canthomeatal perpendicular | 23 degrees to canthomeatal line; 3 cm above external occipital protuberance to glabella |
| 0 degree OM | Nose and chin | 45 degrees | Horizontal through the occiput |
| 30 degree OM | Nose and chin | 45 degrees | 30 degrees to horizontal through lower border of orbit |
| Bregma menton | Chin only (cassette flat) | Canthomeatal approximately parallel | Bregma to menton |
| PA Water's | Chin only | Canthomeatal 37 degrees | Vertex to acanthion, perpendicular to film |"""
            },
            {
                "title": "6. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Sinuses erect** - to show fluid (p227).
* **Granger:** petrous pyramid through the orbits - inner and middle ear (p227).
* **Caldwell: 23 degrees**; petrous ridge in the **lower third of the orbit** (p228).
* **OM: nose and chin touch, baseline 45 degrees; 30 degree OM aimed through the lower orbital border** (p229-230).
* **Water's: canthomeatal 37 degrees; mouth open for sphenoid; Water's 1915 nose 0.5-1.5 cm; Mahoney 1930** (p232).
* **70-80 kVp, 60-50 mA, 1.6 s, Bucky grid** (p227-232).

**Must-draw:** side-view positioning sketches of the PA Water's (canthomeatal line at 37 degrees, chin on cassette, ray vertex to acanthion) and the occipitomental (baseline 45 degrees, horizontal ray; 30 degree OM ray aimed down). View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Sinus Projections: Baseline and Central Ray (DMR p227-232)",
                "headers": ["View", "Baseline to film", "Central ray"],
                "rows": [
                    ["Granger PA", "90 degrees", "Through canthomeatal plane"],
                    ["Caldwell", "Canthomeatal perpendicular", "23 degrees, exits glabella"],
                    ["0 degree OM", "45 degrees", "Horizontal through occiput"],
                    ["30 degree OM", "45 degrees", "30 degrees down, lower orbital border"],
                    ["Bregma menton", "Approximately parallel", "Bregma to menton"],
                    ["PA Water's", "37 degrees", "Vertex to acanthion"]
                ]
            }
        ],
        "must_draw": "Positioning sketches: PA Water's (canthomeatal line 37 degrees to the film, only the chin touching, ray vertex to acanthion) and occipitomental (baseline 45 degrees, horizontal ray; 30 degree OM ray aimed down).",
        "viva_questions": [
            "Why are paranasal sinuses radiographed erect? (Answer: To show the presence or absence of fluid and tell fluid shadows from other pathology [p227].)",
            "What is the Granger projection best for? (Answer: Inner and middle ear - petrous pyramid seen through the orbits [p227].)",
            "Give the central ray of the Caldwell projection. (Answer: 23 degrees to the canthomeatal line, entering 3 cm above the external occipital protuberance and exiting at the glabella [p228].)",
            "Where is the petrous ridge projected in the Caldwell view? (Answer: Lower third of the orbit [p228].)",
            "What touches the cassette in the occipitomental view? (Answer: Only the nose and chin; baseline 45 degrees [p229].)",
            "What is the standard OM especially useful for? (Answer: Middle third fractures and coronoid fractures [p229].)",
            "How does the 30 degree OM differ? (Answer: Ray 30 degrees to the horizontal through the lower border of the orbit [p230].)",
            "What does the bregma menton view show? (Answer: Walls of the maxillary sinus, especially posterior, orbits, zygomatic arches, nasal septum, mandibular deviation [p231].)",
            "Angle of the canthomeatal line in Water's view? (Answer: 37 degrees to the film [p232].)",
            "How is the sphenoid sinus shown on a Water's view? (Answer: Ask the patient to open the mouth - it is projected on the palate [p232].)",
            "What happens if the head is under extended in Water's? (Answer: Petrosal shadows fall on the lower antrum [p232].)",
            "What did Water's (1915) specify? (Answer: Tip of the nose 0.5 to 1.5 cm from the cassette [p232].)",
            "What did Mahoney (1930) find? (Answer: Orbitomeatal line at 37 degrees to the horizontal places the petrosal shadows correctly [p232].)",
            "Give the exposure factors for sinus views. (Answer: 70-80 kVp, 60-50 mA, 1.6 s with Bucky grid [p227-232].)",
            "Views for a zygomatic complex fracture? (Answer: Standard OM, 30 degree OM, SMV, jug handle [p251].)",
            "Views for the sphenoidal sinus? (Answer: Standard OM with mouth open, true lateral skull, SMV, tomography, CT [p250].)"
        ]
    },
    {
        "id": "rad_r12_mandible_projections",
        "title": "Projections for the Mandible (PA, Rotated PA, Lateral Oblique)",
        "badge": "15-Mark Essay Model",
        "category": "Radiology: Techniques",
        "reading_time": "11 min read",
        "key_points": [
            "PA mandible: forehead and nose touch, baseline horizontal and perpendicular, ray at right angles through the cervical spine at the level of the angles; symphysis poorly seen (DMR Reference, p234).",
            "Rotated PA: tip of nose touches, head rotated 10 degrees to the side of interest - parotid stones, ramus expansion, submasseteric infection (p235).",
            "Lateral oblique: ala tragus line parallel to the floor, mandible protruded, ray from 2 cm below the opposite angle, directed upward -10 to -15 degrees (p236-238).",
            "Anterior body: sagittal plane 5 degrees to vertical and rotated 30 degrees; posterior body: 5 degrees and rotated 10 to 15; ramus: 10 degrees and rotated 5 (p236-238).",
            "Exposure: PA 65-80 kVp, 60-80 mA, 1.6 s (Bucky); lateral oblique intraoral machine 65-70 kVp, 7-10 mA, 0.8 s or extraoral machine 40 kVp, 40 mA, 1 s (p234-238).",
            "Table 12.4 chooses views by fracture site; Table 12.6 by salivary gland (p250-251)."
        ],
        "clinical_pearl": "In the lateral oblique the turn of the head decides what you see: turn the face towards the cassette for the incisor and premolar region, but never turn it away from the tube for the molars and ramus, or the ramus hides behind the cervical spine.",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (10 Marks):** Describe the lateral oblique projections of the mandible.
* **Short Notes (5 Marks each):** (a) PA mandible; (b) Rotated PA view; (c) Radiographic views for mandibular fractures; (d) Radiographic views for salivary glands.
* **Brief Answers (2 Marks each):** (1) Why is the symphysis poorly seen on PA mandible; (2) Rotation in the rotated PA view; (3) Point of entry of the lateral oblique; (4) Which region is lost behind the spine if the head turns away; (5) Views for condylar neck fracture.

### Basis *(DMR Reference)*
* The PA mandible gives "A posteroanterior projection of the mandibular body and the ramus. The symphysis region is not well seen because of the superimposition of the spine." *(p234)*"""
            },
            {
                "title": "2. PA Mandible and Rotated PA Mandible",
                "content": """| Item | 1. PA mandible - Figs 12.8A, B (p234) | 2. Rotated PA mandible - Figs 12.9A to C (p235) |
| :--- | :--- | :--- |
| **Structures shown** | Mandibular body and ramus; symphysis hidden by the spine. Studies fractures of the **posterior third of the body, angles, rami and lower condylar necks**; mediolateral expansion of the posterior body or rami (tumors, cysts); maxillofacial deformities; mandibular hypoplasia or hyperplasia | Tissues of one side of the face; **parotid gland** and **ramus** - stones or calculi in the parotid, mediolateral expansion of ramus lesions, **submasseteric infections** |
| **Film placement** | Cassette perpendicular to the floor, long axis vertical | Same |
| **Patient** | Sagittal plane vertical and perpendicular; head tipped down so **forehead and nose touch**; baseline **horizontal and perpendicular**; lips centred | Facing the film, occlusal plane horizontal, **tip of the nose** touching; head **rotated 10 degrees to the side of interest** - rotates the back of the skull away from the side examined |
| **Central ray** | At right angles to the film through the midsagittal plane, **through the cervical spine at the level of the angles** | At right angles to the film, **aimed down the side of the face** of interest |
| **Exposure (extraoral)** | **kVp 65-80, mA 60-80, 1.6 s (Bucky grid)** | **kVp 65-80, mA 60-80, 1.6 s (Bucky grid)** |

* Fig. 12.9C shows a rotated PA with **parotid sialography**, the central ray passing through the glands *(p235)*."""
            },
            {
                "title": "3. Lateral Oblique Projections: Anterior Body, Posterior Body and Ramus",
                "content": """| Item | A. Anterior body - Figs 12.10A, B (p236) | B. Posterior body - Figs 12.10C, D (p237) | C. Ramus - Figs 12.11A, B (p238) |
| :--- | :--- | :--- | :--- |
| **Structures shown** | Anterior body and teeth; impacted teeth, fractures, lesions of the anterior mandible | Body, teeth, ramus, angle; impacted teeth, fractures, lesions of the posterior mandible | Ramus from the angle to the condyles; **impacted third molars**, large lesions, fractures into the ramus |
| **Film placement** | Flat on the cheek, centred over the body **over the canines** | Flat on the cheek, centred over the body, **parallel to the body** | Flat on the cheek, centred over and **parallel to the ramus** |
| **Holding** | Patient's **thumb under the edge**, palm on the outer surface | Same | Same |
| **Head** | Ala tragus line parallel to the floor; mandible **protruded slightly** to clear the vertebral column; inferior border of the cassette parallel to and below the lower border of the mandible | Same | Same |
| **Sagittal plane** | **5 degrees to the vertical, rotated 30 degrees** from true lateral | **5 degrees to the vertical, rotated 10 to 15 degrees** | **10 degrees to the vertical, rotated 5 degrees** |
| **Special note** | Bicuspid and incisor region: head turned slightly **away from the tube** so nose and chin approximate the cassette | Molar and ramus region: head **not turned away** from the tube - else the ramus goes behind the vertebral column | - |
| **Central ray** | From **2 cm below the angle** of the opposite side, upward **-10 to -15 degrees**, centred on the anterior body; perpendicular to the horizontal plane of the film | Same, centred on the body | Same, to a point **posterior to the third molar region** on the side opposite the cassette, centred on the ramus |
| **Exposure** | Intraoral machine: **kVp 65-70, mA 7-10, 0.8 s**; extraoral machine: **kVp 40, mA 40, 1 s** | Same | Same |

* Figs 12.10A and C: the beam aims through the **"radiographic key hole"**; Fig. 12.11A: between the **cervical spine and the ramus** *(p236-238)*.

""" + _EXPOSURE_NOTE
            },
            {
                "title": "4. Selection Tables: Mandibular Fractures and Salivary Glands",
                "content": """### Table 12.4: Radiographic Investigations of Mandibular Fracture Sites *(DMR Reference, p250 - read from the page image)*
| Fracture site | Radiographic views |
| :--- | :--- |
| **Angle** | OPG; lateral oblique |
| **Condylar neck** | OPG; lateral oblique; reverse Towne's; transorbital |
| **Body** | OPG; lateral oblique; PA mandible; periapical of involved teeth; lower true occlusal |
| **Canine region** | OPG; lateral oblique; periapical of involved teeth; true lateral skull |
| **Symphysis** | Lower true occlusal; lower anterior topographic occlusal |
| **Ramus** | OPG; lateral oblique; PA mandible |
| **Coronoid process** | OPG; lateral oblique; standard occipitomental |

### Table 12.6: Radiographic Projections for the Parotid and Submandibular Glands *(p251)*
| Salivary gland | Radiographic views |
| :--- | :--- |
| **Parotid** | OPG; lateral oblique; rotated PA or AP; intraoral view of the cheek |
| **Submandibular** | OPG; lateral oblique; lower true occlusal view; lower posterior topographic view; true lateral skull (with the tongue depressed) |"""
            },
            {
                "title": "5. Comparison: The Three Lateral Obliques",
                "content": """| Region | Tilt to vertical | Rotation from true lateral | Head turn |
| :--- | :--- | :--- | :--- |
| Anterior body | 5 degrees | 30 degrees | Slightly away from the tube |
| Posterior body | 5 degrees | 10 to 15 degrees | Not away from the tube |
| Ramus | 10 degrees | 5 degrees | - |

All three: ray from 2 cm below the opposite angle, -10 to -15 degrees upward *(DMR Reference, p236-238)*."""
            },
            {
                "title": "6. High-Yield Viva Pearls & Must-Draw",
                "content": """* **PA mandible: symphysis hidden by the spine** (p234).
* **Rotated PA: 10 degrees towards the side of interest - parotid stones, submasseteric infection** (p235).
* **Lateral oblique: 2 cm below the opposite angle, -10 to -15 degrees** (p236-238).
* **Rotation 30 / 10-15 / 5 degrees** for anterior body / posterior body / ramus (p236-238).
* **Intraoral machine 65-70 kVp, 7-10 mA, 0.8 s; extraoral 40 kVp, 40 mA, 1 s** (p236-238).
* **Condylar neck fracture: OPG, lateral oblique, reverse Towne's, transorbital** (p250).

**Must-draw:** top view of the lateral oblique - cassette on the cheek of the side of interest, tube below the opposite angle aiming upward through the gap between the cervical spine and the ramus. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Lateral Oblique Positions (DMR p236-238)",
                "headers": ["Region", "Tilt", "Rotation", "Centre"],
                "rows": [
                    ["Anterior body", "5 degrees", "30 degrees", "Canine area"],
                    ["Posterior body", "5 degrees", "10-15 degrees", "Body of mandible"],
                    ["Ramus", "10 degrees", "5 degrees", "Ramus, behind third molar"]
                ]
            }
        ],
        "must_draw": "Lateral oblique mandible: cassette against the cheek, tube 2 cm below the opposite angle aimed upward -10 to -15 degrees through the radiographic key hole between cervical spine and ramus.",
        "viva_questions": [
            "Why is the symphysis poorly seen on the PA mandible? (Answer: Superimposition of the spine [p234].)",
            "Give the uses of the PA mandible. (Answer: Fractures of posterior body, angles, rami, lower condylar necks; mediolateral expansion; hypoplasia or hyperplasia [p234].)",
            "Where is the central ray directed in the PA mandible? (Answer: At right angles through the cervical spine at the level of the angles [p234].)",
            "How much is the head rotated in the rotated PA view? (Answer: 10 degrees to the side of interest [p235].)",
            "Uses of the rotated PA view? (Answer: Parotid stones, mediolateral expansion of ramus lesions, submasseteric infections [p235].)",
            "How is the cassette held in the lateral oblique? (Answer: Patient's thumb under the edge, palm on the outer surface [p236].)",
            "Why is the mandible protruded in the lateral oblique? (Answer: To separate it from the vertebral column [p236].)",
            "Where does the central ray enter in the lateral oblique? (Answer: 2 cm below the angle of the opposite side, upward -10 to -15 degrees [p236].)",
            "Head rotation for the anterior body lateral oblique? (Answer: 30 degrees from true lateral, sagittal plane 5 degrees to vertical [p236].)",
            "Head rotation for the ramus lateral oblique? (Answer: 5 degrees; sagittal plane 10 degrees to vertical [p238].)",
            "Why not turn the head away for the molar region? (Answer: The ramus would go behind the vertebral column [p237].)",
            "Exposure for lateral oblique with an intraoral machine? (Answer: 65-70 kVp, 7-10 mA, 0.8 s [p236].)",
            "Views for a symphysis fracture? (Answer: Lower true occlusal and lower anterior topographic occlusal [p250].)",
            "Views for the submandibular gland? (Answer: OPG, lateral oblique, lower true occlusal, lower posterior topographic, true lateral skull with tongue depressed [p251].)"
        ]
    },
    {
        "id": "rad_r12_skull_base_tmj_projections",
        "title": "Base of Skull, Zygomatic Arch and TMJ Projections (Submentovertex, Jug Handle, Transcranial, Transpharyngeal, Transorbital, Reverse Towne's)",
        "badge": "15-Mark Essay Model",
        "category": "Radiology: Techniques",
        "reading_time": "13 min read",
        "key_points": [
            "Submentovertex: head tipped back, vertex touches, baseline parallel to the film, ray between the angles about 1 inch from the chin; 50 kVp, 20-30 mA, 0.4 s (DMR Reference, p239).",
            "Jug handle: SMV with the cone as close as possible; exposure about one-third of the SMV time - symmetrical axial view of the zygomatic arches (p240).",
            "Transcranial: lateral TMJ surfaces and arthritic change; Lindblom (1/2 inch behind and 2 inch above the meatus), Grewcock (2 inch above), Gill (1/2 inch anterior and 2 inch above); ray +20 to +25 caudally (p241-242).",
            "Transpharyngeal (infracranial, McQueen Dell): medial condylar head and neck, mouth open, inhale through the nose; ray from the opposite side cranially -5 to -10 through the sigmoid notch (p242).",
            "Parma modification: cone removed and tube head brought close to the skin - magnifies tube side structures and reduces superimposition (p243).",
            "Transorbital (Zimmer): true en face anterior view of condylar head and neck; film 45 degrees behind the head; canthomeatal line 10 degrees; mouth wide open; ray +20 (p243).",
            "Reverse Towne's: PA mandible position with the mouth wide open and baseline at -30 degrees - high condylar neck and intracapsular fractures (p244)."
        ],
        "clinical_pearl": "Each TMJ view sees one face of the condyle: transcranial the lateral, transpharyngeal the medial, transorbital the anterior, reverse Towne's the posterior, OPG the lateral of both - and only tomography shows all aspects (Table 12.7).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Describe the radiographic projections for the temporomandibular joint.
* **Short Notes (5 Marks each):** (a) Submentovertex view; (b) Jug handle view; (c) Transcranial projection; (d) Transorbital projection; (e) Reverse Towne's view.
* **Brief Answers (2 Marks each):** (1) Another name for the transpharyngeal view; (2) Parma modification; (3) Exposure time of the jug handle view relative to SMV; (4) Point of entry in Gill's approach; (5) Which TMJ view shows the medial surface.

### Basis *(DMR Reference)*
* Submentovertex: "A full axial view of the base of the cranium" *(p239)*.
* Transorbital: "the conventional frontal TM joint projection which is most successful in delineating the joint with minimal super impositions, leading to the production of a relatively true 'enface' projection." *(p243)*"""
            },
            {
                "title": "2. Base of Skull and Zygomatic Arch: Submentovertex and Jug Handle",
                "content": """| Item | 1. Submentovertex - Figs 12.12A, B (p239) | Jug handle view (modified SMV) - Fig. 12.13 (p240) |
| :--- | :--- | :--- |
| **Structures shown** | Full axial view of the cranial base: symmetrical petrosa, mastoid process, **foramen ovale, spinosum**, carotid canals, sphenoidal sinuses, mandible, maxillary sinus, nasal septum, **odontoid process and entire atlas**, **axial inclination of the condyles**. Destructive or expansile lesions of the palate, pterygoid region, skull base, sphenoidal sinus | **Symmetrical axial view of the zygomatic arches** |
| **Film** | Cassette perpendicular to the floor, long axis vertical | Same as SMV |
| **Patient** | Head and neck **tipped back as far as possible**, **vertex touches** the cassette; midsagittal plane perpendicular; **radiographic baseline parallel** to the film | Same as SMV |
| **Central ray** | Perpendicular to the film through the midsagittal plane, **between the angles of the mandible**, perpendicular to a line joining the **mandibular first molars (about 1 inch from the chin)**. For the **petrous portion**: at right angles (or **5 degrees to the horizontal**) midway between the external auditory meatus | **Cone brought as close as possible** to the patient (magnifies skull base structures) |
| **Exposure** | **kVp 50, mA 20-30, 0.4 s** | **kVp less than 50, mA 20-30, 0.4 s**; exposure time reduced to about **one-third** of the SMV |"""
            },
            {
                "title": "3. TMJ: Transcranial and Transpharyngeal Projections",
                "content": """### 1. Transcranial (Figs 12.14A to D) *(DMR Reference, p241-242)*
* **Structures shown:** most useful for **arthritic changes on the articular surface**; bony relationship of the joint. **Central and medial surfaces are not seen.**
* **Film:** flat against the ear, centred over the TMJ of interest, parallel to the sagittal plane.
* **Patient:** sagittal plane vertical; **ala tragus line parallel** to the floor; taken in **three mouth positions: open, rest, closed**.
* **Central ray - point of entry by technique:**

| Technique | Point of entry |
| :--- | :--- |
| **A. Post auricular (Lindblom)** | **1/2 inch behind and 2 inch above** the auditory meatus - ray from posteriorly along the long axis of the condyle (medial pole more posterior than lateral) |
| **B. Grewcock** | **2 inch above** the external auditory meatus |
| **C. Gill** | **1/2 inch anterior and 2 inch above** the external auditory meatus |

* In all three the ray is directed **caudally at +20 to +25 degrees**; exit through the TMJ of interest. Fig. 12.14: **25 degrees positive from the opposite side and anteriorly 20 degrees**.
* **Exposure (intraoral machine): kVp 70, mA 07, 1.5 s** (read from the page image, p242).

### 2. Transpharyngeal (Infracranial or McQueen Dell Technique) (Figs 12.15A to C) *(p242-243)*
* **Structures shown:** lateral projection of the **medial surface of the condylar head and neck**; usually **mouth open** so the joint projects into the air of the **nasopharynx** - increasing contrast.
* **Film:** flat against the ear, centred **1/2 inch anterior** to the external auditory meatus, parallel to the sagittal plane.
* **Patient:** sagittal plane vertical and parallel to the film; occlusal plane parallel to the transverse axis of the film (nasopharynx in line with the joint); **slowly inhale through the nose** during exposure; **mouth open** so the condyles leave the skull base and the opposite **mandibular notch enlarges**.
* **Central ray:** from the **opposite side, cranially, -5 to -10 degrees posteriorly**, through the **mandibular notch** (window between coronoid, condyle and zygomatic arch) of the opposite side, below the skull base, to the joint of interest. *In-book difference kept:* Fig. 12.15A states **superiorly 5 to 10 degrees and posteriorly approximately 10 degrees** (p242).
* **Exposure:** intraoral machine **kVp 65-70, mA 7-10, 0.8 s**; extraoral machine **kVp 40, mA 40, 1 s** (p243).
* **Parma modification:** the lead lined open ended cone is removed and the tube head brought close to the skin - **magnifies tube side structures** and **reduces superimposition** (p243)."""
            },
            {
                "title": "4. TMJ: Transorbital and Reverse Towne's Projections",
                "content": """### 3. Transorbital (Zimmer Projection) (Figs 12.16A to C) *(DMR Reference, p243)*
* **Structures shown:** **anterior view** of the TMJ; **medial displacement of a fractured condyle** and **fracture of the condylar neck**.
* **Film:** behind the head at **45 degrees to the sagittal plane**.
* **Patient:** sagittal plane vertical; **canthomeatal line 10 degrees** to the horizontal, head tipped down; **mouth wide open**.
* **Central ray:** tube head in front of the face; ray to the joint at **+20 degrees**, striking the cassette at right angles. Point of entry: **A.** pupil of the same eye (looking straight ahead); **B.** medial canthus of the same eye; **C.** medial canthus of the opposite eye (Fig. 12.16A). *In-book difference kept:* Fig. 12.16A states **downward approximately 20 degrees and laterally approximately 30 degrees through the contralateral orbit**.
* **Exposure:** intraoral machine **kVp 65-70, mA 7-10, 0.8 s**; extraoral machine **kVp 40, mA 40, 1 s**.

### 4. Reverse Towne's (Figs 12.17A, B) *(p244)*
* **Structures shown:** **condylar neck and head** - **high condylar neck fractures, intracapsular fractures**, quality of articular surfaces, condylar hypoplasia or hypertrophy.
* **Film:** cassette perpendicular to the floor, long axis vertical.
* **Patient:** as for the **PA mandible** - sagittal plane vertical and perpendicular, lips centred, **only the forehead touches**; differences: **mouth wide open** and the radiographic baseline at **negative 30 degrees** to the film (Fig. 12.17A: "30 degrees to the film").
* **Central ray:** through the midsagittal plane at the level of the mandible, perpendicular to the film.
* **Exposure (extraoral):** **kVp 70-80, mA 60-50, 1.6 s (Bucky grid)**.

### Table 12.7: Radiographic Investigations of the TMJ *(p251 - read from the page image)*
| Radiographic view | Area of the joint seen |
| :--- | :--- |
| **Transcranial** | **Lateral aspect** of glenoid fossa, articular eminence, joint space, condylar head |
| **Transpharyngeal** | **Medial aspect** of condylar head and neck, articular surface |
| **OPG** | **Lateral view** of both condylar heads lying within the focal trough |
| **Reverse Towne's** | **Posterior view** of both condylar heads and necks |
| **Transorbital** | **Anterior view** of condylar head and neck, articular surface |
| **Tomography** | **All aspects** of glenoid fossa, articular eminence, joint space, condylar head |"""
            },
            {
                "title": "5. Comparison: TMJ Projections",
                "content": """| View | Aspect seen | Mouth | Central ray | Exposure |
| :--- | :--- | :--- | :--- | :--- |
| Transcranial | Lateral | Open, rest, closed | +20 to +25 caudally (Lindblom / Grewcock / Gill entry) | 70 kVp, 07 mA, 1.5 s (intraoral) |
| Transpharyngeal | Medial | Open | Opposite side, cranially -5 to -10, through sigmoid notch | 65-70 kVp, 7-10 mA, 0.8 s |
| Transorbital | Anterior (en face) | Wide open | +20 from the front, through the orbit | 65-70 kVp, 7-10 mA, 0.8 s |
| Reverse Towne's | Posterior | Wide open | Perpendicular; baseline -30 | 70-80 kVp, 60-50 mA, 1.6 s |"""
            },
            {
                "title": "6. High-Yield Viva Pearls & Must-Draw",
                "content": """* **SMV: vertex touches, baseline parallel; ray about 1 inch from the chin; 50 kVp, 0.4 s** (p239).
* **Jug handle: cone close, one-third SMV exposure** (p240).
* **Lindblom 1/2 inch behind + 2 inch above; Grewcock 2 inch above; Gill 1/2 inch in front + 2 inch above; +20 to +25** (p241-242).
* **Transpharyngeal = infracranial = McQueen Dell; inhale through the nose** (p242).
* **Parma: cone removed, tube to skin** (p243).
* **Transorbital = Zimmer; film 45 degrees; canthomeatal 10 degrees** (p243).
* **Reverse Towne's: baseline -30, mouth wide open** (p244).

**Must-draw:** four TMJ schematics side by side - transcranial ray from above the ear, transpharyngeal ray up through the opposite sigmoid notch, transorbital ray through the orbit, reverse Towne's PA with mouth open - each labelled with the condylar surface it shows. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Table 12.7: TMJ Views and the Aspect Seen (DMR p251)",
                "headers": ["View", "Aspect of joint"],
                "rows": [
                    ["Transcranial", "Lateral"],
                    ["Transpharyngeal", "Medial"],
                    ["OPG", "Lateral of both condyles"],
                    ["Reverse Towne's", "Posterior of both condyles"],
                    ["Transorbital", "Anterior"],
                    ["Tomography", "All aspects"]
                ]
            }
        ],
        "must_draw": "TMJ projections: transcranial (ray from 2 inch above the meatus, +20 to +25), transpharyngeal (opposite sigmoid notch, -5 to -10), transorbital (through the orbit, film 45 degrees behind) and reverse Towne's (mouth open, baseline -30), each labelled with the condylar aspect seen.",
        "viva_questions": [
            "What does the submentovertex view show? (Answer: Full axial view of the cranial base - foramen ovale and spinosum, petrosa, sphenoid sinus, odontoid, condylar inclination [p239].)",
            "Where does the central ray enter in the SMV? (Answer: Between the angles of the mandible, about 1 inch from the chin [p239].)",
            "Exposure for the SMV? (Answer: 50 kVp, 20-30 mA, 0.4 s [p239].)",
            "What is the jug handle view? (Answer: A modified SMV with the cone close to the patient for a symmetrical axial view of the zygomatic arches [p240].)",
            "Jug handle exposure time? (Answer: About one-third of the SMV [p240].)",
            "What is the transcranial view most useful for? (Answer: Arthritic changes on the articular surface; central and medial surfaces not seen [p241].)",
            "Give the point of entry in Lindblom's technique. (Answer: 1/2 inch behind and 2 inch above the auditory meatus [p241].)",
            "Give the point of entry in Gill's approach. (Answer: 1/2 inch anterior and 2 inch above the external auditory meatus [p242].)",
            "Angle of the ray in transcranial techniques? (Answer: Caudally +20 to +25 degrees [p242].)",
            "Other names of the transpharyngeal view? (Answer: Infracranial or McQueen Dell technique [p242].)",
            "Why does the patient inhale through the nose in the transpharyngeal view? (Answer: To fill the nasopharynx with air, increasing contrast [p242].)",
            "What is the Parma modification? (Answer: The cone is removed and the tube head brought close to the skin, magnifying tube side structures and reducing superimposition [p243].)",
            "Another name for the transorbital view? (Answer: Zimmer projection [p243].)",
            "Where is the film in the transorbital view? (Answer: Behind the head at 45 degrees to the sagittal plane [p243].)",
            "How does reverse Towne's differ from PA mandible? (Answer: Mouth wide open and baseline at -30 degrees [p244].)",
            "Which view shows all aspects of the TMJ? (Answer: Tomography [p251].)"
        ]
    },
    {
        "id": "rad_r12_skull_cephalometric_projections",
        "title": "Skull Projections: Lateral Cephalogram, True Lateral, PA Cephalogram, PA Skull and Towne's",
        "badge": "15-Mark Essay Model",
        "category": "Radiology: Techniques",
        "reading_time": "11 min read",
        "key_points": [
            "Lateral cephalogram: right side against the cassette, ear rods, nasion positioner, orbital rod; teeth in occlusion; ray through the porion; source to midsagittal plane 60 inches (FFD 5 feet) (DMR Reference, p245).",
            "A soft tissue filter at the source or between patient and film enhances the soft tissue profile (p245).",
            "Lateral ceph exposure on a cephalometric machine: 84 kVp, 13 mAs, 1.6 s (p245).",
            "True lateral: upper skull 1/2 inch below the cassette top; ray towards the external auditory meatus; source to midcoronal plane 36 to 40 inches (p246).",
            "PA cephalogram: only the nose touches, baseline 10 degrees, ray at the bridge of the nose; 84 kVp, 13 mA, 1.5 s - facial asymmetry and orthognathic records (p247).",
            "PA skull: forehead and nose touch, baseline horizontal, ray through the occiput - skull vault fractures, Paget's, myeloma, hyperparathyroidism (p248).",
            "Towne's: AP, back of head touches, ray 30 degrees to the canthomeatal line between the external auditory canals - occipital area and condylar necks (p249)."
        ],
        "clinical_pearl": "The cephalogram is the only skull film in the chapter designed to be measured: the cephalostat fixes the head with ear rods and a nasion positioner and the source sits 60 inches from the midsagittal plane, so serial films can be superimposed for growth and treatment comparison.",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (10 Marks):** Describe the technique of the lateral cephalogram. Add a note on the PA cephalogram.
* **Short Notes (5 Marks each):** (a) True lateral skull; (b) PA skull; (c) Towne's projection; (d) Radiographic views for skull and cervical spine fractures.
* **Brief Answers (2 Marks each):** (1) Source to midsagittal distance in cephalometry; (2) Purpose of the soft tissue filter; (3) Point of entry in the lateral ceph; (4) Angle in Towne's view; (5) Conditions seen on PA skull.

### Basis *(DMR Reference)*
* Lateral cephalogram: "This projection demonstrates the bones of the face, skull as well as the soft tissue profile of the face." *(p245)*
* PA cephalogram: "It is identical to PA view of the jaws except that it is standardized and reproducible." *(p247)*"""
            },
            {
                "title": "2. Lateral Cephalogram and True Lateral Skull",
                "content": """| Item | 1. Lateral cephalogram - Figs 12.18A to C (p245) | 2. True lateral - Figs 12.19A, B (p246) |
| :--- | :--- | :--- |
| **Uses / structures** | Facial **growth and development**, trauma, disease, developmental anomalies; bones of face and skull and the **soft tissue profile**; pretreatment and post-treatment records in oral surgery and prosthetics | Skull and facial bones for trauma, disease or developmental abnormality; **nasopharyngeal soft tissues, paranasal sinuses, hard palate**; **sella turcica** conditions such as pituitary tumors in **acromegaly** |
| **Soft tissue filter** | At the X-ray source or between patient and film; removes some X-rays through the facial soft tissue, **enhancing the soft tissue profile** | - |
| **Film** | Cassette perpendicular to the floor, long axis vertical; **FFD is the largest, 5 feet** | Held vertically against the cheek, centred so the whole skull with the facial skeleton is seen |
| **Patient** | **Right side** of the head against the cassette; midsagittal plane perpendicular to the floor and parallel to the film; stabilized by **ear rods, nasion positioner and orbital rod**; **teeth in occlusion** | Sagittal plane vertical and parallel to the film; upper circumference of the skull **1/2 inch below the upper border** of the cassette; teeth in occlusion; occlusal plane parallel to the floor |
| **Central ray** | Perpendicular to the cassette **through the porion**; source to midsagittal plane **60 inches** | Perpendicular to the cassette and midsagittal plane, towards the **external auditory meatus**; source to **midcoronal** plane **36 to 40 inches** |
| **Exposure** | Cephalometric machine: **kVp 84, mAs 13, 1.6 s** | Extraoral machine: **kVp 70-80, mA 60-50, 1.6 s (Bucky grid)** |

### Landmarks on the Lateral Cephalogram (Fig. 12.18C, p245)
1. Roof of orbit (floor of anterior cranial fossa); 2. Frontal sinus; 3. Nasal bone; 4. Nasion; 5. Frontal process of zygoma (lateral orbital rim); 6. Ethmoid air cells; 7. Cerebral surface anterior cranial fossa; 8. Anterior clinoid process; 9. Posterior clinoid process; 10. Floor of sella turcica; 11. Clivus; 12. Sphenoid sinus; 13. Mastoid air cells; 14. Floor of posterior cranial fossa; 15. Odontoid process; 16. Body of C2; 17. Anterior arch of C1; 18. Mandibular condyle; 19. Mandibular neck; 20. Coronoid process; 21. Pterygoid plate; 22. Pterygo-palatine fossa; 23. Nasopharyngeal soft tissue; 24. Maxillary antrum; 25. Zygomatic recess of maxillary antrum; 26. Hard palate; 27. Premaxilla; 28. Anterior nasal spine; 29. Unerupted maxillary third molar; 30. Body of ramus; 31. Maxilla.

* Fig. 12.18B: a class I occlusion with the soft tissue profile; note the broad radiopaque vertical band of the **craniostat** and the circular **ear-plugs** *(p245)*."""
            },
            {
                "title": "3. PA Cephalogram, PA Skull and Towne's Projection",
                "content": """| Item | 3. PA cephalogram - Figs 12.20A, B (p247) | 4. PA skull - Figs 12.21A, B (p248) | 5. Towne's - Figs 12.22A to C (p249) |
| :--- | :--- | :--- | :--- |
| **Uses** | Identical to the PA jaws but **standardized and reproducible**; **facial asymmetries**; pre and postoperative comparison in **orthognathic surgery** of the mandible | Skull vault and facial bones for trauma, disease, developmental abnormality; **vault fractures**, frontal sinuses, cranial conditions (**Paget's disease, multiple myeloma, hyperparathyroidism**), **intracranial calcifications** | **Occipital area**; necks of the condyloid process |
| **Film** | Cassette perpendicular to the floor, long axis vertical | Same | Same |
| **Patient** | Sagittal plane vertical and perpendicular; head tipped down so **only the nose touches**; baseline **10 degrees** with the film; lips centred | Sagittal plane vertical and perpendicular; **forehead and nose touch**; baseline **horizontal and perpendicular**; lips centred | **AP view - back of the head touches**; canthomeatal line perpendicular to the film |
| **Central ray** | At right angles through the midsagittal plane at the **bridge of the nose** | At right angles through the midsagittal plane **through the occiput** | **30 degrees to the canthomeatal line**, passing between the **external auditory canals** |
| **Exposure** | Cephalometric machine: **kVp 84, mA 13, 1.5 s** | Extraoral: **kVp 70-80, mA 60-50, 1.6 s (Bucky grid)** | Extraoral: **kVp 70-80, mA 60-50, 1.6 s (Bucky grid)** |

### Landmarks on Towne's View (Fig. 12.22C, p249)
1. Lambdoid suture; 2. Internal occipital crest; 3. Occiput; 4. Petrous ridge of the temporal bone; 5. Posterior clinoid process; 6. Dorsum sellae; 7. Foramen magnum; 8. Mastoid air cells; 9. Internal auditory canal; 10. Head of the mandibular condyle; 11. Maxillary antrum; 12. Nasal septum; 13. Mesial wall of the maxillary antrum; 14. Roof and wall of the maxillary antrum; 15. Neck of the mandibular condyle; 16. Coronoid process of the mandible; 17. Zygomatic arch; 18. Temporomandibular joint space.

""" + _EXPOSURE_NOTE
            },
            {
                "title": "4. Selection Table: Cranium, Cervical Spine and Intracranial Injuries",
                "content": """### Table 12.3 *(DMR Reference, p250 - read from the page image)*
| Fracture type/site | Radiographic views |
| :--- | :--- |
| **Skull vault** | PA skull; true lateral; AP skull; tangential views of the trauma site |
| **Cranial base** | True lateral (brow up); tomography; submentovertex (SMV); CT |
| **Cervical spine** | True lateral of the neck; AP neck; tomography; CT |
| **Intracranial injuries** | CT |"""
            },
            {
                "title": "5. Comparison: Lateral Ceph versus True Lateral; PA Ceph versus PA Skull",
                "content": """| Feature | Lateral cephalogram | True lateral skull |
| :--- | :--- | :--- |
| Head fixation | Ear rods, nasion positioner, orbital rod | Film held against the cheek |
| Centre | Porion | External auditory meatus |
| Distance | 60 inches to midsagittal (FFD 5 feet) | 36-40 inches to midcoronal |
| Machine | Cephalometric, 84 kVp, 13 mAs, 1.6 s | Extraoral, 70-80 kVp, 60-50 mA, 1.6 s |
| Use | Growth, records, soft tissue profile | Survey; sella, sinuses, nasopharynx |

| Feature | PA cephalogram | PA skull |
| :--- | :--- | :--- |
| Contact | Nose only | Forehead and nose |
| Baseline | 10 degrees | Horizontal, perpendicular |
| Central ray | Bridge of the nose | Through the occiput |
| Use | Asymmetry, orthognathic records (standardized) | Vault fractures, Paget's, myeloma, hyperparathyroidism |"""
            },
            {
                "title": "6. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Lateral ceph: ray through the porion; 60 inches; ear rods, nasion positioner, orbital rod; 84 kVp, 13 mAs, 1.6 s** (p245).
* **Soft tissue filter - enhances the facial profile** (p245).
* **True lateral: 36-40 inches to the midcoronal plane; skull 1/2 inch below cassette top** (p246).
* **PA ceph: nose only, baseline 10 degrees, bridge of the nose** (p247).
* **PA skull: Paget's, multiple myeloma, hyperparathyroidism** (p248).
* **Towne's: 30 degrees to the canthomeatal line; back of head touches** (p249).
* **Intracranial injuries: CT** (Table 12.3, p250).

**Must-draw:** the cephalostat - ear rods in both meati, nasion positioner, cassette parallel to the midsagittal plane, source 60 inches away with the central ray through the porion and a soft tissue filter. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Skull Projections at a Glance (DMR p245-249)",
                "headers": ["View", "Contact / position", "Central ray"],
                "rows": [
                    ["Lateral cephalogram", "Right side to cassette, ear rods", "Through porion, 60 inches"],
                    ["True lateral", "Sagittal plane parallel", "Towards external auditory meatus"],
                    ["PA cephalogram", "Nose only, baseline 10 degrees", "Bridge of the nose"],
                    ["PA skull", "Forehead and nose", "Through the occiput"],
                    ["Towne's", "Back of head (AP)", "30 degrees to canthomeatal line"]
                ]
            }
        ],
        "must_draw": "Cephalostat set-up for the lateral cephalogram: ear rods, nasion positioner, cassette parallel to the midsagittal plane, source 60 inches away with the central ray through the porion and a soft tissue filter; beside it the Towne's 30 degree beam.",
        "viva_questions": [
            "Uses of the lateral cephalogram? (Answer: Facial growth and development, trauma, disease, anomalies; pre and post-treatment records [p245].)",
            "What stabilizes the head for a lateral ceph? (Answer: Ear rods, nasion positioner and orbital rod [p245].)",
            "Through which point is the central ray directed in the lateral ceph? (Answer: The porion [p245].)",
            "Distance from source to midsagittal plane in cephalometry? (Answer: 60 inches [p245].)",
            "Purpose of the soft tissue filter? (Answer: Removes some X-rays through the facial soft tissue, enhancing the soft tissue profile [p245].)",
            "Exposure for a lateral ceph? (Answer: 84 kVp, 13 mAs, 1.6 s on a cephalometric machine [p245].)",
            "Which side of the head faces the cassette in the lateral ceph? (Answer: The right side [p245].)",
            "What sella turcica condition is seen on the true lateral? (Answer: Pituitary tumors in acromegaly [p246].)",
            "Source to midcoronal distance for true lateral? (Answer: 36 to 40 inches [p246].)",
            "Uses of the PA cephalogram? (Answer: Facial asymmetries; pre and postoperative orthognathic comparisons [p247].)",
            "Where is the central ray centred in the PA ceph? (Answer: At the level of the bridge of the nose [p247].)",
            "Conditions examined on the PA skull? (Answer: Vault fractures, frontal sinuses, Paget's disease, multiple myeloma, hyperparathyroidism, intracranial calcifications [p248].)",
            "Angle of the central ray in Towne's view? (Answer: 30 degrees to the canthomeatal line [p249].)",
            "What is Towne's view mainly used for? (Answer: The occipital area; condylar necks can also be viewed [p249].)",
            "Best investigation for intracranial injuries per Table 12.3? (Answer: CT [p250].)"
        ]
    }
]
