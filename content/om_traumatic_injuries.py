# -*- coding: utf-8 -*-
"""
TOM Reference Chapter 25 (Traumatic Injuries of Oral Cavity, PDF p681-702) merged with
DMR Reference Chapter 33 (Trauma to Teeth and Facial Structures, PDF p805-841).
Every fact carries its book and PDF page. Where the books differ, both versions are kept.
Sinus contusion, tuberosity fracture and oroantral fistula are also in the maxillary sinus module (TOM Ch 24).

Topics
 1. Traumatic Injuries of the Oral Soft Tissues
 2. Cervicofacial Emphysema and Pneumoparotid
 3. Injuries to Teeth: Causes, Factors and Classification
 4. Radiographic Investigation of Injured Teeth
 5. Concussion
 6. Luxation of Teeth
 7. Avulsion, Replantation and Transplantation
 8. Bruxism
 9. Crown Fracture
10. Root Fracture
11. Crown-Root Fracture and Vertical Root Fracture
12. Root Perforation and Tooth Ankylosis
13. Radiographic Signs of Jaw Fracture and Teeth in the Fracture Line
14. Dentoalveolar Fractures
15. Mandibular Fractures: Classification
16. Mandibular Fractures: Clinical Features
17. Mandibular Fractures: Radiology and Differential Diagnosis
18. Mandibular Fractures: Management
19. Fractures of the Mandibular Condyle
20. Fractures of the Coronoid, Ramus, Angle and Symphysis
21. Middle Third Fractures: Classification
22. Middle Third Fractures: Reading the Radiographs
23. Le Fort I Fracture
24. Le Fort II Fracture
25. Le Fort III Fracture
26. Zygomaticomaxillary Complex Fracture
27. Nasoethmoidal Injuries, Orbital Blow-out and Associated Skull Injuries
28. Healing of Fractures: Monitoring and Complications
29. Dry Socket and Fibrous Healing of an Extraction Wound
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


_CAT = "Oral Medicine: Trauma and Calcifications"
_PRED = "### Likely Questions (Predicted - No Past University Papers in Workspace)"
_BOOK = "### Likely Questions (The Textbook's Own Questions, TOM p702, Marked TB; Others Predicted)"
_VIEW = "View the vector diagram in the **Diagrams & Spotters** tab."
_KIND = {"L": "Long Essay (15 Marks)", "S": "Short Notes (5 Marks each)", "B": "Brief Answers (2 Marks each)"}


def _lq(asked, defs=(), head=_PRED):
    """First section: likely questions, then exact definitions as (name, quote, reference)."""
    s = head + "\n" + "\n".join(f"* **{_KIND[k]}:** {t}" for k, t in asked)
    if defs:
        s += "\n\n### Say It Word for Word\n" + "\n".join(f'* **{n}:** "{q}" *({r})*' for n, q, r in defs)
    return _sec("1. Likely Exam Questions & Definitions", s)


def _topic(tid, title, badge, points, pearl, sections, comparisons, must_draw, viva):
    sections[-1]["content"] += f"\n\n**Must-draw:** {must_draw} " + _VIEW
    words = sum(len(s["content"].split()) for s in sections)
    return {
        "id": "om_m25_" + tid, "title": title, "badge": badge, "category": _CAT,
        "reading_time": f"{max(5, round(words / 90))} min read",
        "key_points": points, "clinical_pearl": pearl, "sections": sections,
        "comparisons": comparisons, "must_draw": must_draw, "viva_questions": _vq(*viva),
    }


_LONG, _SHORT = "15-Mark Essay Model", "Short Essay Model"

CHAPTERS = [
    _topic("soft_tissue", "Traumatic Injuries of the Oral Soft Tissues", _LONG, [
        "Erythematous macule: low grade, chronic insult; it may blanch on pressure (TOM p681).",
        "Purpuric macule: blunt force; it does not blanch, because the red cells are in the tissue (TOM p682).",
        "Macule: remove the irritant. Ecchymosis: no treatment once the diagnosis is confirmed (TOM p681-682).",
        "Factitious injury is produced intentionally to assume the sick role (TOM p683).",
        "Unexplained recurrent subcutaneous emphysema: suspect self-infliction and look for puncture marks (TOM p683)."
    ], "Press the red spot with a finger or glass slide. If it blanches, the blood is still inside vessels. If it stays, the blood has leaked (TOM p681-682; the glass slide is extra).", [
        _lq([("L", "Describe the traumatic lesions of the oral soft tissues, with their diagnosis and management."),
             ("S", "(a) Traumatic erythematous macule; (b) Ecchymosis; (c) Factitious injury; (d) Iatrogenic injury of the head and neck."),
             ("B", "(1) Blanching test; (2) Hematoma of the tongue; (3) Contusion; (4) Laceration; (5) Abrasion.")],
            [("Traumatic macule", "Traumatic macule is induced by low grade, usually chronic, physical insult.", "TOM p681"),
             ("Ecchymosis", "It is produced by blunt traumatic insult of sufficient force, on the mucosa of skin to cause superficial extravasation of blood", "TOM p682"),
             ("Factitious disorders", "Factitious disorders are characterized by physical or psychological symptoms produced intentionally to assume the sick role.", "TOM p683")]),
        _sec("2. What Trauma Does to Soft Tissue", """### Mechanical and Other Lesions *(DMR p805)*
* **Keratotic** lesion, **necrotic white** lesion, reddish **erythematous macule**.
* **Purplish macule**: a subepithelial hematoma within the tissue space.
* **Bleb**: fluid pooled in the tissue.
* **Erosion, ulcer** and **exophytic** lesion (inflammatory hyperplasia).
* **Electric burns**.
* **Cervicofacial emphysema**.

### Injuries to Gingiva and Oral Mucosa *(TOM p684, DMR p806)*

| Injury | What it is | Cause |
| :--- | :--- | :--- |
| **Laceration** | Shallow or deep wound from a tear | Usually a **sharp** object |
| **Contusion** | A bruise; the mucosa is not broken | Impact from a **blunt** object |
| **Abrasion** | Superficial wound with a raw bleeding surface | **Rubbing or scraping** |"""),
        _sec("3. Traumatic Erythematous Macule (Hematoma)", """### Features *(TOM p681)*
* **Cause:** low grade, usually chronic, physical insult. Tongue biting may cause a hematoma of the tongue (figure).
* **Site:** anterior and lateral border of the tongue, floor of the mouth, posterior palate, buccal mucosa, inner surface of the lip.
* **Symptoms:** mild to considerable pain. It regresses after the cause is removed.
* **Sign:** it **may blanch** on digital pressure.
* **Size:** the red zone corresponds closely to the size of the traumatic agent.
* **Margins:** may or may not be sharp.

### Diagnosis and Management *(TOM p681)*
* **Clinical:** red lesion with a history of trauma.
* **Laboratory:** inflamed lamina propria under thin or eroded stratified squamous epithelium that is **completely non-keratinized**.
* **Management:** find the mechanical irritant and remove it."""),
        _sec("4. Ecchymosis and Purpuric Macule (Early Stage)", """### Features *(TOM p682)*
* **Cause:** blunt trauma with enough force to leak blood superficially.
* **Site:** palate, buccal mucosa, upper lip and floor of the mouth.
* **Size:** depends on the size and force of the object.
* **Margins:** poorly demarcated; they blend imperceptibly with normal tissue.
* **Sign:** it **does not blanch**, as the RBCs are within the tissue and not in the vessel.

### Diagnosis and Management *(TOM p682)*
* Macular lesion with a history of blunt trauma.
* **No treatment** is required if the diagnosis is confirmed."""),
        _sec("5. Factitious Injury", """### Who and Why *(TOM p683)*
* A symptom counts as intentional if there is **direct evidence**, or if other causes have been excluded.
* The patient typically has a **personality disorder with prominent borderline traits**.
* When confronted, the patient denies it and becomes angry.
* The patient rarely seeks psychiatric treatment.

### Signs *(TOM p683)*
* Self-inflicted injury is the most common in **subcutaneous emphysema**. In unexplained recurrent emphysema, look for **puncture marks**.
* There may be **circular purpura around the mouth**.
* Some patients injure an area to get relief from pain. This is more common in the rural population.

### Management *(TOM p683)*
Treatment is difficult. Perhaps the best treatment is to **recognize that it exists**, so that unnecessary procedures are avoided."""),
        _sec("6. Iatrogenic Injury in the Head and Neck", """### Injuries Caused by Dental Procedures *(TOM p700-701)*
* Accidental insertion (breakage) of a **needle**, seen as a radiopaque needle on occlusal and OPG films.
* **Grooving of teeth**.
* Others in this chapter: air emphysema *(TOM p682)*, root perforation *(TOM p690)*, vertical root fracture after pins or screws *(TOM p690)* and jaw fracture during extraction *(DMR p830, figure)*."""),
    ], [
        _cmp("Erythematous Macule versus Purpuric Macule (TOM p681-682)", "Feature|Erythematous macule|Purpuric macule (ecchymosis)", "Insult|Low grade, usually chronic|Blunt, of sufficient force", "Blood|In vessels (extra)|In the tissue", "Blanching|May blanch|Does not blanch", "Margins|May or may not be sharp|Poorly demarcated", "Treatment|Remove the irritant|None"),
        _cmp("Laceration, Contusion and Abrasion (TOM p684)", "Feature|Laceration|Contusion|Abrasion", "Object|Sharp|Blunt|Rubbing or scraping", "Surface|Torn|Not broken|Raw and bleeding"),
    ], "Two mucosal sections side by side: dilated vessels that empty on pressure, and red cells lying free in the tissue that stay on pressure.", [
        "What induces a traumatic erythematous macule?|Low grade, usually chronic, physical insult [TOM p681]",
        "Common tongue site of a traumatic macule?|Anterior and lateral border [TOM p681]",
        "Does a traumatic erythematous macule blanch?|It may blanch on digital pressure [TOM p681]",
        "What decides the size of the red zone?|The size of the traumatic agent [TOM p681]",
        "Histology of the macule?|Inflamed lamina propria under thin or eroded, completely non-keratinized epithelium [TOM p681]",
        "Why does an ecchymosis not blanch?|The RBCs are within the tissue rather than in the vessel [TOM p682]",
        "Common sites of ecchymosis?|Palate, buccal mucosa, upper lip and floor of the mouth [TOM p682]",
        "Treatment of ecchymosis?|None if the diagnosis is confirmed [TOM p682]",
        "What is a contusion of the mucosa?|A bruise from a blunt object without a break of the mucosa [TOM p684, DMR p806]",
        "What produces a laceration?|Usually a sharp object [TOM p684]",
        "What produces an abrasion?|Rubbing or scraping that leaves a raw bleeding surface [TOM p684]",
        "Why does a factitious patient injure himself or herself?|To assume the sick role [TOM p683]",
        "Personality of the factitious patient?|Personality disorder with prominent borderline traits [TOM p683]",
        "Clue to self-inflicted emphysema?|Puncture marks in unexplained recurrent subcutaneous emphysema [TOM p683]",
        "Two iatrogenic injuries in the head and neck?|Accidental insertion of a needle and grooving of teeth [TOM p700]"]),

    _topic("emphysema", "Cervicofacial Emphysema and Pneumoparotid", _SHORT, [
        "Swelling from gas or air in the interstices of the connective tissue (TOM p682).",
        "Causes: extraction, compressed air in a root canal or pocket, air rotor, mid-facial fracture, surgery (TOM p682).",
        "Rapid unilateral swelling with crepitus; history and crepitus make the diagnosis (TOM p682).",
        "Hamman's crunch: crepitus synchronous with the heartbeat in mediastinal involvement (TOM p682).",
        "Broad-spectrum antibiotics; it usually resolves in 2 to 5 days (TOM p682)."
    ], "Never blow compressed air into an open root canal or a periodontal pocket. A face that swells within moments and crackles under the finger is air, not pus (TOM p682; the advice is extra).", [
        _lq([("S", "(a) Cervicofacial emphysema (TB); (b) Pneumoparotid; (c) Air emphysema after dental procedures."),
             ("B", "(1) Hamman's crunch; (2) Crepitus; (3) Causes of emphysema in dental practice; (4) Signs of mediastinal spread.")],
            [("Cervicofacial emphysema", "It is a swelling that occurs due to introduction of gas or air in the interstices of the connective tissue.", "TOM p682")], _BOOK),
        _sec("2. Etiology", """### How the Air Gets In *(TOM p682)*
1. **Dental procedures:** tooth extraction; compressed air blown into a root canal during endodontics or into a periodontal pocket; air from a high speed air rotor.
2. **Fracture:** mid-facial fractures.
3. **Surgery:** air may enter through the break in tissue by the patient's own breathing. Compressed air may also be forced into a small intraoral laceration.

Forced air from the orofacial region may spread to the **mediastinal and retropharyngeal** area."""),
        _sec("3. Clinical Features", """### Local *(TOM p682)*
* **Pain** and a **bubbling** sensation on palpation; often difficulty in breathing.
* **Unilateral swelling** of the face, neck or both that appears **very rapidly**.
* **Crepitus**. The book says it is felt while auscultating the swelling.

### Mediastinal Spread *(TOM p682)*
* **Dysphonia, dysphagia or dyspnea**.
* **Hamman's crunch:** cardiac auscultation reveals crepitus synchronous with the heartbeat.

### Pneumoparotid *(TOM p682)*
* Air enters the **parotid duct**.
* **Unilateral** enlargement of the parotid.
* Milking the duct gives **frothy, air-filled saliva**."""),
        _sec("4. Diagnosis and Management", """### Diagnosis *(TOM p682)*
**History** and **crepitus on palpation** are the two important indicators.

### Management *(TOM p682)*
* **Emphysema:** broad-spectrum antibiotics are usually prescribed for the dental type. It usually resolves in **2 to 5 days**.
* **Pneumoparotid:** antibiotics, massage, hydration, sialogogues and warm compress."""),
    ], [
        _cmp("Emphysema versus Cellulitis (TOM p682; second column extra)", "Feature|Emphysema|Cellulitis", "Onset|Very rapid|Hours to days", "Feel|Crepitus|Firm, warm", "Fever|Not stated|Common", "Course|2 to 5 days|Needs drainage or antibiotics"),
        _cmp("Emphysema versus Pneumoparotid (TOM p682)", "Feature|Cervicofacial emphysema|Pneumoparotid", "Air lies in|Connective tissue|Parotid duct", "Sign|Crepitus|Frothy saliva on milking", "Treatment|Antibiotics|Antibiotics, massage, hydration, sialogogues, warm compress"),
    ], "Face and neck with air entering from an extraction socket and an air rotor, tracking to the neck and mediastinum.", [
        "Define cervicofacial emphysema.|Swelling due to gas or air in the interstices of the connective tissue [TOM p682]",
        "Name three dental causes.|Extraction, compressed air into a root canal or pocket, and the air rotor [TOM p682]",
        "Which fractures can cause it?|Mid-facial fractures [TOM p682]",
        "To which deep spaces may the air spread?|Mediastinal and retropharyngeal areas [TOM p682]",
        "How fast does the swelling appear?|Very rapidly [TOM p682]",
        "Which sensation does the patient report on palpation?|Bubbling [TOM p682]",
        "Two important diagnostic indicators?|History and crepitus on palpation [TOM p682]",
        "What is Hamman's crunch?|Crepitus synchronous with the heartbeat on cardiac auscultation when the mediastinum is involved [TOM p682]",
        "Three symptoms of mediastinal spread?|Dysphonia, dysphagia and dyspnea [TOM p682]",
        "What is pneumoparotid?|Air in the parotid duct with unilateral parotid enlargement [TOM p682]",
        "What comes out when the duct is milked in pneumoparotid?|Frothy air-filled saliva [TOM p682]",
        "How long does dental emphysema last?|Usually 2 to 5 days [TOM p682]",
        "Drug treatment of dental emphysema?|Broad-spectrum antibiotics [TOM p682]",
        "Treatment of pneumoparotid?|Antibiotics, massage, hydration, sialogogues and warm compress [TOM p682]"]),

    _topic("tooth_classification", "Injuries to Teeth: Causes, Factors and Classification", _LONG, [
        "Four factors: energy, resiliency and shape of the object, and direction of the force (TOM p683).",
        "Ellis and Davey: nine classes. III is pulp exposure, V tooth lost, VI root fracture, IX deciduous teeth (TOM p683).",
        "Andreasen (WHO based): hard tissue and pulp, periodontal, supporting bone, gingiva and mucosa (TOM p683-684).",
        "Garcia Godoy: 0 to 12, from enamel crack to avulsion (TOM p684).",
        "Low velocity blows damage the support; sharp impact breaks the crown cleanly (TOM p683)."
    ], "Soft lip, hard luck for the root: when the lip cushions the blow the crown survives, but the tooth is more likely to be luxated (TOM p683).", [
        _lq([("L", "Classify traumatic injuries to the teeth. Add the factors that decide the type of injury."),
             ("S", "(a) Ellis and Davey's classification; (b) Andreasen's classification; (c) Garcia Godoy's classification; (d) Factors affecting trauma to teeth."),
             ("B", "(1) Ellis class III; (2) Ellis class IX; (3) Crown infraction; (4) Subluxation; (5) Comminution of the alveolar socket.")],
            [("Crown infraction", "An incomplete fracture of the enamel without loss of the tooth substance", "TOM p683"),
             ("Complicated crown fracture", "A fracture involving enamel and dentin and exposing the pulp", "TOM p683"),
             ("Comminution of alveolar socket", "Crushing and compression of the alveolar socket.", "TOM p684")]),
        _sec("2. Causes and Factors", """### Causes *(TOM p683)*
Falls, collisions, sports, domestic violence, automobile accidents and assault.

### Factors That Decide the Injury *(TOM p683)*

| Factor | What happens |
| :--- | :--- |
| **Energy of impact** (mass and velocity) | **Low velocity** blows do the greatest damage to the supporting structures; high velocity blows usually do not |
| **Resiliency of the object** | A cushioned object, or a lip that absorbs the blow, means **less crown fracture** but **more luxation and alveolar fracture** |
| **Shape of the object** | **Sharp**: clean crown fracture with little displacement. **Blunt**: force goes to the apex and causes luxation or root fracture |
| **Direction of the force** | Most often facial, perpendicular to the long axis of the root |

**Weak planes:** enamel is weakest **parallel to the enamel rods**. Dentin breaks easily when the force is **perpendicular to the dentinal tubules**. (The sentence before this on TOM p683 is printed with words missing.)"""),
        _sec("3. Ellis and Davey's Classification", """### Nine Classes *(TOM p683)*

| Class | Injury |
| :---: | :--- |
| **I** | Simple fracture of the crown involving enamel |
| **II** | Extensive fracture of the crown, considerable dentin involved, **no pulp exposure** |
| **III** | Extensive fracture of the crown, considerable dentin involved, **with pulp exposure** |
| **IV** | Traumatized tooth becomes **nonvital**, with or without loss of crown structure |
| **V** | Tooth **lost** due to trauma |
| **VI** | Fracture of the **root**, with or without loss of crown structure |
| **VII** | **Displacement** without crown or root fracture |
| **VIII** | Printed as "Fracture of crown and mass"; the usual wording is fracture of the crown *en masse* (extra) |
| **IX** | Fracture of **deciduous** teeth |"""),
        _sec("4. Andreasen's Classification: Teeth and Periodontium", """The system is based on one adopted by the WHO *(TOM p683)*. DMR Table 33.1 gives the same four groups *(DMR p806)*.

### A. Hard Dental Tissues and Pulp *(TOM p683, DMR p806)*
* **Crown infraction:** incomplete enamel fracture, no loss of substance. DMR adds that the pulp may be devitalized, and internal or external resorption may develop.
* **Uncomplicated crown fracture:** enamel, or enamel and dentin; pulp not exposed.
* **Complicated crown fracture:** enamel and dentin with pulp exposed.
* **Complicated crown-root fracture:** enamel, dentin and cementum with pulp exposed; DMR adds a coronal fracture extending subgingivally.
* **Root fracture:** dentin, cementum and pulp. DMR divides it into **horizontal** and **vertical (chisel)**.

### B. Periodontal Tissue *(TOM p683-684)*
* **Concussion:** no abnormal loosening or displacement; marked reaction to percussion.
* **Subluxation:** abnormal loosening without displacement.
* **Intrusive luxation (central dislocation):** driven into the alveolar bone, with comminution or fracture of the socket.
* **Extrusive luxation (peripheral dislocation):** partial displacement out of the socket.
* **Lateral luxation:** displacement other than axially, with comminution or fracture of the crest.
* **Extra-articulation (complete avulsion):** complete displacement out of the socket."""),
        _sec("5. Andreasen's Classification: Bone and Mucosa", """### C. Supporting Bone *(TOM p684, DMR p806)*
* **Comminution of the alveolar socket:** crushing and compression, seen with intrusive and lateral luxation.
* **Fracture of the socket wall:** limited to the facial or lingual wall.
* **Fracture of the alveolar process:** may or may not involve the socket.
* **Fracture of the mandible and maxilla:** involves the base of the jaw, often the alveolar process, with or without the socket.

### D. Gingiva and Oral Mucosa *(TOM p684, DMR p806)*
Laceration, contusion and abrasion (see the soft tissue topic)."""),
        _sec("6. Garcia Godoy's Classification", """### Thirteen Numbers *(TOM p684)*

