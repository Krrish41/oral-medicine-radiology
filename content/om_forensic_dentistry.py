# -*- coding: utf-8 -*-
"""
TOM Reference Chapter 48 (Forensic Dentistry, PDF p1018-1026) merged with
DMR Reference Chapter 37 (Role of Dental Radiology in Forensic Odontology, PDF p945-979).
Every fact carries its acronym and PDF page. Tables 37.1, 37.7, 37.9, 37.11 were read as page images.
The multiple choice questions (TOM p1026) are not reproduced.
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


_CAT = "Oral Medicine: Miscellaneous"
_PRED = "### Likely Questions (Predicted - No Past University Papers in Workspace)"
_BOOK = "### Likely Questions (The Textbook's Own Questions, TOM p1026, Marked TB; Others Predicted)"
_VIEW = "View the vector diagram in the **Diagrams & Spotters** tab."
_KIND = {"L": "Long Essay (15 Marks)", "S": "Short Notes (5 Marks each)", "B": "Brief Answers (2 Marks each)"}


def _lq(asked, defs=()):
    """First section: likely questions, then exact definitions as (name, quote, reference)."""
    head = _BOOK if any("(TB" in t for _, t in asked) else _PRED
    s = head + "\n" + "\n".join(f"* **{_KIND[k]}:** {t}" for k, t in asked)
    if defs:
        s += "\n\n### Say It Word for Word\n" + "\n".join(f'* **{n}:** "{q}" *({r})*' for n, q, r in defs)
    return _sec("Likely Exam Questions & Definitions", s)


def _topic(tid, title, badge, points, pearl, sections, comparisons, must_draw, viva):
    sections[-1]["content"] += f"\n\n**Must-draw:** {must_draw} " + _VIEW
    words = sum(len(s["content"].split()) for s in sections)
    return {
        "id": "om_m48_" + tid, "title": title, "badge": badge, "category": _CAT,
        "reading_time": f"{max(5, round(words / 90))} min read",
        "key_points": points, "clinical_pearl": pearl,
        "sections": [_sec(f"{i}. {s['title']}", s["content"]) for i, s in enumerate(sections, 1)],
        "comparisons": comparisons, "must_draw": must_draw, "viva_questions": _vq(*viva),
    }


_LONG, _SHORT = "15-Mark Essay Model", "Short Essay Model"

CHAPTERS = [

    _topic("scope", "Forensic Odontology: Definition, Scope and Records", _LONG, [
        "Dental science applied to law and justice (TOM p1018).",
        "Teeth outlast all other tissues; enamel is the hardest (TOM p1018).",
        "Two principles: comparison and exclusion (TOM p1018).",
        "Three kinds of identification: comparative, reconstructive, DNA (DMR p946).",
        "Keep records at least 7 to 10 years (TOM p1019)."
    ], "Never erase a record: draw one line through the mistake so it can still be read (TOM p1018).", [
        _lq([("L", "Define forensic odontology. Describe its scope and the methods of dental identification."), ("S", "(a) Scope of forensic odontology; (b) Management of dental records; (c) Methods of identification; (d) History of forensic odontology."), ("B", "(1) Origin of the word forensic; (2) First reported case; (3) Correcting a dental record; (4) Period of storage; (5) Principles of dental identification.")],
            [("Forensic odontology", "Forensic odontology may be defined as the application of dental science to the administration of the law and the furtherance of justice.", "TOM p1018"),
             ("Forensic odontology (DMR)", "the positive identification of the living or deceased persons using the unique traits and characteristics of teeth and jaws", "DMR p945"),
             ("Forensic science", "Forensic science refers to areas of endeavor that can be used in a judicial setting and accepted by court and the general scientific community to separate truth from untruth.", "DMR p945")]),
        _sec("History", """### Word and Cases *(DMR p945)*
