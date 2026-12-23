# -*- coding: utf-8 -*-
"""
TOM Reference Chapter 51 (Syndromes of Oral Cavity, PDF p1039-1052).
The book lists the syndromes from A to Z; here they are grouped by what the examiner sees. No syndrome is left out.
Every fact carries its PDF page. The chapter prints no questions, so all questions here are predicted.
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
_BOOK = "### Likely Questions (The Textbook's Own Questions, TOM p1052, Marked TB; Others Predicted)"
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
        "id": "om_m51_" + tid, "title": title, "badge": badge, "category": _CAT,
        "reading_time": f"{max(5, round(words / 90))} min read",
        "key_points": points, "clinical_pearl": pearl,
        "sections": [_sec(f"{i}. {s['title']}", s["content"]) for i, s in enumerate(sections, 1)],
        "comparisons": comparisons, "must_draw": must_draw, "viva_questions": _vq(*viva),
    }


_LONG, _SHORT = "15-Mark Essay Model", "Short Essay Model"

CHAPTERS = [

    _topic("principles", "Syndrome: Meaning, Causes and Inheritance", _LONG, [
        "Greek: syn, together; dromos, running (TOM p1040).",
        "One feature alerts you to the others (TOM p1040).",
        "Eight causes, from hereditary to metabolic (TOM p1041).",
        "Dominant: every generation. Recessive: siblings only (TOM p1041).",
        "X-linked: never father to son (TOM p1041)."
    ], "Ask about parents, siblings and sons: three questions give the pattern of inheritance (patterns TOM p1041; advice added).", [
        _lq([("L", "Define syndrome. Describe the etiology and patterns of inheritance of syndromes."), ("S", "(a) Autosomal dominant inheritance; (b) Autosomal recessive inheritance; (c) X-linked inheritance; (d) Etiology of syndromes."), ("B", "(1) Origin of the word syndrome; (2) Eponymous syndrome; (3) Forme fruste; (4) Culture-bound syndrome; (5) Holandric inheritance.")],
            [("Syndrome", "Syndrome is the association of several clinically recognizable features, signs (observed by a physician), symptoms (reported by the patient), phenomena or characteristics that often occur together, so that the presence of one feature alerts the physician to the presence of the others.", "TOM p1040"),
             ("Culture-bound syndrome", "a set of symptoms where there is no evidence of an underlying biological cause, and that is only recognized as a \u201cdisease\u201d in a particular culture.", "TOM p1040")]),
        _sec("Words to Know", """### Terms *(TOM p1040)*

| Term | Meaning |
| :--- | :--- |
| **Syndrome** | Greek, **running together**; in English since **1541** |
| **Second definition** | The aggregate of symptoms and signs of any morbid process, making up the picture of the disease |
| **Eponymous** | Named after the physician who first reported it |
| **Subsyndromal, forme fruste** | Does not meet full criteria: fewer or milder symptoms |
| **Culture-bound** | No biological cause; a disease only in one culture |

Outside medicine the word means a combination of phenomena seen together."""),
        _sec("Etiology", """### Eight Causes *(TOM p1041)*
1. **Hereditary**
2. **Chromosomal** aberrations
3. **Immune** dysfunction
4. Abnormal immune response to **microbial antigen**
5. **Glandular** dysfunction
6. **Vascular** dysfunction
7. **Nerve** dysfunction
8. **Metabolic** disorder"""),
        _sec("Patterns of Inheritance", """### Seven Patterns *(TOM p1041)*

| Pattern | Rule |
| :--- | :--- |
| **Single gene** | One locus, passed from generation to generation |
| **Autosomal dominant** | Shown in homo- and heterozygous; sex has no effect; heterozygous parent gives it to **half**, homozygous to **all**; **every generation** |
| **Autosomal recessive** | Only homozygous; sex has no effect; **siblings only**, not parents or offspring; affected, carrier, normal **1:2:1** |
| **X-linked** | **Never father to son**; father always to daughter |
| **X-linked dominant** | Female shows it in either state; homozygous mother to all; affected father to **daughters** only |
| **X-linked recessive** | **Males**; females only if homozygous; carrier mother to **50 percent** of sons and daughters; affected man through daughters to **half of his grandsons** |
| **Y-linked, holandric** | **Males only**; father to **all sons**, no daughter |"""),
        _sec("Viva Pearls & Must-Draw", """* **Fast rule:** father to son transmission rules out X-linked inheritance *(TOM p1041)*."""),
    ], [
        _cmp("Autosomal Dominant versus Recessive (TOM p1041)", "Point|Dominant|Recessive", "Shows in|Homo- and heterozygous|Homozygous only", "Family|Every generation|Siblings only", "Ratio|Half the children|1:2:1"),
        _cmp("X-linked Dominant versus Recessive (TOM p1041)", "Point|Dominant|Recessive", "Females|Affected even if heterozygous|Only if homozygous", "Affected father|Daughters affected|Daughters carry"),
        _cmp("X-linked versus Y-linked (TOM p1041)", "Point|X-linked|Y-linked", "Father to son|Never|Always", "Father to daughter|Always|Never"),
    ], "Three pedigrees: dominant (half affected), recessive (1:2:1), X-linked recessive with a carrier mother.", [
        "Meaning of the word syndrome?|Running together [TOM p1040]", "Since when is it used in English?|1541 [TOM p1040]", "What is an eponymous syndrome?|One named after the physician who first reported it [TOM p1040]", "What is forme fruste?|A condition that does not meet the full criteria [TOM p1040]", "Name four causes of syndromes.|Hereditary, chromosomal, glandular and metabolic [TOM p1041]", "Risk to a child of a heterozygous dominant parent?|Half [TOM p1041]", "Who is affected in recessive inheritance?|Siblings only [TOM p1041]", "Recessive ratio?|Affected 1, carrier 2, normal 1 [TOM p1041]", "What never happens in X-linked inheritance?|Father to son transmission [TOM p1041]", "Who shows X-linked recessive traits?|Males, or homozygous females [TOM p1041]", "A carrier mother gives the gene to how many children?|50 percent of sons and daughters [TOM p1041]", "What is holandric inheritance?|Y-linked, father to all sons [TOM p1041]", "Which pattern is seen in every generation?|Autosomal dominant [TOM p1041]"]),

    _topic("skull", "Syndromes of the Skull and Face Bones", _LONG, [
        "Apert: tower skull with fused fingers (TOM p1042).",
        "Crouzon: parrot beak nose, exophthalmos, fingers free (TOM p1044).",
        "Pfeiffer: broad thumbs and great toes (TOM p1050).",
        "Cleidocranial dysplasia: no clavicles, supernumerary teeth (TOM p1051).",
        "Marfan: long limbs, lens and aorta (TOM p1048)."
    ], "Look at the hands: fused fingers Apert, broad thumbs Pfeiffer, normal hands Crouzon (TOM p1042, p1044, p1050; normal hands added).", [
        _lq([("L", "Describe the syndromes with craniosynostosis and their oral features."), ("S", "(a) Apert's syndrome; (b) Crouzon syndrome; (c) Cleidocranial dysplasia; (d) Marfan syndrome."), ("B", "(1) Acrocephalosyndactyly; (2) Parrot beak; (3) Cloverleaf skull; (4) Phantom bone; (5) Scheuthauer-Marie-Sainton syndrome.")], None),
        _sec("Craniosynostosis Group", """### Five Skulls *(TOM p1042-1051)*

| Syndrome | General | Oral |
| :--- | :--- | :--- |
| **Apert's** (acrocephalosyndactyly) *(p1042)* | **Syndactyly** of digits 2, 3, 4; tower skull, some cloverleaf; ovoid, horizontal supraorbital groove; middle third undeveloped | High vault, V-shaped ridge; **trapezoid lips**; posterior cleft, bifid uvula; late eruption; Class II |
| **Crouzon** (craniofacial dysostosis) *(p1044)* | Frontal ridge, triangular frontal defect, brachycephalic; **parrot beak** nose, short upper lip; hypertelorism, **exophthalmos**, divergent strabismus, optic neuritis, choked disc, **blindness**; spina bifida occulta | Small maxilla, prognathism; high palate, V arch, **peg teeth**, partial anodontia |
| **Carpenters** *(p1044)* | **Cloverleaf** or tower skull; eyes slope down, epicanthal folds; low ears, short neck; extra or fused digits; short, obese; mild to severe mental deficiency, some normal | Small mandible; high narrow palate |
| **Pfeiffer** *(p1050)* | Turribrachycephaly; **broad thumbs, halluces**; shallow orbit, proptosis, hypertelorism, antimongoloid slant | Small maxilla, prognathism, high palate, bifid uvula |
| **Saethre-Chotzen** *(p1051)* | Dominant; short, mild retardation; hypertelorism, **ptosis**, deviated septum, mild deafness; skin syndactyly; some renal defects | Prognathism, high palate, malocclusion |"""),
        _sec("Other Bone Dysplasias", """### Skeleton First *(TOM p1042-1052)*