| No. | Injury | No. | Injury |
| :---: | :--- | :---: | :--- |
| **0** | Enamel crack | **7** | Concussion |
| **1** | Enamel fracture | **8** | Luxation |
| **2** | Enamel-dentin fracture, no pulp exposure | **9** | Lateral displacement |
| **3** | Enamel-dentin fracture, pulp exposed | **10** | Intrusion |
| **4** | Enamel-dentin-cementum fracture, no pulp exposure | **11** | Extrusion |
| **5** | Enamel-dentin-cementum fracture, pulp exposed | **12** | Avulsion |
| **6** | Root fracture | | |"""),
    ], [
        _cmp("Same Injury in Three Systems (TOM p683-684)", "Injury|Ellis and Davey|Andreasen|Garcia Godoy", "Enamel fracture|Class I|Uncomplicated crown fracture|1", "Dentin, no pulp|Class II|Uncomplicated crown fracture|2", "Pulp exposed|Class III|Complicated crown fracture|3", "Root fracture|Class VI|Root fracture|6", "Tooth lost|Class V|Complete avulsion|12"),
        _cmp("Sharp versus Blunt Impact (TOM p683)", "Feature|Sharp object|Blunt object", "Energy|Spread over a limited area|Large area of resistance", "Result|Clean crown fracture|Luxation or root fracture", "Displacement|Minimum|Force sent to the apex"),
    ], "Row of upper incisors showing Ellis classes I, II, III, V, VI and VII with the class number under each.", [
        "Name the four factors that affect trauma to teeth.|Energy of impact, resiliency and shape of the object, and direction of the force [TOM p683]",
        "Which blows damage the supporting structures most?|Low velocity blows [TOM p683]",
        "Effect of a cushioned blow?|Less crown fracture but more luxation and alveolar fracture [TOM p683]",
        "Effect of a sharp impact?|Clean crown fracture with minimum displacement [TOM p683]",
        "Where is enamel weakest?|Parallel to the enamel rods [TOM p683]",
        "Ellis class II?|Crown fracture with considerable dentin but no pulp exposure [TOM p683]",
        "Ellis class III?|Crown fracture with considerable dentin and pulp exposure [TOM p683]",
        "Ellis class IV?|Traumatized tooth that becomes nonvital [TOM p683]",
        "Ellis class V?|Tooth lost due to trauma [TOM p683]",
        "Ellis class VI?|Root fracture with or without loss of crown structure [TOM p683]",
        "Ellis class VII?|Displacement without crown or root fracture [TOM p683]",
        "Ellis class IX?|Fracture of deciduous teeth [TOM p683]",
        "On whose system is Andreasen's classification based?|The WHO system [TOM p683]",
        "Another name for intrusive luxation?|Central dislocation [TOM p684]",
        "Another name for extrusive luxation?|Peripheral dislocation [TOM p684]",
        "With which luxations is the socket comminuted?|Intrusive and lateral [TOM p684]",
        "Garcia Godoy number for avulsion?|12 [TOM p684]",
        "Garcia Godoy number for an enamel crack?|0 [TOM p684]",
        "Another name for vertical root fracture in DMR?|Chisel fracture [DMR p806]"]),

    _topic("tooth_radiography", "Radiographic Investigation of Injured Teeth", _SHORT, [
        "Take two views from different angles: a paralleling periapical and an upper standard occlusal (DMR p807).",
        "Views must be reproducible so that follow-up can be compared (DMR p807).",
        "If a tooth may be inhaled or swallowed, take chest and abdomen views (DMR p807).",
        "A fracture shows only when the beam and the fracture plane are in the same direction (DMR p805-806).",
        "Three signs in a tooth: radiolucent line, altered root outline, broken ligament shadow (DMR p807)."
    ], "One film is never enough. An oblique root fracture can vanish on a horizontal beam and appear on a 65 degree beam (DMR p808).", [
        _lq([("L", "Discuss the role and the limits of radiography in injuries of the teeth and jaws."),
             ("S", "(a) Ideal radiographs for an injured tooth; (b) Limitations of radiographs in fracture; (c) What a trauma film should tell you."),
             ("B", "(1) Two-view rule; (2) Views for an inhaled tooth; (3) Signs of root fracture on film.")]),
        _sec("2. Why Radiographs, and Their Limits", """### Role *(DMR p805)*
* Radiography is essential at the first assessment and at follow-up.
* It must be tailored to the patient. **Intracranial damage and cervical spine injury** matter far more than the teeth.
* There may be clear clinical signs with a **normal film**, or a **hair-line fracture** on film with no signs. So examination needs both.

### The Image Depends On *(DMR p806)*
1. Position and severity of the fracture.
2. Degree of displacement or separation.
3. Position of the film and tube head in relation to the fracture line.

A minimum of **two views from two different angles** is therefore essential."""),
        _sec("3. The Ideal Set of Films", """### Requirements *(DMR p807)*
* **Two views** of the injured tooth, ideally at right angles. In practice the tube head is moved in the vertical plane. For front teeth: a **periapical (paralleling)** and an **upper standard occlusal** (beam at **65 degrees**, *DMR p808, figure*).
* **Reproducible** views for a base line and follow-up.
* **Chest and/or abdomen** views if a tooth or foreign body may be inhaled or swallowed, including soft tissue lateral and AP of the larynx and pharynx."""),
        _sec("4. What to Look For", """### Information on the Film *(DMR p807)*
* Type of injury and site of fracture.
* Displacement of fragments.
* Stage of root development.
* Apical tissues, and adjacent or underlying teeth.
* Alveolar bone fracture: presence, site, displacement.
* Evidence of healing.
* **Later complications:** resorption, infection, cessation of tooth development.
* Location of a swallowed or inhaled tooth.

### Signs of a Fractured Root *(DMR p807, figure)*
Radiolucent line between the fragments, change in the outline of the root, and discontinuity of the periodontal ligament shadow."""),
        _sec("5. How the Beam Changes the Picture", """### Same Fracture, Different Beam *(DMR p808, figure)*

| Fracture | Horizontal beam | 65 degree beam | 75 degree beam |
| :--- | :--- | :--- | :--- |
| **Tangential (oblique) root fracture** | Line not seen | **Line seen** | Line not seen |
| **Horizontal root fracture** | **Line seen** | Line not seen | Not shown |"""),
    ], [
        _cmp("Two Standard Views (DMR p807-808)", "Feature|Paralleling periapical|Upper standard occlusal", "Beam|At right angles to tooth and film|65 degrees to the occlusal plane", "Shows best|Horizontal root fracture|Oblique root fracture"),
        _cmp("Clinical and Film Findings Can Disagree (DMR p805)", "Situation|Clinical signs|Film", "Missed on film|Present|Normal", "Found on film|Absent|Hair-line fracture, undisplaced"),
    ], "Upper incisor with an oblique fracture: a horizontal beam misses it, a 65 degree beam passes through it.", [
        "Minimum number of views for a suspected fracture?|Two, from two different angles [DMR p806]",
        "Which two views suit an injured upper incisor?|Paralleling periapical and upper standard occlusal [DMR p807]",
        "Beam angle of the upper standard occlusal?|65 degrees [DMR p808]",
        "Why must views be reproducible?|To give a base line and allow follow-up [DMR p807]",
        "Which films if a tooth may have been inhaled?|Chest, with soft tissue lateral and AP of the larynx and pharynx [DMR p807]",
        "Three things that influence the appearance of a fracture?|Position and severity, displacement, and the relation of film and tube to the line [DMR p806]",
        "Can a fracture exist with a normal radiograph?|Yes [DMR p805]",
        "Which injuries outweigh tooth damage?|Intracranial damage and cervical spine injury [DMR p805]",
        "Three film signs of root fracture?|Radiolucent line, altered root outline and broken ligament shadow [DMR p807]",
        "Three late complications to look for?|Resorption, infection and cessation of tooth development [DMR p807]",
        "Which beam shows a horizontal root fracture?|A horizontal beam [DMR p808]",
        "Which beam shows an oblique root fracture?|An angled 65 degree beam [DMR p808]"]),

    _topic("concussion", "Concussion of a Tooth", _SHORT, [
        "Crushing injury of the apical vessels and periodontal ligament with inflammatory edema (TOM p684, DMR p807).",
        "No abnormal loosening (TOM p684); only minimal loosening or displacement (DMR p807).",
        "Sore tooth, sensitive to horizontal and vertical percussion and to biting (TOM p684).",
        "Film: widened ligament space, mostly at the apex (TOM p684, DMR p807).",
        "Relieve the opposing teeth and repeat vitality tests and films (DMR p807)."
    ], "A concussed tooth hurts but does not move. The film looks nearly normal today; the pulp may die or shrink over months, so recall the patient (DMR p807; the recall advice is extra).", [
        _lq([("S", "(a) Concussion of a tooth; (b) Pulp changes after concussion."),
             ("B", "(1) Percussion in concussion; (2) First film sign; (3) Treatment of concussion.")],
            [("Concussion", "This indicates a crushing injury to the vascular structures at the tooth apex and to the periodontal ligament, resulting in inflammatory edema.", "DMR p807"),
             ("Concussion (WHO system)", "An injury to the tooth supporting structures without abnormal loosening or displacement of the tooth, but with marked reaction to percussion", "TOM p683")]),
        _sec("2. Pathogenesis", """### What Happens *(TOM p684, DMR p807)*
1. The blow crushes the vessels at the apex and the periodontal ligament.
2. Inflammatory **edema** follows.
3. The tooth may be **lifted** in the socket, so its occlusal surface touches early on closing *(DMR p807)*."""),
        _sec("3. Clinical Features", """### Symptoms and Signs *(TOM p684, DMR p807)*
* Tooth is **sore**, painful and tender.
* Sensitive to **horizontal and vertical percussion** and to biting force.
* The patient cannot bite and may change the occlusion to spare the tooth *(DMR p807)*."""),
        _sec("4. Radiographic Features", """### On the Film *(TOM p684, DMR p807)*
* **Widening of the periodontal ligament space**, more at the apex, because the tooth is lifted.
* **Pulp chamber and canal become smaller** later: after a year *(TOM p684)*; in months and years *(DMR p807)*.
* If the pulp dies slowly, the canal looks **comparatively wide**, because dead odontoblasts lay down no secondary dentin.
* Pulp necrosis may cause a **periapical lesion**.
* **Internal resorption** in rare cases."""),
        _sec("5. Management", """### Conservative *(TOM p684, DMR p807)*
* Adjust the **opposing teeth** to avoid pain.
* Repeat **vitality tests** and **radiographs** during and after the period of injury."""),
    ], [
        _cmp("Concussion versus Subluxation (TOM p683-684)", "Feature|Concussion|Subluxation", "Loosening|None abnormal|Abnormal", "Displacement|None|None", "Percussion|Marked reaction|Extremely sensitive"),
        _cmp("Two Pulp Outcomes on Film (DMR p807)", "Feature|Pulp survives|Pulp dies", "Canal|Becomes smaller|Looks comparatively wide", "Reason|More hard tissue is laid down|Odontoblasts are dead", "Apex|Normal (extra)|May show a periapical lesion"),
    ], "Tooth in its socket with crushed apical vessels, edema at the apex and a slightly wide apical ligament space.", [
        "What is injured in concussion?|Vascular structures at the apex and the periodontal ligament [DMR p807]",
        "Is a concussed tooth loose?|No abnormal loosening [TOM p684]; minimal loosening at most [DMR p807]",
        "To which percussion is it sensitive?|Horizontal and vertical [TOM p684]",
        "Early radiographic sign?|Widening of the ligament space at the apex [TOM p684]",
        "Why is the apical space wide?|The tooth is elevated from its socket [DMR p807]",
        "Late change in a vital pulp?|Reduction in size of the canal [TOM p684]",
        "When does TOM say the canal reduces?|After a year [TOM p684]",
        "Why does the canal look wide when the pulp dies?|Dead odontoblasts do not lay down secondary dentin [DMR p807]",
        "Rare resorption after concussion?|Internal resorption [DMR p807]",
        "Treatment of concussion?|Adjust the opposing teeth [TOM p684]",
        "What follow-up is needed?|Repeated vitality tests and radiographs [DMR p807]",
        "Why does the tooth touch early on closing?|It may be elevated out of the socket [DMR p807]"]),

    _topic("luxation", "Luxation of Teeth", _LONG, [
        "Types: subluxation, intrusive, extrusive and lateral luxation (TOM p684, DMR p809).",
        "Maxillary incisors in both dentitions; usually two or more teeth (TOM p684, DMR p810).",
        "Bleeding from the gingival crevice means the ligament is damaged (TOM p684).",
        "Splint: subluxation 7 to 10 days, extrusive 2 to 3 weeks, lateral at least 14 days (TOM p684-685).",
        "Intrusion: wait for re-eruption; root canal therapy is needed in almost all (TOM p685)."
    ], "Seven to ten days, fourteen days, two to three weeks: subluxation, lateral, extrusive. An intruded tooth is watched, not pulled (TOM p684-685).", [
        _lq([("L", "Define and classify luxation of teeth. Give the clinical features, radiographic features and management."),
             ("S", "(a) Luxation of teeth (TB); (b) Intrusive luxation; (c) Splinting times; (d) Sequelae of luxation."),
             ("B", "(1) Subluxation; (2) Extrusive luxation; (3) Sign of ligament damage; (4) Pulp obliteration.")],
            [("Luxation", "It is the dislocation or disarticulation of teeth which are abnormally mobile and are displaced.", "TOM p684"),
             ("Luxation (DMR)", "This is dislocation of the articulation (periodontal ligament attachment) of the tooth.", "DMR p809"),
             ("Subluxation", "It denotes abnormal loosening of teeth without frank dislocation", "TOM p684"),
             ("Intrusive luxation", "Displacement of teeth into the alveolar bone", "TOM p684"),
             ("Extrusive luxation", "Partial displacement of teeth out of the socket", "TOM p684")], _BOOK),
        _sec("2. Types and Pathogenesis", """### Four Types *(TOM p684, DMR p809)*

| Type | Movement | Bone |
| :--- | :--- | :--- |
| **Subluxation** | Loose, not displaced | Intact (extra) |
| **Intrusive** | Into the alveolar bone | Comminuted or fractured |
| **Extrusive** | Partly out of the socket | Not stated |
| **Lateral** | Any direction other than axial | Comminuted or fractured |

### The Pulp *(DMR p809)*
* The apex moves and the circulation is cut. The pulp may die completely or partly.
* If it survives, hard tissue forms **faster** until it **obliterates** the chamber and canal. This happens in deciduous and permanent teeth."""),
        _sec("3. Clinical Features", """### General *(TOM p684, DMR p810)*
* **Site:** maxillary incisors, mostly the central incisors, in both dentitions. Mandibular teeth are seldom involved.
* Usually **two or more** teeth; seldom one *(DMR p810)*.
* Intrusion and extrusion are more frequent in **deciduous** teeth. Intrusion is less frequent in permanent teeth *(DMR p810)*.
* Pain and abnormal mobility.
* **Bleeding from the gingival crevice** shows ligament damage.
* Extremely sensitive to percussion and chewing force.
* Vitality may be lost for a time and return after several weeks or months *(DMR p810)*.

### Intruded Tooth *(TOM p684, DMR p810)*
* Clinical crown looks **short**.
* An incisor may go so deep that it **appears avulsed**.
* It may damage adjacent and developing teeth.
* The root may be pushed through the **buccal**, less often the lingual, plate.

### Sequelae *(TOM p684)*
External root resorption, ankylosis, obliteration of root canals, pulp necrosis and marginal bone loss."""),
        _sec("4. Radiographic Features", """### By Type *(TOM p684, DMR p810)*

| Type | Film |
| :--- | :--- |
| **Any, early** | Apical ligament space wide because the tooth is slightly raised; may be the **only** finding |
| **Intrusive** | Crown lies deep; ligament space partly or completely **obliterated** *(DMR p810)*. TOM writes obliteration of the **pulp chamber** *(TOM p684)* |
| **Extrusive** | Ligament space wide, mostly at the apex; wide all round if severe |
| **Lateral** | Wide space, more **on the side of impact**; tooth often a little extruded |

* The first film is the reference for all later films.
* **Occlusal and other views** show the direction of displacement and the relation to the cortex and developing teeth *(DMR p810)*."""),
        _sec("5. Management", """### Step by Step *(TOM p684-685)*

| Type | Reposition | Splint | Follow-up |
| :--- | :--- | :--- | :--- |
| **Subluxation** | Digital pressure *(DMR p810)* | If several teeth are involved; remove within **7 to 10 days** | Mandatory; pulp necrosis is likely |
| **Extrusive** | Push back into the socket; an apical clot makes it harder | **2 to 3 weeks** | Examine and film **monthly**; endodontics if a periapical lesion or fistula appears |
| **Lateral** | Thumb and index finger; first free the **locked apex** from the labial bone, then press apically | Routine, at least **14 days**; remove when not mobile | As above (extra) |
| **Intrusive** | **Wait and watch** for re-eruption; surgical and orthodontic extrusion | Not stated | **Root canal therapy** in almost all |"""),
    ], [
        _cmp("Four Luxations at a Glance (TOM p684-685, DMR p809-810)", "Feature|Subluxation|Extrusive|Lateral|Intrusive", "Position|Normal|Out|Sideways|In", "Crown|Normal|Long (extra)|Tilted (extra)|Short", "Ligament space|Wide at apex|Wide|Wide on side of impact|Obliterated", "Splint|7 to 10 days|2 to 3 weeks|14 days or more|Not stated"),
        _cmp("Intruded versus Avulsed Tooth (DMR p810-811)", "Feature|Intruded|Avulsed", "In the mouth|Short or no crown seen|Tooth missing", "Film|Tooth deep in bone|Empty socket", "Extra film|Occlusal view|Film of the lacerated lip or tongue; chest film if not found"),
    ], "Four incisors in bone: loose, pushed in, pulled out and tilted, each with its ligament space and splinting time.", [
        "Define luxation.|Dislocation of teeth that are abnormally mobile and displaced [TOM p684]",
        "Name the types.|Subluxation, intrusive, extrusive and lateral [TOM p684]",
        "Which teeth are most often luxated?|Maxillary central incisors [DMR p810]",
        "How many teeth are usually involved?|Two or more [DMR p810]",
        "What does bleeding from the gingival crevice show?|Periodontal damage [TOM p684]",
        "Which luxations are common in deciduous teeth?|Intrusion and extrusion [DMR p810]",
        "How does the crown look in intrusion?|Shortened [TOM p684]",
        "Through which plate is an intruded root usually pushed?|The buccal plate [DMR p810]",
        "Ligament space in intrusion?|Partly or completely obliterated [DMR p810]",
        "Ligament space in lateral luxation?|Wider on the side of impact [DMR p810]",
        "Splinting time in subluxation?|7 to 10 days [TOM p684]",
        "Splinting time in extrusive luxation?|2 to 3 weeks [TOM p684]",
        "Splinting time in lateral luxation?|Minimum 14 days [TOM p685]",
        "First step in repositioning a laterally luxated tooth?|Free the displaced apex from the labial bone [TOM p684]",
        "Best policy in intrusion?|Wait and watch for re-eruption [TOM p685]",
        "Which intrusions need root canal therapy?|Almost all [TOM p685]",
        "How often is an extruded tooth reviewed?|Monthly, clinically and radiographically [TOM p684]",
        "Five sequelae of luxation?|External resorption, ankylosis, canal obliteration, pulp necrosis and marginal bone loss [TOM p684]",
        "What happens to a pulp that survives?|It lays down hard tissue faster until the canal is obliterated [DMR p809]"]),

    _topic("avulsion", "Avulsion, Replantation and Transplantation of Teeth", _LONG, [
        "Complete displacement of the tooth from its alveolus (TOM p685).",
        "Maxillary central incisors, usually a single tooth in a young patient (TOM p685, DMR p811).",
        "Transport: milk, saline, saliva; water if none is present (TOM p685).",
        "Dry time under 2 hours: replant at once. Over 2 hours: topical fluoride for 5 to 20 minutes, rinse, replant (TOM p685).",
        "Tooth not found: take a chest radiograph (DMR p811)."
    ], "Hold the crown, never the root. Best storage is the socket itself; next is milk (TOM p685; holding by the crown is extra).", [
        _lq([("L", "Define avulsion. Describe its clinical and radiographic features and the management of an avulsed permanent incisor."),
             ("S", "(a) Replantation; (b) Transport media; (c) Transplantation of teeth; (d) Socket changes after avulsion."),
             ("B", "(1) Extraoral dry time; (2) Fluoride soak; (3) Care of the root surface; (4) Chest film in avulsion.")],
            [("Avulsion", "It is complete displacement of tooth from its alveolus.", "TOM p685"),
             ("Avulsion (DMR)", "Exarticulation or Avulsion is the term used to describe the complete displacement of the tooth from the alveolar process.", "DMR p810"),
             ("Replantation", "It refers to the insertion of a vital or non-vital tooth into the same alveolar socket from which it was removed or otherwise lost.", "TOM p685"),
             ("Transplantation", "It is the replacement of teeth which is damaged beyond repair by caries or by means of other teeth.", "TOM p685")]),
        _sec("2. Causes and Clinical Features", """### Causes *(DMR p810)*
Direct or indirect trauma. **Fights** cause most avulsions of permanent teeth; **falls** cause most losses of deciduous teeth.

### Features *(TOM p685, DMR p810-811)*
* Relatively young age. DMR: young adults, when the permanent incisors are erupting and the ligament is **immature**.
* **Maxillary central incisors** in both dentitions; usually a **single** tooth.
* **Alveolar wall fracture** and **lip injuries** are frequent."""),
        _sec("3. Radiographic Features", """### The Empty Socket *(TOM p685, DMR p811)*