* Latin **forensis**, public.
* **49 A.D.:** Lollia Paulina, known by her distinctive teeth (Agrippina's soldiers).
* **1193:** Raja Jai Chandra Rathore of Kannauj (printed Chai Chandra, Cannoy), known by a false anterior tooth.

**Branches of forensic medicine:** criminalistics, engineering, jurisprudence, odontology, pathology and biology, psychiatry, questioned documents, toxicology, physical anthropology."""),
        _sec("Scope", """### Two Books Compared

| TOM *(p1018)* | DMR *(p945)* |
| :--- | :--- |
| Record preparation and evidence | Identification: of unknown, or confirming |
| Identification, single or mass disaster | Role in mass disasters |
| Age assessment | Age estimation; sex; blood group |
| Bite marks | Bite marks |
| Human abuse: domestic, child | Domestic violence, abuse, neglect |
| Lip prints | Lip prints |
| Legal aspect of dental trauma | Recent: DNA typing, computer identification, digital bite analysis, digital autopsy |

### Findings That Help *(DMR p945-946)*
Age, sex, race, blood group, genetic findings; **occupational and prosthetic marks**, habits; occlusion, jaw deformity, dental pathology, **dental treatment**; radiology, microscopy, holography."""),
        _sec("Three Methods of Identification", """### Methods *(DMR p946)*
1. **Comparative:** ante- against postmortem records: radiographs, photographs, odontogram, casts, appliances, dentures, mouth guards. Give the **originals**; poor records fail.
2. **Reconstructive postmortem profiling:** no suspect; age, sex and race narrow the search.
3. **DNA profiling** of oral tissue, when no dental records exist.

**Principles** *(TOM p1018)*: **comparison** when the records of the supposed person exist; **exclusion** when those of others exist. Without records relatives are asked: often unreliable."""),
        _sec("Record Management", """### The Record Is a Legal Document *(TOM p1018-1019)*
* **Contents:** subjective and objective findings, pathology report, radiographs, photographs, treatment plan, progress notes; letters of reference, **consent**, insurance, finance; summaries of phone calls.
* **Sign it.** Do not erase; **cross with a line**, still readable.
* Electronic records are easy to share.
* **7 to 10 years** at least; children until they reach maturity."""),
        _sec("Viva Pearls & Must-Draw", """* **Exclusion is easier than proof**, also for bite marks *(TOM p1021)*."""),
    ], [
        _cmp("Comparative versus Reconstructive Identification (DMR p946)", "Point|Comparative|Reconstructive", "Suspected identity|Yes|No", "Needs|Antemortem records|Age, sex, race clues", "Result|Confirms|Narrows the search"),
        _cmp("Comparison versus Exclusion (TOM p1018)", "Point|Comparison|Exclusion", "Records of|The proposed deceased|Other persons"),
    ], "Hub with forensic odontology in the centre and seven spokes: records, identification, age, sex, bite marks, lip prints, abuse.", [
        "Define forensic odontology.|Application of dental science to the administration of law and justice [TOM p1018]", "Origin of the word forensic?|Latin forensis, public [DMR p945]", "Earliest reported case?|Lollia Paulina, 49 A.D. [DMR p945]", "Early Indian case?|A king killed in 1193, known by his false anterior tooth [DMR p945]", "Two principles of dental identification?|Comparison and exclusion [TOM p1018]", "Three methods of identification?|Comparative, reconstructive and DNA profiling [DMR p946]", "Hardest substance in the body?|Enamel [TOM p1018]", "How is an error in a record corrected?|A line is drawn through it, never erased [TOM p1018]", "How long are records kept?|7 to 10 years at least [TOM p1019]", "How long are a child's records kept?|Until the age of maturity [TOM p1019]", "Three antemortem records besides radiographs?|Study casts, photographs and odontograms [DMR p946]", "When is DNA profiling chosen?|When dental records are not available [DMR p946]", "What is stored by holography?|Individual tooth prints [DMR p946]"]),

    _topic("identification", "Identification from Teeth", _LONG, [
        "32 teeth with 5 surfaces: no two sets are alike (TOM p1019).",
        "Teeth resist decay, fire and acid (TOM p1019).",
        "Look for faulty development, alignment, stains, wear, missing teeth (TOM p1019).",
        "Clean socket with no clot: tooth lost after death (TOM p1019).",
        "Two examiners: one examines, one records (TOM p1020)."
    ], "Look into the socket: clot means life, a clean socket with sharp edge means loss after death (TOM p1019).", [
        _lq([("L", "Describe the role of teeth in establishing identity and the procedure of dental identification."), ("S", "(a) Antemortem and postmortem tooth loss; (b) Occupational and habit marks on teeth; (c) Problems in dental identification; (d) Identification of edentulous bodies."), ("B", "(1) Socket healing at 14 days; (2) Copper line; (3) Hutchinson's teeth; (4) Effect of fire on teeth; (5) Denture marking.")],
            [("Overbite (as printed)", "when there is protrusion of upper incisors resulting in overlap of lateral incisors the bite pattern is known as overbite and the reverse pattern is known as crossbite", "TOM p1019")]),
        _sec("Why Teeth", """### Three Reasons *(TOM p1019)*
1. **Resistant** to decomposition, heat, force; acrylic dentures resist acids too. Sheltered in the mouth.
2. **Individual:** size, shape, position, spacing, restorations.
3. **Antemortem records** and radiographs exist.

**Record should show:** number and place of teeth present and lost; arrangement, irregularity, erosion, caries, fillings, bridges, crowns, dentures; shape of the edentulous arch."""),
        _sec("Identifying Features", """### Five Features *(TOM p1019)*

| Feature | Examples |
| :--- | :--- |
| **Faulty development** | Small, large, notched. **Hutchinson's teeth** of congenital syphilis: small, spaced, notched central incisors, narrow edge, **screwdriver** |
| **Faulty alignment** | Spacing, overriding, overbite, crossbite |
| **Stains** | **Pan, tobacco:** dark brown or black. **Cigarette:** back of incisors. **Fluorosis:** chalky white, yellow-brown |
| **Gum signs** | **Copper green; mercury and lead blue-black** line (poisoning). **Phenytoin** hyperplasia: epilepsy |
| **Local wear** | **Pipe:** incisors or angle. **Notch:** tailor, hairdresser, cobbler |
| **Missing teeth** | See the socket |

DMR adds upholsterers and shoemakers who hold nails or pins; tobacco stain *(DMR p970)*."""),
        _sec("Reading the Socket", """### Time Since Tooth Loss *(TOM p1019)*

| Time | Socket |
| :--- | :--- |
| **24 hours to 2 or 3 days** | Bleeding stops, **clot** |
| **14 days** | Fibrous tissue replaces clot; rim smooth |
| **5 to 6 months** | New bone fills it; **outline still seen on X-ray** |
| **6 months to 1 year** | Remodeled; slight depression, **outline gone** |

* **Antemortem loss by trauma** near death: thin bony plate fractured.
* **Postmortem loss:** clean socket, **no clot**; in a skeleton the rim is **sharp and feathered**.
* DMR: a socket may stay **unhealed up to 15 years**, lamina dura intact *(DMR p971)*."""),
        _sec("Procedure", """### Six Steps *(TOM p1019-1020)*
1. **Area:** mouth and surrounding scene, rubble.
2. **Recovery:** begins at the site; save and label loose teeth, fix with adhesive cement.
3. **Instruments:** explorer, mirror, forceps, autopsy scalpel, clamps, syringe, rubber gloves, polythene bags, gauze, light; examination form.
4. **Examine:** **two persons**; recorder also sees the teeth; jaw removed if needed.
5. **Chart:** missing, unerupted, supernumerary, restored, decayed, broken, malposed, crowded, spaced, odd shape; prosthesis.
6. **Edentulous body:** denture fits the mouth; best if **marked** with name or code when made.

**Dry jaws:** press loose teeth back so that the ligament space is not misread *(DMR p971)*."""),
        _sec("Problems", """### Three Groups *(TOM p1020)*
* **Material:** scorching, charring, crumbling; very high heat **calcines and shrinks** teeth; enamel separates; impact breaks jaws; parts not recovered.
* **Errors** in examination and recording.
* **Poor antemortem data:** charting errors, few details, records destroyed when a dentist retires.

**Dental fragments:** low power microscope; serology from less than **1 cubic mm** of tooth, chiefly dentin antigen; radiograph if inside soft tissue *(DMR p971)*."""),
        _sec("Viva Pearls & Must-Draw", """* **Handle burnt teeth with care:** they are very fragile *(TOM p1020)*."""),
    ], [
        _cmp("Antemortem versus Postmortem Tooth Loss (TOM p1019)", "Point|Antemortem|Postmortem", "Clot|Present|Absent", "Rim|Smoothened|Sharp and feathered", "Bony plate|Fractured if trauma|Intact"),
        _cmp("Metal Lines on the Gum (TOM p1019)", "Point|Copper|Mercury and lead", "Color|Green|Blue-black"),
    ], "Four sockets in a row: clot, fibrous tissue, bone with outline, remodeled bone; apart from them a clean empty socket with sharp rim.", [
        "Why are no two dentitions alike?|32 teeth with 5 surfaces each, all varying [TOM p1019]", "Three bases of dental identification?|Resistance, individuality and antemortem records [TOM p1019]", "Shape of Hutchinson's incisors?|Notched and narrow at the edge, like a screwdriver [TOM p1019]", "Gum line in copper poisoning?|Green [TOM p1019]", "Gum line in lead or mercury poisoning?|Blue-black [TOM p1019]", "Drug sign suggesting epilepsy?|Phenytoin gum hyperplasia [TOM p1019]", "Occupation suggested by notched incisors?|Tailor, hairdresser or cobbler [TOM p1019]", "Sign of tooth loss after death?|Clean socket without clot [TOM p1019]", "Rim of such a socket in a skeleton?|Sharp and feathered [TOM p1019]", "What replaces the clot at 14 days?|Fibrous tissue [TOM p1019]", "When is the socket outline lost on X-ray?|6 months to 1 year [TOM p1019]", "How many people examine?|Two, one examining and one recording [TOM p1020]", "How are loose teeth put back?|With adhesive cement [TOM p1020]", "Best way to identify a denture?|Name or code marked during manufacture [TOM p1020]", "Effect of very high temperature on teeth?|Calcination with shrinkage [TOM p1020]"]),

    _topic("mass_disaster", "Mass Disaster: Radiographs, UV, Serology, DNA and Digital Autopsy", _LONG, [
        "Four techniques: radiography, UV light, serology, DNA (TOM p1020).",
        "CAPMI compares records by computer (TOM p1020).",
        "UV: semen gives bluish white fluorescence (TOM p1020).",
        "RFLP cuts DNA; PCR works on a minute quantity (TOM p1021).",
        "MSCT: whole body in about 60 seconds, non-destructive (DMR p972)."
    ], "A panoramic film is the only regularly updated identity card in the mouth (DMR p971-972).", [
        _lq([("L", "Describe the techniques of identification in a mass disaster."), ("S", "(a) DNA profiling; (b) CAPMI; (c) Ultraviolet light in forensic dentistry; (d) Digital autopsy; (e) Orthopantomogram in forensic odontology."), ("B", "(1) RFLP and PCR; (2) Fluorescence of seminal stains; (3) Occupational signs on radiographs; (4) Two limits of MSCT; (5) Postmortem serology.")],
            [("CAPMI", "The CAPMI (computer-assisted postmortem identification) system compares dental record of victims of mass disaster and enables rapid identification of air crash, flood and explosion victims.", "TOM p1020")]),
        _sec("Radiographs", """### What They Show *(TOM p1020)*
Take them for every suspicious or unrecognizable body: water, fire, acid, explosion. **A dental radiograph is among the most valuable evidence.**

| Finding | Clue |
| :--- | :--- |
| **Age** | Root calcification, bones, costal cartilage, osteoarthritis |
| **Occupation** | Silicosis, asbestosis; **radial artery calcified:** pneumatic drill; **ligamentum nuchae:** coal carrier, wrestler; **thigh hematoma:** football |
| **Identity** | Ante- and postmortem films |
| **Cause of death** | Fracture of skull, **hyoid**, cervical spine, ribs; foreign body in airway; heavy metals; tumor |

### Panoramic Film *(DMR p971-972)*
Whole jaws on one film; "truly reliable identification card". Advised for **armed forces abroad and airline staff**, along with the chest X-ray."""),
        _sec("UV Light, Serology and DNA", """### UV *(TOM p1020)*
Shows **tattoos and scars** on burned or decomposed skin, sorts mixed bones, **washed blood stains**; semen **bluish white**.

### Serology *(TOM p1020)*
Blood group narrows the search; antigens last in putrefied bodies and **bone marrow** of skeletons.

### DNA *(TOM p1020-1021)*
Blood or stored semen; compare with parents, children, siblings by single probe analysis.

* **RFLP:** splits DNA into thousands of fragments.
* **PCR:** works on **minute** amounts, dental DNA."""),
        _sec("Digital Autopsy", """### Multislice CT *(DMR p972)*
* Postmortem radiography 1989 (as printed); CT early 1970s; spiral CT gives volume data; **MSCT 1998**.
* **Advantages:** rapid (**about 60 seconds** for the body), objective, **non-destructive**, more precise than standard autopsy; coronal, sagittal, oblique and **3D** views of bone and soft tissue; bullet path.
* **Limitation:** no circulation, so **no contrast**: vessels, perfusion, bleeding sites and tissue differences are not shown."""),
        _sec("Other Aids", """### Extra Tools *(DMR p971)*
* **Dental alloy:** energy-dispersive X-ray microanalysis and scanning electron microscope show the country of origin.
* **Rigor mortis:** inflated **balloon catheter** holds the film.
* **Skeleton with teeth missing:** root shape rebuilt from the socket, then radiographed.
* Tissue in fixative becomes more opaque."""),
        _sec("Viva Pearls & Must-Draw", """* **Fractured hyoid** suggests strangulation *(extra; TOM p1020 lists it among causes of death)*."""),
    ], [
        _cmp("RFLP versus PCR (TOM p1021)", "Point|RFLP|PCR", "Does|Splits DNA into fragments|Evaluates a minute amount", "Dental use|Needs more tissue (extra)|Dental DNA"),
        _cmp("Standard Autopsy versus MSCT (DMR p972)", "Point|Standard|MSCT", "Body|Opened|Left intact", "Speed|Slow|Seconds", "Vessels and tissue|Seen directly|Poorly shown"),
    ], "Four panels: panoramic film; UV lamp on a stain; gel ladder with matching bands; body passing through a CT ring.", [
        "Four techniques in mass disaster?|Radiography, UV light, serology and DNA profiling [TOM p1020]", "Full form of CAPMI?|Computer-assisted postmortem identification [TOM p1020]", "Fluorescence of semen under UV?|Bluish white [TOM p1020]", "What else does UV show?|Tattoos, scars and washed blood stains [TOM p1020]", "Where do blood antigens persist in a skeleton?|Bone marrow [TOM p1020]", "Two methods of DNA profiling?|RFLP and PCR [TOM p1021]", "Which works on a minute amount?|PCR [TOM p1021]", "Radiographic sign of a pneumatic drill worker?|Calcified radial artery [TOM p1020]", "Sign of a coal carrier or wrestler?|Calcified ligamentum nuchae [TOM p1020]", "For whom are panoramic films advised in advance?|Armed forces abroad and airline staff [DMR p972]", "What is MSCT?|Multislice computed tomography [DMR p972]", "Scan time of a whole body?|About 60 seconds [DMR p972]", "Main limitation of MSCT?|No contrast because there is no circulation [DMR p972]", "How is a film held in rigor mortis?|Inflated balloon catheter [DMR p971]", "How is the origin of a dental alloy found?|Energy-dispersive X-ray microanalysis [DMR p971]"]),

    _topic("pm_radiography", "Radiography of Postmortem Material", _LONG, [
        "Copy the antemortem view exactly (DMR p947, p952).",
        "Take two films with different exposure if in doubt (DMR p947).",
        "Low kVp for fetus and dry bone; 65 to 75 for a fresh skull (DMR p947).",
        "Two meters gives true size (DMR p947).",
        "In the field only an anteroposterior skull view (DMR p948)."
    ], "The dead do not move, so exposure time is no problem: simply press the timer again (DMR p947).", [
        _lq([("L", "Describe the radiographic techniques used on postmortem material."), ("S", "(a) Exposure factors in forensic radiography; (b) Radiography in the mortuary; (c) Oblique lateral view of a cadaver; (d) Auxiliary equipment."), ("B", "(1) Exposure for a waterlogged skull; (2) Anode distance for true size; (3) Field view; (4) Occlusal angles; (5) Ideal oblique lateral angles.")],
            [("Density of the X-ray beam", "The density of the X-ray beam is measured in milliampere seconds (milliamperes x time).", "DMR p947")]),
        _sec("Exposure Factors", """### What to Set *(DMR p947-948)*

| Factor | Rule |
| :--- | :--- |
| **Density** | From burnt or fetal remains (very low) to waterlogged skull; **two films** if in doubt |
| **Apparatus** | 45 to 50 kVp: intraoral only; variable kVp is ideal |
| **Low kVp** | High contrast, little detail: **fetus, dry specimen** |
| **High kVp** | More detail; **65 to 75 for a fresh skull** |
| **mAs** | Time may be repeated: no movement |
| **Distance** | **2 m: parallel beam, exact size** |
| **Field** | Adjustable diaphragm cuts scatter |

### Table 37.1A and B: Intraoral Views *(DMR p947)*

| kVp | mAs | Bitewing, periapical: distance | D film | E film | Occlusal: distance | Time |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **50** | 7.5 | 10 cm | 0.5 s | 0.25 s | 20 | 1.0 s |
| **60** | 10 | 20 cm | 0.6 s | 0.3 s | 30 | 1.0 s |
| **70** | 10 | 20 cm | 0.3 s | 0.15 s | 30 | 0.5 s |
| **80** | 15 | 40 cm | 1.0 s | 0.5 s | 40 | 0.75 s |

### Table 37.1C: Maxillofacial Views *(DMR p947)*

| View | kVp | Time | mAs |
| :--- | :--- | :--- | :--- |
| **PA, Townes: jaws** | 65 | 0.3 s | 30 |
| **PA, Townes: whole skull** | 65 | 0.6 s | 60 |
| **Lateral: jaws** | 55 | 0.3 s | 30 |
| **Lateral: vault** | not printed | 0.6 s | 60 |
| **Occipitomental** | 65 to 75 | 0.3 s | 30 |"""),
        _sec("Equipment", """### Eight Aids *(DMR p948)*
Tape measure; **radiopaque measure**; clear plastic plate; foam wedge and skull rest; **sandbags, wax, cotton rolls**; plastic bags and gloves; **R and L letters**; small manual processor."""),
        _sec("Where the Film Is Taken", """### Three Places *(DMR p948-950)*

| Place | How |
| :--- | :--- |
| **Field** | Portable unit, **anteroposterior only**, 80 to 120 cm; cassette in plastic under the skull. Injury, bullet. Fragile body with soil: **low kVp**; set in concrete: **high kVp** |
| **Mortuary** | Mobile unit. **Frozen: AP and lateral only.** AP beam parallel to the orbitomeatal line, down from the vertex. Lateral: raise the head on foam, beam parallel to the floor |
| **Dental surgery** | Skull separated from the spine. Main problem is **to keep the object still**: foam, cotton rolls. Film held with a holder or **Spencer Wells forceps**. Write down the factors |"""),
        _sec("Views", """### Positions *(DMR p949-952)*

| View | Set-up |
| :--- | :--- |
| **Upper occlusal** | Beam over the bridge of the nose, **60 degrees** down, 30 cm |
| **Lower occlusal** | From below, **45 degrees** up; impossible if rigor fixes the chin down |
| **Oblique lateral** | Best for the dentition: sides not superimposed. Separation **20 to 30 degrees**. Ideal: sagittal plane **10**, rotation **10 to 20**, beam **10** degrees; center on the opposite angle |
| **PA** | Frontal sinus. Orbitomeatal line at 90 degrees; beam parallel; center below the occipital protuberance |
| **AP** | Center over the bridge of the nose |
| **Townes** | Beam **30 degrees** to the orbitomeatal line, 5 cm above nasion: **condylar neck** |
| **Occipitomental** | Orbitomeatal line **45 degrees**, beam vertical, 5 cm above the occipital protuberance: **sinuses** |
| **Lateral, facial bones** | Sagittal plane parallel to film; beam 90 degrees to the lower orbital margin |
| **Lateral, vault** | Midway between glabella and occipital protuberance |"""),
        _sec("Viva Pearls & Must-Draw", """* **An angled film misleads:** all separation from the beam lengthens the image and may prevent identification *(DMR p951)*."""),
    ], [
        _cmp("Low versus High Kilovoltage (DMR p947)", "Point|Low|High", "Contrast|High|Low", "Detail|Little|More", "For|Fetus, dry or burnt bone|Fresh skull, body in concrete"),
        _cmp("Field versus Mortuary (DMR p948)", "Point|Field|Mortuary", "Unit|Portable|Mobile", "Views|AP|AP and lateral, more if not frozen"),
    ], "Body on its back: tube angled down from the vertex for AP; tube horizontal with raised head and upright cassette for lateral.", [
        "First rule of postmortem radiography?|Reproduce the antemortem view exactly [DMR p952]", "What to do if density is doubtful?|Take two films with different exposures [DMR p947]", "Kilovoltage for a fetus?|Low [DMR p947]", "Kilovoltage for a fresh skull?|65 to 75 kVp [DMR p947]", "Distance that gives true size?|2 meters [DMR p947]", "Why is time not a problem?|The object does not move [DMR p947]", "Only view possible in the field?|Anteroposterior skull [DMR p948]", "Views possible in a frozen cadaver?|Anteroposterior and lateral [DMR p948]", "Beam angle for the upper occlusal view?|60 degrees [DMR p949]", "Beam angle for the lower occlusal view?|45 degrees [DMR p949]", "Best view for the dentition in general?|Oblique lateral [DMR p949]", "Angle of separation needed?|20 to 30 degrees [DMR p950]", "What does the Townes view show?|Neck of the condyle [DMR p951]", "What does the occipitomental view show?|Maxillary and frontal sinuses [DMR p951]", "Which forceps hold the film?|Spencer Wells [DMR p950]"]),

    _topic("comparison", "Comparison Radiography, Skull Landmarks and Reconstruction", _LONG, [
        "Frontal sinus is unique; no two are alike (DMR p952).",
        "It appears in the second year and grows to 20 (DMR p952).",
        "One root canal film may be enough for identification (DMR p953).",
        "Restorations stay unchanged; silicate and calcium hydroxide may go (DMR p953).",
        "Superimposition: the Ruxton case, 1935 (DMR p970)."
    ], "Edentulous skull? Look at the frontal sinus (uniqueness DMR p952; application added).", [
        _lq([("L", "Describe comparison radiography and the role of skull radiographs in identification."), ("S", "(a) Frontal sinus in identification; (b) Superimposition technique; (c) Facial reconstruction; (d) Sassouni's cephalometric identification."), ("B", "(1) Growth of the frontal sinus; (2) Value of root canal fillings; (3) Restorations that disappear; (4) Ruxton case; (5) Four planes of Sassouni.")],
            [("Comparison radiography", "Antemortem radiographs of the deceased which may have been taken during routine dental treatment should be compared with that of postmortem radiograph taken at the time of investigations.", "DMR p952")]),
        _sec("Skull Landmarks", """### Who Showed What *(DMR p952)*

| Author | Finding |
| :--- | :--- |
| **Schuller, 1921** | Frontal sinuses are useful for identification |
| **Culbert and Law, 1927** | First case with frontal sinus and mastoid |
| **Poole, 1931** | **No two frontal sinuses are alike** |
| **Voluter, 1960** | Sphenoid, pituitary fossa, sinus, air cells: as unique as fingerprints |
| **Bostrom, 1973** | Frontal sinus with sella turcica |
| **Kullman, 1990** | **100 percent** success with frontal sinuses |

**Frontal sinus:** appears in the 2nd year, grows until about 20, larger in males.

### Sassouni *(DMR p952)*
**PA film, 8 measures:** bigonal, bimaxillary, bizygomatic, maximum cranial and sinus breadth; mastoid to apex, incisor and total facial height.
**Lateral film, 4 planes:** cranial base, palatal, occlusal, mandibular."""),
        _sec("Comparing Dental Films", """### Useful and Not Useful *(DMR p952-953)*
* Copy the antemortem projection **identically**. Sources: dentist, hospital skull films.
* **Useful:** radiopaque restorations with complicated outlines; **roots**; **root canal filling** (one film may prove identity); amalgam pieces or a broken bur in bone; wiring; orthodontics *(p971)*; implants.
* **Careful:** silicate dissolves; **calcium hydroxide lining** may be absorbed; roots resorb and teeth drift.
* **Example:** Hitler: metal window crown on the upper left central incisor, special lower right bridge, bone loss at lower incisors (Sognnaes and Strom, 1973).

### Systemic Disease as a Clue *(DMR p952)*
Anodontia in ectodermal dysplasia; supernumerary teeth in cleidocranial dysostosis; disturbed eruption in pituitary disease, cretinism, rickets; eosinophilic granuloma; osteopetrosis, Paget's disease; fibrous dysplasia. They rarely prove identity but **exclude suspects** and lead to hospital records."""),
        _sec("Superimposition and Reconstruction", """### From Photograph and Skull *(DMR p970-971)*
* **Ruxton case, 1935:** Glaister and Brash laid photographs of the wife and maid over **skull radiographs at the same angle**.
* **Furness, 1967:** photograph of face on photograph of skull: **23 points** matched.
* **Furuhata and Yamamoto, 1967:** average tissue thickness at reference points.
* **Whittaker and McDonald, 1989:** plaster skull, **wooden pegs** for tissue thickness, clay muscles, clay fill, skin. Outline is fair; hair and color cannot be known; accuracy not proved."""),
        _sec("Viva Pearls & Must-Draw", """* **Frontal sinus is absent below 2 years** and may be absent in some adults *(first part DMR p952; second extra)*."""),
    ], [
        _cmp("Superimposition versus Reconstruction (DMR p970-971)", "Point|Superimposition|Reconstruction", "Needs|Photograph of a suspected person|Skull only", "Method|Skull over photograph|Pegs and clay"),
        _cmp("Lasting versus Vanishing Dental Work (DMR p953)", "Point|Lasting|Vanishing", "Examples|Amalgam, crown, root filling|Silicate, calcium hydroxide lining"),
    ], "Two frontal sinus outlines side by side, matched by dotted lines; below them two periapical films with the same root filling.", [
        "Most individual landmark on a skull film?|Frontal sinus [DMR p952]", "When does the frontal sinus appear?|Second year of life [DMR p952]", "Until when does it grow?|About 20 years [DMR p952]", "In which sex is it larger?|Male [DMR p952]", "Who claimed the sella area is as unique as fingerprints?|Voluter, 1960 [DMR p952]", "Four planes of Sassouni?|Cranial base, palatal, occlusal and mandibular [DMR p952]", "Which single film may prove identity?|One showing a root canal filling [DMR p953]", "Which restoration dissolves in saliva?|Silicate cement [DMR p953]", "Which lining may disappear?|Calcium hydroxide [DMR p953]", "Which leader was identified from dental films?|Adolf Hitler [DMR p953]", "Case that introduced superimposition?|Ruxton murders, 1935 [DMR p970]", "How many points matched in Furness's case?|23 [DMR p970]", "What do the wooden pegs represent?|Soft tissue thickness [DMR p971]", "What cannot be reconstructed?|Hair contour and color [DMR p971]", "Disease suggested by many supernumerary teeth?|Cleidocranial dysostosis [DMR p952]"]),

    _topic("implants", "Dental Implants on Forensic Radiographs", _SHORT, [
        "A fixture's image changes with rotation (DMR p972-978).",
        "Branemark standard: 12 threads per 10 mm, apical perforation (DMR p972).",
        "Self tapping: 11 threads, two perforations, no cuts (DMR p973).",
        "Bonefit hollow screw: 9 holes in 3 levels (DMR p975).",
        "Astra: 3 cuts, no holes. IMZ: no threads, 4 slits (DMR p976-977)."
    ], "Count threads, holes and cuts: that is the fingerprint of an implant (DMR p972-978).", [
        _lq([("S", "(a) Identification of dental implants on radiographs; (b) Branemark fixture on radiographs; (c) IMZ and Astra fixtures."), ("L", "Describe the radiographic features used to identify dental implants."), ("B", "(1) Threads in a Branemark standard fixture; (2) Fixture without threads; (3) Fixture with nine holes; (4) Peripheral burnout; (5) Fixture with three cuts.")],
            [("Why implants matter", "The number of patients being treated with dental implants is increasing, thus the precise recognition of implants on radiographs is of increasing importance in victim identification.", "DMR p972")]),
        _sec("Fixtures Compared", """### Eleven Fixtures *(DMR p972-978)*

| Fixture | Threads | Holes or cuts | On the film |
| :--- | :--- | :--- | :--- |
| **Branemark standard** | Fine, **12 per 10 mm**; end 1 mm above the bottom | 1 round perforation, **4 vertical cuts** | Dot at 0 degrees, **two dots at 45**, band when parallel; false **conical** apex |
| **Branemark self tapping** | **11 per 10 mm**; plain 1.5 mm end | 2 long perforations at right angles, **no cuts** | Sharp lucency at 0; cylinder at 45 degrees; repeats |
| **Screw vent** | Yes | 2 long perforations, 2 diagonal cuts | Conical when the cuts lie laterally |
| **Swede vent** | As Branemark standard | As standard | Identical |
| **Micro vent** | Flutes; **2 threads at the apex**; hydroxyapatite coat, coarse | 1 round perforation, 2 vertical grooves | Irregular apex at 90 degrees |
| **Bonefit hollow screw** | Coarse | **9 round holes, 3 levels**, apical two thirds | Mirror image after 60 degrees; holes in a line at 30 |
| **Bonefit hollow cylinder** | **None** | Same 9 holes | Lateral indentations |
| **Bonefit solid screw** | Coarse, 5 and 6 units in 13 mm | None | Symmetric |
| **Astra** | Fine | **3 cuts at 120 degrees**, no holes | Slightly conical, one side blurred |
| **IMZ, titanium** | **None**; round closed base | **4 long slits** | Central lucency, waist at 0; plain at 45 |
| **IMZ, hydroxyapatite** | None | Same, wider, irregular | Longer internal canal |"""),
        _sec("Principles", """### Reading the Image *(DMR p973, p978)*
* **Burnout:** where cuts lie at the edge, metal is thinner, and the apex looks conical when it is not.
* Perforation at right angles to the film: **dot**; at 45 degrees: **two dots**; parallel: **band**.
* The book considers only **rotation**; tilt gives still more images."""),
        _sec("Viva Pearls & Must-Draw", """* **Implants survive fire** better than teeth *(extra)*: record the brand in every chart."""),
    ], [
        _cmp("Branemark Standard versus Self Tapping (DMR p972-973)", "Point|Standard|Self tapping", "Threads in 10 mm|12|11", "Perforations|One, round|Two, elongated", "Cuts|Four|None"),
        _cmp("Astra versus IMZ (DMR p976-977)", "Point|Astra|IMZ", "Thread|Fine|None", "Apex|Three cuts|Four slits"),
    ], "Six fixtures side by side: dot, cross slots, nine holes, coarse thread, three cuts, smooth cylinder with slits.", [
        "Threads in a 10 mm Branemark standard fixture?|12 [DMR p972]", "Threads in the self tapping type?|11 [DMR p973]", "Cuts in the standard fixture?|Four vertical [DMR p973]", "Image of the perforation at 45 degrees?|Two radiolucent dots [DMR p972-973]", "Which fixture looks identical to Branemark standard?|Swede vent [DMR p975]", "Which fixture has nine holes?|Bonefit hollow screw [DMR p975]", "How are the nine holes arranged?|Three levels of three [DMR p975]", "Which fixture has three cuts at 120 degrees?|Astra [DMR p976]", "Which fixture has no threads and four slits?|IMZ [DMR p977]", "Coating of the micro vent fixture?|Hydroxyapatite [DMR p975]", "Why does a fixture look conical?|Peripheral burnout from the cuts [DMR p973]", "Which fixture is symmetric at every rotation?|Bonefit solid screw [DMR p976]", "What is not considered in these descriptions?|Tilt of the fixture to the beam or film [DMR p978]"]),

    _topic("age_young", "Age Estimation: Types of Age and the First Two Decades", _LONG, [
        "Tooth formation is a better guide than emergence (DMR p954).",
        "Schour and Massler: atlas; Moorrees: 14 stages (DMR p955).",
        "Nolla: add the stages and read the table (DMR p956).",
        "Demirjian: 7 left lower teeth, 8 stages A to H, score out of 100 (DMR p961-963).",
        "Third molar: roots formed at 18, apex closed at 19 (DMR p956)."
    ], "Girls are ahead: up to 11 months for the lower canine (DMR p955).", [
        _lq([("L", "Describe age estimation from teeth in the first two decades of life."), ("S", "(a) Nolla's method; (b) Demirjian's method; (c) Schour and Massler chart; (d) Third molar in age estimation; (e) Types of age."), ("B", "(1) Chronologic age; (2) Calcification age; (3) Stages of Moorrees; (4) Two drawbacks of Demirjian's method; (5) Thomson's rule.")],
            [("Calcification age", "The stage sequence of tooth development from the first appearance of cusps to root apical closure.", "DMR p954"),
             ("Eruption age", "The progressive emergence of the tooth from its alveolus into functional occlusion.", "DMR p954"),
             ("Chronologic age", "This is the time from birth to death.", "DMR p954")]),
        _sec("Types of Age", """### Four Ages *(DMR p954)*
* **Chronologic:** by calendar; the one wanted.
* **Physiologic** (biologic, developmental): growth, such as **apical closure**.
* **Pathologic:** wear; joint arthritis, attrition, root transparency.
* **Dental:** calcification or eruption age. Formation is **better**: less influenced by environment.

**Other indicators:** bone, secondary sexual characters, height or weight.

**TOM methods** *(TOM p1021)*: visual (eruption, attrition); radiographic; histological, more accurate; physical and chemical (ions). Age also decides whether an offender is a **juvenile**.

**In court** *(DMR p953)*: choose the right survey, same type of film, know the law. **Thomson, 1836:** third molar (first permanent molar today) not through means the culprit is not past 7."""),
        _sec("What Can Be Studied", """### Signs *(DMR p954)*
Tooth germ; first mineral; completion; enamel and neonatal line; emergence; root completion; root resorption; attrition; secondary dentin; cementum; root translucency; recession; discoloration; chemistry; disease.

**First 6 months:** no teeth seen: **radiograph** or section *(p955)*. Histology serves from **7 weeks in the uterus to 3 years** *(p955)*."""),
        _sec("Charts and Surveys", """### Who Did What *(DMR p955-961)*

| Author | Method |
| :--- | :--- |
| **Kronfeld, 1933** | Yearly stages; sexes not separated |
| **Schour and Massler, 1941** | **Atlas** from jaw sections, life size, updated by the American Dental Association; shows resorption |
| **Moorrees, Fanning and Hunt, 1963** | **14 stages**; mean and 2 SD; from 6 months; third molar included. Crown stages vary less than root |
| **Nolla, 1960** | Yearly films of American children; sum of stages |
| **Demirjian, 1973** | 8 stages, score 0 to 100; most highly developed |
| **Gleiser and Hunt, 1953** | First molar: **female age = 0.95 x male age** |
| **Kraus, 1959** | 95 fetuses |
| **Stack, 1960** | **Weight** of developing teeth |
| **Boyde, 1963** | Count **enamel increments** from the neonatal line: days |
| **Moore** | Pulp to tooth diameter **0.333 young, 0.125 old** |
| **Shirolkar, 1984** | Third molar, oblique lateral film: **96 percent** accurate, 16 to 20 years, Indians |

**14 stages:** initial cusp, coalescence, cusp outline, crown half, three quarters, complete; root initial (cleft in molars), quarter, half, three quarters, complete; apex half, closed *(p958)*. Teeth emerge at **root three quarters**; observers differ in 27 percent, by one stage *(p960)*."""),
        _sec("Nolla", """### Nine Stages Listed *(DMR p956)*
No crypt; crypt; initial calcification; one third crown; two thirds crown; crown almost complete; one third root; root complete; apex closed.

**Method:** score every tooth of the two quadrants, **add**, read the age.

### Seven Teeth, Without Third Molar *(DMR p959-960)*

| Age | Girls lower | Girls upper | Girls sum | Boys lower | Boys upper | Boys sum |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **3** | 24.6 | 22.2 | 46.8 | 22.3 | 18.9 | 41.2 |
| **4** | 32.7 | 29.6 | 62.3 | 30.3 | 26.1 | 56.4 |
| **5** | 40.1 | 37.9 | 78.0 | 37.1 | 33.1 | 70.2 |
| **6** | 46.6 | 43.4 | 90.0 | 43.0 | 39.6 | 82.6 |
| **7** | 52.4 | 49.5 | 101.9 | 48.7 | 45.5 | 94.2 |
| **8** | 57.4 | 54.9 | 112.3 | 53.7 | 50.8 | 104.5 |
| **9** | 58.4 | 59.6 | 118.0 | 57.9 | 55.5 | 113.3 |
| **10** | 64.3 | 63.4 | 127.7 | 61.5 | 59.5 | 121.0 |
| **11** | 66.3 | 64.0 | 130.3 | 64.0 | 62.6 | 126.6 |
| **12** | 67.9 | 67.8 | 135.7 | 66.3 | 65.3 | 131.6 |
| **13** | 68.9 | 69.2 | 138.1 | 67.8 | 67.3 | 135.1 |
| **14** | 69.4 | 69.7 | 139.1 | 69.0 | 68.5 | 137.5 |
| **15** | 69.8 | 69.8 | 139.6 | 69.7 | 69.3 | 139.0 |
| **16, 17** | 70.0 | 70.0 | 140.0 | 70.0 | 70.0 | 140.0 |

### Eight Teeth, With Third Molar *(DMR p959-960)*

| Age | Girls lower | Girls upper | Girls sum | Boys lower | Boys upper | Boys sum |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **7** | 54.2 | 49.5 | 103.7 | 49.5 | 45.5 | 95.0 |
| **8** | 59.5 | 57.0 | 116.5 | 55.1 | 51.8 | 106.9 |
| **9** | 66.7 | 62.0 | 122.7 | 59.7 | 57.3 | 117.0 |
| **10** | 67.5 | 66.6 | 134.1 | 63.5 | 61.8 | 125.3 |
| **11** | 70.0 | 68.3 | 138.3 | 66.7 | 65.6 | 132.3 |
| **12** | 72.6 | 73.2 | 145.7 | 69.8 | 69.3 | 139.1 |
| **13** | 74.7 | 75.4 | 150.1 | 72.3 | 72.2 | 144.5 |
| **14** | 75.9 | 76.5 | 152.4 | 74.3 | 74.4 | 148.7 |
| **15** | 76.7 | 77.1 | 153.8 | 75.9 | 75.9 | 151.8 |
| **16** | 77.5 | 78.0 | 155.5 | 77.3 | 77.7 | 155.0 |
| **17** | 78.0 | 78.7 | 156.7 | 77.6 | 78.0 | 155.6 |"""),
        _sec("Demirjian", """### Steps *(DMR p961-963)*
1. Films of **7 lower teeth of one side** (I1 to M2): periapicals, oblique laterals with occlusals, or panoramic. Replace a missing tooth from the other side; first molar by central incisor. A 4-tooth version exists (1976).
2. Give each a **stage A to H** (0 if none).
3. Change stages to numbers; **add: maturity score**.
4. Read the median age on the graph for boys or girls; note other percentiles.

| Stage | Look for *(p963)* |
| :--- | :--- |
| **A** | Calcified cones, not joined |
| **B** | Cusps joined, occlusal outline |
| **C** | Occlusal enamel complete, dentin starts, pulp roof curved |
| **D** | **Crown complete** to the cementoenamel junction; pulp horns like an umbrella top, trapezoid in molars; root spicule |
| **E** | Root **shorter** than crown; pulp walls straight; bifurcation starts |
| **F** | Root **equal or longer**; pulp an isosceles triangle; funnel apex |
| **G** | Canal walls **parallel**, apex partly open |
| **H** | **Apex closed**, even ligament space |

### Table 37.9: Scores *(DMR p964)*

| Tooth | 0 | A | B | C | D | E | F | G | H |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Boys M2** | 0.0 | 1.7 | 3.1 | 5.4 | 8.6 | 11.4 | 12.4 | 12.8 | 13.6 |
| **Boys M1** | | | | 0.0 | 5.3 | 7.5 | 10.3 | 13.9 | 16.8 |
| **Boys PM2** | 0.0 | 1.5 | 2.7 | 5.2 | 8.0 | 10.8 | 12.0 | 12.5 | 13.2 |
| **Boys PM1** | | 0.0 | 4.0 | 6.3 | 9.4 | 13.2 | 14.9 | 15.5 | 16.1 |
| **Boys C** | | | | 0.0 | 4.0 | 7.8 | 10.1 | 11.4 | 12.0 |
| **Boys I2** | | | | 0.0 | 2.8 | 5.4 | 7.7 | 10.5 | 13.2 |
| **Boys I1** | | | | 0.0 | 4.3 | 6.3 | 8.2 | 11.2 | 15.1 |
| **Girls M2** | 0.0 | 1.8 | 3.1 | 5.4 | 9.0 | 11.7 | 12.8 | 13.2 | 13.8 |
| **Girls M1** | | | | 0.0 | 3.5 | 5.6 | 8.4 | 12.5 | 15.4 |
| **Girls PM2** | 0.0 | 1.7 | 2.9 | 5.4 | 8.6 | 11.1 | 12.3 | 12.8 | 13.3 |
| **Girls PM1** | | 0.0 | 3.1 | 5.2 | 8.8 | 12.6 | 14.3 | 14.9 | 15.5 |
| **Girls C** | | | | 0.0 | 3.7 | 7.3 | 10.0 | 11.8 | 12.5 |
| **Girls I2** | | | | 0.0 | 2.8 | 5.3 | 8.1 | 11.2 | 13.8 |
| **Girls I1** | | | | 0.0 | 4.4 | 6.3 | 8.5 | 12.0 | 15.8 |

**Drawbacks:** needs the **mandible**, which is often lost; **no third molar**; wrong in endocrine disease; observers differ in 20 to 25 percent, by one stage *(p962-963)*."""),
        _sec("Second Molar in Three Studies", """### Table 37.7: Mean Age (SD) at Each Moorrees Stage *(DMR p961)*

| Stage | Anderson male | Anderson female | Moorrees male | Moorrees female | Ciapparelli male | Ciapparelli female |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | 3.8 (0.4) | 3.7 (0.4) | 3.6 (0.5) | 3.4 (0.3) | | |
| **2** | 4.2 (0.5) | 4.2 (0.5) | 3.9 (0.4) | 3.5 (0.5) | | |
| **3** | 4.8 (0.5) | 4.6 (0.5) | 4.7 (0.7) | 4.2 (0.4) | | |
| **4** | 5.3 (0.6) | 5.1 (0.6) | 5.1 (0.5) | 4.8 (0.5) | 6.1 (0.4) | 5.8 (0.1) |
| **5** | 5.9 (0.7) | 5.6 (0.6) | 5.6 (0.6) | 5.3 (0.6) | 7.2 (0.5) | 6.5 (0.4) |
| **6** | 6.7 (0.8) | 6.3 (0.7) | 6.4 (0.7) | 6.3 (0.7) | 7.4 (0.9) | 6.8 (0.6) |
| **7** | 7.6 (0.8) | 7.1 (0.7) | 7.1 (0.6) | 7.0 (0.8) | 8.3 (1.7) | 7.9 (0.6) |
| **8** | 8.5 (0.9) | 8.1 (0.8) | 7.8 (0.8) | 7.8 (0.9) | 9.1 (0.9) | 8.7 (0.5) |
| **9** | 9.5 (0.9) | 9.0 (0.8) | 9.1 (1.0) | 9.0 (1.0) | 9.7 (0.9) | 9.4 (1.2) |
| **10** | 10.6 (1.0) | 10.0 (0.9) | 9.9 (1.1) | 9.8 (1.0) | 10.4 (1.6) | 9.9 (1.4) |
| **11** | 11.5 (1.1) | 11.0 (0.9) | 10.6 (1.3) | 10.4 (1.2) | 11.7 (1.0) | 11.6 (0.7) |
| **12** | 12.4 (1.2) | 11.8 (1.0) | 11.3 (1.1) | 11.0 (1.3) | 12.0 (1.1) | 11.9 (1.7) |
| **13** | 13.4 (1.3) | 12.6 (1.1) | 12.1 (1.3) | 12.2 (1.1) | 13.9 (1.1) | 13.8 (1.3) |
| **14** | 14.6 (1.3) | 13.6 (1.3) | 14.4 (1.3) | 14.1 (1.5) | 15.6 (1.0) | 14.9 (0.9) |"""),
        _sec("Viva Pearls & Must-Draw", """* **Eighteen years:** third molar roots are formed though the apex may be open; at 19 it is closed in most *(DMR p956)*."""),
    ], [
        _cmp("Nolla versus Demirjian (DMR p956, p961-963)", "Point|Nolla|Demirjian", "Teeth|Upper and lower, one side|Seven lower", "Stages|Up to 10 per tooth|Eight, A to H", "Third molar|Can be included|Not included"),
        _cmp("Calcification versus Eruption Age (DMR p954)", "Point|Calcification|Eruption", "Seen on|Radiograph|Mouth", "Affected by environment|Little|Much"),
        _cmp("Third Molar at 18 and 19 (DMR p956)", "Point|18 years|19 years", "Roots|Formed|Formed", "Apex|May be open|Closed in most"),
    ], "Eight molars in a row, stages A to H: cones, joined cusps, half crown, full crown, short root, long root, parallel canals, closed apex.", [
        "Which age is wanted in court?|Chronologic age [DMR p954]", "What is physiologic age?|Age judged from growth and development [DMR p954]", "What is pathologic age?|Age judged from wear and disease of tissues [DMR p954]", "Better guide, formation or eruption?|Tooth formation [DMR p954]", "Who drew the life-size atlas?|Schour and Massler, 1941 [DMR p955]", "How many stages did Moorrees describe?|14 [DMR p955]", "At what stage do teeth emerge?|Root three quarters formed [DMR p955]", "Tooth with the greatest sex difference?|Mandibular canine [DMR p955]", "Which are more constant, crown or root stages?|Crown stages [DMR p955]", "How does Nolla's method give the age?|Stages of the teeth are added and compared with a table [DMR p956]", "Nolla's total for 14 teeth when complete?|140 [DMR p959]", "How many teeth and stages in Demirjian's method?|Seven teeth, eight stages [DMR p961-962]", "What is complete at stage D?|The crown, to the cementoenamel junction [DMR p963]", "What marks stage H?|Closed apex with even ligament space [DMR p963]", "Two drawbacks of Demirjian's method?|Needs the mandible and leaves out the third molar [DMR p963]", "Age when the third molar apex closes in most?|19 years [DMR p956]", "Formula of Gleiser and Hunt?|Female age is 0.95 times male age [DMR p956]", "What did Boyde count?|Enamel increments from the neonatal line [DMR p956, p960]"]),

    _topic("age_adult", "Age Estimation After the First Two Decades", _LONG, [
        "Gustafson: attrition, secondary dentin, periodontosis, cementum, translucency, resorption (DMR p965).",
        "Error of Gustafson's method: 3.6 years either way (DMR p965).",
        "Cementum grows 0.030 mm in ten years (DMR p966).",
        "Mandibular angle: 110 degrees in adults, about 140 in old age (DMR p960).",
        "Pulp narrows and crest falls with age (DMR p966)."
    ], "Remember SCRAPT for Gustafson's six changes (aid added; list DMR p965).", [
        _lq([("L", "Describe age estimation from teeth and jaws in adults."), ("S", "(a) Gustafson's method; (b) Cementum annulation; (c) Age changes in the mandible; (d) Harvold's values."), ("B", "(1) Six criteria of Gustafson; (2) Standard error; (3) Modified Gustafson formula; (4) Mental foramen in old age; (5) Rate of cementum growth.")],
            [("Why age is harder after 20", "Once the development of crown and roots is completed and the teeth are in functional occlusion, age determination using dental findings becomes difficult.", "DMR p963")]),
        _sec("Gustafson", """### Six Changes, 1950 *(DMR p963-966)*

| Letter | Change |
| :--- | :--- |
| **A** | Attrition |
| **S** | Secondary dentin |
| **P** | Periodontosis: attachment moves apically |
| **C** | Cementum apposition |
| **T** | Apical translucency |
| **R** | Root resorption (the figure says apical closure) |

* Section of a tooth; score each change (**0 to 3** in the figure). **Sum = A + S + P + C + T + R**, plotted against known age.
* **Standard error 3.6 years.**
* **Modified:** (A + D + T + CE) divided by 4, measured with a micrometer; D is secondary dentin, CE cementum.

Useful after about **24 years** *(p963)*."""),
        _sec("Cementum and Pulp", """### Other Dental Signs *(DMR p966)*
* **Cementum annulation:** layers added all life, **0.030 mm in 10 years**. Age = usual **eruption age + number of lines** (Scott, 1982).
* **Pulp chamber** height and width of the first molar on bitewings follow age (Prapanpoch, 1992).
* **Morse, 1994:** 13 radiographic parameters; the statistical model is slightly better in older people under ideal conditions, the clinical model in a real disaster.

### Table 37.11: Mean Values *(DMR p966)*

| Group | RCL | CW | RCL-2 | CW-2 | AC | PP | At | RW | RC | RCF | TM | MT | Re |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **17 to 29** | 18.0 | 1.1 | 18.9 | 1.4 | 0.9 | 1.8 | 0.5 | 0.3 | 0.0 | 0.1 | 2.8 | 3.8 | 3.9 |
| **30 to 39** | 16.2 | 0.8 | 17.7 | 1.1 | 1.6 | 3.1 | 0.8 | 0.8 | 0.2 | 1.1 | 1.5 | 4.2 | 13.1 |
| **40 to 49** | 15.5 | 0.6 | 17.0 | 0.9 | 1.8 | 3.1 | 1.2 | 1.1 | 0.4 | 1.2 | 1.0 | 5.3 | 12.9 |
| **50 to 59** | 14.2 | 0.4 | 15.6 | 0.6 | 2.3 | 3.7 | 1.7 | 1.5 | 0.9 | 1.9 | 0.8 | 8.0 | 12.9 |
| **60 to 69** | 12.0 | 0.3 | 13.6 | 0.4 | 2.5 | 4.2 | 1.9 | 1.7 | 1.1 | 2.3 | 0.8 | 7.5 | 13.9 |
| **70 to 79** | 10.4 | 0.2 | 11.6 | 0.3 | 2.8 | 4.3 | 1.9 | 2.0 | 2.4 | 3.8 | 0.5 | 8.9 | 12.6 |
| **Mean** | 14.4 | 0.6 | 15.7 | 0.8 | 2.0 | 3.4 | 1.3 | 1.2 | 0.8 | 1.7 | 1.5 | 6.3 | 11.6 |

RCL, CW: root canal length, cervical width of the lower incisor (2: other tooth); AC alveolar crest; PP pocket bone level; At attrition; RW restoration wear; RC root caries; RCF root fillings; TM third molars; MT missing teeth; Re restorations."""),
        _sec("The Mandible", """### Table 37.6 *(DMR p960)*

| Age | Mandible |
| :--- | :--- |
| **Birth** | Two halves, fibrous symphysis; canal at the **lower border**; mental foramen below the first deciduous molar; **obtuse** angle |
| **1 to 3 years** | Halves join; body lengthens; foramen takes its adult position |
| **Adult** | Foramen **midway**; canal parallel to the mylohyoid line; angle about **110 degrees** |
| **Old age** | Teeth lost, alveolus resorbed; canal and foramen near the **upper border**; angle about **140 degrees** |

**Right side** gives better values in right-handed people, who brush harder there (reason as printed) *(p965-966)*."""),
        _sec("Formulas and Cephalometry", """### Nair Hospital Equations, 25 to 45 Years *(DMR p967)*
* **Male** = 8.442 + 2.562 CSS + 3.514 CBFS + 8.687 MRD2 + 0.436 MRA - 0.263 MLA
* **Female** = 22.673 + 2.074 CSS + 0 CBFS + 9.550 MRD2 + 0.273 MRA - 0.242 MLA

CSS combined skin score; CBFS combined bone fusion score; MRA, MLA right and left mandibular angle; MRD2 least distance from the right canal to the lower border. Fit **88 percent**; 22 of 32 (69 percent) matched.

### Harvold's Values in mm: Mean (SD) *(DMR p967)*

| Age | Maxilla male | Maxilla female | Mandible male | Mandible female | Lower face male | Lower face female |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **6** | 82 (3.2) | 80 (3.0) | 99 (3.9) | 97 (3.6) | 59 (3.6) | 57 (3.2) |
| **9** | 87 (3.4) | 85 (3.4) | 107 (4.4) | 105 (3.9) | 62 (4.3) | 60 (3.6) |
| **12** | 92 (3.7) | 90 (4.1) | 114 (4.9) | 113 (5.2) | 64 (4.6) | 62 (4.4) |
| **14** | 96 (4.5) | 92 (3.7) | 121 (6.1) | 117 (3.6) | 68 (5.2) | 64 (4.4) |
| **16** | 100 (4.2) | 93 (3.5) | 127 (5.3) | 119 (4.4) | 71 (5.7) | 65 (4.2) |

**Lengths** from the temporomandibular joint: maxilla to the anterior nasal spine, mandible to prognathion; lower face, spine to menton.

**Skeletal age:** hand-wrist film, ossification of long bones, fusion of epiphyses *(DMR p968)*."""),
        _sec("Viva Pearls & Must-Draw", """* **Translucency** starts at the apex and moves up *(figure DMR p966)*; many books call it the best single sign *(extra)*."""),
    ], [
        _cmp("Mandible in Adult and Old Age (DMR p960)", "Point|Adult|Old age", "Angle|110 degrees|140 degrees", "Mental foramen|Midway|Near the upper border", "Alveolus|Full|Resorbed"),
        _cmp("Gustafson versus Modified Gustafson (DMR p965)", "Point|Gustafson|Modified", "Criteria|Six|Four", "Formula|Sum of points|Sum of indices divided by 4"),
        _cmp("Young versus Old Pulp (DMR p956, p966)", "Point|Young|Old", "Pulp to tooth ratio|0.333|0.125", "Canal|Long, wide|Short, narrow"),
    ], "Two teeth in section, young and old, with letters A S P C T R at the changed places; below, mandible at birth, adult and old.", [
        "Six changes of Gustafson?|Attrition, secondary dentin, periodontosis, cementum, translucency and root resorption [DMR p965]", "Standard error of the method?|3.6 years [DMR p965]", "Modified Gustafson formula?|Attrition, dentin, translucency and cementum indices divided by 4 [DMR p965]", "How fast does cementum grow?|0.030 mm in ten years [DMR p966]", "How is age found from cementum lines?|Eruption age plus the number of lines [DMR p966]", "Mandibular angle in an adult?|About 110 degrees [DMR p960]", "Mandibular angle in old age?|About 140 degrees [DMR p960]", "Mental foramen in the adult?|Midway between the borders [DMR p960]", "Mental foramen in old age?|Near the upper border [DMR p960]", "Mental foramen at birth?|Below the first deciduous molar [DMR p960]", "Pulp to tooth ratio in the old?|0.125 [DMR p956]", "Which side of the mandible is better for age?|Right [DMR p965]", "Accuracy of the Nair Hospital formula?|88 percent [DMR p967]", "Three measures of Harvold?|Maxillary length, mandibular length and lower face height [DMR p967]", "Three ways to judge skeletal age?|Hand-wrist film, long bone ossification and epiphyseal fusion [DMR p968]"]),

    _topic("sex_race", "Sex and Race Determination", _LONG, [
        "Complete skeleton 98, skull 90, long bones 80 percent (DMR p969).",
        "Mandibular canine width alone: 74.3 percent (DMR p969).",
        "Barr body: female. F body: male (DMR p969-970).",
        "Amelogenin gene shows XX or XY (DMR p969).",
        "Carabelli cusp: Caucasian. Shovel incisor: Mongoloid (DMR p970)."
    ], "One pulp can tell the sex: Barr body or Y fluorescence, best before putrefaction (DMR p970).", [
        _lq([("L", "Describe the methods of sex determination in forensic odontology."), ("S", "(a) Sex differences in the skull and mandible; (b) Sex determination from dental pulp; (c) Mandibular canine index; (d) Racial characteristics of teeth."), ("B", "(1) Barr body; (2) Drumstick; (3) Amelogenin; (4) Shovel-shaped incisor; (5) Accuracy of sexing from the pelvis.")],
            [("Sex from the pulp", "A method of identifying the sex from a single human tooth on the basis of fluorescence of the distal end of a long arm of Y-chromosome in the nucleated cell of dental pulp.", "DMR p970")]),
        _sec("Skull, Mandible and Skeleton", """### Male and Female *(DMR p968-969)*

| Part | Male | Female |
| :--- | :--- | :--- |
| **Skull** | Larger | Rounded, delicate |
| **Orbits** | More square | |
| **Nasal aperture** | High, narrow, sharp margins | |
| **Supraorbital ridge** | **Prominent** | Minimal, rounded |
| **Forehead** | | More **vertical** |
| **Metopic suture persists** | | Female features (as printed) |
| **Mandibular angle** | **Rough, ridged** (masseter), turned out | Rounded, smooth |

**Accuracy:** complete skeleton **98**, sciatic notch **95**, skull **90**, long bones **80**, skull measurements **68.2 percent**.

Bone and dental age agree: probably male; bone age ahead: probably female *(p968)*."""),
        _sec("Teeth", """### Tooth Size *(DMR p969)*
* **Mandibular canine width alone: 74.3 percent.** Use with intercanine distance when other bones are missing.
* Upper first molar also differs (Moorrees, 1957).
* **Crown index** = BL / MD x 100 (printed BL over MD x 100).
* **Standard mandibular canine index** = (mean male MCI - SD + mean female MCI + SD) / 2 (word male missing in print)."""),
        _sec("Nuclear Methods", """### Cells *(DMR p969-970)*

| Source | Test |
| :--- | :--- |
| **Pulp** | **Barr body** (toluidine blue) female; **Y chromosome F body** (0.5 percent quinacrine) male; acetic orcein; works in necrosed pulp, less reliable with putrefaction |
| **Tooth DNA** | **Amelogenin gene:** XX or XY |
| **Blood stain** | **Drumstick** in neutrophils: female; fluorescent Y; radioimmunoassay |
| **Hair** | Sex chromatin in the root sheath; fluorescent Y |
| **Saliva** | Spots, **cigarette ends** |
| **Epithelium** | Buccal, vaginal |"""),
        _sec("Race", """### Dental Signs *(DMR p970)*

| Group | Signs |
| :--- | :--- |
| **African** | Wide arch, good alignment, few restorations: hard to identify |
| **Caucasian** | **Carabelli cusp**, crowding |
| **Mongoloid** | **Shovel-shaped incisors**, lower incisors missing, molar pulp deep and wide |
| **Eskimo** | Shovel-shaped incisors, **enamel pearls** |
| **Chinese** | Enamel extends between molar roots |

Difficult and limited because of intermarriage."""),
        _sec("Viva Pearls & Must-Draw", """* **Barr body count:** one less than the number of X chromosomes *(extra)*."""),
    ], [
        _cmp("Male versus Female Mandible (DMR p969)", "Point|Male|Female", "Angle surface|Rough, ridged|Smooth", "Lower border|Turned outward|Not everted", "Build|Heavy|Gracile"),
        _cmp("Barr Body versus F Body (DMR p970)", "Point|Barr body|F body", "Chromosome|X|Y", "Sex|Female|Male", "Stain|Toluidine blue|Quinacrine"),
        _cmp("Caucasian versus Mongoloid Teeth (DMR p970)", "Point|Caucasian|Mongoloid", "Upper molar or incisor|Carabelli cusp|Shovel-shaped incisor", "Arch|Crowded|Lower incisor may be absent"),
    ], "Male and female skulls in side view: ridge, sloping or vertical forehead, angle; two nuclei, one with Barr body, one with a bright F body.", [
        "Accuracy of sexing a complete skeleton?|98 percent [DMR p969]", "Accuracy from the skull alone?|90 percent [DMR p969]", "Accuracy from the sciatic notch?|95 percent [DMR p969]", "Best tooth for sex determination?|Mandibular canine [DMR p969]", "Its accuracy?|74.3 percent [DMR p969]", "Supraorbital ridge in males?|Prominent [DMR p969]", "Angle of the male mandible?|Rough and everted from the masseter [DMR p969]", "What is a Barr body?|Female sex chromatin in the nucleus [DMR p969-970]", "Stain for the Y chromosome?|Quinacrine [DMR p970]", "What is a drumstick?|A neutrophil nuclear appendage seen in females [DMR p969]", "Which gene tells the sex?|Amelogenin [DMR p969]", "Racial sign of Caucasians?|Cusp of Carabelli [DMR p970]", "Racial sign of Mongoloids?|Shovel-shaped incisors [DMR p970]", "Radiographic sign of Eskimo origin?|Enamel pearls on roots [DMR p970]", "Can a cigarette end tell the sex?|Yes, from saliva cells [DMR p970]"]),

    _topic("bite_marks", "Bite Marks and Skin Wounds", _LONG, [
        "Patterned injury made by teeth on a living or lifeless object (TOM p1021).",
        "Two bows facing each other with a gap at each end (TOM p1023).",
        "Photograph first, at right angles, with a scale (TOM p1022-1023).",
        "Then swab for saliva, then impression (TOM p1023).",
        "Consent of the suspect is essential (TOM p1023)."
    ], "Photograph at once: in the living the mark may fade within 20 minutes (TOM p1022).", [
        _lq([("L", "Define bite mark. Describe the classification, preservation and investigation of bite marks."), ("S", "(a) Bite marks (TB); (b) Bite marks in foodstuff; (c) Preservation of bite marks; (d) Matching a bite mark with the suspect; (e) Classification of skin wounds."), ("B", "(1) Arch mark; (2) Campden solution; (3) Human and animal bite; (4) Love bite; (5) Three types of abrasion.")],
            [("Bite mark", "A bite mark is a patterned injury produced by teeth on animate or inanimate objects, is caused by small enamel defects on the incisal edge of incisor teeth creating individual characteristics during biting procedures.", "TOM p1021"),
             ("Tooth mark", "Mark left by a tooth (human or non-human).", "TOM p1021"),
             ("Arch mark", "Mark produced by four or five adjacent teeth in the same arch", "TOM p1021")]),
        _sec("Causes and Sites", """### Where to Look *(TOM p1021)*

| Setting | Sites |
| :--- | :--- |
| **Child abuse** | Arms, hands, shoulders, **cheeks, buttocks**, trunk; most often by the mother |
| **Sexual assault** | **Breast, nipple**; neck, shoulder, thigh, abdomen, pubis, vulva |
| **Police** | While arresting |
| **Sports** | Football, wrestling: hands, fingers, nose, forearm, ears, lips |
| **Self** | Tongue, lips in a fall or fit; on purpose for gain or in mental illness |

**Importance:** alignment is individual; **saliva** on the mark holds amylase and blood group."""),
        _sec("Classification", """### By Maker and Object *(TOM p1022)*
1. **Non-human.**
2. **Human:** in foodstuff; on objects (pencil, pipe stem, detonator); **in skin**: non-criminal (erotic) or criminal (**offensive** on the victim, **defensive** on the assailant).

### In Food *(TOM p1022)*

| Type | Food | Mark |
| :--- | :--- | :--- |
| **I** | **Chocolate** | Fractures early, shallow |
| **II** | **Apple** | Good grip, piece breaks away |
| **III** | **Cheese** | Bitten right through, scrape marks; shows centric occlusion |

Shallow bite: biting edges. Deep bite: labial surfaces. Size changes with time and heat.

### By Severity *(TOM p1022)*
Definite, amorous, moderately aggressive, aggressive, very aggressive."""),
        _sec("Nature and Variables", """### What a Bite Looks Like *(TOM p1022-1023)*
* **Human:** nearly circular or shallow oval; **two bows** with concavities facing and gaps at the ends, canine to canine. **Deep U: animal.**
* Abrasion, bruise, laceration or a mix. Not only teeth: lips and suction give petechiae.
* **Love bite:** airtight lips and suction; venules rupture.

**What spoils it** *(p1022-1023)*

| Factor | Effect |
| :--- | :--- |
| **Site** | Loose, fatty skin bruises and blurs; fibrous or muscular skin records better |
| **Age, sex** | Infants, elderly, females bruise easily; marks last longer in females |
| **Time** | Dent recovers in **10 to 20 minutes**; color and swelling last **24 to 72 hours** |
| **Force** | Bruise to laceration; strong bite blurs |
| **Teeth** | More teeth, better identity; usually upper front teeth |
| **Curved part** | Only part of the arch touches |
| **Healing** | Inflammation shows the bite is hours or days old |"""),
        _sec("Preservation", """### Food and Skin *(TOM p1022-1023)*
* **Butter, cheese, lard, chocolate: refrigerator, not deep freeze** (cracks).
* **Fruit: Campden solution** (metabisulphite), or **5 percent acetic acid in 40 percent formaldehyde**.
* **After autopsy:** skin cut out and kept in formalin."""),
        _sec("Investigation", """### In This Order *(TOM p1023-1024)*
1. **Photograph:** many angles, above all **perpendicular**; **scale** beside it; fill the frame.
2. **Swab** for saliva with cotton wool; **deep freeze** unless sent at once.
3. **Impression** in rubber or silicone; plaster is worse and may damage the mark. Make a cast.
4. **Suspect:** informed **consent**; refusal ends it; parents or guardian for a child.
5. **Examine:** number, missing, denture, occlusion, broken, irregular teeth; photographs.
6. **Impression and cast** of the suspect; ink the edges, trace on a **transparent sheet**, lay over the photograph."""),
        _sec("Skin Wounds", """### Types *(TOM p1024-1025)*

| Wound | Cause and mark |
| :--- | :--- |
| **Abrasion** | Skin only, no scar: **graze** (friction), **scratch** (pointed), **imprint** (pattern, such as a bite) |
| **Bruise** | Blood under the skin from ruptured vessels |
| **Laceration** | **Blunt** object, to subcutaneous tissue |
| **Incised** | **Sharp** edge; **length** greatest |
| **Stab** | Pointed end; **depth** greatest |

Bruise and abrasion are measured in **2** dimensions, the others in **3**."""),
        _sec("Viva Pearls & Must-Draw", """* **Skin is a poor recording material**: elastic, curved, alive *(TOM p1021-1022)*."""),
    ], [
        _cmp("Human versus Animal Bite (TOM p1022)", "Point|Human|Animal", "Shape|Circular or shallow oval|Deep parabolic or U"),
        _cmp("Offensive versus Defensive Bite (TOM p1022)", "Point|Offensive|Defensive", "Bitten person|Victim|Assailant", "Bitten by|Assailant|Victim"),
        _cmp("Incised, Stab and Lacerated Wounds (TOM p1024)", "Point|Incised|Stab|Laceration", "Object|Sharp edge|Pointed|Blunt", "Greatest dimension|Length|Depth|Irregular (extra)"),
    ], "Two facing bows with a scale beside them; a deep U for comparison; below, the five steps photograph, swab, impression, cast, overlay.", [
        "Define a bite mark.|Patterned injury produced by teeth on animate or inanimate objects [TOM p1021]", "What is an arch mark?|Mark of four or five adjacent teeth of one arch [TOM p1021]", "Shape of a human bite?|Near circular or shallow oval [TOM p1022]", "Shape of an animal bite?|Deep parabola or U [TOM p1022]", "First step of investigation?|Photograph [TOM p1023]", "Second step?|Swab for saliva [TOM p1023]", "How is a bitten apple preserved?|Campden solution [TOM p1022]", "How is bitten cheese preserved?|In a refrigerator, not frozen [TOM p1022]", "Type III food bite?|Bitten right through, such as cheese [TOM p1022]", "How soon can a mark fade in the living?|Within 20 minutes [TOM p1022]", "What makes a love bite?|Suction with lips sealed, rupturing small venules [TOM p1023]", "Impression material for a bite?|Rubber or silicone base [TOM p1023]", "Who consents for a child suspect?|Parent or guardian [TOM p1024]", "How is the overlay made?|Inked edges of the cast traced on a transparent sheet [TOM p1024]", "Common site in sexual assault?|Breast and nipple [TOM p1021]", "Which wound is deeper than long?|Stab wound [TOM p1024]", "Three types of abrasion?|Graze, scratch and imprint [TOM p1024]"]),

    _topic("medicolegal", "Medicolegal Aspects and the Dentists Act", _LONG, [
        "Dentist Act 1948: Dental Council of India and registers (TOM p1025).",
        "Negligence is prevented by consent, records and skill (TOM p1025).",
        "304 (A) IPC: death by rash or negligent act (TOM p1026).",
        "320 IPC: grievous hurt; includes fracture of a tooth (TOM p1026).",
        "Secrecy: never disclose a patient's secret (TOM p1025)."
    ], "Consent, record, consult, refer: four habits that keep a dentist out of court (points TOM p1025; wording added).", [
        _lq([("L", "Discuss the medicolegal aspects of dentistry: the Dentist Act, duties, misconduct and negligence."), ("S", "(a) Dentist Act 1948 (TB); (b) Precautions against negligence; (c) Professional misconduct; (d) Rights and duties of a dentist; (e) Grievous hurt."), ("B", "(1) Duties of the Dental Council of India; (2) 304 (A) IPC; (3) Four examples of misconduct; (4) Declaration of Geneva; (5) Rights of a registered dentist.")],
            [("Dentist Act 1948", "The act was passed to regulate the profession of dentistry in general and to constitute the Dental Council of India and for a register called 'Indian Dentist Register'.", "TOM p1025")]),
        _sec("Dentist Act 1948", """### Two Councils *(TOM p1025)*

| Dental Council of India | State Dental Council |
| :--- | :--- |
| Maintain the dental register | Maintain the dentist register |
| **Regulate dental education** | Disciplinary control |
| **Recognize foreign qualifications** | Warning notice for misconduct |
| Appeal against disciplinary action | |
| Warning notice for misconduct | |

The act also sets up the State Council and State Register."""),
        _sec("Declaration of Geneva", """### The Oath in Short *(TOM p1025)*
Serve humanity; respect teachers; practise with conscience and dignity; **keep secrets**; **patient's health first**; honor the profession; colleagues as brothers; no bar of religion, nationality, race, party, politics or social standing; **respect life from conception**, even under threat."""),
        _sec("Rights and Duties", """### Rights *(TOM p1025)*
Choose patients; use title and qualification; appointment in hospitals; prescribe and dispense; realize fees; issue certificates and reports on dental problems; give **expert evidence**; exemption from serving as a juror at an inquest.

### Duties *(TOM p1025)*
Reasonable **skill**; attend and examine; suitable medicines; instructions; control and warn; care of children and the incapable; **inform of risks**; **notify certain diseases**; operations; Geneva conventions; consultation; X-ray examination; **secrecy**."""),
        _sec("Professional Misconduct", """### Sixteen Examples *(TOM p1025)*
* **Personal:** adultery; improper conduct with a patient or family; drunk at work; court conviction.
* **Papers:** false certificates; hiding a notifiable disease; **disclosing secrets**.
* **Trade:** **advertising; touts and agents**; link with manufacturers; open shop for medicines or appliances; selling scheduled poisons; breaking the Drug Act.
* **Unqualified persons:** joining their bodies; helping illegal abortion or operation.
* **Refusing service on religious grounds.**"""),
        _sec("Precautions Against Negligence", """### Checklist *(TOM p1025-1026)*
* **Before:** informed consent, also for operation, anesthesia and experiment; good rapport; diagnosis confirmed by tests; skiagram in bone injury or doubt; **sensitivity test** before risky injections; tetanus immunization; early tests in suspected cancer; identify the drug before injecting.
* **During:** ordinary skill and care; nothing beyond your skill; standard methods, checked equipment; anesthesia only by a qualified person; **a third person present** with a female patient; careful choice of assistants.
* **Records:** full, accurate, legible.
* **Speech:** do not criticize colleagues, admit fault, over-promise or **guarantee a cure**; no prescriptions by telephone.
* **After:** instructions, postoperative care, consultation, transfer if needed; tell the patient of absence or give a substitute; **never abandon**."""),
        _sec("Penal Provisions", """### Sections as Printed *(TOM p1026)*

| Section | Offence |
| :--- | :--- |
| **176 IPC** | Not giving notice to a public servant |
| **177** | Furnishing false information |
| **191, 192, 193** | Giving false evidence; fabricating it; punishment |
| **197** | False certificate |
| **201** | Causing evidence to disappear |
| **203** | False information about an offence |
| **204** | Destroying a document or electronic record |
| **39 Cr.P.C.** | Duty to inform magistrate or police of an offence |
| **304 (A)** | **Death by rash or negligent act** |
| **320** | **Grievous hurt** |

**Grievous hurt, eight kinds:** emasculation; loss of sight of either eye; hearing of either ear; loss of a member or joint; its power impaired; **permanent disfigurement of head or face**; **fracture or dislocation of bone or tooth**; danger to life, or **20 days** of severe pain or inability to work.

*Extra: the Indian Penal Code and Cr.P.C. were replaced on 1 July 2024 by the Bharatiya Nyaya Sanhita and Bharatiya Nagarik Suraksha Sanhita, with new section numbers. Check the current numbers before writing them.*"""),
        _sec("Viva Pearls & Must-Draw", """* **A broken tooth is grievous hurt** *(TOM p1026)*: record trauma carefully."""),
    ], [
        _cmp("Dental Council of India versus State Council (TOM p1025)", "Point|Dental Council of India|State Council", "Education|Regulates|No", "Foreign degrees|Recognizes|No", "Discipline|Hears appeals|Takes action"),
        _cmp("Misconduct versus Negligence (TOM p1025-1026)", "Point|Misconduct|Negligence", "Meaning|Breach of ethics|Lack of due care", "Example|Advertising, touts|Operating beyond skill", "Dealt with by|Council|Court (extra)"),
    ], "Table with two columns, Dental Council of India and State Council; beside it a shield with consent, records, skill, referral.", [
        "Year of the Dentist Act?|1948 [TOM p1025]", "Two bodies set up by the Act?|Dental Council of India and State Dental Councils [TOM p1025]", "Four duties of the Dental Council of India?|Register, education, foreign qualifications and appeals [TOM p1025]", "Which declaration is the modern Hippocratic oath?|Declaration of Geneva [TOM p1025]", "Four rights of a registered dentist?|Choose patients, prescribe, realize fees and give expert evidence [TOM p1025]", "Four examples of misconduct?|Advertising, touts, false certificates and disclosing secrets [TOM p1025]", "Section for death by negligence, as printed?|304 (A) IPC [TOM p1026]", "Section for grievous hurt, as printed?|320 IPC [TOM p1026]", "Is a fractured tooth grievous hurt?|Yes [TOM p1026]", "How many days of pain make a hurt grievous?|20 days [TOM p1026]", "Section for a false certificate, as printed?|197 IPC [TOM p1026]", "Who must be present when a female patient is examined?|A third person [TOM p1026]", "What must never be promised?|A cure [TOM p1025]", "Test before an injection that may cause anaphylaxis?|Sensitivity test [TOM p1025]"]),
]
