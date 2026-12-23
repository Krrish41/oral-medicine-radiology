# -*- coding: utf-8 -*-
"""
TOM Reference Chapter 24 (Disorders of Maxillary Sinus, PDF p662-680) merged with
DMR Reference Chapter 31 (Disorders of the Maxillary Sinus, PDF p767-789).
Every fact carries its book and PDF page. Where the books differ, both versions are kept.
Antroliths in DMR are described in its Chapter 32, which belongs to a later batch.

Topics
 1. Development of the Maxillary Sinus and Other Paranasal Sinuses
 2. Anatomy and Functions of the Maxillary Sinus
 3. Clinical Examination, Transillumination, Puncture and Antroscopy
 4. Imaging of the Maxillary Sinus
 5. Classification, General Features and Developmental Disorders
 6. Mucositis, Extrinsic Inflammation and Periostitis
 7. Maxillary Sinusitis: Etiology and Clinical Features
 8. Maxillary Sinusitis: Radiology, Diagnosis and Empyema
 9. Maxillary Sinusitis: Management
10. Antral Pseudocyst (Benign Mucosal Cyst)
11. Sinus Mucocele
12. Postoperative Maxillary Cyst (Surgical Ciliated Cyst)
13. Odontogenic Cysts and Tumors that Invade the Sinus
14. Antral Polyp
15. Antral Papilloma and Osteoma
16. Carcinoma of the Maxillary Sinus: Etiology and Clinical Features
17. Carcinoma of the Maxillary Sinus: Radiology, Management and Metastasis
18. Fungal Pseudotumor and Craniofacial Fibrous Dysplasia
19. Root and Foreign Bodies in the Antrum
20. Sinus Contusion and Blow-out Fracture
21. Isolated, Zygomatic Complex and Tuberosity Fractures
22. Oroantral Fistula: Causes and Clinical Features
23. Oroantral Fistula: Diagnosis and Management
24. Antroliths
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


_CAT = "Oral Medicine: Salivary Glands and Sinus"
_PRED = "### Likely Questions (Predicted - No Past University Papers in Workspace)"
_BOOK = "### Likely Questions (The Textbook's Own Questions, TOM p680, Marked TB; Others Predicted)"
_VIEW = "View the vector diagram in the **Diagrams & Spotters** tab."


def _topic(tid, title, badge, points, pearl, sections, comparisons, must_draw, viva):
    words = sum(len(s["content"].split()) for s in sections)
    return {
        "id": "om_m24_" + tid, "title": title, "badge": badge, "category": _CAT,
        "reading_time": f"{max(5, round(words / 90))} min read",
        "key_points": points, "clinical_pearl": pearl, "sections": sections,
        "comparisons": comparisons, "must_draw": must_draw, "viva_questions": _vq(*viva),
    }


_LONG, _SHORT = "15-Mark Essay Model", "Short Essay Model"

CHAPTERS = [
    _topic("development", "Development of the Maxillary Sinus and Other Paranasal Sinuses", _SHORT, [
        "The maxillary sinuses are the first to develop (DMR p767).",
        "Start: about 12 weeks (TOM p662) or by the 17th day in utero (DMR p767).",
        "At birth: small and slit-like, no more than 8 mm anteroposteriorly (DMR p767).",
        "End of the 2nd year: about half the adult size (TOM p662).",
        "Lateral growth usually stops by the 15th year; average volume about 15 ml (DMR p767)."
    ], "The sinus grows downward but its opening stays high up. That is why pus does not drain well when the patient stands upright (TOM p662; the posture remark is extra).", [
        _sec("1. Likely Exam Questions & Definitions", _PRED + """
* **Short Essay (10 Marks):** Describe the development of the maxillary sinus.
* **Short Notes (5 Marks each):** (a) Pneumatization of the maxilla; (b) Frontal sinus; (c) Ethmoidal air cells; (d) Sphenoid sinus.
* **Brief Answers (2 Marks each):** (1) Paranasal sinuses; (2) Sinus at birth; (3) Antronasal duct; (4) Volume of the maxillary sinus; (5) Intersinus septum.

### Say It Word for Word
* **Paranasal sinuses:** "Paranasal sinuses are the air filled spaces present with some bone around the nasal cavities." *(TOM p662)*
* **Paranasal sinuses (DMR):** "The paranasal sinuses are air filled cavities of the craniofacial complex, comprising the maxillary, frontal, and sphenoidal sinuses and the ethmoidal air cells." *(DMR p767)*"""),
        _sec("2. Why Dentists Study Them", """### Importance *(TOM p662, DMR p767)*
* The four sinuses are **frontal, maxillary, sphenoidal and ethmoidal**.
* The maxillary sinus is the **largest** and lies closest to the maxillary teeth, so it matters most to the dentist.
* Sinus disease may **mimic** dental disease. Dental disease may spread to the sinus or mimic sinus disease."""),
        _sec("3. Development of the Maxillary Sinus: TOM", """### Step by Step *(TOM p662-663)*
1. **4th week:** the dorsal part of the 1st pharyngeal arch forms the **maxillary process**. It grows forwards beneath the eye and gives the maxilla, the zygomatic bone and part of the temporal bone.
2. **About 12 weeks:** the sinus starts as an **evagination from the primitive ethmoid infundibulum** in the lateral wall of the middle meatus, when nasal epithelium invades the maxillary mesenchyme.
3. **At birth:** the maxilla is full of deciduous tooth germs very close to the orbital floor, so the superior dental nerves and vessels travel only a short distance.
4. **Separation:** the alveolar and orbital parts are slowly separated by cancellous bone, which is resorbed as the sinus enlarges.
5. **Pneumatization** of the maxilla begins just below the orbital floor.
6. **Expansion:** downward, forward and backward from the first evagination, whose site persists as the **antronasal duct**. Down growth leaves the ostium in a position **unfavorable for gravitational drainage**.
7. **End of the 1st year:** sideways growth has reached beneath the orbit as far as the **infraorbital canal**.
8. **End of the 2nd year:** about **half** of its adult size.
9. **Facial growth:** surface deposition on the face, alveolar processes and palate goes with resorption of the inside of the sinus."""),
        _sec("4. Development of the Maxillary Sinus: DMR", """### Dates *(DMR p767)*

| Age | Finding |
| :--- | :--- |
| **17th day in utero** | Becomes apparent; invagination just above the inferior concha in the middle meatus, growing laterally |
| **Birth** | Small, slit-like, in the most medial part of the maxilla; greatest anteroposterior size no more than **8 mm** |
| **2nd year** | Reaches laterally to the infraorbital canals |
| **9th year** | Reaches the zygomatic bones and the level of the nasal fossae |
| **15th year** | Lateral growth usually stops |
| **Adult** | Average volume about **15 ml**; may enlarge throughout life and extend into the zygomatic, alveolar, frontal and sometimes the palatal process |"""),
        _sec("5. The Other Sinuses", """### Ethmoidal, Frontal, Sphenoid *(DMR p767-768)*

| Sinus | Start | Key facts |
| :--- | :--- | :--- |
| **Ethmoidal air cells** | 5th fetal month, from the nasal fossae | Many small chambers, **8 to 15** cells; grow until the end of puberty; may extend into maxillary, lacrimal, frontal, sphenoid and palatine bones |
| **Frontal** | After the **5th or 6th year** | Fails to develop in about **4 percent**; two asymmetrical cavities above the supraorbital ridges and nasion, parted by the **intersinus septum**; drains by the frontonasal duct or through the anterior ethmoid cells and infundibulum |
| **Sphenoid** | 4th fetal month, from the sphenoethmoidal recess | Minute at birth; mostly develops after puberty; asymmetrical; may reach the dorsum sellae, clinoid process, wings and pterygoid processes; ostium **2 to 3 mm** |

**Must-draw:** Size of the maxillary sinus at birth, 2 years, 9 years and in the adult. """ + _VIEW),
    ], [
        _cmp("Development of the Maxillary Sinus in the Two Books", "Point|TOM p662|DMR p767", "Start|About 12 weeks|By the 17th day in utero", "Infraorbital canal reached|End of the 1st year|2nd year", "Size at 2 years|About half of adult size|Not stated", "Adult volume|Not stated|About 15 ml"),
        _cmp("The Four Sinuses (DMR p767-768)", "Sinus|Begins|Remember", "Maxillary|First of all|Largest, 15 ml", "Ethmoidal|5th fetal month|8 to 15 cells", "Frontal|5th or 6th year|Absent in 4 percent", "Sphenoid|4th fetal month|Ostium 2 to 3 mm"),
    ], "Frontal outline of the maxilla showing the sinus at birth, 2 years, 9 years and adult, with the high ostium.", [
        "Name the four paranasal sinuses.|Frontal, maxillary, sphenoidal and ethmoidal [TOM p662]",
        "Which paranasal sinus develops first?|The maxillary sinus [DMR p767]",
        "Which is the largest paranasal sinus?|The maxillary sinus [TOM p662]",
        "When does the maxillary sinus start to develop?|About 12 weeks in TOM; by the 17th day in utero in DMR [TOM p662, DMR p767]",
        "From where does it evaginate?|The primitive ethmoid infundibulum in the lateral wall of the middle meatus [TOM p662]",
        "What persists at the site of the first evagination?|The antronasal duct [TOM p662]",
        "Size of the sinus at birth?|Slit-like, no more than 8 mm anteroposteriorly [DMR p767]",
        "Size at the end of the 2nd year?|About half of its adult size [TOM p662]",
        "When does lateral growth stop?|Usually by the 15th year [DMR p767]",
        "Average volume of the adult sinus?|About 15 ml [DMR p767]",
        "Why is drainage of the sinus poor?|Down growth leaves the ostium high, unfavorable for gravitational drainage [TOM p662]",
        "How many ethmoidal air cells are there?|8 to 15 [DMR p767]",
        "How often is the frontal sinus absent?|In about 4 percent of people [DMR p767]",
        "Diameter of the sphenoid ostium?|2 to 3 mm [DMR p768]"]),

    _topic("anatomy_functions", "Anatomy and Functions of the Maxillary Sinus", _LONG, [
        "Also called the antrum of Highmore; paired, pyramidal, base medial and apex in the zygomatic process (TOM p663).",
        "About 3.5 cm high, 2.5 cm wide and 3.2 cm anteroposteriorly (TOM p663, DMR p768).",
        "Opens into the middle meatus in the lower part of the hiatus semilunaris (TOM p663).",
        "Floor lies about 1 cm below the nasal floor; first and second molar roots are closest (TOM p663).",
        "Lining: mucoperiosteum with pseudostratified ciliated columnar epithelium (TOM p663)."
    ], "Upper molar pain with sound teeth may come from the sinus, because both share the superior alveolar nerves (TOM p663, p666; the link is extra).", [
        _sec("1. Likely Exam Questions & Definitions", _PRED + """
* **Long Essay (15 Marks):** Describe the anatomy of the maxillary sinus with its walls, relations and functions.
* **Short Notes (5 Marks each):** (a) Floor of the maxillary sinus; (b) Functions of the maxillary sinus; (c) Radiological anatomy of the sinus; (d) Ostium of the sinus.
* **Brief Answers (2 Marks each):** (1) Antrum of Highmore; (2) Epithelial lining; (3) Nerve supply; (4) Tooth nearest to the sinus; (5) Lymph drainage.

### Say It Word for Word
* **Maxillary sinuses:** "They are the paired structures located largely in the body of maxilla and are mirror images of each other." *(TOM p663)*"""),
        _sec("2. Shape, Size and Opening", """### Basic Facts *(TOM p663, DMR p768)*
* **Shape:** pyramid. **Base** faces medially to the lateral wall of the nose. **Apex** points laterally into the zygomatic process of the maxilla.
* **Size:** up to **3.5 cm** high, **2.5 cm** wide, **3.2 cm** anteroposteriorly.
* **Opening:** middle meatus of the nose, lower part of the **hiatus semilunaris**.
* **Lining:** mucoperiosteum with **pseudostratified ciliated columnar epithelium**. It has slightly fewer mucous glands than the nose, and healthy cilia move mucus toward the opening."""),
        _sec("3. Walls and Relations", """### Walls: What Each Is and Why It Matters *(TOM p663, DMR p768)*

| Wall | What it is | Why it matters |
| :--- | :--- | :--- |
| **Roof** | Floor of the orbit, crossed by the infraorbital nerve; flat, slopes slightly anteriorly and laterally | Antral infection may involve infraorbital vessels and nerve; tumors may enter the orbit |
| **Medial part of the roof** | Sloping wall of the ethmoidal sinuses | Disease may spread from there to the maxillary sinus |
| **Floor** | Alveolar process; curved; about **1 cm** below the floor of the nose; may have incomplete bony septa between roots, mostly at the back | Roots of molars and premolars may ridge it or project into it |
| **Medial wall** | Nasal cavity; slightly convex toward the sinus | Carries the opening |
| **Posterior wall** | Pterygopalatine fossa; bulges toward the infratemporal fossa | Tumor here causes trismus (p672) |
| **Lateral wall** | Zygoma and cheek | Tumor here swells the cheek (p672) |
| **Anterior wall** | Cheek; depressed by the **canine fossa**, convex toward the sinus | Entry for the Caldwell-Luc approach (p675) |

**Nearest teeth:** 1st and 2nd molars, then the premolars and 3rd molar *(TOM p663)*."""),
        _sec("4. Vessels and Nerves", """### Supply *(TOM p663, DMR p768)*
* **Arteries:** facial, infraorbital and greater palatine.
* **Veins:** into the facial vein and the pterygoid plexus.
* **Lymph:** submandibular nodes.
* **Nerves:** infraorbital and the anterior, middle and posterior superior alveolar nerves. DMR names only the infraorbital and posterior superior alveolar nerves."""),
        _sec("5. Radiological Anatomy", """### Normal Film *(TOM p663, DMR p768-770)*
* A **radiolucent cavity** in the maxilla with well-defined, dense, corticated radiopaque walls.
* Bony septa and blood vessel canals give their own shadows.
* The radiolucent **zygomatic recess** may mimic disease on a panoramic film *(DMR p770, figure legend)*.
* The two sinuses are often asymmetrical on CT *(DMR p770, figure legend)*."""),
        _sec("6. Functions", """### TOM p663
1. **Lightens the face** by about the weight of a pair of spectacles.
2. **Resonance** for the singing voice; also affects how the voice reaches one's own ear.
3. **Insulates** the orbits from temperature changes in the nose.
4. **Air conditioning:** watery secretion of serous glands humidifies the air.
5. **Water conservation:** warms inspired air to raise its moisture.
6. **Olfaction:** pneumatization may have evolved to increase the olfactory mucosa.

### Added by DMR p768
Air reservoir, ventilation, protection, insulation of the cerebrum and orbits, participation in the formation of the cranium.

**Must-draw:** Frontal section with the walls, ostium and molar roots. """ + _VIEW),
    ], [
        _cmp("Walls of the Sinus and Tumor Spread (TOM p663, p672)", "Wall|Relation|Sign when a tumor reaches it", "Roof|Orbit|Diplopia, proptosis", "Floor|Molar and premolar roots|Loose teeth, palatal swelling", "Medial|Nose|Obstruction, bleeding", "Posterior|Pterygopalatine fossa|Trismus, stuffy ear", "Lateral|Zygoma, cheek|Facial and vestibular swelling"),
    ], "Frontal section of the maxillary sinus with orbit, nose, ostium high on the medial wall, molar roots in the floor and the zygomatic apex.", [
        "Another name for the maxillary sinus?|Antrum of Highmore [TOM p663]",
        "Shape of the sinus?|Pyramidal, with the base medial and the apex in the zygomatic process [TOM p663]",
        "Average size of the sinus?|3.5 cm high, 2.5 cm wide and 3.2 cm anteroposteriorly [DMR p768]",
        "Where does the sinus open?|Into the middle meatus, in the lower part of the hiatus semilunaris [TOM p663]",
        "Epithelium of the sinus?|Pseudostratified ciliated columnar epithelium [TOM p663]",
        "What forms the roof?|The floor of the orbit [TOM p663]",
        "Which nerve crosses the roof?|The infraorbital nerve [TOM p663]",
        "How far is the sinus floor below the nasal floor?|About 1 cm [TOM p663]",
        "Which teeth lie closest to the sinus?|First and second molars [TOM p663]",
        "What lies behind the posterior wall?|The pterygopalatine fossa [TOM p663]",
        "What depresses the anterior wall?|The canine fossa [TOM p663]",
        "Lymph drainage of the sinus?|Submandibular nodes [TOM p663]",
        "Blood supply of the sinus?|Facial, infraorbital and greater palatine arteries [TOM p663]",
        "How much weight does the sinus save?|About the weight of a pair of spectacles [TOM p663]",
        "Name three functions of the sinus.|Resonance, insulation and air conditioning [TOM p663]"]),

    _topic("examination", "Clinical Examination, Transillumination, Antral Puncture and Antroscopy", _SHORT, [
        "Palpate the facial wall above the premolars, where the bone is thinnest (TOM p663).",
        "Transillumination: a bright light in the closed mouth of a patient in a dark room (TOM p664).",
        "Failed transillumination: pus, solid lesion or mucosal thickening (TOM p664).",
        "Proof puncture goes through the inferior meatus, aiming at the tragus of the same ear (TOM p664).",
        "Antroscopy is used mainly in orbital blow-out fracture when other tests are inconclusive (TOM p664)."
    ], "A large cyst full of clear fluid is opaque on the film but glows on transillumination. Solid disease is dark on both tests (TOM p664; the second sentence is extra).", [
        _sec("1. Likely Exam Questions & Definitions", _PRED + """
* **Short Essay (10 Marks):** Describe the clinical examination and investigation of the maxillary sinus.
* **Short Notes (5 Marks each):** (a) Transillumination test; (b) Proof puncture of the antrum; (c) Fiberoptic antroscopy; (d) Rhinoscopy.
* **Brief Answers (2 Marks each):** (1) Nasendoscopy; (2) Trocar and cannula; (3) Site for palpating the sinus; (4) Epiphora."""),
        _sec("2. Clinical Examination", """### Look, Feel, Look Inside *(TOM p663-664)*
1. **Middle third of the face:** asymmetry, deformity, swelling, erythema, ecchymosis or hematoma. Note **epiphora**, nasal obstruction, epistaxis, and other discharge or odor from the nostril.
2. **Extraoral palpation:** facial wall of the sinus **above the premolar**, where the bone is thinnest, through the cheek or directly in the mouth.
3. **Intraoral:** alveolar ulceration, expansion, tenderness or paresthesia of the upper molar and premolar region. **Biopsy a palatal ulcer** that has no obvious cause and does not heal within **1 week**."""),
        _sec("3. Looking into the Nose", """### Rhinoscopy and Nasendoscopy *(TOM p664)*