1. **Recent:** socket without a tooth; **lamina dura** clear, and it persists for several months.
2. **Healing:** new bone narrows the socket.
3. **Late:** only a thin vertical radiolucent shadow, which looks like a **pulp canal**.
4. **Dense new bone** (socket sclerosis) may look like a **retained root**.

### The Missing Tooth *(DMR p811)*
* It may lie in soft tissue, yet its image may project over the bone. Take a film of the **lacerated lip or tongue** to tell it from an intruded tooth.
* If it is not found, consider a **chest radiograph** to rule out aspiration."""),
        _sec("4. Management: At the Site and the Root", """### At the Site of Injury *(TOM p685)*
1. **Replant immediately** if possible.
2. If contaminated, rinse with **water** first.
3. If not possible, carry it in **milk, saline or saliva**; if none is present, use **water**.

### Root Surface *(TOM p685)*
* Keep the tooth **moist** at all times. **Do not handle the root**.
* Contaminated: rinse with saline.
* Debris that stays: remove with a cotton pellet or brush gently with a wet sponge.

### Socket *(TOM p685)*
* Aspirate gently **without entering** the socket.
* Clot present: light irrigation with saline.
* No surgical flap, unless a bony fragment prevents replantation."""),
        _sec("5. Management: Replantation", """### By Extraoral Time *(TOM p685)*

| Situation | What to do |
| :--- | :--- |
| Dry time **less than 2 hours** | Replant immediately |
| Dry time **more than 2 hours** | Soak in topical **fluoride for 5 to 20 minutes**, rinse with saline, replant |
| Kept in **physiological storage** | Replant immediately |

### Root Canal and Splint *(TOM p685)*
* A **mature** tooth needs its canals filled **before** implantation, or pulp necrosis results. If not filled, the chamber and canals are gradually obliterated by calcification.
* **Splints:** stainless steel wires, acrylic splints, orthodontic bands and arch wires with ligatures, even surgical cement with gauze.
* **Root resorption** may begin within a week, a few months, or as long as 10 years.

DMR: replantation often restores function; endodontic treatment may be necessary *(DMR p811)*."""),
        _sec("6. Transplantation", """### Replacing One Tooth With Another *(TOM p685)*
* Usually a **mandibular first molar** is replaced by a **developing third molar**.
* **Needs:** acceptable esthetics, no periapical or lateral lesions, and a share in normal jaw and muscle relations.
* **Homologous transplants** of preserved frozen teeth have been proposed."""),
    ], [
        _cmp("Replantation versus Transplantation (TOM p685)", "Feature|Replantation|Transplantation", "Tooth|The same tooth|Another tooth", "Socket|Its own|A different one", "Common example|Upper central incisor|Third molar for first molar"),
        _cmp("Healed Socket Mimics (DMR p811)", "Appearance|What it really is|Mistaken for", "Thin vertical radiolucent shadow|Last part of the socket|Pulp canal", "Dense area|New bone in the socket|Retained root"),
    ], "Flowchart: avulsed tooth, dry time under or over 2 hours, fluoride soak, replant, splint.", [
        "Define avulsion.|Complete displacement of the tooth from its alveolus [TOM p685]",
        "Commonest avulsed tooth?|Maxillary central incisor [TOM p685]",
        "Commonest cause in permanent teeth?|Fights [DMR p810]",
        "Commonest cause in deciduous teeth?|Accidental falls [DMR p810]",
        "Which transport media are used?|Milk, saline or saliva; water if none is present [TOM p685]",
        "Critical extraoral dry time?|2 hours [TOM p685]",
        "What is done if dry time exceeds 2 hours?|Soak in topical fluoride for 5 to 20 minutes, rinse with saline and replant [TOM p685]",
        "How is debris removed from the root?|Saline rinse, then cotton pellet or a wet sponge [TOM p685]",
        "When is a flap raised at replantation?|Only when a bony fragment prevents it [TOM p685]",
        "When are canals filled in a mature tooth?|Before implantation [TOM p685]",
        "When may root resorption begin?|Within a week, a few months or as long as 10 years [TOM p685]",
        "How long does the lamina dura persist?|Several months [DMR p811]",
        "What does the late socket resemble?|A pulp canal [DMR p811]",
        "Which film if the tooth is not found?|Chest radiograph [DMR p811]",
        "Which tooth usually replaces a first molar?|A developing third molar [TOM p685]"]),

    _topic("bruxism", "Bruxism", _LONG, [
        "Involuntary, unconscious and excessive grinding, tapping or clenching of teeth (TOM p685).",
        "Types: sleep (nocturnal) and wakeful (diurnal) bruxism (TOM p685).",
        "Causes: local, systemic, psychological and occupational (TOM p686).",
        "Signs: flat worn teeth, masseter hypertrophy, square jaw, TMJ clicking (TOM p686).",
        "Commonest treatment: splints such as a nightguard (TOM p687)."
    ], "Grinding wakes the housemates; clenching is silent. Ask the family about the first and feel the masseter for the second (TOM p686; the advice is extra).", [
        _lq([("L", "Define bruxism. Discuss its etiology, clinical features and management."),
             ("S", "(a) Bruxism (TB); (b) Splints in bruxism; (c) EMG feedback; (d) Effects of bruxism on teeth and muscles."),
             ("B", "(1) Meaning of brychein; (2) Bruxomania; (3) Square-jaw appearance; (4) Diurnal bruxism.")],
            [("Bruxism", "the involuntary, unconscious and excessive grinding, tapping, or clenching of teeth.", "TOM p685")], _BOOK),
        _sec("2. Terms and Types", """### Names *(TOM p685)*
* From the Greek **brychein**, gnashing of teeth.
* Also called **night grinding** or **bruxomania**.
* **Sleep (nocturnal)** bruxism: during sleep. **Wakeful (diurnal)** bruxism: while awake.
* All forms have forceful contact between the biting surfaces. The term covers clenching, grinding and repeated tapping."""),
        _sec("3. Etiology", """### Four Groups *(TOM p686)*

| Group | Examples |
| :--- | :--- |
| **Local** | Mild occlusal disturbance; unconscious attempt to bring more teeth into contact or to counter a local irritation |
| **Systemic** | Gastrointestinal disturbance, subclinical nutritional deficiency, allergy, endocrine disturbance |
| **Psychological** | Emotional tension from fear, rage or rejection that is hidden in the subconscious and expressed by grinding |
| **Occupational** | Watchmakers; those who chew gum, tobacco, toothpicks or pencils |"""),
        _sec("4. Clinical Features: Teeth and Occlusion", """### Symptoms *(TOM p686)*
* **Grinding and tapping:** jaw moves, with unpleasant sounds that can awaken housemates.
* **Clenching:** inaudible, sustained, forceful contact with **no** jaw movement.
* Long-term: jaw tenderness and pain, fatigue of facial muscles, headache, neckache, earache and hearing loss.

### Teeth *(TOM p686)*
* Sensitive, worn, decayed, fractured, loose or missing teeth; crowns may be reduced to **stumps**.
* Yellowish dentin shows in place of enamel. Posterior teeth lose their cusps and look **flat**, as if filed.
* **Caries** enters more easily. By 40 or 50 years, most patients need extensive restorations.
* **Malocclusion** is more common; overclosure may develop.
* **Periodontium:** loosening, drifting and gingival recession."""),
        _sec("5. Clinical Features: Face, Muscles, Glands and TMJ", """### Beyond the Teeth *(TOM p686)*
* **Face:** short teeth bring nose and chin nearer. Skin bags below the eyes, lips seem to disappear, chin recedes, and the person looks old.
* **Muscles:** masseter **hypertrophy**, giving a **square-jaw** appearance. Some patients have part of the masseter removed or injected with toxic materials to reduce its size.
* **Salivary glands:** the large masseter blocks the opening of the **parotid**; saliva collects, with periodic swelling, pain, inflammation and dry mouth.
* **TMJ:** discomfort, soreness, clicking or popping, and difficulty in opening fully."""),
        _sec("6. Management", """### Options *(TOM p686-687)*
1. **Psychotherapy:** relaxation or autosuggestion tapes just before sleep.
2. **Wakeful EMG feedback:** surface electrodes over the masseter send muscle activity to a screen. The patient learns to keep it **below a threshold line**.
3. **Exercise:** isokinetic and stretching exercises (Quinn). Only to complement other methods.
4. **Drugs:** anti-anxiety agents and muscle relaxants. Of limited value, with side effects.
5. **Equilibration:** orthodontic adjustment, for those who blame malocclusion.
6. **Splints:** by far the **most common** treatment. Nightguards, biteguards, occlusal splints, biteplates. Removable splints are worn at night to guide movement so that periodontal damage is minimal.

The book says evidence that exercise and drugs work is non-existent *(TOM p687)*."""),
    ], [
        _cmp("Grinding versus Clenching (TOM p686)", "Feature|Grinding and tapping|Clenching", "Jaw movement|Present|Absent", "Sound|Unpleasant, wakes housemates|Inaudible", "Contact|Moving|Sustained and forceful"),
        _cmp("Sleep versus Wakeful Bruxism (TOM p685)", "Feature|Sleep|Wakeful", "Other name|Nocturnal|Diurnal", "Awareness|Unconscious|Unconscious habit"),
    ], "Face with a square jaw and thick masseter beside flat worn teeth and a nightguard.", [
        "Define bruxism.|Involuntary, unconscious and excessive grinding, tapping or clenching of teeth [TOM p685]",
        "From which Greek word does it come?|Brychein, gnashing of teeth [TOM p685]",
        "Two other names for bruxism?|Night grinding and bruxomania [TOM p685]",
        "Four groups of causes?|Local, systemic, psychological and occupational [TOM p686]",
        "Which occupation is quoted?|Watchmaker [TOM p686]",
        "Which form is silent?|Clenching [TOM p686]",
        "Which muscle hypertrophies?|Masseter [TOM p686]",
        "Facial shape in a long-term bruxer?|Square jaw [TOM p686]",
        "How does bruxism swell the parotid?|The large masseter blocks its opening and saliva accumulates [TOM p686]",
        "What do the posterior teeth look like?|Flat, without cusps, as if filed [TOM p686]",
        "First signs of joint damage?|Discomfort, clicking and difficulty in opening fully [TOM p686]",
        "What does EMG feedback teach?|To keep muscle activity below a threshold line [TOM p687]",
        "Who suggested isokinetic exercises?|Quinn [TOM p687]",
        "Value of drugs in chronic bruxism?|Limited [TOM p687]",
        "Commonest treatment?|Splints such as nightguards [TOM p687]"]),

    _topic("crown_fracture", "Dental Crown Fracture", _LONG, [
        "Types: infraction, uncomplicated and complicated (TOM p687, DMR p811).",
        "Cracks show in indirect light directed along the long axis (TOM p687).",
        "Uncomplicated: mesial or distal corner of the maxillary central incisor (TOM p687).",
        "Oblique fractures have a worse prognosis than horizontal ones (TOM p688, DMR p812).",
        "Complicated: pulp capping, pulpotomy or pulpectomy by the stage of root formation (DMR p812)."
    ], "Count the tissues: enamel only, dentin too, or pulp too. The answer gives the name, the pain and the treatment (TOM p687-688).", [
        _lq([("L", "Classify crown fractures. Describe their features and management in mature and immature teeth."),
             ("S", "(a) Crown infraction; (b) Uncomplicated crown fracture; (c) Complicated crown fracture."),
             ("B", "(1) Test for enamel cracks; (2) Prognosis of oblique fracture; (3) Pulp shine through dentin; (4) Coronal fracture of a deciduous tooth with pulp exposure.")],
            [("Enamel infraction or crack", "Fracture that involves only enamel without loss of enamel substance.", "TOM p687"),
             ("Uncomplicated fracture", "Fracture involving enamel or enamel and dentin with loss of tooth substance without pulpal involvement.", "TOM p687"),
             ("Complicated fracture", "Fracture that extends through enamel, dentin and pulp with loss of tooth substance.", "TOM p687")]),
        _sec("2. Causes and Incidence", """### Who and How Often *(TOM p687, DMR p811)*
* **Anterior teeth** of both dentitions. Falls, automobile accidents, and blows from foreign objects.
* **Permanent teeth:** uncomplicated fractures of enamel and dentin are more common than complicated ones.
* **Deciduous teeth:** the two are about equal."""),
        _sec("3. Clinical Features", """### By Type *(TOM p687, DMR p811-812)*

| Type | Features |
| :--- | :--- |
| **Infraction (crack)** | Not readily detected. Seen in **indirect light** along the long axis of the tooth |
| **Uncomplicated** | Mesial or distal corner of the maxillary central incisor; loss of the middle of the incisal edge is also common. Dentin is known by its **color contrast** with enamel. Exposed dentin is sensitive to chemical, thermal and mechanical stimuli. In deep fractures the **pink pulp** may shine through |
| **Complicated** | **Bleeding** from the exposed pulp, or at least a drop of blood from a pinpoint exposure. Sensitive to most stimuli. In an old fracture the pulp may **extrude** from the chamber |"""),
        _sec("4. Radiographic Features", """### What the Film Tells *(TOM p687, DMR p812)*
* Size and position of the **pulp chamber**; location and extent of the fracture and exposure.
* **Stage of root development**.
* Base line for later comparison."""),
        _sec("5. Management", """### By Type *(TOM p688, DMR p812)*
1. **Infraction:** no treatment, except rounding off sharp edges *(DMR p812)*.
2. **Uncomplicated:**
   * Small defect: **grinding**.
   * Temporary **glass-ionomer** bandage, or permanent restoration with **bonding agent and composite resin**.
   * Very close to the pulp: consider a **Ca(OH)2 base**.
   * Intact fragment available: **bond** it back.
3. **Complicated:**
   * **Immature tooth:** pulp capping or partial pulpotomy with calcium hydroxide, and a bacteria-tight coronal seal.
   * **Mature tooth:** the same, or pulpectomy.
   * **Deciduous tooth** with pulp exposed: extraction is best *(DMR p812)*.

**Prognosis:** oblique fracture is worse than horizontal, with more pulp necrosis *(DMR p812)*."""),
    ], [
        _cmp("Three Crown Fractures (TOM p687-688)", "Feature|Infraction|Uncomplicated|Complicated", "Tissue lost|None|Enamel, or enamel and dentin|Enamel, dentin and pulp open", "Bleeding|No|No|Yes", "Treatment|None|Restore or bond|Pulp therapy"),
        _cmp("Immature versus Mature Tooth with Exposed Pulp (TOM p688)", "Feature|Immature|Mature", "Choice|Pulp capping or partial pulpotomy|Same, or pulpectomy", "Aim (extra)|Let the root finish forming|Remove infection"),
    ], "Three incisors: enamel crack, enamel-dentin corner loss, and loss with an open pulp.", [
        "Name the three types of crown fracture.|Infraction, uncomplicated and complicated [TOM p687]",
        "How are enamel cracks shown?|By indirect light along the long axis of the tooth [TOM p687]",
        "Usual site of uncomplicated fracture?|Mesial or distal corner of the maxillary central incisor [TOM p687]",
        "How is exposed dentin recognized?|By color contrast with the enamel layer [TOM p687]",
        "What shines through in a deep fracture?|The pink pulp [DMR p811]",
        "Sign of a complicated fracture?|Bleeding from the exposed pulp [TOM p687]",
        "What may happen to the pulp in an old fracture?|It may extrude from the open chamber [DMR p811]",
        "Which is commoner in permanent teeth?|Uncomplicated fracture [DMR p811]",
        "Treatment of infraction?|None, except rounding off sharp edges [DMR p812]",
        "Which has the worse prognosis, oblique or horizontal?|Oblique [TOM p688]",
        "Base used when dentin is very thin?|Calcium hydroxide [TOM p688]",
        "Treatment of an exposed pulp in an immature tooth?|Pulp capping or partial pulpotomy with calcium hydroxide [TOM p688]",
        "Best treatment of a deciduous tooth with crown fracture and exposed pulp?|Extraction [DMR p812]",
        "Three things the film shows?|Pulp chamber, extent of fracture and stage of root development [TOM p687]"]),

    _topic("root_fracture", "Dental Root Fracture", _LONG, [
        "Maxillary central incisors; most lie in the middle third of the root (TOM p688, DMR p812).",
        "Coronal fragment moves lingually and is slightly extruded (TOM p688).",
        "The nearer the fracture is to the apex, the more stable the tooth (TOM p688, DMR p813).",
        "Sharp line if the beam is in the plane; gray shadow if it is not (TOM p688, DMR p813).",
        "Middle or apical third: reduce and immobilize. Coronal third: extract (TOM p688, DMR p814)."
    ], "Put a finger on the alveolar bone and rock the crown. If only the crown moves, suspect a root fracture (DMR p813).", [
        _lq([("L", "Describe the clinical features, radiographic features and management of root fracture."),
             ("S", "(a) Root fracture; (b) Differential diagnosis of a root fracture line; (c) Prognosis by level of fracture."),
             ("B", "(1) Commonest level; (2) Finger test for mobility; (3) Time for return of sensitivity; (4) Lip line.")]),
        _sec("2. Incidence and Site", """### Where *(TOM p688, DMR p812-813)*
* Very uncommon in both dentitions, and rarer in **deciduous** teeth, perhaps because they are less firmly anchored.
* Mostly **maxillary central incisors**.
* Any level; most lie in the **middle third**. One or all roots of a multirooted tooth.
* May go with a fracture of the alveolar bone, more often in the **anterior mandible**.
* Longitudinal fractures are uncommon; more likely in teeth with **posts**."""),
        _sec("3. Clinical Features", """### Signs *(TOM p688, DMR p812-813)*
* Coronal fragment is displaced **lingually** and slightly **extruded**.
* **Mobility depends on the level:** closer to the apex means more stable.
* **Finger test:** one finger on the alveolar bone, gently move the crown. If only the crown moves, root fracture is likely.
* Temporary loss of sensitivity; returns within about **6 months**."""),
        _sec("4. Radiographic Features", """### On the Film *(TOM p688, DMR p813)*
* **Beam in the plane of fracture:** sharp radiolucent line, limited to the root.
* **Beam not in the plane:** poorly defined **gray shadow**.
* Line may be transverse or oblique. An oblique line can appear on both the buccal and lingual surfaces and suggest **more than one** (comminuted) fracture.
* Undisplaced fractures are hard to show; take **several angles**.
* The only sign may be a **local widening of the ligament space** beside the fracture.
* With time the gap **widens** (resorption of the ends), then the pulp chamber and canal **calcify and close**."""),
        _sec("5. Differential Diagnosis", """### Lines That Are Not Root Fractures *(TOM p688, DMR p813)*
* **Lip, ala of the nose, nasolabial fold:** the soft tissue image extends **beyond the tooth margins**.
* **Alveolar process fracture** lying over the root."""),
        _sec("6. Management", """### By Level *(TOM p688, DMR p814)*
* **Middle or apical third:** reposition and immobilize securely. Endodontics if the pulp dies.
* **Coronal (cervical) third:** poor prognosis; extraction is usually needed."""),
    ], [
        _cmp("Root Fracture by Level (TOM p688, DMR p813-814)", "Feature|Apical or middle third|Coronal third", "Stability|More stable near the apex|Less stable", "Treatment|Reduce and immobilize|Extraction", "Prognosis|Better|Poor"),
        _cmp("Root Fracture versus Lip Line (DMR p813)", "Feature|Root fracture|Lip line", "Extent|Confined to the root|Goes beyond the tooth", "Ligament shadow|Broken|Unbroken (extra)"),
    ], "Three incisors with apical, middle and coronal third fractures, marked stable, splint and extract, with a lip line crossing beyond the tooth.", [
        "Commonest tooth with root fracture?|Maxillary central incisor [TOM p688]",
        "Commonest level?|Middle third [DMR p812]",
        "Where does the coronal fragment move?|Lingually and slightly outward [TOM p688]",
        "Which level is most stable?|Close to the apex [TOM p688]",
        "What suggests root fracture on testing mobility?|Only the crown moves [DMR p813]",
        "When does sensitivity return?|Within about 6 months [TOM p688]",
        "Appearance when the beam is in the plane of the fracture?|Sharp radiolucent line [TOM p688]",
        "Appearance when it is not?|Poorly defined gray shadow [TOM p688]",
        "Only sign in some undisplaced fractures?|Local widening of the ligament space [DMR p813]",
        "Why does the fracture gap widen later?|The fractured surfaces are resorbed [DMR p813]",
        "What happens to the pulp space in time?|It calcifies and is obliterated [TOM p688]",
        "How is a lip line told apart?|It extends beyond the tooth margin [TOM p688]",
        "Treatment of a middle third fracture?|Reduction and immobilization [DMR p814]",
        "Treatment of a coronal third fracture?|Extraction [TOM p688]",
        "Which teeth are prone to longitudinal fracture?|Teeth with posts [DMR p813]"]),

    _topic("crown_root_vertical", "Crown-Root Fracture and Vertical Root Fracture", _LONG, [
        "Crown-root: labial margin in the gingival third, exits below the gingival attachment lingually (TOM p689).",
        "It usually involves the pulp; twice as common in permanent as in deciduous teeth (DMR p814).",
        "Vertical root fracture runs lengthwise from the crown toward the apex; cracked tooth syndrome (TOM p690).",
        "Usually iatrogenic: pins, screws, and endodontically treated teeth; mandibular molars (TOM p690).",
        "Single root: extract. Multirooted: hemisection with endodontics and a crown (TOM p690, DMR p814)."
    ], "A root-filled lower molar with dull pain on biting and a narrow deep pocket is a vertical fracture until proved otherwise (TOM p690, DMR p814; the narrow pocket is extra).", [
        _lq([("L", "Describe vertical root fracture: causes, features, radiology and management."),
             ("S", "(a) Crown-root fracture; (b) Vertical root fracture; (c) Cracked tooth syndrome; (d) Hemisection."),
             ("B", "(1) Commonest tooth; (2) Plane of the crack; (3) Best imaging; (4) Root length that decides extraction.")],
            [("Vertical root fractures", "These run lengthwise from the crown toward the apex of the tooth.", "DMR p814")]),
        _sec("2. Crown-Root Fracture: Causes and Features", """### Causes *(TOM p689, DMR p814)*