| Syndrome | General | Oral |
| :--- | :--- | :--- |
| **Scheuthauer-Marie-Sainton** (cleidocranial dysplasia) *(p1051)* | **Open fontanelle; clavicles absent** wholly or partly | Small maxilla; **many impacted, supernumerary teeth** |
| **Marfan** *(p1048)* | Long thin limbs; long narrow face, large ears, sunken eyes, frontal bossing; **lens subluxation; aortic aneurysm**, regurgitation | TMJ dysarthrosis, **multiple odontogenic cysts**, high palate, bifid uvula |
| **Albright's** (McCune-Albright) *(p1042)* | **Fibrous dysplasia** of nearly all bones; **cafe au lait** spots; endocrine hyperfunction | |
| **Anderson** (familial osteodysplasia) *(p1042)* | Diastolic hypertension, hyperuricemia | Small maxilla, reduced ramus, prognathism |
| **Caffey-Silverman** (infantile cortical hyperostosis) *(p1043)* | **Infant**: tender deep swellings, thick cortex, fever, pain; high alkaline phosphatase, ESR | |
| **Gorham** (massive osteolysis, **phantom bone**) *(p1046)* | Bone replaced by fibrous tissue; pain, fracture | Jaw destroyed, asymmetry |
| **Hajdu Cheney** *(p1046)* | Dominant; short; **end phalanges disintegrate**; fractures, open sutures, no frontal sinus; long nose, low hairline, flared ears | **Early tooth loss** |
| **Van Buchem** *(p1052)* | Endosteal bone everywhere; facial swelling, some palsy | |
| **Larsen** *(p1048)* | Dominant; frontal bossing, flat midface, low bridge, hypertelorism; bilateral anterior **dislocation** of tibia or femur, displaced patella | Cleft palate, malocclusion |
| **Melnick-Needles** *(p1048)* | Dominant; exophthalmos, full cheeks, large ears; late fontanelle; clavicle, rib, vertebra defects | Micrognathia, wide mouth |
| **Otopalatodigital** (OPD) *(p1049)* | Subnormal, some deaf; heavy brow, frontal bossing | Cleft palate, small mandible, obtuse angle |
| **Gorlin-Chaudhry-Moss** *(p1046)* | Craniofacial dysostosis, **patent ductus**, hypertrichosis, small labia majora | Hypodontia |
| **Proteus** *(p1050)* | Skull hemihypertrophy; **partial gigantism** of hand or foot, unequal limbs; scoliosis; hyperostosis, lipoma, lymphangioma, nevi, vascular malformations | Asymmetric tooth development, crowding |"""),
        _sec("Viva Pearls & Must-Draw", """* **Shoulders meet in front** in cleidocranial dysplasia *(extra)* because the clavicles are absent *(TOM p1051)*."""),
    ], [
        _cmp("Apert versus Crouzon (TOM p1042, p1044)", "Point|Apert|Crouzon", "Fingers|Fused|Not mentioned", "Nose|Not mentioned|Parrot beak", "Palate|Posterior cleft, bifid uvula|High arch"),
        _cmp("Cloverleaf Skull (TOM p1042, p1044)", "Point|Apert|Carpenter", "Frequency|Some cases|Often", "Build|Not mentioned|Short, obese"),
    ], "Tower skull with mitten hand, parrot-beak profile with bulging eye, broad thumb, and a chest without clavicles.", [
        "Other name of Apert's syndrome?|Acrocephalosyndactyly [TOM p1042]", "Which digits fuse in Apert's syndrome?|Second, third and fourth [TOM p1042]", "Shape of the lips in Apert's syndrome?|Trapezoid when relaxed [TOM p1042]", "Other name of Crouzon syndrome?|Craniofacial dysostosis [TOM p1044]", "Nose in Crouzon syndrome?|Parrot's beak [TOM p1044]", "Why may a Crouzon patient go blind?|Optic neuritis and choked disc [TOM p1044]", "Cloverleaf skull is typical of which syndrome?|Carpenter [TOM p1044]", "Broad thumbs and halluces with craniosynostosis?|Pfeiffer syndrome [TOM p1050]", "Other name of Scheuthauer-Marie-Sainton syndrome?|Cleidocranial dysplasia [TOM p1051]", "Its dental feature?|Multiple impacted and supernumerary teeth [TOM p1051]", "Triad of Albright's syndrome?|Fibrous dysplasia, cafe au lait spots and endocrine hyperfunction [TOM p1042]", "What is phantom bone?|Gorham syndrome, massive osteolysis [TOM p1046]", "Jaw lesion in Marfan syndrome?|Multiple odontogenic cysts [TOM p1048]", "Other name of Caffey-Silverman syndrome?|Infantile cortical hyperostosis [TOM p1043]", "Which syndrome dissolves the end phalanges?|Hajdu Cheney [TOM p1046]"]),

    _topic("arches", "Branchial Arch and Cleft Syndromes", _LONG, [
        "Treacher-Collins: mandibulofacial dysostosis, fish mouth (TOM p1051).",
        "Pierre Robin: U-shaped cleft, small jaw, glossoptosis (TOM p1050).",
        "Van der Woude: lower lip pits with cleft (TOM p1052).",
        "Velocardiofacial: palate, heart, face (TOM p1052).",
        "Whistling face: H or V groove on the chin (TOM p1052)."
    ], "Lower lip pits in a parent: warn of cleft lip and palate in the child (pits and cleft TOM p1052; advice added).", [
        _lq([("L", "Describe the syndromes associated with cleft lip and palate."), ("S", "(a) Treacher-Collins syndrome; (b) Pierre Robin syndrome; (c) Velocardiofacial syndrome; (d) Goldenhar syndrome; (e) Van der Woude syndrome."), ("B", "(1) Mandibulofacial dysostosis; (2) Glossoptosis; (3) Lip pits; (4) Popliteal pterygium syndrome; (5) Frontonasal dysplasia.")],
            [("Branchial arch syndrome", "It is heterogeneous group of malformations of the head and neck characterized by anatomic alteration in the structure which is derived from the branchial arches.", "TOM p1043")]),
        _sec("First and Second Arch", """### Small Jaw, Deformed Ear *(TOM p1043-1051)*

| Syndrome | General | Oral |
| :--- | :--- | :--- |
| **Treacher-Collins** (mandibulofacial dysostosis) *(p1051)* | Dominant; **antimongoloid** slant; small malar and mandible, receding chin; deformed ear; blind fistulae from mouth angle to ear; facial clefts | **Fish-like mouth**, macrostomia, high palate; concave lower border, obtuse angle |
| **Franceschetti** *(p1045-1046)* | Same slant, **coloboma** of outer lower lid, few lashes; outer and middle ear; blind fistulae; tongue-shaped **hair on the cheek**; bird or fish look | High palate, malocclusion |
| **Nager** (acrofacial dysostosis) *(p1049)* | Small malar, slant, no lashes, deaf; **syndactyly, humerus and radius** defects | Cleft palate, micrognathism |
| **First Arch** *(p1045)* | Hypertelorism, ear deformity, mandibulofacial dysostosis | Cleft lip and palate |
| **Goldenhar** *(p1046)* | **Unilateral** microstomia, retardation, small zygomatic arch; slant, malformed pinna, iris coloboma | High palate, cleft palate and uvula |
| **Pierre Robin** *(p1050)* | Some hydrocephaly or microcephaly | **U-shaped cleft, micrognathia, glossoptosis** |
| **Cerebrocostomandibular** *(p1044)* | Thoracic deformity, **barking cough**, retardation | Small mandible; uvula or soft palate absent |"""),
        _sec("Cleft Syndromes", """### Cleft Plus a Clue *(TOM p1043-1052)*