* **Rhinoscopy:** nasal speculum with headlight or mirrors. A topical vasoconstrictor shrinks a large inferior turbinate that hides the middle turbinate and meatus. The hiatus semilunaris and **bulla ethmoidalis** are seen anteriorly; the ostium can be probed more posteriorly. Pus may be seen in the middle meatus.
* **Nasendoscopy:** under local anesthesia a narrow fiberoptic endoscope looks at the opening in the middle meatus. It is important because sinus disease usually starts there."""),
        _sec("4. Transillumination", """### Method and Reading *(TOM p664)*
1. Darken the room and remove the maxillary prosthesis.
2. Put an electrically safe bright light into the mouth and close the lips.
3. Compare the two sides at the **medial third of the infraorbital rim**.

| Result | Meaning |
| :--- | :--- |
| **Good light** | Air in the sinus |
| **Difference between sides** | Unilateral disease |
| **No light** | Pus, solid lesion or mucosal thickening |
| **Opaque film but brilliantly clear light** | Large cyst with clear fluid |"""),
        _sec("5. Puncture and Antroscopy", """### Proof Puncture *(TOM p664)*
1. Topical vasoconstrictor and analgesic spray.
2. Pass the **trocar and cannula** under the attachment of the **inferior turbinate** up to the genu.
3. Hold the trocar in the palm with the index finger along it as control and a stop.
4. Aim at the **tragus of the same ear** while the head is held still.
5. Moderate pressure with a rotary movement perforates the thinnest part of the lateral inferior meatal wall, just behind the **lacrimal duct orifice**.
6. Advance to the lateral sinus wall, withdraw several millimeters and remove the trocar.
7. Aspirate with an empty syringe and send for **bacteriology and cytology**.

### Fiberoptic Antroscopy *(TOM p664)*
* For sinuses that do not respond to treatment and for suspicious areas on the film; outpatient, local anesthesia.
* A sharp trocar and cannula goes through the anesthetized oral or nasal mucosa, bone and sinus mucosa. The endoscope follows along the cannula.
* Mainly used in **orbital blow-out fracture** when clinical and radiological examination is inconclusive.

**Must-draw:** Path of the trocar below the inferior turbinate and the transillumination of both sinuses. """ + _VIEW),
    ], [
        _cmp("Transillumination versus Radiograph (TOM p664)", "Content|Transillumination|Radiograph", "Air|Bright|Radiolucent", "Clear cyst fluid|Bright|Opaque", "Pus or solid lesion|Dark|Opaque"),
        _cmp("Puncture versus Antroscopy (TOM p664)", "Feature|Proof puncture|Antroscopy", "Purpose|Sample for culture and cytology|Direct view", "Route|Inferior meatus|Oral or nasal mucosa", "Main use|Confirm the film|Blow-out fracture that stays unclear"),
    ], "Coronal section with a trocar passing below the inferior turbinate into the antrum; beside it a face with one bright and one dark sinus.", [
        "Where is the facial wall of the sinus thinnest?|Above the premolar [TOM p663]",
        "When should a palatal ulcer be biopsied?|When it has no obvious cause and does not heal within 1 week [TOM p664]",
        "Why is a vasoconstrictor used in rhinoscopy?|To shrink a large inferior turbinate that hides the middle meatus [TOM p664]",
        "Where does sinus disease usually start?|In the middle meatus [TOM p664]",
        "Where is transillumination compared?|At the medial third of the infraorbital rim [TOM p664]",
        "What must be removed before transillumination?|The maxillary prosthesis [TOM p664]",
        "What does good transillumination mean?|Air in the sinus [TOM p664]",
        "What does failure of transillumination mean?|Pus, a solid lesion or mucosal thickening [TOM p664]",
        "What is opaque on film but clear on transillumination?|A large cyst filled with clear fluid [TOM p664]",
        "Route of proof puncture?|Through the inferior meatus [TOM p664]",
        "Where is the trocar aimed?|At the tragus of the ear on the same side [TOM p664]",
        "Which is the thinnest part of the inferior meatal wall?|Just behind the lacrimal duct orifice [TOM p664]",
        "What tests are done on the aspirate?|Bacteriological and cytological examination [TOM p664]",
        "Main use of fiberoptic antroscopy?|Orbital blow-out fracture when other findings are inconclusive [TOM p664]"]),

    _topic("imaging", "Imaging of the Maxillary Sinus", _LONG, [
        "Water's view is the best plain film for the maxillary sinuses (DMR p770).",
        "Periapical film: sinus floor and its relation to the posterior teeth (TOM p664, DMR p770).",
        "Coronal CT shows the osteomeatal complex best (DMR p771).",
        "MRI: soft tissue disease is bright on T2; air and cortical bone give no signal (TOM p664, DMR p771).",
        "Bone scan may show antral carcinoma in bone before the film does (TOM p664)."
    ], "One film is never enough for the sinus. Start with Water's view, then ask for coronal CT if disease is chronic or bone looks eaten (DMR p770-771; the order is extra).", [
        _sec("1. Likely Exam Questions & Definitions", _PRED + """
* **Long Essay (15 Marks):** Discuss the radiographic views and advanced imaging used for the maxillary sinus.
* **Short Notes (5 Marks each):** (a) Water's view; (b) CT of the paranasal sinuses; (c) MRI of the sinus; (d) Panoramic view of the sinus; (e) Scintigraphy in antral carcinoma.
* **Brief Answers (2 Marks each):** (1) Caldwell view; (2) Submentovertex view; (3) Osteomeatal complex; (4) Ultrasound of the sinus."""),
        _sec("2. Plain Films", """### View and What It Shows *(TOM p664, DMR p770)*

| View | What it shows | Limit or note |
| :--- | :--- | :--- |
| **Periapical** | Floor, base of the antral cavity, relation to upper posterior teeth | Small area (extra) |
| **Lateral maxillary occlusal** | More extensive view of the sinus | Good for root tips (DMR p786) |
| **Panoramic** | Both sinuses; parts of the inferior, posterior and anteromedial walls | Phantom images make it hard to compare the two sides |
| **Caldwell posteroanterior** | Frontal sinus, ethmoidal air cells, nasal cavity, upper part of the antrum | |
| **Water's view** | Best for the maxillary sinuses: roof, medial walls, comparison of both; frontal sinus and ethmoidal cells | Sphenoid sinus is also seen when the mouth is open |
| **Lateral skull** | Sphenoid and maxillary sinuses. TOM: anterior and posterior walls. DMR: anterior and superior walls | Right and left lie over each other |
| **Submentovertex** | TOM: extent of the sphenoid sinus. DMR: lateral and posterior borders of the maxillary sinus, ethmoid cells | |
| **Tomography** | Solid masses such as antroliths in the walls or roof (DMR) | |"""),
        _sec("3. Computed Tomography", """### CT *(TOM p664, DMR p771)*
* Multiple sections in different planes; high-resolution axial and coronal CT is very revealing and non-invasive.
* Shows the **extent** of chronic or recurrent sinusitis.
* **Coronal CT** gives the best view of the **osteomeatal complex**: the region of the ostium of the maxillary sinus and the ethmoidal ostium.
* Shows the reaction of the surrounding bone.
* TOM: delineates soft tissue and allows comparison of the two sides."""),
        _sec("4. MRI, Ultrasound and Scintigraphy", """### Other Tests *(TOM p664, DMR p771)*
* **MRI:** extremely sensitive. Almost all soft tissue abnormalities give **high signal on T2**, while air and cortical bone give **no signal**. It separates retained fluid from a soft tissue mass.
* **Ultrasound:** the bony wall is so thin that high power, short duration sound waves pass through. It separates a normal sinus, a chronically inflamed lining, and a sinus filled with fluid, tumor or scar.
* **Scintigraphy:** isotopes show **physiological change before anatomical change**. When antral carcinoma enters bone, an osteoblastic response runs ahead of the destruction and shows in the **delayed phase** of the bone scan. Isotopes can also be used to destroy tumor cells.

**Must-draw:** Water's view with frontal, ethmoidal and maxillary sinuses, and a table of views. """ + _VIEW),
    ], [
        _cmp("CT versus MRI of the Sinus (TOM p664, DMR p771)", "Feature|CT|MRI", "Best for|Bone and osteomeatal complex|Soft tissue; fluid versus mass", "Air|Black (extra)|No signal", "Cortical bone|White (extra)|No signal", "Disease|Extent in chronic sinusitis|High signal on T2"),
        _cmp("Where the Books Differ on Views", "View|TOM p664|DMR p770", "Lateral skull|Anterior and posterior walls|Anterior and superior walls", "Submentovertex|Extent of the sphenoid sinus|Lateral and posterior borders of the maxillary sinus"),
    ], "Water's view outline with frontal, ethmoidal and maxillary sinuses, next to a coronal CT outline marking the osteomeatal complex.", [
        "Best plain film for the maxillary sinuses?|Water's view [DMR p770]",
        "Which film shows the sinus floor and the molar roots?|Intraoral periapical [DMR p770]",
        "What does the Caldwell view show?|Frontal sinus, ethmoidal air cells, nasal cavity and upper antrum [TOM p664]",
        "When is the sphenoid sinus seen in Water's view?|When the mouth is open [TOM p664]",
        "Weak point of the panoramic film?|Phantom images make it hard to compare the two sinuses [DMR p770]",
        "Weak point of the lateral skull view?|Each sinus lies over its pair [DMR p770]",
        "Use of the submentovertex view in TOM?|To define the extent of the sphenoid sinus [TOM p664]",
        "What does coronal CT show best?|The osteomeatal complex and nasal cavities [DMR p771]",
        "What is the osteomeatal complex?|The region of the ostium of the maxillary sinus and the ethmoidal ostium [DMR p771]",
        "Signal of sinus soft tissue disease on T2?|High [DMR p771]",
        "Which two things give no signal on MRI of the sinus?|Air and cortical bone [TOM p664]",
        "How does MRI help in an opaque sinus?|It separates retained fluid from a soft tissue mass [DMR p771]",
        "Which bone scan phase shows antral carcinoma in bone?|The delayed phase [TOM p664]",
        "Why does ultrasound work for the sinus?|The bony wall is thin enough for sound to pass [TOM p664]"]),

    _topic("classification", "Classification, General Clinical Features and Developmental Disorders of the Sinus", _LONG, [
        "TOM gives three classifications: Tables 24.1 to 24.3 (TOM p665).",
        "DMR uses seven headings, A to G, from traumatic to syndromes (DMR p769).",
        "Intrinsic disease starts in the sinus; extrinsic disease starts outside and presses or infiltrates (DMR p770).",
        "Crouzon, Treacher Collins and Binder syndromes give small sinuses (TOM p664, DMR p771).",
        "General signs: pressure, changed voice, pain on moving the head, tender teeth (DMR p770)."
    ], "Write the third TOM classification in the exam. It starts with developmental disorders and ends with antroliths, so nothing is left out (TOM p665; the advice is extra).", [
        _sec("1. Likely Exam Questions & Definitions", _BOOK + """
* **Long Essay (15 Marks):** Classify maxillary sinus disorders. Write in detail about types, etiology, clinical features, radiological features and management of maxillary sinusitis. **(TB)**
* **Short Notes (5 Marks each):** (a) Intrinsic and extrinsic diseases of the sinus; (b) Syndromes affecting the maxillary sinus; (c) Specific infections of the sinus.
* **Brief Answers (2 Marks each):** (1) Binder syndrome; (2) Crouzon syndrome; (3) Treacher Collins syndrome; (4) Two metabolic diseases of the sinus.

### Say It Word for Word
* **Intrinsic and extrinsic:** "Diseases associated with the maxillary sinuses include both intrinsic (primarily originating from within the sinus) and extrinsic diseases (those that originate from outside the sinus, and either impinge or infiltrate into the sinus)." *(DMR p770)*"""),
        _sec("2. Third Classification of TOM (Best to Write)", """### Table 24.3 *(TOM p665)*
1. **Developmental:** Crouzon, Treacher Collins and Binder syndromes.
2. **Inflammatory:** mucositis, maxillary sinusitis, empyema.
3. **Cyst**
    * **Non-dental:** benign mucosal cyst of the maxillary antrum, mucocele, surgical ciliated cyst.
    * **Dental:** radicular, dentigerous, globulomaxillary, odontogenic keratocyst.
4. **Benign tumor:** antral polyp, antral papilloma, osteoma, ameloblastoma.
5. **Malignant tumor:** squamous cell carcinoma, invasion by local malignant disease, metastatic carcinoma.
6. **Traumatic:** fractured root, sinus contusion, blow-out fracture, isolated injury, complex fracture, oroantral fistula, foreign bodies.
7. **Calcification:** antroliths.
8. **Miscellaneous:** fibrous dysplasia, pseudotumor."""),
        _sec("3. First and Second Classifications of TOM", """### Table 24.1 *(TOM p665)*
* **A. Traumatic:** fracture of maxilla, nasal bone, zygoma and orbital floor; hematoma; foreign bodies (root piece, bullet, antroliths); oroantral fistula.
* **B. Inflammatory:** acute and chronic sinusitis, local hyperplasia from odontogenic infection, antral polyp, osteomyelitis.
* **C. Cysts:** the printed columns run together. **Intrinsic** seems to hold mucus retention cyst, serous cyst and pseudocyst. **Extrinsic** holds odontogenic (radicular, dentigerous, primordial, keratocyst), non-odontogenic (globulomaxillary, traumatic) and aneurysmal bone cyst.
* **D. Neoplasms:** odontogenic (ameloblastoma, adenoameloblastoma, CEOT); non-odontogenic (exostosis, enostosis); malignant (squamous cell carcinoma, midline lethal granuloma).
* **E. Metabolic:** fibrous dysplasia, leontiasis ossea.

### Table 24.2 *(TOM p665)*
* **A. Infection or inflammation:** acute and chronic sinusitis.
* **B. Trauma:** oroantral communication, fracture of the maxillofacial skeleton, foreign bodies.
* **C. Cysts:** intrinsic, extrinsic. **D. Tumors:** intrinsic, extrinsic.
* **E. Other bone abnormalities:** fibrous dysplasia, Paget's disease, osteopetrosis."""),
        _sec("4. Classification of DMR", """### Table 31.1 *(DMR p769)*

| Heading | Disorders |
| :--- | :--- |
| **A. Traumatic** | Fracture of maxilla, tuberosity, nasal bone, zygoma, orbital floor (blow-out, isolated, complex); hematoma; displaced foreign bodies, root or tooth, bullets, antroliths; oroantral fistula; sinus contusion |
| **B. Infection, nonspecific** | Mucositis, acute and chronic sinusitis, empyema, local hyperplasia or periostitis, antral polyps, osteomyelitis, osteoradionecrosis |
| **B. Infection, specific** (sinus involved secondarily) | Actinomycosis, aspergillosis, blastomycosis, coccidioidomycosis, histoplasmosis, leprosy, mucormycosis, sarcoidosis, syphilis, rhinosporidiosis, tuberculosis, Wegener's granulomatosis, pseudotumor of fungal origin |
| **C. Cysts, intrinsic** | Mucous retention cyst, serous cyst, pseudocyst, benign mucosal cyst, surgical ciliated cyst, mucocele, dermoid cyst |
| **C. Cysts, extrinsic** | Radicular, dentigerous, primordial, keratocyst; globulomaxillary, traumatic cyst, aneurysmal bone cyst |
| **D. Benign odontogenic** | Ameloblastoma and variants, adenoameloblastoma, compound and complex odontomes, calcifying odontogenic epithelial tumor, cementifying fibroma, cementoma |
| **D. Benign non-odontogenic** | Antral polyp, antral papilloma, exostosis, enostosis, salivary gland tumors, myxoma, fibroma and juvenile cementofibroma, giant cell granuloma, osteoma, chondroma, central hemangioma, pseudocholesteatoma, plasmacytoma, neurogenic tumors |
| **D. Malignant** | Squamous cell carcinoma, local invasion, metastatic carcinoma, multiple myeloma, midline lethal granuloma |
| **E. Metabolic and endocrinal** | Hyperparathyroidism, fibrous dysplasia, cherubism, Paget's disease, Langerhans cell histiocytosis, leontiasis ossea, Caffey's disease, osteopetrosis, Cooley's anemia |
| **F. Calcifications** | Antroliths |
| **G. Syndromes** | Crouzon, Treacher Collins, Binder |"""),
        _sec("5. General Clinical Features", """### Any Sinus Disease *(DMR p770)*
Feeling of pressure; altered voice; pain on movement of the head; teeth or cheek sensitive to percussion; regional paresthesia or anesthesia; swelling of the face next to the maxilla."""),
        _sec("6. Developmental Disorders", """### Three Syndromes *(TOM p664, DMR p771)*

| Syndrome | What it is | Effect on the sinus |
| :--- | :--- | :--- |
| **Crouzon** | Early synostosis of the sutures; hypoplastic maxilla, high arched palate | Hypoplastic |
| **Treacher Collins** | Mandibulofacial dysostosis | Grossly and symmetrically underdeveloped, with the malar bones |
| **Binder** | Maxillonasal dysplasia: hypoplastic middle third, maxillary retrognathism, short maxilla | Maxillary hypoplasia; TOM adds the frontal sinus |

**Must-draw:** Classification tree with eight branches. """ + _VIEW),
    ], [
        _cmp("Intrinsic versus Extrinsic Sinus Disease (DMR p770, p783)", "Feature|Intrinsic|Extrinsic", "Starts|Inside the sinus|Outside the sinus", "Cortical line round a cyst|Absent|Present", "Example|Retention pseudocyst|Radicular cyst"),
        _cmp("Three Syndromes (TOM p664)", "Syndrome|Key word|Sinus", "Crouzon|Early suture fusion|Hypoplastic", "Treacher Collins|Mandibulofacial dysostosis|Symmetrically small", "Binder|Maxillonasal dysplasia|Maxillary and frontal hypoplasia"),
    ], "Tree of maxillary sinus disorders with eight branches from developmental to miscellaneous.", [
        "How many classifications does TOM give?|Three, in Tables 24.1 to 24.3 [TOM p665]",
        "What is an extrinsic sinus disease?|One that starts outside the sinus and impinges on or infiltrates it [DMR p770]",
        "Name three developmental syndromes of the sinus.|Crouzon, Treacher Collins and Binder [TOM p664]",
        "Cause of the small maxilla in Crouzon syndrome?|Early synostosis of the sutures [TOM p664]",
        "Another name for Treacher Collins syndrome?|Mandibulofacial dysostosis [TOM p664]",
        "Another name for Binder syndrome?|Maxillonasal dysplasia [TOM p664]",
        "Which palate is seen in Crouzon syndrome?|High arched palate [TOM p664]",
        "Name three non-dental cysts of the sinus.|Benign mucosal cyst, mucocele and surgical ciliated cyst [TOM p665]",
        "Name three inflammatory disorders in Table 24.3.|Mucositis, maxillary sinusitis and empyema [TOM p665]",
        "Name two specific infections that involve the sinus.|Aspergillosis and mucormycosis [DMR p769]",
        "Name three metabolic diseases in DMR's list.|Hyperparathyroidism, cherubism and Paget's disease [DMR p769]",
        "Where are antroliths placed in Table 24.3?|Under calcification [TOM p665]",
        "Name three general features of sinus disease.|Pressure, altered voice and pain on movement of the head [DMR p770]",
        "Which blood disease is in DMR's metabolic group?|Cooley's anemia [DMR p769]"]),

    _topic("mucositis", "Mucositis, Dental Inflammation of the Sinus Lining and Periostitis", _SHORT, [
        "Normal sinus mucosa is about 1 mm thick and is not seen on the film (DMR p771).",
        "Inflamed mucosa may thicken 10 to 15 times (TOM p665, DMR p771).",
        "Thickening of more than 3 mm is probably pathological (DMR p771).",
        "Film: non-corticated radiopaque band parallel to the sinus wall (TOM p665, DMR p771).",
        "Periostitis: thin halo of new bone centered above the inflamed tooth (DMR p781)."
    ], "A white ribbon on the sinus floor right above a tooth means that tooth is sick. Treat the tooth and the ribbon goes in days or weeks (DMR p781).", [
        _sec("1. Likely Exam Questions & Definitions", _PRED + """
* **Short Essay (10 Marks):** Describe the changes in the sinus caused by dental inflammatory disease.
* **Short Notes (5 Marks each):** (a) Mucositis; (b) Periostitis of the antral floor.
* **Brief Answers (2 Marks each):** (1) Normal thickness of sinus mucosa; (2) Halo-like layer; (3) Radiopaque band in the sinus.

### Say It Word for Word
* **Mucositis:** "It is the name given when there is thickened mucous membrane of maxillary sinus." *(TOM p665)*
* **Periostitis:** "The exudates from the dental inflammatory lesions can diffuse through the cortical boundary of the antral floor, this strips and elevates the periosteal lining of the cortical bone of the floor of the maxillary antrum, stimulating the periosteum to produce a thin elevated layer of new bone adjacent to the root of the involved tooth, which appears as a halo-like layer" *(DMR p781)*"""),
        _sec("2. Causes and Mechanism", """### Why the Lining Thickens *(TOM p665, DMR p771, p780-781)*
* Inflammatory disorders are caused by chemical irritation, foreign bodies, facial trauma and similar insults.
* Normal mucosa: about **1 mm**. Infection or allergy raises it **10 to 15 times**.
* **Dental cause:** periodontal or periapical disease gives a **localized** mucositis. Inflammatory exudate passes the cortical floor into the periosteum and the lining."""),
        _sec("3. Clinical Features", """### Signs *(TOM p665-666, DMR p771)*
Usually **asymptomatic** and found on a routine film. A clinical diagnosis is not possible."""),
        _sec("4. Radiographic Features", """### Mucositis *(TOM p665, DMR p771, p781)*
* A **non-corticated band**, noticeably more radiopaque than the air, **parallel to the bony wall**.
* From a few millimeters to thick, hypertrophic, redundant mucosa.
* **Dental type:** homogeneous **ribbon-shaped** shadow along the floor, centered directly above the inflammatory lesion.

### Periostitis *(DMR p781)*
* New bone, always **centered directly above** the inflammatory lesion.
* One thin radiopaque line, one very thick line, or a laminated **onion skin** look."""),
        _sec("5. Management", """### Treatment *(TOM p666, DMR p771, p781)*
Remove the cause. The dental type usually resolves in **days or weeks** after the tooth is treated.

**Must-draw:** Molar with periapical disease, ribbon of mucosa above it, and the halo of new bone. """ + _VIEW),
    ], [
        _cmp("Mucositis versus Periostitis (DMR p781)", "Feature|Mucositis|Periostitis", "What thickens|Mucosa|Periosteum lays down new bone", "Film|Soft grey ribbon, no cortex|Thin white halo or onion skin", "Position|Above the lesion, along the floor|Directly above the lesion"),
        _cmp("Normal versus Inflamed Mucosa (DMR p771)", "Feature|Normal|Inflamed", "Thickness|About 1 mm|10 to 15 times more", "On the film|Not seen|Seen as a band"),
    ], "Upper molar with a periapical lesion, thickened mucosal ribbon on the sinus floor, and a halo of new bone.", [
        "Define mucositis.|Thickened mucous membrane of the maxillary sinus [TOM p665]",
        "Normal thickness of sinus mucosa?|About 1 mm [TOM p665]",
        "How much can it thicken?|10 to 15 times [TOM p665]",
        "What thickness is probably pathological?|More than 3 mm [DMR p771]",
        "Is normal mucosa visible on a radiograph?|No [DMR p771]",
        "Is mucositis painful?|No, it is usually asymptomatic [TOM p665]",
        "Look of mucositis on the film?|A radiopaque band parallel to the bony wall [TOM p665]",
        "Does the band have a cortex?|No, it is non-corticated [DMR p771]",
        "Two dental causes?|Periodontal and periapical disease [TOM p665]",
        "How soon does dental mucositis resolve?|In days or weeks after the tooth is treated [DMR p781]",
        "What is the halo-like layer?|New bone formed by the lifted periosteum of the antral floor [DMR p781]",
        "Three looks of periostitis?|Thin line, very thick line or onion skin [DMR p781]",
        "Where is periostitis centered?|Directly above the inflammatory lesion [DMR p781]",
        "Treatment of mucositis?|Removal of the cause [TOM p666]"]),
]