* **Anterior teeth:** direct trauma.
* **Posterior teeth:** extensive caries or large restorations *(DMR p814)*.

### Clinical Features *(TOM p689, DMR p814-815)*
* Intra- and extra-alveolar. **Labial margin in the gingival third**; runs obliquely to exit **below the gingival attachment** on the lingual side.
* Frequently involves the pulp, which may bleed.
* Fragments are little displaced.
* **Pain on chewing**; sensitive to occlusal force, which may separate the fragments."""),
        _sec("3. Crown-Root Fracture: Film and Management", """### Film
* Most run **perpendicular to the beam** *(TOM p689)*, so they are usually **not visible** *(DMR p815)*.
* The very rare ones tangential to the beam are readily seen *(DMR p815)*.

### Management *(TOM p689, DMR p815)*
* Remove the **coronal fragment**, then a **dowel crown**. DMR adds conservative restoration, endodontics and crown lengthening.
* If only **3 to 4 mm of root** remains: extraction *(TOM p689)*.
* Uncomplicated fracture: restore.
* **Vertical** crown-root fracture: poor prognosis *(DMR p815)*."""),
        _sec("4. Vertical Root Fracture: Causes", """### Why It Happens *(TOM p690, DMR p814)*
* **Iatrogenic:** pins or retention screws in vital and non-vital teeth.
* **Endodontically treated** teeth are weak; uncrowned posterior ones are most at risk from large occlusal forces.
* **Traumatic occlusion**.

The crack usually lies in the **facial-lingual plane** in front and back teeth *(DMR p814)*."""),
        _sec("5. Vertical Root Fracture: Features and Film", """### Clinical *(TOM p690, DMR p814)*
* Adults; posterior teeth, mostly **mandibular molars**.
* **Persistent dull pain** of long duration, brought on by pressure; may be mild or absent.
* Periodontal lesion like a chronic abscess.
* History of **repeated failed endodontics**.
* Diagnosis is often certain only on **inspection after surgical exposure**.

### Radiographic *(TOM p690, DMR p814)*
* Radiolucent line only if the beam lies in the plane of fracture. Early fractures are usually missed.
* After bacterial invasion: thick ligament space or a diffuse radiolucency.
* The bone loss is often **not at the apex** but toward the **alveolar crest**, and may look like a periodontal lesion.
* **Denta scan** shows it best *(DMR p814)*."""),
        _sec("6. Vertical Root Fracture: Management", """### Choice *(TOM p690, DMR p814)*
* **Single rooted:** extraction.
* **Multirooted:** hemisection, extract the involved half, restore the other half with endodontics and a crown."""),
    ], [
        _cmp("Crown-Root versus Vertical Root Fracture (TOM p689-690)", "Feature|Crown-root|Vertical root", "Direction|Oblique, labial to lingual|Lengthwise toward the apex", "Cause|Direct trauma|Pins, screws, root-filled tooth", "Pain|On chewing|Dull, long lasting", "Tooth|Upper incisor|Mandibular molar"),
        _cmp("Vertical Fracture versus Periodontal Lesion (DMR p814; third column extra)", "Feature|Vertical root fracture|Periodontal lesion", "History|Failed endodontics, post|Generalized disease", "Bone loss|One tooth, crest toward the apex|Many teeth", "Pulp|Usually treated|Usually vital"),
    ], "Side view of an incisor with an oblique crown-root fracture beside a molar split lengthwise with lateral bone loss.", [
        "Where is the labial margin of a crown-root fracture?|Gingival third of the crown [TOM p689]",
        "Where does it exit?|Below the gingival attachment on the lingual surface [TOM p689]",
        "Cause in posterior teeth?|Extensive caries or large restorations [DMR p814]",
        "Why is it usually not seen on film?|The beam is rarely aligned with the plane of fracture [DMR p815]",
        "When is a crown-root fractured tooth extracted?|When 3 to 4 mm of root remains [TOM p689]",
        "Another name for vertical root fracture?|Cracked tooth syndrome [TOM p690]",
        "Usual cause of vertical root fracture?|Iatrogenic, after pins or retention screws [TOM p690]",
        "Commonest tooth?|Mandibular molar [TOM p690]",
        "Plane of the crack?|Facial-lingual [DMR p814]",
        "Typical pain?|Persistent dull pain of long duration [DMR p814]",
        "Suggestive dental history?|Repeated failure of endodontic treatment [TOM p690]",
        "Where is the bone loss?|Often toward the alveolar crest, not at the apex [DMR p814]",
        "Best imaging?|Denta scan [DMR p814]",
        "Treatment in a single rooted tooth?|Extraction [TOM p690]",
        "Treatment in a multirooted tooth?|Hemisection with endodontic therapy and a crown [DMR p814]"]),

    _topic("perforation_ankylosis", "Perforation of the Root and Tooth Ankylosis", _SHORT, [
        "Perforation: usually at the apex or side of the root during operative work (TOM p690).",
        "Show it with a metal broach, wire or opaque material in the passage (TOM p690).",
        "Rarefying osteitis at the side of a root-filled tooth suggests perforation (TOM p690).",
        "Ankylosis: dull muffled sound on percussion, ligament space lost (TOM p690).",
        "Ankylosis has a good prognosis and needs no treatment (TOM p690)."
    ], "Tap the tooth and listen. A dull, muffled note where a sharp one is expected means the root has joined the bone (TOM p690).", [
        _lq([("S", "(a) Perforation of the root; (b) Ankylosis of teeth."),
             ("B", "(1) Percussion note in ankylosis; (2) Sign of a lateral perforation; (3) Causes of ankylosis.")]),
        _sec("2. Perforation of the Root", """### Site and Cause *(TOM p690)*
* The canal wall is penetrated during **operative procedures**.
* Usual sites: the **apex** and the **side of the root**. Also the floor of the pulp chamber and the side of the crown near the neck.

### On the Film *(TOM p690)*
* Seen when a smooth **metal broach, wire or opaque substance** is placed in the abnormal passage.
* The shadow of the canal may be seen approaching the side of the root.
* **Rarefying osteitis at the side of a tooth** always suggests perforation, mostly after root canal therapy."""),
        _sec("3. Ankylosis: Causes", """### Tooth Joined to Bone *(TOM p690)*
Uncommon in the deciduous dentition; even rarer in permanent teeth.
1. **Partial root resorption** followed by repair with cementum or bone that unites root and alveolar bone.
2. **Trauma**, particularly occlusal trauma.
3. **After root canal therapy**, if the apical ligament is irritated or seriously damaged."""),
        _sec("4. Ankylosis: Features and Management", """### Clinical *(TOM p690)*
* Seldom any symptom unless the pulp is infected.
* Large area involved: **dull muffled sound** on percussion.
* **Difficult extraction**, sometimes surgical.

### Radiographic *(TOM p690)*
* **Loss of the ligament space**.
* Mild sclerosis; the bone seems to blend with the root.

### Management *(TOM p690)*
Good prognosis; no treatment is required."""),
    ], [
        _cmp("Perforation versus Ankylosis (TOM p690)", "Feature|Perforation|Ankylosis", "Cause|Operative procedure|Resorption with repair, trauma", "Film|Radiolucency beside the root|Ligament space lost", "Sound|Normal (extra)|Dull, muffled"),
        _cmp("Ankylosed versus Normal Tooth (TOM p690)", "Feature|Ankylosed|Normal", "Percussion|Dull muffled|Sharp", "Ligament line|Absent|Thin dark line", "Extraction|Difficult|Usual"),
    ], "Root with a wire leaving through its side into a radiolucency, beside a root fused to bone with no ligament line.", [
        "Usual sites of root perforation?|The apex and the side of the root [TOM p690]",
        "How is a perforation made visible?|By a metal broach, wire or opaque substance in the passage [TOM p690]",
        "What does lateral rarefying osteitis suggest?|Perforation [TOM p690]",
        "Is ankylosis commoner in deciduous or permanent teeth?|Deciduous [TOM p690]",
        "What unites root and bone in ankylosis?|Cementum or bone laid down in repair [TOM p690]",
        "Which trauma causes it most?|Occlusal trauma [TOM p690]",
        "How may root canal therapy cause it?|By irritating or damaging the apical ligament [TOM p690]",
        "Percussion note?|Dull and muffled [TOM p690]",
        "Main film sign?|Loss of the periodontal ligament line [TOM p690]",
        "Surgical importance?|Extraction is difficult and may need surgery [TOM p690]",
        "Treatment of ankylosis?|None [TOM p690]",
        "When does ankylosis cause symptoms?|When there is concomitant pulp infection [TOM p690]"]),

    _topic("fracture_signs", "Radiographic Signs of Jaw Fracture and Teeth in the Fracture Line", _LONG, [
        "Signs: fracture line, displacement, deformity, increased density, double line (TOM p690-691, DMR p805-806).",
        "The line is sharp only when the beam runs along the plane of the fracture (DMR p805).",
        "A line that runs beyond the bone is an overlapping structure, not a fracture (DMR p805).",
        "Two lines that meet at the lower border are one oblique fracture (DMR p806).",
        "Greenstick fracture: abrupt angulation in a young bone (TOM p700, DMR p806)."
    ], "Follow both dark lines down to the lower border. If they meet there, the jaw is broken once, not twice (DMR p806).", [
        _lq([("L", "Discuss the general radiographic features of jaw fractures and the significance of a tooth in the line of fracture."),
             ("S", "(a) Radiographic signs of fracture; (b) Double fracture line; (c) Tooth in the fracture line; (d) Greenstick fracture."),
             ("B", "(1) Impacted fracture on film; (2) Step defect; (3) Indications to remove a tooth from the fracture line.")]),
        _sec("2. The Fracture Line", """### Dark Line *(TOM p690, DMR p805)*
* The rays pass through the gap between the fragments. **Very dark** when they pass freely; **less dark** when they pass through only part of the line.
* Best shown when the beam and the plane of fracture are in the **same direction**. A very oblique fracture may not be seen.
* It lies **within the bone**. A line that goes past the border of the mandible is more likely an overlapping structure.

### Double Line *(TOM p691, DMR p805-806)*
* The fracture crosses the bone obliquely, so the breaks in the inner and outer cortices do not overlap.
* It looks like two fractures with a piece of bone between. The two lines are **continuous at the lower border**.

### Radiopaque Line *(TOM p690-691, DMR p806)*
* In an **impacted** fracture there is no gap. Trabeculae interdigitate and overlap, so the density **increases** slightly."""),
        _sec("3. Displacement and Deformity", """### Displacement *(TOM p690, DMR p806)*
* The two fragments are out of line. The outer cortex shows a deviation, a **gap** or a **step**.
* In the mandible, the **temporalis** pulling the posterior part upward is the common cause *(TOM p690)*.

### Deformity *(TOM p690, DMR p806)*
* Change in the shape of the bone: abrupt angulation, or a mandible that differs between right and left.
* Sharp change in the **occlusal plane** at the fracture.
* In a root: altered outline and broken ligament shadow."""),
        _sec("4. Teeth and the Fracture Line", """### Relationship *(TOM p691)*
* The fracture may enter the apical end of a socket and disappear. If it runs beside the tooth, the tooth hides it.
* A fracture at the angle seems to start from the third molar apices, but it starts at the **alveolar margin**.
* An **unerupted tooth** in the line may predispose to fracture and affects treatment.
* A tooth may be forced from its follicle into bone, soft tissue or between the fragments.

### Remove the Tooth When There Is *(TOM p691)*
1. **Longitudinal** fracture involving the root.
2. **Dislocation or subluxation** from the socket.
3. **Periapical infection** and an infected fracture line.
4. **Acute pericoronitis** and advanced periodontitis."""),
        _sec("5. Greenstick Fracture", """### Young Bone *(TOM p700, DMR p806, p837)*
* Young people; rare in the maxilla and mandible *(TOM p700)*.
* DMR: incomplete fracture of **only one cortical plate**, usually in children *(DMR p837)*.
* **Sharp angulation** at the site.
* One or more linear dark streaks along the bone on each side of the angulation.
* Small **spicules** of bone stand away from the surface."""),
    ], [
        _cmp("Fracture Line versus Overlapping Shadow (DMR p805, p837)", "Feature|Fracture|Overlapping shadow", "Extent|Within the bone|Continues beyond the bone", "Cortex|Step or gap|Intact", "Second view|Still present (extra)|Moves away (extra)"),
        _cmp("Separated versus Impacted Fracture (TOM p690-691)", "Feature|Separated|Impacted", "Gap|Present|Absent", "Film|Dark line|Slight increase in density", "Reason|Rays pass freely|Double number of trabeculae"),
    ], "Four pieces of mandible: single dark line, double line meeting below, step, and dense overlap.", [
        "Name five radiographic signs of jaw fracture.|Fracture line, displacement, deformity, radiopaque line and double line [TOM p690-691]",
        "When is the fracture line best seen?|When the beam and the plane of fracture are in the same direction [DMR p805]",
        "Why does an impacted fracture look dense?|The number of trabeculae is doubled by overlap [TOM p691]",
        "How do you know a double line is one fracture?|The two lines are continuous at the lower border [DMR p806]",
        "What does a line running past the mandible mean?|An overlapping structure [DMR p805]",
        "Which muscle commonly displaces the posterior fragment upward?|Temporalis [TOM p690]",
        "Where does a fracture at the angle actually start?|At the alveolar margin of the bone [TOM p691]",
        "Four indications to remove a tooth from the fracture line?|Longitudinal root fracture, dislocation or subluxation, periapical infection, and acute pericoronitis with advanced periodontitis [TOM p691]",
        "Role of an unerupted tooth in the line?|It may predispose to the fracture [TOM p691]",
        "What is a greenstick fracture?|An incomplete fracture involving only one cortical plate [DMR p837]",
        "Key film sign of a greenstick fracture?|Sharp angulation of the bone [TOM p700]",
        "In whom is it seen?|Young people and children [TOM p700, DMR p837]"]),

    _topic("dentoalveolar", "Dentoalveolar Fractures", _LONG, [
        "Avulsion, subluxation or fracture of teeth with fracture of the alveolus (TOM p691).",
        "Maxilla more than mandible; upper incisor and cuspid region and the tuberosity (TOM p691).",
        "Labial plate breaks more than palatal; the line is mostly horizontal (TOM p691, DMR p827).",
        "Segment moves as a block with malocclusion; cracked pot note if impacted (TOM p691, DMR p829).",
        "Reduce by hand and fix with arch bars or splints (DMR p829)."
    ], "Hold one tooth and move it. If its neighbors move with it, the alveolus is broken, not just the tooth (extra; malocclusion and mobility of the fragment are in DMR p829).", [
        _lq([("L", "Describe dentoalveolar fractures: clinical features, radiographic features and management."),
             ("S", "(a) Dentoalveolar fracture; (b) Fracture of the maxillary tuberosity; (c) Cracked pot sound."),
             ("B", "(1) Commonest site; (2) Plate most often broken; (3) View for posterior palatal fracture.")],
            [("Dentoalveolar fractures", "These are defined as those in which avulsion, subluxation or fracture of teeth occur in relation with fracture of the alveolus.", "TOM p691")]),
        _sec("2. Site and Types", """### Where *(TOM p691, DMR p827-829)*
* **Maxillary** alveolar process more than mandibular. **Anterior** fractures are most common.
* Upper **incisor and cuspid** regions, and the **tuberosity**.
* The **labial plate** is more prone than the palatal. The line is most often **horizontal**.

### Types *(DMR p827, p829)*
* **Simple:** one cortical plate, buccal or lingual; more common in the anterior region; goes with luxated teeth.
* **Through the entire process:** apical to the teeth or through the socket; anterior and premolar regions, older age group; goes with extrusive luxation."""),
        _sec("3. Clinical Features", """### Look and Feel *(TOM p691, DMR p827-829)*
* **Lip:** full thickness wound of the lower lip, or ragged tear inside, from the lower front teeth. Bits of tooth or foreign bodies may lodge there.
* **Gingiva:** laceration; deformed alveolus.
* **Teeth:** crown and root fractures. Percussion of the fragment gives a **dual** sound *(TOM p691)*, an **atypical dull** sound *(DMR p829)*.
* **Occlusion:** marked malocclusion with displacement and mobility.
* A whole fragment may be displaced into the soft tissue of the **floor of the mouth** and be covered by mucosa.
* **Impacted** fracture: almost immobile; crepitation, and a **cracked pot** noise on percussion.
* **Tuberosity:** the piece may include the sinus floor, with nasal discharge or epistaxis on that side and ecchymosis of the buccal vestibule."""),
        _sec("4. Radiographic Features", """### On the Film *(TOM p691, DMR p829)*
* Fracture line **above the root apices**. The process fracture is well delineated.
* Roots of adjacent teeth are often damaged. The closer the line is to the **crest**, the more likely a root fracture.
* Intraoral films **do not show** a fracture of a single cortical wall.
* **Lateral extraoral** film may show the anterior labial plate if the bone is displaced and the beam profiles it.
* **Occlusal** film is best for posterior palatal fracture.
* **Several angles:** a line that does not move in relation to the tooth belongs to the tooth.
* Posterior fractures may involve the sinus floor and thicken its mucosa."""),
        _sec("5. Management", """### Steps *(TOM p691, DMR p829)*
1. **Manual reduction** and fixation with **arch bars or splints** *(DMR p829)*.
2. **Large alveolar fragment with teeth:** splint the teeth and anchor to other teeth of the upper jaw *(TOM p691)*.
3. **Tuberosity detached from periosteum:** dissect it out carefully and **suture** the soft tissue, so that no opening into the sinus remains *(TOM p691)*."""),
    ], [
        _cmp("Root Fracture versus Alveolar Fracture on Film (DMR p829)", "Feature|Root fracture|Alveolar fracture", "Change of angle|Line stays with the tooth|Line moves relative to the tooth", "Extent|Within the root|Crosses several teeth (extra)"),
        _cmp("Simple versus Complete Alveolar Fracture (DMR p827-829)", "Feature|Simple|Through the entire process", "Plates|One|Both", "Region|Anterior|Anterior and premolar", "Teeth|Luxated|Extrusive luxation, root fracture", "Intraoral film|Not revealed|Revealed (extra)"),
    ], "Upper front segment with a horizontal fracture line above the apices and teeth moving as one block, held by an arch bar.", [
        "Define dentoalveolar fracture.|Avulsion, subluxation or fracture of teeth in relation with fracture of the alveolus [TOM p691]",
        "Which jaw is more often involved?|Maxilla [TOM p691]",
        "Most common sites?|Upper incisor and cuspid regions and the tuberosity [TOM p691]",
        "Which plate breaks more?|Labial [TOM p691]",
        "Direction of the line?|Most often horizontal [TOM p691]",
        "How is the lower lip injured?|By impaction against the lower anterior teeth [TOM p691]",
        "What sound is heard in an impacted alveolar fracture?|Cracked pot noise [TOM p691]",
        "Sign that the tuberosity fragment includes the sinus floor?|Discharge from the nose on that side [TOM p691]",
        "Which film misses a single cortical wall fracture?|Intraoral radiograph [DMR p829]",
        "Best view for posterior palatal fracture?|Occlusal radiograph [TOM p691]",
        "How do you prove that a line belongs to the tooth?|It does not move relative to the tooth on films at different angles [DMR p829]",
        "Fixation used?|Arch bars or splints [DMR p829]",
        "Management of a tuberosity detached from periosteum?|Dissect it out and suture the defect to prevent a sinus opening [TOM p691]"]),

    _topic("mandible_classification", "Mandibular Fractures: Classification", _LONG, [
        "The mandible is the most frequently fractured facial bone: 61 percent (TOM p691, DMR p835).",
        "Kruger: simple, compound, complicated, comminuted, pathological, greenstick (DMR p829).",
        "By site: dentoalveolar, condyle, coronoid, ramus, angle, body, parasymphysis, symphysis (TOM p692).",
        "Fry: horizontally and vertically favorable or unfavorable (TOM p692).",
        "Guardsman fracture: symphysis with both condyles (TOM p692)."
    ], "A soldier faints and lands on the chin. Always feel both condyles when the chin is split (TOM p692; the advice is extra).", [
        _lq([("L", "Classify mandibular fractures. Write in detail about clinical features, radiological features and management of mandibular fractures (TB)."),
             ("S", "(a) Favorable and unfavorable fractures; (b) Kruger's classification; (c) Guardsman fracture; (d) Pathological fracture."),
             ("B", "(1) Commonest facial fracture; (2) Compound fracture; (3) Contrecoup or indirect fracture; (4) Muscle that opposes a vertically unfavorable fracture.")],
            [("Horizontal favorable", "If the direction of the fracture is such that it resists the action of the elevator muscles in pulling the ramus segment upwards when viewed from side, or horizontal plane called as horizontally favorable fracture", "TOM p692"),
             ("Pathological fracture", "When fractures result from minimum trauma to mandible which is already weakened by pathological conditions like osteomyelitis, neoplasm and generalized skeletal diseases.", "TOM p692")], _BOOK),
        _sec("2. Incidence and Causes", """### How Common *(TOM p691)*

