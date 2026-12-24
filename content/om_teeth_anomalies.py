# -*- coding: utf-8 -*-
"""
TOM Reference Chapter 6 (Teeth Anomalies, PDF p107-147) merged with
DMR Reference Chapter 23 (Dental Anomalies, PDF p449-482).
Every fact carries its book and PDF page. Where the books differ, both versions are kept.
Misprints and doubtful places are kept as printed and marked.

Topics
 1. Dental Anomalies: Causes and Classification
 2. Microdontia and Macrodontia
 3. Gemination, Twinning and Fusion
 4. Concrescence
 5. Talon's Cusp, Cusp of Carabelli, Bolk Cusp and Shovel-Shaped Incisors
 6. Dilaceration
 7. Dens in Dente (Dens Invaginatus)
 8. Dens Evaginatus
 9. Taurodontism
10. Supernumerary Roots and Enamel Pearl
11. Globodontia (Otodental Syndrome)
12. Hypercementosis and Cementicles
13. Missing Teeth: Anodontia, Hypodontia, Oligodontia
14. Hereditary Ectodermal Dysplasia
15. Supernumerary Teeth
16. Natal and Neonatal Teeth; Post-permanent Dentition
17. Amelogenesis Imperfecta
18. Dentinogenesis Imperfecta
19. Osteogenesis Imperfecta and the Teeth
20. Dentin Dysplasia
21. Regional Odontodysplasia (Ghost Teeth)
22. Enamel Hypoplasia: Types, Causes and Management
23. Turner's Hypoplasia
24. Teeth of Congenital Syphilis
25. Dental Fluorosis
26. Premature and Delayed Eruption; Premature Exfoliation
27. Embedded and Impacted Teeth
28. Radiographic Assessment of the Impacted Mandibular Third Molar
29. Ankylosis (Submerged Teeth)
30. Transposition, Eruption Sequestrum and Ectopic Eruption
31. Attrition
32. Abrasion
33. Erosion
34. Abfraction and Comparison of Tooth Wear
35. External Resorption
36. Internal Resorption
37. Discoloration of Teeth: Classification and Causes from Within
38. Tetracycline Staining and Hypoplasia
39. Discoloring Agents, Stains by Color and Management
40. Dentinal Sclerosis, Secondary Dentin, Pulp Stones and Pulpal Sclerosis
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


_CAT = "Oral Medicine: Developmental Disorders"
_PRED = "### Likely Questions (Predicted - No Past University Papers Available)"
_BOOK = "### Likely Questions (The Textbook's Own Questions, TOM p147, Marked TB; Others Predicted)"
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
        "id": "om_m06_" + tid, "title": title, "badge": badge, "category": _CAT,
        "reading_time": f"{max(5, round(words / 90))} min read",
        "key_points": points, "clinical_pearl": pearl, "sections": sections,
        "comparisons": comparisons, "must_draw": must_draw, "viva_questions": _vq(*viva),
    }


_LONG, _SHORT = "15-Mark Essay Model", "Short Essay Model"

CHAPTERS = [
    _topic("classification", "Dental Anomalies: Causes and Classification", _LONG, [
        "An anomaly is a variation from the normal, developmental or acquired (DMR p449).",
        "Developmental: number, size, shape, eruption and structure (DMR p449).",
        "Acquired: changes that start after the tooth has developed (DMR p449).",
        "TOM divides them into developmental and environmental alterations (TOM p107).",
        "Nine groups of causes act during tooth formation (DMR p449)."
    ], "Ask when it happened. A fault during formation is developmental; a change in a finished tooth is acquired (DMR p449).", [
        _lq([("L", "Classify teeth anomalies. Write in detail about amelogenesis imperfecta (TB)."),
             ("S", "(a) Causes of developmental anomalies of teeth; (b) Acquired anomalies of teeth; (c) Environmental tooth alteration."),
             ("B", "(1) Define dental anomaly; (2) Two infections causing tooth anomalies; (3) Four hormonal causes; (4) Four anomalies of shape; (5) Postdevelopmental tooth loss.")],
            [("Dental anomaly", "Dental anomalies as the term indicates is a variation from the normal.", "DMR p449"),
             ("Acquired anomalies", "Acquired anomalies are changes in the dentition that are initiated after development of the tooth as a result of change due to normal function and faulty habits.", "DMR p449")]),
        _sec("2. Classification", """### TOM Reference *(TOM p107)*

| Group | Subgroup | Members |
| :--- | :--- | :--- |
| **Developmental** | Size | Microdontia, macrodontia |
| | Shape | Gemination, twinning, fusion, concrescence, talon cusp, dilaceration, dens in dente, dens evaginatus, hypercementosis, supernumerary roots, paramolar tubercle or Bolk cusp, enamel pearl, globodontia, mulberry molar, Moon's molar, Hutchinson's incisor, Carabelli cusp, shovel-shaped incisor |
| | Number | Anodontia, supernumerary teeth, pre-deciduous dentition |
| | Structure | Amelogenesis imperfecta, dentinogenesis imperfecta, dentin dysplasia, regional odontodysplasia, dentin hypocalcification |
| **Environmental** | Structure defect | Enamel hypoplasia |
| | Disturbance of eruption | Premature and delayed eruption, impacted and embedded teeth, ankylosis, transposition, eruption sequestration, ectopic eruption, premature exfoliation |
| | Postdevelopmental tooth loss | Attrition, abrasion, erosion, internal and external resorption |
| | Discoloration | Extrinsic, bacterial, tobacco, restorative material, medication and chlorhexidine stains; intrinsic stain, erythropoietic porphyria, alkaptonuria, erythroblastosis fetalis, hyperbilirubinemia, trauma, lepromatous leprosy, tetracycline stain |

*Dentin hypocalcification, alkaptonuria and lepromatous leprosy are listed in the outline but are not described in the chapter. Taurodontism is described in the text but is not in the outline.*

### DMR Reference, Table 23.2 *(DMR p449)*
1. **Developmental anomalies:** abnormalities in the **number, size, shape (morphology), eruption** and **structure** of the teeth.
2. **Acquired anomalies:** attrition, abrasion, erosion, resorption (internal, external), secondary dentine, pulp stones, pulpal sclerosis, hypercementosis."""),
        _sec("3. Causes of Developmental Anomalies", """### Table 23.1 *(DMR p449)*

| Cause | Examples |
| :--- | :--- |
| **Infections** | Rubella, influenza |
| **Physical injuries** | Pressure, temperature changes |
| **Hormones** | Diabetes mellitus, hyperthyroidism, hypothyroidism, oral progestins |
| **Nutrition** | Vitamin deficiency, protein deficiency, excess of vitamin A |
| **Respiration** | Hypoxia, carbon dioxide excess |
| **Drugs and chemicals** | Miscellaneous |
| **Maternal diseases and defects** | Emotional disturbances, stress, uterine tumors |
| **Embryonic defects** | Abnormalities of the ovum or semen, antigen antibody reactions |
| **Genetic** | Hereditary |"""),
        _sec("4. How the Two Books Differ", """* **Hypercementosis:** a disturbance of **shape** in TOM (p107), an **acquired** anomaly in DMR (p449).
* **Eruption disturbances:** **environmental** in TOM (p107), **developmental** in DMR (p449).
* **Secondary dentine, pulp stones and pulpal sclerosis:** only in the DMR list (p449).
* **Discoloration:** a separate group only in TOM (p107)."""),
    ], [
        _cmp("Developmental versus Acquired Anomalies (DMR p449)", "Point|Developmental|Acquired", "Time|During formation of the tooth|After the tooth has developed", "Cause|Infection, injury, hormones, nutrition, genes|Normal function and faulty habits", "Examples|Gemination, amelogenesis imperfecta|Attrition, abrasion, erosion"),
        _cmp("TOM versus DMR Classification (TOM p107, DMR p449)", "Point|TOM|DMR", "Main groups|Developmental and environmental|Developmental and acquired", "Hypercementosis|Shape|Acquired", "Eruption faults|Environmental|Developmental"),
    ], "Tree with two branches, developmental and acquired, and the members under each.", [
        "Define dental anomaly.|A variation from the normal [DMR p449]",
        "What are acquired anomalies?|Changes initiated after development of the tooth, from normal function and faulty habits [DMR p449]",
        "Name the five developmental groups in DMR.|Number, size, shape, eruption and structure [DMR p449]",
        "What are the two main groups in TOM?|Developmental and environmental tooth alteration [TOM p107]",
        "Two infections that disturb tooth formation?|Rubella and influenza [DMR p449]",
        "Hormonal causes?|Diabetes mellitus, hyperthyroidism, hypothyroidism and oral progestins [DMR p449]",
        "Nutritional causes?|Vitamin deficiency, protein deficiency and excess of vitamin A [DMR p449]",
        "Respiratory causes?|Hypoxia and carbon dioxide excess [DMR p449]",
        "Maternal causes?|Emotional disturbances, stress and uterine tumors [DMR p449]",
        "Embryonic defects that act as causes?|Abnormal ovum or semen and antigen antibody reactions [DMR p449]",
        "Name four structural anomalies.|Amelogenesis imperfecta, dentinogenesis imperfecta, dentin dysplasia and regional odontodysplasia [TOM p107]",
        "What is postdevelopmental tooth loss?|Attrition, abrasion, erosion and internal or external resorption [TOM p107]",
        "Where does each book place hypercementosis?|TOM under shape, DMR under acquired anomalies [TOM p107, DMR p449]",
        "Which acquired changes involve the pulp?|Secondary dentine, pulp stones and pulpal sclerosis [DMR p449]"]),

    _topic("microdontia_macrodontia", "Microdontia and Macrodontia", _LONG, [
        "Microdontia: teeth smaller than normal, autosomal dominant with incomplete penetrance (TOM p107).",
        "True generalized, relative generalized and localized or single tooth (TOM p107-108, DMR p454-455).",
        "Peg-shaped lateral is a common localized microdontia (TOM p108).",
        "Microdont molars lose cusps: lower five to four, upper four to three (TOM p108, DMR p455).",
        "Macrodontia: pituitary gigantism, facial hemihypertrophy; crowding and impaction (TOM p108, DMR p454)."
    ], "Before calling teeth small or large, look at the jaw. In the relative types the jaw is the odd one, not the teeth (TOM p107-108, DMR p454-455).", [
        _lq([("L", "Describe the anomalies of size of teeth: types, causes, clinical and radiographic features and management."),
             ("S", "(a) Microdontia; (b) Macrodontia; (c) Peg-shaped lateral; (d) Relative microdontia and relative macrodontia."),
             ("B", "(1) Define microdontia; (2) Synonyms of macrodontia; (3) Three conditions with true generalized microdontia; (4) Hemihypertrophy and the teeth; (5) Change of cusps in microdont molars.")],
            [("Microdontia", "It refers to teeth that are smaller than normal.", "TOM p107"),
             ("Macrodontia", "These are the teeth which are larger than normal.", "TOM p108"),
             ("Peg-shaped lateral", "One of the common forms of localized microdontia is peg-shaped lateral in which the mesial and distal sides converge or taper incisally, forming peg-shaped or cone-shaped crown", "TOM p108")]),
        _sec("2. Types and Causes", """A positive correlation exists between **tooth size** (mesiodistal by buccolingual diameter) and **body height** *(DMR p454)*.

### Types *(TOM p107-108, DMR p454-455)*

| Type | Microdontia | Macrodontia (megadontia, megalodontia) |
| :--- | :--- | :--- |
| **True generalized** | All teeth smaller: pituitary dwarfism, Down's syndrome, congenital heart disease | All teeth larger: pituitary gigantism |
| **Relative generalized** | Normal or slightly small teeth in jaws somewhat larger than normal; hereditary; spacing | Normal or slightly large teeth in a smaller jaw |
| **Localized or single tooth** | Peg lateral, third molar, supernumerary teeth; TOM links it with congenital heart disease, Down's syndrome and progeria | One or more large teeth in a normal dentition |

* **DMR adds for macrodontia:** **localized true macrodontia** in hemihypertrophy of the face, and **macrodontia of a single tooth** with a **hemangioma** *(DMR p454)*.
* **Inheritance of microdontia:** usually autosomal dominant with incomplete penetrance *(TOM p107)*.

### Causes of Macrodontia *(TOM p108)*
* **Facial hemihypertrophy:** half of the teeth, in a unilateral distribution, are affected.
* **Gigantism:** generalized overgrowth of the body.
* **Genetic** components."""),
        _sec("3. Clinical Features", """### Microdontia *(TOM p108, DMR p455)*
* **Site:** maxillary lateral incisors and third molars most often. Supernumerary teeth are frequently small. *(The TOM summary box says maxillary laterals and canines.)*
* It **rarely involves the entire dentition**; usually a single tooth or a group *(DMR p455)*.
* **Peg-shaped lateral:** mesial and distal sides taper incisally into a cone.
* **Molars:** mandibular molar goes from **five to four** cusps, maxillary molar from **four to three**.

### Macrodontia *(TOM p108, DMR p454)*
* Large teeth, apparent on examination. Rarely the entire dentition.
* **Crowding and malocclusion.**
* **Impaction**, as space is less."""),
        _sec("4. Radiographic Features and Differential Diagnosis", """### Radiographic Features
* **Microdontia:** the film shows the size of both erupted and unerupted teeth *(TOM p108)*. The shape may be normal but is more often malformed *(DMR p455)*.
* **Macrodontia:** increased size of erupted and unerupted teeth, crowding, impaction of other teeth; shape usually normal, sometimes mildly distorted *(DMR p454)*.

### Differential Diagnosis
* **Macrodontia versus fusion:** in fusion there is a **missing tooth** *(DMR p454)*.
* **Macrodontia versus gemination:** all teeth may be present, but there is evidence of a **division or cleft** of the crown or root *(DMR p454)*.
* **Microdontia:** number and distribution may suggest a syndrome, such as **congenital heart disease** or **progeria** *(DMR p455)*.

**Diagnosis** is clinical, from the size of the tooth *(TOM p108)*."""),
        _sec("5. Management", """* **Microdontia:** crown and bridge work for esthetics *(TOM p108)*; restorative or prosthetic treatment for a more normal appearance *(DMR p455)*.
* **Macrodontia:** orthodontic treatment if necessary; extraction if impacted *(TOM p108)*. DMR: no treatment except orthodontics for malocclusion *(p454)*."""),
    ], [
        _cmp("Microdontia versus Macrodontia (TOM p107-108, DMR p454-455)", "Feature|Microdontia|Macrodontia", "Size|Smaller than normal|Larger than normal", "True generalized cause|Pituitary dwarfism|Pituitary gigantism", "Relative type|Normal teeth, large jaw|Normal teeth, small jaw", "Effect|Spacing|Crowding, impaction", "Treatment|Crown and bridge|Orthodontics, extraction if impacted"),
        _cmp("True versus Relative Generalized (TOM p107-108)", "Point|True|Relative", "Teeth|Abnormal size|Normal or nearly normal", "Jaw|Normal|Abnormal size"),
    ], "Three jaws side by side: normal teeth, small teeth with spaces and a peg lateral, large teeth crowded.", [
        "Define microdontia.|Teeth that are smaller than normal [TOM p107]",
        "How is microdontia inherited?|Autosomal dominant with incomplete penetrance [TOM p107]",
        "Conditions with true generalized microdontia?|Pituitary dwarfism, Down's syndrome and congenital heart disease [TOM p107]",
        "What is relative generalized microdontia?|Normal or slightly small teeth in jaws larger than normal [TOM p107]",
        "Which teeth are most often microdont?|Maxillary lateral incisors and third molars [TOM p108]",
        "What is a peg-shaped lateral?|A lateral incisor whose mesial and distal sides taper incisally to a cone [TOM p108]",
        "How do cusps change in microdont molars?|Lower molars go from five to four, upper from four to three [TOM p108, DMR p455]",
        "Synonyms of macrodontia?|Megadontia and megalodontia [TOM p108]",
        "Cause of true generalized macrodontia?|Pituitary gigantism [TOM p108, DMR p454]",
        "What does facial hemihypertrophy do to the teeth?|Half of the teeth, on one side, become large [TOM p108]",
        "Which lesion may go with macrodontia of a single tooth?|Hemangioma [DMR p454]",
        "Complications of macrodontia?|Crowding, malocclusion and impaction [TOM p108, DMR p454]",
        "How do you tell macrodontia from fusion?|In fusion a tooth is missing from the count [DMR p454]",
        "Which body measure goes with tooth size?|Body height [DMR p454]",
        "Management of a peg lateral?|Crown for esthetic rehabilitation [TOM p108]"]),

    _topic("gemination_fusion", "Gemination, Twinning and Fusion", _LONG, [
        "Gemination: one germ tries to divide; bifid crown on a single root (TOM p108-109).",
        "Fusion (synodontia): union of two germs at the level of dentin (TOM p109).",
        "Count rule: gemination gives a normal count, fusion one tooth less (TOM p109, DMR p457).",
        "Twinning: complete cleavage giving a mirror image extra tooth (TOM p109).",
        "Both are more common in deciduous teeth (TOM p109, DMR p455, p457)."
    ], "Count the big tooth as one. Full number: gemination. One short: fusion. The rule fails when a normal tooth fuses with a supernumerary (TOM p109, DMR p455, p457).", [
        _lq([("L", "Describe gemination and fusion: etiology, clinical features, radiographic features, differential diagnosis and management."),
             ("S", "(a) Gemination (TB); (b) Fusion; (c) Twinning; (d) Differences between gemination and fusion."),
             ("B", "(1) Define gemination; (2) Synonym of fusion; (3) At which tissue level does fusion occur; (4) Tooth count rule; (5) Which stage of growth is disturbed in gemination.")],
            [("Gemination", "It refers to the process whereby, single tooth germ invaginates resulting in incomplete formation of two teeth that may appear as bifid crown on single root.", "TOM p108"),
             ("Gemination (DMR)", "It is a rare anomaly where the tooth bud of a single tooth attempts to divide.", "DMR p456"),
             ("Twinning", "It indicates cleavage of tooth germ, which results in formation of supernumerary teeth that are mirror image or near image of the tooth from which it have developed.", "TOM p109"),
             ("Fusion", "It represents the embryonic union of normally separated tooth germs. It represents junction at the level of dentin between juxtaposed normal tooth germs.", "TOM p109"),
             ("Fusion (DMR)", "This results from the combining of adjacent tooth germs, before calcification.", "DMR p455")]),
        _sec("2. Etiology and Pathogenesis", """### Gemination
* Occurs in the **proliferation stage** of the growth cycle of the tooth. Hereditary and familial tendency *(TOM p108)*.
* May give an invagination of the crown with partial division or, rarely, complete division through crown and root *(DMR p456-457)*.
* **Name:** DMR uses gemination and twinning as one heading *(p456)*; TOM keeps **twinning** for complete cleavage into an extra tooth *(p109)*.

### Fusion *(TOM p109, DMR p455)*
* **Genetic:** autosomal dominant with reduced penetrance.
* **Physical:** force or pressure during development brings the germs into contact.
* Two germs lie close, expand, touch and fuse to varying degrees. It is **total or partial** depending on the stage of odontogenesis and the proximity of the teeth."""),
        _sec("3. Clinical Features", """### Gemination *(TOM p108-109, DMR p457)*
* **Sex:** equal.
* **Site:** deciduous mandibular incisors and permanent maxillary incisors. DMR: more common in primary teeth, incisor region.
* **Crown:** bifid on a single root, wider than normal, with a **shallow groove** from the incisal edge to the cervical region.
* **Number:** neither increased nor decreased.
* Enamel or dentin may be **hypoplastic or hypocalcified**.
* **Complications:** caries in hypoplastic areas and along the division, pulpal infection, malocclusion and periodontal disease.

### Fusion *(TOM p109, DMR p455)*
* **Sex:** 1:1. **Site:** anterior teeth; deciduous more than permanent.
* May join a normal tooth and a supernumerary, such as a **mesiodens** or **distomolar**.
* Tooth is **almost twice** the normal size, with or without a bifid crown; or a large crown with an incisocervical groove of varying depth.
* Root canals may be **separate or fused**.
* **Problems:** appearance, spacing, periodontal conditions and caries. Fewer teeth in the arch.
* When deciduous teeth fuse, the permanent successor may be absent. If the **deciduous canine and lateral** fuse, the **permanent lateral** is missing *(DMR p455)*."""),
        _sec("4. Radiographic Features and Differential Diagnosis", """### Gemination *(TOM p109, DMR p457)*
* Cleft and invagination are outlined by **radiopaque enamel**, which makes them stand out.
* **Pulp chamber:** single, enlarged, may be partly divided.
* A geminated premolar (rare) may look like a **molar** with an enlarged crown and two roots.

### Fusion *(TOM p109, DMR p456)*
* The true nature and extent of the union are clearer on the film.
* Unusual shape of the pulp chamber, root canal or crown.

### Differential Diagnosis *(TOM p109, DMR p456-457)*
* **Fusion:** two separate root canals, with one or two roots; a tooth is missing.
* **Gemination:** enlarged, perhaps partly divided pulp chamber in a bifid crown; full complement of teeth.
* **Macrodontia** is also considered in fusion."""),
        _sec("5. Management", """### Gemination *(TOM p109, DMR p457)*
1. **Reshape and restore** the crown after removing the affected structure.
2. **Periodic disking** to reduce the mesiodistal width.
3. Final **jacket crown** preparation.
4. A deciduous tooth may be extracted. Otherwise keep under observation for complications.

### Fusion *(TOM p109, DMR p456)*
1. Study the morphology on a radiograph before **endodontic treatment**.
2. Then reshape with a restoration that copies **two independent crowns**.
3. **Extraction, separation outside the mouth and immediate replantation** is also possible.
4. Deciduous teeth may be retained. Before extracting, **confirm the successor** on a film."""),
    ], [
        _cmp("Gemination versus Fusion (TOM p108-109, DMR p455-457)", "Feature|Gemination|Fusion", "Origin|One germ divides|Two germs unite", "Tooth count|Normal|One less, unless a supernumerary is involved", "Root canal|Usually one|Separate or fused", "Pulp chamber|Single, enlarged|Unusual shape", "Size|Wide crown with groove|Almost twice normal"),
        _cmp("Gemination versus Twinning in TOM (TOM p108-109)", "Point|Gemination|Twinning", "Division|Incomplete|Complete", "Result|Bifid crown on one root|Extra tooth, mirror image", "Tooth count|Normal|Increased"),
    ], "Two rows: one germ splitting to a bifid crown on one root; two germs joining at dentin with two canals. Write the tooth count beside each.", [
        "Define gemination.|A single tooth germ invaginates, giving incomplete formation of two teeth, seen as a bifid crown on a single root [TOM p108]",
        "At which stage does gemination occur?|Proliferation stage [TOM p108]",
        "Common sites of gemination?|Deciduous mandibular incisors and permanent maxillary incisors [TOM p108]",
        "Pulp chamber in gemination?|Single and enlarged, may be partly divided [TOM p109, DMR p457]",
        "What is twinning in TOM?|Cleavage of a germ into a supernumerary mirror image tooth [TOM p109]",
        "Synonym of fusion?|Synodontia [TOM p109, DMR p455]",
        "At which tissue level is fusion?|Dentin [TOM p109]",
        "When does fusion happen, in DMR?|Before calcification [DMR p455]",
        "How is fusion inherited?|Autosomal dominant with reduced penetrance [TOM p109]",
        "Tooth count in gemination and in fusion?|Normal in gemination, one less in fusion [TOM p109, DMR p457]",
        "When does the count rule fail?|When a normal tooth fuses with a supernumerary tooth [DMR p455]",
        "What happens if a deciduous canine and lateral fuse?|The permanent lateral incisor is missing [DMR p455]",
        "What may a geminated premolar look like?|A molar with a large crown and two roots [DMR p457]",
        "Why is caries common in these teeth?|Hypoplastic areas and division lines are susceptible [TOM p109]",
        "How is a fused tooth managed?|Endodontic treatment, then reshape as two crowns; or extract, separate and replant [TOM p109]"]),

    _topic("concrescence", "Concrescence", _SHORT, [
        "Roots of two or more teeth united by cementum below the cementoenamel junction (TOM p110).",
        "Also called false gemination (TOM p110).",
        "True: during development. Acquired: after development (TOM p110, DMR p456).",
        "Maxillary second and third molars; often third molar with a supernumerary (TOM p110, DMR p456).",
        "Films may not separate it from close or superimposed teeth (TOM p110, DMR p456)."
    ], "Suspect it before extracting an upper molar whose roots seem to touch the next tooth; two teeth may come out together (inference from TOM p110-111, DMR p456).", [
        _lq([("S", "(a) Concrescence; (b) True and acquired concrescence."),
             ("B", "(1) Define concrescence; (2) Synonym; (3) Commonest site; (4) Which tissue joins the teeth; (5) Why is it important before extraction.")],
            [("Concrescence", "It is a form of fusion that occurs after the root and other major parts involved in teeth are formed or when the roots of two or more teeth are united by cementum, below the cementoenamel junction", "TOM p110"),
             ("Concrescence (DMR)", "It occurs when the roots of two or more teeth are united by cementum.", "DMR p456")]),
        _sec("2. Types and Etiology", """### Types *(TOM p110, DMR p456)*
* **True concrescence:** the roots join **during** development.
* **Acquired concrescence:** the roots join **after** development.

### Etiology
* **Developmental:** space restriction lets cementum extend between close roots *(TOM p110)*.
* **Inflammatory:** root damage is repaired by cementum *(TOM p110)*.
* **Trauma**, and overcrowding with resorption of interdental bone *(TOM p110)*.
* **Distal inclination** of a molar crown brings cementum into contact *(TOM p110)*.
* DMR: cause unknown; space restriction, local trauma, excessive occlusal force or local infection are suspected *(p456)*."""),
        _sec("3. Clinical Features", """* **Sex:** 1:1. Primary or secondary teeth *(TOM p110, DMR p456)*.
* **Site:** maxillary second and third molars *(TOM p110)*; maxillary molars, especially a third molar and a supernumerary *(DMR p456)*.
* Usually **two teeth**, fused by cementum *(TOM p110)*.
* Teeth may fail to erupt or erupt incompletely; malocclusion or impaction *(TOM p110)*."""),
        _sec("4. Radiographic Features and Differential Diagnosis", """* The film shows the union and its extent *(TOM p110, DMR p456)*.
* It cannot always separate concrescence from **teeth in close contact** or **superimposed** teeth. Take **additional projections at different angles** *(DMR p456)*.
* **Fusion:** if the roots are joined it is hard to say whether by cementum or dentin *(TOM p110, DMR p456)*."""),
        _sec("5. Management", """* It matters only when **extraction** is planned *(DMR p456)*.
* Be careful during extraction, endodontic and periodontal treatment, as it is easily misread on the film *(TOM p110-111)*."""),
    ], [
        _cmp("Fusion versus Concrescence (TOM p109-110, DMR p455-456)", "Feature|Fusion|Concrescence", "Tissue joined|Dentin|Cementum", "Time|Before calcification|After the roots form", "Crowns|Often joined or large|Separate", "Site|Anterior teeth|Maxillary molars"),
        _cmp("True versus Acquired Concrescence (TOM p110, DMR p456)", "Point|True|Acquired", "Time|During development|After development", "Likely cause|Lack of space|Trauma, infection, repair"),
    ], "Second and third maxillary molars with separate crowns, roots joined by a band of cementum.", [
        "Define concrescence.|Union of the roots of two or more teeth by cementum below the cementoenamel junction [TOM p110]",
        "Synonym of concrescence?|False gemination [TOM p110]",
        "What is true concrescence?|Roots joined during development [TOM p110, DMR p456]",
        "What is acquired concrescence?|Roots joined after development [TOM p110, DMR p456]",
        "Commonest site?|Maxillary second and third molars [TOM p110]",
        "Which pair does DMR stress?|A third molar and a supernumerary [DMR p456]",
        "Sex ratio?|1:1 [TOM p110]",
        "Four suspected causes in DMR?|Space restriction, local trauma, excessive occlusal force and local infection [DMR p456]",
        "How does tilting of a molar cause it?|Distal inclination brings the cementum of two teeth into contact [TOM p110]",
        "Why is one film not enough?|Close contact and superimposition look the same [TOM p110, DMR p456]",
        "What extra films help?|Projections at different angles [DMR p456]",
        "How does it differ from fusion?|Union by cementum, not dentin [TOM p110, DMR p456]",
        "When is it clinically important?|When extraction is contemplated [DMR p456]",
        "How does it affect eruption?|Teeth may fail to erupt or erupt incompletely [TOM p110]"]),

    _topic("accessory_cusps", "Talon's Cusp, Cusp of Carabelli, Bolk Cusp and Shovel-Shaped Incisors", _LONG, [
        "Talon's cusp: hyperplasia of the cingulum of an incisor, T-shaped (TOM p111, DMR p461).",
        "Linked with Rubinstein-Taybi and Sturge-Weber syndromes (TOM p111).",
        "The developmental groove beside it decays easily (TOM p111, DMR p461).",
        "Carabelli: mesiopalatal cusp of upper molars; protostylid is the lower counterpart (TOM p111).",
        "Bolk cusp: buccal surface of the mesiobuccal cusp (TOM p116)."
    ], "A talon cusp on a film can pass for an unerupted supernumerary. Shift the tube and see whether it moves with the incisor (TOM p111, DMR p461).", [
        _lq([("L", "Describe talon's cusp: definition, pathogenesis, clinical and radiographic features, differential diagnosis and management."),
             ("S", "(a) Talon's cusp; (b) Cusp of Carabelli; (c) Shovel-shaped incisor; (d) Paramolar tubercle."),
             ("B", "(1) Syndromes with talon's cusp; (2) What is a protostylid; (3) Composition of a talon cusp; (4) Why a talon cusp decays; (5) Which lobe forms the talon cusp.")],
            [("Talon's cusp", "It projects lingually from cingulum area of maxillary and mandibular teeth or it is an anomalous hyperplasia of cingulum on the lingual surface of maxillary and mandibular incisors, resulting in the formation of supernumerary cusp.", "TOM p111"),
             ("Talons cusp (DMR)", "It is an anomalous hyperplasia of the cingulum of a maxillary or mandibular incisor.", "DMR p461"),
             ("Cusp of Carabelli", "It is an accessory lingual cusp located on the mesiopalatal cusp of maxillary second deciduous molars and 1st, 2nd and 3rd permanent molars", "TOM p111"),
             ("Shovel-shaped incisor", "The shovel shape is manifested by the prominence of the mesial and distal marginal ridges which enclose a central fossa on the lingual surface of incisor teeth.", "TOM p115")]),
        _sec("2. Pathogenesis and Structure", """* **Focal proliferation** of tissue during development, or **exuberant development of the fourth lobe** (cingulum) *(TOM p111)*.
