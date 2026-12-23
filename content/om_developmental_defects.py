# -*- coding: utf-8 -*-
"""
TOM Reference Chapter 7 (Developmental Defects of Craniofacial Structures, PDF p148-171) merged with
DMR Reference Chapter 34 (Developmental Disturbances of the Face and Jaws, PDF p842-865).
Every fact carries its book and PDF page. Where the books differ, both versions are kept.
Misprints and doubtful places are kept as printed and marked. Additions are labelled (extra).

Topics
 1. Developmental Disturbances of the Face and Jaws: Terms, Inheritance and Classification
 2. Agnathia and Agenesis of the Jaws
 3. Micrognathia
 4. Macrognathia
 5. Facial Clefts (Oral Fissures): Origin, Features and Radiology
 6. Facial Hemihypertrophy (Hemihyperplasia, Friedreich's Disease)
 7. Facial Hemiatrophy (Parry-Romberg Syndrome)
 8. Hemifacial Microsomia and Goldenhar Syndrome
 9. Hemi-maxillofacial Dysplasia (Segmental Odontomaxillary Dysplasia)
10. Cleidocranial Dysplasia (Marie and Sainton Disease)
11. Craniofacial Dysostosis (Crouzon Syndrome)
12. Apert Syndrome (Acrocephalosyndactyly)
13. Mandibulofacial Dysostosis (Treacher Collins Syndrome)
14. Hyperplasia of the Maxillary Tuberosity and of the Coronoid Process
15. Focal Osteoporotic Bone Marrow Defect
16. Chondroectodermal Dysplasia (Ellis-van Creveld Syndrome)
17. Arhinencephaly
18. Phlebectasia (Venous Ectasia)
19. Ectodermal Dysplasia: Hypohidrotic Type, Diagnosis and Rehabilitation
20. Gardner's Syndrome: Familial Multiple Polyposis
21. Turner Syndrome (XO Syndrome)
22. Kallmann Syndrome
23. Johanson-Blizzard Syndrome
24. Hallermann-Streiff Syndrome
25. Russell-Silver Syndrome
26. Distal Arthrogryposis Syndrome
27. Lingual Mandibular Bone Depression: Three Variants (Stafne Bone Cavity)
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
_PRED = "### Likely Questions (Predicted - No Past University Papers in Workspace)"
_BOOK = "### Likely Questions (The Textbook's Own Questions, TOM p171, Marked TB; Others Predicted)"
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
        "id": "om_m07_" + tid, "title": title, "badge": badge, "category": _CAT,
        "reading_time": f"{max(5, round(words / 90))} min read",
        "key_points": points, "clinical_pearl": pearl, "sections": sections,
        "comparisons": comparisons, "must_draw": must_draw, "viva_questions": _vq(*viva),
    }


_LONG, _SHORT = "15-Mark Essay Model", "Short Essay Model"

CHAPTERS = [
    _topic("genetics", "Developmental Disturbances of the Face and Jaws: Terms, Inheritance and Classification", _LONG, [
        "Congenital: present at or before birth but not necessarily inherited (TOM p148, DMR p842).",
        "Hereditary: passed on by genes; may show only after years (TOM p148, DMR p842).",
        "Each somatic cell has 23 pairs of chromosomes, 22 of them autosomes (TOM p148, DMR p842).",
        "Four patterns: autosomal dominant, autosomal recessive, X-linked dominant, X-linked recessive (TOM p148-149, DMR p842).",
        "Defects arise in the branchial system or from failed migration of neural crest cells (TOM p149)."
    ], "Congenital answers when, hereditary answers how. A disease can be one, the other, or both (TOM p148).", [
        _lq([("L", "Enumerate the developmental disturbances of the jaws. Write in detail about facial hemiatrophy (TB)."),
             ("S", "(a) Patterns of inheritance; (b) Congenital versus hereditary; (c) Developmental abnormalities of the soft tissues of the face."),
             ("B", "(1) Define congenital; (2) What is an allele; (3) Homozygous and heterozygous; (4) Autosome; (5) Four syndromes with gingival hyperplasia.")],
            [("Congenital", "Present at or before birth but not necessarily inherited, i.e. transmitted through the genes.", "TOM p148"),
             ("Hereditary", "They are apparent at birth but some may not become evident for years.", "TOM p148"),
             ("Gene", "Gene is the determinant of hereditary characteristics and is a portion of DNA coded for the synthesis of specific protein or polypeptide chain.", "DMR p842"),
             ("Locus", "Locus is the site occupied by the gene on chromosome.", "TOM p148")]),
        _sec("2. The Cell and the Gene", """*(TOM p148, DMR p842)*

| Term | Meaning |
| :--- | :--- |
| **Chromosome** | Nuclear structure made of DNA; contains the units called genes |
| **Autosomes** | The 22 pairs other than the one pair of sex chromosomes |
| **Gene** | Portion of DNA coded for one protein or polypeptide chain; determines hereditary characters |
| **Locus** | Site of the gene on the chromosome |
| **Allele** | One of the alternative forms that a gene may take |
| **Homozygous** | Both alleles at a locus are identical |
| **Heterozygous** | The two alleles are different |
| **Dominant gene** | Shows its trait in the heterozygous state |

DMR adds **genetic mutations** from altered environmental factors as a third cause; for most disturbances the cause is unknown *(DMR p842)*."""),
        _sec("3. Patterns of Inheritance", """*(TOM p148-149, DMR p842)*

| Pattern | Who is affected | How it passes |
| :--- | :--- | :--- |
| **Autosomal dominant** | Males and females equally; at least one parent affected | No skipping of a generation; affected person usually passes the trait to the offspring |
| **Autosomal recessive** | Males and females equally | Appears only in siblings, not in offspring, parents or other relatives; **one-fourth** of siblings affected |
| **X-linked dominant** | Females more, as they have twice as many X chromosomes | Affected female passes the gene to **half** of her offspring |
| **X-linked recessive** | Males much more | Affected man passes it to his daughters, who are carriers; **never from father to son** |

### Embryology *(TOM p149)*
Head and neck anomalies originate while the **branchial system** changes into its adult derivatives. They can also follow failure of migration of **neural crest cells**."""),
        _sec("4. Developmental Abnormalities of the Jaw Bones", """### TOM Outline *(TOM p148)*
Agnathia, micrognathia, macrognathia, facial hemihypertrophy, facial hemiatrophy, hemi-maxillofacial dysplasia, cleidocranial dysplasia, craniofacial dysostosis, mandibulofacial dysostosis, hyperplasia of the maxillary tuberosity, hyperplasia of the coronoid process, focal osteoporotic bone marrow defect, chondroectodermal dysplasia, arhinencephaly, phlebectasia, ectodermal dysplasia, and the Gardner, Turner, Apert, Kallmann, Johanson-Blizzard, Hallermann-Streiff, Russell-Silver and distal arthrogryposis syndromes.

### DMR Table 34.2 *(DMR p845)*

| Group | Members |
| :--- | :--- |
| **Size and absence** | Agnathia, agenesis, micrognathia, macrognathia, accessory maxilla (distomus) |
| **One side of the face** | Congenital unilateral hyperplasia; congenital unilateral hypoplasia (craniofacial microsomia, Goldenhar syndrome); progressive facial hemiatrophy; facial hemihypertrophy; segmental odontomaxillary dysplasia |
| **Disturbance of growth** | Torticollis (wry neck), Klippel Feil syndrome (cervical spine), congenital elevation of the scapula, pterygium colli (web neck), Turner's syndrome, Bonneric-Vilnick syndrome, burns |
| **Facial clefts** | Cleft lip, double lip, cleft palate, mandibular clefts |
| **Bone texture** | Osteogenesis imperfecta, osteopetrosis, idiopathic hypercalcemia, pyknodysostosis, melorheostosis, progressive diaphyseal dysplasia (Engelmann), familial metaphyseal dysplasia (Pyle) |
| **Cartilage and storage** | Chondroectodermal dysplasia, achondroplasia, lipochondrodystrophy (gargoylism, Hurler), Morquio's disease, chondrodystrophia calcificans congenita |
| **Skull and face** | Cleidocranial dysostosis, congenital craniostenosis (oxycephaly, acrocephaly), "anhidrocephaly", ocular hypertelorism, ocular hypotelorism, craniofacial dysostosis, Apert's syndrome, mandibulofacial dysostosis, microcephaly, macrocephaly, Pierre Robin syndrome, arhinencephaly |
| **Whole body** | Marfan's syndrome, Laurence Moon-Biedl syndrome, Leri's pleonostenosis, inverted Marfan's syndrome (dysmorphodystrophica mesodermalis congenita), mental defectives |
| **Local** | Hyperplasia of the maxillary tuberosity and of the coronoid process, focal osteoporotic bone marrow defects, developmental lingual mandibular gland depression, abnormalities of the dental arches |

*The grouping in the first column is added for learning (extra); DMR prints one numbered list of 46.*"""),
        _sec("5. Developmental Abnormalities of the Soft Tissues", """### DMR Table 34.1 *(DMR p843)*