| Bone | Share of facial fractures |
| :--- | :---: |
| **Mandible** | 61 percent |
| **Maxilla** | 46 percent |
| **Zygoma** | 27 percent |
| **Nasal bones** | 19 percent |

(The figures add up to more than 100, probably because fractures occur together; extra.)

**Causes:** road traffic accidents (most common), assault, falls, industrial trauma and sports."""),
        _sec("3. By Type of Fracture", """### Kruger's General Classification *(DMR p829)*; Type in TOM *(TOM p691-692)*

| Type | Meaning |
| :--- | :--- |
| **Simple** | Closed linear fracture of condyle, coronoid, ramus or edentulous body |
| **Compound** | Tooth-bearing part; opens into the mouth through the periodontal membrane, sometimes through the skin |
| **Complicated or complex** | With damage to vital structures; treatment and prognosis suffer *(DMR only)* |
| **Comminuted** | Direct violence from sharp objects and missiles; usually compound, with bone and soft tissue loss |
| **Pathological** | Minimum trauma to bone weakened by osteomyelitis, neoplasm or generalized skeletal disease |
| **Greenstick** | Variant of simple fracture, in children |

DMR adds **gunshot fractures** (gross comminution with extensive loss of hard and soft tissue) and fracture by **excessive muscular contracture**. The first six are called **civilian type** fractures."""),
        _sec("4. By Site, Cause and Number", """### Site *(TOM p692, DMR p829)*
Dentoalveolar, condyle, coronoid, ramus, angle, body (molar and premolar), parasymphysis, symphysis.

**Frequency:** condyle, body and angle are most common; then parasymphysis, ramus, coronoid and alveolus *(DMR p827)*.

### Cause *(TOM p692)*
* **Direct violence:** at the site of trauma.
* **Indirect violence:** away from the site.
* **Excessive muscular contraction:** coronoid, by sudden reflex contracture of the temporalis.

### Number (Treatment Plan) *(TOM p692, DMR p829)*
* **Unilateral:** usually direct violence.
* **Bilateral:** direct and indirect violence.
* **Multiple:** the commonest is the **Guardsman fracture**: a soldier faints on parade, falls on the midpoint of the chin, and breaks the **symphysis and both condyles**.
* **Comminuted:** war missile injury."""),
        _sec("5. By Direction: Favorable and Unfavorable", """### Fry and Colleagues *(TOM p692)*

| Type | Viewed from | What the line does | Muscle |
| :--- | :--- | :--- | :--- |
| **Horizontally favorable** | Side | Resists upward pull of the ramus segment | Elevators |
| **Horizontally unfavorable** | Side | Lets the posterior fragment rise | Elevators |
| **Vertically favorable** | Above | Prevents lingual displacement | Medial pterygoid |
| **Vertically unfavorable** | Above | Segment is pulled lingually | Medial pterygoid |

DMR: **favourable** when muscles hold the fragments together, **unfavourable** when they pull them apart *(DMR p827)*. Example of unfavorable: a body fracture that slants **posteriorly and inferiorly**, so that masseter and internal pterygoid pull the ramus away *(DMR p835)*.

**Displacement depends on** the direction and strength of the force, the direction of the line, and the muscles on each fragment *(DMR p827)*."""),
    ], [
        _cmp("Favorable versus Unfavorable (TOM p692, DMR p835)", "Feature|Favorable|Unfavorable", "Muscle pull|Reduces the fracture|Displaces the fracture", "Displacement|Little|Marked", "Fixation (extra)|Often closed|Often open"),
        _cmp("Simple versus Compound (TOM p691-692)", "Feature|Simple|Compound", "Site|Condyle, coronoid, ramus, edentulous body|Tooth-bearing area", "Opening|None|Mouth or skin", "Infection risk (extra)|Low|High"),
    ], "Two mandibles from the side with favorable and unfavorable lines and elevator arrows, and one from above with the medial pterygoid pull.", [
        "Most commonly fractured facial bone?|Mandible, 61 percent [TOM p691]",
        "Commonest cause of mandibular fracture?|Road traffic accidents [TOM p691]",
        "Name Kruger's six civilian types.|Simple, compound, complicated, comminuted, pathological and greenstick [DMR p829]",
        "Why are fractures of the tooth-bearing part compound?|They open into the mouth through the periodontal membrane [TOM p692]",
        "Which fractures are simple?|Closed linear fractures of the condyle, coronoid, ramus and edentulous body [TOM p691]",
        "What is a pathological fracture?|Fracture from minimum trauma in bone already weakened by disease [TOM p692]",
        "What is a Guardsman fracture?|Fracture of the symphysis and both condyles from a fall on the chin [TOM p692]",
        "Who classified fractures as favorable and unfavorable?|Fry and colleagues [TOM p692]",
        "Which muscles act in a horizontally unfavorable fracture?|The elevator muscles [TOM p692]",
        "Which muscle acts in a vertically unfavorable fracture?|Medial pterygoid [TOM p692]",
        "From which view is a vertical type judged?|From above [TOM p692]",
        "Three most common sites?|Condyle, body and angle [DMR p827]",
        "What decides displacement?|Force, direction of the line, and the attached muscles [DMR p827]",
        "Which fracture follows reflex muscle contracture?|Coronoid fracture [TOM p692]",
        "What are gunshot fractures?|Gross comminution with extensive destruction of hard and soft tissue [DMR p829]"]),

    _topic("mandible_clinical", "Mandibular Fractures: Clinical Features", _LONG, [
        "Any change in occlusion strongly suggests a mandibular fracture (TOM p692).",
        "Numb lower lip after trauma: fracture distal to the mandibular foramen (TOM p692).",
        "Deviation on opening is toward the side of a condylar fracture (TOM p692).",
        "Ecchymosis in the floor of the mouth: body or symphyseal fracture (TOM p693).",
        "Bilateral fracture: the tongue may fall back and block the airway (DMR p837)."
    ], "Ask one question: do your teeth meet as before? Then lift the tongue and look for blood under it (TOM p692-693; the wording is extra).", [
        _lq([("L", "Describe the clinical features of mandibular fractures."),
             ("S", "(a) Occlusal changes in mandibular fracture; (b) Lip numbness after trauma; (c) Airway in bilateral mandibular fracture."),
             ("B", "(1) Sublingual hematoma; (2) Deviation on opening; (3) Causes of anterior open bite after trauma.")]),
        _sec("2. Changes in Occlusion", """### What Each Change Suggests *(TOM p692)*

| Change | Think of |
| :--- | :--- |
| **Premature posterior contact or anterior open bite** | Bilateral condyle or angle fracture; maxillary fracture with inferior displacement of the posterior maxilla |
| **Posterior open bite** | Anterior alveolar process or parasymphyseal fracture |
| **Unilateral open bite** | Ipsilateral angle and parasymphyseal fracture |
| **Posterior cross bite** | Midline symphyseal and condylar fractures with splaying of the posterior segments |

Fractured teeth, alveolar fracture, and TMJ or muscle injury also alter the bite."""),
        _sec("3. Sensation and Movement", """### Lower Lip *(TOM p692)*
Anesthesia, paresthesia or dysesthesia in the area of the inferior alveolar nerve is **almost pathognomonic** of a fracture **distal to the mandibular foramen**.

### Abnormal Movement *(TOM p692-693)*
* **Limited opening and trismus** from muscle guarding.
* **Deviation toward the fractured condyle:** the lateral pterygoid of the sound side is unopposed.
* **Inability to close:** fracture of alveolar process, angle, ramus or symphysis with premature contact.
* **Lateral movements lost:** bilateral condylar fractures, or displaced ramus fracture."""),
        _sec("4. Contour and Soft Tissue", """### Face and Arch *(TOM p693)*
* Facial asymmetry.
* **Retruded chin:** bilateral parasymphyseal fracture.
* **Long face:** bilateral subcondylar, angle or body fracture, letting the front of the mandible drop.
* Arch loses its **U shape**.

### Soft Tissue *(TOM p693)*
* Lacerations: inspect before closing; the fracture may be seen through them. Animal bites may remove soft and hard tissue.
* **Ecchymosis or hematoma in the floor of the mouth** points to a body or symphyseal fracture."""),
        _sec("5. Fracture of the Body: Extra Points from DMR", """### Signs *(DMR p835, p837)*
* Contusions or wounds of the skin; swelling and deformity increase when the mouth is opened.
* Step in the occlusal plane; **crepitus or abnormal mobility** on manipulation.
* **Severe hemorrhage** if the inferior dental artery is torn.
* A body fracture on one side often goes with a **condylar fracture on the other**.
* Trauma to the front of the jaw may break one or both condyles.
* A heavy force on a small lateral area may break the angle, ramus or coronoid.
* In **children** the anterior region usually breaks.

### Airway *(DMR p837)*
In bilateral fractures the **digastric and mylohyoid** pull the mandible against the pharynx. The tongue, attached to the front fragment, may fall back and obstruct the glottis."""),
    ], [
        _cmp("Open Bite after Trauma (TOM p692)", "Type|Likely fracture", "Anterior|Both condyles or both angles; maxilla", "Posterior|Anterior alveolar process or parasymphysis", "Unilateral|Same side angle and parasymphysis"),
        _cmp("Retruded Chin versus Long Face (TOM p693)", "Feature|Retruded chin|Long face", "Fracture|Bilateral parasymphyseal|Bilateral subcondylar, angle or body", "Movement of the front segment|Backward (extra)|Downward"),
    ], "Face with five labeled signs: step in the bite, numb lip, deviation, hematoma under the tongue, long face.", [
        "Most suggestive sign of mandibular fracture?|Any change in occlusion [TOM p692]",
        "Meaning of lower lip numbness after trauma?|Fracture distal to the mandibular foramen, almost pathognomonic [TOM p692]",
        "To which side does the jaw deviate?|The side of the condylar fracture [TOM p692]",
        "Why does it deviate?|The lateral pterygoid of the normal side is not counteracted [TOM p692]",
        "Which fractures give an anterior open bite?|Bilateral condyle or angle fractures [TOM p692]",
        "Which fractures give a posterior open bite?|Anterior alveolar process or parasymphyseal fractures [TOM p692]",
        "Which fractures give a posterior cross bite?|Midline symphyseal and condylar fractures with splaying [TOM p692]",
        "Cause of a retruded chin?|Bilateral parasymphyseal fracture [TOM p693]",
        "Cause of an elongated face?|Bilateral subcondylar, angle or body fracture [TOM p693]",
        "Diagnostic sign in the floor of the mouth?|Ecchymosis or hematoma, in body or symphyseal fracture [TOM p693]",
        "Fracture that often goes with a body fracture?|Condylar process of the opposite side [DMR p837]",
        "How is the airway lost in bilateral fracture?|Muscles pull the mandible back and the tongue obstructs the glottis [DMR p837]",
        "Which vessel may bleed severely?|Inferior dental artery [DMR p837]",
        "Usual region of mandibular fracture in children?|Anterior region [DMR p837]"]),

    _topic("mandible_radiology", "Mandibular Fractures: Radiology and Differential Diagnosis", _LONG, [
        "Always add a right-angled view to the panoramic film (DMR p837).",
        "Signs: sharp dark line, overlap density, step, double line meeting at the lower border (TOM p693).",
        "Reverse Towne's view: medial displacement of the condyle and neck (TOM p694).",
        "CT is ideal for difficult condylar fractures (TOM p694).",
        "Mimics: tongue and palate air space, hyoid, neck fat line, intervertebral space (TOM p694, DMR p837-839)."
    ], "If the dark line carries on past the edge of the bone, it is air or fat, not a fracture (TOM p694, DMR p839).", [
        _lq([("L", "Describe the radiological features and differential diagnosis of mandibular fractures."),
             ("S", "(a) Radiographic views for mandibular fractures by site; (b) Shadows that mimic mandibular fracture; (c) Double fracture line."),
             ("B", "(1) Reverse Towne's view; (2) Lower 45 and 90 degree occlusal; (3) Air space shadow; (4) Role of CT.")]),
        _sec("2. Which View for Which Site", """### DMR Table 33.7 *(DMR p839)*

| Site | Views |
| :--- | :--- |
| **Angle** | Panoramic or oblique lateral |
| **Condylar neck** | Panoramic or oblique lateral; PA jaws (low neck); **reverse Towne's** (high neck) |
| **Body** | Panoramic or oblique lateral; PA jaws; periapicals of involved teeth; lower 90 degree occlusal |
| **Canine region** | Panoramic or oblique lateral; periapicals; true lateral skull |
| **Symphysis** | Lower **45 degree** and **90 degree** occlusal |
| **Ramus** | Panoramic or oblique lateral; PA jaws |
| **Coronoid** | Panoramic or oblique lateral; 0 degree occipitomental |

The table heading for the angle prints only the first pair of views."""),
        _sec("3. What Each View Shows", """### In TOM *(TOM p693-694)*
* **Lateral oblique:** ramus, angle and posterior body.
* **PA:** medial or lateral displacement of ramus, angle, body or symphysis.
* **Occlusal:** medial or lateral displacement of the body; anterior or posterior displacement of the symphysis.
* **Reverse Towne's:** medial displacement of the condyle; neck fracture.
* **Periapical:** most detail; undisplaced linear body fractures, alveolar process and teeth.
* **CT:** condylar fractures that are hard to see. Cost and radiation limit its use.

### In DMR *(DMR p837-838)*
* Panoramic film **plus** right-angled views such as occlusal, PA and submentovertex.
* Lower 45 degree occlusal shows **vertical** displacement; lower 90 degree shows **horizontal** displacement."""),
        _sec("4. Radiographic Signs", """### On the Film *(TOM p693, DMR p827, p837)*
* **Margins:** sharply defined radiolucent lines confined to the mandible.
* **Overlap:** more radiopaque area.
* **Step:** cortical discontinuity in the lower border or occlusal plane.
* **Double line:** oblique fracture of both plates. A right angle view helps, and the lines meet at the inferior border.
* **Bilateral fracture:** the front fragment may angle **downward** *(DMR p827)*. Bilateral canine region fracture is called a **bucket handle** fracture *(DMR p838, figure)*.
* **Movement artifact** can mimic a step: the teeth also look double *(DMR p836, figure)*."""),
        _sec("5. Differential Diagnosis", """### Shadows Mistaken for a Fracture *(TOM p694, DMR p837, p839)*

| Shadow | Where | Clue |
| :--- | :--- | :--- |
| **Air between tongue and soft palate** | Across the angle | Line continues off the bone |
| **Air between tongue and posterior pharyngeal wall** | Lateral views | Same |
| **Soft palate** | Over the ramus | Same |
| **Hyoid bone** | Body or lower border (extra) | Same |
| **Edge of the neck; subcutaneous fat** | Lateral films | Change of density goes beyond the bone |
| **Intervertebral space** | Front of the mandible on the PA view | Take an **occlusal** film |
| **Unerupted teeth and follicles** | Young jaws | They may also hide a fracture |
| **Nutrient canals** | | Listed by DMR |

TOM prints the clue as "the dark line is continued on the bone" *(TOM p694)*. Both books mean that no fracture can produce a line of that kind."""),
    ], [
        _cmp("Lower Occlusal Views (DMR p838)", "Feature|45 degree|90 degree", "Shows displacement in|Vertical plane|Horizontal plane", "Used for|Symphysis|Symphysis and body"),
        _cmp("True Step versus Movement Artifact (DMR p836)", "Feature|Fracture|Patient moved", "Teeth|Single image|Double image", "Lower border|Step|Step that is not real"),
    ], "Panoramic outline of a mandible with fracture sites and the view for each, and the tongue-palate air line crossing the angle.", [
        "Which film is the usual start for a mandibular fracture?|Panoramic, supplemented by right-angled views [DMR p837]",
        "Best view for the ramus, angle and posterior body?|Lateral oblique [TOM p694]",
        "Best view for medial displacement of the condyle?|Reverse Towne's [TOM p694]",
        "What does the lower 45 degree occlusal show?|Displacement in the vertical plane [DMR p838]",
        "What does the lower 90 degree occlusal show?|Displacement in the horizontal plane [DMR p838]",
        "Which film gives the most detail?|Periapical [TOM p694]",
        "What limits the use of CT?|Expense and radiation exposure [TOM p694]",
        "Which view shows the coronoid besides the panoramic?|0 degree occipitomental [DMR p839]",
        "Commonest air shadow over the angle?|Space between the tongue and soft palate [TOM p694]",
        "How is the intervertebral space told apart?|Take an occlusal film [TOM p694]",
        "What does a thin dark line at the front of the neck represent?|Subcutaneous fat [TOM p694]",
        "How do movement artifacts show themselves?|The teeth also look double [DMR p836]",
        "What is a bucket handle fracture?|Bilateral fracture of the canine region [DMR p838]",
        "Sign of cortical displacement?|A step [TOM p693]",
        "What hides fractures in young jaws?|Unerupted teeth and follicles [DMR p839]"]),

    _topic("mandible_management", "Mandibular Fractures: Management", _LONG, [
        "First aid: clear the mouth, protect the airway, stop bleeding (TOM p694).",
        "Suture soft tissue within 24 hours (TOM p694).",
        "Benzyl penicillin 1 mega unit IM every 6 hours for 2 to 3 days, then oral penicillin for one week (TOM p694).",
        "Minimal displacement: closed reduction with intermaxillary wiring. Severe: open reduction (TOM p695).",
        "Avoid morphine: it depresses respiration and the cough reflex (TOM p695)."
    ], "Sit the patient up with the chin forward so that blood and the tongue fall away from the airway, unless a vertebra may be broken (TOM p695; the reason is extra).", [
        _lq([("L", "Describe the emergency and definitive management of a mandibular fracture."),
             ("S", "(a) First aid in jaw fracture; (b) Reduction and immobilization; (c) Drugs in maxillofacial injury; (d) Postoperative care."),
             ("B", "(1) Intermaxillary fixation; (2) Why morphine is avoided; (3) Position of the patient.")],
            [("Reduction", "Reduction of fracture means the restoration of functional alignment of bone fragments", "TOM p694")]),
        _sec("2. Preliminary Management", """### First Aid *(TOM p694)*
1. **Examine** the mouth; remove fragments of teeth, broken fillings and dentures.
2. **Airway:** if the tongue may fall back, pass a **suture through its dorsum**.
3. **Hemorrhage:** hold bleeding points such as facial vessels with artery forceps; temporary dressing.
4. **Soft tissue:** suture within **24 hours**.
5. **Antibiotics:**
   * **Benzyl penicillin IM, 1 mega unit every 6 hours** for the first 2 to 3 days.
   * Then **oral penicillin** for one more week.
   * More recently, **oral metronidazole 400 to 800 mg BD** for all patients with mandibular fracture."""),
        _sec("3. Definitive Management", """### Reduce, Then Immobilize *(TOM p694-695)*
* **Reduction:** restore the functional alignment of the fragments.
* **Immobilization:** intermaxillary fixation and bone plating.

| Displacement | Method |
| :--- | :--- |
| **Minimal** | Closed reduction and intermaxillary wiring |
| **Severe** | Open reduction and intermaxillary fixation |

### By Site *(DMR p833-837)*
* **Condyle:** none if mobility is adequate, otherwise surgical reduction.
* **Ramus:** open reduction to stabilize the segments.
* **Angle:** open reduction with intraosseous wiring or bone plating.
* **Body:** open or closed reduction."""),
        _sec("4. Postoperative Care", """### After Fixation *(TOM p695)*
* **Position:** sitting with the chin forward, unless there is a contraindication such as vertebral fracture.
* **Drugs:** **morphine and its derivatives are contraindicated**; they depress the respiratory center and the cough reflex. Prophylactic antibiotics.
* **Oral hygiene** to prevent infection."""),
        _sec("5. Follow-up", """### Healing and Teeth
* A tooth in the fracture line is removed for the indications on *TOM p691* (see the topic on radiographic signs).
* Films check reduction and healing; remineralization shows at **5 to 6 weeks** *(DMR p841)*."""),
    ], [
        _cmp("Closed versus Open Reduction (TOM p695)", "Feature|Closed|Open", "Displacement|Minimal|Severe", "Method|Intermaxillary wiring|Exposure, wiring or plate", "Example site|Body with little displacement|Angle"),
        _cmp("Preliminary versus Planned Management (TOM p694)", "Stage|Preliminary|Planned", "Aim|Save life, prevent infection|Restore alignment", "Steps|Airway, bleeding, sutures, antibiotics|Reduction, immobilization"),
    ], "Flowchart: clear the mouth, airway, bleeding, sutures and antibiotics, then reduction and immobilization by displacement.", [
        "First step in the mouth of an injured patient?|Remove fragments of teeth, broken fillings and dentures [TOM p694]",
        "How is the tongue kept forward?|By a suture through its dorsum [TOM p694]",
        "Within what time should soft tissue be sutured?|24 hours [TOM p694]",
        "Dose of benzyl penicillin?|1 mega unit IM every 6 hours for 2 to 3 days [TOM p694]",
        "Dose of metronidazole?|400 to 800 mg BD orally [TOM p694]",
        "Define reduction.|Restoration of functional alignment of bone fragments [TOM p694]",
        "Two ways to immobilize?|Intermaxillary fixation and bone plating [TOM p694]",
        "Treatment of a minimally displaced fracture?|Closed reduction and intermaxillary wiring [TOM p695]",
        "Treatment of a severely displaced fracture?|Open reduction and intermaxillary fixation [TOM p695]",
        "Why is morphine contraindicated?|It depresses the respiratory center and cough reflex [TOM p695]",
        "Best position for the patient?|Sitting with the chin forward [TOM p695]",
        "When is that position not used?|In fracture of a vertebra [TOM p695]",
        "Treatment of an angle fracture in DMR?|Open reduction with intraosseous wiring or plating [DMR p834]"]),

    _topic("condyle", "Fractures of the Mandibular Condyle", _LONG, [
        "Intracapsular or extracapsular; neck fractures are more common than head fractures (DMR p830).",
        "Lateral pterygoid pulls the head medially, inferiorly and anteriorly (DMR p830).",
        "Unilateral is more common; jaw deviates to the injured side on opening (DMR p830).",
        "Over half also have a fracture of the mandibular body (DMR p830).",
        "Films: panoramic or lateral oblique with reverse Towne's; CT is excellent (DMR p833)."
    ], "Put a finger in each ear canal and ask the patient to close. A condyle you cannot feel is probably broken (DMR p830).", [
        _lq([("L", "Classify condylar fractures. Describe the clinical features, radiology and management."),
             ("S", "(a) Condylar neck fracture; (b) Remodeling after condylar fracture; (c) Radiographic views for the condyle."),
             ("B", "(1) Direction of displacement; (2) Muscle responsible; (3) Effect in early life; (4) Fracture dislocation angle.")]),
        _sec("2. Classification and Mechanism", """### Types *(DMR p830)*