* **Composition:** normal enamel and dentin; a pulp horn **may or may not** be present *(TOM p111, DMR p461)*."""),
        _sec("3. Clinical Features of Talon's Cusp", """* **Sex and dentition:** either sex, both dentitions; a rare anomaly *(TOM p111, DMR p461)*.
* **Site:** maxillary lateral or central incisor most often *(TOM p111)*.
* **Appearance:** like an **eagle's talon**; **T-shaped** from the incisal edge, the top of the T being the incisal edge *(TOM p111, DMR p461)*.
* **Size:** from a prominent cingulum to a cusp reaching the incisal edge *(DMR p461)*.
* Blends smoothly with the tooth, except for a **deep developmental groove** *(TOM p111, DMR p461)*.
* **Problems:** esthetics, caries, occlusal interference *(TOM p111)*.
* **Syndromes:** Rubinstein-Taybi and Sturge-Weber *(TOM p111)*."""),
        _sec("4. Radiographic Features and Differential Diagnosis", """* Superimposed on the incisor, with a **smooth outline** and a layer of normal enamel *(TOM p111, DMR p461)*.
* Visible **before eruption**, when it may simulate a supernumerary tooth *(DMR p461)*.
* The film **may not reveal a pulp horn** *(DMR p461)*.
* **Supernumerary tooth:** separate it by the **tube shift**, parallax or buccal object technique *(TOM p111, DMR p461)*."""),
        _sec("5. Management of Talon's Cusp", """1. **Prophylactic restoration** or sealing of the groove to avoid early caries *(TOM p111)*.
2. **Periodic grinding** keeps the pulp vital. Coat the exposed dentin with a desensitizing agent such as **fluoride varnish** *(TOM p111)*.
3. **Removal of the cusp followed by endodontic therapy**; pulpectomy can be done *(TOM p111)*.
4. Resin crown, and in some cases extraction *(TOM p111)*.
5. DMR: treat a large cusp for malocclusion or esthetics; endodontic treatment if the groove decays *(p461)*."""),
        _sec("6. Other Accessory Cusps and Crown Shapes", """| Anomaly | What it is | Points |
| :--- | :--- | :--- |
| **Cusp of Carabelli** | Accessory lingual cusp on the mesiopalatal cusp of maxillary second deciduous molars and permanent first, second and third molars | Unilateral or bilateral; size varies widely *(TOM p111)* |
| **Protostylid** | Similar accessory cusp, occasionally on a mandibular permanent or deciduous molar | *(TOM p111)* |
| **Paramolar tubercle (Bolk cusp)** | Nodular elevation | Most often on the buccal surface of the mesiobuccal cusp, permanent and primary molars *(TOM p116)* |
| **Shovel-shaped incisor** | Prominent mesial and distal marginal ridges around a central lingual fossa | More in maxillary teeth; often a short root *(TOM p115)* |"""),
    ], [
        _cmp("Talon Cusp versus Dens Evaginatus (TOM p111, p114-115)", "Feature|Talon's cusp|Dens evaginatus", "Teeth|Incisors|Premolars, molars", "Surface|Lingual, from the cingulum|Occlusal, between the cusps", "Shape|T-shaped|Tubercle or globule", "Danger|Caries in the groove|Wear or fracture exposes the pulp"),
        _cmp("Accessory Molar Cusps (TOM p111, p116)", "Cusp|Jaw|Surface", "Carabelli|Maxilla|Mesiopalatal cusp", "Protostylid|Mandible|Accessory cusp of molars", "Bolk|Molars|Buccal surface of the mesiobuccal cusp"),
    ], "Palatal view of an incisor with a T-shaped cusp and groove, beside an upper molar with a cusp of Carabelli.", [
        "Define talon's cusp.|Anomalous hyperplasia of the cingulum of an incisor forming a supernumerary cusp [TOM p111, DMR p461]",
        "Which lobe is overdeveloped?|The fourth lobe, the cingulum [TOM p111]",
        "Commonest tooth?|Maxillary lateral or central incisor [TOM p111]",
        "What shape is it?|T-shaped, like an eagle's talon [TOM p111]",
        "What forms the top of the T?|The incisal edge [DMR p461]",
        "Associated syndromes?|Rubinstein-Taybi and Sturge-Weber [TOM p111]",
        "What tissues does it contain?|Normal enamel and dentin, with or without a pulp horn [TOM p111, DMR p461]",
        "What may it mimic before eruption?|A supernumerary tooth [DMR p461]",
        "How do you separate the two?|Tube shift or buccal object technique [TOM p111, DMR p461]",
        "Why restore the groove early?|It is caries prone [TOM p111, DMR p461]",
        "Why grind the cusp in stages?|To maintain the vitality of the tooth [TOM p111]",
        "What is put on ground dentin?|A desensitizing agent such as fluoride varnish [TOM p111]",
        "Where is the cusp of Carabelli?|On the mesiopalatal cusp of maxillary molars [TOM p111]",
        "What is a protostylid?|An accessory cusp on a mandibular molar [TOM p111]",
        "What is a Bolk cusp?|A paramolar tubercle on the buccal surface of the mesiobuccal cusp [TOM p116]",
        "Describe a shovel-shaped incisor.|Prominent marginal ridges enclosing a central lingual fossa [TOM p115]"]),

    _topic("dilaceration", "Dilaceration", _SHORT, [
        "A sharp bend or curve in the root or crown (TOM p111, DMR p458).",
        "Mechanical trauma to the calcified part of a partly formed tooth (TOM p111, DMR p458).",
        "Site: maxillary incisors in TOM (p112), permanent maxillary molars in DMR (p458).",
        "Bend toward the film or tube: round opacity with a dark center, the bull's eye (DMR p458).",
        "Makes extraction and root canal treatment difficult (TOM p113, DMR p459)."
    ], "A bull's eye at the apex is a root bent straight at you, not a lesion. The ligament space forms the halo around it (TOM p112, DMR p458-459).", [
        _lq([("L", "Describe dilaceration: etiology, clinical features, radiographic features, differential diagnosis and management."),
             ("S", "(a) Dilaceration; (b) Bull's eye appearance."),
             ("B", "(1) Define dilaceration; (2) Cause; (3) What casts the dark center of the bull's eye; (4) Three differential diagnoses; (5) Problem at extraction.")],
            [("Dilaceration", "It refers to angulations or sharp bends or curve in the roots and crowns of the teeth.", "TOM p111"),
             ("Dilaceration (DMR)", "It is a disturbance in tooth formation that produces a sharp bend or curve in the tooth.", "DMR p458")]),
        _sec("2. Etiology", """* **Trauma:** a blow displaces the calcified portion of a partly formed tooth. The part formed afterwards grows in a different direction *(TOM p111, DMR p458)*.
* **Developmental defect** in some cases *(TOM p111)*."""),
        _sec("3. Clinical Features", """* **Sex:** equal *(TOM p112)*.
* **Site: permanent maxillary molars** *(DMR p458)*; TOM prints maxillary incisors *(p112)*.
* The bend is anywhere: cervical, midway along the root or at the apex *(TOM p112)*.
* A sharp angle may stop the tooth from erupting *(TOM p112, DMR p458)*.
* **Crown** dilaceration is seen in the mouth; **root** dilaceration is not *(DMR p458)*."""),
        _sec("4. Radiographic Features", """* **Mesial or distal bend:** clearly seen *(TOM p112, DMR p458)*.
* **Buccal or lingual bend:** the ray runs along the bent part. It appears at the apical end as a **round opaque area with a dark center** (apical foramen and root canal): the **bull's eye appearance** *(TOM p112, DMR p458)*.
* The ligament space around it is a **radiolucent halo**, and this part is **more opaque** than the rest of the root *(DMR p458-459)*.
* In the maxilla the geometry of projection may hide the bend *(DMR p459)*.
* Faulty resorption of the deciduous tooth may delay eruption of the permanent one *(TOM p112)*."""),
        _sec("5. Differential Diagnosis and Management", """### Differential Diagnosis
* **Fused roots:** two different root canals are found *(TOM p112)*.
* **Condensing osteitis:** the tooth is non-vital *(TOM p113)*.
* **Dense bone island** *(DMR p459)*.
* Take radiographs from **different angles** *(DMR p459)*.

### Management *(TOM p113, DMR p459)*
* Restore a dilacerated crown for esthetics and function, and to prevent caries and periodontal disease.
* Expect a **difficult extraction** or root canal treatment."""),
    ], [
        _cmp("Direction of the Bend and the Film (TOM p112, DMR p458)", "Bend|What the film shows", "Mesial or distal|The curve itself", "Buccal or lingual|Bull's eye with a radiolucent halo"),
        _cmp("Dilaceration versus Look-alikes (TOM p112-113, DMR p459)", "Lesion|Clue", "Fused roots|Two root canals", "Condensing osteitis|Non-vital tooth", "Dense bone island|Separates from the root when the angle is changed (extra)"),
    ], "Left: root bent distally. Right: root bent toward the viewer, drawn as a bull's eye with a dark center and a halo.", [
        "Define dilaceration.|Angulation, sharp bend or curve in the root or crown of a tooth [TOM p111]",
        "Main cause?|Mechanical trauma to the calcified portion of a partly formed tooth [TOM p111, DMR p458]",
        "Commonest site in TOM?|Maxillary incisors [TOM p112]",
        "Commonest site in DMR?|Permanent maxillary molars [DMR p458]",
        "Where along the tooth can the bend be?|Cervical part, midroot or apex [TOM p112]",
        "Which dilaceration is seen in the mouth?|Crown dilaceration [DMR p458]",
        "What is the bull's eye appearance?|A round opacity with a dark center, from a root bent buccally or lingually [DMR p458]",
        "What makes the dark center?|Apical foramen and root canal [DMR p458]",
        "What makes the halo?|Periodontal ligament space [TOM p112, DMR p458-459]",
        "Why is the bent segment more opaque?|The ray passes along its length [DMR p458-459]",
        "How do fused roots differ?|Two different root canals are seen [TOM p112]",
        "How does condensing osteitis differ?|The tooth is non-vital [TOM p113]",
        "How is the diagnosis confirmed?|Films from different angles [DMR p459]",
        "Clinical importance?|Difficult extraction and root canal treatment [TOM p113, DMR p459]"]),

    _topic("dens_invaginatus", "Dens in Dente (Dens Invaginatus)", _LONG, [
        "Infolding of the outer tooth surface into its interior before calcification (TOM p113).",
        "Synonyms: dens invaginatus, dilated composite odontome, gestant odontome (TOM p113).",
        "Maxillary lateral incisor, then central; often bilateral (TOM p113, DMR p460).",
        "Coronal type is lined by enamel, radicular type by cementum (TOM p113, DMR p459).",
        "Radicular type: inverted open umbrella (TOM p114)."
    ], "A deep pit on an upper lateral with a dead pulp and no caries: fine canals run from the pit to the pulp (DMR p460).", [
        _lq([("L", "Describe dens in dente: etiopathogenesis, classification, clinical features, radiographic features and management."),
             ("S", "(a) Dens in dente (TB); (b) Radicular dens invaginatus; (c) Theories of dens invaginatus."),
             ("B", "(1) Synonyms of dens in dente; (2) Oehlers' types; (3) Inverted open umbrella; (4) Lining of the two types; (5) Dilated odontome.")],
            [("Dens in dente", "Infolding of the outer surface of the tooth into its interior surface occurs. It is a developmental variation which is thought to arise as a result of an invagination in the surface of crown before calcification.", "TOM p113"),
             ("Coronal dens invaginatus", "It is anomalous infolding of enamel organ into dental papilla. It results in the folding of hard tissue within the tooth, characterized by enamel lining the fold and covering the dentin peripheral to it", "TOM p113"),
             ("Radicular dens invaginatus", "It is a result of invagination of Hertwig's epithelial root sheath, resulting in accentuation of normal longitudinal root grooves. It is lined by cementum.", "TOM p113")]),
        _sec("2. Etiopathogenesis", """*(TOM p113)*

| Theory | Author | Idea |
| :--- | :--- | :--- |
| **Focal growth retardation** | Kronfeld | Part of the enamel organ stays behind while the rest grows around it |
| **Active proliferation** | Swanson and McCarthy | Inner epithelium proliferates apically into the dental papilla, as a sort of adenoma |
| **Continued differentiation** | Rabinowitch | Some cells of the inner enamel epithelium go on differentiating |
| **Increased pressure** | Study | Vessels are squeezed at the narrowing entrance; venous pressure and transudation expand the invagination |
| **Local causes** | | Infection or trauma of the deciduous predecessor, pressure on the growing tooth |"""),
        _sec("3. Classification", """### First: by Site *(TOM p113, DMR p459)*
* **Coronal:** enamel organ folds into the dental papilla; fold lined by **enamel**.
* **Radicular:** Hertwig's root sheath folds in; lined by **cementum**. The sheath may bud off a sac, leaving a circumscribed cementum defect.
* **Dilated odontome:** the most extreme form *(DMR p459)*.

### Second: Oehlers (Printed Ohler) *(TOM p113)*
* **Type I:** limited to the crown.
* **Type II:** extends to the cementoenamel junction.
* **Type III:** extends beyond the cementoenamel junction; common in the second premolar, into the periapical tissue or the periodontal ligament.

### Third: Aguilo et al *(TOM p113)*

| Type | Crown | Root |
| :--- | :--- | :--- |
| **I** | Large, bifid, incisal notch, bifid pulp chamber | Single |
| **II** | Large, no groove | Large, single wide canal |
| **III** | Two fused crowns, vertical groove, separate chambers | Single, conical |
| **IV** | Two fused crowns, vertical groove | Two fused roots; cervical parts joined along the pulp chamber |

*This third scheme describes double teeth (gemination and fusion), although the book prints it here. Kept as printed and marked doubtful.*"""),
        _sec("4. Clinical Features", """### Coronal *(TOM p113, DMR p460)*
* Children and adolescents; more in **females**.
* **Site:** permanent maxillary lateral, then central. TOM next lists the lower incisor or cuspid; DMR next lists premolars and canine, seldom posterior teeth. Frequently **bilateral**.
* Cingulum may be greatly magnified, up to the incisal edge; labial face bulbous; crown conical or irregular.
* **Mild:** deep pit in the cingulum. **Moderate:** enamel pocket with dentin around it; food packs in, causing caries and pulp infection. **Severe:** invagination nearly to the apex.
* **Fine canals** join the invagination and the pulp, so pulp disease can occur **without caries** *(DMR p460)*.

### Radicular *(TOM p113-114)*
* Rare, usually **unilateral**. Mandibular first premolar, upper lateral incisor, second molar.
* Crown small, short and conical with a tiny orifice at its summit; prominent lingual marginal ridge.
* Cavity separated from the pulp chamber by a thin wall and opens to the mouth by a narrow constriction."""),
        _sec("5. Radiographic Features", """### Coronal *(TOM p114, DMR p460)*
* Seen on the film even **before eruption**.
* Infolded enamel is **more radiopaque** than the surrounding tooth; small and superficial to large and deep.
* An additional cavity may be separate from the pulp chamber or join it.
* Extensive type: malformed crown, wide apical foramen.
* **Dilated odontome:** circular or oval tooth with a **radiolucent interior**.

### Radicular *(TOM p114, DMR p460)*
* Poorly defined, slightly radiolucent structure running lengthwise in the root.
* **Inverted open umbrella:** saucer-shaped root expansion with a short nipple-like crown as the handle. The expanded part is up to **2 cm** across.
* Wide apical foramen; always an area of **rarefying osteitis** at the apex."""),
        _sec("6. Diagnosis and Management", """* **Diagnosis:** the infolding is seen clinically and on the film. It is so characteristic that confusion is unlikely *(TOM p114, DMR p460)*.

### Management *(TOM p114, DMR p460)*
1. **Early identification** and **fissure sealant** in deep pits, with periodic review. Prophylaxis can give the tooth a normal life span.
2. **Root canal treatment** for pulp necrosis. If the root end is open: **apexification with calcium hydroxide**.
3. **Surgery** when endodontics fails or the anatomy prevents it; intentional replantation with retrograde surgery is also proposed.
4. **Extraction.**"""),
    ], [
        _cmp("Coronal versus Radicular Type (TOM p113-114)", "Feature|Coronal|Radicular", "Origin|Enamel organ|Hertwig's root sheath", "Lining|Enamel|Cementum", "Side|Often bilateral|Usually unilateral", "Site|Maxillary lateral incisor|Mandibular first premolar", "Film|Dense infolded enamel|Inverted open umbrella"),
        _cmp("Dens Invaginatus versus Dens Evaginatus (TOM p113-115)", "Feature|Invaginatus|Evaginatus", "Direction|Folding in|Folding out", "Teeth|Upper incisors|Premolars", "Sign|Deep pit|Tubercle", "Pulp at risk from|Pit and fine canals|Wear or fracture of the tubercle"),
    ], "Oehlers' types I, II and III in a lateral incisor, with the inverted umbrella of the radicular type alongside.", [
        "Synonyms of dens in dente?|Dens invaginatus, dilated composite odontome and gestant odontome [TOM p113]",
        "When does the invagination form?|Before calcification [TOM p113]",
        "Kronfeld's theory?|Focal growth retardation of part of the enamel organ [TOM p113]",
        "Swanson and McCarthy's theory?|Active proliferation of the inner epithelium into the papilla [TOM p113]",
        "Rabinowitch's theory?|Continued differentiation of some inner enamel epithelium cells [TOM p113]",
        "Oehlers type I, II and III?|Limited to the crown, up to the CEJ, and beyond the CEJ [TOM p113]",
        "Commonest tooth?|Permanent maxillary lateral incisor [TOM p113, DMR p460]",
        "What lines each type?|Enamel in coronal, cementum in radicular [TOM p113, DMR p459]",
        "Why may the pulp die without caries?|Fine canals run from the invagination to the pulp [DMR p460]",
        "What is the inverted open umbrella?|Radicular type: expanded saucer-like root with a short conical crown [TOM p114]",
        "How wide can the expanded root be?|As much as 2 cm [TOM p114]",
        "What is a dilated odontome?|The most extreme form, round or oval with a radiolucent interior [DMR p459-460]",
        "Why is the infolding easy to see?|Its enamel is more radiopaque than the tooth around it [TOM p114, DMR p460]",
        "First line of prevention?|Fissure sealant with periodic review [TOM p114]",
        "Treatment of a necrotic tooth with an open apex?|Apexification with calcium hydroxide [TOM p114]"]),

    _topic("dens_evaginatus", "Dens Evaginatus", _SHORT, [
        "Accessory cusp or enamel globule on the occlusal surface of a premolar (TOM p114).",
        "Leong's premolar, evaginated odontome, occlusal enamel pearl (TOM p114, DMR p460).",
        "Persons of Mongoloid ancestry, as the book puts it (TOM p115).",
        "Dentin core with a slender pulp horn (DMR p460).",
        "Wear or fracture exposes the pulp (TOM p115, DMR p460)."
    ], "A caries-free premolar with a periapical lesion and a small worn facet with a black pit in the center: the tubercle has gone, the pulp horn went with it (DMR p460).", [
        _lq([("S", "(a) Dens evaginatus; (b) Leong's premolar."),
             ("B", "(1) Define dens evaginatus; (2) Synonyms; (3) Why does the pulp die; (4) Appearance after wear; (5) Tuberculated appearance.")],
            [("Dens evaginatus", "Dens evaginatus is a developmental condition that appears clinically as an accessory cusp or globules of enamel on occlusal surface between buccal and lingual cusps of premolar.", "TOM p114"),
             ("Dens evaginatus (DMR)", "This is the result of an outfolding of the enamel organ, which results in an enamel covered tubercle, usually in or near the middle of the occlusal surface of a premolar or occasionally a molar.", "DMR p460")]),
        _sec("2. Pathogenesis", """* Proliferation and evagination of an area of **inner enamel epithelium** and the odontogenic mesenchyme beneath it into the dental organ, early in development *(TOM p114)*."""),
        _sec("3. Clinical Features", """* **Site:** premolars and molars, unilateral or bilateral *(TOM p115)*; more often **bilateral in the mandible**, canine rarely *(DMR p460)*.
* **Race:** Mongoloid ancestry *(TOM p115)*.
* **Appearance:** tubercle or **polyp** in the central groove or on the lingual ridge of the buccal cusp *(TOM p115, DMR p460)*.
* **Composition:** enamel, dentin and cementum *(TOM p115)*; dentin core with a very slender pulp horn *(DMR p460)*.
* **After wear:** small circular facet with a **small black pit** in the center *(DMR p460)*.
* **Effects:** incomplete eruption, displacement, pulp exposure and infection after wear or fracture *(TOM p115)*. Rarely a microscopic communication infects the pulp *(DMR p460)*."""),
        _sec("4. Radiographic Features and Diagnosis", """* **Dentin core covered by opaque enamel**; fine pulp horns may be seen *(TOM p115, DMR p460)*.
* **Tuberculated appearance** of the occlusal surface *(TOM p115)*.
* After exposure: **open apical foramen and periapical radiolucency** *(DMR p460)*.
* The look is characteristic unless the tubercle has worn down to the occlusal surface *(DMR p460)*."""),
        _sec("5. Management", """1. If it interferes with occlusion, **remove the tubercle** under aseptic conditions, then **indirect pulp capping with calcium hydroxide** or fluoride *(TOM p115, DMR p460)*.
2. **Composite reinforcement** protects the cusp from fracture *(TOM p115)*.
3. If the pulp is exposed: **root canal therapy** *(TOM p115)*."""),
    ], [
        _cmp("Tubercle Intact versus Worn (TOM p115, DMR p460)", "Point|Intact|Worn or fractured", "Mouth|Polyp-like tubercle|Circular facet with a black pit", "Film|Dentin core under enamel|Open apex, periapical radiolucency", "Treatment|Grind, cap, reinforce|Root canal therapy"),
        _cmp("TOM versus DMR (TOM p115, DMR p460)", "Point|TOM|DMR", "Distribution|Unilateral or bilateral|More often bilateral in the mandible", "Origin|Evagination of inner enamel epithelium|Outfolding of the enamel organ"),
    ], "Section of a premolar with a central tubercle: enamel cap, dentin core and slender pulp horn; beside it the worn facet with a black pit.", [
        "Define dens evaginatus.|An accessory cusp or globule of enamel on the occlusal surface between the cusps of a premolar [TOM p114]",
        "Synonyms?|Leong's premolar, evaginated odontome and occlusal enamel pearl [TOM p114, DMR p460]",
        "Which cells evaginate?|Inner enamel epithelium with the mesenchyme below [TOM p114]",
        "Which race is mentioned?|Persons of Mongoloid ancestry [TOM p115]",
        "Which teeth are affected?|Premolars, sometimes molars, rarely canines [TOM p115, DMR p460]",
        "Which jaw in DMR?|Mandible, usually bilateral [DMR p460]",
        "What is inside the tubercle?|Dentin core and a slender pulp horn [DMR p460]",
        "What does a worn tubercle look like?|A small circular facet with a small black pit [DMR p460]",
        "What is the tuberculated appearance?|The look of the occlusal surface on the film [TOM p115]",
        "Film sign of pulp exposure?|Open apical foramen with periapical radiolucency [DMR p460]",
        "What follows grinding?|Indirect pulp capping with calcium hydroxide, or fluoride [TOM p115]",
        "Why reinforce with composite?|To protect the cusp from fracture [TOM p115]",
        "Treatment after pulp exposure?|Root canal therapy [TOM p115]"]),

    _topic("taurodontism", "Taurodontism", _SHORT, [
        "Body of the tooth enlarged at the expense of the roots (TOM p115).",
        "Described in 1913 by Sir Arthur Keith; bull tooth (TOM p115).",
        "Hertwig's root sheath fails to invaginate at the proper level (TOM p115).",
        "Hypo-, meso- and hypertaurodont (TOM p115).",
        "Down's, Klinefelter and tricho-dento-osseous syndromes (TOM p115, DMR p458)."
    ], "The crown looks normal in the mouth. This is a radiographic diagnosis: a tall rectangular pulp chamber with the furcation far down (TOM p115, DMR p457).", [
        _lq([("S", "(a) Taurodontism; (b) Classification of taurodontism."),
             ("B", "(1) Meaning of taurodont; (2) Who described it; (3) Four associated syndromes; (4) Cause; (5) How a developing molar differs.")],
            [("Taurodontism", "In this, body of tooth is enlarged at the expense of root.", "TOM p115"),
             ("Taurodontism (DMR)", "These teeth have a longitudinally enlarged pulp chamber. The crown is of normal shape and size, but the body is enlarged and the roots are short.", "DMR p457")]),
        _sec("2. Etiology and Classification", """### Etiology *(TOM p115)*
* **Hereditary** trait.
* **Developmental:** failure of **Hertwig's epithelial root sheath** to invaginate at the proper horizontal level.
* **Mutation:** odontoblastic deficiency while root dentin forms.

### Classification *(TOM p115)*

| Type | Degree | Pulpal floor |
| :--- | :--- | :--- |
| **Hypotaurodont** | Mild | Slightly displaced apically |
| **Mesotaurodont** | Moderate | About the middle of the root |
| **Hypertaurodont** | Severe | At the apex |

The name joins *tauro* (bull) and *dont* (tooth); the teeth resemble those of cud-chewing animals."""),
        _sec("3. Clinical Features", """* Young people; no sex predilection *(TOM p115)*.