| Part | Conditions |
| :--- | :--- |
| **Lips** | Cleft lip, double lip, congenital lip pits and fissures, cheilitis granulomatosa, cheilitis glandularis |
| **Oral mucosa** | Fordyce's granules, melanosis, Sturge-Weber syndrome |
| **Tongue** | Microglossia, macroglossia, fissured or scrotal tongue, ankyloglossia, cleft tongue, median rhomboid glossitis, geographic tongue, lingual thyroid nodule, lingual varicosities |
| **Gingiva** | Hereditary and developmental gingival fibromatosis |
| **Lymphoid tissue** | Reactive lymphoid hyperplasia, lymphoepithelial cyst, angiolymphoid hyperplasia with eosinophils (Kimura's disease), lymphoid hemangioma |
| **Salivary glands** | Agenesis, aplasia, hyperplasia, diverticuli, ectopic gland, accessory duct, atresia, static bone cavities |

**Syndromes with gingival hyperplasia** *(DMR p843)*: Rutherford, Cannon, Cross, Murray Puretic Drescher, Zimmerman or Labaud, Papillon Lefevre, Cowden's, tuberous sclerosis, Sturge-Weber, Melkersson Rosenthal."""),
    ], [
        _cmp("Congenital versus Hereditary (TOM p148, DMR p842)", "Point|Congenital|Hereditary", "Present at birth|Yes|Yes, but may become evident only after years", "Through genes|Not necessarily|Yes", "Example|Facial cleft from folate deficiency|Cleidocranial dysplasia"),
        _cmp("Four Patterns of Inheritance (TOM p148-149)", "Pattern|Sex|Rule", "Autosomal dominant|Equal|No skipped generation", "Autosomal recessive|Equal|One-fourth of siblings", "X-linked dominant|Females more|Half of a mother's offspring", "X-linked recessive|Males more|No father to son transmission"),
    ], "Four small family trees: autosomal dominant, autosomal recessive, X-linked dominant and X-linked recessive.", [
        "Define congenital.|Present at or before birth but not necessarily inherited [TOM p148, DMR p842]",
        "Define hereditary.|Transmitted by genes; apparent at birth, though some become evident only after years [TOM p148, DMR p842]",
        "How many pairs of chromosomes and autosomes?|23 pairs, of which 22 are autosomes and one is the pair of sex chromosomes [TOM p148]",
        "What is a locus?|Site occupied by the gene on the chromosome [TOM p148]",
        "What is an allele?|An alternative form that a gene may take [TOM p148]",
        "Homozygous versus heterozygous?|Identical alleles at a locus versus different alleles [TOM p148]",
        "When is a gene dominant?|When it shows its trait in the heterozygous state [TOM p148]",
        "Two rules of autosomal dominant inheritance?|At least one affected parent and no skipped generation [TOM p148]",
        "What fraction of siblings is affected in autosomal recessive inheritance?|One-fourth [TOM p148]",
        "Why are females more affected in X-linked dominant traits?|They have twice as many X chromosomes [TOM p148]",
        "To whom does a man with an X-linked recessive trait pass it?|To his daughters, who become carriers; never to his son [TOM p149]",
        "Embryological basis of head and neck anomalies?|Faulty change of the branchial system or failed migration of neural crest cells [TOM p149]",
        "Name four syndromes with gingival hyperplasia.|Rutherford, Cannon, Cross and Cowden's [DMR p843]",
        "What is Kimura's disease?|Angiolymphoid hyperplasia with eosinophils [DMR p843]",
        "What is distomus?|Accessory maxilla [DMR p845]"
    ]),

    _topic("agnathia", "Agnathia and Agenesis of the Jaws", _SHORT, [
        "Agnathia (hypognathous): total absence of one or both jaws; very rare (TOM p149).",
        "Agenesis: failure of development of some part of the maxilla or mandible (DMR p843).",
        "A vertical slit may take the place of the mouth (TOM p149, DMR p843).",
        "The ear is often deformed or absent on the affected side (TOM p149, DMR p843).",
        "Most common part missing in agenesis: the condyle (DMR p843)."
    ], "Look at the ear when the jaw is missing. Both come from the same region, so a missing ramus often goes with a deformed ear (TOM p149).", [
        _lq([("S", "(a) Agnathia; (b) Agenesis of the condyle."),
             ("B", "(1) Define agnathia; (2) Synonym of agnathia; (3) Agnathia versus agenesis; (4) Four abnormalities seen with agnathia; (5) To which side does the chin deviate in agenesis.")],
            [("Agnathia", "Agnathia, derived from gnathus meaning the jaws, is total absence of either one or both the jawbones.", "TOM p149"),
             ("Agnathia (DMR)", "This is a rare congenital defect characterized by the absence of the maxilla or mandible.", "DMR p843"),
             ("Agenesis", "This is the failure of development of some part of the maxilla or mandible.", "DMR p843")]),
        _sec("2. Clinical Features of Agnathia", """*(TOM p149, DMR p843)*
* **Absent mandible:** the upper face may be normal; the skin of the lower face is continuous with the **suprasternal integument**.
* **Hyoid bone** may be absent, although a rudimentary tongue is present.
* **Vertical slit** in place of the buccal orifice.
* **Ear** deformed or absent when one ramus is absent.
* **Associated:** absent or dysplastic ears, absent or hypoplastic tongue, cleft palate, hypertelorism, microstomia, narrow auditory canal, palpebral fissures slanting down."""),
        _sec("3. Agenesis of a Part of the Jaw", """*(DMR p843)*
* The **mandible** is affected more than the maxilla.
* It may involve the condyle, the ramus or the entire mandible on one side. **Absence of the condyle** is the most common; there is no articular fossa and the articular eminence is rudimentary or absent.
* The **chin deviates to the affected side**.
* The anteroposterior diameter of the ramus is reduced and the coronoid may be absent.
* In the maxilla it may involve one maxillary process, the premaxilla, or both."""),
        _sec("4. Management", """* **Surgical reconstruction:** difficult, but it should be carried out *(TOM p149)*.
* DMR gives no treatment for either condition *(DMR p843)*."""),
    ], [
        _cmp("Agnathia versus Agenesis versus Micrognathia (TOM p149, DMR p843)", "Term|Meaning|Example", "Agnathia|Whole jaw absent|No mandible, slit for a mouth", "Agenesis|Part of a jaw absent|No condyle", "Micrognathia|Jaw present but small|Pierre Robin syndrome"),
    ], "Face with an absent mandible: normal upper face, vertical slit for a mouth, deformed ear, skin running into the neck. Beside it a mandible without one condyle.", [
        "Define agnathia.|Total absence of one or both jawbones [TOM p149]",
        "Another name for agnathia?|Hypognathous [TOM p149, DMR p843]",
        "What does gnathus mean?|Jaw [TOM p149]",
        "Define agenesis of the jaw.|Failure of development of some part of the maxilla or mandible [DMR p843]",
        "With what is the skin of the lower face continuous when the mandible is absent?|The suprasternal integument [TOM p149]",
        "What may replace the mouth opening?|A vertical slit [TOM p149, DMR p843]",
        "Which neck bone may be missing?|The hyoid bone [TOM p149]",
        "Why look at the ear?|It is often deformed or absent when the ramus is absent [TOM p149]",
        "Three other abnormalities with agnathia?|Cleft palate, hypertelorism and microstomia [TOM p149]",
        "Which jaw is affected more by agenesis?|The mandible [DMR p843]",
        "Most common part missing?|The condyle [DMR p843]",
        "What happens to the joint when the condyle is absent?|No articular fossa; the eminence is rudimentary or absent [DMR p843]",
        "To which side does the chin move?|To the affected side [DMR p843]",
        "Treatment of agnathia?|Surgical reconstruction [TOM p149]"
    ]),

    _topic("micrognathia", "Micrognathia", _LONG, [
        "A severely deficient, small jaw, most often the mandible (TOM p149, DMR p843).",
        "Apparent: abnormal position of the jaw. True: small jaw, congenital or acquired (TOM p149, DMR p844).",
        "Acquired type follows ankylosis of the TMJ (TOM p149, DMR p844).",
        "Pierre Robin syndrome: cleft palate, micrognathia, glossoptosis (TOM p149, DMR p844).",
        "In infants it hinders breathing and feeding (TOM p150, DMR p844)."
    ], "Protect the airway first. In a small jaw the tongue falls back and blocks the oropharynx (TOM p150).", [
        _lq([("L", "Define micrognathia. Describe its types, etiology, clinical features and management."),
             ("S", "(a) True micrognathia; (b) Acquired micrognathia; (c) Syndromes associated with micrognathia."),
             ("B", "(1) Apparent micrognathia; (2) Pierre Robin triad; (3) Two causes of acquired micrognathia; (4) Look of maxillary micrognathia; (5) Chin button in micrognathia.")],
            [("Micrognathia", "Micrognathia is a severely deficient jaw, most commonly affects the mandible.", "TOM p149"),
             ("Micrognathia (DMR)", "This means small jaws, either the maxilla or the mandible may be affected.", "DMR p843"),
             ("Apparent micrognathia", "This is not due to abnormality of small jaw, in terms of size but rather due to an abnormal positioning or abnormal relation of one jaw to another, which produces illusion of micrognathia", "TOM p149")]),
        _sec("2. Types and Etiology", """| Type | Cause |
| :--- | :--- |
| **Apparent** | Abnormal position or relation of one jaw to the other; posterior position of the mandible or a **steep mandibular angle** gives an apparent retrusion *(TOM p149, DMR p844)* |
| **True, congenital** | Exact cause not known *(DMR p844)*; often with congenital heart disease and Pierre Robin syndrome *(TOM p149, DMR p844)*. **Forceps delivery** that bruises the temporomandibular joint *(TOM p149)* |
| **True, acquired** | Disturbance of the TMJ, **ankylosis** *(TOM p149, DMR p844)*; mouth breathing for the maxilla; agenesis of the condyle *(TOM p149)* |

**Pierre Robin syndrome:** cleft palate, micrognathia and glossoptosis *(TOM p149, DMR p844)*.

**Syndromes with micrognathia** *(TOM p150, DMR p844)*: Pierre Robin, Hallermann-Streiff, trisomy 13, trisomy 18, Turner, Treacher Collins and Marfan's."""),
        _sec("3. Clinical Features", """* **Maxilla:** deficient premaxillary area; the **middle third of the face looks retracted** *(TOM p150, DMR p844)*.
* **Mandible, true type:** uncommon; severe retrusion of the chin, **steep mandibular angle** and **deficient chin button** *(TOM p150, DMR p844)*.
* **Teeth:** not enough room, abnormal alignment and occlusion *(TOM p150, DMR p844)*.
* **Infant:** difficulty in feeding, special nipples may be needed; the tongue is forced back into the oropharynx and blocks the air passage *(TOM p150)*."""),
        _sec("4. Management", """* **Orthognathic surgery**, followed by an orthodontic appliance *(TOM p150, DMR p844)*.
* **Small maxilla:** align the teeth, then move and elongate the maxilla so that **3 to 4 mm** of the upper central incisors show on smiling *(TOM p150)*.
* **Small mandible:** surgical advancement of the mandible and chin according to the degree of deformity *(TOM p150)*."""),
    ], [
        _cmp("Apparent versus True Micrognathia (TOM p149, DMR p844)", "Point|Apparent|True", "Size of jaw|Normal|Small", "Reason|Position or relation|Congenital or acquired defect", "Example|Steep mandibular angle|Ankylosis of the TMJ"),
        _cmp("Micrognathia versus Macrognathia (TOM p150, DMR p844-846)", "Point|Micrognathia|Macrognathia", "Chin button|Deficient|Prominent", "Skeletal class|Class II|Class III", "Typical cause|Ankylosis, Pierre Robin|Acromegaly, pituitary gigantism", "Surgery|Advancement|Resection, osteotomy"),
    ], "Three profiles: normal, micrognathia with a retruded chin, macrognathia with a prominent chin, and the tongue blocking the airway in the small jaw.", [
        "Define micrognathia.|A severely deficient jaw, most commonly the mandible [TOM p149]",
        "Two main types?|Apparent and true [TOM p149, DMR p844]",
        "What is apparent micrognathia?|Illusion of a small jaw from its abnormal position [TOM p149, DMR p844]",
        "Two types of true micrognathia?|Congenital and acquired [TOM p149, DMR p844]",
        "Main cause of the acquired type?|Ankylosis of the TMJ [TOM p149, DMR p844]",
        "How can forceps delivery cause it?|It bruises the TMJ and the mandible does not develop [TOM p149]",
        "Triad of Pierre Robin syndrome?|Cleft palate, micrognathia and glossoptosis [TOM p149, DMR p844]",
        "Which habit may cause maxillary micrognathia?|Mouth breathing [TOM p149]",
        "Two trisomies with micrognathia?|Trisomy 13 and trisomy 18 [TOM p150]",
        "Look of maxillary micrognathia?|Middle third of the face appears retracted [TOM p150]",
        "Three signs of true mandibular micrognathia?|Retruded chin, steep mandibular angle and deficient chin button [TOM p150]",
        "Why is breathing difficult?|The tongue is forced back into the oropharynx [TOM p150]",
        "Main treatment?|Orthognathic surgery followed by orthodontics [TOM p150]",
        "How much upper incisor should show on smiling after correction?|3 to 4 mm [TOM p150]",
        "Skeletal class on the cephalogram?|Class II [DMR p844]"
    ]),

    _topic("macrognathia", "Macrognathia", _SHORT, [
        "Abnormally large jaws; megagnathia (TOM p150, DMR p844).",
        "Pituitary gigantism, Paget's disease, acromegaly (TOM p150, DMR p844).",
        "Prognathism with a prominent chin button (TOM p150, DMR p846).",
        "Long maxilla gives a gummy smile (TOM p150, DMR p846).",
        "Treatment: osteotomy, then orthodontics (TOM p150, DMR p846)."
    ], "A jaw that grows in an adult is acromegaly until proved otherwise: ask about rings and shoes (extra). The books list acromegaly as a cause (TOM p150).", [
        _lq([("S", "(a) Macrognathia; (b) Mandibular prognathism."),
             ("B", "(1) Define macrognathia; (2) Synonym; (3) Three causes; (4) Gummy smile; (5) Treatment.")],
            [("Macrognathia", "It refers to the condition of abnormally large jaws.", "TOM p150"),
             ("Macrognathia (DMR)", "This refers to a condition of abnormally large jaws.", "DMR p844")]),
        _sec("2. Etiology", """* **Pituitary gigantism:** the entire skeleton is enlarged *(TOM p150, DMR p844)*.
* **Paget's disease:** overgrowth of the cranium and maxilla *(TOM p150, DMR p844)*.
* **Acromegaly:** progressive enlargement of the mandible from hyperpituitarism in adults *(TOM p150, DMR p844)*.
* **Hereditary** and **leontiasis ossea** *(DMR p844)*."""),
        _sec("3. Clinical Features", """* **Prognathism** is common. Reasons: disparity in size of the jaws; maxilla placed posteriorly in relation to the cranium *(TOM p150, DMR p846)*; excessive condylar growth and anterior position of the glenoid fossa *(DMR p846)*.
* **Mandible:** larger than normal, body length increased *(TOM p150, DMR p846)*.
* **Ramus:** large, forming a **less steep** angle with the body in TOM *(p150)*; a **steep** angle in DMR *(p846)*.
* **Chin button** prominent *(TOM p150, DMR p846)*.
* **Gummy smile:** when the maxilla is too long *(TOM p150, DMR p846)*.
* **Cephalogram:** skeletal Class III *(DMR p845)*."""),
        _sec("4. Management", """**Osteotomy:** resection of a portion of the mandible to decrease its length, followed by orthodontic treatment *(TOM p150, DMR p846)*."""),
    ], [
        _cmp("Angle of the Ramus in the Two Books (TOM p150, DMR p846)", "Book|Statement", "TOM|Large ramus which forms a less steep angle with the body", "DMR|Ramus forms a steep angle with the body"),
        _cmp("Three Diseases with Large Jaws (TOM p150)", "Disease|What grows", "Pituitary gigantism|Whole skeleton", "Paget's disease|Cranium and maxilla", "Acromegaly|Mandible, in an adult"),
    ], "Profile with a long mandible, prominent chin button and Class III incisors, and the segment removed in osteotomy.", [
        "Define macrognathia.|Abnormally large jaws [TOM p150, DMR p844]",
        "Another name?|Megagnathia [TOM p150, DMR p844]",
        "Which jaw is most often affected?|The mandible [TOM p150]",
        "Three causes?|Pituitary gigantism, Paget's disease and acromegaly [TOM p150]",
        "What grows in Paget's disease?|Cranium and maxilla [TOM p150]",
        "What is acromegaly?|Hyperpituitarism in adults with progressive enlargement of the mandible [TOM p150]",
        "Which extra cause does DMR list?|Leontiasis ossea [DMR p844]",
        "Two reasons for mandibular prognathism besides jaw size?|Posterior position of the maxilla and anterior position of the glenoid fossa [TOM p150, DMR p846]",
        "Describe the chin.|Prominent chin button [TOM p150, DMR p846]",
        "What is a gummy smile due to?|An upper jaw that is too long [TOM p150]",
        "Skeletal class?|Class III [DMR p845]",
        "Treatment?|Osteotomy with resection of a part of the mandible, then orthodontics [TOM p150, DMR p846]",
        "How do the books differ on the ramus?|Less steep angle in TOM, steep angle in DMR [TOM p150, DMR p846]"
    ]),

    _topic("facial_clefts", "Facial Clefts (Oral Fissures): Origin, Features and Radiology", _LONG, [
        "Failure of fusion of the developmental processes of the face (DMR p846).",
        "Cleft lip: medial nasal and maxillary processes fail to fuse (DMR p847).",
        "Cleft palate: lateral palatal shelves fail to fuse (DMR p847).",
        "Cleft lip with or without palate: males more. Cleft palate alone: females more (DMR p847).",
        "Film: vertical radiolucent defect, missing lateral incisor, supernumerary teeth (DMR p848)."
    ], "Look at the uvula. A bifid uvula may be the only sign of a submucous cleft (DMR p847).", [
        _lq([("L", "Classify facial clefts. Describe the development, clinical and radiographic features of cleft lip and palate."),
             ("S", "(a) Radiographic features of cleft palate; (b) Submucous cleft; (c) Causes of cleft lip and palate."),
             ("B", "(1) Define facial cleft; (2) Four oral fissures; (3) Van der Woude syndrome; (4) Dental anomalies in a cleft; (5) Sex distribution.")],
            [("Facial clefts", "A failure of fusion of the developmental process of the face during fetal development may result in a variety of facial clefts.", "DMR p846")]),
        _sec("2. Types and Development", """*(DMR p846-847)*
* **Oral fissures:** cleft lip, double lip, cleft palate, mandibular clefts. Cleft of the **lower lip** is very rare.
* **Cleft lip with or without cleft palate (CL/P)** and **cleft palate (CP)** are two different conditions with different etiologies.

| Cleft | What fails to fuse | Range |
| :--- | :--- | :--- |
| **Cleft lip** | Medial nasal process and maxillary process | Unilateral cleft lip to bilateral complete cleft of lip, alveolus, hard and soft palate |
| **Cleft palate** | Lateral palatal shelves | Bifid uvula to complete cleft of hard and soft palate |

### Etiology *(DMR p847)*
Not completely understood.
* **Syndromes:** velocardiofacial (del 22q.11: cleft palate, facial and cardiac abnormalities); **Van der Woude** (cleft lip or palate with lip pits).
* **Nutrition:** prenatal **folate** deficiency.
* Teratogens, stress, defects of vascular supply.
* **Mechanical interference** with closure: cleft palate in Pierre Robin syndrome."""),
        _sec("3. Clinical Features", """*(DMR p847-848)*
* **Sex:** CL/P more in males, CP more in females.
* **Cleft lip:** from a notch in the upper lip to extension into the nostril with a deformed ala of the nose. As severity increases, the alveolar process and palate are included. **Bilateral** cleft lip goes with cleft palate more often.
* **Cleft palate, least form:** **submucous cleft**; the palate looks intact, but there is a bifid uvula or a notch in the posterior border of the hard palate.
* **Most severe:** complete cleft of the hard and soft palate, through the alveolus at the **lateral incisor** on one or both sides.
* **Teeth:** missing, hypoplastic and supernumerary teeth near the cleft.
* **Function:** speech and swallowing are disturbed; **ear infections** from abnormal anatomy of the Eustachian tube."""),
        _sec("4. Radiographic Features and Management", """*(DMR p846-848)*
* **Well-defined vertical radiolucent defect** in the alveolar bone; it may extend to the floor of the nasal cavity.
* Absent maxillary lateral incisor, supernumerary, malformed and poorly placed teeth.
* Delayed development of teeth and more hypodontia in both arches.
* **Repaired cleft:** no clear defect, only a **vertically short alveolar process**.
* **CT:** defect in the hard or soft palate; the nasal septum may be deviated and the sinus mucosa thickened *(DMR p846)*.
* **Bilateral cleft, cephalogram:** narrow maxillary arch and malposed premaxilla; the collapsed upper lip gives a relative Class III look *(DMR p847)*.

**Management:** under the guidance of the **Cleft Palate Team** *(DMR p848)*. The surgical steps are in the cleft lip and cleft palate topics of the lip and palate chapters."""),
    ], [
        _cmp("Cleft Lip with or without Palate versus Cleft Palate Alone (DMR p847)", "Point|CL/P|CP", "Failure of fusion|Medial nasal with maxillary process|Lateral palatal shelves", "Sex|Males|Females", "Least form|Notch in the upper lip|Submucous cleft, bifid uvula"),
        _cmp("Unrepaired versus Repaired Cleft on the Film (DMR p848)", "Point|Unrepaired|Repaired", "Alveolar bone|Well-defined vertical defect|No clear defect", "Clue|Missing lateral incisor|Vertically short alveolar process"),
    ], "Palate from below with a unilateral cleft through the lateral incisor region, and the film showing a vertical dark defect with a missing lateral incisor.", [
        "Define facial cleft.|Failure of fusion of the developmental processes of the face during fetal life [DMR p846]",
        "Name four oral fissures.|Cleft lip, double lip, cleft palate and mandibular clefts [DMR p846]",
        "Which processes fail to fuse in cleft lip?|Medial nasal process and maxillary process [DMR p847]",
        "What fails to fuse in cleft palate?|The lateral palatal shelves [DMR p847]",
        "Which cleft is very rare?|Cleft of the lower lip [DMR p847]",
        "Sex distribution?|Cleft lip with or without palate in males, cleft palate alone in females [DMR p847]",
        "What is Van der Woude syndrome?|Cleft lip or palate with lip pits [DMR p847]",
        "Which vitamin deficiency is linked with clefts?|Prenatal folate deficiency [DMR p847]",
        "Mechanism of cleft in Pierre Robin syndrome?|Mechanical interference with closure of the embryonic processes [DMR p847]",
        "What is a submucous cleft?|Palate looks intact except for a bifid uvula or a notch in the hard palate [DMR p847]",
        "Through which tooth region does the alveolar cleft pass?|The lateral incisor [DMR p847]",
        "Why are ear infections common?|Abnormal anatomy of the Eustachian tube [DMR p848]",
        "Radiographic picture of a cleft?|Well-defined vertical radiolucent defect in the alveolar bone [DMR p848]",
        "How does a repaired cleft look?|Vertically short alveolar process at the site [DMR p848]",
        "Who should guide the treatment?|The Cleft Palate Team [DMR p848]"
    ]),

    _topic("hemihypertrophy", "Facial Hemihypertrophy (Hemihyperplasia, Friedreich's Disease)", _LONG, [
        "Enlargement of half of the face, by hyperplasia rather than hypertrophy (TOM p150, DMR p848).",
        "Synonyms: Friedreich's disease, hemihyperplasia (TOM p150, DMR p848).",
        "Teeth on that side: large crowns and roots, early eruption, early loss of primary teeth (TOM p151, DMR p848).",
        "One half of the tongue is large; cheek mucosa hangs in velvety folds (TOM p151, DMR p848).",
        "Beckwith-Wiedemann syndrome brings Wilms' tumor (DMR p848)."
    ], "Look at the teeth. Large teeth and early eruption separate it from condylar hyperplasia (DMR p849).", [
        _lq([("L", "Describe facial hemihypertrophy under etiology, clinical features, oral manifestations, radiology, differential diagnosis and management."),
             ("S", "(a) Dentition in facial hemihypertrophy; (b) Hemihypertrophy versus condylar hyperplasia; (c) Terminology of hemihyperplasia."),
             ("B", "(1) Synonyms; (2) Two associated syndromes; (3) Simple and complex hemihyperplasia; (4) Tongue changes; (5) Treatment.")],
            [("Facial hemihypertrophy", "This is a condition in which half of the face- the maxilla alone, the maxilla and the mandible, or half of the face with other parts of the body grow to unusual proportions.", "DMR p848"),
             ("Nature of the change", "It represents the hyperplasia of the tissue rather than hypertrophy of the tissue.", "TOM p150")]),
        _sec("2. Etiology and Terminology", """### Etiology
* Cause unknown *(DMR p848)*. Suggested *(TOM p150)*: **endocrine** dysfunction; **genetic** (incomplete twinning, chromosomal abnormality, altered intrauterine development); **vascular** and lymphatic abnormality; **neurogenic** malformation.
* May go with **Beckwith-Wiedemann** syndrome *(DMR p848)*, **Proteus** and **Klippel-Trenaunay-Weber** syndromes *(TOM p151)*.

### Terminology *(TOM p150-151)*

| Term | Extent |
| :--- | :--- |
| **Complex hemihyperplasia** | One whole side of the body |
| **Simple hemihyperplasia** | One limb only |
| **Hemifacial hyperplasia** | One side of the face |"""),
        _sec("3. Clinical Features", """* **Onset:** vague, in childhood, adolescence or early adult life, yet enlargement of half of the head is also said to be present since birth *(TOM p151)*; begins at birth and continues through the growing years *(DMR p848)*. The large side grows in proportion to the other side *(TOM p151)*.
* **Sex:** females more *(TOM p151)*; equal *(DMR p848)*.
* **Side:** right more *(TOM p151)*.
* **Parts:** eyelids, cheeks, lips, facial bones, tongue, ears, tonsils *(TOM p151)*.
* **Symptoms:** occasional vague pain in the muscles *(TOM p151)*.
* **Skin:** pigmentation, hypertrichosis, telangiectasia, hemangioma *(TOM p151)*.
* **Associated:** mental deficiency, skin abnormalities, compensatory scoliosis *(TOM p151, DMR p848)*; hemi-megalencephaly *(TOM p151)*; genitourinary anomalies, **Wilms' tumor**, adrenocortical tumor, hepatoblastoma *(DMR p848)*."""),
        _sec("4. Oral Manifestations", """* **Teeth, three changes** *(TOM p151, DMR p848)*: large **crown and root**; **faster development** and early eruption on the affected side; **early shedding** of primary teeth.
* **Bone** of the maxilla or mandible is enlarged *(TOM p151)*.
* **Tongue:** unilateral enlargement with bizarre enlargement of the papillae *(TOM p151)*.
* **Buccal mucosa:** velvety, may hang in soft pendulous folds *(TOM p151, DMR p848)*."""),
        _sec("5. Radiographic Features and Differential Diagnosis", """* Enlarged **mandible, maxilla, zygoma, frontal and temporal bones** of that side *(TOM p151, DMR p848)*.
* **Alveolar process** enlarged in some cases *(TOM p151, DMR p849)*.
* **Mandibular canal** increased *(TOM p151)*; it may lie extremely low *(DMR p849)*.
* Crowns of the teeth enlarged *(TOM p151)*.

### Differential Diagnosis *(DMR p849-850)*

| Condition | Difference |
| :--- | :--- |
| **Hemifacial hypoplasia of the other side** | The small side is the abnormal one |
| **Arteriovenous aneurysm, hemangioma, congenital lymphedema** | Soft tissue or vascular swelling |
| **Severe condylar hyperplasia** | No large teeth and no rapid eruption |
| **Monostotic fibrous dysplasia, segmental odontomaxillary dysplasia** | Characteristic change in the alveolar bone pattern |"""),
        _sec("6. Management", """**Cosmetic repair** *(TOM p151, DMR p850)*: soft tissue debulking, face lift and orthognathic surgery *(TOM p151)*."""),
    ], [
        _cmp("Facial Hemihypertrophy versus Hemiatrophy (TOM p150-153, DMR p848-850)", "Point|Hemihypertrophy|Hemiatrophy", "Eponym|Friedreich's disease|Parry-Romberg syndrome", "Side|Right|Left", "Course|Grows with the patient|Wastes for 3 to 5 years, then stops", "Teeth|Large, early|Delayed, wasted roots", "Mark|Velvety pendulous cheek|Coup de sabre"),
        _cmp("Where the Books Differ (TOM p151, DMR p848)", "Point|TOM|DMR", "Sex|Females more|Equal", "Onset|Vague, childhood to early adult life|Begins at birth", "Syndromes|Proteus, Klippel-Trenaunay-Weber|Beckwith-Wiedemann"),
    ], "Face with one large half: large ear, cheek and lip, half of the tongue enlarged, and larger, earlier teeth on that side.", [
        "Define facial hemihypertrophy.|Half of the face, with or without other parts of the body, grows to unusual proportions [DMR p848]",
        "Two synonyms?|Friedreich's disease and hemihyperplasia [TOM p150]",
        "Is it hypertrophy or hyperplasia?|Hyperplasia of the tissue [TOM p150]",
        "What is complex hemihyperplasia?|One whole side of the body is affected [TOM p150]",
        "What is simple hemihyperplasia?|Limited to one limb [TOM p150]",
        "Which side is more affected?|The right [TOM p151]",
        "Three changes in the dentition?|Large crowns and roots, rapid development with early eruption, and early shedding of primary teeth [TOM p151, DMR p848]",
        "Look of the buccal mucosa?|Velvety, hanging in soft pendulous folds [TOM p151, DMR p848]",
        "Changes in the tongue?|Unilateral enlargement with bizarre enlargement of papillae [TOM p151]",
        "Syndrome with Wilms' tumor?|Beckwith-Wiedemann syndrome [DMR p848]",
        "Two syndromes in TOM?|Proteus and Klippel-Trenaunay-Weber [TOM p151]",
        "What is hemi-megalencephaly?|Enlargement of one cerebral hemisphere with ventricular dilatation on the same side [TOM p151]",
        "How is condylar hyperplasia different?|No enlarged teeth and no rapid eruption [DMR p849]",
        "What happens to the mandibular canal?|It is increased on the affected side [TOM p151]",
        "Treatment?|Cosmetic repair: debulking, face lift and orthognathic surgery [TOM p151]"
    ]),

    _topic("hemiatrophy", "Facial Hemiatrophy (Parry-Romberg Syndrome)", _LONG, [
        "Slowly progressive wasting of the soft tissues of half of the face (TOM p151, DMR p850).",
        "Starts in the first or second decade, usually on the left (TOM p152, DMR p850).",
        "Progresses for 3 to 5 years and then stops (TOM p152, DMR p850).",
        "Coup de sabre: line like a large linear scar (TOM p152).",
        "Surgery waits until the disease has burned out (TOM p153)."
    ], "Do not operate on a moving target. Augment only after the wasting has stopped (TOM p153).", [
        _lq([("L", "Enumerate the developmental disturbances of the jaws. Write in detail about facial hemiatrophy (TB)."),
             ("S", "(a) Coup de sabre; (b) Oral manifestations of hemifacial atrophy; (c) Differential diagnosis of facial hemiatrophy."),
             ("B", "(1) Synonyms; (2) Neurological features; (3) Four suggested causes; (4) Age and side; (5) When to operate.")],
            [("Facial hemiatrophy", "Parry-Romberg syndrome is a rare disorder characterized by slowly progressive wasting (atrophy) of the soft tissues of half of the face (hemifacial atrophy).", "TOM p151"),
             ("Coup de sabre", "Some patients may show sharp line of demarcation resembling large linear scar between normal and abnormal skin.", "TOM p152")]),
        _sec("2. Names and Etiopathogenesis", """* **Synonyms:** Parry-Romberg syndrome, Romberg hemifacial atrophy, hemifacial microstomia, progressive facial hemiatrophy *(TOM p151, DMR p850)*. Described by **Parry in 1825** and well documented by **Romberg in 1846** *(TOM p151)*.
* Wasting involves skin, cartilage, connective tissue, muscle and bone *(TOM p151)*.

### Suggested Causes *(TOM p151-152)*
1. **Idiopathic,** sporadic: most cases.
2. **Familial** occurrence in some studies.
3. **Localized scleroderma:** constriction of tissue.
4. **Malfunction of the cervical sympathetic system:** neurotrophic change.
5. **Trigeminal neuralgia,** peripheral.
6. **Loss of adipose tissue.**"""),
        _sec("3. Clinical Features", """* **Onset:** first or second decade, normal at birth; rarely apparent at birth *(TOM p152)*.
* **First sign:** a **white line, furrow or mark** on one side of the face or brow near the midline *(TOM p152, DMR p850)*. First changes lie over the maxilla between the nose and the upper corner of the lip, then spread to the angle of the mouth, eye, brow, ear and neck *(DMR p850)*.
* **Side:** usually the **left** *(TOM p152, DMR p850)*.
* **Course:** 3 to 5 years, then ceases *(TOM p152, DMR p850)*.
* **Coup de sabre:** sharp line like a large linear scar *(TOM p152)*.
* **Skin:** dark, or white patches (vitiligo); hollow cheek; eye sunken in the orbit *(TOM p152, DMR p850)*. Skeletal look when the disease is not limited *(TOM p152)*.
* **Hair:** graying, bald patches, loss of eyelashes and of the middle part of the eyebrow *(TOM p152, DMR p850)*.
* **Nerves:** severe headache, migraine with visual disturbance, nausea and vomiting; facial pain of trigeminal neuralgia; **contralateral Jacksonian epilepsy** *(TOM p152, DMR p850)*.
* **Skull:** base underdeveloped. A small malar bone makes the face flat; an absent one leaves a depression below the orbit *(TOM p152, DMR p850)*.
* **Ear:** aplasia or hypoplasia of the external ear, canal missing *(TOM p152)*."""),
        _sec("4. Oral and Radiographic Features", """### Oral
* Atrophy of half of the **upper lip and tongue** *(TOM p152, DMR p850)*.
* **Teeth:** delayed eruption or wasted roots, malocclusion *(TOM p152, DMR p850)*.
* **Jaw deviates to the affected side** on opening; ramus short, delayed development of the angle, short body *(TOM p152)*.
* **Unilateral posterior open bite** *(TOM p152)*.

### Radiographic *(TOM p152-153, DMR p850)*
Reduced size of the bone on the affected side: condyle, coronoid process, body and ramus. The affected side is smaller in all dimensions."""),
        _sec("5. Differential Diagnosis", """| Condition | Difference |
| :--- | :--- |
| **Mandibulofacial dysostosis** | Hereditary pattern, cleft palate *(TOM p153, DMR p850)* |
| **Hemifacial microsomia** (printed microstomia) | Congenital, not progressive *(TOM p153)* |
| **Goldenhar syndrome** | Congenital, not progressive *(TOM p153)* |
| **Post-traumatic atrophy** | History *(TOM p153)* |
| **Partial lipodystrophy** | Usually bilateral *(TOM p153)* |"""),
        _sec("6. Management", """* **Surgical reconstruction:** augmentation of the affected area, deferred until the disease is **burned out** *(TOM p153)*.
* **Orthodontic treatment** for malocclusion *(TOM p153, DMR p850)*, with plastic surgery *(DMR p850)*.
* **Others:** injection of silicones and bovine collagen, inorganic implants, autologous tissue transfer *(TOM p153)*."""),
    ], [
        _cmp("Hemiatrophy versus Hemifacial Microsomia (TOM p152-153, DMR p850-853)", "Point|Hemiatrophy|Hemifacial microsomia", "Time|First or second decade|Apparent at birth", "Course|Progressive for 3 to 5 years|Congenital growth failure", "Side|Left|Right", "Ears|Normal in the DMR comparison; aplasia mentioned in TOM|Microtia"),
    ], "Face with one wasted half: line near the midline, hollow cheek, sunken eye, thin half lip, and a short ramus on that side.", [
        "Define facial hemiatrophy.|Slowly progressive wasting of the soft tissues of half of the face [TOM p151, DMR p850]",
        "Eponym?|Parry-Romberg syndrome [TOM p151]",
        "Who described it and when?|Parry in 1825 and Romberg in 1846 [TOM p151]",
        "Which connective tissue disease is linked?|Localized scleroderma [TOM p151]",
        "Which nervous system is blamed?|The cervical sympathetic system [TOM p151]",
        "Age of onset?|First or second decade [TOM p152, DMR p850]",
        "Which side?|Usually the left [TOM p152, DMR p850]",
        "First sign?|White line or furrow near the midline of the face or brow [TOM p152, DMR p850]",
        "What is coup de sabre?|Sharp line like a large linear scar between normal and abnormal skin [TOM p152]",
        "For how long does it progress?|3 to 5 years [TOM p152, DMR p850]",
        "Which epilepsy may occur?|Contralateral Jacksonian epilepsy [TOM p152]",
        "Oral changes?|Atrophy of half of the upper lip and tongue, delayed eruption, wasted roots [TOM p152, DMR p850]",
        "Which bite may develop?|Unilateral posterior open bite [TOM p152]",
        "How does partial lipodystrophy differ?|It is usually bilateral [TOM p153]",
        "When is surgery done?|After the disease has burned out [TOM p153]",
        "Name three augmentation materials.|Silicones, bovine collagen and autologous tissue [TOM p153]"
    ]),

    _topic("hemifacial_microsomia", "Hemifacial Microsomia and Goldenhar Syndrome", _LONG, [
        "Second most common developmental craniofacial anomaly after cleft lip and palate (DMR p850).",
        "Abnormal development of the first and second facial arches (DMR p850-851).",
        "Usually unilateral; males and right side more; seen at birth (DMR p851).",
        "Microtia, missing condyle or ramus, chin and midline toward the affected side (DMR p851).",
        "Goldenhar: with vertebral abnormalities and epibulbar dermoids (DMR p851)."
    ], "Small jaw plus small ear at birth means microsomia. A small jaw with a normal ear that came later does not (DMR p853).", [
        _lq([("L", "Describe hemifacial microsomia under etiology, clinical features, radiology, differential diagnosis and management."),
             ("S", "(a) Goldenhar syndrome; (b) Radiographic features of hemifacial microsomia."),
             ("B", "(1) Synonyms of hemifacial microsomia; (2) Arches involved; (3) What is microtia; (4) Cranial nerves involved; (5) Boering's arthrosis.")],
            [("Hemifacial microsomia", "HFM is the second most common developmental craniofacial anomaly after CL/P.", "DMR p850"),
             ("Goldenhar syndrome", "Cases with vertebral abnormalities and epibulbular dermoids have been considered to form a separate category within this condition called Goldenhar syndrome oculoauricular vertebral dysplasia.", "DMR p851")]),
        _sec("2. Names and Etiology", """* **Synonyms:** hemifacial hypoplasia, craniofacial microsomia, lateral facial dysplasia, Goldenhar syndrome, oculo-auricular vertebral dysplasia *(DMR p850)*.
* **Defect:** reduced growth of half of the face from abnormal development of the **first and second facial arches** *(DMR p850-851)*.
* Usually unilateral, occasionally both sides (craniofacial microsomia). Most cases arise spontaneously; familial cases are reported *(DMR p851)*.
* **Structures that may be small or absent:** mandible, maxilla, zygoma, external and middle ear, hyoid bone, parotid gland, **fifth and seventh cranial nerves**, muscles and other soft tissues *(DMR p851)*."""),
        _sec("3. Clinical Features", """*(DMR p851)*
* **Male** and **right side** predominance; usually apparent **at birth**.
* Progressive failure of the affected side to grow gives a small half of the face.
* **Microtia:** aplasia or hypoplasia of the external ear; the canal may be missing.
* The skull may be small. The **midsagittal plane of the face curves toward the affected side**.
* Malocclusion on the affected side.
* Also: canted occlusal plane, flattened mandibular body on the other side, limited protrusive and lateral movements *(DMR p852)*.
* **Goldenhar variant:** the orbit may be altered in size and height; anophthalmia is the severest form *(DMR p852)*."""),
        _sec("4. Radiographic Features", """*(DMR p851)*
* Bones on the affected side are small. The **mandible** is the most severely affected: no condyle, coronoid or ramus in some cases, and a small body.
* Fewer or smaller teeth on that side.
* **CT:** small muscles of mastication and facial expression; hypoplasia or atresia of the auditory canal and ossicles; **abnormal course of the facial nerve** in the temporal bone."""),
        _sec("5. Differential Diagnosis and Management", """### Differential Diagnosis *(DMR p853)*

| Condition | Difference |
| :--- | :--- |
| **Fracture at birth, juvenile arthrosis (Boering's arthrosis)** | Similar look but no ear changes |
| **Radiation therapy in childhood** | History of radiation to the face |
| **Progressive hemifacial atrophy** | Not present at birth, becomes more severe, ears normal |

### Management *(DMR p853)*
Orthognathic surgery, orthodontics, plastic surgery and maxillofacial prosthesis."""),
    ], [
        _cmp("Hemifacial Microsomia versus Treacher Collins Syndrome (DMR p850-859)", "Point|Hemifacial microsomia|Treacher Collins", "Sides|Usually one|Both", "Inheritance|Mostly spontaneous|Autosomal dominant", "Eyes|Epibulbar dermoid in Goldenhar|Downward slant, coloboma (TOM p156)"),
    ], "Front view with one small side: microtia, short or absent ramus, chin and midline curved toward the small side.", [
        "Define hemifacial microsomia.|Reduced growth of half of the face from abnormal development of the first and second facial arches [DMR p850-851]",
        "How common is it?|Second most common craniofacial anomaly after cleft lip and palate [DMR p850]",
        "Two synonyms?|Craniofacial microsomia and lateral facial dysplasia [DMR p850]",
        "Which arches are involved?|First and second [DMR p851]",
        "Which cranial nerves may be small?|Fifth and seventh [DMR p851]",
        "Sex and side?|Males, right side [DMR p851]",
        "When is it seen?|At birth [DMR p851]",
        "What is microtia?|Aplasia or hypoplasia of the external ear [DMR p851]",
        "To which side does the midline curve?|Toward the affected side [DMR p851]",
        "Which bone is most severely affected?|The mandible [DMR p851]",
        "What makes it Goldenhar syndrome?|Vertebral abnormalities and epibulbar dermoids [DMR p851]",
        "What does CT of the temporal bone show?|Abnormal course of the facial nerve [DMR p851]",
        "How does Boering's arthrosis differ?|No ear changes [DMR p853]",
        "How does Parry-Romberg syndrome differ?|Not present at birth, gets worse, ears normal [DMR p853]",
        "Management?|Orthognathic surgery, orthodontics, plastic surgery and maxillofacial prosthesis [DMR p853]"
    ]),

    _topic("hemimaxillofacial_dysplasia", "Hemi-maxillofacial Dysplasia (Segmental Odontomaxillary Dysplasia)", _SHORT, [
        "Unknown cause; affects the posterior alveolar process of one side of the maxilla (DMR p853).",
        "Painless unilateral enlargement of the maxilla in a young patient (TOM p153).",
        "Missing premolars and fibrous hyperplasia of the gingiva (TOM p153, DMR p853).",
        "Thick, vertically oriented trabeculae; small sinus (TOM p153, DMR p853).",
        "Remains stable, unlike fibrous dysplasia (TOM p153, DMR p853)."
    ], "Vertical trabeculae plus missing premolars on one side of the maxilla: think of this before fibrous dysplasia (DMR p853).", [
        _lq([("S", "(a) Segmental odontomaxillary dysplasia; (b) Segmental odontomaxillary dysplasia versus fibrous dysplasia."),
             ("B", "(1) Define; (2) Becker's nevus; (3) Teeth that are missing; (4) Trabecular pattern; (5) Maxillary sinus.")],
            [("Segmental odontomaxillary dysplasia", "This is a developmental abnormality of unknown etiology that affects the posterior alveolar process of one side of the maxilla, including the teeth and attached gingiva.", "DMR p853")]),
        _sec("2. Clinical Features", """* **Age:** young patients *(TOM p153)*; detected in childhood *(DMR p853)*.
* **Painless unilateral enlargement** of the maxilla *(TOM p153)*; alveolar process, gingiva and teeth *(DMR p853)*.
* **Gingiva:** fibrous hyperplasia in most patients *(TOM p153)*.
* **Teeth:** maxillary premolars missing *(TOM p153, DMR p853)* or unerupted *(DMR p853)*; enamel defects of primary teeth *(TOM p153)*.
* **Becker's nevus:** hypertrichosis and hyperpigmentation *(TOM p153)*. Unilateral hypertrichosis and mild facial enlargement *(DMR p853)*.
* The condition **remains stable**; it is often mistaken for craniofacial fibrous dysplasia or hemifacial hyperplasia *(TOM p153)*."""),
        _sec("3. Radiographic Features", """* **Trabeculae:** thick, vertically oriented, granular look *(TOM p153)*; increased density of the alveolar process *(DMR p853)*.
* **Maxillary sinus:** small, as it does not pneumatize the alveolar process *(TOM p153, DMR p853)*.
* **Deciduous teeth:** large, splayed roots, enlarged pulp chambers, irregular root resorption *(DMR p853)*.
* Crowns of both dentitions may be enlarged; first and second permanent molars may erupt late *(DMR p853)*."""),
        _sec("4. Differential Diagnosis and Management", """| Condition | Difference *(DMR p853)* |
| :--- | :--- |
| **Segmental hemifacial hyperplasia** | No coarse vertical trabeculae |
| **Monostotic fibrous dysplasia** | Teeth usually not missing; keeps growing out of proportion |
| **Regional odontodysplasia** | Ghost teeth; no expansion and no change of bone pattern |

**Management:** orthodontic therapy in some; orthognathic surgery is rarely recommended *(TOM p153)*."""),
    ], [
        _cmp("Segmental Odontomaxillary Dysplasia versus Fibrous Dysplasia (DMR p853)", "Point|Segmental dysplasia|Monostotic fibrous dysplasia", "Teeth|Premolars missing|Usually not missing", "Growth|Stable (TOM p153)|Continues", "Trabeculae|Thick and vertical|Altered bone pattern"),
    ], "Posterior maxilla of both sides: normal side, and the affected side with vertical thick trabeculae, missing premolars, splayed deciduous roots and a small sinus.", [
        "Another name for hemi-maxillofacial dysplasia?|Segmental odontomaxillary dysplasia [TOM p153, DMR p853]",
        "Cause?|Unknown [TOM p153, DMR p853]",
        "Which region is affected?|Posterior alveolar process of one side of the maxilla [DMR p853]",
        "Main complaint?|Painless unilateral enlargement of the maxilla [TOM p153]",
        "Which teeth are missing?|Maxillary premolars [TOM p153, DMR p853]",
        "Gingival change?|Fibrous hyperplasia [TOM p153]",
        "What is Becker's nevus here?|Hypertrichosis with hyperpigmentation [TOM p153]",
        "Trabecular pattern?|Thick and vertically oriented [TOM p153, DMR p853]",
        "Why is the sinus small?|It does not pneumatize the alveolar process [DMR p853]",
        "Roots of the deciduous teeth?|Large and splayed, with irregular resorption [DMR p853]",
        "For which two conditions is it mistaken?|Craniofacial fibrous dysplasia and hemifacial hyperplasia [TOM p153]",
        "How does fibrous dysplasia differ?|Teeth are usually not missing and growth continues [DMR p853]",
        "How does regional odontodysplasia differ?|Ghost teeth without expansion or change of the bone pattern [DMR p853]",
        "Treatment?|Orthodontic therapy in some; orthognathic surgery is rarely recommended [TOM p153]"
    ]),

    _topic("cleidocranial", "Cleidocranial Dysplasia (Marie and Sainton Disease)", _LONG, [
        "Autosomal dominant defect of skull, clavicles and teeth (TOM p153, DMR p854).",
        "Gene: CBFA1 in TOM (p153); RUNX2 on chromosome 6 in DMR (p854).",
        "Shoulders can meet in the midline, as the clavicles are absent or small (TOM p153, DMR p854).",
        "Retained primary teeth, many unerupted supernumerary teeth (TOM p153-154, DMR p854).",
        "Skull: brachycephalic, open sutures and fontanelles, wormian bones (TOM p153, DMR p855)."
    ], "Pulling out the milk teeth will not bring the permanent teeth down (DMR p854).", [
        _lq([("L", "Describe cleidocranial dysplasia under etiology, clinical features, oral manifestations, radiology and management."),
             ("S", "(a) Cleidocranial dysplasia (TB); (b) Dental features of cleidocranial dysplasia; (c) Skull film in cleidocranial dysplasia."),
             ("B", "(1) Synonyms; (2) Gene defect; (3) Wormian bones; (4) Why shoulders meet; (5) Two conditions in the differential diagnosis.")],
            [("Cleidocranial dysostosis", "This is an autosomal dominant malformation syndrome affecting bones and teeth.", "DMR p854"),
             ("Wormian bones", "small, irregular bones in the sutures of the skull that are formed by secondary centers of ossification in the suture lines", "DMR p855")]),
        _sec("2. Names and Etiology", """* **Synonyms:** cleidocranial dysostosis, Marie and Sainton disease, craniocleido-dysostosis *(TOM p153, DMR p854)*.
* **Inheritance:** true dominant Mendelian character with incomplete penetration *(TOM p153)*; autosomal dominant *(DMR p854)*.
* **Gene:** defect in **CBFA 1** *(TOM p153)*; mutation of **RUNX2 on chromosome 6** *(DMR p854)*. *CBFA1 is the older name of RUNX2 (extra).*"""),
        _sec("3. Clinical Features", """* **Sex:** equal *(TOM p153, DMR p854)*. Short stature *(DMR p854)*.
* **Clavicles:** absent or small; the shoulders are unusually mobile and can be brought forward until they **meet in the midline** *(TOM p153, DMR p854)*.
* **Head:** **brachycephalic**, short from front to back and wide *(TOM p153, DMR p854)*. The face looks small, with frontal and parietal bossing *(DMR p854)*.
* **Skull:** fontanelles stay open or close late; open sutures; **wormian bones**. The sagittal suture is sunken, giving a flat look *(TOM p153)*.
* **Face:** lacrimal and zygomatic bones underdeveloped *(TOM p153)*; hypertelorism *(DMR p854)*; nasal bridge depressed with a broad base *(TOM p153, DMR p854)*."""),
        _sec("4. Oral Manifestations", """* **Maxilla** and paranasal sinuses underdeveloped; the mandible is usually normal, so there is an appearance of **prognathism** *(TOM p153, DMR p854-856)*.
* **Teeth:** prolonged retention of the primary dentition and delayed eruption of the permanent *(TOM p153, DMR p854)*.
* **Unerupted teeth:** most in the mandibular premolar and incisor area *(TOM p153)*; anterior maxilla and bicuspid region *(DMR p856)*.
* **Palate:** high, narrow, arched; cleft palate may be common *(TOM p153)*.
* **Enamel hypoplasia** with pitted crowns *(TOM p153)*.
* Little or no **cellular cementum** on erupted and unerupted teeth *(DMR p854)*."""),
        _sec("5. Radiographic Features", """* **Skull:** open sutures, wormian bones, wide cranium, late ossification of the fontanelles, frontal and occipital bossing, basilar invagination *(TOM p153, DMR p855)*. Very little formation of the frontal and parietal bones *(DMR p855)*.
* **Chest:** malformed or absent clavicles *(TOM p154, DMR p855)*. Long bones, vertebrae, pelvis, hands and feet may be affected *(DMR p855)*.
* **Jaws:** flattened mandibular angle, **pointed coronoid process** *(TOM p154)*; dense alveolar bone with coarse trabeculae over unerupted teeth *(DMR p856)*.
* **Teeth:** supernumerary teeth, usually anterior, with distorted roots; displaced unerupted teeth, oblique or horizontal; roots short and thin *(TOM p154)*. **Dentigerous cysts** sometimes *(DMR p856)*.
* Supernumerary teeth form about **four years later** than the normal teeth, so they may represent a **third dentition** *(DMR p856)*."""),
        _sec("6. Differential Diagnosis and Management", """* **Differential diagnosis:** Gardner's syndrome and pyknodysostosis *(DMR p856)*.
* **Skull and clavicle:** no treatment; the patient can live a normal life *(TOM p154)*.
* **Teeth:** extract supernumerary teeth, prosthetic replacement, orthodontic extrusion of unerupted teeth *(TOM p154)*; removal of unwanted teeth to improve the occlusion *(DMR p856)*."""),
    ], [
        _cmp("Cleidocranial Dysplasia versus Gardner's Syndrome (TOM p153-154, p162)", "Point|Cleidocranial dysplasia|Gardner's syndrome", "Supernumerary teeth|Yes|Yes", "Clavicles|Absent or small|Normal", "Jaw|Flattened angle|Osteoma at the angle", "Danger|None|Colonic polyps turn malignant"),
        _cmp("Where the Books Differ (TOM p153, DMR p854-856)", "Point|TOM|DMR", "Gene|CBFA1|RUNX2, chromosome 6", "Unerupted teeth|Mandibular premolar and incisor area|Anterior maxilla and bicuspid region"),
    ], "Three pictures: shoulders meeting in front, skull with open fontanelle and wormian bones, and a jaw with retained and many unerupted teeth.", [
        "Synonym of cleidocranial dysplasia?|Marie and Sainton disease [TOM p153, DMR p854]",
        "Inheritance?|Autosomal dominant [TOM p153, DMR p854]",
        "Which gene?|CBFA1 in TOM; RUNX2 on chromosome 6 in DMR [TOM p153, DMR p854]",
        "Three parts mainly affected?|Skull, clavicle and dentition [TOM p153]",
        "Why can the shoulders meet?|The clavicles are absent or small [TOM p153, DMR p854]",
        "Shape of the head?|Brachycephalic: short from front to back and wide [TOM p153, DMR p854]",
        "What are wormian bones?|Small irregular bones in the sutures from secondary centers of ossification [DMR p855]",
        "Why does the patient look prognathic?|The maxilla is small and the mandible normal [TOM p153]",
        "Main dental findings?|Retained primary teeth, delayed permanent teeth and many supernumerary teeth [TOM p153-154, DMR p854]",
        "Which tissue is missing on the roots?|Cellular cementum [DMR p854]",
        "Does extraction of primary teeth help eruption?|No [DMR p854]",
        "Shape of the coronoid process?|Pointed [TOM p154]",
        "What is the third dentition theory?|Supernumerary teeth form about four years later than the normal teeth [DMR p856]",
        "Which cyst may form?|Dentigerous cyst [DMR p856]",
        "Differential diagnosis?|Gardner's syndrome and pyknodysostosis [DMR p856]",
        "Treatment of the clavicle?|None is required [TOM p154]"
    ]),

    _topic("crouzon", "Craniofacial Dysostosis (Crouzon Syndrome)", _LONG, [
        "Autosomal dominant; premature closure of the cranial sutures (TOM p155, DMR p856).",
        "Fibroblast growth factor receptor II on chromosome 10 (DMR p856).",
        "Brachycephaly, hypertelorism, proptosis, parrot beak nose (TOM p155, DMR p856).",
        "Small maxilla with a high palate and relative prognathism (TOM p155, DMR p856).",
        "Film: beaten silver or beaten metal skull (TOM p155, DMR p856)."
    ], "Look at the hands. Same face with normal hands is Crouzon; with fused fingers it is Apert (DMR p856).", [
        _lq([("L", "Describe Crouzon syndrome under etiology, clinical features, oral manifestations, radiology and management."),
             ("S", "(a) Crouzon's syndrome (TB); (b) Beaten silver appearance; (c) Craniosynostosis."),
             ("B", "(1) Synonym; (2) Gene; (3) Parrot beak; (4) Triangular frontal defect; (5) Why blindness occurs.")],
            [("Crouzon syndrome", "This is an autosomal-dominant skeletal dysplasia, characterized by premature closure of the cranial sutures.", "DMR p856"),
             ("Craniosynostosis", "the fibrous joints between certain bones of the skull (cranial sutures) close prematurely (craniosynostosis)", "TOM p155")]),
        _sec("2. Etiology", """* **Autosomal dominant** in some; others have no family history *(TOM p155)*.
* Mutation of **fibroblast growth factor receptor II on chromosome 10**. Mutations at this site also cause other craniosynostosis syndromes with a similar face but with limb abnormalities *(DMR p856)*.
* The **coronal suture** usually closes first, then all sutures. Early fusion of the synchondroses and coronal suture gives the skull shape and face *(DMR p856)*.
* **Synonyms:** Crouzon's disease; syndromic or premature craniostenosis *(TOM p155, DMR p856)*."""),
        _sec("3. Clinical Features", """* **Age:** at birth or in infancy *(TOM p155)*.
* **Eyes:** proptosis from shallow orbits; hypertelorism *(TOM p155, DMR p856)*; divergent strabismus *(TOM p155)*. **Blindness** may follow raised intracranial pressure *(DMR p856)*.
* **Skull:** brachycephaly *(TOM p155, DMR p856)*, scaphocephaly (boat shape), trigonocephaly (triangle shape); **clover leaf skull** (Kleeblattschadel) in extreme cases *(TOM p155)*.
* **Forehead:** bulge in the midline over the nose with a ridge to the root of the nose, the **triangular frontal defect** *(TOM p155)*.
* **Nose:** prominent and pointed, **parrot beak** *(TOM p155, DMR p856)*. The anterior nasal spine is small and retruded *(DMR p856)*."""),
        _sec("4. Oral Manifestations", """* **Maxillary hypoplasia**, short arch, high palate *(TOM p155, DMR p856)*.
* Crossbite on one or both sides, open bite, crowding *(TOM p155)*; crowding *(DMR p856)*.
* **Shovel-shaped** maxillary incisors, cleft lip and palate *(TOM p155)*.
* Small antra *(TOM p155)*.
* **Prognathism:** the mandible is large compared with the maxilla *(TOM p155)*; it is **smaller than normal** and only appears prognathic *(DMR p856)*."""),
        _sec("5. Radiographic Features and Differential Diagnosis", """* **Earliest sign:** sclerosis and overlapping edges of the sutures; later the sutures are not detectable *(DMR p856)*.
* **Digital impressions** from raised intracranial pressure: **beaten silver** *(TOM p155)*, beaten metal *(DMR p856)* or copper beaten *(DMR p857)* appearance of thin cranial walls.
* Malformed calvarium, flattened mandibular angle, conical teeth, partial anodontia *(TOM p156)*.
* Maxillary hypoplasia with Class III malocclusion *(DMR p856)*.

**Differential diagnosis** *(DMR p856)*: nonsyndromic coronal craniosynostosis (no typical face); **Apert's syndrome** (anomalies of the extremities)."""),
        _sec("6. Management", """* Aim: normal growth of the brain by preventing raised intracranial pressure *(DMR p856)*.
* **Craniectomy** to release the pressure *(TOM p156)*.
* **Fronto-orbital advancement** for the eye defect *(TOM p156)*.
* **Midfacial advancement** for midfacial hypoplasia *(TOM p156)*."""),
    ], [
        _cmp("Crouzon versus Apert Syndrome (TOM p155-156, p163, DMR p856)", "Point|Crouzon|Apert", "Hands|Normal|Syndactyly of second, third and fourth digits", "Skull|Brachycephaly|Acrobrachycephaly, tower skull", "Skull film|Beaten silver|Beaten metal", "Malocclusion|Class III (DMR)|Class II (TOM)"),
        _cmp("Mandible in Crouzon Syndrome (TOM p155, DMR p856)", "Book|Statement", "TOM|Large as compared to the maxilla, so there is prognathism", "DMR|Smaller than normal but appears prognathic"),
    ], "Profile with proptosis, beaked nose and small maxilla, and a skull film with beaten silver markings.", [
        "Another name for craniofacial dysostosis?|Crouzon's disease or syndrome [TOM p155]",
        "Define it.|Autosomal dominant skeletal dysplasia with premature closure of the cranial sutures [DMR p856]",
        "Which gene?|Fibroblast growth factor receptor II on chromosome 10 [DMR p856]",
        "Which suture closes first?|The coronal suture [DMR p856]",
        "Why is there proptosis?|The orbits are shallow [TOM p155]",
        "What is scaphocephaly?|Boat-shaped head [TOM p155]",
        "What is trigonocephaly?|Triangle-shaped head [TOM p155]",
        "What is Kleeblattschadel?|Clover leaf skull [TOM p155]",
        "Which nose is typical?|Parrot beak [TOM p155]",
        "What is the triangular frontal defect?|Ridge from the bulging forehead to the root of the nose [TOM p155]",
        "Which incisors may be seen?|Shovel-shaped maxillary incisors [TOM p155]",
        "Cause of the beaten silver look?|Raised intracranial pressure from early closure of the sutures [TOM p155]",
        "Earliest radiographic sign?|Sclerosis and overlapping edges of the sutures [DMR p856]",
        "How is Apert's syndrome different?|It also has anomalies of the extremities [DMR p856]",
        "Three operations?|Craniectomy, fronto-orbital advancement and midfacial advancement [TOM p156]"
    ]),

    _topic("apert", "Apert Syndrome (Acrocephalosyndactyly)", _SHORT, [
        "Acrocephalosyndactyly: tower skull with fused digits (TOM p163).",
        "Syndactyly of the second, third and fourth digits of the hand (TOM p163).",
        "Middle third of the face undeveloped; hypertelorism and exophthalmos (TOM p163).",
        "Trapezoid lip, V-shaped maxilla, posterior cleft and bifid uvula (TOM p163).",
        "Skull like Crouzon, but the limbs are affected (DMR p856)."
    ], "Shake hands with the patient: the diagnosis is in the fingers (TOM p163).", [
        _lq([("S", "(a) Apert syndrome; (b) Crouzon versus Apert syndrome."),
             ("B", "(1) Synonym; (2) Digits fused; (3) Shape of the lip; (4) Skull film; (5) Palatal features.")],
            [("Syndactyly in Apert syndrome", "There is syndactyly (fusion of finger) of second, third and fourth digits of hand", "TOM p163"),
             ("Apert's syndrome", "The cranial features of Apert's Syndrome are quite similar to those of Crouzon's disease, but in addition to these are anomalies of the extremities", "DMR p856")]),
        _sec("2. Clinical Features", """*(TOM p163)*
* **Hands:** syndactyly of the second, third and fourth digits.
* **Skull:** acrobrachycephaly (tower skull); cloverleaf skull in some; ovoid, brachycephalic, often with a **horizontal supraorbital groove**.
* **Face:** middle third undeveloped; hypertelorism, exophthalmos, strabismus, steep forehead."""),
        _sec("3. Oral Features", """*(TOM p163)*
* High palatal vault and **V-shaped maxillary alveolar ridge**.
* **Trapezoid-shaped lip** when relaxed.
* Posterior palatal cleft and **bifid uvula**.
* Retarded eruption and malocclusion; **Class II**."""),
        _sec("4. Radiographic Features and Management", """* **Hand wrist film:** synostosis of the digits *(TOM p163)*.
* **Beaten metal** appearance from depressions of the inner surface of the cranial vault *(TOM p163)*; seen in both Crouzon's and Apert's syndromes *(DMR p857)*.
* **Cephalogram:** midface retrusion, extremely steep forehead, short cranium; hypertelorism, constricted maxilla *(DMR p858)*.
* **Management:** early surgical intervention, so that development is normal *(TOM p163)*."""),
    ], [
        _cmp("Signs that Point to Apert Syndrome (TOM p163)", "Site|Sign", "Hand|Fused second, third and fourth digits", "Skull|Tower shape, supraorbital groove", "Lip|Trapezoid", "Palate|High vault, bifid uvula"),
    ], "Hand with the second, third and fourth digits fused, tower skull in profile, and a trapezoid lip.", [
        "Synonym of Apert syndrome?|Acrocephalosyndactyly [TOM p163]",
        "Which digits are fused?|Second, third and fourth of the hand [TOM p163]",
        "What is syndactyly?|Fusion of fingers [TOM p163]",
        "Name of the tower skull?|Acrobrachycephaly [TOM p163]",
        "Which groove is seen on the skull?|A horizontal supraorbital groove [TOM p163]",
        "Which third of the face is undeveloped?|The middle third [TOM p163]",
        "Two eye signs?|Exophthalmos and strabismus [TOM p163]",
        "Shape of the relaxed lip?|Trapezoid [TOM p163]",
        "Shape of the maxillary ridge?|V-shaped [TOM p163]",
        "Uvula?|Bifid, with a posterior palatal cleft [TOM p163]",
        "Malocclusion in TOM?|Class II [TOM p163]",
        "Hand wrist film?|Synostosis of the digits [TOM p163]",
        "Skull film?|Beaten metal appearance [TOM p163, DMR p857]",
        "One point that separates it from Crouzon?|Anomalies of the extremities [DMR p856]"
    ]),

    _topic("treacher_collins", "Mandibulofacial Dysostosis (Treacher Collins Syndrome)", _LONG, [
        "Autosomal dominant; more than half are new mutations (TOM p156, DMR p859).",
        "First and second branchial arches; neural crest cells fail to migrate (TOM p156).",
        "Fish or bird face: small malar bones and mandible (TOM p156, DMR p859).",
        "Downward slant of the palpebral fissures and coloboma of the lower lid (TOM p156).",
        "Deformed ears with conductive deafness (TOM p156, DMR p859)."
    ], "The mind is usually judged wrongly because the child cannot hear: test the hearing early (extra). Deafness here is conductive (TOM p156).", [
        _lq([("L", "Describe Treacher Collins syndrome under etiology, clinical features, oral manifestations, radiology and management."),
             ("S", "(a) Treacher Collins syndrome (TB); (b) Radiographic features of mandibulofacial dysostosis."),
             ("B", "(1) Synonyms; (2) Coloboma; (3) Bird face; (4) Antegonial notch; (5) Arches involved.")],
            [("Mandibulofacial dysostosis", "This is an autosomal dominant disorder of craniofacial development.", "DMR p859"),
             ("Origin", "It results from failure or incomplete migration of neural crest cells to the facial region.", "TOM p156")]),
        _sec("2. Names and Etiology", """* **Synonyms:** Treacher Collins syndrome, Franceschetti syndrome *(TOM p156, DMR p859)*.
* **Autosomal dominant** *(TOM p156, DMR p859)*; more than half are sporadic mutations *(DMR p859)*.
* **TOM:** derived from the first and second branchial arch; failed or incomplete migration of **neural crest cells** *(TOM p156)*.
* **DMR:** retarded or failed differentiation of **maxillary mesoderm at and after the 50 mm stage** of the embryo *(DMR p859)*."""),
        _sec("3. Clinical Features", """* **Zygomatic and malar bones:** small or absent; narrow face, no prominence of the cheek *(TOM p156, DMR p859)*.
* **Eyes:** palpebral fissures slant down *(TOM p156, DMR p859)*; few eyelashes; **coloboma** (notch) of the outer third of the lower lid; some visual loss *(TOM p156)*.
* **Ears:** small or malformed, canal blind or absent, ossicles defective; partial or complete **deafness** *(TOM p156, DMR p859)*.
* **Blind fistulae** between the angle of the ear and the angle of the mouth *(TOM p156)*. Occasional facial clefts *(DMR p859)*.
* **Associated:** anal atresia or stenosis, congenital heart anomaly, rectovaginal and tracheo-esophageal fistula, secondary mental deficiency *(TOM p156)*."""),
        _sec("4. Oral Manifestations", """* **Mandible** small with a steep angle; anterior open bite *(TOM p156, DMR p859)*; Class II *(DMR p859)*.
* **Fish or bird appearance** *(TOM p156, DMR p859)*.
* **Macrostomia** *(TOM p156)*; downturned wide mouth *(DMR p859)*.
* **Palate:** high, arched or cleft *(TOM p156, DMR p859)*."""),
        _sec("5. Radiographic Features", """* Small or missing **zygomatic bones** *(TOM p156, DMR p859)*; small lateral part of the orbits *(DMR p859)*.
* **Maxillary sinus** underdeveloped or absent *(TOM p156, DMR p859)*.
* **Articular eminence** shallow or absent; **mastoid air cells** reduced or absent *(TOM p157, DMR p859)*.
* **Mandible:** accentuated **antegonial notch** and steep angle; the body seems to **bend downward and backward** *(TOM p157, DMR p859)*. Short ramus, condyles placed posteriorly and inferiorly *(DMR p859)*.
* Partial anodontia and malformed teeth *(TOM p157, DMR p859)*."""),
        _sec("6. Differential Diagnosis and Management", """* **Differential diagnosis** *(DMR p859)*: condylar agenesis, Hallermann-Streiff, Nager and Pierre Robin syndromes.
* **Management:** cosmetic and other surgery for the bone and ear defects *(TOM p157)*; care by a multidisciplinary **Craniofacial Team** *(DMR p859)*."""),
    ], [
        _cmp("Treacher Collins versus Crouzon Syndrome (TOM p155-157, DMR p856-859)", "Point|Treacher Collins|Crouzon", "Small bone|Zygoma and mandible|Maxilla", "Eyes|Slant down, coloboma|Proptosis, hypertelorism", "Ears|Malformed, deaf|Not described", "Malocclusion|Class II, open bite|Class III"),
        _cmp("Origin in the Two Books (TOM p156, DMR p859)", "Book|Statement", "TOM|Failed migration of neural crest cells; first and second arches", "DMR|Failed differentiation of maxillary mesoderm at and after the 50 mm stage"),
    ], "Front face with slanting eyes, notch in the lower lid, flat cheeks and small ears, and a mandible with a deep antegonial notch.", [
        "Two synonyms of mandibulofacial dysostosis?|Treacher Collins and Franceschetti syndrome [TOM p156, DMR p859]",
        "Inheritance?|Autosomal dominant [TOM p156, DMR p859]",
        "What fraction are new mutations?|More than half [DMR p859]",
        "Which arches?|First and second branchial arches [TOM p156]",
        "Which cells fail to migrate?|Neural crest cells [TOM p156]",
        "What is the DMR theory?|Failed differentiation of maxillary mesoderm at and after the 50 mm stage [DMR p859]",
        "What is coloboma here?|Notch in the outer third of the lower eyelid [TOM p156]",
        "Direction of the palpebral fissures?|Downward [TOM p156, DMR p859]",
        "Type of deafness?|Conductive [TOM p156]",
        "Which face is typical?|Fish or bird face [TOM p156, DMR p859]",
        "Which bone of the cheek is small?|The zygomatic or malar bone [TOM p156, DMR p859]",
        "Which notch is prominent on the film?|The antegonial notch [TOM p157, DMR p859]",
        "What happens to the mastoid air cells?|Reduced or absent [TOM p157, DMR p859]",
        "Two gut anomalies?|Anal atresia and tracheo-esophageal fistula [TOM p156]",
        "Two syndromes in the differential diagnosis?|Nager and Pierre Robin [DMR p859]",
        "Who should treat?|A multidisciplinary Craniofacial Team [DMR p859]"
    ]),
    _topic("tuberosity_coronoid", "Hyperplasia of the Maxillary Tuberosity and of the Coronoid Process", _SHORT, [
        "Tuberosity: bilateral enlargement in adults (TOM p157, DMR p853).",
        "It hinders dentures and mastication (TOM p157, DMR p853).",
        "The bone is more opaque than normal (TOM p157, DMR p853).",
        "Coronoid: onset at puberty with limited opening, on one or both sides (TOM p157).",
        "Both are treated by surgical removal (TOM p157)."
    ], "Limited opening without pain in a young person: look at the coronoid as well as the joint (extra). TOM gives limited opening as its main sign (p157).", [
        _lq([("S", "(a) Hyperplasia of the maxillary tuberosity; (b) Hyperplasia of the coronoid process."),
             ("B", "(1) Effect on dentures; (2) Radiographic density of the tuberosity; (3) Onset of coronoid hyperplasia; (4) Main sign of coronoid hyperplasia.")],
            [("Hyperplasia of the maxillary tuberosity", "There is bilateral enlargement of maxillary tuberosity.", "TOM p157")]),
        _sec("2. Maxillary Tuberosity", """* **Bilateral** enlargement *(TOM p157, DMR p853)*, usually in **adults**.
* Difficulty in wearing dentures and in mastication *(TOM p157, DMR p853)*.
* **Film:** bone more opaque than normal *(TOM p157, DMR p853)*.
* **Treatment:** surgical removal *(TOM p157)*; surgical remodeling *(DMR p853)*."""),
        _sec("3. Coronoid Process", """*(TOM p157)*
* Seen in **adults, with onset at puberty**.
* **Limited opening**; unilateral or bilateral.
* **Film:** enlargement of the process.
* **Treatment:** surgical removal.

DMR refers to its TMJ chapter *(DMR p853)*; see the topic Bifid Condyle and Coronoid Hyperplasia."""),
    ], [
        _cmp("Tuberosity versus Coronoid Hyperplasia (TOM p157)", "Point|Tuberosity|Coronoid", "Onset|Adults|Puberty", "Sides|Bilateral|One or both", "Problem|Denture and chewing|Limited opening", "Treatment|Surgical removal|Surgical removal"),
    ], "Two drawings: enlarged tuberosities on both sides of the maxilla, and a long coronoid process striking behind the zygoma on opening.", [
        "Is tuberosity hyperplasia one-sided?|No, it is bilateral [TOM p157]",
        "Age group for tuberosity hyperplasia?|Adults [TOM p157, DMR p853]",
        "Two complaints?|Difficulty in wearing dentures and in mastication [TOM p157, DMR p853]",
        "Radiographic density of the bone?|More opaque than normal [TOM p157, DMR p853]",
        "Treatment of the tuberosity?|Surgical removal or remodeling [TOM p157, DMR p853]",
        "When does coronoid hyperplasia begin?|At puberty [TOM p157]",
        "Main sign of coronoid hyperplasia?|Limited opening [TOM p157]",
        "Is coronoid hyperplasia bilateral?|It may be unilateral or bilateral [TOM p157]",
        "How is it confirmed?|Enlargement is seen on the radiograph [TOM p157]",
        "Treatment of coronoid hyperplasia?|Surgical removal [TOM p157]",
        "In which DMR chapter is the coronoid described?|Chapter 30, temporomandibular joint disorders [DMR p853]",
        "Which of the two disturbs a denture?|The maxillary tuberosity [TOM p157]"
    ]),

    _topic("marrow_defect", "Focal Osteoporotic Bone Marrow Defect", _SHORT, [
        "Hematopoietic marrow large enough to look like a radiolucent lesion (TOM p157).",
        "Persistent fetal marrow, abnormal healing after extraction, demand for erythrocytes (TOM p157, DMR p861).",
        "Middle-aged women; mandibular molar-premolar region (TOM p157, DMR p861).",
        "Radiolucency with fine trabeculae and spotty flecks; no bone reaction (TOM p157, DMR p862).",
        "No treatment (TOM p157, DMR p862)."
    ], "A dark area at an old extraction site in a middle-aged woman may be normal marrow. If the lamina dura is intact, leave it (DMR p862).", [
        _lq([("S", "(a) Focal osteoporotic bone marrow defect; (b) Differential diagnosis of a radiolucency at an old extraction site."),
             ("B", "(1) Define; (2) Three theories of origin; (3) Common site; (4) Lamina dura; (5) Treatment.")],
            [("Focal osteoporotic bone marrow defect", "It is an area of hematopoietic marrow which is large in size to confuse with intraosseous radiolucency.", "TOM p157"),
             ("DMR wording", "This is a radiological term indicating the presence of radiolucent defects within the cancellous portion of the jaws.", "DMR p861")]),
        _sec("2. Etiopathogenesis", """1. **Persistence of fetal marrow:** hyperplasia of embryonic marrow remnants *(TOM p157, DMR p861)*.
2. **After extraction:** aberrant bone regeneration *(TOM p157)*; abnormal healing *(DMR p861)*.
3. **Increased demand for erythrocytes** *(TOM p157)*.
4. Trauma and local inflammation *(TOM p157, DMR p861)*."""),
        _sec("3. Clinical Features", """* **Women**, middle-aged *(TOM p157, DMR p861)*.
* **Site:** mandibular molar and premolar region *(TOM p157, DMR p861)*; then maxillary tuberosity, retromolar area, edentulous areas, furcation of mandibular molars and rarely near an apex *(DMR p861-862)*.
* **Asymptomatic**, an incidental finding *(DMR p861)*. TOM prints "asymptomatic with history of pain in that region" *(p157)*."""),
        _sec("4. Radiographic Features", """* **Radiolucent** with internal trabeculae, sometimes spotty radiopaque flecks *(TOM p157)*; fewer trabeculae than the bone around *(DMR p862)*.
* **Margin:** well or poorly defined, corticated or not *(TOM p157, DMR p862)*.
* Surrounding bone is normal, with **no bone reaction** *(DMR p862)*."""),
        _sec("5. Differential Diagnosis and Management", """Diagnosis is made **by exclusion** *(TOM p157)*.

| Condition | Difference |
| :--- | :--- |
| **Simple bone cyst** | May look the same, also without bone reaction *(DMR p862)* |
| **Residual infection, inflammatory lesion** | Signs of infection *(TOM p157)*; lamina dura lost, while it is intact over normal marrow *(DMR p862)* |
| **Central neoplasm** | Margins not corticated *(TOM p157, DMR p862)* |

**Management:** none required *(TOM p157, DMR p862)*."""),
    ], [
        _cmp("Marrow Defect versus Inflammatory Lesion (TOM p157, DMR p862)", "Point|Marrow defect|Inflammatory lesion", "Lamina dura|Intact|Lost", "Bone around|Normal|Reaction, except very early", "Infection|No sign|Present"),
    ], "Edentulous lower molar region with a dark area holding fine trabeculae and flecks, beside a molar with an intact lamina dura.", [
        "Define focal osteoporotic bone marrow defect.|Hematopoietic marrow large enough to be confused with an intraosseous radiolucency [TOM p157]",
        "Is it a disease or a radiological term?|A radiological term [DMR p861]",
        "Three theories of origin?|Persistent fetal marrow, aberrant healing after extraction and increased demand for erythrocytes [TOM p157]",
        "Who gets it?|Middle-aged women [DMR p861]",
        "Most common site?|Mandibular molar-premolar region [TOM p157, DMR p861]",
        "Second site in DMR?|Maxillary tuberosity [DMR p861]",
        "Symptoms?|None; an incidental finding [DMR p861]",
        "Internal structure?|Radiolucent with trabeculae and spotty radiopaque flecks [TOM p157]",
        "Margins?|Well or ill-defined, corticated or not [TOM p157, DMR p862]",
        "State of the surrounding bone?|Normal, no reaction [DMR p862]",
        "How does the lamina dura help?|It is intact over normal marrow [DMR p862]",
        "Which cyst looks alike?|Simple bone cyst [DMR p862]",
        "How is the diagnosis made?|By exclusion [TOM p157]",
        "Treatment?|None [TOM p157, DMR p862]"
    ]),

    _topic("ellis_van_creveld", "Chondroectodermal Dysplasia (Ellis-van Creveld Syndrome)", _LONG, [
        "Four parts: chondrodysplasia, ectodermal dysplasia, polydactyly, congenital morbus cordis (TOM p158, DMR p862).",
        "Extra finger beside the fifth; rare in the feet (TOM p158, DMR p862).",
        "Short distal and middle segments: acromesomelia (TOM p158, DMR p862).",
        "Heart: septal defects, single atrium (TOM p158, DMR p862).",
        "Mouth: lip bound to the gum, natal teeth, conical teeth (TOM p158, DMR p862-863)."
    ], "Count the fingers, listen to the heart, lift the lip (TOM p158).", [
        _lq([("L", "Describe Ellis-van Creveld syndrome under clinical features, oral manifestations, radiology and differential diagnosis."),
             ("S", "(a) Oral manifestations of chondroectodermal dysplasia; (b) Ellis-van Creveld versus asphyxiating thoracic dystrophy."),
             ("B", "(1) Tetrad; (2) Acromesomelia; (3) Partial harelip; (4) Shape of deciduous molars; (5) Bardet-Biedl syndrome.")],
            [("Chondroectodermal dysplasia", "This is a congenital disease with evidence of chondrodysplasia, ectodermal dysplasia, polydactylism and congenital morbus cordis.", "DMR p862"),
             ("Partial harelip", "results from an abnormally short upper lip, which may also be sunken secondary to hypoplasia of maxilla", "TOM p158")]),
        _sec("2. Clinical Features", """First described by **Ellis of Edinburgh** and **van Creveld of Amsterdam** *(TOM p158)*.
* **Hands:** **post-axial polydactyly**, an extra finger lateral to the fifth; rare in the feet *(TOM p158, DMR p862)*.
* **Bone:** **acromesomelia**, short distal (acromelic) and middle (mesomelic) segments; the patient cannot make a tight fist *(TOM p158, DMR p862)*.
* **Dwarfism:** long bones short, trunk of normal length *(TOM p158, DMR p862)*.
* **Knees:** progressive deformity *(TOM p158, DMR p862)*; genu valgum later *(DMR p863)*.
* **Nails** dysplastic or absent; **hair** fine and sparse *(TOM p158, DMR p862)*.
* **Heart:** hypoplasia of the aorta, atrial and ventricular septal defects, single atrium *(TOM p158, DMR p862)*."""),
        _sec("3. Oral Manifestations", """* **Teeth:** few, small, rudimentary, conical, spaced, irregular *(TOM p158, DMR p862)*. They may erupt **at birth** or shortly after *(TOM p158, DMR p862)*; natal and neonatal teeth are lost by themselves *(DMR p863)*.
* **Deciduous molars:** **crenate occlusal surface** *(TOM p158, DMR p862)*.
* **Permanent teeth:** more defective than the deciduous; eruption delayed *(TOM p158, DMR p862)*.
* **Partial harelip** *(TOM p158, DMR p862)*.
* **Labio-mucosal adherence** *(TOM p158)*; broad labial frenum that obliterates the maxillary vestibule and abnormal frena in the lower vestibule *(DMR p863)*.
* **Also in DMR** *(p862-863)*: missing incisors, malocclusion, enamel defects, mesiodens, **taurodontism**, premolar invagination, pulp stones, high caries rate, notching of alveolar bone at the lateral incisors."""),
        _sec("4. Radiographic Features", """* Distal and middle phalanges shorter than the proximal *(TOM p158, DMR p863)*.
* Typical shape of the deciduous molars *(TOM p158, DMR p863)*."""),
        _sec("5. Differential Diagnosis and Management", """### Differential Diagnosis *(DMR p863)*

| Condition | How to tell |
| :--- | :--- |
| **Asphyxiating thoracic dystrophy** | Same hands, pelvis and long bones. Ellis-van Creveld has heart anomaly, small nails, lip fused to gingiva, neonatal teeth and later genu valgum; the other has **renal failure with hypertension** |
| **Other chondrodystrophies** | Achondroplasia, chondrodysplasia punctata, Morquio syndrome, cartilage-hair hypoplasia: different films |
| **Acrofacial dysostosis of Weyers, trisomy 13** | Also polydactyly and hypodontia |
| **Bardet-Biedl syndrome** | Polydactyly with obesity, retinitis pigmentosa and genital hypoplasia |

**Management:** surgical repair of the lip for cosmetic reasons *(TOM p159)*."""),
    ], [
        _cmp("Ellis-van Creveld versus Asphyxiating Thoracic Dystrophy (DMR p863)", "Point|Ellis-van Creveld|Asphyxiating thoracic dystrophy", "Heart|Anomaly|Not a feature", "Later life|Genu valgum|Renal failure with hypertension", "Mouth|Lip fused to gingiva, neonatal teeth|Not described"),
        _cmp("Ellis-van Creveld versus Hypohidrotic Ectodermal Dysplasia (TOM p158-160)", "Point|Ellis-van Creveld|Ectodermal dysplasia", "Fingers|Six|Five", "Sweat|Not described|Absent or reduced", "Teeth|Conical, may be present at birth|Conical, few or none"),
    ], "Hand with a sixth finger and short end segments, and an upper lip bound to the gum over conical teeth.", [
        "Another name for chondroectodermal dysplasia?|Ellis-van Creveld disease [TOM p158]",
        "Four components?|Chondrodysplasia, ectodermal dysplasia, polydactyly and congenital morbus cordis [TOM p158, DMR p862]",
        "Where is the extra finger?|Lateral to the fifth finger, post-axial [TOM p158, DMR p862]",
        "What is acromesomelia?|Shortening of the distal and middle segments of the limb [TOM p158, DMR p862]",
        "Why can the patient not make a fist?|The segments of the digits are short [TOM p158, DMR p862]",
        "Heart defects?|Septal defects, single atrium and hypoplasia of the aorta [TOM p158, DMR p862]",
        "Which part of the body has normal length?|The trunk [TOM p158, DMR p862]",
        "Shape of the teeth?|Small and conical [TOM p158, DMR p862]",
        "Occlusal surface of deciduous molars?|Crenate [TOM p158, DMR p862]",
        "What is the partial harelip?|An abnormally short upper lip [TOM p158]",
        "What binds the lip?|Labio-mucosal adherence; broad frenum obliterates the vestibule [TOM p158, DMR p863]",
        "Which root anomaly is seen?|Taurodontism [DMR p862]",
        "What separates asphyxiating thoracic dystrophy?|Renal failure with hypertension [DMR p863]",
        "Features of Bardet-Biedl syndrome?|Polydactyly, obesity, retinitis pigmentosa and genital hypoplasia [DMR p863]",
        "Films of the hand?|Distal and middle phalanges shorter than the proximal [TOM p158, DMR p863]"
    ]),

    _topic("arhinencephaly", "Arhinencephaly", _SHORT, [
        "Olfactory part of the brain is absent or deficient (TOM p159, DMR p863).",
        "Hypotelorism: orbits set close, as parts of the ethmoid are missing (TOM p159, DMR p863).",
        "No nasal bones or septum: flat nose (TOM p159, DMR p863).",
        "Forehead like the prow of a boat (TOM p159, DMR p863).",
        "Wide median cleft of lip and palate (TOM p159, DMR p863)."
    ], "Close-set eyes with a midline cleft point to the brain behind the face (TOM p159).", [
        _lq([("S", "(a) Arhinencephaly; (b) Hypotelorism versus hypertelorism."),
             ("B", "(1) Define; (2) Prow of a boat; (3) Cause of hypotelorism; (4) Type of cleft; (5) Metopic suture.")],
            [("Arhinencephaly", "It is a developmental abnormality of the skull and face in which there is absence or deficiency of the olfactory portion of brain.", "TOM p159")]),
        _sec("2. Clinical Features", """*(TOM p159, DMR p863)*
* **Hypotelorism:** the vertical and cribriform plates of the ethmoid and the crista galli are absent, so the orbits lie closer.
* **Nose:** depressed, no bridge, as the nasal bones and septum are lacking.
* **Prow of a boat:** angular frontal region, from premature fusion of the **metopic suture**."""),
        _sec("3. Oral Manifestation, Diagnosis and Management", """* **Cleft:** wide, in the **central** part of the lip. The philtrum is absent and the premaxilla does not develop, so the cleft runs through the palate *(TOM p159, DMR p863)*.
* **Diagnosis:** hypotelorism, cleft lip and depressed nasal bridge *(TOM p159)*.
* **Management:** surgery of the cleft lip for cosmetic and functional reasons *(TOM p159)*."""),
    ], [
        _cmp("Hypotelorism versus Hypertelorism (TOM p155, p159, DMR p854, p863)", "Point|Hypotelorism|Hypertelorism", "Orbits|Close together|Wide apart", "Example|Arhinencephaly|Crouzon, Apert, cleidocranial dysplasia"),
        _cmp("Median versus Usual Cleft Lip (TOM p159, DMR p847)", "Point|Arhinencephaly|Usual cleft lip", "Position|Central, no philtrum|Lateral, one or both sides", "Missing part|Premaxilla|Fusion of medial nasal and maxillary processes"),
    ], "Face with close-set eyes, flat nose and wide median cleft, beside a skull seen from above with a pointed forehead.", [
        "Define arhinencephaly.|Absence or deficiency of the olfactory part of the brain with skull and face defects [TOM p159, DMR p863]",
        "What is hypotelorism?|Orbits set more closely than normal [TOM p159]",
        "Which bony parts are missing?|Vertical and cribriform plates of the ethmoid and the crista galli [TOM p159, DMR p863]",
        "Why is the nose depressed?|Nasal bones and septum are lacking [TOM p159, DMR p863]",
        "Which appearance has the forehead?|Prow of a boat [TOM p159, DMR p863]",
        "Which suture fuses early?|The metopic suture [TOM p159, DMR p863]",
        "Position of the cleft?|Central part of the lip [TOM p159, DMR p863]",
        "Which part of the lip is absent?|The philtrum [TOM p159, DMR p863]",
        "Which bone fails to develop?|The premaxilla [TOM p159, DMR p863]",
        "How far does the cleft go?|Through the palate [TOM p159, DMR p863]",
        "Three signs for diagnosis?|Hypotelorism, cleft lip and depressed nasal bridge [TOM p159]",
        "Treatment?|Surgery of the cleft lip for appearance and function [TOM p159]"
    ]),

    _topic("phlebectasia", "Phlebectasia (Venous Ectasia)", _SHORT, [
        "Isolated fusiform or saccular dilatation of a vein (TOM p159).",
        "Term first used by Gerwig in 1928 (TOM p159).",
        "Swelling appears only on compression or clenching (TOM p159).",
        "Children and young adults, left side, male to female 2:1 (TOM p160).",
        "Jugular veins; seen on ultrasonography, contrast CT and venography (TOM p160)."
    ], "Ask the patient to clench or strain. A neck swelling that comes and goes with it is a vein (TOM p159).", [
        _lq([("S", "(a) Phlebectasia; (b) Imaging of venous ectasia."),
             ("B", "(1) Define; (2) Synonyms; (3) Veins affected; (4) Phleboliths; (5) Treatment.")],
            [("Phlebectasia", "It is an isolated, abnormal, fusiform or saccular dilatation of veins.", "TOM p159")]),
        _sec("2. Names and Etiology", """*(TOM p159)*
* **Synonyms:** venous congenital cyst, venous aneurysm, venous ectasia, essential venous dilatation.
* **Mechanical compression** of the **left innominate vein** by a high tortuous aorta in hypertension, or of veins between the sternum and the left innominate artery in **pectus excavatum**."""),
        _sec("3. Clinical Features", """* **Isolated swelling**, not visible before compression; seen when the patient clenches the jaws *(TOM p159)*.
* **Children and young adults**, left side, male to female **2:1** *(TOM p160)*.
* **Veins:** internal, external and anterior jugular and superficial communicating veins *(TOM p160)*.
* Rarely arteriovenous fistula or cardiac anomaly *(TOM p160)*."""),
        _sec("4. Imaging and Treatment", """*(TOM p160)*

| Study | Finding |
| :--- | :--- |
| **Ultrasonography** | Dilated blood vessels |
| **Contrast CT** | Soft tissue mass; **phleboliths** as radiopacities |
| **Venography** | Dilated venous channels |

**Treatment:** surgery, embolization or injection of sclerosing agents."""),
    ], [
        _cmp("Three Studies in Phlebectasia (TOM p160)", "Study|Shows", "Ultrasonography|Dilated vessels", "Contrast CT|Mass and phleboliths", "Venography|Dilated channels"),
    ], "Neck without swelling at rest and with a swelling below the left ear on clenching, beside a vein with a fusiform and a saccular dilatation.", [
        "Define phlebectasia.|Isolated abnormal fusiform or saccular dilatation of a vein [TOM p159]",
        "Who used the term first?|Gerwig in 1928 [TOM p159]",
        "Two synonyms?|Venous ectasia and venous aneurysm [TOM p159]",
        "Which vein may be compressed?|The left innominate vein [TOM p159]",
        "What compresses it in hypertension?|A high tortuous aorta [TOM p159]",
        "Which chest deformity is a cause?|Pectus excavatum [TOM p159]",
        "When is the swelling visible?|On compression, when the patient clenches the jaws [TOM p159]",
        "Age, side and sex?|Children and young adults, left side, male to female 2:1 [TOM p160]",
        "Which vein is commonly affected?|The internal jugular; also the external and anterior jugular [TOM p160]",
        "What are phleboliths on contrast CT?|Radiopacities in the dilated vein [TOM p160]",
        "Finding on venography?|Dilated venous channels [TOM p160]",
        "Three treatments?|Surgery, embolization and sclerosing injection [TOM p160]"
    ]),

    _topic("ectodermal_dysplasia", "Ectodermal Dysplasia: Hypohidrotic Type, Diagnosis and Rehabilitation", _LONG, [
        "Inherited; two or more ectodermal structures do not develop (TOM p160).",
        "Commonest: hypohidrotic (anhidrotic) type, X-linked, males more (TOM p160).",
        "Scanty blond hair, no sweat, saddle nose, frontal bossing (TOM p160).",
        "Oligodontia or anodontia with cone-shaped teeth (TOM p160).",
        "Dentures; implants from the age of 5 years (TOM p160)."
    ], "A child with fever in every summer and no teeth: think of sweat glands (TOM p160).", [
        _lq([("L", "Describe hereditary ectodermal dysplasia under clinical features, oral manifestations, radiology, diagnosis and management."),
             ("S", "(a) Ectodermal dysplasia (TB); (b) Dental management of ectodermal dysplasia."),
             ("B", "(1) Define; (2) Inheritance; (3) Heat intolerance; (4) Fingertip impression; (5) Why the lips protrude.")],
            [("Ectodermal dysplasia", "It represents a group of inherited diseases in which two or more ectodermally derived structures do not develop.", "TOM p160")]),
        _sec("2. Inheritance and Clinical Features", """*(TOM p160)*
* Autosomal dominant, autosomal recessive or X-linked; many rare types. The commonest, **hereditary hypohidrotic (anhidrotic)** dysplasia, is **X-linked**.
* **Males** more than females.
* **Hypotrichosis, hypohidrosis, anhidrosis, saddle nose.**
* **Hair** of scalp and eyebrows fine, scanty and blond.
* Pronounced supraorbital and frontal bosses.
* **Heat intolerance:** few or no sweat glands; dry, soft, smooth, scaly skin; **hyperpyrexia**.
* **Sibling appearance:** patients look enough alike to be mistaken for siblings."""),
        _sec("3. Oral Manifestations", """*(TOM p160)*
* **Oligodontia or anodontia** in both dentitions; teeth present are malformed, truncated or **cone shaped**.
* High palatal arch; cleft palate may be present.
* Hypoplastic salivary glands: **xerostomia**, dry cracked lips, fissures at the corners.
* Midfacial hypoplasia and reduced vertical dimension give **protuberant lips**."""),
        _sec("4. Radiology and Diagnosis", """* Alveolar process thin and low, as it does not develop without teeth; absent teeth *(TOM p160)*.
* **Clinical diagnosis:** absent teeth with dry skin *(TOM p160)*.
* **Fingertip impression** in childhood, to count the density of sweat glands *(TOM p160)*."""),
        _sec("5. Management", """* **Partial and complete dentures** for function and appearance *(TOM p160)*.
* **Implants** (printed "endogenous dental implant") at a proper site in patients **older than 5 years** *(TOM p160)*.

DMR describes the same disease in its chapter on dental anomalies *(DMR p453-454)*; see the topic Hereditary Ectodermal Dysplasia in Chapter 6."""),
    ], [
        _cmp("Ectodermal Dysplasia versus Cleidocranial Dysplasia (TOM p153-154, p160)", "Point|Ectodermal dysplasia|Cleidocranial dysplasia", "Teeth|Too few|Too many, unerupted", "Skin and hair|Dry, scanty hair|Normal", "Clavicle|Normal|Absent or small", "Inheritance|X-linked|Autosomal dominant"),
    ], "Skin section without sweat glands beside normal skin, and a thin low mandible with two conical teeth.", [
        "Define ectodermal dysplasia.|Inherited diseases in which two or more ectodermally derived structures do not develop [TOM p160]",
        "Commonest type?|Hereditary hypohidrotic (anhidrotic) ectodermal dysplasia [TOM p160]",
        "Its inheritance?|X-linked [TOM p160]",
        "Sex?|Males more [TOM p160]",
        "Why heat intolerance?|Sweat glands are partly or completely absent [TOM p160]",
        "Describe the hair.|Fine, scanty and blond [TOM p160]",
        "Shape of the nose?|Saddle nose [TOM p160]",
        "What is the sibling appearance?|Patients look so alike that they are mistaken for siblings [TOM p160]",
        "Dental findings?|Oligodontia or anodontia with cone-shaped teeth [TOM p160]",
        "Why is the mouth dry?|Salivary glands are hypoplastic [TOM p160]",
        "Why is the alveolar bone thin?|It does not develop in the absence of teeth [TOM p160]",
        "Why take a fingertip impression?|To count the density of sweat glands [TOM p160]",
        "Prosthetic treatment?|Partial and complete dentures [TOM p160]",
        "From what age can implants be considered?|Older than 5 years [TOM p160]"
    ]),

    _topic("gardner", "Gardner's Syndrome: Familial Multiple Polyposis", _LONG, [
        "Familial multiple polyposis; hereditary; chromosome 5 (TOM p161).",
        "Second decade, male predilection (TOM p162).",
        "Colonic polyps turn into adenocarcinoma (TOM p162).",
        "Osteomas of the frontal bone, mandible, maxilla and sphenoid (TOM p162).",
        "Unerupted supernumerary teeth (TOM p162)."
    ], "The dentist may see it first. Osteomas plus extra teeth call for an examination of the colon (TOM p162).", [
        _lq([("L", "Describe Gardner's syndrome and its importance to the dental surgeon."),
             ("S", "(a) Gardner's syndrome (TB); (b) Oral and radiographic features of Gardner's syndrome."),
             ("B", "(1) Synonym; (2) Chromosome; (3) Sites of osteoma; (4) Risk of polyps; (5) Prophylactic colectomy.")],
            [("Gardner's syndrome", "It is also called as familial multiple polyposis.", "TOM p161")]),
        _sec("2. Clinical Features", """* **Hereditary;** gene on **chromosome 5** *(TOM p161)*.
* **Age and sex:** second decade, males *(TOM p162)*.
* **Colonic polyps:** high rate of change into **adenocarcinoma** *(TOM p162)*.
* **Osteomas:** frontal bone, mandible, maxilla, sphenoid; in the mandible at the **angle**. They may deform the face and, when large, limit opening *(TOM p162)*.
* **Others:** epidermoid cysts, thyroid carcinoma, **desmoid tumor** *(TOM p162)*."""),
        _sec("3. Radiographic Features and Diagnosis", """*(TOM p162)*
* Unerupted **supernumerary teeth**.
* **Osteoma:** radiopaque area, small to large.
* **Diagnosis:** supernumerary teeth with osteoma of the jaw or another part of the body."""),
        _sec("4. Management", """*(TOM p162)*
* **Prophylactic colectomy**, as malignant change is frequent.
* Removal of a jaw osteoma for cosmetic reasons.

See also the topic Osteoma and Gardner's Syndrome."""),
    ], [
        _cmp("Two Syndromes with Extra Teeth (TOM p153-154, p162)", "Point|Gardner|Cleidocranial dysplasia", "Bone sign|Osteoma|Absent clavicle", "Gut|Polyps, malignant change|None", "Treatment|Colectomy|None for the skeleton"),
    ], "Jaw film with osteomas at the angle and unerupted extra teeth, and a colon with polyps.", [
        "Synonym of Gardner's syndrome?|Familial multiple polyposis [TOM p161]",
        "Which chromosome?|Chromosome 5 [TOM p161]",
        "Age and sex?|Second decade, males [TOM p162]",
        "Where are the polyps?|In the colon [TOM p162]",
        "Why are they dangerous?|High rate of change into adenocarcinoma [TOM p162]",
        "Four bones with osteoma?|Frontal, mandible, maxilla and sphenoid [TOM p162]",
        "Site of the mandibular osteoma?|Near the angle [TOM p162]",
        "Effect of a large osteoma?|Facial deformity and limited opening [TOM p162]",
        "Dental finding?|Unerupted supernumerary teeth [TOM p162]",
        "Which soft tissue tumor?|Desmoid tumor [TOM p162]",
        "Which gland may have carcinoma?|The thyroid [TOM p162]",
        "Skin finding?|Epidermoid cyst [TOM p162]",
        "Main treatment?|Prophylactic colectomy [TOM p162]",
        "Why remove a jaw osteoma?|For cosmetic reasons [TOM p162]"
    ]),

    _topic("turner_syndrome", "Turner Syndrome (XO Syndrome)", _SHORT, [
        "XO chromosomal condition of females (TOM p162).",
        "Short stature with no growth spurt at puberty (TOM p162).",
        "Webbed neck, lymphedema, infertility, osteoporosis (TOM p162).",
        "High arched palate, early eruption, downturned corners of the mouth (TOM p162).",
        "Growth hormone, and estrogen from the time of puberty (TOM p163)."
    ], "A short girl with a webbed neck needs a chromosome test, not a tonic (extra). TOM bases the diagnosis on webbed neck, broad chest and short stature (p163).", [
        _lq([("S", "(a) Turner syndrome; (b) Oral manifestations of Turner syndrome."),
             ("B", "(1) Synonym; (2) Webbed neck; (3) Why osteoporosis; (4) Palate; (5) Treatment.")],
            [("Turner syndrome", "Turner syndrome is a chromosomal condition that alters development in females.", "TOM p162")]),
        _sec("2. Clinical Features", """*(TOM p162)*
* **Short stature:** often normal height for the first three years, then slow growth and no spurt at puberty.
* **Webbed neck:** extra skin on the neck.
* **Lymphedema** of the hands and feet.
* Skeletal abnormalities, heart defects, kidney problems; **infertility** from absent ovarian function.
* **Middle ear infections** in childhood, with hearing loss in some.
* **Osteoporosis** from lack of estrogen."""),
        _sec("3. Oral Manifestations, Diagnosis and Management", """* **Palate** high arched; teeth erupt **prematurely**; **corner of the mouth pulled down** *(TOM p162)*.
* **Diagnosis:** webbed neck, broad chest, short stature, with the oral signs *(TOM p163)*.
* **Management:** **growth hormone** injections help some; **estrogen** replacement from the time of normal puberty *(TOM p163)*."""),
    ], [
        _cmp("Turner Syndrome versus Kallmann Syndrome (TOM p162-164)", "Point|Turner|Kallmann", "Sex|Females|Mainly males", "Basis|XO chromosome|X-linked recessive", "Clue|Webbed neck, short stature|Loss of smell", "Hormone|Growth hormone, estrogen|GnRH, testosterone or estrogen"),
        _cmp("Turner Syndrome versus Turner's Tooth (TOM p129, p162)", "Point|Turner syndrome|Turner's tooth", "Nature|Chromosomal, whole body|Local enamel hypoplasia", "Cause|XO|Infection or trauma of the deciduous tooth"),
    ], "Girl of short stature with webbed neck, broad chest and downturned mouth, beside the XO sign.", [
        "Another name for Turner syndrome?|XO syndrome [TOM p162]",
        "Which sex?|Females [TOM p162]",
        "Growth pattern?|Normal for the first three years, then slow, with no spurt at puberty [TOM p162]",
        "What is a webbed neck?|Extra skin on the neck [TOM p162]",
        "Swelling of hands and feet is due to?|Lymphedema [TOM p162]",
        "Why is the patient infertile?|Ovarian function is absent [TOM p162]",
        "Why osteoporosis?|Lack of estrogen [TOM p162]",
        "Which infection is frequent in childhood?|Middle ear infection [TOM p162]",
        "Palate?|High arched [TOM p162]",
        "Eruption of teeth?|Premature [TOM p162]",
        "Corner of the mouth?|Pulled down [TOM p162]",
        "Shape of the chest?|Broad [TOM p163]",
        "Two hormones used?|Growth hormone and estrogen [TOM p163]"
    ]),

    _topic("kallmann", "Kallmann Syndrome", _SHORT, [
        "Rare X-linked recessive disease, mainly of males (TOM p164).",
        "Anosmia, underdeveloped genitalia and sterile gonads (TOM p164).",
        "Olfactory bulbs absent; low GnRH from the hypothalamus (TOM p164).",
        "Missing teeth, cleft lip, steep mandible (TOM p164).",
        "Treat with hormones (TOM p164)."
    ], "Late puberty plus no sense of smell is the clue (TOM p164).", [
        _lq([("S", "(a) Kallmann syndrome; (b) Oral manifestations of Kallmann syndrome."),
             ("B", "(1) Define; (2) Cause of anosmia; (3) Hormone reduced; (4) Dental finding; (5) Treatment.")],
            [("Kallmann syndrome", "Kallman syndrome is a rare X-linked recessive disease characterized by anosmia, underdeveloped genitalia and sterile gonads.", "TOM p164")]),
        _sec("2. Clinical Features", """*(TOM p164)*
* **Primarily males.**
* **Anosmia:** reduced or absent smell, as the **olfactory bulbs** are absent.
* **Underdeveloped genitalia:** puberty does not begin and secondary sexual characters do not develop. The hypothalamus produces little **GnRH**, so little **LH**, the hormone that stimulates gonadal and genital development.
* **Osteoporosis** in some."""),
        _sec("3. Oral Manifestations and Management", """*(TOM p164)*
* **Tooth agenesis** is more frequent.
* Increased **mandibular inclination** and angulation.
* **Cleft lip.** With a cleft there is extreme retrognathism of both jaws, which worsens during growth.
* **Management:** estrogen or testosterone replacement and pulsatile **GnRH** injections."""),
    ], [
        _cmp("Kallmann Syndrome versus Arhinencephaly (TOM p159, p164)", "Point|Kallmann|Arhinencephaly", "Olfactory defect|Bulbs absent, loss of smell|Olfactory part of the brain absent", "Main effect|No puberty|Hypotelorism, median cleft", "Treatment|Hormones|Surgery of the cleft"),
    ], "Chain from the hypothalamus (low GnRH) to the pituitary (low LH) to the gonads, with absent olfactory bulbs above the nose.", [
        "Define Kallmann syndrome.|X-linked recessive disease with anosmia, underdeveloped genitalia and sterile gonads [TOM p164]",
        "Which sex?|Primarily males [TOM p164]",
        "What is anosmia?|Reduced or absent sense of smell [TOM p164]",
        "Why is smell lost?|The olfactory bulbs are absent [TOM p164]",
        "Which part of the brain makes less hormone?|The hypothalamus [TOM p164]",
        "Which hormone is low?|GnRH, and so LH [TOM p164]",
        "What does LH do?|Stimulates gonadal and genital development [TOM p164]",
        "When is it noticed?|When puberty fails to begin [TOM p164]",
        "Bone disease in some?|Osteoporosis [TOM p164]",
        "Dental finding?|Tooth agenesis [TOM p164]",
        "Mandible?|Increased inclination and angulation [TOM p164]",
        "What happens to the jaws when there is a cleft?|Extreme retrognathism of both, worse with growth [TOM p164]",
        "Treatment?|Estrogen or testosterone and pulsatile GnRH [TOM p164]"
    ]),

    _topic("johanson_blizzard", "Johanson-Blizzard Syndrome", _SHORT, [
        "Autosomal recessive; reported in 1971 in three unrelated girls (TOM p164-165).",
        "Most prominent effect: exocrine pancreatic insufficiency (TOM p164-165).",
        "Torpedo-shaped nose from absent alae (TOM p165).",
        "Deafness, hypothyroidism, midline scalp defects (TOM p164-165).",
        "Oligodontia and patchy loss of tongue papillae (TOM p165)."
    ], "No alae, no hearing, no digestion: nose, ear and pancreas together make the diagnosis (TOM p165).", [
        _lq([("S", "(a) Johanson-Blizzard syndrome."),
             ("B", "(1) Inheritance; (2) Shape of the nose; (3) Pancreas; (4) Scalp defect; (5) Oral features.")],
            [("Johanson-Blizzard syndrome", "It is an autosomal recessive condition characterized by typical facies, exocrine pancreatic insufficiency, hypothyroidism and group of other features.", "TOM p164")]),
        _sec("2. Clinical Features", """* **First report, 1971:** absent alae nasi, deafness, hypothyroidism, dwarfism, absent permanent teeth, malabsorption *(TOM p164-165)*.
* **Growth** retardation; developmental delay *(TOM p165)*.
* **Nose:** severe aplasia of the alae; thin, **torpedo-shaped** nose with large nostrils *(TOM p165)*.
* **Skull:** microcephaly, wide open fontanelles, midline scalp defects *(TOM p165)*.
* **Ear:** bilateral **sensorineural** deafness from abnormal cochlea and petrous temporal bone *(TOM p165)*.
* **Skin:** **cafe-au-lait** spots; it is not known whether this is chance or a link with neurofibromatosis. Aplasia cutis congenita in the midline and occiput; hair swept up in front and patchy *(TOM p165)*."""),
        _sec("3. Oral, Radiographic Features and Management", """*(TOM p165)*
* **Oral:** oligodontia, thin upper lip, angular cheilitis, patchy loss of papillae on the anterior two-thirds of the tongue.
* **Film:** missing teeth; open anterior and posterior fontanelles.
* **Management:** **pancreatin** for a month for malabsorption; regular follow-up."""),
    ], [
        _cmp("Nose in Four Syndromes (TOM p155, p160, p165-166)", "Syndrome|Nose", "Johanson-Blizzard|Torpedo-shaped, no alae", "Crouzon|Parrot beak", "Ectodermal dysplasia|Saddle", "Hallermann-Streiff|Beak-shaped"),
    ], "Face with a thin torpedo-shaped nose and large nostrils, upswept hair and midline scalp defect, and a tongue with bald patches.", [
        "Inheritance of Johanson-Blizzard syndrome?|Autosomal recessive [TOM p164]",
        "Year of the first report?|1971 [TOM p164]",
        "Most prominent effect?|Pancreatic exocrine insufficiency [TOM p165]",
        "Which endocrine gland is underactive?|The thyroid [TOM p164]",
        "Shape of the nose?|Thin and torpedo-shaped with large nostrils [TOM p165]",
        "Why that shape?|Aplasia of the alae nasi [TOM p165]",
        "Type of deafness?|Sensorineural, bilateral [TOM p165]",
        "Name the scalp defect.|Aplasia cutis congenita in the midline [TOM p165]",
        "Which skin spots are seen?|Cafe-au-lait spots [TOM p165]",
        "State of the fontanelles?|Wide and open [TOM p165]",
        "Oral features?|Oligodontia, thin upper lip and angular cheilitis [TOM p165]",
        "Tongue?|Patchy loss of papillae on the anterior two-thirds [TOM p165]",
        "Drug used?|Pancreatin [TOM p165]"
    ]),

    _topic("hallermann_streiff", "Hallermann-Streiff Syndrome", _LONG, [
        "Rare congenital disorder; most cases occur at random (TOM p165-166).",
        "Francois, 1958: seven diagnostic criteria (TOM p166).",
        "Bird face, small eyes, cataract, sparse hair, proportionate dwarfism (TOM p166).",
        "Natal teeth, partial anodontia, high V-shaped palate (TOM p167).",
        "Film: ghost teeth, no antegonial notch (TOM p167)."
    ], "Bird face with small eyes and cataract is Hallermann-Streiff; bird face with deaf ears is Treacher Collins (TOM p156, p166).", [
        _lq([("L", "Describe Hallermann-Streiff syndrome with its diagnostic criteria, oral manifestations and radiographic features."),
             ("S", "(a) Diagnostic criteria of Hallermann-Streiff syndrome; (b) Oral manifestations of Hallermann-Streiff syndrome."),
             ("B", "(1) Synonym; (2) Who gave the criteria; (3) Eye findings; (4) Ghost teeth; (5) Embryological defect.")],
            [("Hallermann-Streiff syndrome", "The Hallermann-Streiff syndrome (HSS) is a rare congenital disorder characterized by distinctive craniofacial malformations and significant orodental abnormalities.", "TOM p165")]),
        _sec("2. History and Etiology", """* First incompletely described by **Aubry, 1893**. Hallermann (1948) and Streiff (1950) separated it from progeria and mandibulofacial dysostosis *(TOM p166)*.
* **Synonyms:** oculomandibulo-dyscephaly, Francois dyscephalic syndrome *(TOM p166)*.
* Mostly random, perhaps by mutation *(TOM p165-166)*. Seems to be an asymmetric **second arch** defect of the **fifth or sixth week** *(TOM p166)*."""),
        _sec("3. Diagnostic Criteria (Francois, 1958)", """From 22 published cases *(TOM p166)*:
1. **Dyscephalia and bird face**
2. **Dental anomalies**
3. **Proportionate nanism**
4. **Hypotrichosis**
5. **Atrophy of the skin**
6. **Bilateral microphthalmia**
7. **Congenital cataract**"""),
        _sec("4. Clinical Features", """*(TOM p166)*
* **No sex predilection.**
* **Face:** small and thin, frontal bossing, slanting palpebral fissures, **beak-shaped nose**, microstomia, retrognathia.
* **Skin:** dry and thin; little hair on scalp and lashes. Mental retardation in the case described.
* **Eyes:** bluish sclera, nystagmus, microphthalmos, refractive errors, sluggish irregular pupil, glaucoma, microcornea.
* **ENT:** small nares, glossoptosis, tracheomalacia, narrow airway, abnormal closure of the glottis."""),
        _sec("5. Oral and Radiographic Features", """### Oral *(TOM p167)*
* Partial anodontia; natal and neonatal teeth, premature eruption. **Severe agenesis of permanent teeth** and delayed eruption of existing teeth are frequent.
* Enamel hypoplasia, grayish yellow teeth, altered crowns, crowding, open bite.
* Gingival recession, most in the upper first quadrant.
* Palate high arched and **V-shaped**.

### Radiographic *(TOM p167)*
* Many permanent teeth absent, a retained deciduous tooth.
* **Ghost teeth:** thin enamel and dentin, large pulps, stunted roots.
* **Mandible:** small body, **no antegonial notch**, hypoplastic rami; dense trabeculae.
* **Skull:** thick calvarium, frontal bossing, midfacial hypoplasia with concave profile.

**Management:** oral prophylaxis is advised *(TOM p167)*."""),
    ], [
        _cmp("Hallermann-Streiff versus Treacher Collins Syndrome (TOM p156-157, p166-167)", "Point|Hallermann-Streiff|Treacher Collins", "Eyes|Small, cataract|Coloboma of the lower lid", "Hair|Sparse|Few eyelashes", "Ears|Not described|Malformed, deaf", "Antegonial notch|Absent|Accentuated", "Mouth|Small|Large"),
    ], "Bird face in profile with a beak nose, small eye and small chin, with the seven criteria beside it.", [
        "Synonym of Hallermann-Streiff syndrome?|Oculomandibulo-dyscephaly or Francois dyscephalic syndrome [TOM p166]",
        "Who first described it?|Aubry in 1893 [TOM p166]",
        "Who gave the diagnostic criteria?|Francois in 1958 [TOM p166]",
        "How many criteria?|Seven [TOM p166]",
        "Two eye criteria?|Bilateral microphthalmia and congenital cataract [TOM p166]",
        "Which arch and week?|Second arch, fifth or sixth week [TOM p166]",
        "What is proportionate nanism?|Dwarfism with normal body proportions [TOM p166]",
        "Shape of the nose?|Beak-shaped [TOM p166]",
        "Sclera?|Bluish [TOM p166]",
        "Airway findings?|Small nares, glossoptosis, tracheomalacia and a narrow airway [TOM p166]",
        "Teeth at birth?|Natal and neonatal teeth [TOM p167]",
        "Palate?|High arched and V-shaped [TOM p167]",
        "What are ghost teeth here?|Thin enamel and dentin with large pulps and stunted roots [TOM p167]",
        "Antegonial notch?|Absent [TOM p167]",
        "Dental advice?|Oral prophylaxis [TOM p167]"
    ]),

    _topic("russell_silver", "Russell-Silver Syndrome", _SHORT, [
        "Congenital; Silver 1953, two cases; Russell 1954, seven cases (TOM p167).",
        "Five criteria: small before birth, small after, normal head, typical face, asymmetry (TOM p167, p169).",
        "Triangular face with frontal bossing (TOM p169).",
        "Bent and webbed fifth finger; hypoglycemia (TOM p169).",
        "Shark mouth: corners turned down (TOM p169)."
    ], "The head only seems large: its circumference is preserved while the body is small (TOM p169).", [
        _lq([("S", "(a) Russell-Silver syndrome; (b) Diagnostic criteria of Russell-Silver syndrome."),
             ("B", "(1) Shape of the face; (2) Shark mouth; (3) Clinodactyly; (4) Blood sugar; (5) Treatment.")],
            [("Russell-Silver syndrome", "Russell-Silver syndrome is a pattern of malformation first described by Silver et al.", "TOM p167"),
             ("Shark mouth", "downward curvature of the corners of the mouth (shark mouth)", "TOM p169")]),
        _sec("2. Diagnostic Criteria", """Five core criteria *(TOM p167, p169)*:
1. **Intrauterine** growth retardation
2. **Poor postnatal growth**
3. **Preserved occipitofrontal circumference**
4. **Classic facial phenotype**
5. **Asymmetry,** especially of the extremities"""),
        _sec("3. Clinical Features", """*(TOM p169)*
* Sporadic, all races, male and female **equal**.
* **Face:** short stature with a **triangular face**, frontal bossing, hypertelorism, downslanting eyes, low set ears, light brown stains; pseudo-hydrocephalus.
* Low birth weight; **normal intelligence**; delayed early motor development and skeletal maturation.
* **Hands:** webbed fingers, **clinodactyly of the fifth finger**; syndactyly of the feet; short arms.
* Episodes of **hypoglycemia**."""),
        _sec("4. Oral Manifestations and Management", """*(TOM p169)*
* Micrognathia, crowded upper and lower anterior teeth, crossbite.
* Deep palatal vault.
* **Shark mouth.**
* **Management:** growth hormone, high calorie diet, limb lengthening or shoe lift. Little has been published on treatment."""),
    ], [
        _cmp("Three Syndromes with Short Stature (TOM p162, p166, p169)", "Syndrome|Clue", "Turner|Female, webbed neck", "Hallermann-Streiff|Bird face, cataract", "Russell-Silver|Triangular face, body asymmetry"),
    ], "Triangular face with frontal bossing and shark mouth, and a hand with an inward-curved fifth finger.", [
        "Who described Russell-Silver syndrome?|Silver in 1953 and Russell in 1954 [TOM p167]",
        "How many core criteria?|Five [TOM p167]",
        "Name them.|Growth retardation in the uterus, poor postnatal growth, preserved head circumference, typical face and asymmetry [TOM p167, p169]",
        "Shape of the face?|Triangular with frontal bossing [TOM p169]",
        "Sex ratio?|Equal [TOM p169]",
        "Intelligence?|Normal [TOM p169]",
        "What is clinodactyly?|Curving of a finger, here the fifth [TOM p169]",
        "Which metabolic problem helps the diagnosis?|Hypoglycemia [TOM p169]",
        "What is shark mouth?|Corners of the mouth curve downward [TOM p169]",
        "Occlusion?|Crowding of anterior teeth and crossbite [TOM p169]",
        "Palate?|Deep palatal vault [TOM p169]",
        "Which measurement of the head is preserved?|The occipitofrontal circumference [TOM p169]",
        "Treatment?|Growth hormone, high calorie diet and limb lengthening or shoe lift [TOM p169]"
    ]),

    _topic("distal_arthrogryposis", "Distal Arthrogryposis Syndrome", _SHORT, [
        "Arthrogryposis: congenital contractures in two or more parts of the body (TOM p169).",
        "Distal type: autosomal dominant, distal limbs, no primary nerve or muscle disease (TOM p169).",
        "Stiff thumbs and fingers, bowed legs, varus heel (TOM p169).",
        "Whistling face: small mouth with puckered lips (TOM p169).",
        "Skull film: beaten silver appearance (TOM p169)."
    ], "Plan for a small mouth and stiff hands: access and home care are both difficult (extra). The whistling face is the oral sign to know (TOM p169).", [
        _lq([("S", "(a) Distal arthrogryposis syndrome; (b) Whistling face."),
             ("B", "(1) Define arthrogryposis; (2) Inheritance; (3) Joints affected; (4) Skull film; (5) Treatment.")],
            [("Arthrogryposis", "used to describe multiple congenital contracture that affects two or more different parts of the body", "TOM p169"),
             ("Distal arthrogryposis", "Distal arthrogryposis is a group of autosomal dominant disorders which involve distal part of limb without a primary neurological and/or muscle disorder.", "TOM p169")]),
        _sec("2. Pathogenesis and Clinical Features", """*(TOM p169)*
* **Pathogenesis:** fibrosis of the affected muscles; thick, short periarticular capsule and ligaments.
* **Joints:** many contracted at birth; stiff metacarpophalangeal and interphalangeal joints of the thumb and all four fingers of both hands; forefoot adduction, mild **varus of the heel**, bowed legs.
* **Face:** pinched nose, squint, hypertelorism, tight skin.
* **Muscle** replaced by fibrous tissue; sutures closed."""),
        _sec("3. Oral, Radiographic Features and Management", """*(TOM p169)*
* **Whistling face:** small mouth, puckered lips.
* Micrognathia, hypoplastic mandible.
* **Microdontia** of all deciduous teeth; carious root stumps in the case described.
* **Skull:** frontal bossing, **beaten silver** appearance.
* **Chest:** hypoplastic second, third and fourth ribs; bowed humerus.
* **Greenstick (torus) fracture:** cortical break.
* **Management:** physiotherapy."""),
    ], [
        _cmp("Beaten Silver or Beaten Metal Skull (TOM p155, p163, p169)", "Syndrome|Clue beside the skull", "Crouzon|Proptosis, normal hands", "Apert|Fused fingers", "Distal arthrogryposis|Stiff fingers, whistling face"),
        _cmp("Mouth Signs of Syndromes (TOM p156, p163, p169)", "Syndrome|Mouth", "Distal arthrogryposis|Whistling, puckered", "Russell-Silver|Shark mouth", "Apert|Trapezoid lip", "Treacher Collins|Macrostomia"),
    ], "Whistling face with puckered lips, and a hand with fixed bent fingers.", [
        "Define arthrogryposis.|Multiple congenital contractures in two or more parts of the body [TOM p169]",
        "Full term AMC?|Arthrogryposis multiplex congenita [TOM p169]",
        "Inheritance of the distal type?|Autosomal dominant [TOM p169]",
        "Which part of the limb?|The distal part [TOM p169]",
        "Is there a primary nerve or muscle disease?|No [TOM p169]",
        "Two changes that stiffen the joint?|Fibrosis of muscle and short thick capsule and ligaments [TOM p169]",
        "Which hand joints are stiff?|Metacarpophalangeal and interphalangeal [TOM p169]",
        "What is the whistling face?|Small mouth with puckered lips [TOM p169]",
        "Size of the deciduous teeth?|Small: generalized microdontia [TOM p169]",
        "Jaw finding?|Micrognathia with a hypoplastic mandible [TOM p169]",
        "Skull film?|Beaten silver appearance [TOM p169]",
        "Which ribs are hypoplastic?|Second, third and fourth [TOM p169]",
        "What is a greenstick fracture here?|Cortical break of an old torus fracture [TOM p169]",
        "Treatment?|Physiotherapy [TOM p169]"
    ]),

    _topic("lingual_depression", "Lingual Mandibular Bone Depression: Three Variants (Stafne Bone Cavity)", _LONG, [
        "Concavity of the lingual surface of the mandible with an intact cortex; not a true cyst (DMR p863).",
        "Variants: lingual posterior, lingual anterior, medial ramus (DMR p863).",
        "Lies below the canal and in front of the angle; 1 to 3 cm (DMR p865).",
        "Males; no symptoms; found by chance (DMR p863, p865).",
        "No treatment (DMR p865)."
    ], "Read the canal. A dark area below it is a gland depression; one above it is likely an odontogenic cyst (DMR p865).", [
        _lq([("L", "Describe lingual salivary gland depression of the mandible and its differential diagnosis."),
             ("S", "(a) Stafne bone cyst; (b) Variants of lingual mandibular bone depression; (c) Radiographic features of static bone cavity."),
             ("B", "(1) Synonyms; (2) Why it is not a cyst; (3) Size; (4) Relation to the canal; (5) Glands responsible.")],
            [("Lingual mandibular bone depression", "Lingual mandibular bone depressions represent a group of concavities in the lingual surface of the mandible, where the depression is lined with an intact outer cortex.", "DMR p863"),
             ("Why not a cyst", "It is not a true cyst because there is no epithelial lining present.", "DMR p863")]),
        _sec("2. Names and Variants", """**Synonyms** *(DMR p863)*: lingual mandibular bone depression, developmental salivary gland defect, Stafne bone cyst, static bone cavity, latent bone cyst.

| Variant | Site | Gland |
| :--- | :--- | :--- |
| **Lingual posterior (LP)** | Submandibular gland fossa, near the lower border | Submandibular |
| **Lingual anterior (LA)** | Near the apices of the bicuspids or cuspids, above the mylohyoid | Sublingual |
| **Medial ramus (MR)** | Medial surface of the ascending ramus; very rare | Parotid |

*(DMR p863, p865)*"""),
        _sec("3. Clinical Features", """*(DMR p863, p865)*
* **Males** more often.
* Asymptomatic and almost impossible to palpate.
* Found by chance on a radiograph."""),
        _sec("4. Radiographic Features", """*(DMR p865)*
* **Round, ovoid or lobulated radiolucency, 1 to 3 cm.**
* **LP:** **below the inferior alveolar canal** and anterior to the angle, at the antegonial notch; may involve the lower border.
* **Margin:** dense sclerotic line of variable width, thicker **above**, because the rays pass tangentially through the thick walls. Less distinct in the LA variant.
* **CT:** tissue of fat density without gland, or tissue continuous with the salivary gland."""),
        _sec("5. Differential Diagnosis and Management", """* **Odontogenic cysts:** center **above** the canal *(DMR p865)*.
* **LA variant** lies above the canal, so odontogenic lesions must be considered *(DMR p865)*.
* A closed cavity must be told from ossifying fibroma, an angular process or a peripheral osteoma *(DMR p864, figure legend)*.
* **Management:** no treatment *(DMR p865)*.

See also the salivary gland topic Developmental Salivary Gland Defect."""),
    ], [
        _cmp("Stafne Cavity versus Odontogenic Cyst (DMR p863-865)", "Point|Stafne cavity|Odontogenic cyst", "Relation to canal|Below|Above", "Lining|None|Epithelium", "Treatment|None|Surgery (extra)"),
        _cmp("Three Variants (DMR p863)", "Variant|Gland", "Lingual posterior|Submandibular", "Lingual anterior|Sublingual", "Medial ramus|Parotid"),
    ], "Mandible with the inferior alveolar canal, the posterior depression below it near the angle, the anterior one at the premolar apices, the ramus one, and a cross-section with the gland in the hollow.", [
        "Define lingual mandibular bone depression.|Concavity in the lingual surface of the mandible lined by an intact outer cortex [DMR p863]",
        "Three other names?|Stafne bone cyst, static bone cavity and latent bone cyst [DMR p863]",
        "Why is it not a true cyst?|It has no epithelial lining [DMR p863]",
        "Three variants?|Lingual posterior, lingual anterior and medial ramus [DMR p863]",
        "Which gland with each?|Submandibular, sublingual and parotid [DMR p863]",
        "Sex?|Males more [DMR p863]",
        "Symptoms?|None [DMR p863]",
        "Relation to the canal?|Below it, anterior to the angle [DMR p865]",
        "Size?|1 to 3 cm [DMR p865]",
        "Where is the margin thicker?|On the superior aspect [DMR p865]",
        "Why is the margin so dense?|Rays pass tangentially through the thick walls [DMR p865]",
        "What does CT show?|Fat density or tissue continuous with the salivary gland [DMR p865]",
        "How is an odontogenic cyst told apart?|Its center lies above the canal [DMR p865]",
        "Which variant can mimic an odontogenic lesion?|The lingual anterior variant [DMR p865]",
        "Treatment?|None [DMR p865]"
    ]),
]