**Intracapsular**
* Of the articular surface.
* **High condylar:** above or through the anatomical neck.
* With injury to the capsule, ligament and meniscus.

**Extracapsular**
* From the lowest point of the **sigmoid notch**, obliquely down below the surgical neck, to the back of the upper ramus.
* **Low or subcondylar:** direction set by the masseter insertion and the TMJ ligament.
* Head split in the sagittal plane through the neck: **combined** intra- and extracapsular.

### Displacement *(DMR p830)*
* The head moves **medially, inferiorly and anteriorly** by the **lateral pterygoid**.
* Severe trauma may drive it into the skull or sinuses.
* Head fractures are fissure-like with a vertical cleft; compression may give multiple fragments.
* More than half also have a **body fracture**. Rarely the temporal part is involved."""),
        _sec("3. Clinical Features", """### Signs *(DMR p830-831)*
* Unilateral more than bilateral; often with a parasymphyseal or body fracture on the **opposite** side.
* There may be **no symptoms**. Suspect it if the condyle is not felt through the **external ear canal** when the jaw is closed.
* Crepitus, swelling, trismus, pain on opening and closing.
* **Anterior open bite** with the last molars in contact.
* Deviation **toward** the fracture, mainly on opening.
* The patient cannot bring the jaw **forward**, as the external pterygoid is attached to the condyle."""),
        _sec("4. Radiographic Features", """### Finding the Fracture *(DMR p831, p833)*
* Some are found by chance much later. Undisplaced ones are hard to see on lateral views; use **anteroposterior** views.
* Trace the cortex of the posterior ramus, head and notch. Look for a **sudden step** at the posterior margin.
* Line usually **oblique**, often transverse, from the base of the notch downward.
* Overlapping margins; irregular or stepped outer cortex.

### Displacement *(DMR p831)*
* Rotated head: the medial end moves forward and the condyle looks **wider**.
* **Complete fracture dislocation:** head inclined medially at about **45 degrees** to the ramus.
* Turned **90 degrees** forward: seen from the side as a narrow radiopaque **bar** in the infratemporal fossa.
* The head may split, or rarely be crushed flat.

### Views *(DMR p833)*
* **Lateral:** panoramic, Parma, lateral oblique. **Frontal:** reverse Towne's and transorbital.
* **CT** is excellent."""),
        _sec("5. Remodeling and Late Results", """### After Healing *(DMR p831, p833)*
* **Young** patients remodel better than adults.
* Head fractures remodel more than displaced neck fractures.
* **Deformities:** medial inclination, abnormal shape, short neck, erosion, flattening and loss of height.
* Later: degenerative change, **osteophytes, ankylosis**; worse if displaced.
* Early in life: **hypoplasia** of the same side of the mandible.

**Differential diagnosis:** old remodeled fractures are hard to tell from **developmental abnormalities** *(DMR p833)*."""),
        _sec("6. Management", """### Choice *(DMR p833)*
* **None** if mandibular mobility is adequate.
* Otherwise **surgical reduction**.

TMJ dislocation, ankylosis and other joint disorders are in the TMJ module (TOM Ch 22)."""),
    ], [
        _cmp("Neck versus Head Fracture (DMR p830-831)", "Feature|Condylar neck|Condylar head", "Frequency|More common|Less common", "Line|Oblique or transverse|Vertical cleft", "Displacement|Medial, inferior, anterior|Often little", "Remodeling|Less when displaced|Greater"),
        _cmp("Unilateral versus Bilateral Condylar Fracture (TOM p692-693, DMR p830)", "Feature|Unilateral|Bilateral", "On opening|Deviates to the fractured side|No deviation (extra)", "Bite|Early contact on that side (extra)|Anterior open bite", "Chin|Shifted|Long face possible"),
    ], "Condylar neck fracture from the front: head tilted medially by the lateral pterygoid, with intracapsular and extracapsular levels marked.", [
        "Two broad groups of condylar fracture?|Intracapsular and extracapsular [DMR p830]",
        "Which is commoner, neck or head?|Neck [DMR p830]",
        "Direction of displacement of the head?|Medial, inferior and anterior [DMR p830]",
        "Which muscle displaces it?|Lateral pterygoid [DMR p830]",
        "How often is the body also fractured?|In more than half the patients [DMR p830]",
        "Where does an extracapsular fracture begin?|At the lowest point of the sigmoid notch [DMR p830]",
        "How do you palpate the condyle?|Through the external ear canal with the jaw closed [DMR p830]",
        "To which side does the jaw deviate?|The fractured side [DMR p830]",
        "Why can the patient not protrude?|The external pterygoid is attached to the broken condyle [DMR p831]",
        "Angle of the head in complete fracture dislocation?|About 45 degrees to the vertical axis of the ramus [DMR p831]",
        "What does a head turned 90 degrees look like?|A narrow radiopaque bar in the infratemporal fossa [DMR p831]",
        "Frontal views for the condyle?|Reverse Towne's and transorbital [DMR p833]",
        "Who remodels better, young or adult?|Young persons [DMR p831]",
        "Result of a fracture in early life?|Hypoplasia of the same side of the mandible [DMR p833]",
        "When is no treatment needed?|When mandibular mobility is adequate [DMR p833]"]),

    _topic("other_mandible", "Fractures of the Coronoid, Ramus, Angle and Symphysis", _LONG, [
        "Coronoid: rare, from reflex contracture of the anterior temporalis; fragment goes up (TOM p695, DMR p833).",
        "Ramus: comminuted fragments are splinted by masseter and medial pterygoid (DMR p834).",
        "Angle: step behind the last molar, numb lower lip (DMR p834).",
        "Symphysis: direct violence; look for one or both condyles too (DMR p837).",
        "Loss of genioglossus attachment may let the tongue block the airway (DMR p837)."
    ], "Each piece follows its muscle: coronoid up with temporalis, ramus splinted by its muscle sling, front segment back with genioglossus (TOM p695, DMR p834, p837; the last link is extra).", [
        _lq([("S", "(a) Coronoid fracture; (b) Fracture of the ramus; (c) Fracture of the angle; (d) Symphysis and parasymphysis fracture."),
             ("B", "(1) Muscle in coronoid fracture; (2) Why ramus fragments stay in place; (3) Signs of angle fracture; (4) Airway risk in symphysis fracture.")]),
        _sec("2. Coronoid Fracture", """### Cause and Signs *(TOM p695, DMR p833)*
* **Rare.** Reflex contracture of the powerful **anterior fibers of temporalis**, or during operation on a **large cyst of the ramus**.
* The tip, once detached (both books print "ditched"), is pulled **up toward the infratemporal fossa**.
* **Tenderness** over the anterior ramus and **hematoma**.
* Painful limited movement, mostly on **protrusion**; trismus.
* **Views:** panoramic or oblique lateral, and 0 degree occipitomental *(DMR p839)*."""),
        _sec("3. Ramus Fracture", """### Types and Signs *(DMR p834)*
* **Single:** like a low condylar fracture, with coronoid and condyle on the upper fragment.
* **Comminuted:** direct violence to the side of the face. Splinted between **masseter and medial pterygoid**, so there is little displacement unless violence is severe.
* Swelling and ecchymosis inside and outside the mouth; tenderness; severe **trismus**.
* **Management:** open reduction to stabilize the segments."""),
        _sec("4. Angle Fracture", """### Signs *(DMR p834)*
* Swelling, tenderness and obvious deformity at the angle.
* **Numb lower lip** on the same side.
* **Step behind the last molar**; deranged occlusion.
* Steady the ramus with finger and thumb, move the body gently: **movement and crepitus** at the fracture.
* Trismus and pain on slight movement.

**Film:** cortical step and irregular occlusal plane. **Management:** open reduction with intraosseous wiring or plating *(DMR p834)*."""),
        _sec("5. Symphysis and Parasymphysis", """### Signs *(DMR p837)*
* Direct violence, so the **chin and lower lip** are often injured.
* Bony tenderness and a small **lingual hematoma**.
* If the **genioglossus** is detached, tongue control is lost and the airway may be obstructed.
* **Film:** usually with fracture of **one or both condyles**. Lower 45 and 90 degree occlusal views *(DMR p838-839)*."""),
    ], [
        _cmp("Four Sites Compared (TOM p695, DMR p833-837)", "Site|Muscle effect|Key sign|Treatment", "Coronoid|Temporalis pulls it up|Pain on protrusion|Not stated", "Ramus|Masseter and medial pterygoid splint it|Severe trismus|Open reduction", "Angle|Elevators (see unfavorable type)|Step behind the last molar|Wiring or plating", "Symphysis|Genioglossus may detach|Lingual hematoma|Not stated here"),
        _cmp("Ramus versus Angle Fracture (DMR p834)", "Feature|Ramus|Angle", "Numb lip|Not stated|May be present", "Step in the mouth|Not stated|Behind the last molar", "Displacement|Little|Often stepped"),
    ], "Side view of the mandible with the coronoid tip pulled up, splinted ramus, stepped angle and split symphysis.", [
        "Usual cause of coronoid fracture?|Reflex contracture of the anterior fibers of temporalis [TOM p695]",
        "During which operation may the coronoid break?|Removal of a large cyst of the ramus [TOM p695]",
        "Where does the coronoid tip go?|Upward toward the infratemporal fossa [TOM p695]",
        "Which movement hurts most?|Protrusion [TOM p695]",
        "Why is a comminuted ramus fracture little displaced?|It is splinted between masseter and medial pterygoid [DMR p834]",
        "What lies on the upper fragment in a single ramus fracture?|Both the coronoid and condylar processes [DMR p834]",
        "Intraoral sign of angle fracture?|Step deformity behind the last molar [DMR p834]",
        "Nerve sign in angle fracture?|Anesthesia or paresthesia of the lower lip on that side [DMR p834]",
        "Fixation for angle fracture?|Intraosseous wiring or bone plating [DMR p834]",
        "Which fractures go with a symphyseal fracture?|One or both condyles [DMR p837]",
        "Intraoral sign of symphyseal fracture?|Small lingual hematoma [DMR p837]",
        "Which muscle may be detached in symphyseal fracture?|Genioglossus [DMR p837]",
        "Danger of that detachment?|Loss of tongue control and airway obstruction [DMR p837]"]),

    _topic("midface_classification", "Middle Third Fractures: Classification", _LONG, [
        "Central: Le Fort I, II and III. Lateral: zygomatic complex. Also nasoethmoidal and orbital (TOM p695).",
        "Le Fort I low level (Guerin), II pyramidal, III high level suprazygomatic (TOM p695-696).",
        "Le Fort I and II are subzygomatic, III is suprazygomatic (TOM p695).",
        "Second DMR system: fractures with and without teeth and alveolus (DMR p815).",
        "Mid-face fractures are rare in children (DMR p815)."
    ], "One line across the floor, one pyramid through the orbit rims, one split between face and skull: I, II, III (TOM p696; the memory aid is extra).", [
        _lq([("L", "Classify middle third fractures of face. Write in detail about clinical features, radiological features and management of each type (TB)."),
             ("S", "(a) Le Fort classification; (b) Rowe and Killey type classification of maxillary fractures; (c) Fracture lines of Le Fort I, II and III."),
             ("B", "(1) Guerin fracture; (2) Pyramidal fracture; (3) Craniofacial disjunction; (4) Bones of the midface.")],
            [("Le Fort's type-I", "Bilateral detachment of the alveolar process and palate or the low level subzygomatic fracture of Gu\u00e9rin", "TOM p695"),
             ("Le Fort's type-II", "Pyramidal subzygomatic fracture of the maxilla", "TOM p695"),
             ("Le Fort's type-III", "High level suprazygomatic fracture of central and lateral part of face.", "TOM p695")], _BOOK),
        _sec("2. Bones Involved", """### The Midface *(TOM p695, DMR p815)*
Maxilla alone, or with the **frontal, nasal, lacrimal, zygoma, vomer, ethmoid and sphenoid** bones. The patterns were classified by **Rene Le Fort** *(TOM p695)*; DMR prints the first name as Leon *(DMR p815)*.

These fractures are **rare in children** *(DMR p815)*."""),
        _sec("3. Main Classification", """### TOM *(TOM p695)* and DMR Table 33.2 *(DMR p815)*
1. **Dentoalveolar** fractures *(DMR only)*.
2. **Central middle third:** Le Fort I, II, III.
3. **Zygomatic complex:** zygoma depressed with fracture at several sites; zygomatic arch.
4. **Nasoethmoidal complex**.
5. **Orbit:** orbital rim; orbital blow-out."""),
        _sec("4. Second Classification", """### DMR Table 33.3, Printed as "Rave and Killey" *(DMR p815)*
**A. Not involving teeth and alveolus**
* *Central:* nasal bone or septum; frontal process of the maxilla; both, extending into the ethmoid.
* *Lateral:*
  * **1st degree:** arch, or minimal displacement of the zygomatic bone.
  * **2nd degree:** zygomatic bone and/or arch, with the lateral antral wall; interferes with jaw movement.
  * **3rd degree:** both the above with gross comminution of the orbital floor and a lowered orbit.

**B. Involving teeth and alveolus**
* *Central:* alveolar; low level Le Fort I; pyramidal Le Fort II.
* *Combined central and lateral:* high level suprazygomatic; the same with a **midline split** of the maxillae; the same with fracture of the **orbital roof or frontal bone**."""),
        _sec("5. Course of the Three Lines", """### Side by Side *(TOM p696)*

| | Le Fort I | Le Fort II | Le Fort III |
| :--- | :--- | :--- | :--- |
| **Other names** | Low level, horizontal, Guerin, floating | Pyramidal, subzygomatic | High transverse, suprazygomatic |
| **Starts** | Lateral margin of the anterior nasal aperture | Thin middle part of the nasal bones | Near the frontonasal suture |
| **Orbit** | Not involved | Lacrimal bone, infraorbital margin | Below the optic foramen, inferior orbital fissure, lateral wall |
| **Pterygoid laminae** | Lower third | About halfway up | Root |
| **Separates** | Tooth-bearing maxilla | Central pyramid | Whole middle third from the cranium |"""),
    ], [
        _cmp("Le Fort I, II and III (TOM p696-697)", "Feature|I|II|III", "Level|Above the nasal floor|Through the orbital rims|Through the frontozygomatic sutures", "Zygoma moves|No|No|Yes", "Eye signs|Slight|Marked|Marked, with hooding", "CSF rhinorrhea|Not stated|Sometimes|Profuse"),
        _cmp("Central versus Lateral Midface Fractures (DMR p815)", "Feature|Central|Lateral", "Bones|Maxilla, nose|Zygoma and arch", "Occlusion|Deranged when teeth are involved|Mostly normal (extra)"),
    ], "Front view of a skull with the three Le Fort lines in three colors and the pterygoid levels in a side view.", [
        "Name the main groups of middle third fractures.|Central (Le Fort I to III), zygomatic complex, nasoethmoidal and orbital [TOM p695]",
        "Who classified midface fractures?|Le Fort [TOM p695]",
        "Another name for Le Fort I?|Guerin, low level, horizontal or floating fracture [TOM p696]",
        "Another name for Le Fort II?|Pyramidal or subzygomatic fracture [TOM p696]",
        "Another name for Le Fort III?|High transverse or suprazygomatic fracture [TOM p696]; craniofacial disjunction [DMR p823]",
        "Pterygoid level in Le Fort I?|Lower third [TOM p696]",
        "Pterygoid level in Le Fort II?|About halfway up [TOM p696]",
        "Pterygoid level in Le Fort III?|The root [TOM p696]",
        "Which Le Fort fracture includes the zygoma in the loose segment?|Le Fort III [TOM p696]",
        "Which bones form the midface?|Maxilla, frontal, nasal, lacrimal, zygoma, vomer, ethmoid and sphenoid [DMR p815]",
        "Are midface fractures common in children?|No, they are rare [DMR p815]",
        "What is a 2nd degree lateral fracture?|Zygomatic bone or arch with the lateral antral wall, interfering with jaw movement [DMR p815]",
        "What adds comminution of the orbital floor?|3rd degree lateral fracture [DMR p815]"]),

    _topic("midface_radiology", "Middle Third Fractures: Reading the Radiographs", _LONG, [
        "Order: 0 degree OM, 30 degree OM, true lateral skull, then other films (DMR p815).",
        "Campbell's lines: four curves across the occipitomental film (DMR p816-817).",
        "Compare right with left along each line, then the secondary curves, then the antra (DMR p817).",
        "True lateral skull: three reverse-C zones (DMR p819).",
        "CT is the method of choice for maxillary fractures (DMR p818)."
    ], "Do not hunt for a fracture. Run the eye along four lines, compare the two sides, then look at the sinuses (DMR p817).", [
        _lq([("L", "Describe a systematic approach to the radiographic diagnosis of middle third fractures."),
             ("S", "(a) Campbell's lines; (b) Radiographic views for midface fractures; (c) Lines that mimic a maxillary fracture; (d) CT in facial trauma."),
             ("B", "(1) Four lines of McGregor and Campbell; (2) View for the zygomatic arch; (3) Infraorbital canal shadow; (4) Fluid level in the antrum.")]),
        _sec("2. Projections by Site", """### DMR Table 33.4 *(DMR p827)*

| Site | Views |
| :--- | :--- |
| **Dentoalveolar** | Periapicals, upper standard occlusal, upper oblique occlusal |
| **Le Fort I, II** | 0 degree OM, 30 degree OM, true lateral skull (brow-up) |
| **Le Fort III** | The same, with coronal section tomography and CT with or without 3-D |
| **Zygomatic complex** | 0 degree OM, 30 degree OM, submentovertex |
| **Nasoethmoidal** | True lateral skull, 0 and 30 degree OM, soft tissue lateral of the nose, PA 25 degrees, CT with or without 3-D |
| **Orbit** | 0 degree OM, true lateral skull, PA 25 degrees, coronal tomography, CT with or without 3-D |

A plain film set: PA, Water's, reverse Towne's, lateral skull and submentovertex *(DMR p816)*."""),
        _sec("3. Campbell's Lines on the 0 Degree OM", """### The Four Lines *(DMR p816-817)*

| Line | Passes through |
| :---: | :--- |
| **1** | Zygomaticofrontal sutures, supraorbital ridges, frontal sinus |
| **2** | Zygomatic arches, bodies of the zygoma, infraorbital margins, nasal complex |
| **3** | Condylar necks, coronoid processes, lateral walls of the antra, base of the nasal complex |
| **4** | Angles of the mandible and the occlusal plane |

### Three Steps *(DMR p817, figure)*
1. Compare both sides along the **four lines**.
2. Compare both sides along the **secondary curves**: (1) lateral antral wall and underside of the zygoma and arch; (2) upper margin of the arch and lateral side of the zygoma and orbit; (3) inner aspect of the orbit; (4) outer curve of the nasal complex.
3. Examine the **antra** for opacity or a fluid level.

**Note:** asymmetry, steps, wide sutures, radiolucent lines, their direction, separation, and radiopaque overlaps. **Sites:** zygomaticofrontal, frontonasal and zygomaticotemporal sutures, inferior orbital margins, lateral antral margins, nasal septum."""),
        _sec("4. The 30 Degree OM and the Lateral Skull", """### 30 Degree OM *(DMR p818, figure)*
Same steps. The zygomaticofrontal sutures may be **difficult to see** because of the beam angle.

### True Lateral Skull: Three Reverse-C Zones *(DMR p819, figure)*
* **Zone 1:** frontal sinus, floor of the anterior cranial fossa with the cribriform plate, anterior walls of the middle cranial fossa, sphenoidal sinus, walls of the pterygopalatine fossa, pterygoid plates, posterior then anterior teeth.
* **Zone 2:** frontonasal suture, lateral border of the orbit, maxillary antrum, hard palate, anterior border of the maxilla.
* **Zone 3:** nasal bones, anterior wall of the antrum, anterior nasal spine.
* **Look for:** steps in the frontal sinus walls, a break in the anterior cranial floor, **fluid level in the sphenoidal sinus**, downward and backward displacement (step at the pterygopalatine fossa), gagging of posterior teeth and anterior open bite."""),
        _sec("5. General Signs and CT", """### Signs *(DMR p816, p818)*