* Primary or permanent dentition. **Molars**, less in premolars. Single or multiple, unilateral or bilateral, any combination of quadrants *(TOM p115, DMR p457)*.
* TOM calls the tooth rectangular, without the taper toward the root *(p115)*. DMR: the features lie below the alveolar margin and are **not recognizable clinically** *(p457)*.
* **Associated conditions:** epidermolysis bullosa, otodental dysplasia, dyskeratosis congenita *(TOM p115)*.
* **Syndromes:** Klinefelter, Rapp-Hodgkin, Down's (trisomy 21), tricho-dento-osseous *(TOM p115, DMR p458)*."""),
        _sec("4. Radiographic Features and Differential Diagnosis", """* **Pulp chamber:** very large, **rectangular**, with greater apico-occlusal height; **no constriction at the cervix** *(TOM p115)*.
* **Roots and canals** very short; crown normal *(TOM p115, DMR p458)*.
* **Increased distance from the cementoenamel junction to the furcation** *(TOM p115, DMR p457)*.
* **Developing molar:** wide apical foramina, incomplete roots and dental papilla *(TOM p115, DMR p458)*."""),
        _sec("5. Management", """* No treatment is needed *(TOM p116, DMR p458)*.
* Take care when planning an **extraction** *(DMR p458)*."""),
    ], [
        _cmp("Taurodont versus Developing Molar (TOM p115, DMR p457-458)", "Feature|Taurodont|Developing molar", "Roots|Short but complete|Incomplete", "Apical foramen|Closed|Wide", "Pulp chamber|Tall, rectangular|Large, as roots are still forming"),
        _cmp("Three Degrees of Taurodontism (TOM p115)", "Type|Pulpal floor", "Hypo|Slightly low", "Meso|Middle of the root", "Hyper|At the apex"),
    ], "Four molars in a row: normal, hypo-, meso- and hypertaurodont, with the pulpal floor marked in each.", [
        "Who described taurodontism and when?|Sir Arthur Keith in 1913 [TOM p115]",
        "What does the name mean?|Bull tooth [TOM p115]",
        "Basic fault?|Hertwig's root sheath does not invaginate at the proper horizontal level [TOM p115]",
        "Classify taurodontism.|Hypotaurodont, mesotaurodont and hypertaurodont [TOM p115]",
        "Where is the pulpal floor in hypertaurodont?|At the apex [TOM p115]",
        "Which teeth are affected?|Molars mostly, less in premolars [TOM p115, DMR p457]",
        "Name four syndromes.|Klinefelter, Rapp-Hodgkin, Down's and tricho-dento-osseous [TOM p115]",
        "Name three associated conditions.|Epidermolysis bullosa, otodental dysplasia and dyskeratosis congenita [TOM p115]",
        "Shape of the pulp chamber?|Rectangular, without cervical constriction [TOM p115, DMR p457]",
        "Which distance is increased?|Cementoenamel junction to furcation [TOM p115, DMR p457]",
        "Why is it missed in the mouth?|The body and roots lie below the alveolar margin [DMR p457]",
        "How does a developing molar differ?|Wide apical foramina and incomplete roots [TOM p115, DMR p458]",
        "Treatment?|None [TOM p116, DMR p458]"]),

    _topic("roots_enamel_pearl", "Supernumerary Roots and Enamel Pearl", _SHORT, [
        "Extra roots: third molars, also mandibular canines (TOM p116, DMR p461-462).",
        "An unseen root breaks at extraction or keeps infection going after root canal treatment (TOM p116, DMR p462).",
        "Enamel pearl: button of enamel on the root, at the furcation (TOM p116).",
        "Size 1 or 2 mm in TOM (p116), 1.3 mm in DMR (p462); about 3 percent of people (DMR p463).",
        "Cervical enamel extension may lead to a buccal bifurcation cyst (TOM p116)."
    ], "Change the vertical angle: a pulp stone stays in the chamber, an enamel pearl moves away from it (TOM p117, DMR p463).", [
        _lq([("S", "(a) Enamel pearl; (b) Supernumerary roots; (c) Cervical enamel extension."),
             ("B", "(1) Synonyms of enamel pearl; (2) Origin of enamel pearl; (3) Two differential diagnoses of enamel pearl; (4) How to detect an extra root; (5) Importance of an extra root.")],
            [("Supernumerary roots", "Teeth that are normally single-rooted exhibit two roots.", "TOM p116"),
             ("Enamel pearl", "Pearls or droplets are described as small buttons or nodules of enamel, usually about 1 mm or 2 mm in diameter, that form on the root, or at bifurcation or trifurcation of multirooted teeth.", "TOM p116"),
             ("Enamel pearl (DMR)", "Is a small globule of enamel 1.3 mm in diameter which occurs on the roots of molars.", "DMR p462")]),
        _sec("2. Supernumerary Roots", """### Clinical Features *(TOM p116, DMR p461-462)*
* Maxillary and mandibular molars, particularly **third molars**. DMR: any tooth; **mandibular canines** often have two roots.
* Slender outgrowths at the center of the furcation *(TOM p116)*.

### Radiographic Features
* Mesial and distal apices are seen side by side *(TOM p116)*.
* **Labial and lingual** apices superimpose as a **bulbous root** that mimics hypercementosis *(TOM p116)*.
* **Clue:** the pulp canal seems to end short of a blunt, square apex, and **two fine channels** run on from it. This proves two apices and excludes hypercementosis *(TOM p116)*.
* Confirm with the **parallax (buccal object)** technique *(DMR p462)*.

### Management
* The extra root may **break off during extraction** or cause **endodontic failure** if unrecognized *(TOM p116)*; a root left behind or not filled leads to **persistent infection** *(DMR p462)*."""),
        _sec("3. Enamel Pearl: Origin and Clinical Features", """* **Synonyms:** enameloma, ectopic enamel, enamel drop, droplet or nodule *(TOM p116, DMR p462)*.
* **Origin:** local activity of **Hertwig's epithelium** before it becomes the rests of Malassez *(TOM p116)*, before it loses its enamel-forming potential *(DMR p462)*. Many authors take it as a **hamartoma** *(DMR p462, figure legend)*.
* **Prevalence:** about **3 percent** *(DMR p463)*.
* **Site:** trifurcation of maxillary molars (mesial or distal aspect), then bifurcation of mandibular molars (buccal or lingual aspect) *(TOM p116)*; usually third molars *(DMR p463)*. Just apical to the cementoenamel junction *(DMR p463)*.
* **Content:** core of dentin, rarely a pulp horn *(TOM p116, DMR p463)*.
* Symptom-free, but may cause a **periodontal pocket** *(DMR p463)*.

### Cervical Enamel Extension *(TOM p116)*
Enamel on the buccal root surface over the bifurcation. It causes local loss of attachment with furcation involvement, and may lead to a **buccal bifurcation cyst**."""),
        _sec("4. Enamel Pearl: Radiographic Features, Differential Diagnosis and Management", """* **Smooth, round, well defined opacity** as dense as enamel *(TOM p116, DMR p463)*. The dentin core gives a small **radiolucent shadow in the center** *(DMR p463)*.

### Differential Diagnosis *(TOM p117, DMR p463)*

| Look-alike | How to separate |
| :--- | :--- |
| **Calculus** | Verified clinically |
| **Pulp stone** | Increased vertical angulation moves the pearl away from the pulp chamber |
| **Superimposed roots at the furcation** | Repeat at a slightly different horizontal angle |

### Management
* Maintain oral hygiene; remove the mass only if it causes periodontal problems *(TOM p117, DMR p463)*. Treat the pulp horn if present, and remember the pearl before an extraction *(DMR p463)*."""),
    ], [
        _cmp("Enamel Pearl versus Pulp Stone (TOM p117, DMR p463, p480)", "Feature|Enamel pearl|Pulp stone", "Place|On the root, at the furcation|In the pulp chamber or canal", "Density|As enamel, small lucent center|Radiopaque", "Change of vertical angle|Moves away from the chamber|Stays in the chamber"),
        _cmp("Superimposed Extra Root versus Hypercementosis (TOM p116)", "Feature|Two roots superimposed|Hypercementosis", "Apex|Blunt, square|Bulbous, rounded", "Canal|Two fine channels from its end|Single canal"),
    ], "Maxillary molar with an enamel pearl at the furcation, and a lower molar with a slender third root.", [
        "Which teeth commonly have extra roots?|Molars, especially third molars [TOM p116]",
        "Which single-rooted tooth often has two roots?|Mandibular canine [DMR p461]",
        "When does an extra root look bulbous?|When labial and lingual roots are superimposed [TOM p116]",
        "Which sign proves two apices?|Two fine channels from the blunt end of the canal [TOM p116]",
        "Which technique confirms an extra root?|Parallax or buccal object technique [DMR p462]",
        "Synonyms of enamel pearl?|Enameloma, ectopic enamel, enamel drop and enamel nodule [TOM p116, DMR p462]",
        "Origin of an enamel pearl?|Hertwig's epithelial root sheath [TOM p116, DMR p462]",
        "How common is it?|About 3 percent of the population [DMR p463]",
        "Commonest site?|Trifurcation of maxillary molars [TOM p116]",
        "Aspect in maxillary and mandibular molars?|Mesial or distal in upper, buccal or lingual in lower [TOM p116, DMR p463]",
        "Why is there a lucent spot in the center?|It is the dentin core [DMR p463]",
        "How do you rule out a pulp stone?|Change the vertical angulation; the pearl moves away from the chamber [DMR p463]",
        "What can a cervical enamel extension cause?|Furcation involvement and buccal bifurcation cyst [TOM p116]",
        "When is a pearl removed?|Only if it causes periodontal problems [TOM p117, DMR p463]"]),

    _topic("globodontia", "Globodontia (Otodental Syndrome)", _SHORT, [
        "Bulbous fused posterior teeth without cusps or grooves (TOM p117).",
        "Triad: globodontia, high frequency hearing loss, eye coloboma (TOM p117).",
        "Autosomal dominant, with sporadic cases (TOM p117).",
        "Canines and molars, both dentitions (TOM p117).",
        "Film: globular dense crown, short roots, taurodontism (TOM p117)."
    ], "Clover-leaf molars in a child call for a hearing test and an eye examination (inference from TOM p117).", [
        _lq([("S", "(a) Globodontia; (b) Otodental syndrome."),
             ("B", "(1) Define globodontia; (2) Synonyms of otodental syndrome; (3) Type of hearing loss; (4) Eye signs; (5) Inheritance.")],
            [("Globodontia", "The term globodontia refers to the enlarged bulbous fused malformed posterior teeth with almost no discernible cusps or grooves.", "TOM p117")]),
        _sec("2. Definition and Inheritance", """* **Synonyms:** otodental syndrome, otodental dysplasia, familial otodentodysplasia *(TOM p117)*.
* The syndrome joins the dental picture of globodontia with **sensorineural high frequency hearing loss** and **eye coloboma** *(TOM p117)*.
* **Autosomal dominant**, although sporadic cases are reported *(TOM p117)*."""),
        _sec("3. Clinical Features", """*(TOM p117)*

| Part | Finding |
| :--- | :--- |
| **Teeth** | Canines and molars of both dentitions; round, globular or **clover leaf** crowns; the relation of cusps to the major groove is lost |
| **Age** | Onset in the fourth decade, but can be seen in early childhood |
| **Gingiva** | Inflamed and enlarged around erupting teeth |
| **Eruption** | Marked delay in both dentitions; primary teeth may be shed late |
| **Decay** | Prone to caries |
| **Occlusion** | Posterior bilateral cross-bite, anterior open bite |
| **Hearing** | Sensorineural, high frequency, progressive, bilateral loss |
| **Eye** | Iris transillumination defects to severe chorioretinal coloboma; microcornea, microphthalmos, lens opacity, lens coloboma |
| **Skin** | Several small, deeply pigmented nevi on face and scalp |
| **Ears** | Protuberant; ear abscesses in some |
| **Stature** | Constitutional short stature |"""),
        _sec("4. Radiographic Features and Management", """* Globular tooth with **increased radiopacity**; **short roots** with **taurodontism** *(TOM p117)*.
* **Diagnosis** is clinical, from the globular crown *(TOM p117)*.
* **Management:** regular follow-up, scheduled extractions and finally orthodontic treatment *(TOM p117)*."""),
    ], [
        _cmp("Globodontia versus Fusion (TOM p109, p117)", "Feature|Globodontia|Fusion", "Teeth|Canines and molars|Anterior teeth", "Crown|Globular, no cusps|Large, with or without a groove", "General signs|Hearing loss, coloboma|None"),
        _cmp("Three Parts of Otodental Syndrome (TOM p117)", "Part|Finding", "Teeth|Globodontia", "Ear|High frequency sensorineural loss", "Eye|Coloboma"),
    ], "Clover-leaf molar from above, a globular molar with short roots in section, and small sketches of ear and eye.", [
        "Define globodontia.|Enlarged bulbous fused malformed posterior teeth with almost no cusps or grooves [TOM p117]",
        "Synonyms of the syndrome?|Otodental dysplasia and familial otodentodysplasia [TOM p117]",
        "Inheritance?|Autosomal dominant; sporadic cases occur [TOM p117]",
        "Which teeth are affected?|Canines and molars [TOM p117]",
        "Shape of the crown?|Globular or clover leaf [TOM p117]",
        "Type of hearing loss?|Sensorineural, high frequency, progressive and bilateral [TOM p117]",
        "Main eye defect?|Coloboma [TOM p117]",
        "Other eye signs?|Microcornea, microphthalmos and lens opacity [TOM p117]",
        "Effect on eruption?|Marked delay; primary teeth are shed late [TOM p117]",
        "Which malocclusions?|Posterior bilateral cross-bite and anterior open bite [TOM p117]",
        "Skin finding?|Small deeply pigmented nevi on face and scalp [TOM p117]",
        "Radiographic picture?|Globular dense crown, short roots and taurodontism [TOM p117]",
        "Management?|Follow-up, scheduled extraction, then orthodontics [TOM p117]"]),

    _topic("hypercementosis", "Hypercementosis and Cementicles", _LONG, [
        "Excess cementum on the root; cementum hyperplasia, exostosis of root (TOM p118).",
        "Loss of antagonist, inflammation, repair, Paget's disease, hyperpituitarism (TOM p118, DMR p480-481).",
        "Premolars, bilateral and symmetrical; teeth are vital (TOM p118).",
        "Lamina dura and ligament space surround the extra cementum (TOM p118, DMR p481).",
        "The bulbous root makes extraction difficult (TOM p118, DMR p481)."
    ], "Trace the ligament space. If it runs outside the opaque mass, the mass belongs to the root (DMR p481). In an elderly man, think of Paget's disease (DMR p481).", [
        _lq([("L", "Describe hypercementosis: types, etiology, clinical and radiographic features, differential diagnosis and management."),
             ("S", "(a) Hypercementosis (TB); (b) Cementicles; (c) Causes of generalized hypercementosis."),
             ("B", "(1) Define hypercementosis; (2) Why not at the inflamed apex; (3) Cemental spikes; (4) Ligament space in hypercementosis; (5) Types of cementicles.")],
            [("Hypercementosis", "It is characterized by deposition of excessive amount of cementum on the root surface.", "TOM p118"),
             ("Hypercementosis (DMR)", "It is the excessive deposition of cementum on the tooth roots.", "DMR p480"),
             ("Cementicles", "These are small, spherical particles of cementum that may lie free in the periodontal ligament adjacent to the cementum surface.", "DMR p481")]),
        _sec("2. Types and Etiology", """### Types *(TOM p118)*
* **Localized:** single tooth; a reaction to inflammation, usually periapical osteitis, or to loss of the antagonist.
* **Generalized:** many or all teeth, with increasing age; also in diseases such as **Paget's disease**.

### Etiology *(TOM p118, DMR p480-481)*

| Cause | How |
| :--- | :--- |
| **Loss of antagonist** | The tooth elongates; the periodontium keeps the ligament at its normal width |
| **Inflammation** | Not at the inflamed apex, where cementoblasts are lost, but some distance above it, where they are stimulated |
| **Trauma repair** | Occlusal trauma causes mild resorption, repaired by cementum; fractured roots are joined and covered |
| **Hyperocclusion, fracture, supraeruption** | DMR list |
| **Paget's disease** | Excess cementum and loss of lamina dura |
| **Others** | Hyperpituitarism (gigantism, acromegaly), calcinosis, thyroid goiter, vitamin A deficiency, cleidocranial dysostosis, rheumatic fever |"""),
        _sec("3. Clinical Features", """* **Adults** *(TOM p118)*. **Premolars**, often bilateral and symmetrical; permanent more than deciduous; one or more roots.
* No change in sensitivity; teeth are **vital and not tender to percussion** unless the periapex is infected *(TOM p118)*. DMR: no signs or symptoms *(p481)*. *(A DMR figure legend, p482, says it most frequently involves nonvital teeth. **Answer: vital teeth.**)*
* **Difficult extraction.** Severe cases **fuse adjacent teeth** *(TOM p118)*.
* Roots thicker, with rounded apices *(TOM p118)*.
* **Cemental spikes:** small outgrowths in excessive occlusal trauma, from cementum laid down in groups of ligament fibers *(TOM p118)*."""),
        _sec("4. Radiographic Features and Differential Diagnosis", """* **Thick, blunt root with a rounded, bulbous apex** *(TOM p118, DMR p481)*.
* Uneven deposit gives a **localized protuberance** *(TOM p118, DMR p481)*.
* Outline smooth, sometimes irregular; cementum is **slightly more radiolucent than dentin** *(DMR p481)*.
* **Lamina dura and normal ligament space follow the new outline** *(TOM p118, DMR p481)*.

### Differential Diagnosis *(TOM p118, DMR p481)*
* **Enostosis, mature cemental dysplasia:** the ligament space does not surround them.
* **Multirooted or dilacerated root:** take films from different angles.
* **Fused root:** lacks the lower density of cementum."""),
        _sec("5. Management", """* Treat the primary cause. Usually **no treatment** *(TOM p118, DMR p481)*.
* Diagnose it **before extraction**; surgical extraction is often needed to avoid fracture of bone or harm to the next tooth *(TOM p118)*."""),
        _sec("6. Cementicles", """*(DMR p481)*
* **Free, attached (sessile) or embedded** in relation to the root surface.
* No signs or symptoms.
* **Film:** opacities along the root surface. Size is printed as **0.2 to 0.3 inches**; this looks like a misprint for millimeters. Kept as printed and marked doubtful."""),
    ], [
        _cmp("Localized versus Generalized (TOM p118)", "Point|Localized|Generalized", "Teeth|One|Many or all", "Cause|Periapical inflammation, lost antagonist|Age, Paget's disease"),
        _cmp("Hypercementosis versus Mature Cemental Dysplasia (DMR p481)", "Point|Hypercementosis|Mature cemental dysplasia", "Ligament space|Around the mass|Not around the mass", "Relation|Part of the root|In bone near the root"),
    ], "Premolar with a club-shaped root; ligament space and lamina dura drawn outside the added cementum.", [
        "Define hypercementosis.|Deposition of excessive cementum on the root surface [TOM p118]",
        "Synonyms?|Cementum hyperplasia and exostosis of root [TOM p118]",
        "Which bone disease causes it?|Paget's disease, osteitis deformans [TOM p118, DMR p481]",
        "Which endocrine disorder causes it?|Hyperpituitarism [TOM p118, DMR p481]",
        "Why does a lost antagonist cause it?|The tooth elongates and the periodontium keeps the ligament width normal [TOM p118]",
        "Why is there none at the inflamed apex?|The cementoblasts there are lost [TOM p118]",
        "Which teeth are affected?|Premolars, bilateral and symmetrical [TOM p118]",
        "Is the tooth vital?|Yes, and not tender to percussion [TOM p118]",
        "What are cemental spikes?|Small outgrowths of cementum from excessive occlusal trauma [TOM p118]",
        "How does the root look on a film?|Thick and blunt with a bulbous apex [TOM p118, DMR p481]",
        "Density compared with dentin?|Slightly more radiolucent [DMR p481]",
        "Main differentiating sign?|Periodontal ligament space around the mass [DMR p481]",
        "Importance before extraction?|Surgical extraction may be needed [TOM p118]",
        "What are cementicles?|Small spherical particles of cementum in the periodontal ligament [DMR p481]",
        "Types of cementicles?|Free, attached or sessile, and embedded [DMR p481]"]),

    _topic("missing_teeth", "Missing Teeth: Anodontia, Hypodontia, Oligodontia", _LONG, [
        "Hypodontia: one or a few missing. Oligodontia: six or more. Anodontia: all (TOM p118-119, DMR p452).",
        "True, false (extracted) and pseudo (unerupted) (TOM p118-119).",
        "Third molar, second premolar, maxillary lateral incisor (TOM p119, DMR p453).",
        "3 to 10 percent of people, third molars excluded (DMR p452).",
        "Ectodermal dysplasia is the classic syndrome (TOM p119, DMR p453)."
    ], "A tooth is developmentally missing only when it is absent in the mouth and on the film, with no history of extraction (DMR p452).", [
        _lq([("L", "Classify and describe congenital absence of teeth: etiology, clinical features, radiographic features and management."),
             ("S", "(a) Anodontia; (b) Oligodontia; (c) Hypodontia; (d) Pseudoanodontia."),
             ("B", "(1) Define oligodontia; (2) Commonest missing teeth; (3) Three syndromes with missing teeth; (4) False anodontia; (5) When is a tooth called developmentally missing.")],
            [("Anodontia", "It is complete lack of tooth development", "TOM p118"),
             ("Hypodontia", "It is lack of development of one or more teeth", "TOM p118"),
             ("Oligodontia", "it is lack of development of six or more teeth", "TOM p119"),
             ("Developmentally missing tooth", "A tooth may be considered to be developmentally missing when it cannot be discerned clinically or radiographically and no history exists of its extraction.", "DMR p452")]),
        _sec("2. Classification", """*(TOM p118-119, DMR p452)*

| Type | Meaning |
| :--- | :--- |
| **True** | Congenital absence: anodontia (all), hypodontia (one or more), oligodontia (six or more) |
| **False** | Teeth lost by extraction |
| **Pseudo** | Multiple unerupted teeth in the jaw |

* DMR: hypodontia is **one or few** teeth, oligodontia **numerous** teeth, anodontia **all** teeth *(p452)*."""),
        _sec("3. Etiology", """* **Genetic syndromes:** hereditary ectodermal dysplasia, cleidocranial dysplasia, craniofacial dysostosis, Book syndrome, Coffin-Lowry syndrome, otodental dysplasia *(TOM p119)*.
* **Evolutionary trend** toward fewer teeth *(TOM p119)*.
* **X-ray radiation** harming the tooth bud *(TOM p119)*.
* Faulty formation of the **dental lamina** (orofaciodigital syndrome), failure of the germ to develop, lack of space *(DMR p452)*."""),
        _sec("4. Clinical and Radiographic Features", """### Clinical Features
* **Sex and race:** more in women and in Mongoloids than whites *(TOM p119)*; more in Asians and native Americans *(DMR p452)*.
* **Prevalence:** **3 to 10 percent** in the permanent dentition, third molars excluded *(DMR p452)*. Rare in deciduous teeth, where the maxillary incisor is affected *(DMR p452)*.
* **Order of missing teeth:** third molar, second premolar, maxillary lateral, mandibular central incisor *(DMR p453)*. TOM lists third molar, maxillary lateral incisor and second premolar *(p119)*.
* Unilateral or bilateral.
* **With it:** microdontia, reduced alveolar development, increased freeway space, retained primary teeth *(TOM p119)*.

### Radiographic Features *(DMR p453)*
* **Identify and count** the teeth present.
* Do not decide too early: eruption may be delayed by years, especially the **mandibular second premolar**. Some teeth show development a year after the tooth on the other side.

### Differential Diagnosis
* **Ectodermal dysplasia:** absence of at least **two ectodermal structures** (sweat glands, hair, skin, nails, teeth), with conical and small teeth *(DMR p453)*."""),
        _sec("5. Management", """* **Orthodontic treatment**, as malocclusion is common; mild cases may need only this *(TOM p119, DMR p453)*.
* **Fixed prosthesis and resin bonded bridges** *(TOM p119)*.
* Severe cases: restorative, **implant** and prosthetic procedures. Remember the psychological distress *(DMR p453)*."""),
    ], [
        _cmp("Three Degrees of Missing Teeth (TOM p118-119, DMR p452)", "Term|TOM|DMR", "Hypodontia|One or more|One or few", "Oligodontia|Six or more|Numerous", "Anodontia|All|All"),
        _cmp("True, False and Pseudo (TOM p118-119)", "Type|Tooth in the jaw|History", "True|None|No extraction", "False|None|Extracted", "Pseudo|Present, unerupted|No extraction"),
    ], "Three arches with outlined gaps: hypodontia, oligodontia and anodontia, and a fourth with teeth buried in bone for pseudoanodontia.", [
        "Define anodontia.|Complete lack of tooth development [TOM p118]",
        "Define oligodontia.|Lack of development of six or more teeth [TOM p119]",
        "Define hypodontia.|Lack of development of one or more teeth [TOM p118]",
        "What is false anodontia?|Absence because the teeth were extracted [TOM p119]",
        "What is pseudoanodontia?|Multiple unerupted teeth in the jaw [TOM p119]",
        "Commonest missing tooth?|Third molar [TOM p119, DMR p453]",
        "Which tooth comes next in DMR?|Second premolar, then maxillary lateral incisor [DMR p453]",
        "Prevalence without third molars?|3 to 10 percent [DMR p452]",
        "Which deciduous tooth may be missing?|Maxillary incisor [DMR p452]",
        "Which races have it more?|Mongoloid, Asian and native American [TOM p119, DMR p452]",
        "Four associated findings?|Microdontia, reduced alveolar development, increased freeway space and retained primary teeth [TOM p119]",
        "How does radiation cause it?|It harms the developing tooth bud [TOM p119]",
        "Which tooth is known for late development?|Mandibular second premolar [DMR p453]",
        "Name two rare syndromes in the TOM list.|Book syndrome and Coffin-Lowry syndrome [TOM p119]",
        "Management?|Orthodontics, fixed or resin bonded bridges, implants in severe cases [TOM p119, DMR p453]"]),

    _topic("ectodermal_dysplasia", "Hereditary Ectodermal Dysplasia", _SHORT, [
        "X-linked recessive, with partial or complete absence of teeth (DMR p453).",
        "Males more affected (DMR p454).",
        "Hypotrichosis, hypohidrosis or anhidrosis, saddle nose (DMR p454).",
        "Truncated or cone-shaped teeth (DMR p454).",
        "Heat intolerance, as sweat glands are absent (DMR p454)."
    ], "A boy with sparse blond hair, a dry skin and pointed incisors who cannot bear hot weather. Patients look like siblings (DMR p454).", [
        _lq([("S", "(a) Hereditary ectodermal dysplasia; (b) Oral findings in ectodermal dysplasia."),
             ("B", "(1) Inheritance; (2) Triad; (3) Why hyperpyrexia occurs; (4) Shape of teeth; (5) Management.")],
            [("Ectodermal dysplasia", "It is an X-linked, recessive inherited disorder, associated with partial or complete absence of teeth.", "DMR p453")]),
        _sec("2. Definition", """* Hereditary **hypohidrotic (anhidrotic)** ectodermal dysplasia: X-linked recessive *(DMR p453)*.
* At least **two ectodermally derived structures** are absent: sweat glands, hair, skin, nails, teeth *(DMR p453)*.
* TOM names it first among syndromes with missing teeth *(p119)* and as a cause of impaction *(p132)*."""),
        _sec("3. Clinical Features", """*(DMR p454)*

| Part | Finding |
| :--- | :--- |
| **Sex** | Males more |
| **Hair** | Fine, scanty and blond on scalp and eyebrows |
| **Skin** | Dry and scaly, no sweat glands; no perspiration, hyperpyrexia, intolerance to warmth |
| **Face** | Saddle nose, marked supraorbital and frontal bossing, protuberant lips; patients resemble siblings |
| **Teeth** | Oligodontia or partial absence; truncated or cone shaped, both dentitions |
| **Alveolus** | Not developed where teeth are absent, so vertical dimension is reduced |
| **Palate** | High arch; clefts are common |
| **Salivary glands** | Sometimes hypoplastic: xerostomia, dry cracked lips, angular cheilitis |"""),
        _sec("4. Radiographic Features and Management", """* The film confirms **missing and present teeth** *(DMR p454)*. Incisors are tapering and pointed *(DMR p453, figure legend)*.
* **Management:** prosthetic rehabilitation with supplementary **mouth wetting agents** *(DMR p454)*."""),
    ], [
        _cmp("Ectodermal Dysplasia versus Isolated Oligodontia (DMR p452-454)", "Feature|Ectodermal dysplasia|Isolated oligodontia", "Hair and sweat glands|Reduced or absent|Normal (extra)", "Tooth shape|Conical, small|Often normal (extra)", "Sex|Males more|Not specific"),
        _cmp("Cause and Effect (DMR p454)", "Missing structure|Result", "Sweat glands|Hyperpyrexia", "Teeth|Low vertical dimension, protuberant lips", "Salivary glands|Dry mouth, angular cheilitis"),
    ], "Face with scanty hair, frontal bossing and saddle nose; beside it an arch with a few conical teeth.", [
        "Inheritance of hypohidrotic ectodermal dysplasia?|X-linked recessive [DMR p453]",
        "Which sex is more affected?|Males [DMR p454]",
        "Three main features?|Hypotrichosis, hypohidrosis or anhidrosis, and saddle nose [DMR p454]",
        "How many ectodermal structures must be absent?|At least two [DMR p453]",
        "Name the ectodermal structures.|Sweat glands, hair, skin, nails and teeth [DMR p453]",
        "Why do patients get high fever?|They cannot perspire [DMR p454]",
        "Shape of the teeth?|Truncated or cone shaped [DMR p454]",
        "Why is the vertical dimension low?|The alveolar process does not develop without teeth [DMR p454]",
        "Describe the forehead.|Pronounced supraorbital and frontal bossing [DMR p454]",
        "Describe the hair.|Fine, scanty and blond [DMR p454]",
        "Palatal findings?|High arch and often a cleft [DMR p454]",
        "Why angular cheilitis?|Hypoplastic salivary glands cause xerostomia and dry lips [DMR p454]",
        "Management?|Prosthetic rehabilitation with mouth wetting agents [DMR p454]"]),

    _topic("supernumerary", "Supernumerary Teeth", _LONG, [
        "Teeth in excess of 20 deciduous or 32 permanent; hyperdontia (TOM p119).",
        "Prevalence 0.1 to 3.6 percent (TOM p120) or 1 to 4 percent (DMR p450).",
        "Male to female 2:1; permanent dentition more (TOM p120).",
        "Mesiodens, distomolar, paramolar, peridens (TOM p120).",
        "Multiple extra teeth: cleidocranial dysplasia, Gardner's syndrome (TOM p121, DMR p452)."
    ], "An upper central incisor that has not erupted while its partner has: take a film and look for a mesiodens (TOM p120, DMR p450-451).", [
        _lq([("L", "Define supernumerary teeth. Describe their etiology, types, clinical and radiographic features, effects and management."),
             ("S", "(a) Mesiodens; (b) Classification of supernumerary teeth; (c) Theories of supernumerary teeth."),
             ("B", "(1) Define hyperdontia; (2) Paramolar and distomolar; (3) Syndromes with supernumerary teeth; (4) Supplemental tooth; (5) Peridens.")],
            [("Supernumerary tooth", "It is defined as any tooth or tooth substance in the excess of the usual configuration of twenty deciduous or thirty two permanent teeth.", "TOM p119"),
             ("Supernumerary teeth (DMR)", "These are teeth that develop in addition to the normal complement.", "DMR p449"),
             ("Peridens", "Supernumerary teeth that erupt ectopically, either buccally or lingually to the normal arch are referred as peridens", "TOM p120")]),
        _sec("2. Pathogenesis and Etiology", """*(TOM p119-120)*
* **Phylogenetic reversion theory:** now discarded.
* **Dichotomy theory:** the tooth bud splits to form two teeth.
* **Hyperactivity of the dental lamina:** a third bud arises from the lamina near the permanent bud.
* **Hereditary:** autosomal **dominant** with syndromes; autosomal **recessive** when supernumerary teeth occur alone. Commoner in relatives of affected children."""),
        _sec("3. Types", """### By Form *(TOM p120, DMR p449)*
* **Supplemental:** normal anatomy.
* **Rudimentary:** dysmorphic; conical or tuberculated.
* **Odontome-like.**

### By Location *(TOM p120, DMR p449-450)*

| Type | Place | Points |
| :--- | :--- | :--- |
| **Mesiodens** | Between the maxillary central incisors | Small, cone-shaped crown, short root; single or paired, erupted, impacted or inverted; delays eruption, displaces or resorbs roots |
| **Distomolar (distodens)** | Distal to the third molar | Smaller than normal, very abnormal crown |
| **Paramolar** | Buccal or lingual to a maxillary molar, or between the molars | Small, rudimentary. DMR: any extra tooth in the molar area |
| **Peridens** | Buccal or lingual to the arch | Erupts ectopically |
| **Intranasal tooth** | Nasal cavity | Very rare |"""),
        _sec("4. Clinical Features and Effects", """* **Prevalence:** 0.1 to 3.6 percent *(TOM p120)*; 1 to 4 percent *(DMR p450)*.
* **Sex and race:** males, 2:1 *(TOM p120)*; Asians and native Americans *(DMR p450)*.
* **Dentition:** permanent more than deciduous *(TOM p120, DMR p450)*.
* **Site:** anterior maxilla, then mandibular premolar region *(TOM p121)*. DMR: **single** ones in the anterior maxilla and maxillary molar region, **multiple** ones in the mandibular premolar region *(p450)*. *(TOM p120 also says "more often in mandible", against its own site line.)*
* **Effects:** block or misdirect eruption, crowding, root resorption, malformed teeth, **cyst formation** *(TOM p121)*.
* **Syndromes:** cleidocranial dysplasia, orofaciodigital, Down's, Laband's, Sturge-Weber, Gardner's *(TOM p121)*."""),
        _sec("5. Radiographic Features and Differential Diagnosis", """* **Films:** panoramic, periapical and occlusal *(TOM p121)*. A mesiodens is best placed by **horizontal localization**; an occlusal film alone does not localize it precisely *(DMR p451)*.
* Normal looking, conical or grossly deformed; usually **smaller** than normal *(DMR p450)*.
* The film shows position and number, and any cyst *(TOM p121)*.
* **Consider:** cleidocranial dysostosis and Gardner's syndrome *(DMR p452)*."""),
        _sec("6. Management", """* **Surgical extraction** depends on the effect on the normal dentition, position, number and the likely complications of surgery *(TOM p121, DMR p452)*."""),
    ], [
        _cmp("Supernumerary Teeth by Location (TOM p120, DMR p449-450)", "Type|Location|Shape", "Mesiodens|Maxillary midline|Conical", "Paramolar|Beside the molars|Rudimentary", "Distomolar|Behind the third molar|Abnormal, small", "Peridens|Outside the arch|Variable"),
        _cmp("Supplemental versus Rudimentary (TOM p120)", "Point|Supplemental|Rudimentary", "Shape|Normal anatomy|Conical or tuberculated"),
    ], "Occlusal view of the arches marking mesiodens, paramolar, distomolar and peridens.", [
        "Define supernumerary tooth.|Any tooth in excess of 20 deciduous or 32 permanent teeth [TOM p119]",
        "Synonym?|Hyperdontia [TOM p119]",
        "Which theory has been discarded?|Phylogenetic reversion [TOM p119]",
        "State the dichotomy theory.|The tooth bud splits to form two teeth [TOM p119]",
        "State the dental lamina theory.|A third bud arises from a hyperactive dental lamina [TOM p120]",
        "Inheritance with and without a syndrome?|Dominant with syndromes, recessive when alone [TOM p120]",
        "What is a supplemental tooth?|A supernumerary with normal morphology [TOM p120, DMR p449]",
        "What is a mesiodens?|An extra tooth between the maxillary central incisors, usually conical [TOM p120, DMR p450]",
        "Where is a distomolar?|Distal to the third molar [TOM p120, DMR p450]",
        "Where is a paramolar?|Buccal or lingual to a maxillary molar or between molars [TOM p120]",
        "What is a peridens?|An extra tooth erupting buccal or lingual to the arch [TOM p120, DMR p450]",
        "Sex ratio?|Male to female 2:1 [TOM p120]",
        "Where are multiple supernumeraries common?|Mandibular premolar region [DMR p450]",
        "Name four syndromes.|Cleidocranial dysplasia, Gardner's, orofaciodigital and Down's [TOM p121]",
        "Effects on normal teeth?|Blocked eruption, crowding, root resorption, malformation and cysts [TOM p121]",
        "How is a mesiodens localized?|Horizontal localization technique [DMR p451]"]),

    _topic("natal_teeth", "Natal and Neonatal Teeth; Post-permanent Dentition", _SHORT, [
        "Natal: present at birth. Neonatal: within 30 days (TOM p121, DMR p463).",
        "Hypermobile, as roots are poorly formed (TOM p121).",
        "Riga-Fede ulcer on the ventral tongue (TOM p122).",
        "Danger of aspiration: remove very mobile teeth (TOM p121).",
        "Extraction after 10 days of life (TOM p123)."
    ], "Most are normal primary teeth that came early. If the tooth is firm and feeding is normal, leave it and round the edge (TOM p121, p123).", [
        _lq([("S", "(a) Natal and neonatal teeth; (b) Riga-Fede disease; (c) Post-permanent dentition."),
             ("B", "(1) Define natal teeth; (2) Define neonatal teeth; (3) Synonyms of pre-deciduous dentition; (4) Mature and immature types; (5) When to extract.")],
            [("Natal and neonatal teeth", "Natal teeth are the teeth which are present at the time of birth and neonatal teeth are the teeth which are present within 30 days after the birth.", "TOM p121"),
             ("Post-permanent dentition", "Persons who have all the permanent teeth extracted and yet have subsequently erupted teeth, particularly after insertion of complete denture come in this category.", "TOM p123")]),
        _sec("2. Synonyms, Etiology and Types", """* **Synonyms:** congenital teeth, fetal deciduous teeth, dentitio praecox (printed "proceox" and "procoex"), pre-deciduous dentition *(TOM p121, p123)*.
* **Etiology:** hereditary superficial position of the germ; eruption hastened by fever or hormonal stimulation *(TOM p121)*.

| Type *(TOM p121)* | Structure | Prognosis |
| :--- | :--- | :--- |
| **Mature** | Fully developed, like primary teeth | Relatively good |
| **Immature** | Incomplete | Poor |"""),
        _sec("3. Clinical Features", """* Conical or normal in size and shape; **opaque yellow-brown** *(TOM p121)*.
* **Hypermobile**; seem attached to a small mass of soft tissue. They become stable in a short time *(TOM p121)*.
* **Danger:** displacement and aspiration of a very mobile tooth *(TOM p121)*.
* **Riga-Fede ulcer:** ulcer of the **ventral tongue** from the sharp incisal edge; it interferes with suckling and risks nutritional deficiency *(TOM p122)*. DMR prints "Rir-Fede disease" *(p463)*.
* **Syndromes:** Ellis-van Creveld syndrome and cleft palate *(TOM p122)*."""),
        _sec("4. Radiographic Features and Management", """* No root substance; teeth very small *(TOM p122)*.

### Management *(TOM p123, DMR p463)*
1. **Retain** the tooth if there is no problem.
2. **Round** the sharp incisal edge.
3. **Extract** for inconvenience in suckling, interference with breastfeeding or traumatic injury, **after 10 days of life**."""),
        _sec("5. Post-permanent Dentition", """* Teeth that erupt after all permanent teeth were extracted, particularly after complete dentures are inserted. Possibly from a bud of dental lamina **beyond the permanent germs** *(TOM p123)*."""),
    ], [
        _cmp("Natal versus Neonatal (TOM p121, DMR p463)", "Point|Natal|Neonatal", "Time|Present at birth|Within 30 days of birth"),
        _cmp("Keep or Extract (TOM p121, p123)", "Finding|Action", "Firm, feeding normal|Retain", "Sharp edge, tongue ulcer|Round the edge", "Very mobile, aspiration risk|Extract", "Trouble with suckling|Extract after 10 days"),
    ], "Infant's lower jaw with two small incisors and an ulcer on the under surface of the tongue.", [
        "Define natal teeth.|Teeth present at birth [TOM p121]",
        "Define neonatal teeth.|Teeth that appear within 30 days of birth [TOM p121, DMR p463]",
        "Synonyms of pre-deciduous dentition?|Congenital teeth, fetal deciduous teeth and dentitio praecox [TOM p121]",
        "Hereditary cause?|Superficial position of the tooth germ [TOM p121]",
        "Other cause?|Eruption hastened by fever or hormonal stimulation [TOM p121]",
        "Mature and immature types?|Mature are fully formed with good prognosis, immature are incomplete with poor prognosis [TOM p121]",
        "Color of the teeth?|Opaque yellow-brown [TOM p121]",
        "Why are they mobile?|Limited root development [TOM p121]",
        "What is Riga-Fede ulcer?|Ulcer of the ventral tongue from sharp natal teeth [TOM p122]",
        "Its danger to the baby?|Poor suckling and nutritional deficiency [TOM p122]",
        "Associated syndrome?|Ellis-van Creveld syndrome [TOM p122]",
        "What does the film show?|No root substance [TOM p122]",
        "Earliest time for extraction?|After 10 days of life [TOM p123]",
        "What is post-permanent dentition?|Teeth erupting after all permanent teeth were extracted [TOM p123]"]),

    _topic("amelogenesis_imperfecta", "Amelogenesis Imperfecta", _LONG, [
        "Hereditary defect of enamel; dentin and pulp are normal (TOM p123).",
        "Hypoplastic: matrix. Hypocalcified: mineralization. Hypomaturation: crystal maturation (TOM p123).",
        "Enamel thin and hard; or soft and cheesy; or chipping and mottled (TOM p123-124).",
        "Snow-capped teeth: dipped in white paint (TOM p124).",
        "Film: square crown, thin cap, absent contacts (TOM p125, DMR p466)."
    ], "Use an explorer. Hard thin enamel: hypoplastic. Enamel that is pierced under firm pressure: hypomaturation. Enamel scraped off like cheese: hypocalcified (TOM p123-124).", [
        _lq([("L", "Classify teeth anomalies. Write in detail about amelogenesis imperfecta (TB)."),
             ("S", "(a) Classification of amelogenesis imperfecta; (b) Hypoplastic type; (c) Snow-capped teeth; (d) Radiographic features of amelogenesis imperfecta."),
             ("B", "(1) Synonyms; (2) Three stages of enamel formation affected; (3) Enamel agenesis; (4) Moth eaten appearance; (5) Difference from dentinogenesis imperfecta.")],
            [("Amelogenesis imperfecta", "It is a developmental disturbance that interferes with normal enamel formation.", "DMR p464"),
             ("Amelogenesis imperfecta (TOM)", "It represents group of hereditary defects of enamel associated with any other generalized defect. It is an ectodermal disease and mesodermal component is normal.", "TOM p123")]),
        _sec("2. Synonyms, Inheritance and Classification", """* **Synonyms:** hereditary enamel dysplasia, hereditary brown enamel, hereditary brown opalescent teeth *(TOM p123)*.
* *(The TOM definition prints "associated with any other generalized defect"; "unassociated" is probably meant. Marked doubtful.)*
* Usually **all teeth in both dentitions**. Most forms are autosomal dominant or recessive, two are X-linked; at least **14 variants** *(DMR p464)*.

### TOM Reference *(TOM p123)*

| Type | Fault | Subtypes |
| :--- | :--- | :--- |
| **Hypoplastic** | Defective formation of matrix | **Autosomal dominant:** generalized pitted, localized pitted, diffuse smooth, diffuse rough. **Autosomal recessive:** localized pitted, enamel agenesis. **X-linked dominant** |
| **Hypocalcification** | Defective mineralization of formed matrix | Autosomal dominant, autosomal recessive |
| **Hypomaturation** | Enamel crystal lattice stays immature | Autosomal dominant, autosomal recessive, snow-capped teeth |

### DMR Reference *(DMR p464)*
Hypoplastic, hypomaturation, hypocalcified, and **hypomaturation-hypocalcified with taurodontism**."""),
        _sec("3. Hypoplastic Type", """Enamel does not reach its normal thickness *(TOM p123, DMR p465)*. DMR: dentin shows through, **yellowish brown**; crown squarish and undersized, contacts lost, low cusps soon attrited, anterior open bite *(p465)*.

| Subtype *(TOM p123-124)* | Features |
| :--- | :--- |
| **Generalized pitted** | Thin enamel, no mesiodistal contact, pinpoint to pinhead pits at random; hard, yellow-white, stains black after exposure |
| **Localized pitted** | Horizontal rows of depressions or one large area with hypocalcification beside and below it; buccal surface, middle third; incisal and occlusal surfaces spared |
| **Diffuse smooth** | Thin, hard, glossy; **1/4 to 1/8** of normal thickness; yellow, or opaque white to translucent brown; missing incisally, chalky interproximally; delayed eruption with resorption in the alveolus |
| **Diffuse rough** | Hard, rough, granular; chips rather than abrades; 1/4 to 1/8 thickness; white to yellow-white; no contacts; thicker cervically; anterior open bite |
| **Recessive localized pitted** | More severe than the dominant type; all teeth in both dentitions |
| **Enamel agenesis** | No enamel; yellow, rough like **ground glass**; teeth widely spaced, many missing, anterior open bite |
| **X-linked dominant, males** | Diffuse, thin, smooth, shiny enamel; open contacts; brown to yellow-brown |
| **X-linked dominant, females** | Furrows of thin enamel alternate with bands of normal thickness |"""),
        _sec("4. Hypocalcified and Hypomaturation Types", """### Hypocalcified *(TOM p124, DMR p465-466)*
* The **more common** variety *(DMR)*. Matrix normal, mineral poor. Thickness normal at eruption, with occasional hypoplasia of the middle third of the labial surface.
* **Cheesy** enamel: scraped off with an instrument, removed even by a prophylaxis instrument, penetrated by an explorer.
* Dull, lusterless, opaque white, honey, yellowish orange or brown. It takes up food stains and turns dark brown.
* Lost soon after eruption, leaving dentin crowns worn to the gingiva.
* Sensitive dentin, anterior open bite, **rapid calculus**.

### Hypomaturation *(TOM p124, DMR p465)*
* Near normal thickness but **soft**: an explorer point pierces it under firm pressure; it **chips** from normal dentin. Mottled; clear, cloudy white, yellow or brown.
* **First subtype (printed as autosomal dominant):** more in males; permanent teeth mottled yellow-white, darkening with stain; primary teeth of males **ground glass** white; contacts intact.
* **Autosomal recessive, pigmented type:** milky to shiny **agar-brown** enamel, stains more; chips around restorations; much calculus with pigment; teeth may resorb in the alveolus.
* **Snow-capped teeth:** maxillary more than mandibular, both dentitions; opaque white enamel on the incisal or occlusal part with a sharp junction, as if **dipped into white paint**.

### Hypomaturation-Hypocalcified *(DMR p466)*
* Mottled yellow and brown enamel as opaque as dentin. In the hypocalcified-hypomaturation form the enamel is **thinner**."""),
        _sec("5. Radiographic Features and Differential Diagnosis", """* **Square crown** without mesial and distal contours *(TOM p125, DMR p466)*.
* Normal enamel cap missing; thin opaque layer; low or absent cusps, worn into serrations; little contrast between enamel and dentin *(TOM p125)*.
* **Hypoplastic:** pits show as sharply localized **mottled density** *(TOM p125, DMR p466)*.
* **Hypocalcified:** **moth-eaten** appearance *(TOM p125)*; normal thickness, density **less than dentin** *(DMR p466)*.
* **Hypomaturation:** normal thickness, density **equal to dentin** *(DMR p466)*. TOM prints "less radiolucent than normal" *(p125)*, which does not fit; marked doubtful.
* Advanced abrasion obliterates the pulp chamber *(TOM p125, DMR p466)*.

### Differential Diagnosis
* **Dentinogenesis imperfecta:** bulbous crown, narrow roots, enamel of relatively normal density, pulp obliterated **without** marked abrasion *(TOM p125, DMR p466)*."""),
        _sec("6. Management", """*(TOM p125, DMR p466)*
1. **Crowns or facial veneers** for esthetics and function.
2. **Desensitizing agent** for exposed dentin.
3. **Overdenture** when crown length is not enough for restoration."""),
    ], [
        _cmp("Three Types of Amelogenesis Imperfecta (TOM p123-125, DMR p465-466)", "Feature|Hypoplastic|Hypocalcified|Hypomaturation", "Stage|Matrix|Mineralization|Crystal maturation", "Thickness|Thin|Normal at eruption|Normal", "Hardness|Hard|Cheesy, lost early|Softer, chips", "Density on film|Thin opaque layer|Less than dentin|Same as dentin"),
        _cmp("Amelogenesis versus Dentinogenesis Imperfecta (TOM p125, DMR p466)", "Feature|Amelogenesis|Dentinogenesis", "Tissue|Enamel|Dentin", "Crown|Square|Bulbous, narrow neck", "Pulp|Normal unless worn|Obliterated", "Roots|Normal|Short, narrow"),
    ], "Three crowns in section: hypoplastic with a thin pitted cap, hypocalcified with a moth-eaten cap, hypomaturation with a mottled cap; add a snow-capped incisor.", [
        "Synonyms of amelogenesis imperfecta?|Hereditary enamel dysplasia, hereditary brown enamel and hereditary brown opalescent teeth [TOM p123]",
        "Which germ layer is affected?|Ectoderm; the mesodermal part is normal [TOM p123]",
        "Name the three TOM types.|Hypoplastic, hypocalcification and hypomaturation [TOM p123]",
        "Which fourth type does DMR add?|Hypomaturation-hypocalcified with taurodontism [DMR p464]",
        "Fault in each type?|Matrix formation, mineralization and crystal maturation [TOM p123]",
        "Subtypes of dominant hypoplastic type?|Generalized pitted, localized pitted, diffuse smooth and diffuse rough [TOM p123]",
        "How thin is smooth hypoplastic enamel?|1/4 to 1/8 of normal [TOM p123]",
        "What is enamel agenesis?|Complete lack of enamel; yellow, rough, widely spaced teeth [TOM p124]",
        "X-linked type in females?|Furrows of thin enamel alternating with normal bands [TOM p124]",
        "Consistency of hypocalcified enamel?|Cheesy [TOM p124]",
        "Why do these patients need regular scaling?|They form calculus rapidly [TOM p124]",
        "What are snow-capped teeth?|Opaque white incisal or occlusal enamel, as if dipped in white paint [TOM p124]",
        "What color is the pigmented hypomaturation type?|Milky to shiny agar brown [TOM p124]",
        "Radiographic look of the hypocalcified type?|Moth-eaten, less dense than dentin [TOM p125, DMR p466]",
        "Density of hypomaturation enamel?|Same as dentin [DMR p466]",
        "Shape of the crown on a film?|Square, without contours [TOM p125, DMR p466]",
        "How many variants are known?|At least 14 [DMR p464]",
        "Treatment if crowns are too short?|Overdenture [TOM p125]"]),

    _topic("dentinogenesis_imperfecta", "Dentinogenesis Imperfecta", _LONG, [
        "Hereditary opalescent dentin, Capdepont's teeth; autosomal dominant (TOM p125).",
        "Shields type I with osteogenesis imperfecta, II alone, III Brandywine (TOM p125).",
        "Amber, blue to brown teeth that wear down fast (TOM p125, DMR p467).",
        "Bulbous crown, cervical constriction, short roots, obliterated pulp (TOM p126, DMR p467-468).",
        "Shell teeth in type III: normal enamel, very thin dentin, huge pulp (TOM p126)."
    ], "Enamel is lost because the dentinoenamel junction is not scalloped. Once the enamel goes, the soft dentin wears to the gum (TOM p125, DMR p467).", [
        _lq([("L", "Describe dentinogenesis imperfecta: classification, clinical features, radiographic features, differential diagnosis and management."),
             ("S", "(a) Shields classification; (b) Shell teeth; (c) Brandywine type; (d) Radiographic features of dentinogenesis imperfecta."),
             ("B", "(1) Synonyms; (2) Inheritance; (3) Type associated with osteogenesis imperfecta; (4) Why enamel is lost; (5) Flame-shaped pulp.")],
            [("Dentinogenesis imperfecta", "It is a developmental disturbance primarily of the dentin, with the enamel also being thinner. It is an autosomal dominant disturbance of high penetrance and occurs with equal frequency in males and females.", "DMR p467")]),
        _sec("2. Classification", """*(TOM p125; the book prints "Shield")*

| Shields | Witkop | Features |
| :--- | :--- | :--- |
| **Type I** | Dentinogenesis imperfecta | Always with **osteogenesis imperfecta** |
| **Type II** | Hereditary opalescent dentin | No osteogenesis imperfecta |
| **Type III** | Brandywine type | **Shell teeth**, multiple pulp exposures |

* **DMR has two types** *(p467)*: **Type I** with osteogenesis imperfecta, small underdeveloped roots and pulp chambers, primary teeth worse; **Type II** in dentin only, with no skeletal defect, and may show **enlarged pulp chambers in primary teeth**. DMR shows shell teeth as a form of the disease *(p467-468, figure legends)*.
* Variable expressivity *(TOM p125)*; high penetrance *(DMR p467)*."""),
        _sec("3. Clinical Features", """### Type I *(TOM p125)*
* **General:** multiple fractures, hyperextensible joints, **blue sclera**, progressive deafness.
* **Deciduous** teeth worse than permanent.
* **Color:** blue to brownish violet to yellowish brown, with **amber translucency**. DMR: yellow to blue-gray, depending on **transmitted or reflected light** *(p467)*.
* **Rapid attrition:** enamel is lost as the **scalloping of the dentinoenamel junction is absent**. The crown wears to the gingiva; exposed dentin stains dark brown to black *(TOM p125, DMR p467)*.
* Teeth short; incisors squarish; posterior crowns bulbous with a sudden narrow neck, called **dumpy**.
* Some have anterior open bite *(DMR p467)*.

### Type II *(TOM p125)*
Same features, somewhat **more severe**, without osteogenesis imperfecta.

### Type III *(TOM p126)*
Both dentitions; enamel of normal thickness, **very thin dentin**; opalescent, **bell-shaped** crowns with multiple pulp exposures."""),
        _sec("4. Radiographic Features", """* **Bulbous crown with cervical constriction**; crown size normal *(TOM p126, DMR p467)*.
* Marked attrition; roots **short and slender** *(DMR p467)*.
* **Pulp:** partial or complete obliteration, before or after eruption. Large chambers early in development are quickly filled. Canals absent or thread-like *(TOM p126, DMR p468)*.
* **Flame-shaped pulp:** narrow radicular pulp, bulbous chamber ending in a point *(TOM p126)*.
* **Periapical radiolucency in a sound tooth**, perhaps by microscopic communication of residual pulp with the mouth *(TOM p126, DMR p468)*; ligament space widened *(TOM p126)*.
* Bone of the jaws is normal *(DMR p468)*.
* **Shell teeth:** normal enamel, extremely thin dentin, enormous pulp, very short roots *(TOM p126)*."""),
        _sec("5. Differential Diagnosis", """* **Dentin dysplasia:** crown of normal size, shape and proportion *(DMR p468)*.
* **Amelogenesis imperfecta:** square crown; pulp obliterated only with marked abrasion *(TOM p125)*."""),
        _sec("6. Management", """* **Crowns:** cast metal posteriorly, jacket crowns anteriorly *(TOM p126)*.
* **Overdenture**, with the teeth covered by **fluoride-releasing glass ionomer cement** *(TOM p126)*.
* **Children 5 to 15 years:** do not extract; crowns only if root support is good, or overdentures to prevent alveolar resorption *(DMR p468)*.
* **Adults:** extraction with replacement *(DMR p468)*."""),
    ], [
        _cmp("Shields Types (TOM p125-126)", "Feature|I|II|III", "Osteogenesis imperfecta|Always|No|Not stated", "Witkop name|Dentinogenesis imperfecta|Hereditary opalescent dentin|Brandywine type", "Pulp|Obliterated|Obliterated|Enormous", "Special sign|Blue sclera, fractures|More severe teeth|Shell teeth, pulp exposures"),
        _cmp("Dentinogenesis Imperfecta versus Dentin Dysplasia (TOM p127, DMR p468, p470)", "Feature|Dentinogenesis imperfecta|Dentin dysplasia", "Crown|Bulbous, constricted neck|Normal", "Roots|Short, narrow|Normal or almost none", "Pulp of type II|Obliterated|Thistle tube", "Periapical lesions|Occasional|More common"),
    ], "Section of a molar with a bulbous crown, narrow neck, filled pulp and short roots; beside it a shell tooth with a huge pulp.", [
        "Synonyms?|Hereditary opalescent dentin and Capdepont's teeth [TOM p125]",
        "Inheritance?|Autosomal dominant [TOM p125, DMR p467]",
        "Shields type I?|Always with osteogenesis imperfecta [TOM p125]",
        "Shields type II?|Hereditary opalescent dentin without osteogenesis imperfecta [TOM p125]",
        "Shields type III?|Brandywine type with shell teeth and pulp exposures [TOM p125]",
        "How many types does DMR give?|Two [DMR p467]",
        "Why is the enamel lost?|The normal scalloping of the dentinoenamel junction is absent [TOM p125]",
        "Color of the teeth?|Blue to brownish violet to yellowish brown, with amber translucency [TOM p125]",
        "Why does the color seem to change?|It depends on transmitted or reflected light [DMR p467]",
        "General signs of type I?|Fractures, hyperextensible joints, blue sclera and deafness [TOM p125]",
        "Crown shape on the film?|Bulbous, due to cervical constriction [TOM p126, DMR p467]",
        "What happens to the pulp?|Partial or complete obliteration [TOM p126, DMR p468]",
        "What is a flame-shaped pulp?|Narrow root pulp with a bulbous chamber ending in a point [TOM p126]",
        "Describe shell teeth.|Normal enamel, extremely thin dentin and enormous pulp [TOM p126]",
        "Rule for children aged 5 to 15?|Do not extract [DMR p468]",
        "Material used to cover teeth under an overdenture?|Fluoride-releasing glass ionomer cement [TOM p126]"]),

    _topic("osteogenesis_imperfecta", "Osteogenesis Imperfecta and the Teeth", _SHORT, [
        "Brittle bone disease, Lobstein disease (DMR p468).",
        "Inborn error in synthesis of type I collagen; autosomal dominant (DMR p468-469).",
        "Congenital or Vrolik's type; tarda or Lobstein's type (DMR p469).",
        "Blue sclera, deafness, fractures, wormian bones (DMR p469).",
        "Dentinogenesis imperfecta in about 25 percent (DMR p469)."
    ], "Opalescent teeth in a child: look at the sclera and ask about fractures before you extract anything (inference from TOM p125, DMR p469).", [
        _lq([("S", "(a) Osteogenesis imperfecta; (b) Oral manifestations of osteogenesis imperfecta."),
             ("B", "(1) Synonyms; (2) Basic defect; (3) Vrolik's and Lobstein's types; (4) Wormian bones; (5) Frequency of dentinogenesis imperfecta.")],
            [("Osteogenesis imperfecta", "It is a hereditary disorder characterized by osseous fractures.", "DMR p468")]),
        _sec("2. Pathogenesis and Types", """* Inborn error in the synthesis of **type I collagen**, giving brittle bone. **Autosomal dominant** *(DMR p468-469)*.

### By Age *(DMR p469)*
* **Congenital (Vrolik's):** present at birth.
* **Tarda (Lobstein's), osteopsathyrosis:** recognized later in life.

### Clinical Types *(DMR p469)*

| Type | Features |
| :--- | :--- |
| **Neonatal lethal** | Multiple fractures in infants; seldom survive |
| **Severe nonlethal** | Evident in late childhood; fracture on minimum trauma, rapid healing, marked deformity, dwarfing |
| **Moderate and deforming** | Dentinogenesis imperfecta and blue sclera |
| **Mild and nondeforming** | Clinically normal, but fractures easily |

* In this chapter TOM mentions the disease only as the partner of dentinogenesis imperfecta type I *(p125)*; the bone disease itself is in the TOM Chapter 31 topic."""),
        _sec("3. Clinical Features", """*(DMR p469)*
* **Blue sclera, deafness**, abnormal electric reaction of muscle, tendency to **capillary bleeding**.
* Wormian bones (in the skull sutures), progressive osteopenia.
* **Teeth:** dentinogenesis imperfecta in about **25 percent**; enamel hypoplasia sometimes. Deciduous teeth poorly calcified, waxy, faint **dirty pink**, **half the normal size**, globular crowns, short roots.
* **Class III malocclusion**; more impacted first and second molars.
* Chin **sharply pointed**: softened bone flattens the sides of the mandible."""),
        _sec("4. Radiographic Features and Management", """*(DMR p469)*
* **Wormian bones**, skeletal deformities, progressive osteopenia.
* Osteoporotic bone, less dense, with fewer trabeculae.
* **Management:** no known treatment."""),
    ], [
        _cmp("Vrolik's versus Lobstein's Type (DMR p469)", "Point|Vrolik's|Lobstein's", "Other name|Congenital|Tarda, osteopsathyrosis", "Time|At birth|Later in life"),
        _cmp("Dentinogenesis Imperfecta Alone versus with Bone Disease (TOM p125, DMR p467, p469)", "Point|Alone (type II)|With osteogenesis imperfecta (type I)", "Bone|Normal|Fractures", "Sclera|Normal (extra)|Blue"),
    ], "Child outline with fractures, blue sclera, wormian bones in the skull and a globular tooth.", [
        "Synonyms?|Brittle bone disease and Lobstein disease [DMR p468]",
        "Basic defect?|Error in synthesis of type I collagen [DMR p468-469]",
        "Inheritance?|Autosomal dominant [DMR p469]",
        "What is Vrolik's type?|Congenital type, present at birth [DMR p469]",
        "What is Lobstein's type?|Tarda type, recognized later; osteopsathyrosis [DMR p469]",
        "Name the four clinical types.|Neonatal lethal, severe nonlethal, moderate and deforming, mild and nondeforming [DMR p469]",
        "Which clinical type has dentinogenesis imperfecta?|Moderate and deforming [DMR p469]",
        "How often is dentinogenesis imperfecta present?|About 25 percent [DMR p469]",
        "What are wormian bones?|Small bones in the skull sutures [DMR p469]",
        "Describe the deciduous teeth.|Dirty pink, waxy, half normal size, globular crowns and short roots [DMR p469]",
        "Common malocclusion?|Class III [DMR p469]",
        "Why is the chin pointed?|Softened bone flattens the sides of the mandible [DMR p469]",
        "Bone on the film?|Osteoporotic with fewer trabeculae [DMR p469]",
        "Treatment?|None known [DMR p469]"]),

    _topic("dentin_dysplasia", "Dentin Dysplasia", _LONG, [
        "Rare autosomal dominant disturbance of dentin with abnormal pulp shape (TOM p126-127).",
        "Type I radicular: normal crowns, short roots, rootless teeth (TOM p127).",
        "Type II coronal: thistle tube pulp and pulp stones (TOM p127, DMR p470).",
        "Type I pulp is filled before eruption; type II after, at 5 to 6 years (DMR p470).",
        "Histology: lava flowing around boulders (TOM p127)."
    ], "Mobile teeth with good gums and no caries, and lesions at the apex: take a film for rootless teeth (TOM p127).", [
        _lq([("L", "Describe dentin dysplasia: classification, clinical features, radiographic features, differential diagnosis and management."),
             ("S", "(a) Dentin dysplasia (TB); (b) Rootless teeth; (c) Thistle tube pulp; (d) Differences from dentinogenesis imperfecta."),
             ("B", "(1) Inheritance; (2) Shields and Witkop names; (3) Chevron pulp; (4) Lava flowing around boulders; (5) Systemic diseases with similar changes.")],
            [("Dentin dysplasia", "It is a rare disturbance of dentin formation, characterized by normal but atypical dentin formation, with abnormal pulp morphology.", "TOM p126-127"),
             ("Dentin dysplasia (DMR)", "It is a rare autosomal dominant trait that resembles dentinogenesis imperfecta.", "DMR p469")]),
        _sec("2. Classification", """*(TOM p127, DMR p469)*

| Shields (clinical) | Witkop (radiological) | Other names |
| :--- | :--- | :--- |
| **Type I:** dentin dysplasia | **Radicular** dentin dysplasia | Rootless teeth, nonopalescent and opalescent dentin |
| **Type II:** anomalous dysplasia | **Coronal** dentin dysplasia | |

* **Systemic diseases with similar changes:** calcinosis cutis, vitaminosis D, tumoral calcinosis *(TOM p127)*."""),
        _sec("3. Clinical Features", """### Type I, Radicular *(TOM p127, DMR p469)*
* Crowns of **normal size, shape and consistency** in both dentitions.
* Color normal, sometimes slightly amber *(TOM)*; bluish brown translucency *(DMR)*.
* **Mobility, drifting, malalignment and early exfoliation**, even with minor trauma.

### Type II, Coronal *(TOM p127, DMR p469)*
* **Primary teeth** look like dentinogenesis imperfecta: yellow, brown, bluish gray-amber; they abrade rapidly.
* **Permanent teeth** normal in color. Root size normal."""),
        _sec("4. Radiographic Features", """### Radicular *(TOM p127, DMR p470)*
* Roots **short, sharp, conical**; primary roots are thin **spicules**.
* Pulp chamber and canals obliterated **before eruption**; the remnant is **half-moon, crescent or chevron (V) shaped**.
* **Multiple periapical radiolucencies** in non-carious teeth; about **20 percent** of teeth. They are cysts or granulomas *(DMR)*.

### Coronal *(TOM p127, DMR p470)*
* Obliteration **after eruption**, at least 5 to 6 years *(DMR)*.
* **Thistle tube** pulp chamber in anterior teeth and premolars: a large chamber extending into the root.
* Molar chambers fill with hypertrophic dentin and become **flame shaped** *(DMR)*.
* **Multiple pulp stones.** Roots normal."""),
        _sec("5. Diagnosis and Differential Diagnosis", """* **Clinical clue:** unusual mobility without periodontal disease *(TOM p127)*.
* **Histology:** normal tubule formation is blocked, so new dentin forms around the obstacle: **lava flowing around boulder** *(TOM p127)*.

### From Dentinogenesis Imperfecta *(TOM p127, DMR p470)*
* The two form a **continuum**; both have altered color and occluded pulps.
* Type II dysplasia: pulp does not fill before eruption; **thistle tube** in single-rooted teeth.
* Crowns **normal** in dysplasia, bulbous with a cervical constriction in imperfecta.
* Roots normal or practically absent in dysplasia, short and narrow in imperfecta.
* Periapical rarefaction with non-carious teeth is more common in dysplasia."""),
        _sec("6. Management", """* **Meticulous oral hygiene** to avoid early loss *(TOM p127)*.
* **Retrograde endodontic treatment** for periapical disease with short roots; **periapical curettage** when inflamed *(TOM p127)*.
* **Type I:** prosthetic replacement is about the only treatment *(DMR p470)*.
* **Type II:** crowns to prevent abrasion; attend to esthetics *(DMR p470)*."""),
    ], [
        _cmp("Type I versus Type II (TOM p127, DMR p469-470)", "Feature|Type I radicular|Type II coronal", "Roots|Short, conical, or absent|Normal", "Primary teeth|Normal color|Amber, like opalescent dentin", "Pulp obliterated|Before eruption|After eruption", "Pulp shape|Crescent, chevron|Thistle tube, flame", "Other sign|Periapical radiolucencies|Pulp stones"),
        _cmp("Dentin Dysplasia versus Dentinogenesis Imperfecta (TOM p127, DMR p470)", "Feature|Dentin dysplasia|Dentinogenesis imperfecta", "Crown|Normal|Bulbous", "Neck|Normal|Constricted", "Roots|Normal or none|Short, narrow"),
    ], "Type I molar with stub roots, chevron pulp and apical radiolucencies; type II incisor with a thistle tube pulp and stones.", [
        "Define dentin dysplasia.|Rare disturbance with normal but atypical dentin formation and abnormal pulp morphology [TOM p126-127]",
        "Inheritance?|Autosomal dominant [TOM p127, DMR p469]",
        "Witkop's names for the types?|Radicular and coronal [TOM p127]",
        "Synonym of type I?|Rootless teeth [TOM p127]",
        "Shields' name for type II?|Anomalous dysplasia [TOM p127]",
        "Which systemic diseases show similar features?|Calcinosis cutis, vitaminosis D and tumoral calcinosis [TOM p127]",
        "Why are type I teeth mobile?|The roots are very short [TOM p127]",
        "Pulp shape in type I?|Crescent, half-moon or chevron [TOM p127]",
        "Pulp shape in type II?|Thistle tube [TOM p127, DMR p470]",
        "When does the pulp fill in each type?|Before eruption in type I, after in type II [DMR p470]",
        "How many type I teeth have periapical radiolucency?|About 20 percent [DMR p470]",
        "Histological picture?|Lava flowing around boulders [TOM p127]",
        "Which type has multiple pulp stones?|Type II [TOM p127, DMR p470]",
        "How do the crowns differ from dentinogenesis imperfecta?|Normal in dysplasia, bulbous in imperfecta [TOM p127, DMR p470]",
        "Treatment of type I in DMR?|Prosthetic replacement [DMR p470]"]),

    _topic("regional_odontodysplasia", "Regional Odontodysplasia (Ghost Teeth)", _SHORT, [
        "Localized arrest in tooth development; enamel and dentin both faulty (TOM p127).",
        "Synonyms: odontogenic dysplasia, ghost teeth (TOM p127); odontogenesis imperfecta (DMR p470).",
        "Maxillary central, lateral, canine; girls more (TOM p127).",
        "Film: ghost teeth, large pulp, thin shell (TOM p128, DMR p471).",
        "No family history (DMR p472)."
    ], "Several bad teeth side by side in one quadrant and all the rest normal. Inherited defects do not pick a quadrant (TOM p127-128, DMR p471-472).", [
        _lq([("S", "(a) Regional odontodysplasia; (b) Ghost teeth."),
             ("B", "(1) Synonyms; (2) Suggested causes; (3) Why abscess is frequent; (4) Commonest site; (5) Difference from shell teeth of dentinogenesis imperfecta.")],
            [("Regional odontodysplasia", "It is an unusual development anomaly in which ectodermal and mesodermal tooth component are affected. It is a localized arrest in tooth development. In this condition, all the elements of tooth are hypocalcified and hypoplastic.", "TOM p127")]),
        _sec("2. Etiology", """* **Uncertain** *(TOM p127)*. Suggested: trauma, infection, local ischemia, local vascular defect, genetic transmission, local somatic mutation, activation of latent viruses.
* Affects epithelial (enamel) and mesenchymal (dentin) tissue *(TOM p127)*."""),
        _sec("3. Clinical Features", """* **Girls** more than boys. Deciduous and permanent teeth *(TOM p127)*. If primary teeth are affected, their successors usually are too *(DMR p471)*.
* **Site:** maxilla more; central incisor, lateral, canine. One or several teeth in **one quadrant**; may cross the midline *(TOM p127, DMR p471)*.
* Small, irregular, rough, **mottled brown** teeth *(TOM p127-128, DMR p471)*.
* Prone to caries and fracture *(TOM p128, DMR p471)*.
* **Periapical abscess** is frequent: discontinuous epithelium of the follicle may not fuse with the oral epithelium, letting microorganisms in *(TOM p128)*.
* **Delayed or failed eruption:** cementum laid on the crown may retard it *(TOM p128)*.
* **Gingival swelling** near the tooth, from calcification in the soft tissue *(TOM p128)*.
* **With it:** vascular nevi, hemangioma, hydrocephalus, epidermal nevus syndrome *(TOM p128)*."""),
        _sec("4. Radiographic Features and Differential Diagnosis", """* **Ghost teeth:** marked loss of density *(TOM p128, DMR p471)*. Unerupted ones look as if they are resorbing.
* **Shell teeth:** sometimes only a shell of enamel *(TOM p128)*. Enamel may be too thin to see *(DMR p471)*.
* **Large pulp chamber, wide canals, short ill-defined roots**; pulp calcification in some *(TOM p128, DMR p471)*.

### Dentinogenesis Imperfecta (Shell Teeth) *(TOM p128, DMR p471-472)*
* Family history; all primary teeth involved; enamel is not hypoplastic.
* Odontodysplasia: few teeth, hypoplastic enamel, no hereditary history."""),
        _sec("5. Management", """* **TOM:** many advise **early extraction** and prosthetic replacement; in some cases root canal treatment to save the tooth *(p128)*.
* **DMR:** **retain** teeth as far as possible with newer restorative materials; remove and replace severely damaged permanent teeth with pulp disease *(p472)*. Both views kept."""),
    ], [
        _cmp("Ghost Teeth versus Shell Teeth of Dentinogenesis Imperfecta (TOM p128, DMR p471-472)", "Feature|Regional odontodysplasia|Dentinogenesis imperfecta", "Family history|No|Yes", "Teeth|Few, one quadrant|All primary teeth", "Enamel|Hypoplastic|Not hypoplastic"),
        _cmp("Management in the Two Books (TOM p128, DMR p472)", "Book|Advice", "TOM|Early extraction and prosthesis; root canal treatment in some", "DMR|Retain with restorations; remove if badly damaged"),
    ], "Quadrant with three faint, thin-walled teeth with wide pulps beside normal teeth.", [
        "Synonyms?|Odontogenic dysplasia and ghost teeth; odontogenesis imperfecta in DMR [TOM p127, DMR p470]",
        "Which tissues are affected?|Ectodermal and mesodermal parts of the tooth [TOM p127]",
        "Etiology?|Uncertain; trauma, infection, ischemia, vascular defect, mutation and latent viruses are suggested [TOM p127]",
        "Which sex?|Girls more than boys [TOM p127]",
        "Commonest teeth?|Maxillary central incisor, lateral incisor and canine [TOM p127, DMR p471]",
        "Pattern of distribution?|One or several teeth in one quadrant [TOM p127]",
        "Color?|Mottled brown [TOM p127, DMR p471]",
        "Why is abscess frequent?|Gaps in the follicular epithelium let microorganisms in [TOM p128]",
        "Why is eruption delayed?|Cementum forms on the crown [TOM p128]",
        "Cause of the gingival swelling?|Calcification in adjacent soft tissue [TOM p128]",
        "Associated conditions?|Vascular nevi, hemangioma, hydrocephalus and epidermal nevus syndrome [TOM p128]",
        "Why are they called ghost teeth?|Marked reduction in radiographic density [TOM p128]",
        "Pulp and roots on the film?|Large pulp, wide canals and short roots [TOM p128, DMR p471]",
        "How does it differ from dentinogenesis imperfecta?|Few teeth, hypoplastic enamel and no family history [TOM p128, DMR p472]"]),

    _topic("enamel_hypoplasia", "Enamel Hypoplasia: Types, Causes and Management", _LONG, [
        "Incomplete or defective formation of organic enamel matrix (TOM p129).",
        "Eight environmental types (TOM p129).",
        "Vitamins A, C, D, calcium and phosphorus; teeth formed in the first year (TOM p129).",
        "Horizontal rows of pits mark the time of the illness (TOM p129).",
        "Neonatal line in premature or low birth weight babies (TOM p129)."
    ], "Pits lie in a horizontal row because all the enamel being laid down at that time suffered together. The level of the row dates the illness (TOM p129).", [
        _lq([("L", "Define enamel hypoplasia. Describe its types, causes and management."),
             ("S", "(a) Types of environmental enamel hypoplasia; (b) Nutritional hypoplasia; (c) Management of hypoplastic teeth; (d) Calcium sucrose phosphate gel."),
             ("B", "(1) Define enamel hypoplasia; (2) Vitamins involved; (3) Three exanthematous diseases; (4) Hypoplasia of hypocalcemia; (5) Birth injury and the teeth.")],
            [("Enamel hypoplasia", "It is an incomplete or defective formation of organic enamel matrix.", "TOM p129")]),
        _sec("2. Classification", """### By Severity *(TOM p129)*
* **Mild:** a few small grooves, pits and fissures.
* **Moderate:** rows of deep pits arranged horizontally.
* **Severe:** a considerable part of the enamel is absent.

### Environmental Types *(TOM p129)*
1. Nutritional deficiency
2. Exanthematous disease
3. Syphilitic
4. Hypocalcemia
5. Birth injury
6. Turner's hypoplasia
7. Dental fluorosis
8. Tetracycline hypoplasia

*Types 3, 6, 7 and 8 have their own topics.*"""),
        _sec("3. Causes and Appearance", """*(TOM p129)*

| Type | Cause and mechanism | Appearance |
| :--- | :--- | :--- |
| **Nutritional** | Deficiency of vitamins **A, C, D**, calcium and phosphorus. Lack of vitamin D causes a rickets-like failure of matrix calcification. Two-thirds occur in infancy or early childhood | **Horizontal rows of pits** on teeth forming in the **first year**; pits pick up stain |
| **Exanthematous** | Measles, chickenpox, scarlet fever; prolonged high temperature harms ameloblasts | Pitting |
| **Hypocalcemia** | Tetany with low blood calcium, printed as **6 to 8 mg per mL** | Usually the **pitting** variety |
| **Birth injury, prenatal** | Gastrointestinal or metabolic disorder in fetal life, probably 2nd and 3rd trimesters | Incisal two-thirds of maxillary primary incisors |
| **Birth injury, neonatal** | Premature birth, low birth weight, traumatic birth | Wide band or line of enamel on primary teeth |

*The calcium unit is printed per mL; per 100 mL is the usual unit. Marked doubtful.*"""),
        _sec("4. Management: General", """*(TOM p131)*
1. **Restoration**, confined to the affected area. These teeth decay more easily.
2. **Chrome steel crown** in severe hypoplasia; severe forms need composite or a **full ceramic crown**.
3. **Bleaching with 30 percent hydrogen peroxide**, helped by microabrasion or grinding of the surface.
4. **Desensitizing paste** for exposed dentin.

### Calcium Sucrose Phosphate Gel, Step by Step *(TOM p131)*
1. Clean with **pumice and glycerin**; rinse with water.
2. Apply **37 percent phosphoric acid** for **1.5 or 2 minutes**. Repeat.
3. Apply **2 percent sodium fluoride** for **4 minutes**.
4. Place a thick layer of **40 percent calcium sucrose gel**.
5. No rinsing or eating for **30 minutes**."""),
        _sec("5. Management by Region", """*(TOM p131-132)*

| Region | Situation | Treatment |
| :--- | :--- | :--- |
| **Posterior** | Sensitive, minimal wear | Desensitizing agent |
| | Mildly hypoplastic molar | Pit and fissure sealant; review every 6 months |
| | More demineralized | Remove affected enamel, composite |
| | Next stage | Reduction and crown |
| | Severe | Extraction may be needed |
| **Anterior** | Sensitive | Desensitizing agent |
| | Esthetic concern | Porcelain veneer or crown |"""),
    ], [
        _cmp("Environmental Hypoplasia versus Amelogenesis Imperfecta (TOM p123, p129)", "Feature|Environmental|Amelogenesis imperfecta", "Cause|Illness, deficiency, trauma|Hereditary", "Teeth|Those forming at the time|All teeth, usually both dentitions", "Pattern|Horizontal row of pits|Whole crown or type-specific"),
        _cmp("Prenatal versus Neonatal Injury (TOM p129)", "Point|Prenatal|Neonatal", "Cause|Fetal metabolic or gut disorder|Prematurity, low weight, traumatic birth", "Mark|Incisal two-thirds of upper primary incisors|Wide band or line"),
    ], "Incisors with a horizontal row of pits and a time scale showing which part of the crown forms in the first year.", [
        "Define enamel hypoplasia.|Incomplete or defective formation of organic enamel matrix [TOM p129]",
        "Name the eight environmental types.|Nutritional, exanthematous, syphilitic, hypocalcemic, birth injury, Turner's, fluorosis and tetracycline [TOM p129]",
        "Moderate hypoplasia looks like?|Rows of deep pits arranged horizontally [TOM p129]",
        "Which deficiencies cause it?|Vitamins A, C and D, calcium and phosphorus [TOM p129]",
        "Which teeth suffer in nutritional hypoplasia?|Teeth formed within the first year after birth [TOM p129]",
        "Why are the pits in rows?|They mark matrix being formed at the time of the illness [TOM p129]",
        "Three exanthematous diseases?|Measles, chickenpox and scarlet fever [TOM p129]",
        "How do they harm enamel?|Prolonged high temperature affects ameloblasts [TOM p129]",
        "Which variety occurs in hypocalcemia?|Pitting [TOM p129]",
        "Prenatal hypoplasia affects which teeth?|Incisal two-thirds of maxillary primary incisors [TOM p129]",
        "What marks premature birth?|A wide band or line of enamel on primary teeth [TOM p129]",
        "Acid used before the gel?|37 percent phosphoric acid for 1.5 or 2 minutes [TOM p131]",
        "Fluoride step?|2 percent sodium fluoride for 4 minutes [TOM p131]",
        "Gel strength and instruction?|40 percent calcium sucrose; no rinsing or eating for 30 minutes [TOM p131]",
        "Bleaching agent?|30 percent hydrogen peroxide [TOM p131]",
        "Care of a mildly hypoplastic molar?|Fissure sealant and review every 6 months [TOM p131]"]),

    _topic("turners", "Turner's Hypoplasia", _SHORT, [
        "Local hypoplasia of one permanent tooth, Turner's tooth (TOM p129, DMR p472).",
        "Periapical infection of, or trauma to, its deciduous predecessor (TOM p129, DMR p472).",
        "Premolars most; anterior teeth less (TOM p129, DMR p472).",
        "Brown spot to severe pitting; may hold cementum (TOM p130).",
        "Mild hypomineralization may not show on the film (DMR p472)."
    ], "One bad premolar in a clean mouth: ask about an abscess of the baby molar above it (TOM p129, DMR p472).", [
        _lq([("S", "(a) Turner's hypoplasia; (b) Turner's tooth."),
             ("B", "(1) Define Turner's tooth; (2) Two causes; (3) Commonest tooth and why; (4) Radiographic appearance; (5) Difference from radiation caries.")],
            [("Turner's hypoplasia", "localized type of hypoplasia is caused by local infection or trauma, called as 'turner's hypoplasia' and that tooth is called as 'turner's tooth'", "TOM p129"),
             ("Turner's hypoplasia (DMR)", "This is used to describe a permanent tooth with a local hypoplastic defect in the crown.", "DMR p472")]),
        _sec("2. Pathogenesis", """* **Local infection:** a carious deciduous tooth causes periapical infection while the permanent crown is forming, and disturbs its **ameloblastic layer** *(TOM p129, DMR p472)*.
* **Trauma:** a deciduous tooth driven into the alveolus disturbs the permanent bud. Result: yellow or brown stain, usually **labial**, or a true pit *(TOM p129)*.
* The result is hypoplasia or, as DMR prints, "hypermineralization" *(p472)*; its features describe **hypomineralization**. Marked doubtful."""),
        _sec("3. Clinical Features", """* **Site:** permanent **premolars**, since deciduous molars are the most often carious teeth *(TOM p129)*; mandibular premolars *(DMR p472)*.
* **Anterior teeth** less often: their crowns form before periapical lesions develop in the deciduous anterior region *(TOM p129)*.
* **Range:** mild brown discoloration to severe pitting and irregular crown *(TOM p130, DMR p472)*.
* The defect may contain **cementum**, stained yellowish brown *(TOM p130)*."""),
        _sec("4. Radiographic Features, Differential Diagnosis and Management", """* Hypoplastic area: **ill-defined radiolucent** region of the crown *(DMR p472)*.
* Hypomineralized spot may **not be apparent**. It may mineralize by contact with saliva *(DMR p472)*.
* **Radiation caries:** history of radiation, many teeth *(DMR p472)*.
* **Management:** restore esthetics and function if root support is good *(DMR p472)*."""),
    ], [
        _cmp("Turner's versus Systemic Hypoplasia (TOM p129-130)", "Feature|Turner's|Systemic", "Teeth|One|Several, symmetrical in time", "Cause|Local infection or trauma|Fever, deficiency", "Pattern|Irregular pit or stain|Horizontal rows"),
        _cmp("Infection versus Trauma (TOM p129)", "Cause|Usual tooth|Result", "Infection|Premolar|Hypoplastic crown", "Trauma|Anterior tooth (extra)|Labial stain or pit"),
    ], "Carious deciduous molar with a periapical lesion lying over the crown of the developing premolar; beside it the erupted pitted premolar.", [
        "Define Turner's tooth.|A permanent tooth with local hypoplasia from infection of or trauma to its predecessor [TOM p129, DMR p472]",
        "Two causes?|Local infection and trauma [TOM p129]",
        "Which cell layer is harmed?|Ameloblastic layer of the permanent bud [TOM p129]",
        "Commonest teeth?|Permanent premolars [TOM p129, DMR p472]",
        "Why premolars?|Deciduous molars above them are most often carious [TOM p129]",
        "Why are anterior teeth spared?|Their crowns form before deciduous periapical lesions develop [TOM p129]",
        "Effect of trauma?|Yellow or brown labial stain or a pit [TOM p129]",
        "What may fill the defect?|Cementum [TOM p130]",
        "Range of appearance?|Mild brown discoloration to severe pitting [TOM p130]",
        "How does hypoplasia look on the film?|An ill-defined radiolucent region [DMR p472]",
        "Why may a hypomineralized spot be missed?|Too little difference in radiopacity [DMR p472]",
        "How does radiation caries differ?|History of radiation and many teeth involved [DMR p472]",
        "Management?|Restore if root support is good [DMR p472]"]),

    _topic("syphilitic_teeth", "Teeth of Congenital Syphilis", _SHORT, [
        "Hutchinson's incisors and mulberry (Moon's) molars (TOM p129, DMR p472).",
        "Screwdriver or barrel-shaped, notched upper central incisor (TOM p118, p129).",
        "First molar with globular occlusal enamel, narrow occlusally (TOM p129, DMR p473).",
        "30 percent of affected people have these teeth (DMR p472).",
        "Seen on films 4 to 5 years before eruption (DMR p473)."
    ], "The normal incisor widens toward the edge. The syphilitic one narrows toward the edge and carries a notch (TOM p129, DMR p472).", [
        _lq([("S", "(a) Hutchinson's incisors; (b) Mulberry molar; (c) Dental signs of congenital syphilis."),
             ("B", "(1) Shape of Hutchinson's incisor; (2) Cause of the notch; (3) Moon's molar; (4) Frequency; (5) When can they be seen on a film.")],
            [("Mulberry molar", "It is a characteristic syphilitic lesion of posterior teeth in which hyperplastic enamel develops with spherical aggregates or globules on the surface of dentin.", "TOM p117"),
             ("Moon's molar", "It is syphilitic lesion of posterior teeth. First molar is commonly involved. Cusp of teeth show exaggerated rounded or nodular shapes.", "TOM p117"),
             ("Hutchinson's incisor", "Center of the incisal edge shows typical notching. An affected tooth is screwdriver-shaped, with tapering marginal ridges converging toward the incisor edge.", "TOM p118")]),
        _sec("2. Cause", """* Direct infection of the developing tooth; the **spirochete has been found in the tooth germ** *(DMR p472)*.
* **30 percent** of affected people develop hypoplasia of permanent incisors and first molars; primary teeth rarely *(DMR p472)*."""),
        _sec("3. Hutchinson's Incisors", """* **Teeth:** maxillary central incisor, then maxillary lateral and mandibular central *(DMR p472-473)*.
* **Shape:** screwdriver; mesial and distal surfaces taper from the middle of the crown to the **incisal edge**, not toward the cervix. May be **barrel-shaped** *(TOM p118, p129, DMR p472)*.
* **Notch** in the incisal edge, from absence of the **central tubercle or calcification center** *(TOM p129)*."""),
        _sec("4. Mulberry and Moon's Molars", """* **First molar.** Irregular crown; the enamel of the occlusal third is a mass of **globules** instead of cusps *(TOM p129, DMR p473)*.
* Crown **narrower at the occlusal surface** than at the cervical margin; smaller, constricted occlusal third *(TOM p129, DMR p473)*.
* **Moon's molar:** rounded or nodular cusps, narrow mesiodistally, squarish cusp outline from loss of occlusal angulation *(TOM p117)*.
* **Names:** TOM describes them apart on p117 but uses mulberry, Moon's and **Fournier's** molar for the same tooth on p129. DMR treats mulberry and Moon's as one *(p472)*.
* Enamel is called **hyperplastic** in TOM p117 and **hypoplastic** in DMR p473. **Answer: hypoplastic.**"""),
        _sec("5. Radiographic Features and Management", """* The changed shape is seen on the film *(DMR p473)*.
* Crowns form at about **1 year**, so films may show it **4 to 5 years before eruption** *(DMR p473)*.
* **Management:** esthetic correction of the defects *(DMR p473)*."""),
    ], [
        _cmp("Hutchinson's Incisor versus Normal Incisor (TOM p118, p129)", "Feature|Hutchinson's|Normal", "Widest part|Middle or cervical part|Near the incisal edge (extra)", "Incisal edge|Notched|Straight"),
        _cmp("Mulberry versus Moon's Molar in TOM p117", "Feature|Mulberry|Moon's", "Surface|Globules of enamel|Rounded, nodular cusps", "Shape|Berry-like|Narrow mesiodistally, squarish cusp"),
    ], "Notched screwdriver incisor next to a normal incisor, and a first molar with a berry-like occlusal surface.", [
        "Which teeth are affected in congenital syphilis?|Permanent incisors and first molars [TOM p129, DMR p472]",
        "Shape of Hutchinson's incisor?|Screwdriver or barrel shape with an incisal notch [TOM p118]",
        "Cause of the notch?|Absence of the central tubercle or calcification center [TOM p129]",
        "Where does the crown taper?|Toward the incisal edge, not the cervix [TOM p129]",
        "Which incisor is most often affected?|Maxillary central incisor [DMR p472-473]",
        "Describe a mulberry molar.|Occlusal enamel in a mass of globules instead of cusps [TOM p129]",
        "Describe Moon's molar.|First molar with rounded nodular cusps, narrow mesiodistally [TOM p117]",
        "Third name for the same molar?|Fournier's molar [TOM p129]",
        "How many affected people show these teeth?|30 percent [DMR p472]",
        "Are primary teeth affected?|Rarely [DMR p472]",
        "Proof of direct infection?|The spirochete has been found in the tooth germ [DMR p472]",
        "When can films show the change?|4 to 5 years before the teeth erupt [DMR p473]",
        "Treatment?|Esthetic correction of the hypoplastic defects [DMR p473]"]),

    _topic("fluorosis", "Dental Fluorosis", _LONG, [
        "Mottled enamel from fluoride above 1 ppm during tooth formation (TOM p130).",
        "Acts on ameloblasts, matrix and maturation; amelogenin is retained (TOM p130).",
        "Permanent dentition worse than primary (TOM p130).",
        "Scores 0 to 9 by appearance (TOM p130).",
        "Severe form: pits, brown stain, fracture, corroded look (TOM p130)."
    ], "Dry the tooth before scoring. Thin white lines along the perikymata show only on a wiped, dry surface (TOM p130).", [
        _lq([("L", "Describe dental fluorosis: pathogenesis, classification, clinical and radiographic features and management."),
             ("S", "(a) Mottled enamel; (b) Clinical scores of dental fluorosis; (c) Pathogenesis of fluorosis."),
             ("B", "(1) Level of fluoride that causes mottling; (2) Snow-capping; (3) Score 5; (4) Why fluorosed teeth stain; (5) Radiographic picture of the severe form.")],
            [("Dental fluorosis", "Drinking water that contains in excess of 1 PPM (part per million) fluoride can affect the ameloblasts during the tooth formation stage and can cause the clinical entity called as 'mottled enamel'.", "TOM p130")]),
        _sec("2. Pathogenesis", """*(TOM p130)*

| Stage | Effect |
| :--- | :--- |
| **Formative** | Ameloblasts disturbed; higher fluoride interferes with calcification of matrix |
| **Matrix formation** | Less matrix, altered composition, altered ion transport |
| **Maturation** | **Amelogenin proteins are retained**, leaving hypomineralized enamel |"""),
        _sec("3. Classification", """### General *(TOM p130)*
* **Questionable:** occasional white flecks or spots.
* **Mild:** white opaque areas over more of the surface.
* **Moderate and severe:** pitting, brown staining, sometimes a corroded look.

### Clinical Scores *(TOM p130)*

| Score | Appearance |
| :--- | :--- |
| **0** | Normal translucency of glossy creamy-white enamel after wiping and drying |
| **1** | Thin white opaque lines along the perikymata; sometimes snow-capping of cusps |
| **2** | Lines more pronounced, merging into small cloudy areas |
| **3** | Cloudy areas spread over many parts, white lines between |
| **4** | Entire surface markedly opaque or chalky white |
| **5** | Opaque, with round pits under **2 mm** in diameter |
| **6** | Pits merge into bands under **2 mm** in vertical height |
| **7** | Outermost enamel lost irregularly, **less than half** the surface |
| **8** | Outermost enamel lost over **more than half**; the rest is opaque |
| **9** | Most outer enamel lost, shape changed; cervical rim of opaque enamel |"""),
        _sec("4. Clinical Features", """* Primary teeth less severely affected than permanent *(TOM p130)*.
* **Yellow to brown stain**, from coloring agents of food and medicine and from breakdown of the extra protein in hypomineralized enamel *(TOM p130)*.
* Moderate to severe: tendency to **wear or fracture**; white patches become striated, pitted and mottled *(TOM p130)*."""),
        _sec("5. Radiographic Features", """*(TOM p131)*
* **Mild:** a pit on the mesial or distal border is visible; on the labial or lingual surface it is unnoticed or a slight darkness.
* **Moderate:** rounded dark shadows crossing the tooth in **straight lines**.
* **Severe:** crown markedly **shriveled**; small spikes of tooth on a short stunted base.
* **Other:** enlarged pulp chamber and marrow spaces."""),
        _sec("6. Management", """* **Bleaching solution for fluoride stains** *(TOM p145)*: anesthetic ether **0.2 mL**; hydrochloric acid 30 percent, **1 mL** (etches); hydrogen peroxide 30 percent, **1 mL** (bleaches).
* Otherwise as for enamel hypoplasia: restoration, microabrasion with 30 percent hydrogen peroxide, calcium sucrose phosphate gel, sealants, veneers and crowns *(TOM p131-132)*."""),
    ], [
        _cmp("Mild, Moderate and Severe on the Film (TOM p131)", "Form|Film", "Mild|Pit at the proximal border", "Moderate|Rows of round dark shadows", "Severe|Shriveled crown, spikes on a stunted base"),
        _cmp("Scores That Are Often Confused (TOM p130)", "Score|Key", "5|Separate pits under 2 mm", "6|Pits merged into bands", "7|Less than half of the surface lost", "8|More than half lost"),
    ], "Ten incisors in a row numbered 0 to 9, from glossy to lost outer enamel with a cervical rim.", [
        "Fluoride level that causes mottling?|More than 1 ppm in drinking water [TOM p130]",
        "Which cells are affected?|Ameloblasts [TOM p130]",
        "Which protein is retained in the maturation phase?|Amelogenin [TOM p130]",
        "Which dentition is worse?|Permanent [TOM p130]",
        "What are the lines of score 1?|Thin white opaque lines along the perikymata [TOM p130]",
        "Score 4?|Entire surface markedly opaque or chalky white [TOM p130]",
        "Score 5?|Round pits less than 2 mm in diameter [TOM p130]",
        "Score 6?|Pits merge into bands under 2 mm in height [TOM p130]",
        "Score 7 versus 8?|Outer enamel lost over less than half, or more than half [TOM p130]",
        "Score 9?|Major loss of outer enamel, changed shape and a cervical rim of opaque enamel [TOM p130]",
        "Why do these teeth turn brown?|Food and medicine stains and breakdown of extra protein [TOM p130]",
        "Moderate form on a film?|Rounded dark shadows in straight lines across the tooth [TOM p131]",
        "Severe form on a film?|Shriveled crown with small spikes on a stunted base [TOM p131]",
        "What happens to the pulp chamber?|It may be enlarged [TOM p131]",
        "Bleaching solution?|Ether 0.2 mL, hydrochloric acid 30 percent 1 mL and hydrogen peroxide 30 percent 1 mL [TOM p145]"]),

    _topic("eruption_time", "Premature and Delayed Eruption; Premature Exfoliation", _SHORT, [
        "Premature: before the normal time; often lower deciduous centrals (TOM p132).",
        "Causes: family, thyroid, adrenal and gonads, early loss of deciduous teeth (TOM p132).",
        "Delayed: rickets, cretinism, cleidocranial dysplasia, fibromatosis gingivae (TOM p132).",
        "Premature exfoliation: Papillon-Lefevre syndrome, hypophosphatasia (TOM p135-136).",
        "Alveolar bone loss lies behind early shedding (TOM p136)."
    ], "Baby teeth lost early, with bone loss and no trauma, point to a general disease. Refer before replacing them (inference from TOM p135-136).", [
        _lq([("S", "(a) Premature eruption; (b) Delayed eruption; (c) Premature exfoliation."),
             ("B", "(1) Endocrine causes of premature eruption; (2) Systemic causes of delayed eruption; (3) Local cause of delayed eruption; (4) Syndrome with premature exfoliation; (5) Two blood or metabolic disorders with early tooth loss.")],
            [("Premature eruption", "The eruption of teeth may occur before their normal eruption time.", "TOM p132")]),
        _sec("2. Premature Eruption", """*(TOM p132)*
* **Etiology:** familial; endocrine (**thyroid, adrenals, gonads**; adrenogenital syndrome).
* **Site:** one or two teeth, mostly deciduous mandibular central incisors.
* Well formed and normal, but may be **mobile**.
* Early loss of deciduous teeth may bring permanent teeth in early.
* DMR places **natal and neonatal teeth** here: inconvenience in suckling, soft tissue trauma; extract or round the edge *(p463)*."""),
        _sec("3. Delayed Eruption", """*(TOM p132)*
* **Systemic:** rickets, cretinism, cleidocranial dysplasia.
* **Local:** fibromatosis gingivae, where dense tissue blocks eruption.
* **Features:** partly impacted permanent teeth, deviated eruption path, pseudoanodontia.
* **Management:** extract the primary tooth and keep a **space maintainer** until the permanent tooth erupts."""),
        _sec("4. Premature Exfoliation", """*(TOM p135-136)*

| Group | Causes |
| :--- | :--- |
| **Syndrome** | Papillon-Lefevre |
| **Hereditary** | Familial juvenile periodontitis, familial fibrous dysplasia |
| **Listed as nutritional** | Hypophosphatasia, cyclic neutropenia (printed so) |
| **Others** | Histiocytosis, acrodynia |

* **Features:** widespread loss of alveolar bone; loosening, migration and spontaneous loss of teeth.
* **Management:** none, except to correct the cause."""),
    ], [
        _cmp("Premature versus Delayed Eruption (TOM p132)", "Point|Premature|Delayed", "Endocrine link|Thyroid, adrenal, gonads|Cretinism", "Local cause|Early loss of the deciduous tooth|Fibromatosis gingivae", "Management|As for natal teeth|Extract primary tooth, space maintainer"),
    ], "Time line with the normal eruption date in the middle, causes of early eruption on the left and of delay on the right.", [
        "Which teeth usually erupt early?|Deciduous mandibular central incisors [TOM p132]",
        "Which glands alter eruption?|Thyroid, adrenals and gonads [TOM p132]",
        "Which syndrome gives early eruption?|Adrenogenital syndrome [TOM p132]",
        "When do permanent teeth erupt early?|After premature loss of deciduous teeth [TOM p132]",
        "Systemic causes of delay?|Rickets, cretinism and cleidocranial dysplasia [TOM p132]",
        "Local cause of delay?|Fibromatosis gingivae [TOM p132]",
        "Which false picture may delayed eruption give?|Pseudoanodontia [TOM p132]",
        "Management of delayed eruption?|Extract the primary tooth and use a space maintainer [TOM p132]",
        "Syndrome with premature exfoliation?|Papillon-Lefevre syndrome [TOM p135]",
        "Hereditary causes of premature exfoliation?|Familial juvenile periodontitis and familial fibrous dysplasia [TOM p135]",
        "Two more causes?|Hypophosphatasia and cyclic neutropenia [TOM p136]",
        "What is lost before the tooth?|Supporting alveolar bone [TOM p136]",
        "Management of premature exfoliation?|Correct the etiological factor [TOM p136]"]),

    _topic("impacted_teeth", "Embedded and Impacted Teeth", _LONG, [
        "Embedded: no eruptive force. Impacted: a physical barrier (TOM p132, DMR p464).",
        "Third molars, then maxillary canines (TOM p132, DMR p464).",
        "Winter: mesioangular, distoangular, vertical, horizontal (TOM p132-133).",
        "Risks: dentigerous cyst, pocket, root resorption, pain, trismus (TOM p132).",
        "Surgical exposure with orthodontics for a canine; removal if symptomatic (TOM p134)."
    ], "Name it by the crown. The way the crown points gives the impaction its name (TOM p132-133).", [
        _lq([("L", "Define embedded and impacted teeth. Describe the etiology, clinical features, Winter's classification, complications and management."),
             ("S", "(a) Winter's classification of impacted mandibular third molars; (b) Effects of impacted teeth; (c) Causes of impaction."),
             ("B", "(1) Embedded versus impacted; (2) Commonest impacted teeth; (3) Systemic diseases with impaction; (4) Mesioangular impaction; (5) Complications of surgical removal.")],
            [("Embedded teeth", "Embedded teeth are those which are unerupted, usually because of lack of eruptive force.", "TOM p132"),
             ("Impacted teeth", "Impacted teeth are those which are prevented from erupting by some physical barrier in eruption path.", "TOM p132")]),
        _sec("2. Etiology", """*(TOM p132)*
* **Lack of space:** crowding; early loss of deciduous teeth with closure of the space.
* **Rotation** of the tooth bud: wrong direction.
* **Systemic disease:** osteopetrosis, ectodermal dysplasia, cleidocranial dysostosis, rickets, cretinism.
* **Overlying cyst or tumor.**
* **Trauma.**"""),
        _sec("3. Clinical Features and Effects", """* **Site:** maxillary and mandibular third molars and maxillary canines, then premolars and supernumerary teeth *(TOM p132)*. Mandibular third molars more than maxillary *(DMR p464)*.

### Effects *(TOM p132)*
1. **Dentigerous cyst** and destruction of bone.
2. Periodontal pocket and infection.
3. **Resorption of roots** of adjacent teeth.
4. Periodic pain and **trismus** when infected.
5. Referred pain.
6. Other cysts and tumors."""),
        _sec("4. Winter's Classification of the Mandibular Third Molar", """*(TOM p132-133)*

| Type | Position |
| :--- | :--- |
| **Mesioangular** | Oblique; crown points mesially, usually touching the distal surface of the second molar |
| **Distoangular** | Oblique; crown points distally to the ramus, roots near the distal root of the second molar |
| **Vertical** | Normal vertical position, blocked by the second molar or the anterior border of the ramus |
| **Horizontal** | Horizontal to the body of the mandible; crown may or may not touch the second molar |

The diagram in the book also shows **inverted** and **transverse** impaction *(TOM p133, Fig 6.62)*.

The film shows the extent and type of impaction; Winter's lines help to plan surgery *(DMR p464)*. If a **large follicular cyst** is present, advise **CT** before surgery *(DMR p464, figure legend)*."""),
        _sec("5. Management", """* **Surgical exposure** with orthodontic treatment, as for maxillary canines *(TOM p134)*.
* **Surgical removal** when the tooth causes problems *(TOM p134, DMR p464)*.
* **Complications:** transient or permanent sensory loss, alveolitis, trismus, infection, fracture, periodontal injury, injury to adjacent teeth *(TOM p134)*."""),
    ], [
        _cmp("Embedded, Impacted and Submerged (TOM p132, p134, DMR p464)", "Term|Reason|Position", "Embedded|No eruptive force|Unerupted", "Impacted|Physical barrier|Unerupted or partly erupted", "Submerged|Ankylosis|Below the plane of occlusion"),
        _cmp("Winter's Four Positions (TOM p132-133)", "Type|Crown points", "Mesioangular|To the second molar, oblique", "Distoangular|To the ramus, oblique", "Vertical|Upward", "Horizontal|Forward, lying flat"),
    ], "Four sketches of the lower third molar against the second molar and ramus: mesioangular, distoangular, vertical and horizontal.", [
        "Define embedded tooth.|Unerupted because of lack of eruptive force [TOM p132, DMR p464]",
        "Define impacted tooth.|Prevented from erupting by a physical barrier [TOM p132, DMR p464]",
        "Commonest impacted teeth?|Third molars and maxillary canines [TOM p132, DMR p464]",
        "Main local cause?|Lack of space from crowding or early loss of deciduous teeth [TOM p132]",
        "Systemic diseases with impaction?|Osteopetrosis, ectodermal dysplasia, cleidocranial dysostosis, rickets and cretinism [TOM p132]",
        "Who classified third molar impactions?|Winter [TOM p132]",
        "Describe mesioangular impaction.|Oblique tooth with the crown pointing mesially to the second molar [TOM p132]",
        "Describe distoangular impaction.|Crown points distally to the ramus [TOM p133]",
        "What blocks a vertical impaction?|Second molar or the anterior border of the ramus [TOM p133]",
        "Which cyst goes with impacted teeth?|Dentigerous cyst [TOM p132]",
        "Effect on neighboring teeth?|Root resorption and periodontal pockets [TOM p132]",
        "Treatment for an impacted maxillary canine?|Surgical exposure with orthodontic treatment [TOM p134]",
        "Complications of surgery?|Sensory loss, alveolitis, trismus, infection, fracture and periodontal injury [TOM p134]",
        "When is CT advised in DMR?|When a large follicular cyst accompanies the tooth [DMR p464]"]),

    _topic("third_molar_assessment", "Radiographic Assessment of the Impacted Mandibular Third Molar", _LONG, [
        "Look at angulation, crown, root, canal, depth, bone and ramus (TOM p133-134).",
        "Tramlines are the two thin opaque walls of the inferior dental canal (TOM p133).",
        "Lost, narrowed, diverted tramlines or a dark band show contact (TOM p133).",
        "Winter's lines: white, amber, red (TOM p133).",
        "Red line 5 mm or more: difficult extraction (TOM p133-134)."
    ], "White for the teeth, amber for the bone, red for the danger. The red line is measured from the amber line down to the elevator point (TOM p133).", [
        _lq([("L", "Describe the radiographic assessment of an impacted mandibular third molar."),
             ("S", "(a) Tramlines (TB); (b) Winter's lines; (c) Assessment of depth of an impacted third molar."),
             ("B", "(1) What are tramlines; (2) Meaning of loss of tramlines; (3) White, amber and red lines; (4) Critical length of the red line; (5) Second molar root method.")],
            [("Tramlines", "The normal radiographic appearance of canal is too thin radiopaque line called as 'tramlines', which is evident across the root", "TOM p133"),
             ("Red line", "The third line or red line is a perpendicular dropped from the white line to the point of application of elevator, but it is measured from the amber line to this point of application of elevator.", "TOM p133")]),
        _sec("2. What to Examine", """*(TOM p133-134)*

| Part | Look for |
| :--- | :--- |
| **General** | Angulation, depth in alveolar bone, buccal or lingual obliquity |
| **Crown** | Size, shape, extent of caries, severity of resorption |
| **Root** | Number, shape, curvature (favorable or not), stage of development |
| **Canal** | Relation of apices to the inferior dental canal; roots may be grooved or, rarely, tunneled |
| **Bone** | Position of the ascending ramus (access), amount of overlying bone, texture and density, old pericoronal infection |"""),
        _sec("3. Tramlines", """The normal canal shows as **two thin radiopaque lines** across the root *(the book prints "too thin radiopaque line")* *(TOM p133)*.

| Sign | Meaning *(TOM p133)* |
| :--- | :--- |
| **Loss of tramlines** | Root and canal are in contact |
| **Narrowing of tramlines** | Lingual aspect of the root is grooved |
| **Change in direction at the apex** | Apex is grooved |
| **Radiolucent band across the root** | Root is tunneled by the canal |"""),
        _sec("4. Winter's Lines", """Three imaginary lines on a **geometrically accurate periapical radiograph** *(TOM p133-134)*.

1. **White line:** along the **occlusal surfaces** of the erupted first and second molars.
2. **Amber line:** along the **crest of the interdental bone** between first and second molars, extended distally along the internal oblique ridge. It shows the margin of alveolar bone around the tooth.
3. **Red line:** perpendicular from the white line to the **point of application of the elevator**, measured from the amber line. It gives the **depth** in the mandible.

**Rule:** red line of **5 mm or more** means a sufficiently difficult extraction."""),
        _sec("5. Second Molar Root Method", """* Divide the second molar root horizontally into **three parts**. Draw a horizontal line from the point of application of the elevator to the second molar *(TOM p134)*.

| Point lies opposite | Extraction |
| :--- | :--- |
| **Coronal third** | Easy |
| **Middle third** | Moderate |
| **Apical third** | Difficult |"""),
    ], [
        _cmp("Winter's Lines (TOM p133-134)", "Line|Drawn along|Tells", "White|Occlusal surfaces of the molars|Level of occlusion", "Amber|Crest of interdental bone|Margin of bone", "Red|Perpendicular to the elevator point|Depth; 5 mm or more is difficult"),
        _cmp("Four Tramline Signs (TOM p133)", "Sign|Root and canal", "Lost|Contact", "Narrowed|Lingual groove", "Diverted|Groove at the apex", "Dark band|Tunnel"),
    ], "Mesioangular third molar beside the second molar with white, amber and red lines; below it four small roots showing the tramline signs.", [
        "What are tramlines?|The two thin radiopaque lines of the inferior dental canal [TOM p133]",
        "Loss of tramlines means?|Root and canal are in contact [TOM p133]",
        "Narrowing of tramlines means?|Lingual aspect of the root is grooved by the canal [TOM p133]",
        "Change in direction at the apex means?|The apex is grooved [TOM p133]",
        "A radiolucent band across the root means?|The canal tunnels through the root [TOM p133]",
        "Two methods to assess depth?|Winter's lines and the second molar root method [TOM p133]",
        "Where is the white line?|Along the occlusal surfaces of the first and second molars [TOM p133]",
        "Where is the amber line?|Along the interdental bone crest between the molars, extended distally along the internal oblique ridge [TOM p133]",
        "Where is the red line?|Perpendicular from the white line to the elevator point, measured from the amber line [TOM p133]",
        "Critical length of the red line?|5 mm or more [TOM p134]",
        "Which film is needed for Winter's lines?|A geometrically accurate periapical radiograph [TOM p133]",
        "Elevator point opposite the middle third?|Moderate difficulty [TOM p134]",
        "What do you note in the roots?|Number, shape, curvature and stage of development [TOM p133]",
        "Why look at the ramus?|It decides the access to the tooth [TOM p134]"]),

    _topic("ankylosis", "Ankylosis (Submerged Teeth)", _SHORT, [
        "Fusion of cementum or dentin with alveolar bone (TOM p134).",
        "Submerged teeth lie below the plane of occlusion (DMR p464).",
        "Mandibular deciduous first molar most often (TOM p134).",
        "Solid sound on percussion, no mobility (TOM p134).",
        "Film: break in the periodontal ligament space (TOM p134)."
    ], "Tap it and compare. A solid note instead of the normal dull, cushioned one means no ligament (TOM p134).", [
        _lq([("S", "(a) Ankylosis of teeth; (b) Submerged teeth; (c) Infraocclusion."),
             ("B", "(1) Define ankylosis; (2) Commonest tooth; (3) Percussion sound; (4) Radiographic sign; (5) Effects on the permanent tooth.")],
            [("Submerged teeth", "Submerged teeth are deciduous teeth that have undergone variable degree of root resorption and then have become ankylosed to bone.", "TOM p134"),
             ("Ankylosis", "Ankylosis occurs due to anatomic fusion of cementum or dentin with alveolar bone.", "TOM p134"),
             ("Submerged teeth (DMR)", "Submerged teeth are those which, lie below the plane of occlusion.", "DMR p464")]),
        _sec("2. Etiology", """*(TOM p134)*
* Regarded as an interruption in the **rhythm of eruption**.
* **Familial** pattern; local change in metabolism.
* **Trauma:** breaks the ligament, the natural barrier that keeps osteoblasts from laying bone on cementum.
* **Infection**; abnormal **tongue pressure**.
* Chemical and thermal irritation, local failure of bone growth, injury.
* Unerupted permanent teeth may be ankylosed by **enostosis of enamel**."""),
        _sec("3. Clinical Features", """*(TOM p134)*
* **Age:** second decade.
* **Site:** mandibular deciduous **first molars**, then anterior teeth. One ankylosed tooth makes others more likely.
* **Infraocclusion:** the tooth sinks below the occlusal level.
* **No mobility**, even after root resorption.
* **Percussion:** solid sound, against the dull cushioned sound of a normal tooth.
* **Effects:** exfoliation and replacement prevented, malocclusion, local periodontal disturbance, caries."""),
        _sec("4. Radiographic Features and Management", """* **Break in the continuity** of the ligament space marks the area of ankylosis *(TOM p134)*.
* Look for the permanent successor; it may be absent *(DMR p464, figure legend)*.
* **Management:** observe; surgical excision if required *(TOM p134)*."""),
    ], [
        _cmp("Ankylosed versus Normal Tooth (TOM p134)", "Test|Ankylosed|Normal", "Percussion|Solid sound|Dull, cushioned sound", "Mobility|None|Physiologic", "Ligament space|Broken or absent|Continuous", "Level|Below occlusion|At occlusion"),
    ], "Deciduous molar below the occlusal line, its root joined to bone where the ligament line is broken.", [
        "Define ankylosis.|Anatomic fusion of cementum or dentin with alveolar bone [TOM p134]",
        "What are submerged teeth?|Deciduous teeth ankylosed after some root resorption, lying below the occlusal plane [TOM p134, DMR p464]",
        "Commonest tooth?|Mandibular deciduous first molar [TOM p134]",
        "Decade?|Second [TOM p134]",
        "Sound on percussion?|Solid [TOM p134]",
        "Why is it not mobile?|There is no ligament between tooth and bone [TOM p134]",
        "How does trauma cause it?|It breaks the ligament that keeps osteoblasts off the cementum [TOM p134]",
        "How may an unerupted permanent tooth be ankylosed?|By enostosis of enamel [TOM p134]",
        "What is infraocclusion?|Tooth lies below the level of occlusion [TOM p134]",
        "Radiographic sign?|Break in the continuity of the periodontal ligament space [TOM p134]",
        "Effect on the successor?|Delayed eruption of the permanent tooth [TOM p134]",
        "Management?|Observation, surgical excision if required [TOM p134]"]),

    _topic("transposition_ectopic", "Transposition, Eruption Sequestrum and Ectopic Eruption", _LONG, [
        "Transposition: two teeth have exchanged positions (TOM p134, DMR p463).",
        "Permanent canine: with the lateral incisor in TOM (p134), first premolar in DMR (p463).",
        "Eruption sequestrum: spicule of dead bone over an erupting permanent molar (TOM p135).",
        "Ectopic eruption: tooth erupts at the wrong place; boys more (TOM p135).",
        "Permanent first molar may lock against the primary second molar (TOM p135)."
    ], "A sliver of bone on the gum over an erupting molar in a child needs no surgery in most cases. It comes away by itself (TOM p135).", [
        _lq([("S", "(a) Transposition; (b) Eruption sequestrum; (c) Ectopic eruption."),
             ("B", "(1) Tooth most often transposed; (2) Does transposition occur in primary teeth; (3) Site of eruption sequestrum; (4) Causes of ectopic eruption; (5) Appliance for ectopic first molar.")],
            [("Transposition", "Tooth may be found occupying an unusual position in relation to other teeth, in the dental arch, i.e. two teeth apparently exchanging their position.", "TOM p134"),
             ("Eruption sequestrum", "It is a tiny irregular spicule of nonviable bone overlying the crown of an erupting permanent molar.", "TOM p135"),
             ("Ectopic eruption", "In this condition, eruption of the teeth does not occur at normal location.", "TOM p135")]),
        _sec("2. Transposition", """* **Permanent canine** most often: with the **lateral incisor** *(TOM p134)*; with the **first premolar** *(DMR p463; also the TOM figures 6.68 and 6.69)*. **Answer: canine with first premolar.**
* The **second premolar** may lie between the first and second molars *(TOM p134, DMR p463)*.
* Central with lateral incisor is rare. **Not in the primary dentition** *(TOM p134)*.
* **Film:** unusual sequence of teeth *(TOM p134, DMR p463)*.
* **Management:** alter the teeth prosthetically for function and esthetics *(TOM p135, DMR p463)*; orthodontics may bring them to the correct place *(DMR p463)*."""),
        _sec("3. Eruption Sequestrum", """*(TOM p135)*
* As a molar erupts it may separate a small **corkscrew-like** piece of bone. If the spicule is large or eruption is fast, it is not fully resorbed.
* Lies over the **central occlusal fossa**, within soft tissue. As cusps emerge it sequestrates through the mucosa and is lost.
* **Symptoms:** slight soreness, from compression and movement of the spicule on chewing.
* **Film:** tiny irregular opacity over the central fossa, **separate from the tooth**.
* **Management:** remove the spicule if necessary."""),
        _sec("4. Ectopic Eruption", """*(TOM p135)*
* **Etiology:** large teeth; small or posteriorly placed maxilla; abnormal angulation; delayed calcification.
* **Boys** more than girls. The tooth is often **lingual** to its normal place.
* The permanent first molar erupts into the roots of the **primary second molar** and may destroy its distal root. It may become **hopelessly locked** and cause premature exfoliation.
* **Management:** **brass looped wires** in the contact area."""),
    ], [
        _cmp("Three Eruption Faults (TOM p134-135)", "Point|Transposition|Eruption sequestrum|Ectopic eruption", "Problem|Two teeth exchanged|Bone spicule over crown|Wrong location", "Tooth|Permanent canine|Permanent molar|Permanent first molar", "Treatment|Prosthetic, orthodontic|Remove if needed|Brass wire"),
        _cmp("Partner of the Transposed Canine (TOM p134, DMR p463)", "Book|Partner", "TOM text|Lateral incisor", "DMR and TOM figures|First premolar"),
    ], "Three panels: canine and premolar exchanged, spicule over a molar fossa, first molar locked under the primary second molar.", [
        "Define transposition.|Two teeth have exchanged positions in the arch [TOM p134, DMR p463]",
        "Tooth most often involved?|Permanent canine [TOM p134]",
        "Its partner in each book?|Lateral incisor in TOM, first premolar in DMR [TOM p134, DMR p463]",
        "Does it occur in primary teeth?|No [TOM p134]",
        "Which transposition is rare?|Central with lateral incisor [TOM p134, DMR p463]",
        "What is an eruption sequestrum?|A spicule of nonviable bone over an erupting permanent molar [TOM p135]",
        "Where does the spicule lie?|Over the central occlusal fossa, within soft tissue [TOM p135]",
        "Symptoms?|Slight soreness on chewing [TOM p135]",
        "Film appearance?|Tiny irregular opacity separate from the tooth [TOM p135]",
        "Why is the spicule not resorbed?|It is large or eruption is fast [TOM p135]",
        "Causes of ectopic eruption?|Large teeth, small or posterior maxilla, abnormal angulation and delayed calcification [TOM p135]",
        "Which root may be destroyed?|Distal root of the primary second molar [TOM p135]",
        "Treatment of ectopic eruption?|Brass looped wires in the contact area [TOM p135]",
        "Which sex has more ectopic eruption?|Boys [TOM p135]"]),

    _topic("attrition", "Attrition", _LONG, [
        "Physiologic wear from tooth-to-tooth contact (TOM p136, DMR p473).",
        "Pathological when it causes functional, esthetic or sensitivity problems (TOM p136).",
        "Palatal cusps of upper and buccal cusps of lower teeth wear most (TOM p136, DMR p474).",
        "First sign: a small polished facet (TOM p136).",
        "Freeway space may stay normal by dentoalveolar compensation (TOM p137)."
    ], "Worn teeth do not always mean lost vertical dimension. The alveolus may have grown to compensate, so measure before you build up (TOM p137).", [
        _lq([("L", "Describe attrition: types, etiology, clinical and radiographic features and management."),
             ("S", "(a) Physiological and pathological attrition; (b) Dentoalveolar compensation; (c) Splints in bruxism."),
             ("B", "(1) Define attrition; (2) First sign; (3) Cusps most worn; (4) Pulp changes; (5) Occupational attrition.")],
            [("Attrition", "It is the physiologic wearing away of teeth because of tooth-to-tooth contact, as in mastication.", "TOM p136"),
             ("Attrition (DMR)", "It is the physiological wearing away of the dentition resulting from occlusal contacts between the maxillary and mandibular teeth.", "DMR p473")]),
        _sec("2. Types and Etiology", """* **Physiological:** normal aging and mastication. It keeps a good crown-root ratio and gains **1 cm** of intercoronal space, which helps third molars erupt *(TOM p136)*.
* **Pathological:** abnormal occlusion, chewing pattern or tooth structure *(TOM p136)*; excessive, as from bruxism *(DMR p474)*.

### Causes of Pathological Attrition *(TOM p136)*
* **Abnormal occlusion:** malocclusion and crowding; tooth loss, which loads the remaining teeth; premature contact in edge-to-edge bite.
* **Abnormal chewing habits:** bruxism; chronic chewing of coarse, abrasive food or tobacco.
* **Occupation:** abrasive dust in the mouth.
* **Structural defect:** amelogenesis and dentinogenesis imperfecta.
* DMR: depends on abrasive diet, salivary factors, mineralization and emotional tension *(p473-474)*."""),
        _sec("3. Clinical Features", """* **99 percent** of young adults *(DMR p474)*. **Men** more, from greater masticatory force *(TOM p136, DMR p474)*.
* **Surfaces:** occlusal, incisal and proximal only. Severe wear is seldom seen in primary teeth *(TOM p136)*.
* **Most worn:** palatal cusps of maxillary and buccal cusps of mandibular posterior teeth *(TOM p136, DMR p474)*.
* **First sign:** small polished **facet** on a cusp tip or ridge; slight flattening of an incisal edge *(TOM p136)*. Lower incisal edges become pitted *(DMR p474)*.
* Similar facets at **contact points**, from slight mobility in the socket *(TOM p137)*.
* Exposed dentin turns brown. Cusps flatten; the **dental arch shortens**; secondary dentin forms *(TOM p137)*.
* **Pathological:** severe loss, faster and less uniform *(TOM p137, DMR p474)*.

### Dentoalveolar Compensation *(TOM p137)*
Occlusal wear should reduce occlusal face height and increase the freeway space, with forward posturing. Often both stay unchanged as the alveolus compensates. This decides whether **crown lengthening** is needed before restoration."""),
        _sec("4. Radiographic Features", """* Short crown, flat planes, loss of incisal or occlusal enamel; neighbors show the same pattern *(TOM p137, DMR p474)*.
* **Pulp chamber and canals narrowed** by secondary dentin, up to obliteration *(TOM p137, DMR p474)*.
* **Widened ligament space** if mobile; some alveolar bone loss; occasional **hypercementosis** *(TOM p137, DMR p474)*."""),
        _sec("5. Management", """* Decide by wear for age, etiology, symptoms and the patient's wish *(TOM p137)*.

| Splint *(TOM p137)* | Use |
| :--- | :--- |
| **Soft bite guard** | Breaks the habit or simply protects the teeth |
| **Localized occlusal interference splint** | Breaks the habit; easily worn by day |
| **Stabilization splint** | Ideal occlusion reduces bruxism; helps record centric relation |

* **Night guard** in bruxism *(TOM p137)*; mouth guard *(DMR p474)*.
* Correct malocclusion, stop tobacco chewing, avoid coarse food *(TOM p137)*.
* Treat sensitivity, esthetics, function and lost vertical space *(TOM p137)*."""),
    ], [
        _cmp("Physiological versus Pathological Attrition (TOM p136-137, DMR p474)", "Feature|Physiological|Pathological", "Cause|Aging, mastication|Bruxism, malocclusion, weak tooth", "Speed|Slow, uniform|Fast, uneven", "Problem|None|Function, esthetics, sensitivity"),
        _cmp("Three Splints (TOM p137)", "Splint|Main use", "Soft guard|Protects teeth", "Localized interference|Breaks habit by day", "Stabilization|Ideal occlusion, centric record"),
    ], "Molar before and after attrition: flat facets on the functional cusps, exposed dentin and a narrowed pulp.", [
        "Define attrition.|Physiologic wearing of teeth from tooth-to-tooth contact [TOM p136]",
        "When is it pathological?|When it causes functional, esthetic or sensitivity problems [TOM p136]",
        "One benefit of attrition?|Gains 1 cm of space and helps third molar eruption [TOM p136]",
        "Which surfaces wear?|Occlusal, incisal and proximal [TOM p136, DMR p473]",
        "Which cusps wear most?|Upper palatal and lower buccal [TOM p136, DMR p474]",
        "First clinical sign?|Small polished facet on a cusp tip or ridge [TOM p136]",
        "Why do contact points wear?|Teeth move slightly in their sockets [TOM p137]",
        "How often is it seen in young adults?|In 99 percent [DMR p474]",
        "Why more in men?|Greater masticatory forces [TOM p136]",
        "Why does the arch shorten?|Mesiodistal diameters are reduced [TOM p137]",
        "What is dentoalveolar compensation?|Freeway space and facial height stay the same despite wear [TOM p137]",
        "Pulp change on the film?|Narrowing by secondary dentin [TOM p137, DMR p474]",
        "Which structural defects predispose?|Amelogenesis and dentinogenesis imperfecta [TOM p136]",
        "Which splint records centric relation?|Stabilization splint [TOM p137]",
        "What does the ligament space show?|Widening if the tooth is mobile [TOM p137, DMR p474]"]),

    _topic("abrasion", "Abrasion", _LONG, [
        "Pathological wear by external agents (TOM p137).",
        "Horizontal brushing: V or wedge at the cementoenamel junction (TOM p138, DMR p474).",
        "Left side in right-handed people (TOM p138, DMR p475).",
        "Film: well-defined semilunar radiolucency (TOM p138, DMR p475).",
        "Pulp is rarely exposed, as secondary dentin keeps pace (TOM p138, DMR p475)."
    ], "Sharp margin and hard polished floor: abrasion. When the lesion turns round and shallow, acid is helping (TOM p138).", [
        _lq([("L", "Describe abrasion of teeth: etiology, clinical and radiographic features, differential diagnosis and management."),
             ("S", "(a) Toothbrush injury; (b) Dental floss injury; (c) Demastication."),
             ("B", "(1) Define abrasion; (2) Side affected in a right-handed person; (3) Occupational abrasion; (4) Shape on the film; (5) Ritual abrasion.")],
            [("Abrasion", "It is the pathological wearing away of tooth substance through abnormal mechanical process caused by external agents.", "TOM p137"),
             ("Abrasion (DMR)", "This is the nonphysiological wearing of teeth by the contact with foreign substances.", "DMR p474")]),
        _sec("2. Etiology", """*(TOM p138, DMR p474)*

| Cause | Surface or example |
| :--- | :--- |
| **Horizontal brushing** | Cervical area |
| **Abrasive dentifrice** | Incisal surface, as printed in TOM |
| **Habit** | Pipe smoking (incisal edges of upper and lower anteriors), opening bobby or hair pins |
| **Occupation** | Nails, pins or thread held by carpenters, shoemakers, tailors |
| **Floss, toothpicks** | Proximal cervical area |
| **Denture clasps** | DMR list |
| **Ritual abrasion** | Mainly in Africa |

* **Demastication:** wear quickened by chewing an abrasive substance between opposing teeth; has features of both attrition and abrasion *(TOM p138)*."""),
        _sec("3. Toothbrush Injury", """* **Mechanism:** back and forth movement with heavy pressure. The bristles form a wedge between crown and root *(TOM p138, DMR p474)*.
* **Site:** labial and buccal surfaces of maxillary premolars, canines and incisors; upper **premolars first** *(DMR p474-475)*. Exposed root surfaces *(TOM p138)*. **Left side** in a right-handed person, and vice versa.
* **Shape:** V or wedge-shaped ditch at the cementoenamel junction, limited coronally by enamel *(TOM p138)*.
* **Signs:** sharp angle at depth and at the enamel edge; smooth, hard, **highly polished** dentin. Rounder and shallower if erosion is added *(TOM p138)*.
* **Sensitivity** from exposed dentin *(TOM p138, DMR p475)*.
* **Secondary dentin** protects the pulp *(TOM p138, DMR p475)*."""),
        _sec("4. Floss and Toothpick Injury", """* Cervical part of proximal surfaces, just above the gingiva *(TOM p138, DMR p475)*.
* **Distal** grooves are deeper than mesial: pulling the floss forward gives more pressure than pushing it back *(TOM p138, DMR p475)*."""),
        _sec("5. Radiographic Features and Differential Diagnosis", """* **Toothbrush:** radiolucent defect at the cervical level, well-defined **semilunar** shape with borders of **increasing density**. Pulp partly or fully sclerosed in severe cases *(TOM p138-139, DMR p475)*.
* **Floss:** **narrow semilunar** radiolucency in the interproximal cervical area *(TOM p139, DMR p475)*.
* **Cervical caries** may look the same; inspect clinically *(DMR p475)*."""),
        _sec("6. Management", """1. Change tooth cleaning habits.
2. Remove the cause.
3. Restore for esthetics and to prevent further wear.
*(TOM p139, DMR p475)*"""),
    ], [
        _cmp("Toothbrush versus Floss Injury (TOM p138-139, DMR p474-475)", "Feature|Toothbrush|Floss", "Surface|Labial, buccal cervical|Proximal cervical", "Shape|V or wedge|Narrow groove", "Worse side|Left in right-handers|Distal surface"),
        _cmp("Abrasion versus Cervical Caries (TOM p138, DMR p475)", "Feature|Abrasion|Caries", "Floor|Hard, polished|Soft (extra)", "Check|Clinical inspection|Clinical inspection"),
    ], "Premolar with a sharp V notch at the neck and a brush beside it; film view with a semilunar radiolucency.", [
        "Define abrasion.|Pathological wear of tooth substance by an abnormal mechanical process from external agents [TOM p137]",
        "What is demastication?|Wear hastened by chewing an abrasive substance between the teeth [TOM p138]",
        "Shape of toothbrush abrasion?|V or wedge at the cementoenamel junction [TOM p138, DMR p474]",
        "Side affected in a right-handed person?|Left [TOM p138, DMR p475]",
        "First teeth affected?|Upper premolars [DMR p475]",
        "How does the exposed dentin look?|Highly polished [TOM p138]",
        "What does a rounded shallow lesion suggest?|An element of erosion [TOM p138]",
        "Why is the pulp rarely exposed?|Secondary dentin keeps pace with the wear [TOM p138, DMR p475]",
        "Site of floss injury?|Cervical part of the proximal surface, just above the gingiva [TOM p138, DMR p475]",
        "Why is the distal groove deeper?|Pulling forward gives more pressure than pushing back [DMR p475]",
        "Shape on the film?|Semilunar radiolucency with borders of increasing density [TOM p138, DMR p475]",
        "Lesion it may simulate?|Cervical caries [DMR p475]",
        "Which workers get it?|Carpenters, shoemakers and tailors [TOM p138]",
        "Where is ritual abrasion seen?|Mainly in Africa [TOM p138]",
        "Management?|Modify habits, remove the cause and restore [TOM p139, DMR p475]"]),

    _topic("erosion", "Erosion", _LONG, [
        "Loss of tooth by a chemical process without bacteria (TOM p139, DMR p475).",
        "Intrinsic: reflux and vomiting, lingual surfaces (TOM p139, DMR p475).",
        "Extrinsic: acidic drinks and citrus, labial surfaces (TOM p139, DMR p475).",
        "Smooth, shallow, polished, scooped depression; cupping of dentin (TOM p139).",
        "Pink spot when enamel and dentin are thin (TOM p139, DMR p475)."
    ], "The surface tells the source. Palatal loss on upper teeth: ask, kindly and in private, about vomiting (from TOM p139, DMR p475).", [
        _lq([("L", "Describe dental erosion: types, etiology, clinical and radiographic features and management."),
             ("S", "(a) Intrinsic and extrinsic erosion; (b) Erosion in anorexia nervosa and chronic vomiting; (c) Management of erosion."),
             ("B", "(1) Define erosion; (2) Acid in chronic vomiting; (3) Cupping; (4) Two medicines causing erosion; (5) Occupations at risk.")],
            [("Erosion", "It is the loss of tooth substance by chemical process that does not involve known bacterial action.", "TOM p139"),
             ("Erosion (DMR)", "It is a result of chemical action not involving bacteria.", "DMR p475")]),
        _sec("2. Types and Etiology", """* **Intrinsic:** gastroesophageal reflux, vomiting. **Extrinsic:** acidic beverages, citrus fruits *(TOM p139)*.

| Cause *(TOM p139)* | Detail |
| :--- | :--- |
| **Local acidosis** | In periodontal tissue damaged by traumatogenic occlusion |
| **Chronic vomiting** | Gastric **hydrochloric acid** dissolves lingual enamel; alcoholism, peptic ulcer, gastritis, pregnancy, drug side effect |
| **Anorexia nervosa** | Vomiting after bouts of uncontrolled eating between periods of starvation |
| **Food and drink** | Carbonated drinks, lemon juice, most fruits and juices |
| **Occupation** | Manufacture of lead batteries, sanitary cleaners, soft drinks |
| **Swimming pool** | Poorly monitored pH |
| **Medication** | Chewable vitamin C, aspirin tablets |"""),
        _sec("3. Clinical Features", """* **Site:** labial and buccal surfaces, gingival third of anterior teeth; sometimes proximal. Several teeth *(TOM p139)*; incisors more *(DMR p475)*.
* **Extrinsic** acid: labial and buccal. **Intrinsic** acid: lingual and palatal *(TOM p139, DMR p475)*.
* **Lesion:** shallow, broad, smooth, highly polished, scooped-out depression near the cementoenamel junction; **no chalkiness** *(TOM p139)*.
* **Palatal lesion:** central exposed dentin with a border of unaffected enamel *(TOM p139)*.
* **Cupping** in dentin *(TOM p139)*. **Pink spot:** pulp color through thin enamel and dentin *(TOM p139, DMR p475)*.
* Hypersensitivity; secondary dentin. Severe cases damage dentin or pulp *(TOM p139)*."""),
        _sec("4. Radiographic Features and Differential Diagnosis", """* Radiolucent defect of the crown; margins well-defined or diffuse *(TOM p139, DMR p475)*.
* **Abrasion:** erosion has **more rounded** edges *(DMR p475)*.
* **Restorations stand above** the remaining tooth surface *(DMR p475)*."""),
        _sec("5. Management", """*(TOM p139, DMR p475)*
1. **Diet advice**; **sugar-free chewing gum**.
2. **Fluoride mouthwash.**
3. Modify brushing.
4. **Glass ionomer** restoration, to prevent more damage and pulp exposure.
5. Refer to a **physician** for vomiting."""),
    ], [
        _cmp("Intrinsic versus Extrinsic Erosion (TOM p139, DMR p475)", "Feature|Intrinsic|Extrinsic", "Acid|Gastric hydrochloric acid|Food, drinks, work", "Surface|Lingual, palatal|Labial, buccal", "Action|Refer to physician|Diet advice"),
        _cmp("Erosion versus Abrasion (TOM p138-139, DMR p475)", "Feature|Erosion|Abrasion", "Agent|Acid|Friction", "Shape|Broad, shallow, scooped|V or wedge", "Edge|Rounded|Sharp"),
    ], "Upper incisor in section with palatal loss from gastric acid, another with a labial scooped lesion from drinks, and a cupped molar cusp.", [
        "Define erosion.|Loss of tooth substance by a chemical process without known bacterial action [TOM p139]",
        "Intrinsic causes?|Gastroesophageal reflux and vomiting [TOM p139]",
        "Extrinsic causes?|Acidic beverages and citrus fruits [TOM p139]",
        "Which acid acts in vomiting?|Gastric hydrochloric acid [TOM p139]",
        "Which surface does vomiting affect?|Lingual or palatal [TOM p139, DMR p475]",
        "Which surface does diet affect?|Labial and buccal [TOM p139, DMR p475]",
        "Which psychiatric illness causes it?|Anorexia nervosa [TOM p139]",
        "Two medicines?|Chewable vitamin C and aspirin [TOM p139]",
        "Occupations at risk?|Makers of lead batteries, sanitary cleaners and soft drinks [TOM p139]",
        "Describe the lesion.|Shallow, broad, smooth, polished, scooped-out depression [TOM p139]",
        "Is the surface chalky?|No [TOM p139]",
        "Cause of the pink spot?|Pulp color through thin enamel and dentin [TOM p139, DMR p475]",
        "How do edges differ from abrasion?|More rounded [DMR p475]",
        "What do old fillings show?|Their margins project above the tooth [DMR p475]",
        "Restorative material?|Glass ionomer cement [TOM p139]"]),

    _topic("abfraction", "Abfraction and Comparison of Tooth Wear", _SHORT, [
        "Loss of tooth from flexure under occlusal stress; stress lesion (TOM p139).",
        "Eccentric force concentrates at the cervical margin (TOM p139).",
        "Deep, narrow V notch on single teeth (TOM p140, DMR p475).",
        "Bite guard and bonded restoration (TOM p140).",
        "Four wear lesions: attrition, abrasion, erosion, abfraction (TOM p136-140)."
    ], "One tooth with a deep notch, and its neighbors spared: check it in lateral movement. A brush does not pick one tooth (TOM p139, DMR p475).", [
        _lq([("L", "Compare attrition, abrasion, erosion and abfraction."),
             ("S", "(a) Abfraction; (b) Non-carious cervical lesions."),
             ("B", "(1) Define abfraction; (2) Synonym; (3) Mechanism; (4) Shape; (5) How it differs from abrasion.")],
            [("Abfraction", "It is the loss of tooth structure that results from flexure which is caused by occlusal stresses.", "TOM p139"),
             ("Abfraction (DMR)", "It is the loss of tooth surface at the cervical areas due to tensile and compressive forces on the natural dentition.", "DMR p475")]),
        _sec("2. Causes and Mechanism", """*(TOM p139)*
* **Eccentric force** on a tooth concentrates at the **cervical fulcrum**. The tooth flexes, fatigues and loses the overlying structure.
* Loss depends on the **size, duration, direction, frequency and location** of the forces.
* **Occlusal restorations** may weaken resistance to stress.
* **Erosion and abrasion** predispose."""),
        _sec("3. Clinical and Radiographic Features", """* **Site:** buccal or labial cervical area of **single teeth** with excursive interference or eccentric load *(TOM p139, DMR p475)*.
* **Shape:** deep, narrow V notch with sharp line angles; **occlusal** abfraction may be a circular invagination *(TOM p140)*.
* **Film:** cervical radiolucent defect, semilunar, with borders of increasing density; pulp partly or fully obliterated in severe cases *(DMR p475)*.
* **Abrasion** involves more teeth and has a history of faulty brushing *(DMR p475)*."""),
        _sec("4. Management", """* **Bite guard** controls progress *(TOM p140)*.
* Restore deep notches with **bonded tooth-colored material** *(TOM p140)*."""),
        _sec("5. The Four Kinds of Tooth Wear", """| Feature | Attrition | Abrasion | Erosion | Abfraction |
| :--- | :--- | :--- | :--- | :--- |
| **Agent** | Tooth on tooth | Foreign object | Acid | Flexure under load |
| **Site** | Occlusal, incisal, proximal | Cervical, buccal | Labial or palatal | Cervical, single tooth |
| **Shape** | Flat facet | V or wedge, sharp | Shallow, scooped, rounded | Deep, narrow V |
| **Clue** | Matching facets | Brushing, habit | Diet, vomiting | Eccentric contact |
| **Treatment** | Splint, night guard | Change the habit | Diet, fluoride | Bite guard |

*(TOM p136-140, DMR p473-475)*"""),
    ], [
        _cmp("Abfraction versus Abrasion (TOM p138-140, DMR p475)", "Feature|Abfraction|Abrasion", "Teeth|Single|Several", "Cause|Occlusal stress|Brushing", "Notch|Deep, narrow|Wider wedge", "History|Interference|Faulty brushing"),
        _cmp("Attrition, Erosion and Abfraction (TOM p136-140)", "Lesion|Agent|Mark", "Attrition|Tooth contact|Facet", "Erosion|Acid|Scooped depression", "Abfraction|Flexure|V notch"),
    ], "Four premolars side by side with the agent and typical shape: facet, wedge, scoop and deep notch with an eccentric force arrow.", [
        "Define abfraction.|Loss of tooth structure from flexure caused by occlusal stresses [TOM p139]",
        "Synonym?|Stress lesion [TOM p139, DMR p475]",
        "Where does stress concentrate?|At the cervical margin of the tooth [TOM p139]",
        "Which forces act, in DMR?|Tensile and compressive [DMR p475]",
        "Which teeth are affected?|Single teeth with excursive interference or eccentric load [TOM p139, DMR p475]",
        "Shape of the lesion?|Deep, narrow V-shaped notch with sharp line angles [TOM p140]",
        "Form of an occlusal abfraction?|Circular invagination [TOM p140]",
        "Predisposing factors?|Erosion and abrasion [TOM p139]",
        "What role may a filling play?|An occlusal restoration weakens resistance to stress [TOM p139]",
        "How does abrasion differ?|More teeth and a history of faulty brushing [DMR p475]",
        "How is progress controlled?|Bite guard [TOM p140]",
        "How is a deep notch restored?|Bonded tooth-colored filling [TOM p140]",
        "Agent in each wear lesion?|Tooth contact, foreign object, acid and flexure [TOM p136-139]"]),

    _topic("external_resorption", "External Resorption", _LONG, [
        "Lytic process in cementum, or cementum and dentin, of the root (TOM p140).",
        "Odontoclasts lie in the periodontal ligament (TOM p140).",
        "Infection, replantation, cysts and tumors, orthodontic force, impacted teeth (TOM p140, DMR p477).",
        "Blunt or square apex; irregular lateral defect (TOM p140, DMR p478).",
        "Remove the cause early (TOM p140, DMR p479)."
    ], "Shift the tube. An internal lesion stays with the canal; an external one moves away from it (TOM p140).", [
        _lq([("L", "Describe resorption of teeth. Write in detail about external resorption."),
             ("S", "(a) Causes of external root resorption; (b) Invasive cervical resorption; (c) Differentiation of external from internal resorption."),
             ("B", "(1) Define external resorption; (2) Cells responsible; (3) Effect of a cyst on roots; (4) Appearance of the apex; (5) SLOB technique.")],
            [("Resorption of teeth", "It is a chronic progressive damage or loss of tooth structure due to the action of cells, called odontoclasts.", "TOM p140"),
             ("External resorption", "It is a lytic process occurring in the cementum or cementum and dentin of the roots of teeth.", "TOM p140"),
             ("Resorption (DMR)", "It is the removal of tooth structure by osteoclasts (odontoclasts).", "DMR p475")]),
        _sec("2. Types and Etiology", """* **Physiological:** roots of deciduous teeth. **Pathological:** permanent teeth, external or internal *(TOM p140)*.
* **External resorption:** at the apex or lateral root surface. **External-internal:** so severe that it reaches the pulp *(TOM p140)*.
* It may also affect the **crown of an unerupted tooth**; a single tooth, several, or rarely all *(DMR p477)*.

| Cause *(TOM p140, DMR p477)* | How |
| :--- | :--- |
| **Periapical infection** | Granuloma; early raggedness or blunting of the apex |
| **Replanted or implanted teeth** | Root replaced by bone (ankylosis); gradually exfoliated |
| **Cysts and tumors** | **Pressure**; connective tissue between forms osteoclasts; apex flat or scalloped |
| **Orthodontic and occlusal force** | Multiple areas; bone first, then lacunae in cementum, then dentin |
| **Impacted teeth** | Mesioangular or horizontal third molar resorbs the second molar root; its own crown or root may resorb |
| **Overextended root filling** | Sides of the root go; bone may embrace the filling, which holds the crown |
| **Idiopathic** | Burrowing type, single or multiple erupted teeth |
| **Others** | Trauma, grafting of alveolar clefts, hormonal imbalance, intracoronal bleaching, Paget's disease, periodontal treatment |"""),
        _sec("3. Clinical Features", """* **Site:** upper incisors, upper and lower premolars *(TOM p140)*; mandibular teeth, mostly central incisors, canines and premolars *(DMR p477)*. **Answer: any tooth; incisors and premolars most often.**
* **Asymptomatic** until much structure is lost *(TOM p140, DMR p477)*.
* A tooth without a root becomes **mobile**. With **ankylosis** it is immobile, in infraocclusion, with a high percussion sound *(TOM p140)*."""),
        _sec("4. Radiographic Features", """* **Apex:** smooth; the cone is replaced by a **blunt or square** end *(TOM p140, DMR p478)*. The canal looks wide at the apex *(DMR p478)*.
* **Bone and lamina dura** follow the shortened root and look normal. With a periapical inflammatory lesion the **lamina dura is lost** *(TOM p140, DMR p478)*.
* **Lateral:** irregular, one side more; an unerupted neighbor is a common cause *(TOM p140, DMR p478)*.
* **Whole tooth:** a completely embedded maxillary canine or third molar *(DMR p478)*.
* **External-internal (invasive cervical resorption):** eccentric notch, uneven areas like trabeculae; extends apically into the pulp or coronally under the enamel *(TOM p140)*."""),
        _sec("5. Differential Diagnosis", """*(TOM p140)*

| Look-alike | How to separate |
| :--- | :--- |
| **Internal resorption** | Well-demarcated ballooning of the canal. By **SLOB**, external resorption shifts away from the pulp when the angle changes |
| **Incomplete root** | Canal walls **diverge**; in resorption they converge |
| **Short root** | Conical apex; canal and foramen not visible at the extreme apex |
| **Apicoectomy** | Root filling and history |
| **Foreshortened image** | Canal and foramen not seen at the apical end |"""),
        _sec("6. Management", """* **Remove the cause** early; the most important step *(TOM p140, DMR p479)*.
* **Apicoectomy** to save the tooth *(TOM p140)*.
* **Curettage and filling** of a broad lateral defect *(TOM p140)*."""),
    ], [
        _cmp("External versus Internal Resorption (TOM p140-142, DMR p476-478)", "Feature|External|Internal", "Cells lie in|Periodontal ligament|Pulp", "Outline|Ragged, scooped from outside|Smooth, ballooned canal", "Tube shift|Moves away from the canal|Stays with the canal", "Clinical sign|Mobility, late|Pink spot"),
        _cmp("Resorbed Apex versus Incomplete Root (TOM p140)", "Feature|Resorbed apex|Incomplete root", "Canal walls|Converge|Diverge", "Apex|Blunt or square|Wide open"),
    ], "Three roots: blunt square apex with intact lamina dura, irregular lateral defect beside an impacted tooth, and invasive cervical resorption.", [
        "Define resorption of teeth.|Chronic progressive loss of tooth structure by odontoclasts [TOM p140]",
        "Where are odontoclasts in external resorption?|In the periodontal ligament [TOM p140]",
        "What is external-internal resorption?|External resorption severe enough to involve the pulp [TOM p140]",
        "How does a cyst resorb a root?|By pressure on tissue that forms osteoclasts [TOM p140]",
        "What happens to a replanted root?|It is resorbed and replaced by bone, giving ankylosis [TOM p140]",
        "Which impacted tooth harms the second molar?|Mesioangular or horizontal lower third molar [TOM p140]",
        "Teeth most affected in each book?|Upper incisors and premolars in TOM; lower incisors, canines and premolars in DMR [TOM p140, DMR p477]",
        "Shape of the resorbed apex?|Blunt or square [TOM p140, DMR p478]",
        "Lamina dura around it?|Normal, unless a periapical inflammatory lesion is the cause [TOM p140, DMR p478]",
        "Synonym of external-internal resorption?|Invasive cervical resorption [TOM p140]",
        "How does an incomplete root differ?|Its canal walls diverge [TOM p140]",
        "What does tube shift show?|External resorption moves away from the pulp [TOM p140]",
        "Which bone disease can cause it?|Paget's disease [TOM p140]",
        "Which teeth resorb completely in bone?|Embedded maxillary canine and third molar [DMR p478]",
        "Most important treatment?|Remove the cause [TOM p140, DMR p479]"]),

    _topic("internal_resorption", "Internal Resorption", _LONG, [
        "Starts in the pulp and resorbs the dentin around it (TOM p141, DMR p476).",
        "Males, fourth and fifth decades; permanent teeth (TOM p141, DMR p476).",
        "Pink tooth of Mummery (TOM p141).",
        "Film: round or oval, sharp, homogeneous, continuous with the pulp (TOM p141, DMR p476-477).",
        "Remove the pulp and it stops; extract if perforated (TOM p142)."
    ], "A pink spot in a symptom-free crown is hyperplastic pulp shining through. Take the pulp out before it perforates (TOM p141-142).", [
        _lq([("L", "Describe internal resorption: etiology, mechanism, types, clinical and radiographic features, differential diagnosis and management."),
             ("S", "(a) Pink tooth of Mummery; (b) Types of internal resorption; (c) Internal granuloma."),
             ("B", "(1) Define internal resorption; (2) Mechanism in one line; (3) Age and sex; (4) Difference from caries on the film; (5) Treatment.")],
            [("Internal resorption", "It is a condition starting in the pulp, in which the pulp chamber or the root canals or both, of the tooth expand by resorption of the surrounding dentin.", "TOM p141"),
             ("Internal resorption (DMR)", "It occurs with the pulp chamber or canal and involves the resorption of the surrounding dentin, resulting in the enlargement of the pulp space at the cost of tooth structure.", "DMR p476")]),
        _sec("2. Etiology and Mechanism", """* **Idiopathic.**
* **Inflammatory** hyperplasia of the pulp (pulp polyp).
* **Pulp treatment:** direct and indirect pulp capping, pulpotomy.
* **Others:** acute trauma, enamel invagination *(TOM p141, DMR p476)*.
* The condition may be **transient, self-limiting or progressive** *(DMR p476)*.

### Mechanism *(TOM p141)*
1. Precipitating factor
2. Vascular changes in the pulp
3. Inflammation and granulation tissue
4. Metaplasia of connective tissue and macrophages
5. Multinucleated giant cells like odontoclasts
6. Resorption of the inner wall"""),
        _sec("3. Types", """*(TOM p141)*
* **Internal inflammatory resorption:** intense inflammation; dentin replaced by inflamed granulation tissue.
* **Internal replacement (metaplastic) resorption:** no inflammatory reaction; walls replaced by bone or cementum-like bone."""),
        _sec("4. Clinical Features", """* **Fourth and fifth decades**, males *(TOM p141, DMR p476)*.
* **Teeth:** central incisor, lateral, premolar, canine, third molar in falling order *(TOM p141)*; central incisors, first and second molars *(DMR p476)*. **Answer: the central incisor.** Permanent more than primary; may be multiple.
* **Asymptomatic**, found on routine films *(TOM p141)*.
* **Pink tooth of Mummery:** pink area of the crown from hyperplastic pulp in the resorbed area *(TOM p141)*; pink spot *(DMR p476)*.
* **Crown:** dark shadow from pulp necrosis; perforation with bleeding tissue; infectious pulpitis *(TOM p141, DMR p476)*.
* **Root:** silent; weakens and **fractures**. Pulp may reach the ligament space and open into a periodontal pocket or sulcus *(TOM p141, DMR p476)*."""),
        _sec("5. Radiographic Features and Differential Diagnosis", """* Enlarged canal, **symmetrical or eccentric**; any shape: round, oval, pear, inverted or irregular *(TOM p141)*.
* **Continuous with the image of the pulp** *(DMR p476)*.
* **Homogeneous**, without trabeculae, opaque foci or pulp stones *(TOM p141, DMR p477)*.
* **Margins sharp**, smooth or slightly scalloped *(TOM p141, DMR p477)*.

### Differential Diagnosis
* **Caries:** more diffuse margins; enamel involved, with an outer opening *(TOM p142)*. In buccal or lingual caries the pulp walls can be separated from the lesion *(DMR p477)*.
* **External resorption** *(TOM p142, DMR p477)*."""),
        _sec("6. Management", """* **Extirpation of the pulp with routine endodontic treatment**, or retrograde filling, stops the process *(TOM p142)*.
* **Extraction** if perforated *(TOM p142)*. Choice depends on the stage *(DMR p477)*."""),
    ], [
        _cmp("Inflammatory versus Replacement Type (TOM p141)", "Feature|Inflammatory|Replacement", "Pulp reaction|Intense inflammation|None", "Dentin replaced by|Granulation tissue|Bone or cementum-like bone"),
        _cmp("Internal Resorption versus Caries (TOM p142, DMR p477)", "Feature|Internal resorption|Caries", "Margins|Sharp|Diffuse", "Enamel|Usually intact|Involved, with an opening", "Pulp outline|Part of the lesion|Separate from the lesion"),
    ], "Incisor in section with an oval enlargement of the canal, and a crown with a pink spot.", [
        "Define internal resorption.|Expansion of the pulp chamber or canal by resorption of the surrounding dentin [TOM p141]",
        "Where are the odontoclasts?|In the pulp [TOM p140]",
        "What is pink tooth of Mummery?|Pink area of the crown from hyperplastic pulp showing through [TOM p141]",
        "Age and sex?|Fourth and fifth decades, males [TOM p141, DMR p476]",
        "Commonest tooth in TOM?|Central incisor [TOM p141]",
        "Which pulp treatments may start it?|Pulp capping and pulpotomy [TOM p141, DMR p476]",
        "Two types?|Inflammatory and replacement or metaplastic [TOM p141]",
        "What replaces dentin in the metaplastic type?|Bone or cementum-like bone [TOM p141]",
        "Usual symptom?|None; found on routine films [TOM p141]",
        "Danger in the root?|Weakening and fracture [TOM p141, DMR p476]",
        "Inside of the lesion on a film?|Homogeneous, no trabeculae [TOM p141, DMR p477]",
        "Its margins?|Sharp, smooth or slightly scalloped [TOM p141, DMR p477]",
        "How does caries differ?|Diffuse margins with an opening in enamel [TOM p142]",
        "Treatment?|Remove the pulp and fill the canal [TOM p142]",
        "When is it extracted?|When perforation has occurred [TOM p142]"]),

    _topic("discoloration", "Discoloration of Teeth: Classification and Causes from Within", _LONG, [
        "Any change or departure from normal tooth color (TOM p142).",
        "Extrinsic: on the surface. Intrinsic: within enamel and dentin (TOM p142).",
        "Erythroblastosis fetalis: green to brown, chlorodontia (TOM p143).",
        "Porphyria: erythrodontia, red fluorescence (TOM p143).",
        "Teeth darken with age (TOM p142)."
    ], "Scale first. What comes off was extrinsic; what stays was laid down while the tooth formed or came from the pulp (from TOM p142-145).", [
        _lq([("L", "Discuss in detail various causes of discoloration of teeth (TB)."),
             ("S", "(a) Intrinsic discoloration; (b) Erythroblastosis fetalis and teeth; (c) Porphyria; (d) Classification of discoloration."),
             ("B", "(1) Define discoloration; (2) Chlorodontia; (3) Erythrodontia; (4) Teeth in cyanotic heart disease; (5) Oxalosis.")],
            [("Discoloration", "Discoloration defined as any change in color or any departure from normal color.", "TOM p142")]),
        _sec("2. Types and Classification", """* **Normal color:** yellowish to grayish white, by enamel translucency. Darker with age: more dentin, loss of enamel, stain *(TOM p142)*.

### Types *(TOM p142)*
* **Extrinsic:** exogenous pigment on the surface: stains, restorative material, Nasmyth membrane, tea, tobacco, iron, medication, chromogenic bacteria.
* **Intrinsic:** within enamel and dentin: amelogenesis and dentinogenesis imperfecta, fluorosis, porphyria, trauma, medication, ochronosis, hyperbilirubinemia.

### Classification *(TOM p142)*

| Group | Members |
| :--- | :--- |
| **Change of structure or thickness only** | Dentinogenesis imperfecta, fluorosis, enamel opacities; aging; obliterated pulp chamber; internal resorption; initial enamel caries |
| **Agent taken up during formation** | Erythroblastosis fetalis, neonatal hepatitis, congenital defect of the bile duct, tetracycline, congenital heart disease |
| **After eruption, endogenous** | Necrosis of pulp, hemorrhage of pulp |
| **After eruption, exogenous** | Amelogenesis imperfecta, Turner tooth, caries, denuded dentin, attrition, abrasion, erosion (as printed) |"""),
        _sec("3. Blood and Bile Pigments", """### Erythroblastosis Fetalis *(TOM p143)*
* Hemolytic anemia of the newborn. An **Rh-negative mother** is immunized by Rh-positive fetal cells, or by an earlier transfusion. Her **anti-Rh agglutinin** crosses to the infant and destroys its red cells.
* **Bilirubin and biliverdin** are deposited: green, bluish green to yellow-brown or gray, called **chlorodontia**.
* The color fades, especially in anterior teeth. Transient; corrected when permanent teeth erupt.

### Others *(TOM p143)*
* **Neonatal hepatitis:** yellowish brown primary teeth from bile pigment in enamel and dentin.
* **Congenital defect of the bile duct:** green primary teeth."""),
        _sec("4. Metabolic and Cardiac Causes", """* **Porphyria:** autosomal recessive (as printed). Porphyrin in blood, urine, teeth and bone. Red, brown or pinkish teeth, **erythrodontia**. **Red fluorescence** under ultraviolet light, from affinity for calcium phosphate *(TOM p143)*.
* **Cyanotic congenital heart disease:** maxillary incisors milky or bluish violet, from mouth breathing or poorly oxygenated blood *(TOM p143)*.
* **Oxalosis:** autosomal recessive; oxalate in the kidney; **slate gray** intrinsic stain in odontoblasts, tubules and pulp *(TOM p143-144)*."""),
        _sec("5. Local Cause", """* **Obliteration of the pulp chamber:** by trauma, especially in the formative phase. Tooth darker than normal; **maxillary incisors** *(TOM p143)*."""),
    ], [
        _cmp("Extrinsic versus Intrinsic Stain (TOM p142, p145)", "Feature|Extrinsic|Intrinsic", "Place|On the surface|Within enamel and dentin", "Examples|Tea, tobacco, bacteria|Tetracycline, fluorosis, porphyria", "Treatment|Scaling and polishing|Bleaching, veneers"),
        _cmp("Color as a Clue (TOM p143-144)", "Condition|Color", "Erythroblastosis fetalis|Green to yellow-brown", "Porphyria|Red, brown, pinkish", "Bile duct defect|Green", "Neonatal hepatitis|Yellowish brown", "Cyanotic heart disease|Milky or bluish violet", "Oxalosis|Slate gray"),
    ], "Row of incisors colored for erythroblastosis, porphyria, hepatitis, cyanotic heart disease and oxalosis, each labeled.", [
        "Define discoloration.|Any change in color or departure from normal color [TOM p142]",
        "What decides normal tooth color?|Translucency of enamel [TOM p142]",
        "Why do teeth darken with age?|More dentin, loss of enamel and staining [TOM p142]",
        "Four intrinsic causes?|Amelogenesis imperfecta, fluorosis, porphyria and tetracycline [TOM p142]",
        "What is chlorodontia?|Green discoloration in erythroblastosis fetalis [TOM p143]",
        "Which pigments cause it?|Bilirubin and biliverdin [TOM p143]",
        "Mechanism of erythroblastosis fetalis?|Anti-Rh agglutinin from an Rh-negative mother destroys fetal red cells [TOM p143]",
        "Is that stain permanent?|No, it corrects with the permanent teeth [TOM p143]",
        "What is erythrodontia?|Red or brown teeth in porphyria [TOM p143]",
        "Ultraviolet sign of porphyria?|Red fluorescence [TOM p143]",
        "Teeth in congenital bile duct defect?|Green primary teeth [TOM p143]",
        "Teeth in neonatal hepatitis?|Yellowish brown [TOM p143]",
        "Teeth in cyanotic heart disease?|Milky or bluish violet maxillary incisors [TOM p143]",
        "Color in oxalosis?|Slate gray [TOM p143]",
        "Endogenous causes after eruption?|Necrosis and hemorrhage of the pulp [TOM p142]",
        "Effect of an obliterated pulp chamber?|Tooth looks darker than normal [TOM p143]"]),

    _topic("tetracycline", "Tetracycline Staining and Hypoplasia", _SHORT, [
        "Forms a tetracycline calcium orthophosphate complex (TOM p131, p143).",
        "Minimum dose for discoloration: 21 mg per kg body weight (TOM p143).",
        "Golden fluorescence in ultraviolet light, stronger in dentin (TOM p143).",
        "Avoid in pregnancy and until 8 years (TOM p131).",
        "Doxycycline: no change in color (TOM p143)."
    ], "The band marks the age at which the drug was taken. Yellow in a new tooth, brown after sunlight (TOM p131, p143).", [
        _lq([("S", "(a) Tetracycline staining of teeth; (b) Tetracycline hypoplasia."),
             ("B", "(1) Complex formed; (2) Dose; (3) Fluorescence; (4) Color with each drug; (5) Age limit.")],
            [("Tetracycline staining", "Discoloration of either deciduous or permanent teeth may occur as a result of prophylactic or therapeutic regimen instituted for pregnant females or infants.", "TOM p143")]),
        _sec("2. Mechanism", """* During mineralization the drug reacts with calcium to form a **calcium orthophosphate complex** in tooth tissue *(TOM p131, p143)*.
* **Minimum dose** that stains: **21 mg/kg body weight** *(TOM p143)*."""),
        _sec("3. Clinical Features", """* Discoloration, varying hypocalcification and **enamel hypoplasia** in primary and permanent teeth *(TOM p131, p143)*.
* **Light yellow to brown** after eruption and exposure to **sunlight** *(TOM p131)*.
* **Bands** match the part of the tooth forming at the time; more intense toward the dentinoenamel junction *(TOM p143)*.
* **Golden fluorescence** in ultraviolet light, more in **dentin** than enamel *(TOM p143)*.

| Drug *(TOM p143)* | Color |
| :--- | :--- |
| **Chlortetracycline** | Gray-brown |
| **Oxytetracycline** | Yellow |
| **Demeclocycline** | Yellow |
| **Doxycycline** | No change |"""),
        _sec("4. Prevention and Management", """* Do not give it in **pregnancy** or until the child is **8 years** old *(TOM p131)*.
* For the hypoplasia: bleaching, composite, veneers or crowns, as for enamel hypoplasia *(TOM p131-132)*."""),
    ], [
        _cmp("Tetracycline versus Porphyria (TOM p143)", "Feature|Tetracycline|Porphyria", "Color|Yellow to brown, in bands|Red, brown, pinkish", "Ultraviolet light|Golden|Red", "Cause|Drug|Inborn error"),
        _cmp("Tetracycline versus Fluorosis (TOM p130-131, p143)", "Feature|Tetracycline|Fluorosis", "Pattern|Bands by time of dose|Opaque lines, clouds, pits", "Cause|Drug in formation years|Fluoride above 1 ppm"),
    ], "Incisor with yellow-brown bands beside the same tooth glowing gold under ultraviolet light, with the drug and color list.", [
        "Which complex is formed?|Tetracycline calcium orthophosphate [TOM p131, p143]",
        "Minimum dose that stains?|21 mg per kg body weight [TOM p143]",
        "When is the drug deposited?|During mineralization [TOM p143]",
        "Fluorescence?|Golden in ultraviolet light [TOM p143]",
        "Which tissue fluoresces more?|Dentin [TOM p143]",
        "Where are bands most intense?|Toward the dentinoenamel junction [TOM p143]",
        "What turns yellow to brown?|Exposure to sunlight [TOM p131]",
        "Color with chlortetracycline?|Gray-brown [TOM p143]",
        "Color with oxytetracycline?|Yellow [TOM p143]",
        "Which tetracycline causes no change?|Doxycycline [TOM p143]",
        "Until what age is it avoided?|8 years [TOM p131]",
        "Why avoid it in pregnancy?|It stains the forming teeth of the child [TOM p131, p143]",
        "Other enamel effect?|Enamel hypoplasia [TOM p143]"]),

    _topic("stains_management", "Discoloring Agents, Stains by Color and Management", _LONG, [
        "Tobacco tar enters pits and fissures (TOM p144).",
        "Black bacterial stain is ferric sulfide (TOM p144).",
        "8 percent stannous fluoride: black. Chlorhexidine: yellowish brown (TOM p144).",
        "Green stain: upper incisors of young boys (TOM p144).",
        "Scale and polish extrinsic stain with fine pumice (TOM p145)."
    ], "Green stain sits on weak enamel. After you polish it off, look for decalcification beneath (TOM p144).", [
        _lq([("L", "Describe the extrinsic stains of teeth and their management."),
             ("S", "(a) Green stain; (b) Black stain; (c) Chlorhexidine stain; (d) Chromogenic bacteria; (e) Bleaching of fluoride stains."),
             ("B", "(1) Composition of black bacterial stain; (2) Bacteria of orange stain; (3) Stain of stannous fluoride; (4) Brown stain; (5) Bleaching solution.")],
            [("Extrinsic discoloration", "It occurs due to surface accumulation of exogenous pigments like stains, restorative material, nasmyth membrane, tea, tobacco, iron, medication and chromogenic bacteria.", "TOM p142")]),
        _sec("2. Discoloring Agents", """* **List** *(TOM p143)*: food and drink, tobacco, betel nut, restorative materials, medicaments (silver nitrate, tin, iron, iodine), blood pigments (hemosiderin, bilirubin, biliverdin), products of decomposition.

| Agent *(TOM p144)* | Stain |
| :--- | :--- |
| **Beverages** | Lingual surfaces |
| **Chlorophyll-rich food** | Green |
| **Tobacco** | Yellowish brown to black; **tar** dissolves in saliva and enters pits and fissures |
| **Amalgam** | Black to gray in dentinal tubules; deep lingual metal in an incisor shows gray labially |
| **Silver nitrate** | Brownish, with black silver particles in tubules |
| **Iodine, iron** | Black |
| **Copper, nickel** | Green |
| **8 percent stannous fluoride** | Black |
| **Chlorhexidine** | Yellowish brown, interproximal, near the gingival margin |

### Chromogenic Bacteria *(TOM p144)*
* Green, brown, black or orange. **Bacillus** group: orange. **Actinomyces:** black.
* Black is **ferric sulfide**: bacterial hydrogen sulfide with iron of saliva or crevicular fluid."""),
        _sec("3. Stains by Color", """*(TOM p144-145)*

| Stain | Place | Cause and nature |
| :--- | :--- | :--- |
| **Black** | Thin line about **1 mm** above the gingival margin, facial and lingual | Silver, iron, lead; firmly attached; removed by abrasives but **recurs** |
| **Green** | Thick deposit, cervical third of the facial surface of maxillary incisors in young children; **boys** more | Poor hygiene; chromogenic bacteria or fungi, or bacteria on enamel cuticle remnants; enamel beneath may be decalcified |
| **Orange** | Facial and lingual surfaces of incisors; infrequent | Unknown, perhaps chromogenic bacteria; poor hygiene; **easier to remove** than green |
| **Brown** | Lingual of lower incisors, buccal of maxillary molars; non-smokers too | Thin tenacious film; **salivary mucin** altered by bacterial enzymes; lighter than tobacco stain |"""),
        _sec("4. Management", """* **Extrinsic:** scaling, and polishing with paste of fine powdered **pumice** *(TOM p145)*.
* **Intrinsic, fluoride stains:** bleaching solution *(TOM p145)*:
  1. Anesthetic ether **0.2 mL**
  2. Hydrochloric acid 30 percent, **1 mL**, etches the enamel surface
  3. Hydrogen peroxide 30 percent, **1 mL**, bleaches enamel"""),
    ], [
        _cmp("Green versus Orange Stain (TOM p144-145)", "Feature|Green|Orange", "Frequency|Common in children (extra)|Infrequent", "Site|Facial, maxillary incisors|Facial and lingual, incisors", "Removal|Brushing and abrasive|Easier than green"),
        _cmp("Stannous Fluoride versus Chlorhexidine (TOM p144)", "Agent|Color|Place", "8 percent stannous fluoride|Black|Not stated", "Chlorhexidine|Yellowish brown|Interproximal, near the gingiva"),
    ], "Four pairs of incisors: black line near the gum, green cervical band, orange patch and brown film, with causes below.", [
        "What does tar in tobacco do?|Dissolves in saliva and enters pits and fissures [TOM p144]",
        "What is black bacterial stain made of?|Ferric sulfide [TOM p144]",
        "Where does its iron come from?|Saliva or gingival crevicular fluid [TOM p144]",
        "Which bacteria stain orange?|Bacillus group [TOM p144]",
        "Which bacteria stain black?|Actinomyces [TOM p144]",
        "Stain of 8 percent stannous fluoride?|Black [TOM p144]",
        "Stain of chlorhexidine?|Yellowish brown near the gingival margin [TOM p144]",
        "Which metals stain green?|Copper and nickel [TOM p144]",
        "Where is the black line?|About 1 mm above the gingival margin [TOM p144]",
        "Site of green stain?|Cervical third of the facial surface of maxillary incisors in children [TOM p144]",
        "Which sex has more green stain?|Boys [TOM p144]",
        "What lies beneath green stain?|Sometimes decalcified enamel [TOM p144]",
        "Origin of brown stain?|Salivary mucin altered by bacterial enzymes [TOM p145]",
        "Which stain is easier to remove than green?|Orange [TOM p145]",
        "Treatment of extrinsic stain?|Scaling and polishing with fine pumice [TOM p145]",
        "Role of hydrochloric acid in the bleach?|Etches the enamel surface [TOM p145]"]),

    _topic("pulp_calcification", "Dentinal Sclerosis, Secondary Dentin, Pulp Stones and Pulpal Sclerosis", _LONG, [
        "Dentinal sclerosis: calcified tubules, transparent dentin (DMR p479).",
        "Secondary dentin: laid down after primary dentin is complete (DMR p479).",
        "Pulp stones: only the larger ones, 15 to 25 percent, are seen (DMR p480).",
        "Pulpal sclerosis: diffuse; 66 percent at 10 to 20 years, 90 percent at 50 to 70 (DMR p480).",
        "No treatment, but root canal work is harder (DMR p480)."
    ], "A chamber that looks completely filled still holds a trace of pulp. Do not take it as pulp-free (DMR p479).", [
        _lq([("L", "Describe the regressive changes of dentin and pulp and their radiographic features."),
             ("S", "(a) Secondary dentin; (b) Pulp stones; (c) Pulpal sclerosis; (d) Dentinal sclerosis."),
             ("B", "(1) Transparent dentin; (2) Tertiary dentin; (3) Percentage of pulp stones seen on films; (4) Pulp stone versus secondary dentin; (5) Clinical importance.")],
            [("Dentinal sclerosis", "Also called transparent dentine, it is a regressive alteration in the tooth substance that is characterized by the calcification of the dentinal tubules, due to injury and/or aging process.", "DMR p479"),
             ("Secondary dentin", "It is that which is deposited in the pulp chamber after the formation of primary dentin has been completed, and is a normal aging process (stimulated due to chewing or mild trauma).", "DMR p479"),
             ("Pulp stones", "These are foci of calcification in the dental pulp.", "DMR p480"),
             ("Pulpal sclerosis", "It is another form of calcification, which is a diffuse process, of unknown origin.", "DMR p480")]),
        _sec("2. Dentinal Sclerosis", """* More calcified and **harder** than normal dentin. A **translucent zone** in transmitted light *(DMR p479)*."""),
        _sec("3. Secondary Dentin", """*(DMR p479)*
* **Causes:** aging, chewing, mild trauma; also progressive caries, trauma, erosion, abrasion, attrition and restorative procedures.
* **Tertiary dentin:** dentin started by stimuli other than normal aging and function.
* **Clinical:** reduces sensitivity.
* **Film:** cannot be told from primary dentin; seen as a **smaller pulp chamber and canals**.
* **Aging:** generalized, even reduction. **Specific stimulus:** begins next to the stimulus and changes the shape of the chamber.
* A trace of pulp remains even if the chamber looks obliterated.
* **Differential diagnosis:** pulp stone, round or oval within the space. **No treatment.**"""),
        _sec("4. Pulp Stones", """*(DMR p480)*
* Not clinically discernible. Only the larger stones, **15 to 25 percent**, show on films.
* Round or oval opacities in the chamber or canal; some take its shape. **One dense mass or several small ones.**
* All teeth, more in **molars**.
* Films cannot separate **free** from **adherent** denticles *(figure legend)*.
* **Differential diagnosis:** pulpal sclerosis. **No treatment.**"""),
        _sec("5. Pulpal Sclerosis", """*(DMR p480)*
* Histologically in **66 percent** of teeth at **10 to 20 years**, and **90 percent** at **50 to 70 years**.
* Clinically silent.
* **Film:** generalized, ill-defined collection of **fine radiopacities** through large areas of chamber and canals.
* **Differential diagnosis:** small pulp stones.
* No treatment, but it may make **endodontic treatment** difficult."""),
    ], [
        _cmp("Pulp Stone, Secondary Dentin and Pulpal Sclerosis (DMR p479-480)", "Feature|Pulp stone|Secondary dentin|Pulpal sclerosis", "Form|Round or oval body|Layer on the wall|Diffuse fine specks", "Film|Opacity within the pulp|Smaller pulp space|Ill-defined opacities", "Treatment|None|None|None"),
        _cmp("Aging versus Local Stimulus (DMR p479)", "Point|Aging|Local stimulus", "Site|Generalized, even|Next to the stimulus", "Name|Secondary dentin|Tertiary dentin"),
    ], "Four molars in section: normal, narrowed by secondary dentin, with a round pulp stone, and with diffuse specks.", [
        "Synonym of dentinal sclerosis?|Transparent dentin [DMR p479]",
        "What is calcified in it?|Dentinal tubules [DMR p479]",
        "How does it look in transmitted light?|A translucent zone [DMR p479]",
        "Define secondary dentin.|Dentin laid down in the pulp chamber after primary dentin is complete [DMR p479]",
        "What is tertiary dentin?|Dentin started by stimuli other than aging and function [DMR p479]",
        "Clinical effect of secondary dentin?|Reduced sensitivity [DMR p479]",
        "How is it recognized on a film?|By a smaller pulp chamber and canals [DMR p479]",
        "Pattern with a specific stimulus?|It begins next to the stimulus and alters the chamber shape [DMR p479]",
        "Define pulp stones.|Foci of calcification in the dental pulp [DMR p480]",
        "How many are seen on films?|15 to 25 percent, the larger ones [DMR p480]",
        "Where are they common?|Molars [DMR p480]",
        "How common is pulpal sclerosis at 10 to 20 years?|66 percent of teeth [DMR p480]",
        "And at 50 to 70 years?|90 percent [DMR p480]",
        "Radiographic look of pulpal sclerosis?|Ill-defined collection of fine radiopacities [DMR p480]",
        "Clinical importance?|Difficult endodontic treatment [DMR p480]"]),
]