| Syndrome | Clue | Oral |
| :--- | :--- | :--- |
| **Van der Woude** *(p1052)* | **Pits of the lower lip** | Cleft lip, palate |
| **Popliteal Pterygium** *(p1050)* | Lip pit; **webbed knee**; genital defects; bands joining the jaws (**syngnathia**) | Cleft lip, palate |
| **Velocardiofacial** (Shprintzen, craniofacial, conotruncal anomaly face) *(p1052)* | **Heart:** VSD, pulmonary atresia, Fallot, truncus, aortic arch, transposition; long face, flat cheeks, prominent nose; learning, speech, feeding problems; blue under eyes | Cleft palate, prominent upper and small lower jaw, thin upper lip |
| **Median Cleft Face** (frontonasal dysplasia) *(p1048)* | Nasal clefts, preauricular tags, hypertelorism | Median cleft of premaxilla and palate |
| **Blepharocheilodontic** *(p1043)* | Dominant; **lagophthalmos, ectropion** | Bilateral cleft; oligodontia, tiny molars |
| **Elashy Water's** (brachio-skeleto-genital) *(p1045)* | Retardation, brachycephaly, strabismus, hypertelorism | Cleft palate, **multiple jaw cysts** |"""),
        _sec("Small Mouth, Bird Face and Others", """### Face Only *(TOM p1043-1052)*

| Syndrome | General | Oral |
| :--- | :--- | :--- |
| **Whistling Face** (craniocarpotarsal dysplasia) *(p1052)* | Sunken eyes, hypertelorism, slant, small nose, high skull; **H or V band** from lip to chin | **Microstomia, whistling lips**, high palate, small mandible |
| **Hallermann-Streiff** *(p1046)* | Syndactyly, hypogenitalism; microphthalmia, thin tapering nose, strabismus, **double chin with furrow**, little hair, scalp veins | Hypodontia, microstomia, malformed and retained teeth |
| **Blepharonasofacial** *(p1043)* | Retardation, joint disorder, microcephaly, slant | Small maxilla, protruding lip |
| **Ascher's** *(p1043)* | **Blepharochalasis**, non-toxic goiter | **Double lip** |"""),
        _sec("Viva Pearls & Must-Draw", """* **Franceschetti and Treacher-Collins** are one disease under two names *(extra; features match on TOM p1045-1046, p1051)*."""),
    ], [
        _cmp("Treacher-Collins versus Nager (TOM p1049, p1051)", "Point|Treacher-Collins|Nager", "Limbs|Skeletal deformities|Syndactyly, humerus, radius", "Other name|Mandibulofacial dysostosis|Acrofacial dysostosis"),
        _cmp("Van der Woude versus Popliteal Pterygium (TOM p1050, p1052)", "Point|Van der Woude|Popliteal pterygium", "Lip pits|Yes|Yes", "Knee web|No|Yes", "Genital defects|No|Yes"),
        _cmp("Pierre Robin versus Treacher-Collins (TOM p1050-1051)", "Point|Pierre Robin|Treacher-Collins", "Eyes, ears|Not mentioned|Slant, deformed ear", "Tongue|Falls back|Not mentioned"),
    ], "Face with down-slanting eyes and small ears; small jaw with tongue falling back; lower lip with two pits and a cleft; whistling face with chin groove.", [
        "Other name of Treacher-Collins syndrome?|Mandibulofacial dysostosis [TOM p1051]", "Its inheritance?|Autosomal dominant [TOM p1051]", "Its mouth shape?|Fish-like, with macrostomia [TOM p1051]", "Triad of Pierre Robin syndrome?|U-shaped cleft palate, micrognathia and glossoptosis [TOM p1050]", "Lip pits with cleft lip suggest which syndrome?|Van der Woude [TOM p1052]", "Lip pits with webbed knees?|Popliteal pterygium syndrome [TOM p1050]", "What is syngnathia?|Congenital bands joining upper and lower jaws [TOM p1050]", "Other name of velocardiofacial syndrome?|Shprintzen syndrome [TOM p1052]", "Name two of its heart defects.|Ventricular septal defect and tetralogy of Fallot [TOM p1052]", "Double lip with drooping eyelid tissue and goiter?|Ascher's syndrome [TOM p1043]", "Other name of Nager syndrome?|Acrofacial dysostosis [TOM p1049]", "Whistling face syndrome is also called?|Craniocarpotarsal dysplasia [TOM p1052]", "Double chin with a central furrow?|Hallermann-Streiff syndrome [TOM p1046]", "Barking cough with palatal defect?|Cerebrocostomandibular syndrome [TOM p1044]", "Other name of median cleft face syndrome?|Frontonasal dysplasia [TOM p1048]"]),

    _topic("tongue_digits", "Tongue and Finger Syndromes", _SHORT, [
        "Aglossia-adactylia: tongue completely absent (TOM p1042).",
        "Orofacial digital: females only, cleft tongue (TOM p1049).",
        "Mohr: recessive, lobate tongue (TOM p1048).",
        "Beckwith Wiedemann: big tongue, low sugar (TOM p1043).",
        "Always count the fingers when the tongue is small (link TOM p1046-1049; advice added)."
    ], "Newborn with a large tongue: think of low blood sugar (TOM p1043; advice added).", [
        _lq([("S", "(a) Orofacial digital syndrome; (b) Beckwith Wiedemann syndrome; (c) Syndromes with aglossia and hypoglossia."), ("L", "Classify the syndromes that affect the tongue and digits."), ("B", "(1) Mohr syndrome; (2) Hanhart syndrome; (3) Hypodactyly; (4) Hypomelia; (5) Syndromes with macroglossia.")], None),
        _sec("Small, Absent or Cleft Tongue", """### Tongue Plus Digits *(TOM p1042-1049)*

| Syndrome | General | Oral |
| :--- | :--- | :--- |
| **Aglossia-Adactylia** *(p1042)* | Absent digits (from the name) | **No tongue**; focal salivary enlargement in the hard palate |
| **Hypoglossia-Hypodactylia** *(p1047)* | Hypodactylia, hypomelia | Tongue partly or wholly absent; micrognathia, high or cleft palate, **glossopalatine ankylosis**, lower lip defect, large sublingual glands |
| **Oromandibular Limb Hypogenesis** *(p1049)* | Hypertelorism, cranial nerve palsy; hypodactyly, hypomelia | Hypoglossia, microstomia, cleft palate, ankyloglossia, micrognathia, **conical lower incisors** |
| **Hanhart** *(p1046)* | Oligodactyly, syndactyly, small digits | Micrognathia, **microglossia**, hypodontia |
| **Orofacial Digital** *(p1049)* | **X-linked, females only**; frontal bossing, small alar cartilage, broad nasal root, hypertelorism; clino-, syn-, brachy-, polydactyly | **Cleft tongue**, cleft of alveolus and lip; **thick bands** in the lower fold; extra canines, premolars |
| **Mohr** *(p1048)* | **Recessive**; short; brachy-, syn- or polydactyly; bifid nose tip | Midline cleft lip, **lobate tongue**, high palate, small mandible, hypodontia |
| **Lacrimo-auriculo-dento-digital** *(p1048)* | Dominant; no **lacrimal puncta**, ducts, sacs; cup ears, deaf; arachnodactyly, radioulnar synostosis, small first digit | Hypodontia, hypoplasia, amelogenesis imperfecta, high palate |

**Hypodactyly:** a digit is absent. **Hypomelia:** part of a limb is small *(p1049)*."""),
        _sec("Large Tongue and Limited Opening", """### Two More *(TOM p1043, p1046)*

| Syndrome | General | Oral |
| :--- | :--- | :--- |
| **Beckwith Wiedemann Hypoglycemic** *(p1043)* | **Neonatal hypoglycemia**, mild microcephaly, **umbilical hernia**, large viscera, gigantism after birth | **Macroglossia** |
| **Hecht-Beals-Wilson** *(p1046)* | Short leg, hamstring muscles, club foot | **Limited opening** |

**Macroglossia also in:** Down's *(p1045)*, Hurler *(p1047)*, neurofibromatosis *(p1052)*."""),
        _sec("Viva Pearls & Must-Draw", """* **Orofacial digital or Mohr?** X-linked girls against recessive in both sexes *(TOM p1048-1049; both sexes added)*."""),
    ], [
        _cmp("Orofacial Digital versus Mohr (TOM p1048-1049)", "Point|Orofacial digital|Mohr", "Inheritance|X-linked, females|Autosomal recessive", "Tongue|Cleft|Lobate", "Nose|Broad root|Bifid tip"),
        _cmp("Aglossia versus Macroglossia (TOM p1042-1043)", "Point|Aglossia-adactylia|Beckwith Wiedemann", "Tongue|Absent|Large", "Clue|Digits|Low sugar, hernia"),
    ], "Three tongues (absent, cleft in lobes, large) each beside its hand or clue.", [
        "Tongue in aglossia-adactylia?|Completely absent [TOM p1042]", "Who gets orofacial digital syndrome?|Females only [TOM p1049]", "Its inheritance?|X-linked [TOM p1049]", "Fold finding in orofacial digital syndrome?|Thick fibrous bands in the lower mucobuccal fold [TOM p1049]", "Inheritance of Mohr syndrome?|Autosomal recessive [TOM p1048]", "Tongue in Mohr syndrome?|Lobate [TOM p1048]", "Nose in Mohr syndrome?|Bifid tip [TOM p1048]", "Tongue in Beckwith Wiedemann syndrome?|Macroglossia [TOM p1043]", "Metabolic danger in Beckwith Wiedemann syndrome?|Neonatal hypoglycemia [TOM p1043]", "Which syndrome lacks lacrimal puncta?|Lacrimo-auriculo-dento-digital [TOM p1048]", "What is glossopalatine ankylosis?|Tongue fixed to the palate, seen in hypoglossia-hypodactylia [TOM p1047]", "Which syndrome limits mouth opening with club foot?|Hecht-Beals-Wilson [TOM p1046]", "Lower incisors in oromandibular limb hypogenesis?|Conical [TOM p1049]"]),

    _topic("chromosomal", "Down's and Other Chromosomal Syndromes", _LONG, [
        "Trisomy 21 Down, 18 Edward, 13 Patau (TOM p1045, p1049).",
        "Down: fissured large tongue, small teeth, delayed eruption (TOM p1045).",
        "Down: atlantoaxial instability and heart defects (TOM p1045).",
        "Klinefelter and XXXXY: taurodontism (TOM p1047, p1052).",
        "Turner: short, webbed neck, early eruption (TOM p1052)."
    ], "Down's syndrome: support the neck and ask about the heart before treatment (instability and defects TOM p1045; advice added).", [
        _lq([("L", "Describe Down's syndrome: systemic and oral features."), ("S", "(a) Oral manifestations of Down's syndrome; (b) Klinefelter syndrome; (c) Turner syndrome; (d) Trisomy 13 and 18."), ("B", "(1) Trisomy 21; (2) Trisomy 18; (3) Trisomy 13; (4) Syndromes with taurodontism; (5) Fragile X syndrome.")], None),
        _sec("Down's Syndrome", """### Trisomy 21 *(TOM p1045)*

| System | Features |
| :--- | :--- |
| **Heart** | Ventricular septal defect, AV communication, patent ductus, mitral prolapse |
| **Blood** | Immune deficiency, short-lived neutrophils, lymphopenia, eosinophilia; more **leukemia** and **hepatitis carriers** |
| **Skeleton** | **Atlantoaxial instability**; small midface, relative prognathism, narrow nose, open mouth, tongue thrust |
| **Nerves** | Motor delay, dementia, distorted speech |
| **Behavior** | Gentle, anxious, stubborn |

### Oral Features *(TOM p1045)*

| Part | Features |
| :--- | :--- |
| **Palate** | V-shaped, high; soft palate insufficiency |
| **Lips** | Angles pulled down, lower lip everted, chapped; mouth breathing, drooling, **angular cheilitis** |
| **Tongue** | **Scalloped, fissured**, large, protruding, dry |
| **Teeth** | **Microdontia, hypodontia**, supernumerary, spacing, **taurodontism**, hypoplasia, hypocalcification, **late eruption** |
| **Occlusion** | Malocclusion, TMJ dysfunction, **bruxism** |"""),
        _sec("Other Trisomies and Sex Chromosomes", """### Six More *(TOM p1045-1052)*

| Syndrome | General | Oral |
| :--- | :--- | :--- |
| **Edward's** (trisomy 18) *(p1045)* | Retarded, **hypertonic**; small eyes, prominent occiput; **index over 3rd, 5th over 4th finger** | Micrognathia, high or cleft palate, bifid uvula |
| **Patau** (trisomy 13) *(p1049)* | **Polydactyly**, heart defects; microcephaly, microphthalmia, hypertelorism, deaf | Cleft lip and palate |
| **Klinefelter** *(p1047)* | **Male, extra sex chromosome**; infertile, gynecomastia; fatigue, osteoporosis, mitral prolapse, varicose veins | **Taurodontism** |
| **XXXXY** *(p1052)* | Small midface, short, retarded, speckled eyes, hypertelorism | **Taurodontism**, bifid uvula |
| **Turner** *(p1052)* | Short, **cubitus valgus, webbed neck**, renal disorder, sexual infantilism | Micrognathia, high palate, corners pulled down, **early eruption** |
| **Fragile X** *(p1045)* | X-linked retardation, **macro-orchidism, large ears**; long narrow face; mitral prolapse | Cleft palate |"""),
        _sec("Look-Alikes", """### Two That Resemble Them *(TOM p1049, p1051)*

| Syndrome | General | Oral |
| :--- | :--- | :--- |
| **Noonan** *(p1049)* | Congenital heart disease, chest deformity, retardation, short, **cryptorchidism** | Facial bone anomalies |
| **Rubinstein Taybi** *(p1051)* | Retardation, **broad thumb and great toe**, undescended testes | **Talon's cusp** |"""),
        _sec("Viva Pearls & Must-Draw", """* **21, 18, 13:** Down, Edward, Patau. The lower the number, the worse the clefts *(numbers TOM p1045, p1049; rule added)*."""),
    ], [
        _cmp("Down's versus Turner: Eruption (TOM p1045, p1052)", "Point|Down's|Turner", "Eruption|Late|Early", "Neck|Unstable|Webbed", "Chromosome|Extra 21|One X (extra)"),
        _cmp("Edward's versus Patau (TOM p1045, p1049)", "Point|Edward's|Patau", "Trisomy|18|13", "Hands|Overlapping fingers|Extra fingers", "Cleft|Palate|Lip and palate"),
        _cmp("Turner versus Noonan (TOM p1049, p1052)", "Point|Turner|Noonan", "Problem|Sexual infantilism|Cryptorchidism", "Organ|Kidney|Heart"),
    ], "Down face with protruding fissured tongue and labels; three hands (normal, overlapping, six fingers); molar with taurodontism.", [
        "Chromosome in Down's syndrome?|Trisomy 21 [TOM p1045]", "Tongue in Down's syndrome?|Scalloped or fissured, large and protruding [TOM p1045]", "Eruption in Down's syndrome?|Delayed [TOM p1045]", "Neck risk in Down's syndrome?|Atlantoaxial instability [TOM p1045]", "Blood cancer risk in Down's syndrome?|Leukemia [TOM p1045]", "Chromosome in Edward's syndrome?|Trisomy 18 [TOM p1045]", "Finger sign of Edward's syndrome?|Index over the third and fifth over the fourth [TOM p1045]", "Chromosome in Patau syndrome?|Trisomy 13 [TOM p1049]", "Dental sign of Klinefelter syndrome?|Taurodontism [TOM p1047]", "Eruption in Turner syndrome?|Premature [TOM p1052]", "Elbow sign in Turner syndrome?|Cubitus valgus [TOM p1052]", "Testes in fragile X syndrome?|Macro-orchidism [TOM p1045]", "Talon's cusp with broad thumbs?|Rubinstein Taybi syndrome [TOM p1051]", "Name three syndromes with taurodontism.|Down's, Klinefelter and XXXXY [TOM p1045, p1047, p1052]"]),

    _topic("teeth_gingiva", "Syndromes of Teeth, Hair, Skin and Gingiva", _LONG, [
        "Ellis-Van Creveld: no upper sulcus, polydactyly, heart (TOM p1045).",
        "Papillon-Lefevre: early periodontitis, hard palms and soles (TOM p1049).",
        "Trichodentoosseous: kinky hair, taurodontism (TOM p1051).",
        "Gingival fibromatosis: Zimmerman-Laband, Ramon, Murray (TOM p1049-1052).",
        "Goltz-Gorlin is not Gorlin-Goltz (TOM p1046-1047)."
    ], "Loose teeth in a child: look at the palms and soles (Papillon-Lefevre, TOM p1049; advice added).", [
        _lq([("L", "Describe the syndromes associated with gingival enlargement and early loss of teeth."), ("S", "(a) Papillon-Lefevre syndrome; (b) Ellis-Van Creveld syndrome; (c) Goltz-Gorlin syndrome; (d) Trichodentoosseous syndrome; (e) Ehlers-Danlos syndrome."), ("B", "(1) Chondroectodermal dysplasia; (2) Progeria; (3) Syndromes with gingival fibromatosis; (4) Rubber man; (5) Book's syndrome.")], None),
        _sec("Hair, Nails and Enamel", """### Ectodermal Group *(TOM p1042-1052)*

| Syndrome | General | Oral |
| :--- | :--- | :--- |
| **Ellis-Van Creveld** (chondroectodermal dysplasia) *(p1045)* | Recessive; short, **polydactyly**; heart disease may kill the newborn; poor nails, brows, pubic hair | **Upper lip fused to gingiva, no sulcus**; hypoplastic deciduous teeth, late eruption, accessory cusp |
| **Amelo-onycho-hypohidrotic** *(p1042)* | Poor nails, little sweat, seborrheic dermatitis | Hypoplastic hypocalcified enamel |
| **Trichodental** *(p1051)* | Dominant; fine short hair, thin lateral brow | Hypodontia, conical teeth |
| **Trichodentoosseous** *(p1051)* | Dominant; **kinky hair**, brittle white-banded nails | Hypomaturation amelogenesis, hypoplasia, unerupted teeth, **taurodontism**; square jaw |
| **Trichonychodental** *(p1051-1052)* | Dominant; fine curly hair, thin nails | Taurodontism, enamel and dentin defect |
| **Bloch Sulzberger** *(p1043)* | Vesicles, then white **verrucous** lesions, then **streaked gray-brown** macules | Late eruption, **peg or cone** teeth, missing teeth, extra cusps |
| **Goltz-Gorlin** (focal dermal hypoplasia) *(p1046)* | Dominant; **fat herniates** through absent dermis; atrophy, streaks, telangiectasia; digit defects | **Papillomas** of lip, microdontia, clefts |
| **Epidermis Nevus** *(p1045)* | Nevi, mental and skeletal defects | Nevi reach the gingiva; hypoplastic teeth |
| **Book's** *(p1043)* | **Early white hair**, sweaty palms | No premolars, third molars |
| **Curry-Hall** *(p1044)* | Short limbs, polydactyly, nail dysplasia | Small conical deciduous teeth; incisors retained |
| **Hutchinson Gilford** (**progeria**) *(p1047)* | Dominant; old look: bald, atrophic skin, veins, no fat, squeaky voice, beak nose | **All teeth lost early** or late eruption; small mandible |"""),
        _sec("Eyes, Growth and Teeth", """### Missing or Odd Teeth *(TOM p1044-1049)*

| Syndrome | General | Oral |
| :--- | :--- | :--- |
| **Nance-Horan** *(p1049)* | X-linked **cataract** | Supernumerary teeth, Hutchinson-like incisors |
| **Rieger's** *(p1050)* | Broad nasal root, lower lip out; blue sclera, **aniridia, glaucoma**, microcornea | Hypodontia, hypoplasia, small maxilla, microdontia |
| **Johanson-Blizzard** *(p1047)* | **Small nasal alae**, beak nose, scalp and hair defects, deaf, short, retarded | Oligodontia, peg teeth |
| **KBG** *(p1047)* | Short, retarded; flat nasal bridge, round face, long philtrum, odd ear | **Macrodontia**, oligodontia, hypoplasia, micrognathia |
| **Coffin-Lowry** *(p1044)* | X-linked; hypertelorism, heavy brow, slant, broad nose, big ears | Large mouth, full lips, high palate, hypodontia, late eruption, **deep midline tongue furrow** |"""),
        _sec("Gingiva and Periodontium", """### Loss or Enlargement *(TOM p1044-1052)*

| Syndrome | General | Oral |
| :--- | :--- | :--- |
| **Papillon-Lefevre** *(p1049)* | **Palmar plantar hyperkeratosis**, sweating, dirty skin | **Juvenile periodontitis**, ulcers, pockets |
| **Ehlers-Danlos** (**rubber man**) *(p1045)* | Dominant; stretchy fragile skin, loose joints, fragile vessels | Hypoplasia, severe periodontal loss, **TMJ dislocation** |
| **Murray Puretic-Drescher** *(p1049)* | **Hyaline fibromas**, suppurative skin, contractures | Gingival fibromatosis |
| **Zimmerman-Laband** *(p1052)* | Ear, nose, **nail** defects; big liver, spleen; loose joints | Gingival fibromatosis |
| **Ramon** *(p1050)* | Hypertrichosis, epilepsy, retardation | Gingival fibromatosis, **cherubism** |
| **Rutherford** *(p1050)* | **Corneal dystrophy**, conjunctivitis | Congenital enlargement, altered eruption |
| **Cross** *(p1044)* | Hypopigmentation, oligophrenia, microphthalmos, athetosis | Gingival enlargement |"""),
        _sec("White Lesions with Nail Change", """### Two Nail Syndromes *(TOM p1047, p1052)*

| Syndrome | Nails | Oral | Blood |
| :--- | :--- | :--- | :--- |
| **Jadassohn-Lewandowsky** *(p1047)* | **Thick**, laminated | Bilateral white, tongue and cheek | |
| **Zinsser Engman Cole** *(p1052)* | Dystrophic; dark skin | **Leukoplakia** | **Pancytopenia, aplastic anemia** |"""),
        _sec("Viva Pearls & Must-Draw", """* **Goltz-Gorlin** is focal dermal hypoplasia; **Gorlin-Goltz** is the jaw cyst and nevus syndrome *(TOM p1046-1047)*."""),
    ], [
        _cmp("Papillon-Lefevre versus Ehlers-Danlos (TOM p1045, p1049)", "Point|Papillon-Lefevre|Ehlers-Danlos", "Skin|Thick palms, soles|Stretchy, fragile", "Jaw joint|Not mentioned|Dislocates"),
        _cmp("Jadassohn-Lewandowsky versus Zinsser Engman Cole (TOM p1047, p1052)", "Point|Jadassohn-Lewandowsky|Zinsser Engman Cole", "Nails|Thick|Dystrophic", "Danger|None given|Aplastic anemia"),
        _cmp("Goltz-Gorlin versus Gorlin-Goltz (TOM p1046-1047)", "Point|Goltz-Gorlin|Gorlin-Goltz", "Skin|Fat hernia, papilloma|Basal cell carcinoma", "Jaw|Clefts, microdontia|Keratocysts"),
    ], "Child's hand with thick palm beside a jaw with bone loss; lip fused to the gum; kinky hair over a taurodont molar; stretched skin.", [
        "Other name of Ellis-Van Creveld syndrome?|Chondroectodermal dysplasia [TOM p1045]", "Its typical sulcus finding?|Upper lip fused to the gingiva, no labial sulcus [TOM p1045]", "Two signs of Papillon-Lefevre syndrome?|Juvenile periodontitis and palmar plantar hyperkeratosis [TOM p1049]", "Who is called rubber man?|Ehlers-Danlos patient [TOM p1045]", "Jaw joint problem in Ehlers-Danlos syndrome?|Repeated dislocation [TOM p1045]", "Other name of Goltz-Gorlin syndrome?|Focal dermal hypoplasia [TOM p1046]", "Hair in trichodentoosseous syndrome?|Kinky [TOM p1051]", "What is progeria?|Hutchinson Gilford syndrome, early old age [TOM p1047]", "Gingival fibromatosis with cherubism?|Ramon syndrome [TOM p1050]", "Gingival fibromatosis with hyaline fibromas?|Murray Puretic-Drescher syndrome [TOM p1049]", "Gingival enlargement with corneal dystrophy?|Rutherford syndrome [TOM p1050]", "Leukoplakia, bad nails and aplastic anemia?|Zinsser Engman Cole syndrome [TOM p1052]", "Missing teeth in Book's syndrome?|Premolars and third molars [TOM p1043]", "Teeth in Bloch Sulzberger syndrome?|Peg or cone shaped, missing, late [TOM p1043]", "Which syndrome shows macrodontia?|KBG [TOM p1047]"]),

    _topic("tumors_vessels", "Tumor, Pigment and Blood Vessel Syndromes", _LONG, [
        "Gardner: polyps, osteomas, supernumerary teeth (TOM p1046).",
        "Gorlin-Goltz: keratocysts, basal cell carcinoma, bifid rib (TOM p1047).",
        "Peutz-Jeghers: perioral pigment and intestinal polyps (TOM p1050).",
        "MEN 3: lip and tongue neuromas, medullary thyroid cancer (TOM p1049).",
        "Sturge-Weber: port-wine face and brain angioma (TOM p1051)."
    ], "Several unerupted extra teeth and jaw osteomas: refer for colon examination (Gardner, TOM p1046; advice added).", [
        _lq([("L", "Discuss the syndromes that carry a risk of malignancy and have oral signs."), ("S", "(a) Gardner's syndrome; (b) Gorlin-Goltz syndrome; (c) Peutz-Jeghers syndrome; (d) Multiple endocrine neoplasia; (e) Sturge-Weber syndrome; (f) Von Recklinghausen's neurofibromatosis."), ("B", "(1) Bifid rib; (2) Sipple's syndrome; (3) Cowden's syndrome; (4) Maffucci syndrome; (5) Trotter's syndrome.")],
            [("Paraneoplastic syndrome", "It is a group of pathological conditions caused by neoplasia but not brought about directly by local infiltration or metastatic spread", "TOM p1049")]),
        _sec("Intestine and Jaw", """### Polyps, Cysts and Cancer *(TOM p1043-1051)*

| Syndrome | General | Oral |
| :--- | :--- | :--- |
| **Gardner's** *(p1046)* | **Polyposis** of large bowel, adenocarcinoma; **osteomas**; desmoid, lipoma, leiomyoma; epidermoid or sebaceous cysts of scalp and back | Hypercementosis, **unerupted supernumerary teeth**, compound odontoma |
| **Peutz-Jeghers** (hereditary intestinal polyposis) *(p1050)* | Polyps; gastric, duodenal, colonic cancer; pigment on hands, feet | **Pigment** of face and mouth |
| **Cowden's** *(p1044)* | Dominant; **trichilemmomas**; gut, CNS, thyroid, breast lesions | **Pebbly papillomas** of lip, gingiva, palate, pharynx; fibromas |
| **Carcinoid** *(p1044)* | **Flushing, diarrhea**, abdominal pain, dyspnea; right heart failure (tricuspid, pulmonary) | |
| **B-K Mole** *(p1043)* | Dominant; large nevi, high risk of **melanoma** | |
| **Trotter's** *(p1051)* | **Nasopharyngeal carcinoma**; middle ear deafness | Neuralgia-like pain of mandible, tongue, side of head |"""),
        _sec("Gorlin-Goltz Syndrome", """### Jaw Cyst-Basal Cell Nevus-Bifid Rib Syndrome *(TOM p1047)*

| System | Features |
| :--- | :--- |
| **Skin** | **Basal cell carcinoma**, dermal cysts, **palmar pits**, keratosis, calcinosis |
| **Jaws** | **Odontogenic keratocysts**, mild prognathism |
| **Bone** | **Bifid rib**, vertebral defects, short metacarpals |
| **Eyes** | Hypertelorism, wide bridge, dystopia canthorum, blindness, internal strabismus |
| **Nerves** | Retardation, no corpus callosum, calcification, hydrocephalus, medulloblastoma |
| **Sexual** | Hypogonadism, ovarian tumors |"""),
        _sec("Multiple Endocrine Neoplasia", """### Three Types *(TOM p1048-1049)*

| Type | Glands | Else |
| :--- | :--- | :--- |
| **MEN 1** | Pituitary, parathyroid, adrenal cortex, pancreas | Peptic ulcer |
| **MEN 2 (Sipple's)** | **Medullary thyroid carcinoma, pheochromocytoma**, parathyroid | No pancreas tumor |
| **MEN 3** | Medullary thyroid carcinoma, pheochromocytoma | **Mucosal neuromas**: lip, tongue, cheek; **bumpy lips**; marfanoid build |"""),
        _sec("Nerve and Skin Tumors", """### Phakomatoses *(TOM p1052; group name extra)*

| Syndrome | General | Oral |
| :--- | :--- | :--- |
| **Von Recklinghausen's Neurofibromatosis** | **Cafe au lait**, giant nevi, neurofibromas; malignant change, pheochromocytoma; CNS tumor | Neurofibromas, **macroglossia** |
| **Tuberous Sclerosis** | **Adenoma sebaceum, epilepsy, retardation**; hamartomas; astrocytoma, glioblastoma | Gingival lesions, enamel hypoplasia |
| **Von Hippel Lindau** | **Hemangioblastoma** of retina, cerebellum; pancreas, kidney cysts; renal adenoma, liver hemangioma; endocrine tumors | |

**Laugier-Hunziker** *(p1048)*: acquired pigmented macules of lips, mouth and fingers."""),
        _sec("Vascular Group", """### Five Vascular Syndromes *(TOM p1042-1051)*

| Syndrome | General | Oral |
| :--- | :--- | :--- |
| **Sturge-Weber** *(p1051)* | **Nevus flammeus**, leptomeningeal angioma; **calcification**; contralateral hemiplegia | Massive gingival growth, asymmetric jaw, eruption |
| **Klippel-Trenaunay-Weber** *(p1047)* | Facial hemangioma; bluish thin sclera, glaucoma; epilepsy | Gingival enlargement |
| **Angio-osteo-hypertrophy** *(p1042)* | Port-wine stain, varices, **big bone** | Asymmetry, altered eruption |
| **Maffucci** *(p1048)* | Hemangiomas, **phleboliths** | **Chondromas** of jaw; hemangioma of tongue |
| **Blue Rubber Bleb Nevus** *(p1043)* | Bluish rubbery nipple-like skin angiomas and **gut** hemangiomas | |"""),
        _sec("Paraneoplastic Syndrome", """### Signs Far from the Tumor *(TOM p1049)*

| System | Examples |
| :--- | :--- |
| **Endocrine** | Antidiuretic hormone, hypercalcemia, beta-hCG |
| **Skin** | Bazex, Sweet, triple palm (as printed), pemphigus, pityriasis rotunda |
| **Blood** | Leukemoid reaction, cerebral sinus thrombophlebitis, digital ischemia |
| **Rheumatoid** | Dermatomyositis, necrotizing myopathy |
| **Eye, nerve** | Autoimmune retinal degeneration; subacute cerebral degeneration |"""),
        _sec("Viva Pearls & Must-Draw", """* **Pigment on the lips:** with polyps Peutz-Jeghers, without polyps Laugier-Hunziker *(TOM p1048, p1050; without polyps added)*."""),
    ], [
        _cmp("Gardner's versus Peutz-Jeghers (TOM p1046, p1050)", "Point|Gardner's|Peutz-Jeghers", "Mouth|Extra teeth, osteoma|Pigment", "Skin|Cysts|Pigment"),
        _cmp("MEN 2 versus MEN 3 (TOM p1048-1049)", "Point|MEN 2|MEN 3", "Parathyroid|Yes|Not listed", "Mucosal neuroma|No|Yes", "Build|Normal (extra)|Marfanoid"),
        _cmp("Sturge-Weber versus Klippel-Trenaunay-Weber (TOM p1047, p1051)", "Point|Sturge-Weber|Klippel-Trenaunay-Weber", "Brain|Angioma, calcification|Epilepsy", "Eye|Not mentioned|Glaucoma"),
    ], "Four body cards: Gardner jaw with osteomas and colon polyps; Gorlin ribs with one bifid; Peutz-Jeghers lips with spots; Sturge-Weber half-red face.", [
        "Jaw signs of Gardner's syndrome?|Osteomas, unerupted supernumerary teeth and odontoma [TOM p1046]", "Bowel risk in Gardner's syndrome?|Adenocarcinoma of the colon [TOM p1046]", "Jaw cyst in Gorlin-Goltz syndrome?|Odontogenic keratocyst [TOM p1047]", "Rib sign in Gorlin-Goltz syndrome?|Bifid rib [TOM p1047]", "Skin cancer in Gorlin-Goltz syndrome?|Basal cell carcinoma [TOM p1047]", "Two signs of Peutz-Jeghers syndrome?|Oral and facial pigment and intestinal polyposis [TOM p1050]", "Other name of MEN 2?|Sipple's syndrome [TOM p1048]", "Oral sign of MEN 3?|Neuromas of lip, tongue and buccal mucosa [TOM p1049]", "Skin lesion of the face in Sturge-Weber syndrome?|Nevus flammeus [TOM p1051]", "Brain X-ray sign in Sturge-Weber syndrome?|Intracranial calcification [TOM p1051]", "Tumors in Maffucci syndrome?|Chondromas and hemangiomas [TOM p1048]", "Why macroglossia in neurofibromatosis?|Intraoral neurofibromas [TOM p1052]", "Triad of tuberous sclerosis?|Adenoma sebaceum, epilepsy and mental retardation [TOM p1052]", "Oral look in Cowden's syndrome?|Pebbly papillomatous lesions [TOM p1044]", "Cancer in Trotter's syndrome?|Carcinoma of the nasopharynx [TOM p1051]", "What is a paraneoplastic syndrome?|Disease caused by a tumor but not by its spread [TOM p1049]"]),

    _topic("immune_mucosa", "Immune, Ulcer and Skin Syndromes", _LONG, [
        "Behcet: oral, genital, skin and eye lesions (TOM p1043).",
        "Reiter: urethritis, arthritis, conjunctivitis (TOM p1050).",
        "Sjogren: dry eyes and dry mouth, with or without connective tissue disease (TOM p1051).",
        "Melkersson Rosenthal: lip swelling, facial palsy, scrotal tongue (TOM p1048).",
        "Grinspan: lichen planus, diabetes, hypertension (TOM p1046)."
    ], "Recurrent oral ulcers: always ask about eyes, genitals, skin and joints (Behcet p1043, Reiter p1050; advice added).", [
        _lq([("L", "Discuss the syndromes associated with recurrent oral ulceration."), ("S", "(a) Behcet's syndrome; (b) Reiter's syndrome; (c) Sjogren's syndrome; (d) Melkersson Rosenthal syndrome; (e) Oral lesions of AIDS, 1993; (f) Plummer-Vinson syndrome."), ("B", "(1) Grinspan syndrome; (2) CREST; (3) Heerfordt's syndrome; (4) Magic syndrome; (5) Lazy leukocyte syndrome.")], None),
        _sec("AIDS", """### Oral Lesions of HIV, 1993 *(TOM p1041-1042)*
Acquired immunodeficiency syndrome, caused by the human immunodeficiency virus: immunosuppression with opportunistic infections, tumors and nerve signs.

| Group | Lesions |
| :--- | :--- |
| **1. Strongly associated** | **Candidiasis, hairy leukoplakia, Kaposi's sarcoma, non-Hodgkin's lymphoma**, linear gingival erythema, ANUG, necrotizing periodontitis |
| **2. Less common** | *M. avium intracellulare, M. tuberculosis*, melanotic pigmentation, necrotizing ulcerative stomatitis |
| **3. Seen** | Bacteria: *Actinomyces israelii, E. coli, Klebsiella*, cat scratch; drug reactions; epithelioid angiomatosis; fungi: *Cryptococcus, Geotrichum, Histoplasma*, mucormycosis, aspergillosis; facial palsy, trigeminal neuralgia; aphthae; CMV, molluscum |"""),
        _sec("Weak Defense", """### White Cells and Glands *(TOM p1042-1048)*

| Syndrome | General | Oral |
| :--- | :--- | :--- |
| **Aldrich's** (Wiskott-Aldrich) *(p1042)* | **Thrombocytopenic purpura, eczema, infection** | Gingival bleeding, palatal petechiae |
| **Chediak-Higashi** *(p1044)* | Dominant (as printed); **albinism**, photophobia, nystagmus, infections | Ulcers, severe gingivitis, glossitis |
| **Lazy Leukocyte** *(p1048)* | Neutrophils lose **chemotaxis**; otitis, bronchitis | Gingivitis, stomatitis |
| **Candidosis Endocrinopathy** *(p1043-1044)* | Low parathyroid, thyroid, adrenal; diabetes | **Chronic candidiasis**, enamel hypoplasia |"""),
        _sec("Ulcers and Blisters", """### Mouth Plus Other Sites *(TOM p1043-1052)*

| Syndrome | General | Oral |
| :--- | :--- | :--- |
| **Behcet's** *(p1043)* | **Genital ulcers; uveitis**, retinal vasculitis, optic atrophy, conjunctivitis, keratitis; large pustules | Aphtha-like **recurrent ulcers** |
| **Magic** *(p1048)* | **Inflamed cartilage**, genital ulcers | Mouth ulcers |
| **Reiter's** *(p1050)* | **Urethritis, arthritis** (bilateral, many joints), **conjunctivitis**; keratotic macules like keratoderma blennorrhagica | Recurrent ulcers |
| **Stevens Johnson** *(p1051)* | **Severe erythema multiforme**; photophobia, corneal ulcer; urethritis, balanitis, vaginal ulcer | Mucosal lesions |
| **Sweet** *(p1051)* | **Fever, neutrophilia**, tender plaques of face and limbs, dense neutrophil infiltrate | Ulcers |
| **Senear Usher** *(p1051)* | Bullae, **Nikolsky positive**; ends as pemphigus vulgaris or foliaceus | Bullae |
| **Scalded Skin** *(p1051)* | Mild bullous drug eruption, skin peels in sheets | |
| **Weber-Cockayne** *(p1052)* | Localized **epidermolysis bullosa**; hands, feet, friction; no scar | |"""),
        _sec("Lips, Glands and Nodes", """### Swelling and Dryness *(TOM p1044-1051)*

| Syndrome | Features |
| :--- | :--- |
| **Melkersson Rosenthal** *(p1048)* | **Cheilitis granulomatosa, facial paralysis, scrotal tongue** |
| **Miescher's** (cheilitis granulomatosa) *(p1048)* | Diffuse **lower lip** swelling, scars, fissures, pustules |
| **Sjogren's** *(p1051)* | **Primary:** dry eyes, dry mouth. **Secondary:** plus lupus, polyarteritis nodosa, scleroderma or rheumatoid arthritis |
| **Heerfordt's** *(p1046)* | **Parotid** swelling both sides, **uveitis, facial palsy** |
| **Mucocutaneous Lymph Node** *(p1049)* | Red eyes, swollen limbs, dry fissured lips, **strawberry tongue**, nodes |
| **Sweat Retention** *(p1051)* | Keratin plugs in sweat and accessory salivary glands; leak and inflammation |
| **CREST** *(p1044)* | **C**alcinosis, **R**aynaud, **E**sophagus, **S**clerodactyly, **T**elangiectasia |"""),
        _sec("Lichen, Webs, Sun and Deposits", """### Five More *(TOM p1045-1052)*

| Syndrome | Features |
| :--- | :--- |
| **Grinspan** *(p1046)* | **Lichen planus, diabetes mellitus, vascular hypertension** |
| **Graham-Little** *(p1046)* | Scarring scalp alopecia like lichen planus follicularis; follicular keratosis; non-scarring loss in axilla, pubis; patches white in center, red at edge |
| **Plummer-Vinson** *(p1050)* | **Angular cheilitis, dysphagia from webs**, lost filiform papillae, **koilonychia** |
| **Favre-Racouchot** *(p1045)* | Sun and smoking: **comedones**, solar elastosis, horn-filled follicles |
| **Urbach-Wiethe** *(p1052)* | **Beaded eyelids, hoarse voice**, newborn cannot cry; yellow-white plaques of epiglottis, aryepiglottic folds; epilepsy. **Oral:** plaques, thick lips, **firm bound tongue**, parotitis, duct stenosis, missing teeth, hypoplasia |"""),
        _sec("Viva Pearls & Must-Draw", """* **MAGIC:** mouth and genital ulcers with inflamed cartilage: the letters are the definition *(TOM p1048)*."""),
    ], [
        _cmp("Behcet's versus Reiter's (TOM p1043, p1050)", "Point|Behcet's|Reiter's", "Eye|Uveitis|Mild conjunctivitis", "Genital|Ulcers|Urethritis", "Joints|Not mentioned|Arthritis"),
        _cmp("Primary versus Secondary Sjogren's (TOM p1051)", "Point|Primary|Secondary", "Dry eyes, mouth|Yes|Yes", "Connective tissue disease|No|Yes"),
        _cmp("Melkersson Rosenthal versus Heerfordt's (TOM p1046, p1048)", "Point|Melkersson Rosenthal|Heerfordt's", "Facial palsy|Yes|Yes", "Swelling|Lip|Parotid", "Also|Scrotal tongue|Uveitis"),
    ], "Four triads as triangles: Behcet, Reiter, Melkersson Rosenthal, Grinspan; CREST letters below.", [
        "Four sites of Behcet's syndrome?|Mouth, genitals, skin and eyes [TOM p1043]", "Classic triad of Reiter's syndrome?|Urethritis, arthritis and conjunctivitis [TOM p1050]", "Primary Sjogren's syndrome?|Keratoconjunctivitis sicca and xerostomia [TOM p1051]", "What makes Sjogren's secondary?|Lupus, polyarteritis, scleroderma or rheumatoid arthritis [TOM p1051]", "Triad of Melkersson Rosenthal syndrome?|Cheilitis granulomatosa, facial paralysis and scrotal tongue [TOM p1048]", "Triad of Grinspan syndrome?|Lichen planus, diabetes mellitus and vascular hypertension [TOM p1046]", "Triad of Heerfordt's syndrome?|Parotid enlargement, uveitis and facial palsy [TOM p1046]", "What is Magic syndrome?|Mouth and genital ulcers with inflamed cartilage [TOM p1048]", "Expand CREST.|Calcinosis, Raynaud, esophageal dysfunction, sclerodactyly, telangiectasia [TOM p1044]", "Three strongly HIV-associated lesions?|Candidiasis, hairy leukoplakia and Kaposi's sarcoma [TOM p1041]", "Triad of Aldrich's syndrome?|Thrombocytopenic purpura, eczema and infection [TOM p1042]", "Defect in lazy leukocyte syndrome?|Loss of neutrophil chemotaxis [TOM p1048]", "Tongue in mucocutaneous lymph node syndrome?|Strawberry-like [TOM p1049]", "Cause of dysphagia in Plummer-Vinson syndrome?|Esophageal webs [TOM p1050]", "Eyelid sign of Urbach-Wiethe syndrome?|Beaded papules [TOM p1052]", "Weber-Cockayne is a form of what?|Localized epidermolysis bullosa [TOM p1052]"]),

    _topic("metabolic_blood", "Hormone, Metabolic, Blood and General Syndromes", _SHORT, [
        "Cushing: moon face, buffalo hump, striae (TOM p1044).",
        "Hurler: corneal clouding, claw hand, large tongue (TOM p1047).",
        "Hunter: milder, clear cornea (TOM p1047).",
        "Bernard-Soulier: platelet receptor absent, long bleeding time (TOM p1043).",
        "Kartagener: bronchiectasis, situs inversus, sinusitis (TOM p1047)."
    ], "Moon face and striae before an extraction: ask about steroids (features TOM p1044; advice added).", [
        _lq([("S", "(a) Cushing's syndrome; (b) Hurler and Hunter syndromes; (c) Bernard-Soulier syndrome; (d) Kartagener's syndrome."), ("L", "Describe the mucopolysaccharidoses with oral features."), ("B", "(1) Buffalo hump; (2) Claw hand; (3) Portsmouth syndrome; (4) Fanconi's syndrome; (5) Pulseless disease.")], None),
        _sec("Glands", """### Hormone Syndromes *(TOM p1042, p1044)*

| Syndrome | Features |
| :--- | :--- |
| **Cushing's** *(p1044)* | **Moon face, buffalo hump, purple striae**, round shoulders, dusky look; weakness, hypertension, sugar and albumin in urine; child: osteoporosis, growth stops |
| **Adrenogenital** *(p1042)* | Hyperplasia or tumor (printed renal cortex); pseudohermaphroditism, precocity, virilism or feminization; **early eruption** |
| **Adaptation** *(p1042)* | Hormone response to stimulation; hypertension, periarteritis nodosa |"""),
        _sec("Mucopolysaccharide Group", """### Five Named *(TOM p1047-1051)*

| Syndrome | General | Oral |
| :--- | :--- | :--- |
| **Hurler** *(p1047)* | Big forehead, saddle nose, wide nostrils, hypertelorism, puffy lids; **corneal clouding; claw hand**; big liver, spleen; noisy breathing; death before **10** | Thick lips, **large tongue**, open mouth |
| **Hunter** *(p1047)* | Milder; **no clouding**; death before **15** | Same, milder |
| **Scheie** *(p1051)* | Stiff joints, clouding, aortic regurgitation, **normal mind** | |
| **Sanfilippo** *(p1051)* | **Severe CNS**, mild body | Hypoplasia; excess dentin **closes the pulp** |
| **Morquio's** *(p1048)* | Severe bone change, clouding, aortic regurgitation | **Gray pitted enamel** |"""),
        _sec("Blood and Platelets", """### Bleeding and Anemia *(TOM p1043-1050)*

| Syndrome | Features |
| :--- | :--- |
| **Bernard-Soulier** *(p1043)* | Dominant, variable (as printed); **platelet membrane receptor absent**; long bleeding time |
| **Portsmouth** *(p1050)* | ADP aggregation normal, **collagen aggregation absent**; thrombocytopenic purpura |
| **Fanconi's** *(p1045)* | Congenital **aplastic anemia**; bone defects, microcephaly, olive-brown skin |"""),
        _sec("General and Neuromuscular", """### Seven Others *(TOM p1042-1050)*

| Syndrome | General | Oral |
| :--- | :--- | :--- |
| **Aortic Arch** (**pulseless disease**) *(p1042)* | Arch branches narrowed: dizziness, headache, vision, angina | **Pain on chewing**, trophic ulcers |
| **Kartagener's** *(p1047)* | **Bronchiectasis, situs inversus, sinusitis** | |
| **Lowe's** *(p1048)* | Aminoaciduria, retardation, hypotonia, **cataract**, odd skull | |
| **Bowen** (cerebrohepatorenal) *(p1043)* | Hypotonia, big liver, renal cysts; **serum iron up**, immunoglobulin down | Micrognathia, tongue out, high palate |
| **Floppy Infant** *(p1045)* | Hypotonia: cannot sit, stand, walk | Tongue and face weak |
| **Riley-Day** *(p1050)* | Vasomotor defect, lost reflexes, feeding trouble, **no pain or taste** | **No tongue papillae** |
| **Giles de la Tourette** *(p1046)* | Erratic behavior, odd faces and words | **Self mutilation** by teeth and nails |"""),
        _sec("Viva Pearls & Must-Draw", """* **Hunter sees clearly:** no corneal clouding *(TOM p1047)*."""),
    ], [
        _cmp("Hurler versus Hunter (TOM p1047)", "Point|Hurler|Hunter", "Severity|Severe|Mild", "Cornea|Cloudy|Clear", "Death before|10 years|15 years"),
        _cmp("Bernard-Soulier versus Portsmouth (TOM p1043, p1050)", "Point|Bernard-Soulier|Portsmouth", "Fault|Membrane receptor|Collagen aggregation"),
    ], "Hurler face with cloudy cornea and claw hand beside Hunter with a clear eye; Cushing outline with moon face, hump and striae.", [
        "Three signs of Cushing's syndrome?|Moon face, buffalo hump and purple striae [TOM p1044]", "Eruption in adrenogenital syndrome?|Premature if disease starts early [TOM p1042]", "Eye difference between Hurler and Hunter?|Cornea is cloudy in Hurler and clear in Hunter [TOM p1047]", "Hand in Hurler syndrome?|Claw hand [TOM p1047]", "Usual age of death in Hurler syndrome?|Before 10 years [TOM p1047]", "Intelligence in Scheie syndrome?|Normal [TOM p1051]", "Pulp in Sanfilippo syndrome?|Obliterated by excess dentin [TOM p1051]", "Enamel in Morquio's syndrome?|Gray and pitted [TOM p1048]", "Defect in Bernard-Soulier syndrome?|Platelet membrane receptors absent [TOM p1043]", "Test abnormal in Portsmouth syndrome?|Collagen-induced platelet aggregation [TOM p1050]", "Fanconi's syndrome is which anemia?|Congenital aplastic anemia [TOM p1045]", "Triad of Kartagener's syndrome?|Bronchiectasis, situs inversus and sinusitis [TOM p1047]", "Other name of aortic arch syndrome?|Pulseless disease [TOM p1042]", "Why pain on chewing in it?|Poor blood supply to the masticatory muscles [TOM p1042]", "Tongue in Riley-Day syndrome?|No papillae [TOM p1050]"]),

    _topic("nerve_pain", "Nerve, Pain, Joint and Tooth Syndromes", _LONG, [
        "Frey: sweating and flushing while eating (TOM p1043).",
        "Horner: small pupil, ptosis, dry face (TOM p1046).",
        "Ramsay Hunt: geniculate zoster with facial palsy (TOM p1050).",
        "Eagle: long styloid, dysphagia, ear pain (TOM p1045).",
        "SUNCT: short, one side, red wet eye (TOM p1051)."
    ], "Vesicles in the ear with facial palsy: Ramsay Hunt, not Bell's palsy (TOM p1050; contrast added).", [
        _lq([("L", "Discuss the syndromes that present with orofacial pain."), ("S", "(a) Frey's syndrome; (b) Horner's syndrome; (c) Ramsay Hunt syndrome; (d) Eagle's syndrome; (e) Myofascial pain dysfunction syndrome; (f) Baby bottle syndrome."), ("B", "(1) Gustatory sweating; (2) Alarm clock headache; (3) Marcus-Gunn phenomenon; (4) SUNCT; (5) Gradenigo syndrome.")], None),
        _sec("Autonomic and Facial Nerve", """### Sweat, Eye and Face *(TOM p1043-1050)*

| Syndrome | Features |
| :--- | :--- |
| **Auriculotemporal (Frey's)** *(p1043)* | Auriculotemporal nerve damage; **flushing and sweating** of temple while eating, spicy food |
| **Horner's** *(p1046)* | **Miosis, ptosis, anhidrosis**, vasodilatation |
| **Ramsay Hunt** *(p1050)* | **Zoster of the geniculate ganglion**: facial palsy, ear pain, vesicles in mouth and oropharynx, hoarse, tinnitus, vertigo |
| **Mobius** (congenital facial diplegia) *(p1048)* | Eyes open in sleep, **no expression**, drooling, poor chewing; eye muscle palsy, ear, deafness, pectoral defect, clubfoot, epilepsy; weak tongue, palate, jaw |
| **Parry-Romberg** (progressive hemifacial atrophy) *(p1050)* | **Half the face shrinks**: skin, muscle, bone; hair loss, vitiligo; contralateral Jacksonian epilepsy, neuralgia; **half tongue** small, late eruption |
| **Jaw-Winking** (**Marcus-Gunn**) *(p1047)* | Congenital ptosis; lid **lifts** when the jaw moves to the other side |
| **Inverted Marcus-Gunn** (**Marin Amat**) *(p1047)* | After facial palsy; eye **closes** when the mouth opens wide |"""),
        _sec("Skull Base and Cranial Nerves", """### Where Is the Lesion? *(TOM p1045-1050)*

| Syndrome | Features |
| :--- | :--- |
| **Gradenigo** *(p1046)* | **Otitis media, trigeminal pain, abducens palsy** |
| **Middle Fossa** *(p1048)* | Tumor at the **gasserian ganglion**: altered feeling, eye palsy, jaw deviates, half soft palate palsy |
| **Jugular Foramen** *(p1047)* | Dysphagia, hoarse, glossopharyngeal pain, palate and cord palsy |
| **Jackson Mackenzie** (vagoaccessory hypoglossal) *(p1047)* | One side **X, XI, XII**: palate, pharynx, larynx, sternomastoid, tongue; part of trapezius |
| **Pterygopalatine Fossa** *(p1050)* | Upper tooth pain, infraorbital and palatal numbness, blindness, pterygoid palsy |
| **Paratrigeminal, Raeder's** *(p1049-1050)* | Trigeminal pain with **ocular sympathetic palsy** |
| **Dejerine-Roussy** *(p1045)* | Pons tumor or **posterior cerebral artery** block; opposite side signs; orofacial pain, dysgeusia |
| **Neck-Tongue** *(p1049)* | Neck or occipital pain with **tongue numbness** on that side |"""),
        _sec("Pain Syndromes", """### Pain Is the Main Complaint *(TOM p1043-1051)*

| Syndrome | Features |
| :--- | :--- |
| **Burning Mouth** *(p1043)* | Burning, altered taste, dry mouth, **no lesion** |
| **Eagle's** *(p1045)* | Long styloid or **ossified stylohyoid ligament**: dysphagia, sore throat, otalgia, glossodynia, headache |
| **Carotid Artery** *(p1043)* | Styloid presses the **carotid**: atypical facial pain |
| **Myofascial Pain Dysfunction** *(p1049)* | Tender muscles, **click**, limited movement |
| **Costen's** *(p1044)* | Hearing loss, stuffy ears at meals, tinnitus, otalgia, dizziness, headache; burning throat, tongue, nose |
| **Horton's** (sphenopalatine neuralgia) *(p1047)* | One-sided bouts: eye, maxilla, ear, mastoid; **no trigger zone; same time daily: alarm clock headache** |
| **SUNCT** *(p1051)* | **S**hort acting, **U**nilateral, **N**euralgiform, **C**onjunctival (printed infection), **T**earing |
| **Reflex Sympathetic Dystrophy** (complex regional pain) *(p1050)* | **Triad:** injury, abnormal sympathetic response, personality. **Burning** days to weeks after extraction; heat, cold, alcohol, menses, upset |"""),
        _sec("Tooth Syndromes", """### Two at the Chair *(TOM p1043-1044)*

| Syndrome | Features |
| :--- | :--- |
| **Cracked Tooth** *(p1044)* | Excess load cracks a restored or sound tooth; **sharp pain on biting** |
| **Baby Bottle** (nursing bottle caries, bottle mouth) *(p1043)* | Bottle at night; **four upper incisors**, then first molars, then canines if prolonged |"""),
        _sec("Viva Pearls & Must-Draw", """* **Marcus-Gunn opens, Marin Amat closes** the eye *(TOM p1047)*."""),
    ], [
        _cmp("Marcus-Gunn versus Marin Amat (TOM p1047)", "Point|Marcus-Gunn|Marin Amat", "Eye on jaw movement|Opens|Closes", "Origin|Congenital|After facial palsy"),
        _cmp("Eagle's versus Carotid Artery Syndrome (TOM p1043, p1045)", "Point|Eagle's|Carotid artery", "Pressure on|Throat (extra)|Carotid artery", "Pain|Throat, ear|Atypical facial"),
        _cmp("Frey's versus Horner's: Sweating (TOM p1043, p1046)", "Point|Frey's|Horner's", "Sweating|More, on eating|Absent", "Eye|Normal (extra)|Miosis, ptosis"),
    ], "Four faces: Frey (sweat on temple), Horner (small pupil, droopy lid), Ramsay Hunt (vesicles at ear, droopy mouth), Marcus-Gunn (lid lifts as jaw moves).", [
        "Nerve damaged in Frey's syndrome?|Auriculotemporal [TOM p1043]", "What is gustatory sweating?|Sweating of the temple on eating [TOM p1043]", "Triad of Horner's syndrome?|Miosis, ptosis and anhidrosis [TOM p1046]", "Ganglion in Ramsay Hunt syndrome?|Geniculate [TOM p1050]", "Triad of Gradenigo syndrome?|Otitis media, trigeminal pain and abducens palsy [TOM p1046]", "Other name of jaw-winking syndrome?|Marcus-Gunn phenomenon [TOM p1047]", "Other name of inverted Marcus-Gunn?|Marin Amat syndrome [TOM p1047]", "Which nerves fail in Jackson Mackenzie syndrome?|Vagus, accessory and hypoglossal [TOM p1047]", "Why is Horton's called alarm clock headache?|Pain comes at the same time every day [TOM p1047]", "Expand SUNCT.|Short acting, unilateral, neuralgiform, conjunctival and tearing [TOM p1051]", "Other name of Mobius syndrome?|Congenital facial diplegia [TOM p1048]", "Other name of Parry-Romberg syndrome?|Progressive hemifacial atrophy [TOM p1050]", "First teeth decayed in baby bottle syndrome?|Four maxillary incisors [TOM p1043]", "Pain in cracked tooth syndrome?|Sharp, on biting [TOM p1044]", "Clinical findings in burning mouth syndrome?|No detectable lesion [TOM p1043]", "Triad thought to cause reflex sympathetic dystrophy?|Injury, abnormal sympathetic response and personality [TOM p1050]"]),
]