CHAPTERS += [
    _topic("sinusitis_features", "Maxillary Sinusitis: Types, Etiology and Clinical Features", _LONG, [
        "Acute under 2 weeks, subacute 2 weeks to 3 months, chronic over 3 months (DMR p773).",
        "Common cold is the commonest cause of a blocked ostium (TOM p666).",
        "About 10 percent of inflammatory sinus disease comes from the teeth (DMR p771).",
        "Acute: severe constant pain, worse on stooping, with fever and discharge (TOM p666).",
        "Commonest complication: spread to the orbit (TOM p667)."
    ], "Ask the patient to bend forward. Sinus pain gets worse; pain from a pulp does not change. Hot, cold and sweet do not affect sinus pain (TOM p666; the pulp comparison is extra).", [
        _sec("1. Likely Exam Questions & Definitions", _BOOK + """
* **Long Essay (15 Marks):** Classify maxillary sinus disorders. Write in detail about types, etiology, clinical features, radiological features and management of maxillary sinusitis. **(TB)**
* **Short Notes (5 Marks each):** (a) Odontogenic sinusitis; (b) Acute maxillary sinusitis; (c) Chronic maxillary sinusitis; (d) Postural test.
* **Brief Answers (2 Marks each):** (1) Pansinusitis; (2) Postnasal drip; (3) Concha bullosa; (4) Complication of acute sinusitis; (5) Subacute sinusitis.

### Say It Word for Word
* **Sinusitis:** "Inflammation of the mucosa of the paranasal sinuses is referred to as sinusitis." *(TOM p666)*
* **Maxillary sinusitis:** "When maxillary sinus is involved, it is called as maxillary sinusitis." *(TOM p666)*
* **Pansinusitis:** "When all the sinuses are involved, it is called as pansinusitis." *(TOM p666)*
* **Maxillary sinusitis (DMR):** "There is generalized inflammation of the paranasal mucosa; the etiologic agent may be an allergen, bacterial or viral." *(DMR p771)*"""),
        _sec("2. Types by Duration", """### Three Types *(TOM p666, DMR p773)*

| Type | TOM | DMR |
| :--- | :--- | :--- |
| **Acute** | Severe pain in the sinus area | Less than **2 weeks** |
| **Subacute** | Interim stage between acute and chronic | **2 weeks to 3 months** |
| **Chronic** | From a neglected or overlooked dental focus; lining becomes thick and irregular | More than **3 months** |"""),
        _sec("3. Dental Causes", """### From the Teeth *(TOM p666, DMR p771)*
1. **Periapical infection**, mostly of upper molars and premolars, by direct extension of an apical abscess.
2. **Oroantral fistula:** accidental opening of the floor during extraction.
3. **Periodontitis:** spread from a deep pocket.
4. **Trauma** to facial bones, especially nasal and malar bones.
5. **Dental material:** overfilled root canal; the gutta-percha point enters the sinus.
6. **Implant** that penetrates the nose or sinus where bone is thin.
7. **Infected dental cyst.**

About **10 percent** of inflammatory conditions of the sinus are extensions of dental infection *(DMR p771)*."""),
        _sec("4. Non-dental Causes", """### Other Routes *(TOM p666, DMR p771, p774)*
1. **Blocked ostium**
    * **Common cold:** the commonest cause. Edema closes the antronasal duct, mucus collects and local commensal bacteria infect it.
    * **Allergic rhinitis:** edema round the ostium and retained secretion.
    * **Others:** deviated nasal septum, nasal polyp, prolonged nasotracheal intubation; stagnation and relative anaerobiasis.
2. **Direct contamination:** jumping feet first into dirty water without holding the nose, or diving.
3. **Immune deficiency:** leukemia, lymphoma, AIDS.
4. **Influenza** with secondary bacteria.
5. **Blood borne** infection.
6. **Disease of the sinus itself:** benign mucosal cyst or tumor.

**DMR on chronic disease:** deviated septum, **concha bullosa** (pneumatized middle concha), allergic rhinitis, asthma, cystic fibrosis and dental infection. **Pansinusitis in a child suggests cystic fibrosis** *(DMR p771)*. Inflammation also causes ciliary dysfunction."""),
        _sec("5. Acute Sinusitis", """### Clinical Features *(TOM p666-667, DMR p773-774)*
* **Pain:** severe, constant, localized; eyeball, cheek, frontal region. Worse on **stooping** and on biting; not affected by hot, cold or sweet fluids. Referred to teeth, orbit, head and ear.
* **Teeth:** premolars and molars sore and tender to percussion.
* **Discharge:** watery at first, then mucopurulent; clear to green or greenish-yellow in DMR. **Foul odor** when a tooth is the cause.
* **Postnasal drip:** irritation, stuffiness, difficulty in breathing.
* **Toxemia:** fever with chills, dizziness, malaise, nausea.
* **Nose:** red, inflamed anterior nares, perhaps pus.
* **Tenderness:** best tested by **thumb pressure on the cheek**, over the thin wall above the tooth roots.
* **Mouth:** mucobuccal swelling, redness and pain.
* **Postural test:** decongest the middle meatus with a cotton pledget soaked in vasoconstrictor; seat the patient with the sick sinus turned up; look for discharge after **10 to 15 minutes**.
* **Complication:** spread to the **orbit** is commonest: swelling, pain, loss of vision."""),
        _sec("6. Subacute and Chronic Sinusitis", """### Subacute *(TOM p667, DMR p774)*
No acute pain or toxemia. Purulent discharge, nasal voice, stuffiness, sore throat. Constant cough disturbs sleep.

### Chronic *(TOM p667, DMR p774)*
Tiredness, low grade fever, feeling unwell, stuffy feeling on one side of the face, nasal obstruction and discharge, headache. DMR: no external signs unless there is an acute exacerbation.

**Must-draw:** Tooth abscess, blocked ostium and cold as three routes to an infected sinus. """ + _VIEW),
    ], [
        _cmp("Acute, Subacute and Chronic Sinusitis (TOM p666-667, DMR p773-774)", "Feature|Acute|Subacute|Chronic", "Duration|Under 2 weeks|2 weeks to 3 months|Over 3 months", "Pain|Severe|Absent|Mild or none", "Toxemia|Present|Absent|Low grade fever", "Clue|Worse on stooping|Night cough, sore throat|Tiredness, stuffy face"),
        _cmp("Sinus Pain versus Dental Pain (TOM p666)", "Feature|Sinusitis|Pulpitis (extra)", "Stooping|Worse|No change", "Hot, cold, sweet|No effect|Triggers pain", "Teeth involved|Several premolars and molars|One tooth"),
    ], "Sinus with three inlets of infection: periapical abscess below, blocked ostium above, oroantral opening; pus level inside.", [
        "Define sinusitis.|Inflammation of the mucosa of the paranasal sinuses [TOM p666]",
        "What is pansinusitis?|Inflammation of all the paranasal sinuses [TOM p666]",
        "What does pansinusitis in a child suggest?|Cystic fibrosis [DMR p771]",
        "Duration of acute sinusitis?|Less than two weeks [DMR p773]",
        "Duration of chronic sinusitis?|More than three months [DMR p773]",
        "Commonest cause of blockage of the ostium?|Common cold [TOM p666]",
        "How much sinus inflammation comes from teeth?|About 10 percent [DMR p771]",
        "Which teeth usually infect the sinus?|Upper molars and premolars [TOM p666]",
        "What makes sinus pain worse?|Stooping, lowering the head and biting on that side [TOM p666]",
        "Do hot or cold drinks affect sinus pain?|No [TOM p666]",
        "What does foul discharge suggest?|Sinusitis from infected teeth [TOM p666]",
        "Best way to elicit tenderness?|Thumb pressure on the cheek [TOM p666-667]",
        "How is the postural test done?|The affected sinus is turned up for 10 to 15 minutes after decongestion, then the middle meatus is checked for discharge [TOM p667]",
        "Commonest complication of acute sinusitis?|Spread of infection to the orbit [TOM p667]",
        "What is concha bullosa?|Pneumatization of the middle concha [DMR p774]",
        "Why does a subacute patient sleep badly?|A constant irritating cough [TOM p667]"]),

    _topic("sinusitis_radiology", "Maxillary Sinusitis: Radiology and Diagnosis, with Empyema", _LONG, [
        "Four patterns: floor only, all round, full except the ostium, completely full (TOM p667, DMR p774).",
        "Infection gives smooth mucosa parallel to the wall; allergy gives lobulated mucosa (TOM p667, DMR p774).",
        "Fluid level: straight horizontal border with a meniscus; it shifts when the head is tilted (DMR p774).",
        "Antral halo: remodeled antral floor above an infected tooth (TOM p667).",
        "Healing begins from the interior of the sinus as clear areas (TOM p667, DMR p774)."
    ], "Not sure if it is fluid? Tilt the head, wait and take a second film with a horizontal beam. Fluid finds a new level; thick mucosa stays where it is (DMR p774; the last clause is extra).", [
        _sec("1. Likely Exam Questions & Definitions", _PRED + """
* **Short Essay (10 Marks):** Describe the radiographic features of acute and chronic maxillary sinusitis.
* **Short Notes (5 Marks each):** (a) Air-fluid level; (b) Antral halo appearance; (c) Empyema of the maxillary sinus; (d) MRI in chronic sinusitis.
* **Brief Answers (2 Marks each):** (1) Allergic sinusitis on the film; (2) Reactive sclerosis; (3) Inspissated mucus on MRI; (4) Resolution of sinusitis.

### Say It Word for Word
* **Empyema:** "This is a cavity filled with pus." *(DMR p775)*"""),
        _sec("2. Four Patterns on Water's View", """### How the Air Is Lost *(TOM p667, DMR p774)*
Thick mucosa and secretions reduce the air, so the sinus turns **radiopaque**.
1. **Localized** thickening along the floor.
2. **Generalized** thickening round the entire wall.
3. **Complete filling except** near the ostium on the medial wall.
4. **Complete** opacification.

The frontal and sphenoidal sinuses may show the same changes."""),
        _sec("3. Mucosa: Infection or Allergy", """### Outline of the Lining *(TOM p667, DMR p774)*
* **Infection:** smoother and straighter, parallel to the sinus wall or floor.
* **Allergy:** lobulated.
* It may be uniform or polypoidal."""),
        _sec("4. Air-fluid Level", """### Reading and Proving It *(DMR p773-774)*
* Transudate, exudate, blood and diseased mucosa look alike in density. **Shape and distribution** tell them apart.
* Fluid lies in the **lowest part**. Its border with the air is **horizontal and straight with a meniscus**.
* **Proof:** tilt the head and take another film. The central ray must be **horizontal** and at the level of the interface. Allow enough time for the fluid to move.
* The look is so typical that a second film is seldom needed *(figure legend, p773)*."""),
        _sec("5. Chronic Disease and Resolution", """### Bone and Healing *(TOM p667, DMR p773-774)*
* **Chronic:** persistent opacity with **sclerosis or thickening** of the sinus wall. Resorption of the border is unusual (DMR).
* **Antral halo (TOM):** infected teeth cause resorption of the antral floor and remodeling.
* **Resolution:** small clear areas start in the **interior** as the mucosa shrinks, until the sinus looks normal.
* Progressive inflammation may blur the sinus borders; reactive sclerosis is most apparent at the **zygomaticoalveolar crest** *(figure legend, p773)*."""),
        _sec("6. CT and MRI", """### Additional Imaging *(DMR p774-775)*

| Study | Finding |
| :--- | :--- |
| **CT** | Thick mucosa that may block the ostium; smooth or irregular swelling; walls thick, sclerotic or fibrotic; dystrophic calcification |
| **MRI T1** | Low to intermediate signal |
| **MRI T2** | High signal of inflamed mucosa; low signal of sclerosis and fibrosis |
| **Inspissated mucus** | May be **dark on all sequences**: a false negative MRI |
| **T1 with gadolinium** | Inflamed mucosa enhances intensely; fluid does not |"""),
        _sec("7. Diagnosis and Empyema", """### Diagnosis *(TOM p667)*
* **Transillumination:** opaque on the affected side.
* **Films:** Water's view and OPG.
* **Laboratory:** raised leukocyte count; acute infiltrate with edema and often hemorrhage; cellular proliferation in chronic cases.

### Empyema *(DMR p775)*
* A sequel of an ostium blocked by thick inflamed mucosa or another disease; probably a variant of mucocele or pyocele.
* Sinus **completely radiopaque**; surrounding walls lose calcium and nearby trabecular bone looks hazy.
* May extend into bone and cause **osteomyelitis**.

**Must-draw:** Four patterns of opacity and an air-fluid level before and after tilting the head. """ + _VIEW),
    ], [
        _cmp("Infective versus Allergic Mucosa (TOM p667, DMR p774)", "Feature|Infection|Allergy", "Outline|Smooth, straight|Lobulated", "Relation to the wall|Parallel|Not parallel (extra)"),
        _cmp("Acute versus Chronic Sinusitis on the Film (TOM p667, DMR p773-774)", "Feature|Acute|Chronic", "Fluid level|May be present|Less typical (extra)", "Walls|Visible, normal|Sclerotic or thick", "Course|Clears from the interior|Opacity persists"),
        _cmp("Fluid versus Inflamed Mucosa on MRI (DMR p775)", "Feature|Fluid|Mucosa", "After gadolinium|No enhancement|Intense enhancement"),
    ], "Four sinus outlines with the patterns of opacity, and a fluid level that stays horizontal when the head is tilted.", [
        "Why does the sinus turn radiopaque in sinusitis?|Thick mucosa and secretions reduce its air content [TOM p667]",
        "Name the four patterns of opacity.|Localized at the floor, generalized round the wall, full except the ostium, and complete filling [TOM p667]",
        "Mucosal outline in allergy?|Lobulated [TOM p667]",
        "Mucosal outline in infection?|Smooth and parallel to the wall [DMR p774]",
        "Shape of a fluid border?|Horizontal and straight with a meniscus [DMR p774]",
        "How is a fluid level confirmed?|By a second film with the head tilted [DMR p774]",
        "Direction of the central ray for a fluid level?|Horizontal, at the level of the air-fluid interface [DMR p774]",
        "What is the antral halo?|Resorption and remodeling of the antral floor over an infected tooth [TOM p667]",
        "Bone change in chronic sinusitis?|Sclerosis or thickening of the sinus wall [DMR p774]",
        "Where does resolution begin?|In the interior of the sinus [DMR p774]",
        "What may give a false negative MRI?|Inspissated mucus that is dark on all sequences [DMR p775]",
        "What enhances after gadolinium, mucosa or fluid?|Inflamed mucosa [DMR p775]",
        "Transillumination in sinusitis?|The affected sinus is opaque [TOM p667]",
        "Define empyema of the sinus.|A cavity filled with pus [DMR p775]",
        "To what may empyema lead?|Osteomyelitis [DMR p775]"]),

    _topic("sinusitis_management", "Maxillary Sinusitis: Management", _SHORT, [
        "Goals: control infection, promote drainage, relieve pain (DMR p775).",
        "Treat the tooth first: drain through the root canal or extract (TOM p667).",
        "Doxycycline 100 mg daily is the commonest antibiotic in TOM; penicillin is also a drug of choice (TOM p667).",
        "Ephedrine nasal drops 0.5 percent; xylometazoline 0.1 percent has more rebound (TOM p667).",
        "If drugs fail: antral lavage, then antrostomy or endoscopic surgery (TOM p667-668)."
    ], "Antibiotics alone will not cure a sinus that a dead molar keeps feeding. Find and treat the tooth (TOM p667; the wording is extra).", [
        _sec("1. Likely Exam Questions & Definitions", _PRED + """
* **Short Essay (10 Marks):** Describe the management of acute and chronic maxillary sinusitis.
* **Short Notes (5 Marks each):** (a) Antral lavage; (b) Nasal decongestants; (c) Antrostomy; (d) Steam inhalation.
* **Brief Answers (2 Marks each):** (1) Dose of doxycycline; (2) Rebound effect; (3) Transnasal endoscopic surgery."""),
        _sec("2. Goals and Cause", """### First Steps *(TOM p667, DMR p775)*
* **Goals:** control the infection, promote drainage, relieve pain.
* **Remove the dental cause:** drain the periapical abscess through the root canal or extract the tooth."""),
        _sec("3. Drugs", """### Drug Table *(TOM p667)*

| Drug | Dose or strength | Note |
| :--- | :--- | :--- |
| **Doxycycline hydrochloride** | **100 mg daily** | Most commonly used antibiotic in TOM |
| **Penicillin** | Not stated | Drug of choice against most anaerobes |
| **Amoxicillin** | Not stated | In some cases |
| **Clotrimazole** | Not stated | Printed among antibiotics; it is an antifungal, so this looks like a slip for another drug |
| **Ibuprofen or nimesulide** | Not stated | Pain and inflammation |
| **Ephedrine nasal drops** | **0.5 percent** | Relief for several hours |
| **Xylometazoline** | **0.1 percent** | Alternative; more **rebound effect** |

Check doses in a pharmacology source before use (extra)."""),
        _sec("4. Steam Inhalation", """### Why It Helps *(TOM p667; printed as "stem inhalation" on p668)*
Hydrates the mucous layer and makes it less viscous, so normal **ciliary clearance** works better. Menthol or eucalyptus stimulates cold receptor nerve endings."""),
        _sec("5. Lavage and Surgery", """### When Drugs Fail *(TOM p667-668)*
1. **Antral lavage:** local anesthesia; hollow trocar and cannula through the nasal wall **beneath the inferior turbinate**; warmed saline is syringed in and returns with pus through the antronasal duct.
2. **Antrostomy:** inferior meatal or middle meatal, when the sinusitis keeps coming back.
3. **Transnasal endoscopic surgery:** a rigid instrument in the middle meatus shows the infundibulum and the natural openings.

**Must-draw:** Ladder of treatment and the path of lavage fluid. """ + _VIEW),
    ], [
        _cmp("Ephedrine versus Xylometazoline (TOM p667)", "Feature|Ephedrine|Xylometazoline", "Strength|0.5 percent|0.1 percent", "Use|Most common|Alternative", "Rebound|Less|More"),
        _cmp("Lavage, Antrostomy and Endoscopy (TOM p667-668)", "Feature|Lavage|Antrostomy|Endoscopic surgery", "When|Drugs fail|Recurrent infection|To see and open the natural ostium", "Site|Beneath the inferior turbinate|Inferior or middle meatus|Middle meatus"),
    ], "Ladder: treat tooth, antibiotic and analgesic, decongestant and steam, lavage, antrostomy, endoscopic surgery.", [
        "Three goals of treatment?|Control infection, promote drainage and relieve pain [DMR p775]",
        "First step in odontogenic sinusitis?|Drain the abscess through the root canal or extract the tooth [TOM p667]",
        "Most common antibiotic in TOM?|Doxycycline hydrochloride [TOM p667]",
        "Dose of doxycycline?|100 mg daily [TOM p667]",
        "Why is penicillin a drug of choice?|It acts against most anaerobic microorganisms [TOM p667]",
        "Strength of ephedrine drops?|0.5 percent [TOM p667]",
        "Drawback of xylometazoline?|More rebound effect [TOM p667]",
        "Two analgesics used?|Ibuprofen and nimesulide [TOM p667]",
        "How does steam inhalation help?|It hydrates mucus and helps ciliary clearance [TOM p667]",
        "What do menthol and eucalyptus do?|Stimulate cold receptor nerve endings [TOM p667]",
        "Where does the cannula enter for lavage?|Through the nasal wall beneath the inferior turbinate [TOM p667-668]",
        "What fluid is used for lavage?|Warmed saline [TOM p668]",
        "How does the fluid come out?|Through the antronasal duct [TOM p668]",
        "Two sites of antrostomy?|Inferior meatus and middle meatus [TOM p668]"]),

    _topic("pseudocyst", "Antral Pseudocyst (Benign Mucosal Cyst, Retention Pseudocyst)", _LONG, [
        "Smooth, dome-shaped radiopacity on the sinus floor without a cortical border (TOM p668, DMR p776).",
        "Not lined by epithelium, so it is a pseudocyst (DMR p775).",
        "Age 21 to 30 years; males 2 to 1 (TOM p668).",
        "The thin line of the antral floor stays intact (TOM p668, DMR p776).",
        "Treatment: none (DMR p776); large ones by Caldwell-Luc operation (TOM p669)."
    ], "Look for the white line. If the dome has its own cortex, the cyst came from a tooth outside the sinus. If the dome has none and the floor line runs intact below it, it is a pseudocyst (DMR p776, p783).", [
        _sec("1. Likely Exam Questions & Definitions", _BOOK + """
* **Short Essay (10 Marks):** Antral pseudocyst or benign mucosal cyst of maxillary antrum. **(TB)**
* **Short Notes (5 Marks each):** (a) Differential diagnosis of a dome-shaped radiopacity in the sinus; (b) Pathogenesis of retention pseudocyst.
* **Brief Answers (2 Marks each):** (1) Four synonyms; (2) Why it is a pseudocyst; (3) Caldwell-Luc operation; (4) Cystic fluid.

### Say It Word for Word
* **Retention pseudocyst:** "The term retention pseudocyst is used to describe several related conditions, the pathogenesis is controversial, but as their clinical and radiographic features are similar, no attempt is made here to differentiate them." *(DMR p775)*"""),
        _sec("2. Synonyms", """### Many Names *(TOM p668, DMR p775)*
Retention cyst, pseudocyst, lymphangiectatic cyst, false cyst, benign mucosal antral cyst, serous non-secretory retention pseudocyst, mesothelial cyst, intramural cyst. DMR adds interstitial cyst, mucous retention cyst and benign cyst of the antrum."""),
        _sec("3. Pathogenesis", """### Theories *(TOM p668, DMR p775)*
1. **Inflammatory exudate:** inflammation weakens the ducts of mucus glands. Sneezing drives mucus through the wall into soft tissue, and the leak goes on until a cyst forms. The infection may be odontogenic, or allergy may be the cause.
2. **Mechanical factors:** the sharp angle between the floor and the frontal or lateral wall. Swelling after a cold stresses and tears the tissue there.
3. **Proteolysis:** low alpha-antitrypsin in the fluid suggests that enzymes help the cyst expand.
4. **DMR:** blocked ducts of seromucous glands, or cystic degeneration in a thick inflamed lining. **Neither has an epithelial lining.**"""),
        _sec("4. Clinical Features", """### Who and What *(TOM p668, DMR p776)*
* **Age and sex:** 21 to 30 years; males **2 to 1**.
* **Site:** antral floor and lateral wall. DMR: most common in the maxillary sinus, also frontal and sphenoidal.
* **Season (DMR):** more in **April and November**.
* **DMR:** not related to extractions or periapical disease; usually asymptomatic.
* **Symptoms (TOM):** dull pain in the antral region, fullness and numbness of the cheek or upper lip, stuffiness, headache, pain in teeth and face.
* **When it fills the sinus:** prolapses through the ostium; obstruction and postnasal drip.
* **Rupture:** sneezing or nose blowing. **Copious yellow fluid** runs from the nostril."""),
        _sec("5. Radiographic Features", """### On the Film *(TOM p668, DMR p776)*

| Feature | Finding |
| :--- | :--- |
| **Shape** | Spherical, ovoid or **dome-shaped** |
| **Density** | Homogeneous, more radiopaque than the air; landmarks still show through it |
| **Margin** | Smooth and well-defined, **not corticated** |
| **Base** | Narrow or broad |
| **Site** | Floor, sometimes lateral wall; may be bilateral or multiple |
| **Size** | Fingertip to the whole sinus |
| **Bone** | No resorption; **thin line of the antral cortex persists** |
| **Mucosa** | Mucus type: thickened mucosa. Serous type: normal mucosa |

* **Best film (DMR):** panoramic; partial images on posterior periapicals.
* **MRI (DMR):** T1 low to intermediate, high if rich in protein; T2 high."""),
        _sec("6. Diagnosis and Differential Diagnosis", """### Laboratory *(TOM p668)*
Chronic inflammatory cells in the connective tissue wall. Fluid is thick, tenacious, white translucent and sterile.

### How to Tell It Apart *(TOM p669, DMR p776)*

| Lesion | How it differs |
| :--- | :--- |
| **Inflammatory lesion** | Painful |
| **Radicular cyst** | Tooth is not vital |
| **Odontogenic cyst** | Corticated border, rounder or tear-shaped, less homogeneous; lamina dura lost; antral floor missing or displaced |
| **Antral polyp** | More opaque, heterogeneous, multiple, with thick mucosa |
| **Surgical ciliated cyst** | Rounder and more radiolucent |
| **Benign neoplasm** | Less dome-shaped; if from outside, parted from the cavity by a radiopaque border |
| **Malignant neoplasm** | Destroys the osseous border |"""),
        _sec("7. Management", """### Two Views
* **TOM p669:** treat any infected adjacent tooth. Remove large cysts through a **Caldwell-Luc operation**.
* **DMR p776:** no treatment is required.

**Must-draw:** Dome-shaped pseudocyst beside a corticated radicular cyst. """ + _VIEW),
    ], [
        _cmp("Pseudocyst versus Odontogenic Cyst (TOM p669, DMR p776, p783)", "Feature|Pseudocyst|Odontogenic cyst", "Origin|Inside the sinus|Outside the sinus", "Cortex|None|Present", "Shape|Dome|Round or tear drop", "Antral floor|Intact|Raised or missing", "Tooth|Not related|Related"),
        _cmp("Pseudocyst versus Polyp (TOM p669, DMR p778)", "Feature|Pseudocyst|Polyp", "Number|Usually one|Often many", "Density|Homogeneous|Heterogeneous, more opaque", "Lining nearby|Not apparent|Thickened"),
        _cmp("Management in the Two Books", "Point|TOM p669|DMR p776", "Small|Treat the infected tooth|None", "Large|Caldwell-Luc operation|None"),
    ], "Two sinuses: a non-corticated dome on an intact floor, and a corticated cyst pushing the floor up from a tooth.", [
        "Name four synonyms of antral pseudocyst.|Retention cyst, false cyst, mesothelial cyst and intramural cyst [TOM p668]",
        "Why is it called a pseudocyst?|It is not lined by epithelium [DMR p775]",
        "Usual age and sex?|21 to 30 years, males 2 to 1 [TOM p668]",
        "In which months is it more common?|April and November [DMR p776]",
        "Commonest site in the sinus?|Antral floor and lateral wall [TOM p668]",
        "Shape on the film?|Spherical, ovoid or dome-shaped [TOM p668]",
        "Is its border corticated?|No [DMR p776]",
        "What happens to the antral floor line?|It persists and stays intact [TOM p668]",
        "What does the patient notice when it ruptures?|Copious yellow fluid from the nostril [TOM p668]",
        "What makes it rupture?|Sudden pressure change on sneezing or blowing the nose [TOM p668]",
        "Which protein is low in the cyst fluid?|Alpha-antitrypsin [TOM p668]",
        "How does an odontogenic cyst differ?|It has a corticated border and the lamina dura is lost [TOM p669]",
        "Which film shows it best?|Panoramic radiograph [DMR p776]",
        "Signal on T2?|High [DMR p776]",
        "Treatment in DMR?|None [DMR p776]",
        "Treatment of a large one in TOM?|Caldwell-Luc operation [TOM p669]"]),

    _topic("mucocele", "Sinus Mucocele (Pyocele, Mucopyocele)", _LONG, [
        "Expanding, destructive lesion from a blocked sinus ostium (TOM p669, DMR p776).",
        "Infected mucocele is a pyocele or mucopyocele (TOM p669).",
        "About 90 percent are in the ethmoidal and frontal sinuses (TOM p669, DMR p776).",
        "The sinus turns opaque and more circular as its walls thin (TOM p669, DMR p777).",
        "Treatment: Caldwell-Luc; endoscopic middle meatal antrostomy now gives good results (TOM p669)."
    ], "Opaque sinus that has become round, with a pushed eye and a stuffed nose: think of a mucocele. A cancer eats the wall; a mucocele blows it out like a balloon (TOM p669; the comparison is extra).", [
        _sec("1. Likely Exam Questions & Definitions", _PRED + """
* **Short Essay (10 Marks):** Describe the etiopathogenesis, clinical and radiographic features of sinus mucocele.
* **Short Notes (5 Marks each):** (a) Pyocele; (b) Effects of mucocele on each sinus; (c) MRI of a mucocele.
* **Brief Answers (2 Marks each):** (1) Proptosis; (2) Diplopia; (3) Lamina papyracea; (4) Scalloped border of the frontal sinus.

### Say It Word for Word
* **Sinus mucocele:** "It is an expanding destructive lesion that begins with the development of mucus retention cyst in a blocked ostium. If mucocele becomes infected, it is called as pyocele or mucopyocele." *(TOM p669)*
* **Mucocele (DMR):** "This is an expanding, destructive lesion that results from a blocked sinus ostium, due to intra-antral or intranasal inflammation, polyp or neoplasm." *(DMR p776)*"""),
        _sec("2. Etiopathogenesis", """### Two Steps *(TOM p669)*
1. **Obstruction of the ostium:** long tortuous infundibulum, inflammation in the nose or antrum, polyps, bony neoplasm. The blocked sinus acts like a cyst lined by epithelium and filled with mucin.
2. **Accumulation of mucin:** when the cavity is full the pressure rises, thins the bone, and expands and destroys the wall."""),
        _sec("3. Clinical Features", """### Direction Decides the Sign *(TOM p669, DMR p776-777)*
* **Site:** ethmoid and frontal sinuses, because the nasofrontal duct is longer and narrower than the short wide ostium of the maxillary and sphenoid sinuses.

| Expansion | Sign |
| :--- | :--- |
| **Pressure on the superior alveolar nerve** | Radiating pain |
| **Anteroinferior wall** (thinnest) | Fullness and swelling of the cheek |
| **Downward** | Loose posterior teeth |
| **Medially** | Lateral nasal wall deformed, airway blocked |
| **Into the orbit** | Diplopia and **proptosis** |"""),
        _sec("4. Radiographic Features", """### Sinus by Sinus *(TOM p669, DMR p777)*

| Sinus | Finding |
| :--- | :--- |
| **Any** | Uniform opacity; shape becomes more **circular**; septa and walls thin or destroyed; TOM: borders become sclerotic |
| **Maxillary** | Teeth displaced or resorbed |
| **Frontal** | Scalloped border becomes smooth; intersinus septum displaced |
| **Ethmoid** | Lamina papyracea displaced; orbital contents pushed |
| **Sphenoid** | Expands upward, suggesting a pituitary neoplasm |
| **Orbit** | Supramedial border displaced or destroyed |"""),
        _sec("5. CT and MRI", """### Additional Imaging *(DMR p777)*
* **CT:** shows whether any air space remains between a cyst wall and the antral wall, which helps to separate a large odontogenic cyst from a mucocele.
* **MRI:** signal varies with protein, dehydration and viscosity. Common patterns: moderate to marked high on T1 and T2, or low to intermediate on both.
* **After gadolinium:** no enhancement except a **thin peripheral rim**."""),
        _sec("6. Differential Diagnosis and Management", """### Differential Diagnosis *(TOM p669, DMR p777)*
Cyst, benign tumor, malignancy. A lesion with an **occluded ostium** should be taken as a mucocele. A large odontogenic cyst that lifts the antral floor may mimic it.

### Management *(TOM p669, DMR p777)*
* **Caldwell-Luc operation:** the traditional method.
* **Endoscopic middle meatal antrostomy:** good results now.

**Must-draw:** Sinus turned round with arrows to orbit, nose, cheek and teeth. """ + _VIEW),
    ], [
        _cmp("Mucocele versus Pseudocyst (TOM p668-669, DMR p775-777)", "Feature|Mucocele|Pseudocyst", "Ostium|Blocked|Open", "Lining|Epithelium|None", "Bone|Thinned, expanded, destroyed|Intact", "Common sinus|Ethmoid and frontal|Maxillary", "Treatment|Surgery|None, or surgery if large"),
        _cmp("Mucocele versus Malignancy (TOM p669, p672)", "Feature|Mucocele|Carcinoma", "Wall|Expanded, thin|Ragged destruction", "Shape|Circular|Irregular"),
    ], "Rounded opaque sinus with a blocked ostium and arrows to the orbit, nose, cheek and posterior teeth.", [
        "Define sinus mucocele.|An expanding destructive lesion from a blocked sinus ostium [DMR p776]",
        "What is a pyocele?|An infected mucocele [TOM p669]",
        "Which sinuses are usually affected?|Ethmoidal and frontal, about 90 percent [TOM p669]",
        "Why are those sinuses affected more?|Their duct and infundibulum are longer and narrower [TOM p669]",
        "Name three causes of ostium blockage.|Inflammation, polyp and bony neoplasm [TOM p669]",
        "Which nerve is pressed to cause radiating pain?|Superior alveolar nerve [TOM p669]",
        "Where does the cheek swelling first appear?|Over the anteroinferior aspect of the antrum [TOM p669]",
        "Two eye signs?|Diplopia and proptosis [TOM p669]",
        "Shape of the sinus on the film?|More circular [TOM p669]",
        "Change in the frontal sinus border?|The scalloped border becomes smooth [TOM p669]",
        "Which thin bone is pushed in ethmoid mucocele?|The lamina papyracea [TOM p669]",
        "What does a sphenoid mucocele imitate?|A pituitary neoplasm [TOM p669]",
        "Enhancement after gadolinium?|Only a thin peripheral rim [DMR p777]",
        "Traditional surgery?|Caldwell-Luc operation [TOM p669]",
        "Newer treatment?|Endoscopic middle meatal antrostomy [TOM p669]"]),

    _topic("postoperative_cyst", "Postoperative Maxillary Cyst (Surgical Ciliated Cyst of the Maxilla)", _SHORT, [
        "Arises years after surgery that involves the maxilla (TOM p669, DMR p777).",
        "Sinus epithelium trapped in the wound of a Caldwell-Luc incision proliferates (TOM p669).",
        "4th and 5th decades; males 2 to 1 (TOM p669).",
        "Well-defined radiolucency close to the sinus with sclerotic bone; no link with the sinus (TOM p670).",
        "Treatment: enucleation (TOM p670)."
    ], "Ask about old sinus surgery or a difficult extraction. Then inject contrast into the sinus: if the lesion stays empty, it is a surgical ciliated cyst (TOM p669-670).", [
        _sec("1. Likely Exam Questions & Definitions", _PRED + """
* **Short Notes (5 Marks each):** (a) Surgical ciliated cyst of the maxilla; (b) Contrast study in postoperative maxillary cyst.
* **Brief Answers (2 Marks each):** (1) Caldwell-Luc incision and cyst; (2) Lining of a surgical ciliated cyst; (3) Why it may look malignant.

### Say It Word for Word
* **Surgical ciliated cyst:** "It is a delayed complication arising years after surgery involving the maxilla." *(DMR p777)*
* **Postoperative maxillary cyst:** "This is also a type of sinus mucocele which occurs after trauma." *(TOM p669)*"""),
        _sec("2. Pathogenesis", """### Trapped Epithelium *(TOM p669)*
1. Lining of the maxillary sinus is caught in the wound when a **Caldwell-Luc** incision is closed.
2. It later proliferates and separates from the sinus.
3. A cavity lined by epithelium forms and mucin is secreted.
4. It may also follow a **difficult extraction** that damaged the sinus lining."""),
        _sec("3. Clinical Features", """### Who and What *(TOM p669-670, DMR p777)*
* **Age:** 4th and 5th decades; range **21 to 72 years**. **Males 2 to 1**.
* Pain, discomfort or swelling of the cheek or face, or in the palate or alveolus.
* Pus may be discharged."""),
        _sec("4. Radiographic Features", """### Film and Contrast *(TOM p670, DMR p777)*
* **Well-defined unilocular radiolucency** closely related to the sinus.
* **Sclerosis** of the surrounding bone in at least part of the margin.
* It may seem to encroach on the sinus, but **contrast injected into the sinus does not enter it**.
* As it grows, the sinus walls thin and perforate, so it may resemble a **malignant neoplasm**.
* The alveolar process may be resorbed."""),
        _sec("5. Diagnosis and Management", """### Diagnosis *(TOM p670)*
* History of trauma or operation, then pain in the sinus region.
* **Histology:** pseudostratified columnar epithelium; squamous metaplasia when chronically inflamed. Ciliated, cuboidal and squamous cells with mucus cells may be mixed.

### Management *(TOM p670)*
**Enucleation** by a suitable approach. It may recur when the wall is very thin and bone is perforated.

**Must-draw:** Contrast-filled sinus with a separate cyst beside it. """ + _VIEW),
    ], [
        _cmp("Surgical Ciliated Cyst versus Pseudocyst (TOM p668-670)", "Feature|Surgical ciliated cyst|Pseudocyst", "History|Surgery or trauma|None", "Density|Radiolucent in bone|Radiopaque in air", "Lining|Pseudostratified columnar|None", "Contrast in the sinus|Does not enter|Outlines the dome (extra)"),
    ], "Sinus filled with contrast beside a separate well-defined cyst with sclerotic border under an old Caldwell-Luc scar.", [
        "Another name for postoperative maxillary cyst?|Surgical ciliated cyst of the maxilla [TOM p669]",
        "Which operation usually causes it?|Caldwell-Luc operation [TOM p669]",
        "What is trapped in the wound?|Epithelial lining of the maxillary sinus [TOM p669]",
        "Can an extraction cause it?|Yes, a difficult one that damages the sinus lining [TOM p669]",
        "Usual decades?|Fourth and fifth [TOM p669]",
        "Age range?|21 to 72 years [TOM p669]",
        "Sex ratio?|Males 2 to 1 [TOM p669]",
        "Radiographic look?|Well-defined unilocular radiolucency close to the sinus with sclerotic bone [TOM p670]",
        "How is it shown to be separate from the sinus?|By injecting radiopaque material into the sinus [TOM p670]",
        "Why may it resemble cancer?|Thinned sinus walls eventually perforate [TOM p670]",
        "Epithelium of the cyst?|Pseudostratified columnar, with squamous metaplasia in inflamed cases [TOM p670]",
        "Treatment of choice?|Enucleation [TOM p670]",
        "When may it recur?|When the wall is very thin and the bone is perforated [TOM p670]"]),

    _topic("odontogenic_invasion", "Odontogenic Cysts and Tumors that Encroach on the Sinus", _LONG, [
        "Radicular, dentigerous and odontogenic keratocysts are the usual cysts (DMR p781-783).",
        "A radiopaque line divides the cyst from the sinus; a pseudocyst has no such line (DMR p783).",
        "The remaining air space may look like a thin saddle over the cyst (DMR p783).",
        "A large dentigerous cyst can push a third molar to the orbital floor (DMR p783).",
        "Ameloblastoma is the commonest extrinsic tumor of the sinus (TOM p672)."
    ], "Cyst or full sinus? A cyst wall is thicker and more regular, has no vessel markings, and changes the S-shaped curve of the posterolateral wall (DMR p783).", [
        _sec("1. Likely Exam Questions & Definitions", _PRED + """
* **Short Essay (10 Marks):** Discuss the radiographic features of odontogenic cysts and tumors that involve the maxillary sinus.
* **Short Notes (5 Marks each):** (a) Dentigerous cyst in the sinus; (b) Radicular cyst in the sinus; (c) Ameloblastoma of the maxillary sinus; (d) Antral loculation.
* **Brief Answers (2 Marks each):** (1) Halo appearance; (2) Saddle-shaped sinus; (3) Extrinsic tumor of the sinus."""),
        _sec("2. Cysts One by One", """### Three Cysts *(TOM p670, DMR p783)*

| Cyst | Finding |
| :--- | :--- |
| **Radicular** | Non-vital tooth, usually first molar and lateral incisor (DMR); lamina dura lost; floor raised with a **halo appearance**; a large one hides the sinus and looks like sinusitis |
| **Dentigerous** | Mostly third molar (DMR). Small: round dome with a corticated margin. Large: total opacity from a compressed antral cavity, antral outline lost. Tooth displaced, even to the **floor of the orbit** |
| **Globulomaxillary area** | Changes the border of the nasal fossa and the anterior part of the sinus |

Details of each cyst: see the Cysts of Jaw topics *(TOM Chapter 10)*."""),
        _sec("3. General Radiographic Features of Cysts", """### Look for the Line *(DMR p783)*
* Curved or oval shape with a **corticated border**.
* Homogeneous, radiopaque relative to the sinus.
* Displaces the floor. The remaining air may be a **thin saddle** over the cyst.
* Cyst cortex and sinus wall may be impossible to tell apart. The sinus shrinks as the cyst grows."""),
        _sec("4. Differential Diagnosis", """### What Else Could It Be *(DMR p783)*

| Lesion | How it differs |
| :--- | :--- |
| **Retention pseudocyst** | No cortex; an infected odontogenic cyst can lose its cortex too, so look for the related tooth |
| **Maxillary sinusitis** | Cyst walls are thicker and more regular, without vessel markings; the cyst expands the medial wall and changes the **sigmoid contour** of the posterolateral wall on axial CT |
| **Antral loculation** | Holds air, so it is more radiolucent than a cyst and than the antrum around it |"""),
        _sec("5. Odontogenic Tumors", """### Behavior *(DMR p783, TOM p672)*
* Facial deformity, nasal obstruction, displaced or loose teeth.
* The thin bony barriers and good blood supply of the region help local spread. Ameloblastoma may reach the **skull base**.
* **Ameloblastoma (TOM):** "It is most common extrinsic tumor affecting the maxillary sinus." Loose teeth, nasal obstruction, **painless** facial deformity. The sinus is invaded early, expanded and filled with a soft tissue mass; the wall is eroded.

### Radiographic Features *(DMR p783)*
* Curved, oval or **multilocular**, with a thin cortex that may be absent in aggressive tumors.
* Coarse or fine **septa** or dystrophic calcification.
* Floor displaced, cortex thin; remaining air as a thin saddle.
* A tooth or part of one may be embedded.

**Must-draw:** Radicular cyst with a halo, and a dentigerous cyst with the third molar near the orbit. """ + _VIEW),
    ], [
        _cmp("Odontogenic Cyst versus Sinusitis (DMR p783)", "Feature|Cyst filling the sinus|Sinusitis", "Wall|Thick, regular, no vessel markings|Thin, with vessel markings", "Medial wall|Expanded|Not expanded (extra)", "Posterolateral wall|Curve changed|Normal S-shaped curve (extra)"),
        _cmp("Cyst versus Antral Loculation (DMR p783)", "Feature|Cyst|Loculation", "Content|Fluid|Air", "Density|Radiopaque in the sinus|More radiolucent than the antrum"),
        _cmp("Radicular versus Dentigerous Cyst in the Sinus (TOM p670, DMR p783)", "Feature|Radicular|Dentigerous", "Tooth|Non-vital first molar or lateral incisor|Unerupted third molar", "Sign|Halo on the raised floor|Displaced tooth"),
    ], "Left: radicular cyst raising the sinus floor as a halo. Right: dentigerous cyst with a third molar pushed to the orbital floor and saddle-shaped air space.", [
        "Commonest extrinsic cysts of the sinus?|Radicular, dentigerous and odontogenic keratocysts [DMR p781-783]",
        "What divides an odontogenic cyst from the sinus?|A radiopaque line [DMR p783]",
        "Halo appearance is seen in which cyst?|Radicular cyst that elevates the sinus floor [TOM p670]",
        "Which teeth usually cause a radicular cyst here?|First molar and lateral incisor [DMR p783]",
        "Which tooth is linked to a dentigerous cyst here?|Third molar [DMR p783]",
        "How far can a third molar be pushed?|As far as the floor of the orbit [DMR p783]",
        "What is the saddle appearance?|The thin remaining sinus space over a large cyst or tumor [DMR p783]",
        "Small dentigerous cyst on the film?|Dome-shaped opacity with corticated margins at the base of the antrum [TOM p670]",
        "How do cyst walls differ from sinus walls?|Thicker, more regular and without vascular markings [DMR p783]",
        "Which wall contour changes on axial CT?|The sigmoid contour of the posterolateral wall [DMR p783]",
        "How does an antral loculation differ from a cyst?|It contains air and is more radiolucent [DMR p783]",
        "Commonest extrinsic tumor of the sinus?|Ameloblastoma [TOM p672]",
        "Is the deformity of ameloblastoma painful?|No, it is painless [TOM p672]",
        "Why do odontogenic tumors spread easily here?|Weak bony barriers and good blood supply [DMR p783]",
        "What may lie inside the tumor?|Septa, dystrophic calcification or a tooth [DMR p783]"]),

    _topic("polyp", "Antral Polyp", _LONG, [
        "Irregular fold of the thick mucosa of a chronically inflamed sinus (TOM p671, DMR p778).",
        "Young persons; maxillary sinus more than others (TOM p671).",
        "Antrochoanal polyp passes through the ostium into the nose (TOM p671, DMR p778).",
        "Saint's triad: nasal and antral polyposis, aspirin sensitivity and asthma (TOM p671).",
        "Smooth homogeneous soft masses with convex borders; may destroy bone (TOM p671)."
    ], "Before you prescribe an analgesic, ask a patient with nasal polyps about asthma and aspirin. All three together are Saint's triad (TOM p671; the advice is extra).", [
        _sec("1. Likely Exam Questions & Definitions", _BOOK + """
* **Short Essay (10 Marks):** Antral polyp. **(TB)**
* **Short Notes (5 Marks each):** (a) Saint's triad; (b) Antrochoanal polyp; (c) Polyp versus pseudocyst.
* **Brief Answers (2 Marks each):** (1) Aspirin and polyps; (2) CT of a polyp; (3) Polyp that mimics blow-out fracture.

### Say It Word for Word
* **Polyps:** "The thickened mucosa of chronically inflamed sinus frequently form irregular folds called as 'polyps'." *(TOM p671)*"""),
        _sec("2. Origin", """### Where They Form *(TOM p671, DMR p778)*
Polyposis may be in one area or in many areas of the sinus. TOM prints "polypoid atrophy" where DMR has "polyposis"."""),
        _sec("3. Clinical Features", """### Signs *(TOM p671, DMR p778)*
* **Age:** young persons.
* **Site:** maxillary sinus most; any wall. Through the ostium it appears in the nose as an **antrochoanal polyp**.
* **Symptoms:** nasal obstruction; very mild pain on pressure.
* **Saint's triad:** nasal and antral polyposis, **aspirin sensitivity** and **asthma**. Polyps may worsen the asthma by blocking the nose.
* **Growth:** pedunculated or sessile, very slow. After filling the antrum it herniates into the nose, helped by repeated sneezing or nose blowing, in about **4 to 6 percent**.
* **Ethmoid (DMR):** may destroy the lamina papyracea and cause **unilateral proptosis**."""),
        _sec("4. Radiographic Features", """### Film, CT, MRI *(TOM p671, DMR p778)*
* **Film:** homogeneous soft masses with smooth, outwardly convex borders; one or many.
* **Bone:** displaced or destroyed by pressure, medial or lateral wall.
* **Trap:** a polyp on the **roof** in a patient with a history of trauma may look like a **blow-out fracture**.
* **CT:** smooth homogeneous mass of mucoid attenuation; the surface mucosa enhances.
* **MRI:** low to intermediate on T1, high on T2. Mucosa next to it enhances more. Chronic polyps have a **heterogeneous** signal and may enhance (DMR)."""),
        _sec("5. Differential Diagnosis", """### Tell Apart *(DMR p778)*
* **Retention pseudocyst:** nearby mucosa is not usually seen. A polyp has thick mucosa round it. Many lesions suggest polyposis.
* **Benign tumor or malignancy:** polyps can move and destroy bone, and many sinus tumors are silent. **Bone destruction with opacity is an indication for biopsy.**"""),
        _sec("6. Management", """### Treatment *(TOM p671)*
Simple excision by endoscopic surgery or a Caldwell-Luc operation.

**Must-draw:** Many polyps in a sinus with one passing through the ostium into the nose. """ + _VIEW),
    ], [
        _cmp("Polyp versus Pseudocyst (DMR p778)", "Feature|Polyp|Pseudocyst", "Mucosa nearby|Thick|Not apparent", "Number|Often many|Usually one", "Bone|May be displaced or destroyed|Intact", "Cause|Chronic inflammation, allergy|Blocked duct or degeneration"),
    ], "Sinus with several polyps on thick mucosa, one herniating through the ostium into the nose, and the three circles of Saint's triad.", [
        "What is an antral polyp?|An irregular fold of the thickened mucosa of a chronically inflamed sinus [TOM p671]",
        "Which age group is affected?|Young persons [TOM p671]",
        "What is an antrochoanal polyp?|An antral polyp that passes through the ostium into the nose [TOM p671]",
        "What is Saint's triad?|Nasal and antral polyposis, aspirin sensitivity and asthma [TOM p671]",
        "Main symptom?|Nasal obstruction [TOM p671]",
        "How often does a polyp herniate into the nose?|In about 4 to 6 percent of cases [TOM p671]",
        "Radiographic look?|Homogeneous soft mass with a smooth outwardly convex border [TOM p671]",
        "Which fracture can a roof polyp mimic?|Blow-out fracture [TOM p671]",
        "Eye sign of an ethmoidal polyp?|Unilateral proptosis [DMR p778]",
        "MRI signal of a polyp?|Low to intermediate on T1 and high on T2 [TOM p671]",
        "MRI of chronic polyps?|Heterogeneous signal [DMR p778]",
        "Polyp or pseudocyst when the mucosa is thick?|Polyp [DMR p778]",
        "When is biopsy indicated?|Bone destruction with radiopacity [DMR p778]",
        "Treatment?|Excision by endoscopic surgery or Caldwell-Luc operation [TOM p671]"]),

    _topic("papilloma_osteoma", "Antral Papilloma and Osteoma", _SHORT, [
        "Antral papilloma: rare tumor of respiratory epithelium in the nose and sinuses (TOM p671, DMR p778).",
        "Papilloma: men of 20 to 25 years; warty; blocked nose on one side with bleeding (TOM p671).",
        "10 percent of papillomas are associated with carcinoma (DMR p778).",
        "Osteoma: commonest mesenchymal neoplasm of the paranasal sinuses (TOM p672).",
        "Osteoma: lobulated or round dense mass with sharp margins (TOM p672, DMR p779)."
    ], "A white, sharply cut lump in the sinus may be an osteoma, an antrolith, a fungal ball, a tooth or an odontoma. Look for layers, a pulp canal and enamel before naming it (DMR p779, p786; the advice is extra).", [
        _sec("1. Likely Exam Questions & Definitions", _PRED + """
* **Short Notes (5 Marks each):** (a) Antral papilloma; (b) Osteoma of the maxillary sinus; (c) Differential diagnosis of a dense radiopacity in the sinus.
* **Brief Answers (2 Marks each):** (1) Risk of carcinoma in papilloma; (2) Osteoma after surgery; (3) Mycolith.

### Say It Word for Word
* **Antral papilloma:** "It is a rare tumor of respiratory epithelium that occurs in the nasal cavity and the paranasal sinuses." *(TOM p671)*
* **Osteoma:** "It is most common mesenchymal neoplasm in the paranasal sinus." *(TOM p672)*"""),
        _sec("2. Benign Neoplasms in General", """### Rule *(DMR p777)*
Apart from inflammatory polyps, benign neoplasms of the sinuses are **rare** and their films are **nonspecific**: an opaque area with displaced sinus borders."""),
        _sec("3. Antral Papilloma", """### Features *(TOM p671-672, DMR p778)*
* **Age and sex:** 20 to 25 years; mostly males.
* **Site:** ethmoid and maxillary sinuses; may be an isolated polyp in the nose.
* **Symptoms:** nasal obstruction on **one side**, discharge, pain, **epistaxis**; recurring sinusitis with later obstruction on the same side.
* **Look:** **warty**.
* **Cancer:** **10 percent** are associated with carcinoma (DMR).
* **Film:** homogeneous radiopaque mass of soft tissue density; bone destruction by **pressure erosion**. Not specific; only **histology** proves it.
* **Management:** surgical excision."""),
        _sec("4. Osteoma", """### Features *(TOM p672, DMR p778-779)*
* **Age and sex:** 2nd, 3rd and 4th decades; males **2 to 1**.
* **Site:** mostly frontal and ethmoidal. The maxillary sinus has **3.9 to 28.5 percent** of all sinus osteomas (DMR).
* **Course:** slow and symptom-free. Symptoms come from a blocked ostium or infundibulum, erosion, deformity, or spread to orbit or skull.
* **Maxillary signs:** nasal obstruction, swelling of cheek or hard palate, **proptosis**, external fistula (DMR).
* It may appear after a **Caldwell-Luc operation** (DMR).
* **Film:** lobulated or rounded, homogeneous, very dense, sharp margins.
* **Differential (DMR):** antrolith, mycolith, teeth, odontoma.
* **Management:** surgical removal.

**Must-draw:** Soft warty papilloma beside a dense lobulated osteoma. """ + _VIEW),
    ], [
        _cmp("Antral Papilloma versus Osteoma (TOM p671-672, DMR p778-779)", "Feature|Papilloma|Osteoma", "Tissue|Respiratory epithelium|Bone (mesenchymal)", "Age|20 to 25 years|2nd to 4th decades", "Density|Soft tissue|Very dense", "Margin|Not specific|Sharp", "Main worry|Carcinoma in 10 percent|Blocked ostium, orbit"),
    ], "Two sinuses: soft grey warty mass eroding the wall, and a white lobulated mass with a sharp margin.", [
        "What is an antral papilloma?|A rare tumor of respiratory epithelium in the nose and paranasal sinuses [TOM p671]",
        "Age and sex of papilloma?|20 to 25 years, mostly males [TOM p671]",
        "Clinical look of papilloma?|Warty [TOM p671]",
        "Which nasal symptoms occur?|Unilateral obstruction, discharge and epistaxis [TOM p671]",
        "How many papillomas are linked to carcinoma?|10 percent [DMR p778]",
        "How is papilloma proved?|Only by histological examination [DMR p778]",
        "Why is bone destroyed in papilloma?|Pressure erosion [TOM p672]",
        "Commonest mesenchymal neoplasm of the sinuses?|Osteoma [TOM p672]",
        "Which sinuses have osteoma most often?|Frontal and ethmoidal [TOM p672]",
        "Share of osteomas in the maxillary sinus?|3.9 to 28.5 percent of those in all sinuses [DMR p779]",
        "Sex ratio of osteoma?|Males 2 to 1 [TOM p672]",
        "After which operation may osteoma occur?|Caldwell-Luc operation [DMR p779]",
        "Look of osteoma on the film?|Lobulated or rounded, dense, homogeneous, sharp margins [TOM p672]",
        "Differential diagnosis of osteoma?|Antrolith, mycolith, teeth and odontoma [DMR p779]"]),
]