* Linear radiolucencies, **widest at breaks in the cortex**; altered contour, displaced fragments, separated sutures.
* A fracture may be hidden by small separation, oblique direction or superimposition.
* Torn antral or nasal mucosa gives useful densities. **Facial edema** and old sinus disease mislead.

### CT Is the Method of Choice *(DMR p818)*
Axial and coronal slices without overlap; shows bone, **herniation of orbital fat and muscle**, swelling and the position of fragments; can be made three-dimensional."""),
        _sec("6. Differential Diagnosis", """### Normal Lines in the Maxilla *(TOM p700, DMR p820)*

| Shadow | Clue |
| :--- | :--- |
| **Infraorbital canal** over the lower orbital margin | Margin can be traced as continuous |
| **Suture between malar bone and maxilla**: vertical dark line on the outer antral wall | **White line on each side**; bilateral *(DMR)* |
| **Vascular channels** in the antrum on periapical films | Thin white borders |
| **Lip line** in the upper cuspid region | Retracted lip adds thickness |
| **Intermaxillary suture** in the midline of the palate | Corticated *(DMR)* |"""),
    ], [
        _cmp("Suture versus Fracture (TOM p700, DMR p820)", "Feature|Suture or canal|Fracture", "White borders|Present|Absent", "Sides|Usually both|Often one"),
        _cmp("Plain Films versus CT in Midface Trauma (DMR p816-818)", "Feature|Plain films|CT", "Overlap|Multiple superimposition|None", "Soft tissue|Edema blurs the film|Fat and muscle herniation seen", "Place|First survey|Method of choice"),
    ], "Occipitomental outline with Campbell's four curved lines numbered 1 to 4 and the two antra.", [
        "In what order are midface films read?|0 degree OM, 30 degree OM, true lateral skull, then others [DMR p815]",
        "Who suggested the systematic lines?|McGregor and Campbell, 1950 [DMR p815]",
        "Where does Campbell's line 1 run?|Through the frontomalar sutures [DMR p816]",
        "Where does line 2 run?|Through the inferior margins of the orbits [DMR p816]",
        "Where does line 3 run?|Through the necks of the condyles [DMR p816]",
        "Where does line 4 run?|Along the occlusal surfaces of the teeth [DMR p816]",
        "What is the third step on the 0 degree OM?|Examine the antra for opacity or fluid levels [DMR p817]",
        "What is hard to see on the 30 degree OM?|Zygomaticofrontal sutures [DMR p818]",
        "How is a true lateral skull divided?|Into three reverse-C zones [DMR p819]",
        "Method of choice for maxillary fractures?|CT [DMR p818]",
        "View for the zygomatic arch?|Submentovertex [DMR p826]",
        "How do you know a suture from a fracture?|A white line on each side of the dark line [TOM p700]",
        "What shadow mimics a break in the lower orbital margin?|Infraorbital canal [TOM p700]",
        "Which view shows the nasal bones?|Soft tissue lateral view of the nose [DMR p827]",
        "What does a fluid level in the antrum suggest after trauma?|Hemorrhage into the antrum [DMR p817]"]),

    _topic("lefort1", "Le Fort I Fracture", _LONG, [
        "Horizontal fracture above the nasal floor; the alveolar process and palate float (TOM p696).",
        "Also Guerin, low level or floating fracture (TOM p696).",
        "Mobile maxilla, buccal ecchymosis, infraorbital paresthesia, cracked pot sound (TOM p697).",
        "Both antra cloudy or with fluid levels (TOM p697-698).",
        "Low level: intermaxillary fixation. High level: add craniomaxillary fixation (TOM p698)."
    ], "Hold the upper front teeth and rock the palate while the other hand steadies the nose. If only the palate moves, it is Le Fort I (DMR p820 for holding the teeth; the rest is extra).", [
        _lq([("L", "Describe Le Fort I fracture: course, clinical features, radiology and management."),
             ("S", "(a) Le Fort I fracture; (b) Cracked pot sound; (c) Effect of a high level Le Fort I."),
             ("B", "(1) Guerin fracture; (2) Pterygoid involvement; (3) Associated fractures.")],
            [("Le Fort I", "This is a relatively horizontal fracture in the body of the maxilla that results in the detachment of the alveolar process of the maxilla from the middle face.", "DMR p820")]),
        _sec("2. Course of the Fracture", """### The Line *(TOM p696, DMR p820)*
1. Force on the **lower maxilla**.
2. Horizontal, **above the nasal floor** and the teeth, below the zygomatic process.
3. Backward from the lateral margin of the anterior nasal aperture, below the zygomatic buttress, to the **lower third of the pterygoid lamina**.
4. Also along the lateral wall of the nose and the lower third of the septum, meeting the lateral fracture behind the tuberosity.

* Unilateral or bilateral. A unilateral one must be told from an **alveolar process** fracture, which does not reach the midline *(DMR p820)*.
* The complete form often has a **split palate** *(DMR p821)*.
* Mandibular fractures in **54 percent** and zygomatic in **23 percent** *(DMR p820)*."""),
        _sec("3. Clinical Features", """### Symptoms *(TOM p696-697, DMR p820)*
* Slight swelling of the upper lip.
* The patient keeps the mouth slightly open if the fragment is mobile.
* Infraorbital **paresthesia**; pain over nose and face. DMR adds double vision and bruising about both eyes.

### Signs *(TOM p697, DMR p820-821)*
* **Ecchymosis** in the buccal sulcus beneath the zygomatic arch.
* Disturbed occlusion; mobile tooth-bearing segment; **crepitation**.
* Flat middle of the face; epistaxis.
* **Impacted type:** damaged cusps; **cracked pot** sound on percussion of the upper teeth.

### High Level Fracture *(TOM p697, DMR p821)*
The pterygoid muscles pull the fragment **back and down**. The upper posterior teeth touch first, giving an **open bite, retruded chin and long face**. A low level fracture may not be displaced."""),
        _sec("4. Radiographic Features", """### On the Film *(TOM p697-698, DMR p821)*
* **Views:** PA, lateral skull, Water's; CT.
* Both maxillary sinuses **cloudy**, may show **fluid levels**.
* Lateral view: slight **posterior displacement**, and the line through the pterygoid bones.
* Cervical **intervertebral spaces** can mimic a line on the PA film.
* It **unites rapidly**, so a film taken a few days later may miss it *(DMR p821)*."""),
        _sec("5. Management", """### Fixation *(TOM p698, DMR p821)*
* **Low level:** intermaxillary fixation.
* **High level:** intermaxillary and craniomaxillary fixation."""),
    ], [
        _cmp("Le Fort I versus Alveolar Fracture (DMR p820)", "Feature|Le Fort I (unilateral)|Alveolar process fracture", "Extent|Reaches the midline|Does not reach the midline", "Sinus|Involved|Sometimes", "Pterygoids|Involved|Not involved (extra)"),
        _cmp("Low versus High Level Le Fort I (TOM p697-698)", "Feature|Low|High", "Pterygoid muscles in the fragment|No|Yes", "Displacement|May be none|Back and down", "Bite|Little change|Open bite", "Fixation|Intermaxillary|Intermaxillary and craniomaxillary"),
    ], "Front and side view of the maxilla with a horizontal line above the nasal floor to the lower third of the pterygoid plates.", [
        "Level of a Le Fort I fracture?|Above the level of the nasal floor [TOM p696]",
        "How much of the pterygoid lamina is crossed?|Lower third [TOM p696]",
        "Which force causes it?|Force to the lower maxillary region [DMR p820]",
        "Where is ecchymosis seen?|Buccal sulcus beneath the zygomatic arch [TOM p697]",
        "Why does the patient keep the mouth open?|To accommodate the increased vertical dimension from a mobile fragment [TOM p697]",
        "What is the cracked pot sound?|Distinctive sound on percussing the upper teeth in an impacted fracture [TOM p697]",
        "Which muscles displace a high level fragment?|Pterygoid muscles [TOM p697]",
        "Bite in a high level fracture?|Open bite with retruded chin and long face [TOM p697]",
        "State of the antra?|Cloudy, sometimes with a fluid level [TOM p697]",
        "Which other fractures are found?|Mandible in 54 percent and zygoma in 23 percent [DMR p820]",
        "Why may a late film miss it?|It unites rapidly [DMR p821]",
        "Fixation for the low level type?|Intermaxillary fixation [TOM p698]",
        "Fixation for the high level type?|Intermaxillary and craniomaxillary fixation [TOM p698]"]),

    _topic("lefort2", "Le Fort II Fracture", _LONG, [
        "Pyramidal fracture through nasal bones, lacrimal bones and infraorbital margins (TOM p696).",
        "Divides the pterygoid laminae about halfway up (TOM p696).",
        "Moon face, bilateral circumorbital ecchymosis, dish-face, step at the infraorbital margin (TOM p697).",
        "CSF rhinorrhea: salty taste (TOM p697).",
        "Reduction and intermaxillary fixation, or open reduction with wiring of the rims (TOM p698)."
    ], "Press the bridge of the nose and the palate together. If the whole pyramid moves, it is Le Fort II (TOM p697, DMR p822).", [
        _lq([("L", "Describe Le Fort II fracture: course, clinical features, radiology and management."),
             ("S", "(a) Le Fort II fracture; (b) Circumorbital and subconjunctival ecchymosis; (c) CSF rhinorrhea."),
             ("B", "(1) Moon face; (2) Dish-face deformity; (3) Nerve injured; (4) Test for the mobile pyramid.")],
            [("Le Fort II", "This fracture has a pyramidal appearance on the PA skull radiograph.", "DMR p821")]),
        _sec("2. Course of the Fracture", """### The Line *(TOM p696, DMR p821)*
1. **Violent force** on the central middle third *(DMR)*.
2. From the thin middle area of the **nasal bones**, across the frontal processes of the maxilla, into the medial wall of each orbit.
3. Across the **lacrimal bone** behind the sac, then forward over the **infraorbital margin**, medial to or through the infraorbital foramen.
4. Down and back over the lateral antral wall, below the zygomaticomaxillary suture. DMR: through the sutures, often through the suture or zygoma on one side and around the zygomatic process on the other.
5. Through the **pterygoid laminae, about halfway up**.
6. Freed at the **nasal septum**; may involve the floor of the anterior cranial fossa.

Frontal and ethmoidal sinuses are involved in about **10 percent**, mostly comminuted cases *(DMR p821)*."""),
        _sec("3. Clinical Features: Face and Eyes", """### Face *(TOM p697, DMR p822)*
* Massive edema of the middle third: **moon face**.
* **Dish-face** deformity; the nose and face are lengthened.

### Eyes *(TOM p697, DMR p822)*
* **Bilateral circumorbital ecchymosis** within minutes. The eyelids may have to be pried open.
* **Subconjunctival ecchymosis** in the **inner** quadrant; also the outer quadrant if the zygoma is involved.
* Periorbital hematoma pushes the conjunctiva between the lids.
* **Pupil** may vary in size from peripheral damage to the oculomotor nerve.
* Diplopia; limited movement."""),
        _sec("4. Clinical Features: Nose, Nerve and Mouth", """### Nose and Nerve *(TOM p697, DMR p822)*
* Epistaxis; displaced nose.
* **CSF rhinorrhea**, sometimes noticed as a **salty taste**.
* **Infraorbital nerve:** anesthesia or paresthesia of the cheek.
* **Step** at the infraorbital margin.

### Mouth *(TOM p697, DMR p822)*
* Maxilla set back: front teeth do not meet, with **gagging on the posterior teeth**.
* Mobile upper jaw; hematoma of the palate; **cracked pot** sound.
* **Test:** pressure between the bridge of the nose and the palate moves the pyramid."""),
        _sec("5. Radiographic Features", """### On the Film *(TOM p698, DMR p822)*
* Fractures of the **nasal bones, frontal processes and both infraorbital rims**; separated zygomaticomaxillary sutures.
* Deformed, broken **lateral walls of the antra**; fractures through both pterygoid plates.
* Thick lining and **cloudy antra**; sometimes frontal and ethmoidal sinuses.
* **CT** is required to supplement plain films.