CHAPTERS += [
    _topic("carcinoma_features", "Squamous Cell Carcinoma of the Maxillary Sinus: Etiology and Clinical Features", _LONG, [
        "Commonest primary tumor of the paranasal sinuses: 80 to 90 percent of cancers there (TOM p672).",
        "Mean age 60 years; males 2 to 1 (TOM p672).",
        "Risks: chronic sinusitis, snuff, smoke, boot and shoe work, nickel work (TOM p672).",
        "The wall that is involved decides the signs (TOM p672, DMR p779-780).",
        "Nodes: always involved in TOM, 10 percent in DMR (TOM p672, DMR p779)."
    ], "Loose upper teeth, a denture that no longer fits and numb gums in a patient of 60 without gum disease: think of the antrum before you extract (TOM p672; the advice is extra).", [
        _sec("1. Likely Exam Questions & Definitions", _PRED + """
* **Long Essay (15 Marks):** Describe the etiology, clinical features, radiographic features and management of carcinoma of the maxillary sinus.
* **Short Notes (5 Marks each):** (a) Dental signs of antral carcinoma; (b) Signs by the wall involved; (c) Occupational causes.
* **Brief Answers (2 Marks each):** (1) Epiphora; (2) Trismus in antral carcinoma; (3) Mean age; (4) Nickel workers.

### Say It Word for Word
* **Squamous cell carcinoma:** "It originates from metaplastic epithelium of the sinus mucous membrane lining." *(TOM p672)*"""),
        _sec("2. Frequency", """### Numbers *(TOM p672, DMR p779)*
* **80 to 90 percent** of cancers of the paranasal sinuses are squamous cell carcinoma (TOM).
* **74 percent** of paranasal sinus carcinomas start in the maxillary sinus (DMR).
* Malignant salivary gland tumors come next. Others: adenocarcinoma, sarcomas, melanoma, lymphoma (DMR).
* **Any unexplained opacity of the maxillary sinus after the age of 40 must be investigated thoroughly** (DMR)."""),
        _sec("3. Etiology", """### Causes *(TOM p672)*
* **Idiopathic:** most cases.
* **Chronic sinusitis:** infection turns respiratory epithelium into squamous epithelium (metaplasia).
* **Indigenous snuff** and a smoky atmosphere.
* **Occupation:** boot and shoe workers and nickel workers. **Furniture workers** get adenocarcinoma of the nasal passage."""),
        _sec("4. General Clinical Features", """### Signs *(TOM p672, DMR p779)*
* **Age and sex:** mean 60 years (DMR range **25 to 89**); males 2 to 1.
* Facial pain, swelling, nasal obstruction or stiffness on one side.
* **Second division of the trigeminal nerve:** intense pain or paresthesia of the midface.
* Ulcer or mass on the **hard palate**.
* **Lymph nodes:** "always present" in TOM; **10 percent** of cases in DMR."""),
        _sec("5. Signs by Wall", """### Read the Wall from the Sign *(TOM p672, DMR p779-780)*

| Wall | Signs |
| :--- | :--- |
| **Medial** | Nasal obstruction, discharge, bleeding, pain; **epiphora** if the lacrimal sac or nasolacrimal duct is blocked |
| **Floor** | Expanded alveolus, unexplained pain, numb teeth, **loose teeth**, swelling of palate or ridge, ill-fitting denture; may break into the mouth |
| **Lateral** | Swelling of face and vestibule, pain and hyperesthesia of maxillary teeth |
| **Roof** | **Diplopia, proptosis**, pain over the cheek and upper teeth |
| **Posterior** | Painful **trismus** (muscles of mastication), blocked Eustachian tube with a stuffy ear, referred pain over the second and third divisions |
| **Nerve and vessels** | Infraorbital paresthesia; epistaxis from eroded vessels |
| **Cranium** | Paresthesia of the mandibular nerve |

**Must-draw:** Sinus with five arrows, one through each wall, and the sign at each arrow. """ + _VIEW),
    ], [
        _cmp("Antral Carcinoma in the Two Books", "Point|TOM p672|DMR p779", "Lymph nodes|Always present|10 percent of cases", "Age|Mean 60 years|About 60, range 25 to 89", "Share|80 to 90 percent of sinus cancers|74 percent of sinus carcinomas start in the maxillary sinus"),
        _cmp("Carcinoma versus Sinusitis (TOM p666-672, DMR p779-780)", "Feature|Carcinoma|Sinusitis", "Age|About 60|Any", "Teeth|Loose, numb|Tender to percussion", "Bone|Destroyed|Intact", "First episode in an older patient without a cause|Suspect it|Unlikely"),
    ], "Maxillary sinus with five arrows: nose, mouth, cheek, orbit and pterygoid region, each labelled with its signs.", [
        "Commonest primary malignant tumor of the paranasal sinuses?|Squamous cell carcinoma [TOM p672]",
        "Its origin?|Metaplastic epithelium of the sinus lining [TOM p672]",
        "Mean age and sex ratio?|60 years, males 2 to 1 [TOM p672]",
        "How can sinusitis lead to carcinoma?|Infection causes squamous metaplasia of respiratory epithelium [TOM p672]",
        "Which workers are at risk?|Boot and shoe workers and nickel workers [TOM p672]",
        "Which tumor is a hazard of furniture work?|Adenocarcinoma of the nasal passage [TOM p672]",
        "Signs of medial wall involvement?|Nasal obstruction, discharge, bleeding and pain [TOM p672]",
        "When does epiphora occur?|When the lacrimal sac or nasolacrimal duct is obstructed [TOM p672]",
        "Dental signs of floor involvement?|Loose or numb teeth, alveolar expansion and ill-fitting denture [TOM p672]",
        "Signs of roof involvement?|Diplopia and proptosis [TOM p672]",
        "Why does trismus occur?|The posterior wall is penetrated and masticatory muscles are invaded [DMR p780]",
        "Why is the ear stuffy?|The Eustachian tube is obstructed [TOM p672]",
        "How often are nodes involved?|Always in TOM, 10 percent in DMR [TOM p672, DMR p779]",
        "After what age must an unexplained sinus opacity be investigated?|40 years [DMR p779]",
        "How many sinus carcinomas start in the maxillary sinus?|74 percent [DMR p779]",
        "What does mandibular nerve paresthesia mean?|The tumor has invaded the cranium [TOM p672]"]),

    _topic("carcinoma_radiology", "Carcinoma of the Maxillary Sinus: Radiology, Management, Local Invasion and Metastasis", _LONG, [
        "Early lesion: nonspecific round soft tissue opacity (TOM p672).",
        "Loss of the fine line of the lateral wall is a sensitive sign of bone destruction (TOM p673).",
        "Irregular widening of the periodontal ligament space round upper teeth is a warning (TOM p673, DMR p780).",
        "CT shows the extent; MRI separates mucus from tumor (DMR p780).",
        "Treatment: radiotherapy is the main mode in TOM; surgery with radiation in DMR (TOM p674, DMR p780)."
    ], "Chronic sinusitis that appears for the first time in an older patient without an obvious cause is a neoplasm until proved otherwise (DMR p780; the wording is extra).", [
        _sec("1. Likely Exam Questions & Definitions", _PRED + """
* **Short Essay (10 Marks):** Describe the radiographic features and management of antral carcinoma.
* **Short Notes (5 Marks each):** (a) CT and MRI in antral carcinoma; (b) Metastatic tumors of the maxillary sinus; (c) Early radiographic signs.
* **Brief Answers (2 Marks each):** (1) Lateral wall line; (2) Commonest primary for sinus metastasis; (3) Intra-arterial infusion."""),
        _sec("2. Early Lesion", """### Small Tumor *(TOM p672-673, DMR p780)*
* Nonspecific, well-defined, **round soft tissue opacity** in the antrum.
* Hard to tell from sinusitis or a polyp.
* Variable destruction of the wall. **Loss of the fine linear outline of the lateral wall** is a particularly sensitive sign."""),
        _sec("3. Large Lesion", """### Established Tumor *(TOM p673-674, DMR p780)*
* Destroys the outline of the sinus; **irregular radiolucency** in the bone around.
* Medial wall eroded; may enter the nasal cavity. Floor, anterior and posterior walls may go.
* **Teeth:** sometimes resorbed or displaced; bone destroyed around them; **irregular widening of the periodontal ligament space**.
* **Zygomatic arch** destroyed in advanced cases.
* Tomography shows destruction of hard and soft tissue."""),
        _sec("4. Which View for Which Wall", """### Additional Imaging *(DMR p780)*

| Study | Use |
| :--- | :--- |
| **Caldwell and Water's** | Medial wall |
| **Panoramic** | Floor, anterior and posterior walls |
| **CT** | Extent beyond the walls: orbit, infratemporal fossa, cranial cavity |
| **MRI** | Soft tissue penetration; separates mucus from tumor mass |"""),
        _sec("5. Diagnosis and Management", """### Diagnosis *(TOM p674, DMR p780)*
* Palatal ulcer with an opaque antrum suggests antral malignancy. **Biopsy** proves it.
* **Differential:** sinusitis, large retention pseudocyst, odontogenic cyst.

### Management *(TOM p674, DMR p780)*
1. **Radiotherapy:** main mode in TOM; high voltage radiotherapy or gamma rays.
2. **Surgery:** excision of the maxilla if radiotherapy cannot control the disease.
3. **Cytotoxic drugs:** local **intra-arterial infusion** may help pain.
4. **Reconstruction:** prosthesis after surgery.
* **DMR:** usually a combination of surgery and radiation."""),
        _sec("6. Local Invasion and Metastasis", """### From the Neighborhood *(TOM p674, DMR p784)*
* Tumors of the upper jaw spread easily into the sinus.
* **Pleomorphic adenoma** of a palatal minor gland may bulge into the floor; **adenoid cystic carcinoma** may invade it.
* DMR also illustrates an **osteosarcoma** of the maxilla that destroyed the antral floor *(figure legend, p784)* and a **nasopharyngeal angiofibroma** that bowed the posterior sinus wall forwards on CT *(figure legend, p782)*.

### From Far Away *(TOM p674, DMR p784)*
* A **rare** site for metastasis.
* Primary: **kidney** first, then **breast** in females and **testicle (seminoma)** in males.

**Must-draw:** Sinus with a lost lateral wall line, ragged floor and widened ligament space. """ + _VIEW),
    ], [
        _cmp("Management in the Two Books", "Point|TOM p674|DMR p780", "Main treatment|Radiotherapy|Surgery with radiation", "Surgery|If radiotherapy fails|Part of the plan", "Drugs|Intra-arterial cytotoxic drugs for pain|Not stated"),
        _cmp("Early versus Large Carcinoma (TOM p672-673)", "Feature|Early|Large", "Opacity|Round, nonspecific|Fills and leaves the sinus", "Lateral wall line|May be lost|Destroyed", "Teeth|Normal (extra)|Displaced, ligament space irregular"),
    ], "Water's view with one normal sinus and one opaque sinus whose lateral wall line is lost, floor ragged and ligament space widened.", [
        "Look of a small early carcinoma?|Nonspecific round soft tissue opacity [TOM p672]",
        "Which sign of bone destruction is very sensitive?|Loss of the fine linear outline of the lateral wall [TOM p673]",
        "Change in the periodontal ligament space?|Irregular widening [TOM p673]",
        "Which arch is destroyed in advanced cases?|The zygomatic arch [TOM p673]",
        "Best films for the medial wall?|Caldwell and Water's projections [DMR p780]",
        "What does the panoramic film show?|Destruction of the floor and the anterior and posterior walls [DMR p780]",
        "Use of CT?|To show extent into orbit, infratemporal fossa or cranial cavity [DMR p780]",
        "Use of MRI?|To separate mucus from the soft tissue mass and show soft tissue spread [DMR p780]",
        "When should a neoplasm be suspected in chronic sinusitis?|When it appears for the first time in an older patient without obvious cause [DMR p780]",
        "Main treatment in TOM?|Radiotherapy [TOM p674]",
        "Treatment in DMR?|Combination of surgery and radiation therapy [DMR p780]",
        "Use of intra-arterial cytotoxic drugs?|Pain control [TOM p674]",
        "Commonest primary for sinus metastasis?|Kidney [TOM p674]",
        "Next primaries in females and males?|Breast in females and testicle in males [TOM p674]",
        "Which palatal gland tumor may invade the sinus?|Adenoid cystic carcinoma [TOM p674]"]),

    _topic("pseudotumor_fibrous", "Fungal Pseudotumor and Craniofacial Fibrous Dysplasia", _SHORT, [
        "Pseudotumor: group of fungal diseases of the sinuses that look like a neoplasm (DMR p780).",
        "Often in diabetes mellitus, immune compromise or myelodysplasia (DMR p780).",
        "Treatment: debridement, amphotericin B and rifampin, Caldwell-Luc approach (DMR p780).",
        "Fibrous dysplasia: ground glass or orange peel opacity; sinus becomes smaller (DMR p785).",
        "It blends with the bone around it and does not resorb roots (DMR p785)."
    ], "A diabetic with sinus pain and bone erosion may have a fungus, not a cancer. Only biopsy tells, and time matters (DMR p780; the advice is extra).", [
        _sec("1. Likely Exam Questions & Definitions", _PRED + """
* **Short Notes (5 Marks each):** (a) Fungal sinusitis or pseudotumor of the sinus; (b) Craniofacial fibrous dysplasia of the sinus; (c) Ground glass opacity of the maxilla.
* **Brief Answers (2 Marks each):** (1) Antifungal for invasive fungal sinusitis; (2) Orange peel appearance; (3) Paget's disease and the sinus.

### Say It Word for Word
* **Pseudotumor:** "This is a descriptive name for a group of apparently related diseases of fungal origin that occur in the paranasal sinuses, as well as other parts of the head and neck." *(DMR p780)*
* **Craniofacial fibrous dysplasia:** "This may arise in the maxillary, sphenoid, frontal, ethmoid and temporal bones, causing displacement of the sinus borders and resulting in a smaller sinus on the affected side." *(DMR p785)*"""),
        _sec("2. Pseudotumor", """### Names *(DMR p780)*
Invasive fungal sinusitis, inflammatory or fibroinflammatory pseudotumor, plasma cell granuloma, sinonasal fungal disease, mucormycosis, aspergillosis, zygomycosis, rhizopus sinusitis.

### Clinical Features *(DMR p780)*
* Follows a series of recurrent infections; vague symptoms.
* Recurring pain with a **mass that simulates a neoplasm**; walls eroded; **proptosis** if the orbit is involved.
* **Altered nerve function** when the mass involves a nerve or blocks vessels.
* Hosts: immunocompromised; diabetes mellitus, von Willebrand disease, myelodysplasia.

### Film, Differential and Management *(DMR p772, p780)*
* Looks like a **malignant neoplasm**: eroded bony walls.
* Fungal masses can collect round a root canal filling in the sinus *(figure legend, p772)*.
* **Differential:** benign and malignant neoplasms.
* **Management:** debridement; **amphotericin B and rifampin**; Caldwell-Luc approach."""),
        _sec("3. Fibrous Dysplasia: Clinical Features", """### Who and What *(DMR p785)*
* Children and young adults; stops when skeletal growth stops; occasionally in adults.
* **Posterior maxilla** is the commonest location.
* Facial asymmetry, nasal obstruction, proptosis, pressure on the pituitary gland or cranial nerves, obliterated sinus.
* Moves and separates teeth but **does not resorb roots**."""),
        _sec("4. Fibrous Dysplasia: Radiographic Features", """### On the Film *(DMR p785)*
* Not well-defined; **blends** with the bone around it. External cortex stays intact but may be displaced.
* The sinus air is partly or totally replaced by opacity. Density depends on stage and amount of bone.
* **Ground glass** on extraoral films, **orange peel** on intraoral films."""),
        _sec("5. Fibrous Dysplasia: Differential Diagnosis", """### Tell Apart *(DMR p785)*

| Lesion | How it differs |
| :--- | :--- |
| **Paget's disease** | Does not obliterate the sinus; older person |
| **Complex odontoma** | Unerupted teeth; radiolucent capsule line, then a radiopaque line |
| **Ossifying fibroma** | Definite border; can be extremely hard to separate |

In fibrous dysplasia the new bone inside the antrum often runs **parallel to the original shape** of the outer walls.

**Must-draw:** Ground glass bone filling the sinus parallel to its wall, beside an eroded fungal sinus. """ + _VIEW),
    ], [
        _cmp("Fungal Pseudotumor versus Carcinoma (DMR p779-780)", "Feature|Pseudotumor|Carcinoma", "Host|Diabetes, immune compromise|About 60 years", "Start|After repeated infections|Often silent", "Film|Eroded walls|Eroded walls", "Proof|Biopsy (extra)|Biopsy", "Treatment|Debridement, antifungal|Surgery, radiation"),
        _cmp("Fibrous Dysplasia versus Paget's Disease in the Sinus (DMR p785)", "Feature|Fibrous dysplasia|Paget's disease", "Age|Children, young adults|Older", "Sinus|Obliterated|Not obliterated"),
    ], "Left: fungal mass with eroded sinus walls and pushed orbit. Right: ground glass bone shrinking the sinus with parallel outline.", [
        "What is a pseudotumor of the sinus?|A group of related fungal diseases of the paranasal sinuses that simulate a neoplasm [DMR p780]",
        "Name two fungal types.|Aspergillosis and mucormycosis [DMR p780]",
        "Which patients are at risk?|Immunocompromised, diabetic, von Willebrand disease or myelodysplasia [DMR p780]",
        "What does the film imitate?|A malignant neoplasm with eroded walls [DMR p780]",
        "Which drugs are given?|Amphotericin B and rifampin [DMR p780]",
        "Which surgery is used?|Debridement with a Caldwell-Luc approach [DMR p780]",
        "Why may nerve function change?|The mass involves the nerve or blocks its vessels [DMR p780]",
        "Commonest location of craniofacial fibrous dysplasia?|Posterior maxilla [DMR p785]",
        "When does it stop growing?|When skeletal growth ceases [DMR p785]",
        "Does fibrous dysplasia resorb roots?|No [DMR p785]",
        "Extraoral look of fibrous dysplasia?|Ground glass [DMR p785]",
        "Intraoral look?|Orange peel [DMR p785]",
        "How does Paget's disease differ?|It does not obliterate the sinus and the person is older [DMR p785]",
        "How does a complex odontoma differ?|Unerupted teeth, with a radiolucent capsule and radiopaque line [DMR p785]",
        "How does ossifying fibroma differ?|It has a definite border [DMR p785]"]),

    _topic("root_foreign_body", "Root in the Antrum and Foreign Bodies", _LONG, [
        "A root tip is forced in during extraction or during attempts to remove it (TOM p675, DMR p785).",
        "Lamina dura intact: root is in the socket. Lamina dura lost: root is in the sinus (TOM p675).",
        "Two views at different angles place the root; tilting the head may move it (DMR p786-787).",
        "Nose-blowing test makes bubbles in fresh blood of the socket (DMR p785).",
        "Removal: through the socket or by Caldwell-Luc approach (TOM p675, DMR p787)."
    ], "Root vanished? Stop, do not dig. Take a film first and look for the lamina dura (TOM p675; the first two sentences are extra).", [
        _sec("1. Likely Exam Questions & Definitions", _PRED + """
* **Short Essay (10 Marks):** Describe the causes, diagnosis and management of a root displaced into the maxillary sinus.
* **Short Notes (5 Marks each):** (a) Root in socket versus root in sinus; (b) Foreign bodies in the antrum; (c) Radiographic localization of a displaced root.
* **Brief Answers (2 Marks each):** (1) Valsalva maneuver; (2) Submucosal root; (3) Overfilled root canal; (4) Caldwell-Luc approach."""),
        _sec("2. Causes and Types", """### How They Get There *(TOM p675, DMR p785)*
1. **Fractured root tip** of an upper posterior tooth, pushed in during extraction, during attempts at retrieval, or by **injudicious use of elevators**.
2. **Whole tooth.**
3. **Excess root canal filling** forced through the apex.
4. **Material pushed through an oroantral communication.**
5. **Metallic objects:** pellets, bullets, fragments of shells or bombs."""),
        _sec("3. Clinical Features", """### Early and Late *(DMR p785-786)*
* Recent displacement: **no visible signs or symptoms**.
* **Test:** the patient holds the nose and tries to breathe out through it, like a Valsalva maneuver. **Bubbles** appear in the blood of the fresh socket.
* After a number of days: **sinusitis**.
* Mostly molars and premolars.
* A root trapped under the mucoperiosteum is **fixed**; it moves when it has perforated the sinus *(TOM p675)*."""),
        _sec("4. Radiographic Features", """### Where Is the Root? *(TOM p675, DMR p786-787)*

| Position | Sign |
| :--- | :--- |
| **In the socket**, only superimposed | Lamina dura and periodontal ligament space present |
| **In the sinus** | Lamina dura absent; usually near the **floor** because of gravity |
| **Subperiosteal** | In the bony cavity but not in the lumen; does not move |
| **Beside the socket** | In the bone, or between bone and oral mucosa |
| **Infratemporal fossa** | Forced behind the maxilla |

* The sinus floor may be broken.
* A root usually shows a **root canal**, but a tip alone may not *(TOM p675)*.
* **Views (DMR):** lateral maxillary occlusal for root tips; with Water's view it gives three dimensional localization."""),
        _sec("5. Differential Diagnosis", """### Not Every White Spot Is a Root *(DMR p786-787)*
* **Exostosis** of the wall or floor, and **septa**, may mimic roots or whole teeth.
* **Antrolith:** no pulp canal and no layer of enamel. A tooth fragment may move when the head is tilted abruptly between views."""),
        _sec("6. Management", """### Removal *(TOM p675, DMR p787)*
Through the **tooth socket**, or through the **canine fossa** by the **Caldwell-Luc** approach.

**Must-draw:** Three molars: root in the socket with lamina dura, root under the lining, root free in the sinus. """ + _VIEW),
    ], [
        _cmp("Root in Socket versus Root in Sinus (TOM p675, DMR p787)", "Feature|In the socket|In the sinus", "Lamina dura|Present|Absent", "Periodontal ligament space|Present|Absent", "Head tilted between views|Stays with the socket (extra)|May move"),
        _cmp("Root versus Antrolith (TOM p678, DMR p786)", "Feature|Root|Antrolith", "Pulp canal|Often seen|Absent", "Structure|Dentin, perhaps enamel|Layers", "Movement on tilting|Yes|Attached to the wall"),
    ], "Three positions of a root tip: in the socket with lamina dura, between lining and bone, and free on the sinus floor.", [
        "How does a root enter the antrum?|It is fractured and pushed in during extraction or retrieval [TOM p675]",
        "Which instrument is often to blame?|The elevator, used injudiciously [TOM p675]",
        "How do you know the root is still in the socket?|Lamina dura and periodontal ligament are present [TOM p675]",
        "Lamina dura when the root is in the sinus?|Lost [TOM p675]",
        "Where does a displaced fragment usually lie?|Near the floor of the sinus because of gravity [DMR p786]",
        "Symptoms just after displacement?|None [DMR p785]",
        "What follows after some days?|Sinusitis [DMR p786]",
        "Which test makes bubbles in the socket?|Breathing out against a held nose, like a Valsalva maneuver [DMR p785]",
        "Which two views together localize the root?|Lateral maxillary occlusal and Water's projection [DMR p786]",
        "What may mimic a root?|Exostosis, bony septa or an antrolith [DMR p786]",
        "How is a tooth fragment told from an antrolith?|By a pulp canal, a layer of enamel and movement on tilting the head [DMR p786-787]",
        "Name two metallic foreign bodies.|Pellets and bullets [TOM p675]",
        "How does root filling enter the sinus?|Excess material is forced through the apex of an upper posterior tooth [TOM p675]",
        "Two routes of removal?|Through the socket or through the canine fossa by Caldwell-Luc approach [TOM p675]"]),

    _topic("contusion_blowout", "Sinus Contusion and Blow-out Fracture", _LONG, [
        "Contusion: the lining is damaged by a blow but the facial bone is not fractured (TOM p675, DMR p787).",
        "Contusion versus sinusitis: bloody discharge, extreme tenderness, rapid resolution (TOM p675).",
        "Blow-out: sudden rise of intraorbital pressure breaks the orbital floor (TOM p675).",
        "Diplopia on looking up from a trapped inferior rectus; enophthalmos later (TOM p675).",
        "Hanging drop appearance in the upper antrum (TOM p675, DMR p787)."
    ], "After a cricket ball to the eye, ask the patient to look up. Double vision means the inferior rectus is caught in the orbital floor (TOM p675; the ball is extra).", [
        _sec("1. Likely Exam Questions & Definitions", _PRED + """
* **Short Essay (10 Marks):** Describe the mechanism, features and radiology of blow-out fracture of the orbit.
* **Short Notes (5 Marks each):** (a) Hanging drop appearance; (b) Sinus contusion; (c) Contusion versus sinusitis.
* **Brief Answers (2 Marks each):** (1) Enophthalmos; (2) Diplopia on upward gaze; (3) Greenstick fracture of the sinus.

### Say It Word for Word
* **Blow-out fracture:** "Blow-out fracture results from sudden increase in intraorbital pressure due to blow to the eye." *(TOM p675)*
* **Sinus contusion:** "This occurs due to a blow to the face that damages the lining of the paranasal sinuses without fracturing the facial bone." *(DMR p787)*"""),
        _sec("2. Sinus Contusion", """### Mechanism and Features *(TOM p675, DMR p787)*
* Force passes through the bony wall and is absorbed by the mucosa, which is damaged.
* It may cause a **greenstick fracture** of the sinus with a tear of the lining.
* **Film:** hazy sinus from edema; soft tissue mass like a retention cyst from an **intramucosal hematoma**; opaque sinus or **fluid level** from bleeding.
* **Clinical:** bloody nasal discharge, extreme tenderness on pressure, **rapid resolution** of the soft tissue changes."""),
        _sec("3. Blow-out Fracture: Mechanism", """### Step by Step *(TOM p675, DMR p787)*
1. A blow to the eye raises the pressure in the orbit.
2. The orbital floor (roof of the antrum) gives way.
3. **Fat and muscle** are pushed down through the fracture.
4. The **inferior rectus** is trapped."""),
        _sec("4. Blow-out Fracture: Clinical Features", """### Eye Signs *(TOM p675, DMR p787)*
* **Diplopia** on looking **upward**.
* **Enophthalmos** after the edema goes and fat atrophies. The books describe it as a backwardly depressed eyelid; the usual meaning is a sunken eyeball (extra).
* Edema below the eye *(TOM p675, figure)*."""),
        _sec("5. Blow-out Fracture: Radiographic Features", """### On the Film *(TOM p675, DMR p787)*
* Opaque sinus with or without a fluid level.
* Soft tissue mass in the **upper** sinus and depressed bone fragments.
* **Tear-drop shaped opacity**, the **hanging drop appearance**, from herniated orbital contents.
* A depression fracture of the orbit may go with a fracture of the antral wall.
* **Mimic:** polyp on the antral roof *(TOM p671)*. **Antroscopy** helps when other tests are inconclusive *(TOM p664)*.

**Must-draw:** Orbit above the sinus with fat and inferior rectus hanging through the broken floor. """ + _VIEW),
    ], [
        _cmp("Sinus Contusion versus Sinusitis (TOM p675)", "Feature|Contusion|Sinusitis", "History|Blow to the face|Cold or tooth infection", "Discharge|Bloody|Watery, then purulent", "Tenderness|Extreme|Present", "Course|Resolves rapidly|Slower (extra)"),
        _cmp("Contusion versus Blow-out Fracture (TOM p675)", "Feature|Contusion|Blow-out fracture", "Bone|Not fractured, or greenstick|Orbital floor broken", "Eye signs|None (extra)|Diplopia, enophthalmos", "Film|Hazy sinus, fluid level|Hanging drop"),
    ], "Orbit and sinus in frontal section: arrow on the eye, broken floor, fat and inferior rectus hanging like a drop into the antrum.", [
        "What is sinus contusion?|Damage to the sinus lining by a blow without fracture of the facial bone [DMR p787]",
        "Which minor fracture may go with it?|Greenstick fracture [TOM p675]",
        "Three signs that separate contusion from sinusitis?|Bloody discharge, extreme tenderness and rapid resolution [TOM p675]",
        "What does an intramucosal hematoma look like on the film?|A retention cyst [TOM p675]",
        "Cause of blow-out fracture?|Sudden rise in intraorbital pressure from a blow to the eye [TOM p675]",
        "What is pushed through the fracture?|Fat and muscle of the lower orbit [TOM p675]",
        "Which muscle is trapped?|Inferior rectus [TOM p675]",
        "When is there double vision?|On looking upward [TOM p675]",
        "When does enophthalmos appear?|After the edema subsides and fat atrophies [TOM p675]",
        "What is the hanging drop appearance?|Tear-drop opacity in the upper antrum from herniated orbital contents [TOM p675]",
        "Which wall of the sinus breaks?|The roof, which is the orbital floor [TOM p675]",
        "Which sinus lesion may mimic it?|A polyp on the antral roof [TOM p671]",
        "Which test helps when films are inconclusive?|Fiberoptic antroscopy [TOM p664]"]),

    _topic("other_fractures", "Isolated, Zygomatic Complex and Tuberosity Fractures of the Sinus", _SHORT, [
        "Isolated fracture: a single wall, seen as a bright line; anterolateral wall is commonest (TOM p675).",
        "Zygomatic complex fracture passes the orbital floor medial to the zygomaticomaxillary suture (TOM p675).",
        "It always involves the sinus: cloudy antrum or fluid level (TOM p675, DMR p788).",
        "Tuberosity fracture: usually when a lone standing upper third molar is extracted (TOM p675).",
        "If the bone moves with the tooth, stop at once (TOM p675-676)."
    ], "When a lone upper third molar and the bone move together under your fingers, stop. Going on opens the sinus (TOM p675-676).", [
        _sec("1. Likely Exam Questions & Definitions", _PRED + """
* **Short Notes (5 Marks each):** (a) Fracture of the maxillary tuberosity; (b) Zygomatic complex fracture and the sinus; (c) Isolated fracture of the antral wall.
* **Brief Answers (2 Marks each):** (1) Bright line sign; (2) Fluid level after trauma; (3) Line of weakness in zygomatic fracture.

### Say It Word for Word
* **Isolated fracture:** "It involves single wall, which is identified on the radiograph by a bright line." *(TOM p675)*
* **Zygomatic complex fracture:** "This fracture occurs at the line of weakness and passes through the orbital floor, usually medial to the zygomaticomaxillary suture." *(DMR p788)*"""),
        _sec("2. Isolated Fracture", """### One Wall *(TOM p675, DMR p787)*
* **Bright line** on the film.
* Commonest: **anterolateral wall**.
* The **floor** may break when upper posterior teeth with roots near the sinus are extracted."""),
        _sec("3. Zygomatic Complex Fracture", """### Always Involves the Sinus *(TOM p675, DMR p788)*
1. Runs along the line of weakness through the orbital floor, **medial to the zygomaticomaxillary suture**.
2. The zygoma is forced into the sinus.
3. The lining tears and bleeds into the antrum.
4. **Film:** cloudy antrum or a **fluid level**.

DMR covers it further in its Chapter 33: see the topic **Zygomaticomaxillary Complex Fracture**."""),
        _sec("4. Fractured Tuberosity", """### During Extraction *(TOM p675-676, DMR p788)*
* Inevitably involves the sinus.
* Most often while extracting a **lone standing upper third molar**.
* **If the bone moves with the tooth, stop immediately.**
* Antibiotics, nasal drops and inhalation help and prevent a chronic oroantral fistula.

**Must-draw:** Three fracture lines on one maxilla. """ + _VIEW),
    ], [
        _cmp("Three Fractures of the Sinus (TOM p675-676)", "Feature|Isolated|Zygomatic complex|Tuberosity", "Cause|Blow or extraction|Blow to the cheek (extra)|Extraction of a lone third molar", "Wall|Anterolateral or floor|Orbital floor and lateral part|Posterior alveolar part (extra)", "Sign|Bright line|Cloudy sinus, fluid level|Bone moves with the tooth"),
    ], "Maxilla from the front and side with an anterolateral crack, a zygomatic complex line through the orbital floor and a tuberosity fracture behind a lone molar.", [
        "What is an isolated fracture of the sinus?|A fracture of a single wall [TOM p675]",
        "How does it look on the film?|As a bright line [TOM p675]",
        "Commonest wall?|Anterolateral [TOM p675]",
        "When does the sinus floor break?|During extraction of upper posterior teeth with roots near the floor [DMR p787]",
        "Where does the zygomatic complex fracture cross the orbital floor?|Medial to the zygomaticomaxillary suture [TOM p675]",
        "Why does the sinus bleed?|The displaced zygoma tears its lining [TOM p675]",
        "Film finding in zygomatic complex fracture?|Cloudy antrum or fluid level [TOM p675]",
        "When does the tuberosity usually break?|When a lone standing upper third molar is extracted [TOM p675]",
        "What do you do if bone moves with the tooth?|Stop immediately [TOM p675-676]",
        "Which drugs follow a tuberosity fracture?|Antibiotics and nasal drops, with inhalation [TOM p676]",
        "What is prevented by them?|A chronic oroantral fistula [TOM p676]",
        "Does a tuberosity fracture always involve the sinus?|Yes [TOM p675]"]),

    _topic("oaf_features", "Oroantral Fistula: Definition, Causes and Clinical Features", _LONG, [
        "Pathological pathway between the oral cavity and the maxillary sinus (TOM p676, DMR p788).",
        "Without a pathological lining it is an oroantral opening (TOM p676).",
        "Commonest cause: extraction of upper posterior teeth, whose apices lie within 3 mm of the floor (TOM p676).",
        "Immediate: fluid through the nose, cannot blow the cheek or smoke, one-sided nosebleed (TOM p676).",
        "Delayed: foul or salty taste, one-sided discharge, postnasal drip, painless lump (TOM p676)."
    ], "Water that comes down the nose while rinsing after an upper molar extraction means an oroantral opening until proved otherwise (TOM p676; the wording is extra).", [
        _sec("1. Likely Exam Questions & Definitions", _BOOK + """
* **Short Essay (10 Marks):** Oroantral fistula. **(TB)**
* **Short Notes (5 Marks each):** (a) Causes of oroantral fistula; (b) Immediate and delayed symptoms; (c) Oroantral opening versus fistula.
* **Brief Answers (2 Marks each):** (1) Painless lump at the socket; (2) Antral polyp in the mouth; (3) Postnasal drip; (4) Gumma of the palate.

### Say It Word for Word
* **Oroantral fistula:** "It is a pathological pathway connecting oral cavity and maxillary sinus." *(TOM p676)*
* **Oroantral opening:** "If there is no pathological lining present, it is called as oroantral opening which is seen after tooth extraction." *(TOM p676)*"""),
        _sec("2. Causes", """### Eleven Causes *(TOM p676, DMR p788)*
1. **Extraction:** periapical infection, wrong use of elevators, apices within **3 mm** of the floor or inside the sinus, a solitary premolar or molar in an edentulous area.
2. **Blind instrumentation** for retained apices.
3. **Surgery** for cysts and benign tumors of the upper posterior region.
4. **Facial trauma:** massive middle third injury, missile or sharp object through the mouth.
5. **Malignant tumor** that erodes the lateral wall or floor.
6. **Osteomyelitis:** rare, unless there is leukemia or diabetes.
7. **Syphilis:** gumma of the palate.
8. **Poor clot** in the socket.
9. **Implant denture** that destroys the antral floor.
10. **Malignant granuloma, Wegener's granulomatosis, lymphosarcoma:** huge perforation.
11. **Periodontal pocket** along an upper molar."""),
        _sec("3. Immediate Features", """### Same Day *(TOM p676, DMR p788)*
* Opening seen just after extraction; a molar root may suddenly disappear.
* **Fluid** passes from mouth to nose; water runs from the nose on rinsing.
* **Cannot blow out the cheek** or smoke.
* **Epistaxis on one side.**
* Air escapes into the nose; vocal resonance changes."""),
        _sec("4. Delayed Features", """### Why Late *(TOM p676, DMR p788-789)*
A blood clot plugs the defect at first. When infection breaks the clot down, the communication is established.
* **Taste:** foul, sweetish, fetid or salty.
* **Pain:** throbbing facial pain or headache, worse on moving the head.
* **Painless lump** at the socket.
* **Unilateral nasal discharge**, obstruction, night cough.
* **Postnasal drip:** hoarseness, earache, catarrhal deafness.
* **Acute exacerbation:** food, chewing gum, fluids, impression material, dressings or packs that enter."""),
        _sec("5. Signs of an Established Fistula", """### On Examination *(TOM p676, DMR p788-789)*
* A simple **dimple** on the ridge may be the only sign.
* **Antral polyp** through the fistula: a sudden exophytic mass on the crest.
* Air is aspirated into the mouth through the socket.
* Tender sinus; **sinusitis** whose intensity depends on the diameter of the fistula; swelling and redness over the sinus, pain beneath the eye.

**Must-draw:** Molar socket open to the sinus with fluid to the nose, and a late fistula with a polyp. """ + _VIEW),
    ], [
        _cmp("Oroantral Opening versus Fistula (TOM p676)", "Feature|Opening|Fistula", "Lining|No pathological lining|Lined pathway (implied)", "Time|Just after extraction|After the clot breaks down", "Signs|Fluid in the nose, nosebleed|Foul taste, discharge, polyp"),
        _cmp("Immediate versus Delayed Symptoms (TOM p676)", "Feature|Immediate|Delayed", "Fluid|Mouth to nose|Discharge to the pharynx", "Nose|Fresh blood|Foul one-sided discharge", "Cheek|Cannot be blown out|Not stressed", "Mouth|Open socket|Dimple, lump or polyp"),
    ], "Section through an extraction socket: fresh opening with fluid passing to the nose, and an established fistula with a polyp on the crest.", [
        "Define oroantral fistula.|A pathological pathway connecting the oral cavity and the maxillary sinus [TOM p676]",
        "How does an oroantral opening differ?|It has no pathological lining [TOM p676]",
        "How close are upper posterior apices to the sinus floor?|Within 3 mm of its cortical floor [TOM p676]",
        "Which lone tooth is risky to extract?|A solitary premolar or molar in an edentulous part of the arch [TOM p676]",
        "Which lesion of syphilis can cause it?|A gumma of the palate [TOM p676]",
        "Which systemic diseases favor osteomyelitis here?|Leukemia and diabetes [TOM p676]",
        "Four immediate symptoms?|Fluid into the nose, inability to blow the cheek, inability to smoke and unilateral epistaxis [TOM p676]",
        "Why are symptoms sometimes delayed?|A blood clot plugs the defect until infection breaks it down [TOM p676]",
        "What taste does the patient notice?|Foul, sweetish, fetid or salty [TOM p676]",
        "What may be the only sign of an old fistula?|A simple dimple on the alveolar ridge [TOM p676]",
        "What is a sudden mass on the crest?|An antral polyp that came through the fistula [TOM p676]",
        "Ear symptoms of postnasal drip?|Earache or catarrhal deafness [TOM p676]",
        "On what does the severity of sinusitis depend?|The diameter of the fistula [TOM p676]",
        "Name three things that may trigger an acute exacerbation.|Food particles, chewing gum and impression material [TOM p676]"]),

    _topic("oaf_management", "Oroantral Fistula: Diagnosis and Management", _LONG, [
        "Air blow test: patient blows into the pinched nose with the mouth open; bubbles in the socket (TOM p677, DMR p789).",
        "Probe gently with a blunt instrument so that an intact lining is not perforated (TOM p677).",
        "Film: break in the sinus floor; a silver probe or gutta-percha point shows the track (TOM p677, DMR p789).",
        "Small opening: protect the clot; no irrigation, rinsing or nose blowing (TOM p677).",
        "Large opening: immediate closure with buccal and palatal flaps without tension (TOM p677)."
    ], "Protect the clot. After a small opening, tell the patient not to rinse hard or blow the nose; most of them heal by themselves (TOM p677).", [
        _sec("1. Likely Exam Questions & Definitions", _BOOK + """
* **Short Essay (10 Marks):** Oroantral fistula. **(TB)**
* **Short Notes (5 Marks each):** (a) Tests for an oroantral opening; (b) Closure of an oroantral opening; (c) Radiographic features of oroantral fistula.
* **Brief Answers (2 Marks each):** (1) Air blow technique; (2) Silver probe examination; (3) Trichloroacetic acid; (4) Instructions after a small opening."""),
        _sec("2. Clinical Tests", """### At the Chair *(TOM p677, DMR p789)*
1. **Look at every extracted upper posterior tooth:** is it intact? Bone or sinus mucosa stuck to the root means that a communication may be present.
2. **Air blow technique:** blow into the **pinched nose with the mouth open**. Air enters the sinus through the ostium and **bubbles** appear in the socket.
3. **Gentle probing** with a **blunt** instrument, such as a ball-ended periodontal probe or small amalgam plugger, confirms the bone defect without piercing an intact lining."""),
        _sec("3. Radiographic Features", """### On the Film *(TOM p677, DMR p788-789)*
* **Break in the continuity** of the sinus floor; a small piece of cortex may be out of line. The break is not always evident *(DMR p788, figure legend)*.
* Features of acute or chronic **sinusitis**.
* Displaced root or tooth: take a **second view with the head in another position**.
* **Silver probe** in the opening, then a film; DMR adds a **gutta-percha point**.
* **CT**, with Denta scan in DMR, confirms the exact location."""),
        _sec("4. Drugs and Drainage", """### First Week *(TOM p677)*
* **Antibiotic for 1 week**, most commonly amoxicillin. **Decongestant for 1 week.**
* **Drainage:** enlarge the fistula by excising a margin of mucosa. Cauterize granulation tissue and polyps with electrocoagulation or, cautiously, **trichloroacetic acid**.
* The patient washes the sinus with **warm salt water three or four times daily**, using a syringe with a blunted wide bore needle or a plastic irrigating tube.
* Antral lavage and antrostomy in some cases."""),
        _sec("5. Small Opening", """### Protect the Clot *(TOM p677)*
Avoid **irrigation, vigorous mouthwashing and frequent hard nose blowing**. In most cases a good clot forms and heals normally."""),
        _sec("6. Large Opening: Immediate Closure", """### Steps *(TOM p677)*
1. **Raise mucoperiosteum** buccally and palatally; reduce the height of the ridge; freshen the edges. Lift the palatal flap with a periosteal elevator so the edges meet.
2. **Relaxing incision** on the palate, **avoiding the palatine artery**.
3. **Suture** without tension.
4. **Nasal drops** to shrink the nasal mucosa and promote drainage.

**DMR p789:** repair and surgical closure under antibiotic therapy.

**Must-draw:** Air blow test with bubbles, and flap closure with the palatal relaxing incision. """ + _VIEW),
    ], [
        _cmp("Small versus Large Oroantral Opening (TOM p677)", "Feature|Small|Large", "Plan|Protect the clot|Immediate closure", "Method|No irrigation, rinsing or nose blowing|Buccal and palatal flaps, relaxing incision", "Outcome|Usually heals|Sutured without tension"),
        _cmp("Three Ways to Prove It (TOM p677, DMR p789)", "Test|Method|Positive sign", "Air blow|Pinched nose, open mouth|Bubbles", "Blunt probe|Ball-ended probe|Bone defect", "Silver probe or gutta-percha|Film with it in place|Track into the sinus"),
    ], "Left: patient blows with pinched nose, bubbles in the socket. Right: buccal and palatal flaps sutured, with a relaxing incision away from the palatine artery.", [
        "How is the air blow test done?|The patient blows into the pinched nose with the mouth open [TOM p677]",
        "Positive air blow test?|Bubbles in the extraction socket [TOM p677]",
        "Which instrument is used to probe the socket?|A blunt one, such as a ball-ended periodontal probe [TOM p677]",
        "Why must it be blunt?|To avoid perforating an intact lining [TOM p677]",
        "Main radiographic sign?|Break in continuity of the sinus floor [TOM p677]",
        "What is placed in the opening before the film?|A silver probe, or a gutta-percha point [DMR p789]",
        "Which scan gives the exact location?|CT with Denta scan imaging [DMR p789]",
        "For how long are antibiotics given?|1 week, most commonly amoxicillin [TOM p677]",
        "Which chemical is used on granulation tissue?|Trichloroacetic acid [TOM p677]",
        "How often is the sinus washed at home?|Three or four times daily with warm salt water [TOM p677]",
        "Advice after a small opening?|No irrigation, vigorous mouthwash or hard nose blowing [TOM p677]",
        "Management of a large opening?|Immediate closure with buccal and palatal mucoperiosteal flaps [TOM p677]",
        "Which vessel is avoided in the relaxing incision?|The palatine artery [TOM p677]",
        "How are the flaps sutured?|Without tension [TOM p677]",
        "Why are nasal drops given after closure?|To shrink nasal mucosa and promote drainage [TOM p677]"]),

    _topic("antrolith", "Antroliths", _SHORT, [
        "Complete or partial calcific encrustation of an antral foreign body (TOM p678).",
        "Endogenous nidus: root tip, bone, blood or mucus. Exogenous: snuff or paper (TOM p678).",
        "Usually asymptomatic at any age in either sex (TOM p678).",
        "Film: round, oval or irregular; layers of radiolucency and radiopacity (TOM p678).",
        "Remove only when it causes symptoms (TOM p678)."
    ], "Tilt the head between two films. A root moves and shows a pulp canal; an antrolith stays on its wall and shows layers (TOM p678).", [
        _sec("1. Likely Exam Questions & Definitions", _BOOK + """
* **Short Essay (10 Marks):** Antroliths (printed "Anthroliths"). **(TB)**
* **Short Notes (5 Marks each):** (a) Etiology of antroliths; (b) Antrolith versus root fragment.
* **Brief Answers (2 Marks each):** (1) Endogenous nidus; (2) Exogenous nidus; (3) Lamination.

### Say It Word for Word
* **Antroliths:** "It is defined as a complete or partial calcific encrustation of an antral foreign body, either endogenous or exogenous which serves as nidus." *(TOM p678)*"""),
        _sec("2. Etiology", """### The Nidus *(TOM p678)*
* Calcified masses of stagnant mucus at a site of old inflammation, root fragments, bone chips or a foreign body.
* **Endogenous:** usually a **root tip**; also soft tissue, bone, blood or mucus.
* **Exogenous:** **snuff** or paper."""),
        _sec("3. Clinical Features", """### Signs *(TOM p678)*
* Any age, either sex; usually asymptomatic.
* If it grows: **bloodstained nasal discharge**, nasal obstruction, facial pain.
* No confirmed clinical diagnosis is possible."""),
        _sec("4. Radiographic Features", """### On the Film *(TOM p678)*

| Feature | Finding |
| :--- | :--- |
| **Density** | Homogeneous or heterogeneous |
| **Inside** | Alternating radiolucent and radiopaque layers: **lamination** |
| **Margin** | Ragged or smooth |
| **Shape** | Round, oval or irregular; attached to the sinus wall |

Tomography is useful for solid masses such as antroliths in the walls or roof *(DMR p770)*. DMR describes antroliths in its Chapter 32 (soft tissue calcifications), which is a later batch."""),
        _sec("5. Differential Diagnosis and Management", """### Tell Apart *(TOM p678, DMR p779, p786)*
* **Root fragment:** pulp canal seen; moves when the head position changes. Enamel may show.
* **Osteoma, mycolith, odontoma, teeth** are in DMR's list for a dense mass.

### Management *(TOM p678)*
Remove when symptomatic.

**Must-draw:** Laminated stone on the sinus wall beside a root tip with a canal. """ + _VIEW),
    ], [
        _cmp("Antrolith versus Root Fragment (TOM p678, DMR p786)", "Feature|Antrolith|Root fragment", "Pulp canal|No|Yes", "Layers|Yes|No", "Head tilted|Attached to the wall|Moves"),
        _cmp("Endogenous versus Exogenous Nidus (TOM p678)", "Feature|Endogenous|Exogenous", "Examples|Root tip, bone, blood, mucus|Snuff, paper"),
    ], "Sinus with a laminated round stone on the wall beside a root tip with a pulp canal on the floor.", [
        "Define antrolith.|Complete or partial calcific encrustation of an antral foreign body that serves as nidus [TOM p678]",
        "Usual endogenous nidus?|Root tip [TOM p678]",
        "Name an exogenous nidus.|Snuff or paper [TOM p678]",
        "Is there an age or sex preference?|No [TOM p678]",
        "Symptoms if it grows?|Bloodstained nasal discharge, nasal obstruction or facial pain [TOM p678]",
        "Internal structure on the film?|Alternating radiolucent and radiopaque layers [TOM p678]",
        "Shape on the film?|Round, oval or irregular [TOM p678]",
        "To what is it attached?|The wall of the sinus [TOM p678]",
        "How is a root fragment told apart?|It has a pulp canal and moves when the head position changes [TOM p678]",
        "Outline of an antrolith?|Ragged or smooth [TOM p678]",
        "Which older technique shows antroliths in the sinus walls well?|Tomography [DMR p770]",
        "When is it removed?|When it is symptomatic [TOM p678]"]),
]