### Differential Diagnosis *(DMR p822-823)*
On Water's view the orbital floor shows two lines: the thick **inferior rim** above and the thin **floor** below. A less distinct floor may mean a **blow-out fracture**. Herniated contents are a useful sign, but are not always present."""),
        _sec("6. Management", """### Steps *(TOM p698, DMR p823)*
* **Reduction** followed by **intermaxillary fixation**, or
* **Open reduction** with interosseous wiring of the infraorbital rims.
* **Antibiotics** *(TOM p698)*."""),
    ], [
        _cmp("Le Fort I versus Le Fort II (TOM p696-697)", "Feature|Le Fort I|Le Fort II", "Shape|Horizontal|Pyramid", "What moves|Palate and teeth|Palate, teeth and nose", "Eyes|Little change|Circumorbital ecchymosis", "Step|None at the orbit|Infraorbital margin"),
        _cmp("Le Fort II versus Zygomatic Fracture: Conjunctival Blood (TOM p697, DMR p825)", "Feature|Le Fort II|Zygomatic complex", "Quadrant|Inner|Outer", "Sides|Both|Usually one"),
    ], "Front view of the skull with a pyramid: nasal bones, lacrimal bones, infraorbital margins and lateral antral walls.", [
        "Shape of a Le Fort II fracture?|Pyramid [TOM p696]",
        "Where does the line begin?|Thin middle area of the nasal bones [TOM p696]",
        "How does it cross the orbital margin?|Slightly medial to or through the infraorbital foramen [TOM p696]",
        "Pterygoid level?|About halfway up [TOM p696]",
        "How soon does circumorbital ecchymosis appear?|Within minutes [TOM p697]",
        "Which quadrant of the conjunctiva is bloodshot?|Inner [TOM p697]",
        "When is the outer quadrant involved too?|When the zygomatic bone is involved [TOM p697]",
        "Cause of moon face?|Massive edema of the middle third [TOM p697]",
        "How may CSF rhinorrhea be noticed?|As a salty taste [TOM p697]",
        "Which nerve gives cheek numbness?|Infraorbital [TOM p697]",
        "Bedside test for the pyramid?|Press between the bridge of the nose and the palate [TOM p697]",
        "How often are the frontal and ethmoidal sinuses involved?|About 10 percent [DMR p821]",
        "Bite in Le Fort II?|Anterior open bite with gagging on the posterior teeth [TOM p697]",
        "Which rims are wired in open reduction?|Infraorbital rims [TOM p698]",
        "Which orbital line is higher on Water's view?|The inferior rim, above the floor [DMR p822]"]),

    _topic("lefort3", "Le Fort III Fracture (Craniofacial Disjunction)", _LONG, [
        "Separates the middle third of the face from the cranium (TOM p696, DMR p823).",
        "Passes the frontonasal suture, ethmoid with cribriform plate, orbit, frontozygomatic suture (TOM p696).",
        "Hooding of the eyes: support of Lockwood's ligament is lost (TOM p697).",
        "Profuse CSF rhinorrhea; lengthened face; whole face moves as one block (TOM p697).",
        "Control bleeding, keep the airway; operate after edema subsides (TOM p698)."
    ], "If the whole face, cheekbones included, moves on the skull and the upper lids hang over dropped eyes, it is Le Fort III (TOM p697).", [
        _lq([("L", "Describe Le Fort III fracture: course, clinical features, radiology and management."),
             ("S", "(a) Le Fort III fracture; (b) Hooding of the eye; (c) Sutures separated in Le Fort III."),
             ("B", "(1) Whitnall's tubercle; (2) Lockwood's ligament; (3) Craniofacial disjunction; (4) Timing of surgery.")],
            [("Le Fort III", "It completely separates the middle third of the facial skeleton from the cranium", "TOM p696")]),
        _sec("2. Course of the Fracture", """### The Line *(TOM p696, DMR p823)*
1. From near the **frontonasal suture**, transversely, parallel with the base of the skull.
2. Through the full depth of the **ethmoid**, including the **cribriform plate**.
3. In the orbit, below the **optic foramen** to the back of the **inferior orbital fissure**.
4. Then two ways: **backward** across the pterygomaxillary fissure to the **root of the pterygoid laminae**; **laterally** across the lateral orbital wall, parting the zygomatic from the frontal bone.

* If the maxilla is freely movable, the **zygomaticotemporal suture** must also be broken *(DMR p823)*.
* Usually with multiple maxillary fractures; the **mandible** in more than **50 percent** *(DMR p823)*. Very unusual in isolation *(TOM p697)*."""),
        _sec("3. Clinical Features", """### Compared With Le Fort II, More Severe *(TOM p697, DMR p823-824)*
* Massive edema; bleeding into the periorbital tissues and **all quadrants** of the conjunctiva *(DMR)*.
* Tenderness and separation at the **frontozygomatic sutures**; long face.
* Face tilted to the side **opposite** the force; whole face may move as a **single block**.
* Flattening and step at the infraorbital margin. **Dish-face** *(DMR p824)*.
* Nose long and blocked with clot. **CSF rhinorrhea** more profuse than in Le Fort II.

### Hooding of the Eye *(TOM p697, DMR p824)*
1. The fracture passes above **Whitnall's tubercle**.
2. **Lockwood's suspensory ligament** no longer supports the globe.
3. The eye drops and the upper lid follows it: unilateral or bilateral **hooding**.

### Mouth *(TOM p697, DMR p824)*
Occlusal plane drops: **anterior open bite** with **gagging** in the molar area. The molars cannot be separated even with the mandible wide open *(DMR)*."""),
        _sec("4. Radiographic Features", """### On the Film *(TOM p698, DMR p824)*
* **Hazy** from soft tissue swelling. Plain films alone are not enough; **CT** with the clinical findings is very important.
* **Separated sutures:** nasofrontal, maxillofrontal, zygomaticofrontal and zygomaticotemporal.
* Radiolucent lines in the nasal bones, frontal processes, **both orbital floors** and pterygoid plates.
* **Ethmoid and sphenoid** sinuses cloudy; the frontal often; the maxillary if its walls are broken."""),
        _sec("5. Management", """### Steps *(TOM p698, DMR p825)*
1. **Control hemorrhage** and **maintain the airway**.
2. **Delay surgery** until the edema subsides.
3. **External immobilization**."""),
    ], [
        _cmp("Le Fort II versus Le Fort III (TOM p696-697)", "Feature|Le Fort II|Le Fort III", "Zygoma|Stays with the skull|Moves with the face", "Suture tender|Zygomaticomaxillary step|Frontozygomatic", "Hooding|No|Yes", "CSF|Sometimes|Profuse", "Pterygoid level|Halfway|Root"),
        _cmp("Sinuses Clouded (TOM p698, DMR p824)", "Fracture|Sinuses", "Le Fort I|Maxillary", "Le Fort II|Maxillary; frontal and ethmoidal in some", "Le Fort III|Ethmoid and sphenoid; frontal and maxillary often"),
    ], "Front view of the skull with a line through the nasofrontal and frontozygomatic sutures, and an eye that has dropped with a hooded lid.", [
        "What does Le Fort III separate?|The middle third of the facial skeleton from the cranium [TOM p696]",
        "Another name for it?|Craniofacial disjunction [DMR p823]",
        "Which plate of the ethmoid is involved?|Cribriform plate [TOM p696]",
        "Pterygoid level?|Root of the pterygoid laminae [TOM p696]",
        "Which suture is tender and separated?|Frontozygomatic [TOM p697]",
        "Explain hooding of the eye.|The line passes above Whitnall's tubercle, Lockwood's ligament loses support, the globe drops and the lid follows [TOM p697]",
        "How does CSF rhinorrhea compare with Le Fort II?|It is more profuse [TOM p697]",
        "Which way is the face tilted?|Opposite to the direction of the force [TOM p697]",
        "Which conjunctival quadrants bleed?|All quadrants [DMR p824]",
        "How often is the mandible also fractured?|In more than 50 percent [DMR p823]",
        "Four sutures separated on film?|Nasofrontal, maxillofrontal, zygomaticofrontal and zygomaticotemporal [DMR p824]",
        "Which sinuses are cloudy?|Ethmoid and sphenoid [TOM p698]",
        "When is surgery done?|After the edema subsides [TOM p698]",
        "Type of immobilization?|External [TOM p698]"]),

    _topic("zmc", "Zygomaticomaxillary Complex Fracture", _LONG, [
        "Causes: altercations, falls, motor vehicle accidents, sports (TOM p698).",
        "Five classes, from undisplaced (I) to arch alone (V) (TOM p698).",
        "Flat cheek, subconjunctival hemorrhage, step at the orbital rim, limited opening (TOM p698).",
        "Submentovertex for the arch; Water's for zygoma and sinus; CT is the standard (TOM p698).",
        "No treatment if displacement is minimal; otherwise three-point reduction (TOM p698-699)."
    ], "Look from above the patient's head: a flat cheek is easy to miss from the front, and edema hides it within an hour (DMR p825 for the edema; the view from above is extra).", [
        _lq([("L", "Discuss zygomaticomaxillary complex fracture: classification, clinical features, radiology and management."),
             ("S", "(a) Zygomatic maxillary complex fracture (TB); (b) Zygomatic arch fracture; (c) Indications for open reduction."),
             ("B", "(1) Best view for the arch; (2) Weakest point of the arch; (3) Cause of limited opening; (4) Three-point reduction.")],
            [("Zygomatic complex fractures", "in which the zygomatic bone is separated from its frontal, maxillary and temporal connections.", "DMR p825"),
             ("Zygomatic arch fractures", "in which just the arch is fractured.", "DMR p825")], _BOOK),
        _sec("2. Causes and Mechanism", """### Who and How *(TOM p698, DMR p825)*
* Interpersonal altercations, falls, motor vehicle accidents and sports. **25 percent** have other facial fractures.
* Bilateral fractures go with **Le Fort II and III**.
* **Arch:** blow to the side of the face. **Temporalis** above and **masseter** below keep it from moving up or down, so it goes **inward**.
* It may break at the **center** (V-shaped) or near the zygomatic process of the maxilla. The weakest point is about **1 cm behind the zygomaticotemporal suture**.
* The complex usually breaks in the thin **lateral wall of the antrum**, medial to the zygomaticomaxillary suture, not through it."""),
        _sec("3. Classification", """### Five Classes *(TOM p698)*

| Class | Fracture |
| :---: | :--- |
| **I** | Minimum or no displacement |
| **II** | Displaced. **Type A:** rotation around a **vertical** axis, with inversion or eversion of the orbital ring. **Type B:** rotation around a **longitudinal** axis, with medial or lateral displacement of the frontal process |
| **III** | **En bloc** displacement: medial, inferior or lateral |
| **IV** | **Comminution** |
| **V** | Zygomatic **arch alone** |"""),
        _sec("4. Clinical Features", """### Face and Eye *(TOM p698, DMR p825)*
* **Flat cheek**, swelling; dimple over the arch *(DMR)*; fullness of the lower cheek.
* Periorbital hematoma; **subconjunctival hemorrhage**, near the outer canthus *(DMR)*.
* Limited eye movement, **diplopia**, enophthalmos, lowered pupil level. Diplopia suggests injury to the orbital floor *(DMR)*.
* **Step** at the infraorbital margin; separated, tender frontozygomatic suture.

### Nerve, Nose and Jaw *(TOM p698, DMR p825)*
* **Numbness** of the cheek, temple, upper teeth and gingiva.
* Unilateral **epistaxis** for a short time.
* **Limited jaw movement:** the displaced bone presses on the **coronoid process**.
* Ecchymosis and tenderness over the zygomatic buttress inside the mouth; gagging on the injured side.

**Timing:** edema hides the signs within an hour and may last nearly a week *(DMR p825)*."""),
        _sec("5. Radiographic Features", """### Views *(TOM p698, DMR p826)*
* **Submentovertex:** zygomatic arch.
* **Water's (occipitomental):** whole zygoma and maxillary sinus. Towne's and AP also help.
* **CT:** the standard for diagnosis; helps plan treatment.

### Signs *(DMR p825-826)*
* A depressed arch usually shows **three** fracture sites *(p825, figure)*.
* Opaque sinus or **fluid level** from bleeding.
* The film may be the only guide when edema hides the signs.

**Mimic:** the **zygomaticotemporal suture** on panoramic views, a radiolucent line even with a break in the lower border. It is normal *(DMR p826)*."""),
        _sec("6. Management", """### When and How *(TOM p698-699, DMR p826)*
* **No treatment:** minimal displacement, no cosmetic deformity and normal eye movement.
* **Reduction:** intraoral or extraoral approach. **Three-point reduction** aligns the pyramid-shaped fragment, with adequate fixation.
* **Open reduction** for: orbital deformity with ocular disturbance, diplopia, facial asymmetry, multiple fragments and trismus."""),
    ], [
        _cmp("Arch versus Complex Fracture (DMR p825)", "Feature|Arch|Complex", "Separated from|Only the arch breaks|Frontal, maxillary and temporal bones", "Eye signs|None (extra)|Diplopia, lowered pupil", "Best view|Submentovertex|Water's and CT", "Jaw opening|Limited|Limited"),
        _cmp("Zygomatic versus Le Fort II Fracture (TOM p697-698)", "Feature|Zygomatic complex|Le Fort II", "Sides|Usually one|Both", "Occlusion|Mostly normal; possible gagging|Deranged", "Upper jaw|Firm (extra)|Mobile"),
    ], "Zygoma with three fracture points: frontozygomatic, infraorbital rim and arch, with the coronoid trapped under the arch.", [
        "Name three causes of ZMC fracture.|Interpersonal altercations, falls and motor vehicle accidents [TOM p698]",
        "How many patients have other facial fractures?|25 percent [TOM p698]",
        "Class I?|Minimum or no displacement [TOM p698]",
        "Class II type A?|Rotation around a vertical axis [TOM p698]",
        "Class II type B?|Rotation around a longitudinal axis [TOM p698]",
        "Class III?|En bloc displacement [TOM p698]",
        "Class V?|Zygomatic arch alone [TOM p698]",
        "Weakest point of the arch?|About 1 cm posterior to the zygomaticotemporal suture [DMR p825]",
        "Why is the arch rarely displaced up or down?|It is supported by temporalis above and masseter below [DMR p825]",
        "Why is jaw movement limited?|The displaced zygoma impinges on the coronoid process [DMR p825]",
        "Where is conjunctival blood in this fracture?|Near the outer canthus [DMR p825]",
        "Best plain view for the arch?|Submentovertex [TOM p698]",
        "Standard imaging for diagnosis?|CT [TOM p698]",
        "What is three-point reduction for?|Proper alignment of the pyramid-shaped malar fragment in all planes [TOM p698]",
        "Give three indications for open reduction.|Diplopia, facial asymmetry and trismus [TOM p699]",
        "Which suture mimics an arch fracture on the panoramic film?|Zygomaticotemporal suture [DMR p826]"]),

    _topic("nasoethmoidal", "Nasoethmoidal Injuries, Orbital Blow-out and Associated Skull Injuries", _LONG, [
        "The interorbital space lies between the medial walls of the orbits; fractures here are comminuted (TOM p700).",
        "Isolated or combined with midface fractures; bilateral or unilateral (TOM p700).",
        "Traumatic telecanthus, nasal deformity and CSF rhinorrhea (TOM p700).",
        "Open reduction with wires or microplates gives better results than closed (TOM p700).",
        "Blow-out: rim intact, thin floor breaks, hanging drop in the antrum (DMR p840)."
    ], "A flat nose with eyes set too far apart after a blow is a nasoethmoidal fracture. Suspect a CSF leak every time (TOM p700).", [
        _lq([("L", "Describe nasoethmoidal injuries: classification, clinical features and management."),
             ("S", "(a) Nasoethmoidal injury; (b) Traumatic telecanthus; (c) Orbital blow-out fracture; (d) Imaging of skull and cervical spine injuries."),
             ("B", "(1) Interorbital space; (2) Vessel that bleeds; (3) Hanging drop; (4) View for the odontoid peg.")]),
        _sec("2. Nasoethmoidal Injury: Classification", """### Four Patterns *(TOM p700)*

| | Bilateral | Unilateral |
| :--- | :--- | :--- |
| **Isolated** | Direct blow over the nasal bridge. Base of the nose driven back into the interorbital space, tip upturned, deep crease and often torn skin at the base. **Always suspect CSF rhinorrhea** | Side of the nose depressed over a fractured ethmoid |
| **Combined with midface fractures** | With **Le Fort II and III**: traumatic telecanthus and a long midface | With severe comminution of the orbit and zygoma: the **medial canthal ligament** shifts and the eye moves down and laterally |"""),
        _sec("3. Nasoethmoidal Injury: Features and Management", """### Clinical *(TOM p700)*
Frontal bone depression, nasal deformity, **traumatic telecanthus**, CSF rhinorrhea, diplopia, and hemorrhage from the anterior or posterior branches of the **ethmoidal artery**.

### Views *(DMR p827)*
True lateral skull, 0 and 30 degree OM, soft tissue lateral of the nose, PA 25 degrees and CT.

### Management *(TOM p700)*
* **Closed reduction** with transnasal wires and compression plates is often unsatisfactory.
* **Open reduction** under direct vision, especially early, gives better results.
* Reattach the nasal bridge to the frontal bone. **Keep all fragments**, align them, and wire or fix with **microplates**."""),
        _sec("4. Orbital Blow-out Fracture", """### DMR Chapter 33 *(DMR p840)*
* Direct blow to the globe; the **orbital rim stays intact**.
* Force goes **down or medially**; the thin floor breaks and contents herniate into the antrum.
* Hard to see on plain films, so **CT** or tomography.
* **Hanging drop** in the antrum on coronal CT (figure).

Signs, trapped muscle and mimics are in the topic on sinus contusion and blow-out fracture (TOM Ch 24)."""),
        _sec("5. Associated Skull, Spine and Brain Injuries", """### DMR Table Printed as 31.8 *(DMR p840)*

| Site | Views |
| :--- | :--- |
| **Skull vault** | PA skull (frontal bones); true lateral skull (sides: parietal, frontal, squamous temporal, greater wings of sphenoid); AP or **Towne's** (occipital); tangential views (depressed fractures) |
| **Cranial base** | True lateral skull (brow-up), tomography, submentovertex, CT with or without 3-D |
| **Cervical spine** | True lateral and AP of the neck; AP with the **mouth open** for the odontoid peg; tomography; CT |
| **Intracranial injuries** | **CT, MRI** |"""),
    ], [
        _cmp("Isolated versus Combined Nasoethmoidal Injury (TOM p700)", "Feature|Isolated|Combined", "Other fractures|None|Le Fort II and III, or orbit and zygoma", "Face length|Not stated|Long midface", "Canthus|Not stated|Displaced, telecanthus"),
        _cmp("Closed versus Open Reduction (TOM p700)", "Feature|Closed|Open", "Method|Transnasal wires, compression plates|Direct vision, wires, microplates", "Result|Often unsatisfactory|Better, especially early"),
    ], "Front view with the nose driven back between the orbits, widened canthal distance and the canthal ligament, beside an open reduction with microplates.", [
        "What lies behind the nasoethmoidal area?|The interorbital space [TOM p700]",
        "What kind of fractures occur here?|Invariably comminuted [TOM p700]",
        "What happens to the nose in the isolated bilateral type?|The base is driven backward and the tip is upturned [TOM p700]",
        "What must always be suspected?|CSF rhinorrhea [TOM p700]",
        "What is traumatic telecanthus due to here?|Nasoethmoid fracture combined with Le Fort II and III [TOM p700]",
        "Which ligament is displaced in the unilateral combined type?|Medial canthal ligament [TOM p700]",
        "Which artery bleeds?|Anterior or posterior branches of the ethmoidal artery [TOM p700]",
        "Which reduction is preferred?|Open reduction, especially early [TOM p700]",
        "What is done with small bone fragments?|All are preserved, aligned and wired or plated [TOM p700]",
        "State of the orbital rim in blow-out fracture?|Intact [DMR p840]",
        "In which directions is the force transmitted?|Downward or medially [DMR p840]",
        "View for the odontoid peg?|AP with the mouth open [DMR p840]",
        "View for the occipital bone?|AP skull or Towne's [DMR p840]",
        "Imaging for intracranial injury?|CT and MRI [DMR p840]"]),

    _topic("fracture_healing", "Healing of Fractures: Monitoring and Complications", _LONG, [
        "The line widens about 2 weeks after reduction as the ends are resorbed (DMR p841).",
        "Remineralization shows at 5 to 6 weeks; full remodeling takes months (DMR p841).",
        "Callus is rare in healing jaw fractures (DMR p841).",
        "Non-union: rounded, sclerosed ends called eburnation (TOM p700).",
        "Causes: infection, poor immobilization, poor apposition (TOM p700)."
    ], "A fracture line that looks wider at two weeks is normal healing. A wide line with smooth white ends months later is non-union (TOM p700, DMR p841).", [
        _lq([("L", "Describe the radiographic changes in a healing jaw fracture and the complications of healing."),
             ("S", "(a) Non-union; (b) Fibrous union; (c) Radiographic monitoring of fracture healing."),
             ("B", "(1) Eburnation; (2) Pseudoarthrosis; (3) Time of remineralization; (4) Callus in jaw fractures.")],
            [("Non-union", "It results when callus of osteogenic tissue, over each of the two fragments, fails to meet and fuse or when endosteal formation of bone is inadequate.", "TOM p700"),
             ("Fibrous union", "It occurs as a result of lack of immobilization of the damaged bone.", "TOM p700")]),
        _sec("2. Why and What to Monitor", """### Purpose *(DMR p840-841)*
To check the reduction and the continued immobilization during repair. Look at:
* **Alignment** of the cortical plates.
* **Remodeling and remineralization** of the site."""),
        _sec("3. Normal Healing on the Film", """### Timeline *(DMR p841)*

| Time | Film |
| :--- | :--- |
| **About 2 weeks** | Fracture line **wider**, from resorption of the ends and small sequestrated fragments |
| **5 to 6 weeks** | **Remineralization** appears |
| **Several months** | Complete remodeling; line disappears |
| **Years** | A line may persist although the patient has recovered |

**Callus is rare** in the jaws, unlike long bones."""),
        _sec("4. Complications in TOM", """### Three *(TOM p700)*
1. **Non-union:** callus fails to meet and fuse, or endosteal bone is inadequate. Causes: **infection, inadequate immobilization, unsatisfactory apposition**. Film: rounding and sclerosis of the ends (**eburnation**). Common in the **elderly**.
2. **Fibrous union:** lack of immobilization. Ends are joined by fibrous tissue that does not ossify; may give a **pseudoarthrosis**.
3. **Lack of calcification:** dietary deficiency or mineral imbalance."""),
        _sec("5. Complications in DMR", """### On the Film *(DMR p841)*
* **Malalignment** of segments.
* **Inflammatory lesions** from nonvital teeth near or in the line.
* **Non-union:** increased width of the line; **cortication** and rounding of the fractured surfaces.
* **Osteomyelitis:** sclerosis of surrounding bone, inflammatory periosteal new bone and sequestra."""),
    ], [
        _cmp("Normal Widening versus Non-union (TOM p700, DMR p841)", "Feature|Normal healing|Non-union", "Time|About 2 weeks|Late", "Ends|Irregular (extra)|Rounded, sclerosed", "Later films|Fills in|Stays wide"),
        _cmp("Non-union versus Fibrous Union (TOM p700)", "Feature|Non-union|Fibrous union", "Between the ends|No bony bridge|Fibrous tissue", "Main cause|Infection, poor immobilization or apposition|Lack of immobilization", "Result|Eburnation|Pseudoarthrosis"),
    ], "Four stages of a jaw fracture: fresh, wider at 2 weeks, filling at 5 to 6 weeks, remodeled; and non-union with rounded white ends.", [
        "What happens to the line 2 weeks after reduction?|It becomes wider [DMR p841]",
        "Why does it widen?|Resorption of the fractured ends and small sequestrated fragments [DMR p841]",
        "When is remineralization seen?|5 to 6 weeks after treatment [DMR p841]",
        "Is callus common in jaw fractures?|No, it is rare [DMR p841]",
        "How long does complete remodeling take?|Several months [DMR p841]",
        "Can a line persist in a healed fracture?|Yes, for years [DMR p841]",
        "Define non-union.|Callus over the two fragments fails to meet and fuse, or endosteal bone is inadequate [TOM p700]",
        "Three causes of non-union?|Infection, inadequate immobilization and unsatisfactory apposition [TOM p700]",
        "What is eburnation?|Rounding off and sclerosis of the bone ends [TOM p700]",
        "In whom is non-union common?|Elderly patients [TOM p700]",
        "What may fibrous union produce?|Pseudoarthrosis [TOM p700]",
        "Cause of lack of calcification?|Dietary deficiency or mineral imbalance [TOM p700]",
        "Film signs of osteomyelitis at the site?|Sclerosis, periosteal new bone and sequestra [DMR p841]"]),

    _topic("dry_socket", "Dry Socket and Fibrous Healing of an Extraction Wound", _LONG, [
        "Dry socket: focal osteomyelitis in which the clot has disintegrated or is lost (TOM p700).",
        "Also alveolitis sicca dolorosa, alveolalgia, postoperative osteitis (TOM p700).",
        "Commonest complication of extraction healing; first few days; mandibular third molars (TOM p700-701).",
        "Very painful, foul odor, no suppuration (TOM p701).",
        "Treat with an obtundent pack such as zinc oxide eugenol on iodoform gauze (TOM p701)."
    ], "Pain that starts a few days after extraction with bare bone and a bad smell but no pus is dry socket. Dress it; do not wait for pus (TOM p701; the advice is extra).", [
        _lq([("L", "Discuss the complications of healing of an extraction wound with special reference to dry socket."),
             ("S", "(a) Dry socket (TB); (b) Prevention of dry socket; (c) Fibrous healing of an extraction wound; (d) Myospherulosis."),
             ("B", "(1) Other names of dry socket; (2) Tetracycline in the socket; (3) Why it is called dry; (4) Pack used.")],
            [("Dry socket", "It is basically focal osteomyelitis in which blood clot has disintegrated or is lost.", "TOM p700"),
             ("Fibrous healing", "It is an uncommon complication following a difficult, complicated or surgical extraction of tooth.", "TOM p701")], _BOOK),
        _sec("2. Dry Socket: Names and Etiology", """### Names *(TOM p700)*
**Alveolitis sicca dolorosa**, alveolalgia (printed "alveolagia") and **postoperative osteitis**. It is called dry because bare bone shows after the clot is lost.

### Causes *(TOM p700)*
1. **Difficult or traumatic extraction**, usually impacted **mandibular third molars**.
2. **Dislodgement and disintegration of the clot**, then infection of the bone."""),
        _sec("3. Dry Socket: Clinical Features", """### Features *(TOM p701)*
* **Most common** complication in healing of an extraction wound; arises within the **first few days**.
* **Extremely painful**, **foul odor**, **no suppuration**.
* Exposed bone is **necrotic**; sequestration is common.
* Healing is extremely slow."""),
        _sec("4. Dry Socket: Prevention", """### What Has Been Tried *(TOM p701)*

| Measure | Result |
| :--- | :--- |
| **Sulfanilamide, sulfathiazole cones** (dog sockets) | Prevent dry socket but retard and break down the clot and delay epithelium |
| **Oxidized cellulose** (printed "oxidase cellulose"), for hemostasis | Retards healing like the sulfonamides |
| **Sulfathiazole in 60 percent glycerin** | Lowers the frequency |
| **Aureomycin** | Less decomposition of the clot; less pain and swelling after one week |
| **Tetracycline hydrochloride tablet** in the socket | Reduces dry socket to **0.78 percent** |
| **Trypsin** | Digests necrotic tissue; restrains bacteria |
| **Phenolated antiseptic mouth rinse** | Used before extraction |
| **Little trauma** | Helps normal healing |

### Myospherulosis *(TOM p701)*
* Complication of an extraction or soft tissue wound filled with **antibiotic ointment in a petroleum base**.
* Clear spaces in the healing area with **altered erythrocytes** seen as single or clustered **spherules**, once mistaken for large microorganisms."""),
        _sec("5. Dry Socket: Management", """### Pack *(TOM p701)*
* Insert a packing material that contains an **obtundent**.
* **Iodoform gauze with zinc oxide and eugenol** (printed "Idoform")."""),
        _sec("6. Fibrous Healing of an Extraction Wound", """### Features *(TOM p701)*
* **Uncommon**; after a difficult, complicated or surgical extraction.
* Most frequent when **both lingual and labial cortical plates are lost** with the periosteum.
* **Asymptomatic**; found on a radiograph as a **well circumscribed radiolucent area** at the extraction site.
* **Management:** excision, to establish the diagnosis and produce normal healing with bony repair."""),
    ], [
        _cmp("Dry Socket versus Acute Infected Socket (TOM p701; third column extra)", "Feature|Dry socket|Infected socket", "Clot|Lost|Present, infected", "Pus|None|Present", "Swelling, fever|Not stated|Common", "Pain|Extreme|Moderate to severe"),
        _cmp("Dry Socket versus Fibrous Healing (TOM p700-701)", "Feature|Dry socket|Fibrous healing", "Time|First few days|Found late", "Symptoms|Extreme pain, odor|None", "Cause|Loss of clot|Loss of both plates and periosteum", "Treatment|Obtundent pack|Excision"),
    ], "Two sockets: one filled with clot, one empty with bare bone, then packed with zinc oxide eugenol gauze.", [
        "What is a dry socket basically?|Focal osteomyelitis in which the clot has disintegrated or is lost [TOM p700]",
        "Give two other names.|Alveolitis sicca dolorosa and postoperative osteitis [TOM p700]",
        "Why is it called dry?|The socket looks dry because bone is exposed after the clot is lost [TOM p700]",
        "After which extraction is it usual?|Impacted mandibular third molar [TOM p700]",
        "When does it arise?|Within the first few days after extraction [TOM p701]",
        "Is there suppuration?|No [TOM p701]",
        "What happens to the exposed bone?|It is necrotic and fragments often sequestrate [TOM p701]",
        "To what figure does socket tetracycline reduce it?|0.78 percent [TOM p701]",
        "Effect of sulfathiazole cones in the dog socket?|They prevent dry socket but retard clotting and epithelialization [TOM p701]",
        "Role of trypsin?|Digests necrotic tissue and debris and restrains bacterial growth [TOM p701]",
        "What causes myospherulosis?|Antibiotic ointment with a petroleum base placed in a wound [TOM p701]",
        "What are the spherules?|Altered erythrocytes [TOM p701]",
        "Pack used for dry socket?|Iodoform gauze with zinc oxide and eugenol [TOM p701]",
        "When does a socket heal with fibrous tissue?|When both cortical plates and the periosteum are lost [TOM p701]",
        "Film appearance of fibrous healing?|Well circumscribed radiolucency at the extraction site [TOM p701]",
        "Treatment of fibrous healing?|Excision [TOM p701]"]),
]
