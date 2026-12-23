# -*- coding: utf-8 -*-
"""
Oral Medicine and Radiology Pro - Part A: Oral Medicine
TOM Reference Chapter 20: Diseases of Lip (PDF pages 547-560)

Essay topics:
1. Development, Anatomy and Classification of Lip Disorders
2. Congenital Lip Pits, Commissural Pits and Double Lip
3. Cleft Lip and Palate: Development and Etiology
4. Cleft Lip and Palate: Classification and Clinical Features
5. Cleft Lip and Palate: Radiographic Features and Management
6. Glandular Cheilitis
7. Granulomatous Cheilitis
8. Angular Cheilitis
9. Contact, Eczematous and Drug-induced Cheilitis
10. Actinic Cheilitis
11. Exfoliative and Plasma Cell Cheilitis
12. Carcinoma of the Lip
13. Chapping, Actinic Elastosis and Caliber Persistent Artery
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


_CAT = "Oral Medicine: Tongue, Lip and TMJ"
_PRED = "### Likely Questions (Predicted - No Past University Papers in Workspace)"
_BOOK = "### Likely Questions (The Textbook's Own Questions, p560, Marked TB; Others Predicted)"
_VIEW = "View the vector diagram in the **Diagrams & Spotters** tab."

CHAPTERS = [
    {
        "id": "om_m20_lip_anatomy",
        "title": "Development and Anatomy of the Lip; Classification of Lip Disorders",
        "badge": "Short Essay Model",
        "category": _CAT,
        "reading_time": "7 min read",
        "key_points": [
            "Two medial nasal processes merge in the 6th week to form the intermaxillary segment (TOM p547).",
            "Upper lip: one-third medial nasal process, two-thirds maxillary process (TOM p547).",
            "The vermilion zone has no hair or sweat glands and few sebaceous glands (TOM p548).",
            "Center of the lower lip drains to the submental node, the rest to the submandibular nodes (TOM p548).",
            "Disorders: developmental, cheilitis, carcinoma, miscellaneous (TOM p547)."
        ],
        "clinical_pearl": "Creamy yellow dots along the vermilion are sebaceous glands (Fordyce's spots), a normal finding and not a lesion to treat (TOM p548; the advice is extra).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": _BOOK + """
* **Long Essay (15 Marks):** TB (first part): Classify lip disorders. Add a note on the development and anatomy of the lip.
* **Short Notes (5 Marks each):** (a) Development of the lip; (b) Vermilion zone; (c) Classification of lip disorders; (d) Classification of cheilitis.
* **Brief Answers (2 Marks each):** (1) Philtrum; (2) Labiomental groove; (3) Lymphatic drainage of the lower lip; (4) Fordyce's spots; (5) Intermaxillary segment."""
            },
            {
                "title": "2. Development",
                "content": """### Steps *(TOM p547)*
1. **6th week of intrauterine life:** two **medial nasal processes** merge in the midline to form the **intermaxillary segment**, which gives the center of the upper lip.
2. In the adult this center is the **philtrum**, bounded by two vertical ridges under the nostrils.
3. The lateral part of the upper lip comes from the **maxillary process**. If the fissure between them is not covered by epithelium and fused, a **cleft** may form.
4. Final share: **one-third medial nasal process, two-thirds maxillary process**."""
            },
            {
                "title": "3. Anatomy",
                "content": """### Landmarks *(TOM p547-548)*
| Landmark | What it is | Why it matters |
| :--- | :--- | :--- |
| **Lips** | Fleshy folds, skin outside and mucosa inside, from the lower end of the nose to the upper end of the chin | Inner surface has profuse salivary glands: site of cheilitis glandularis |
| **Red margin** | Mucocutaneous junction where the lips close | Commonest site of lip carcinoma (p558) |
| **Vermilion zone** | Transitional zone between skin and mucosa; no hair or sweat glands, few sebaceous glands | Dries and burns in the sun |
| **Fordyce's spots** | Creamy yellow sebaceous glands at the vermilion border | Normal variation |
| **Nasolabial groove** | Separates upper lip from cheek | Boundary |
| **Labiomental groove** | Separates lower lip from chin; convex superiorly | Boundary |
| **Oral commissure** | Angle where the lips meet | Site of commissural pits and angular cheilitis |
| **Philtrum** | Midline depression of the upper lip to the nose | From the intermaxillary segment |

**Content:** orbicularis oris (striated muscle), superficial fascia and submucosa. Skin has sweat glands, hair and sebaceous glands. Numerous dermal papillae with rich capillaries give the reddish pink color *(TOM p547)*.

### Supply *(TOM p548)*
* **Arteries:** submental artery to the lower lip; inferior and superior labial arteries (as printed) to the upper lip.
* **Veins:** anterior facial vein and branches.
* **Lymph:** central lower lip to the **submental** node; the rest to the **submandibular** nodes.
* **Nerves:** mental nerve and superior labial nerve."""
            },
            {
                "title": "4. Classification of Lip Disorders",
                "content": """### Classification *(TOM p547)*
1. **Developmental:** congenital lip pits, commissural lip pits, double lip, cleft lip and cleft palate.
2. **Cheilitis:** glandular, granulomatous, angular, contact, eczematous, actinic, exfoliative, plasma cell, due to drugs.
3. **Carcinoma of the lip.**
4. **Miscellaneous:** chapping, actinic elastosis, lip ulcers due to caliber persistent artery."""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **One-third nose, two-thirds maxilla** *(TOM p547)*.
* **Middle to the chin node, sides to the jaw node** *(TOM p548)*.

**Must-draw:** Front view of the lips with landmarks and drainage, and the processes that form them. """ + _VIEW
            }
        ],
        "comparisons": [
            _cmp("Skin, Vermilion and Mucosa of the Lip (TOM p547-548)", "Feature|Skin|Vermilion|Mucosa",
                 "Hair and sweat glands|Present|Absent|Absent (extra)",
                 "Sebaceous glands|Present|Few|Fordyce's spots at the border",
                 "Salivary glands|Absent (extra)|Not stated|Profuse"),
        ],
        "must_draw": "Front view of the lips: philtrum, vermilion zone, commissure, nasolabial and labiomental grooves, arrows to submental and submandibular nodes; inset of medial nasal and maxillary processes.",
        "viva_questions": _vq(
            "Which processes merge to form the intermaxillary segment?|The two medial nasal processes [TOM p547]",
            "In which week does this occur?|Sixth week of intrauterine life [TOM p547]",
            "What does the center of the upper lip become?|The philtrum [TOM p547]",
            "What share of the upper lip comes from the maxillary process?|Two-thirds [TOM p547]",
            "Which muscle forms the lip?|Orbicularis oris [TOM p547]",
            "What is the labiomental groove?|The groove between the lower lip and chin, convex superiorly [TOM p547]",
            "What is absent in the vermilion zone?|Hair and sweat glands [TOM p548]",
            "What are Fordyce's spots?|Sebaceous glands seen as creamy yellow dots [TOM p548]",
            "Lymph drainage of the central lower lip?|Submental node [TOM p548]",
            "Nerves of the lips?|Mental nerve and superior labial nerve [TOM p548]",
            "Name the four groups of lip disorders.|Developmental, cheilitis, carcinoma and miscellaneous [TOM p547]",
            "How many types of cheilitis are listed?|Nine [TOM p547]"
        )
    },
    {
        "id": "om_m20_lip_pits_double_lip",
        "title": "Congenital Lip Pits, Commissural Pits and Double Lip",
        "badge": "Short Essay Model",
        "category": _CAT,
        "reading_time": "7 min read",
        "key_points": [
            "Congenital lip pits: paramedian, lower lip vermilion, autosomal dominant, females (TOM p548).",
            "Van der Woude's syndrome: cleft lip, cleft palate and congenital lip pits (TOM p548).",
            "Commissural pits: failed fusion of maxillary and mandibular processes; males (TOM p548).",
            "Double lip: excess tissue on the inner upper lip; cupid bow appearance (TOM p549).",
            "Ascher's syndrome: double lip, blepharochalasis, non-toxic thyroid enlargement (TOM p549)."
        ],
        "clinical_pearl": "When you see lower lip pits, look at the palate and ask about the family: the pits may be the only sign of a cleft syndrome in a parent (TOM p548; the advice is extra).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": _PRED + """
* **Long Essay (15 Marks):** Describe the developmental disorders of the lip other than clefts.
* **Short Notes (5 Marks each):** (a) Congenital lip pits; (b) Commissural pits; (c) Double lip; (d) Van der Woude's syndrome; (e) Ascher's syndrome.
* **Brief Answers (2 Marks each):** (1) Popliteal pterygium syndrome; (2) Cupid bow appearance; (3) Blepharochalasis; (4) Size of lip pits; (5) Syngnathia.

### Formal Verbatim Definitions
> **Commissural pits (TOM p548):** "Commissural lip pits are mucosal invagination occurring at the vermilion border of lip."

> **Double lip (TOM p549):** "It is an anomaly characterized by a fold of excess tissue on the inner mucosal surface of the lip.\""""
            },
            {
                "title": "2. Congenital Lip Pits",
                "content": """### Paramedian Lip Pit, Congenital Fistula *(TOM p548)*
* **Etiopathogenesis:** autosomal dominant; notching of the lip at an early stage with fixation of tissue at the base; or incomplete union of the embryonic sulci, leaving **persistent lateral sulci** on the mandibular arch.
* **Sex:** females.
* **Site:** vermilion border on either side of the midline, mostly the **lower lip**; unilateral or bilateral.
* **Size:** up to **3 to 4 mm** in diameter and **2 cm** deep.
* **Appearance:** swollen lip accentuates the pit.
* **Palpation:** sparse mucus from the base, from the underlying minor salivary glands.

### Syndromes *(TOM p548)*
* **Van der Woude's:** cleft lip, cleft palate, congenital lip pits.
* **Popliteal pterygium:** popliteal webbing (pterygia), cleft lip or palate, genital abnormalities, congenital bands joining the jaws (syngnathia).

**Diagnosis:** clinical. **Management:** surgical excision for cosmetic purpose."""
            },
            {
                "title": "3. Commissural Pits",
                "content": """### Features *(TOM p548-549)*
* **Pathogenesis:** failure of normal fusion of the maxillary and mandibular processes; autosomal dominant.
* **Who:** males; black people more than white.
* **Site:** corner of the mouth on the vermilion surface; unilateral or bilateral. If unilateral, on the **right** side.
* **Size:** shallow dimple to a tract of **4 mm**, tissue slightly raised above the opening.
* **Palpation:** squeezing gives a small amount of saliva.
* **Differential:** congenital lip pit, which may go with a facial or palatal cleft.
* **Management:** excision only in severe cases with excess secretion and secondary infection."""
            },
            {
                "title": "4. Double Lip",
                "content": """### Features *(TOM p549)*
* Congenital, or acquired from trauma.
* **Pathogenesis:** the sulcus between the **pars glabrosa and pars villosa** persists, in the 2nd or 3rd **week** of gestation (as printed).
* **Site:** inner aspect of the upper lip.
* **Sign:** when the lip is tensed it resembles a **cupid bow**.
* **Ascher's syndrome:** double lip, **blepharochalasis** (tissue between eyebrow and upper lid edge droops loosely over the lid margin) and **non-toxic thyroid enlargement**.
* **Management:** surgical excision."""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **Lip, lid, thyroid:** Ascher *(TOM p549)*.
* **Pits beside the midline go with clefts; pits at the corners do not** *(TOM p548-549)*.

**Must-draw:** Three mouths: paramedian pits, commissural pits and double lip. """ + _VIEW
            }
        ],
        "comparisons": [
            _cmp("Congenital Lip Pits versus Commissural Pits (TOM p548-549)", "Feature|Congenital lip pit|Commissural pit",
                 "Site|Beside the midline, lower lip|Corner of the mouth",
                 "Sex|Females|Males",
                 "Fault|Persistent lateral sulci of the mandibular arch|Maxillary and mandibular processes do not fuse",
                 "Size|3 to 4 mm wide, up to 2 cm deep|Dimple to 4 mm tract",
                 "Clefts|Associated|Not associated",
                 "Secretion|Mucus|Saliva"),
        ],
        "must_draw": "Three front views: lower lip with two paramedian pits; pits at both commissures; tensed upper lip with a second fold, the cupid bow.",
        "viva_questions": _vq(
            "Give synonyms of congenital lip pits.|Paramedian lip pit and congenital fistula [TOM p548]",
            "How are they inherited?|Autosomal dominant [TOM p548]",
            "Where are they usually seen?|Vermilion border of the lower lip, beside the midline [TOM p548]",
            "How large can they be?|3 to 4 mm wide and as deep as 2 cm [TOM p548]",
            "What are the parts of Van der Woude's syndrome?|Cleft lip, cleft palate and congenital lip pits [TOM p548]",
            "What is syngnathia?|Congenital bands connecting the upper and lower jaws [TOM p548]",
            "What causes commissural pits?|Failed fusion of maxillary and mandibular processes [TOM p548]",
            "On which side are unilateral commissural pits?|The right side [TOM p548]",
            "What is double lip?|A fold of excess tissue on the inner mucosal surface of the lip [TOM p549]",
            "What appearance does a tensed double lip show?|Cupid bow [TOM p549]",
            "Name the triad of Ascher's syndrome.|Double lip, blepharochalasis and non-toxic thyroid enlargement [TOM p549]",
            "What is blepharochalasis?|Drooping tissue between the eyebrow and the upper lid edge, hanging over the lid margin [TOM p549]",
            "Treatment of double lip?|Surgical excision [TOM p549]"
        )
    },
    {
        "id": "om_m20_cleft_development",
        "title": "Cleft Lip and Cleft Palate: Development and Etiology",
        "badge": "Short Essay Model",
        "category": _CAT,
        "reading_time": "8 min read",
        "key_points": [
            "Clefts are a deficiency of tissue, not merely displacement (TOM p549).",
            "Unilateral cleft lip: maxillary process does not fuse with the medial nasal process (TOM p549).",
            "Primary palate clefts lie in front of the incisive foramen, secondary behind it (TOM p550).",
            "The secondary palate closes one week later in females (TOM p550).",
            "Heredity is one of the most important etiological factors (TOM p550)."
        ],
        "clinical_pearl": "Use the incisive foramen as the landmark. In front of it is lip and alveolus, behind it palatal shelves (TOM p550).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": _BOOK + """
* **Long Essay (15 Marks):** TB: Write in detail about definition, development, etiology, classification, clinical features and management of cleft lip.
* **Short Notes (5 Marks each):** (a) Development of cleft lip; (b) Etiology of cleft lip and palate; (c) Clefts of the primary and secondary palate.
* **Brief Answers (2 Marks each):** (1) Harelip; (2) Median cleft lip; (3) Incisive foramen as a landmark; (4) Why isolated cleft palate is commoner in females; (5) Riboflavin and clefts.

### Formal Verbatim Definitions
> **Cleft lip (TOM p549):** "It is a birth defect that results in a unilateral or bilateral opening in the upper lip between the mouth and the nose."

> **Cleft palate (TOM p549):** "Cleft palate is a birth defect characterized by an opening in the roof of the mouth caused by a lack of tissue development."

It is a wedge-shaped defect in which two parts of the lip fail to fuse into a single structure *(TOM p549)*."""
            },
            {
                "title": "2. Development of Cleft Lip",
                "content": """### Types and Mechanism *(TOM p549)*
| Cleft | Mechanism | Result |
| :--- | :--- | :--- |
| **Unilateral** | Epithelial bridge fails for lack of mesoderm; the maxillary process of one side does not meet the medial nasal process; or mesoderm does not penetrate the ectodermal grooves and the ectoderm breaks down | Lip split into medial and lateral parts; nasal floor open to the mouth; hypoplastic maxilla on the cleft side; columella to the normal side; ala displaced laterally, posteriorly and inferiorly |
| **Bilateral** | Medial mass grows down between the two maxillary processes | Central alveolar arch rotated anteriorly and superiorly |
| **Median, upper lip** | Medial nasal processes fail to merge, partly or completely | Inhibits tongue migration, which may then prevent alignment and fusion of the palatal shelves |
| **Median, mandibular lip** | Mesenchymal masses of the mandibular processes fail to merge at **5 weeks** | Rare |"""
            },
            {
                "title": "3. Development of Cleft Palate",
                "content": """### Primary and Secondary Palate *(TOM p550)*
* **Primary palate:** cleft **anterior** to the incisive foramen; failure of the lateral palatine process to fuse with the median palatine process.
* **Secondary palate:** cleft **posterior** to the incisive foramen; the lateral palatine processes fail, partly or completely, to meet, fuse and merge.
* **Both:** the three palatine processes fail to grow or to fuse with the nasal septum and each other.
* **Why shelves fail:** lack of force, interference by the tongue, disparity in the size of parts.
* **Muscles:** soft palate muscles are hypoplastic and insert in the posterior margin of the hard palate instead of the midline raphe.
* **Sex:** the secondary palate closes **one week later in females**, which may explain more isolated clefts in them."""
            },
            {
                "title": "4. Etiology",
                "content": """### Causes *(TOM p550)*
1. **Hereditary:** one of the most important.
2. **Genetic:** single mutant gene with a large effect, or polygenic inheritance.
3. **Nutritional:** **riboflavin** deficient diet.
4. **Developmental:** physiological, emotional and traumatic stress.
5. **Defective vascular supply:** ischemia.
6. **Mechanical:** size of the tongue prevents union.
7. **Infection** and lack of inherent developmental force.
8. **Miscellaneous:** steroid therapy in pregnancy, alcohol, toxins in the circulation."""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **Missing, not moved:** clefts lack tissue *(TOM p549)*.
* **Girls close late:** isolated cleft palate *(TOM p550)*.

**Must-draw:** The facial processes with the line of each cleft, and the palate divided at the incisive foramen. """ + _VIEW
            }
        ],
        "comparisons": [
            _cmp("Primary versus Secondary Palate Cleft (TOM p550)", "Feature|Primary palate|Secondary palate",
                 "Position|Anterior to the incisive foramen|Posterior to the incisive foramen",
                 "Failure|Lateral with median palatine process|Lateral palatine processes with each other",
                 "Sex|Males (cleft lip)|Females (isolated)"),
        ],
        "must_draw": "Face of the embryo with medial nasal, lateral nasal and maxillary processes and dotted cleft lines; palate from below with the incisive foramen dividing primary from secondary palate.",
        "viva_questions": _vq(
            "Define cleft lip.|A birth defect with a unilateral or bilateral opening in the upper lip between mouth and nose [TOM p549]",
            "Define cleft palate.|A birth defect with an opening in the roof of the mouth from lack of tissue development [TOM p549]",
            "Which processes fail to fuse in unilateral cleft lip?|Maxillary process and medial nasal process [TOM p549]",
            "To which side is the columella displaced?|The normal side [TOM p549]",
            "What happens to the ala on the cleft side?|Displaced laterally, posteriorly and inferiorly [TOM p549]",
            "What causes median cleft of the upper lip?|The medial nasal processes fail to merge [TOM p549]",
            "When does the median cleft of the lower lip arise?|At 5 weeks of intrauterine life [TOM p549]",
            "Which landmark divides primary from secondary palate?|Incisive foramen [TOM p550]",
            "Why is isolated cleft palate commoner in females?|Their secondary palate closes one week later [TOM p550]",
            "Where do soft palate muscles insert in a cleft?|Posterior margin of the hard palate instead of the midline raphe [TOM p550]",
            "Which vitamin deficiency is linked with clefts?|Riboflavin [TOM p550]",
            "Which drug in pregnancy is linked?|Steroids [TOM p550]",
            "Name a mechanical cause.|Size of the tongue preventing union [TOM p550]"
        )
    },
    {
        "id": "om_m20_cleft_classification",
        "title": "Cleft Lip and Cleft Palate: Classification and Clinical Features",
        "badge": "15-Mark Essay Model",
        "category": _CAT,
        "reading_time": "9 min read",
        "key_points": [
            "Veau: four classes for the lip and four for the palate (TOM p550).",
            "Kernahan and Stark classify by primary and secondary palate (TOM p550).",
            "Clefts are commoner in males and on the left, 70 percent (TOM p550).",
            "Speech defect with labial letters B, F, M, P and V (TOM p550).",
            "Pierre Robin: micrognathia, cleft palate and glossoptosis (TOM p552)."
        ],
        "clinical_pearl": "A child with a cleft palate and a small jaw is an airway risk: the tongue can lodge in the defect (TOM p552).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": _BOOK + """
* **Long Essay (15 Marks):** TB (part): Write in detail about the classification and clinical features of cleft lip. Add cleft palate.
* **Short Notes (5 Marks each):** (a) Veau's classification; (b) Kernahan and Stark classification; (c) Clinical features of cleft palate; (d) Pierre Robin syndrome.
* **Brief Answers (2 Marks each):** (1) Side and sex; (2) Harelip; (3) Class III cleft palate of Veau; (4) Letters affected; (5) Syndromes with cleft palate."""
            },
            {
                "title": "2. Classification",
                "content": """### First Classification *(TOM p550)*
Unilateral incomplete; unilateral complete; bilateral incomplete; bilateral complete.

### Veau *(TOM p550)*
| Class | Cleft lip | Cleft palate |
| :--- | :--- | :--- |
| **I** | Unilateral notch of the vermilion, not into the lip | Soft palate only |
| **II** | Unilateral notch with cleft into the lip, not the nasal floor | Soft and hard palate, not the alveolus |
| **III** | Unilateral cleft into the floor of the nose | Soft and hard palate and alveolus of one side |
| **IV** | Any bilateral cleft, complete or incomplete | Soft and hard palate and alveolus on both sides of the premaxilla |

### Kernahan and Stark *(TOM p550)*
1. Unilateral incomplete cleft of the primary palate.
2. Complete cleft of the primary palate ending at the incisive foramen.
3. Bilateral complete cleft of the primary palate.
4. Incomplete isolated cleft of the secondary palate.
5. Complete cleft of the secondary palate: soft and hard palate.
6. Unilateral complete cleft of the primary and secondary palate.
7. Bilateral complete cleft of the primary and secondary palate.
8. Incomplete cleft of the primary and incomplete cleft of the secondary palate."""
            },
            {
                "title": "3. General Features and Cleft Lip",
                "content": """### General *(TOM p550)*
* **Sex:** males; isolated cleft palate more in females.
* **Side:** left in **70 percent**. Clefts of the mandibular lip or jaw are rare.
* **Appearance:** large defect opening directly into the nasal cavity.
* **Teeth:** missing, deformed, displaced or divided, giving supernumerary teeth.

### Cleft Lip *(TOM p550, p552)*
* **Nose:** distorted, pulled toward the attached side.
* **Harelip:** used here only for a **median** cleft, as in the rabbit.
* **Incomplete:** extends toward but not up to the nostril; upper part fused normally.
* **Complete:** into the nostril; palate commonly involved; nostril flat and wide.
* **Symptoms:** difficulty in sucking; defective speech with **B, F, M, P, V**.
* **Tongue:** a soft tissue mass between the bone ends unites tongue to lip and binds it down (printed under cleft lip; it seems to describe the mandibular cleft)."""
            },
            {
                "title": "4. Cleft Palate",
                "content": """### Features *(TOM p552)*
* **Site:** hard and soft palate, or soft alone. The whole premaxilla may be missing: the cleft then looks midline.
* **Extent:** from the uvula to the alveolar ridge on one or both sides.
* **Eating and drinking:** regurgitation through the nose.
* **Speech:** serious, worse with mental trauma.
* **Smell:** defective, as oral organisms contaminate the nasal mucosa.
* **Teeth:** alveolar cleft disturbs the dental lamina: upper lateral incisors small, absent or duplicate; **crossbite** from medial collapse of the premaxilla.
* **Airway** problems, especially with other anomalies.

### Associated Anomalies *(TOM p552)*
Congenital heart disease, polydactyly, syndactyly, hydrocephalus, microcephalus, clubfoot, supernumerary ear, spina bifida, hypertelorism, mental deficiency.

### Syndromes *(TOM p552)*
* **Pierre Robin** (commonest): micrognathia, cleft palate, **glossoptosis**; the tongue may lodge in the defect.
* Goldenhar, median cleft face, oral facial digital, "Pert's" (Apert), Nager, otopalatodigital, Down's and Marfan's syndromes."""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **Left, male, lip; female, palate** *(TOM p550)*.
* **Veau climbs:** vermilion, lip, nose, both sides *(TOM p550)*.

**Must-draw:** Veau's four lip classes and four palate classes. """ + _VIEW
            }
        ],
        "comparisons": [
            _cmp("Incomplete versus Complete Cleft Lip (TOM p550)", "Feature|Incomplete|Complete",
                 "Extent|Short of the nostril|Into the nostril",
                 "Palate|Not stated|Commonly involved",
                 "Nostril|Not stated|Flattened and widened"),
            _cmp("Cleft Lip versus Cleft Palate (TOM p550-552)", "Feature|Cleft lip|Cleft palate",
                 "Sex|Males|Females when isolated",
                 "Main problem|Sucking; labial letters|Nasal regurgitation, speech, smell",
                 "Repair|Cheiloplasty|Palatoplasty"),
        ],
        "must_draw": "Top row: Veau lip classes I to IV on front views. Bottom row: Veau palate classes I to IV on palatal views, with the incisive foramen marked.",
        "viva_questions": _vq(
            "What is Veau class I cleft lip?|Unilateral notching of the vermilion border not extending into the lip [TOM p550]",
            "What is Veau class III cleft lip?|Unilateral cleft extending into the floor of the nose [TOM p550]",
            "What is Veau class IV cleft lip?|Any bilateral cleft, complete or incomplete [TOM p550]",
            "What is Veau class II cleft palate?|Soft and hard palate but not the alveolus [TOM p550]",
            "On what do Kernahan and Stark base their classes?|Clefts of the primary and secondary palate [TOM p550]",
            "Which side is commoner?|Left, 70 percent [TOM p550]",
            "Which letters are defective?|B, F, M, P and V [TOM p550]",
            "Why is it called harelip?|The rabbit normally has a cleft in the middle of its lip [TOM p550]",
            "How does a complete cleft lip differ?|It extends into the nostril, often with the palate [TOM p550]",
            "Why is smell defective in cleft palate?|Oral organisms contaminate the nasal mucosa [TOM p552]",
            "Which tooth is most affected?|Maxillary lateral incisor [TOM p552]",
            "Name the triad of Pierre Robin syndrome.|Micrognathia, cleft palate and glossoptosis [TOM p552]",
            "Why does crossbite occur?|Medial collapse of the premaxilla [TOM p552]",
            "Name associated anomalies.|Congenital heart disease, polydactyly, hydrocephalus, clubfoot, spina bifida [TOM p552]"
        )
    },
    {
        "id": "om_m20_cleft_management",
        "title": "Cleft Lip and Cleft Palate: Radiographic Features and Management",
        "badge": "Short Essay Model",
        "category": _CAT,
        "reading_time": "7 min read",
        "key_points": [
            "Films show missing, supernumerary, malformed and displaced teeth (TOM p552).",
            "The commonest missing tooth is the maxillary lateral incisor (TOM p552).",
            "Rule of tens: 10 weeks, 10 pounds, 10 g hemoglobin (TOM p553).",
            "Obturator between the 3rd and 9th months (TOM p553).",
            "Palate closed at about one year, in one or two stages (TOM p553)."
        ],
        "clinical_pearl": "Take the obturator impression while the infant is already under general anesthesia for the lip repair (TOM p553).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": _BOOK + """
* **Long Essay (15 Marks):** TB (part): Describe the management of cleft lip. Add the multidisciplinary care of cleft palate.
* **Short Notes (5 Marks each):** (a) Rule of tens; (b) Palatoplasty; (c) Radiographic features of cleft palate; (d) Role of the obturator.
* **Brief Answers (2 Marks each):** (1) Cheiloplasty; (2) Feeding plate; (3) Age for palatal closure; (4) Commonest missing tooth; (5) Cleft rhinoplasty."""
            },
            {
                "title": "2. Radiographic Features and Diagnosis",
                "content": """### What the Film Shows *(TOM p552-553)*
* Presence or absence of **unerupted teeth**; commonest missing: **maxillary lateral incisors**.
* **Supernumerary** teeth.
* Malformed, poorly positioned teeth in the cleft region or the whole maxilla.
* **Extent of the bony defect;** premaxilla and maxilla may be completely separate.

**Diagnosis:** clinical on lip and palate; a cleft through the alveolus is clear on the radiograph."""
            },
            {
                "title": "3. Management by Age",
                "content": """### Multidisciplinary Plan *(TOM p553)*
| Stage | Treatment | Purpose |
| :--- | :--- | :--- |
| **First weeks** | **Feeding plate** | Acts as an obturator, prevents nasal reflux |
| **10 weeks, 10 pounds, 10 g Hb** | **Cheiloplasty:** closure of the lip under general anesthesia; impression for the new obturator at the same time | Lip repair |
| **3rd to 9th month** | **Obturator** | Cross-arch stability and support; prevents collapse of the maxillary arch |
| **About 1 year** | **Palatoplasty:** one stage; or two stages, **soft palate first**, then hard palate | Closes the palate |
| **As needed** | **Bone grafting** | Closure of the palatal cleft |
| **Later** | Orthodontic therapy | Corrects malocclusion |
| **Later** | Cleft rhinoplasty | Nasal function and distortion |
| **Throughout** | Speech therapy; psychotherapy | Pronunciation; psychological support |"""
            },
            {
                "title": "4. Viva Pearls & Must-Draw",
                "content": """* **Ten, ten, ten** *(TOM p553)*.
* **Lip, plate, palate, bone, bite, nose** *(TOM p553)*.

**Must-draw:** Time line of treatment from birth to adolescence. """ + _VIEW
            }
        ],
        "comparisons": [
            _cmp("Cheiloplasty versus Palatoplasty (TOM p553)", "Feature|Cheiloplasty|Palatoplasty",
                 "Closes|Lip|Palate",
                 "Time|10 weeks, by the rule of tens|About one year",
                 "Stages|One|One, or soft then hard palate"),
        ],
        "must_draw": "Time line: feeding plate, cheiloplasty with the three tens, obturator from 3 to 9 months, palatoplasty at one year, bone graft, orthodontics, rhinoplasty, with speech therapy and psychotherapy along the base.",
        "viva_questions": _vq(
            "State the rule of tens.|10 weeks of age, 10 pounds of weight and 10 g of hemoglobin [TOM p553]",
            "What is cheiloplasty?|Surgical closure of the lip [TOM p553]",
            "When is the obturator worn?|Between the 3rd and 9th months [TOM p553]",
            "Why is an obturator used?|Cross-arch stability, support and to prevent arch collapse [TOM p553]",
            "When is the palate closed?|At about one year of age [TOM p553]",
            "Which part is closed first in two stages?|Soft palate [TOM p553]",
            "What is a feeding plate for?|To prevent nasal reflux and help early feeding [TOM p553]",
            "Commonest missing tooth?|Maxillary lateral incisor [TOM p552]",
            "What may be completely separated on the film?|Premaxilla and maxilla [TOM p552]",
            "When is the obturator impression made?|During lip closure under general anesthesia [TOM p553]",
            "Purpose of cleft rhinoplasty?|To improve nasal function and correct distortion [TOM p553]",
            "Which therapies continue alongside?|Speech therapy and psychotherapy [TOM p553]"
        )
    },
    {
        "id": "om_m20_glandular_cheilitis",
        "title": "Glandular Cheilitis (Cheilitis Glandularis)",
        "badge": "Short Essay Model",
        "category": _CAT,
        "reading_time": "6 min read",
        "key_points": [
            "Lower lip becomes enlarged, firm and finally everted (TOM p553).",
            "Types: simple, superficial suppurative (Baelz's), deep suppurative (TOM p553).",
            "Viscid mucus seeps from dilated red duct openings on pressure (TOM p553).",
            "Volkmann's cheilitis is the more severe suppurative form (TOM p553).",
            "Epidermoid carcinoma in 18 to 35 percent: vermilionectomy (TOM p553)."
        ],
        "clinical_pearl": "Evert the lower lip and press: beads of mucus at red pinpoint openings make the diagnosis (TOM p553).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definition",
                "content": _PRED + """
* **Long Essay (15 Marks):** Classify cheilitis. Describe glandular cheilitis in detail.
* **Short Notes (5 Marks each):** (a) Cheilitis glandularis; (b) Volkmann's cheilitis; (c) Baelz's disease; (d) Vermilionectomy.
* **Brief Answers (2 Marks each):** (1) Types of glandular cheilitis; (2) Malignant potential; (3) Myxadenitis labialis; (4) Etiology; (5) Sign on pressure.

### Formal Verbatim Definitions
> **Cheilitis (TOM p553):** "It is inflammation of lip."

> **Glandular cheilitis (TOM p553):** "It is an uncommon condition in which lower lip becomes enlarged, firm and finally everted.\""""
            },
            {
                "title": "2. Etiology and Types",
                "content": """### Etiology *(TOM p553)*
Chronic sun exposure; familial occurrence (heredity); inflammation of enlarged heterotopic salivary glands; dust, tobacco and emotional disturbance.

### Types (Historical) *(TOM p553)*
| Type | Other name | Features |
| :--- | :--- | :--- |
| **Simple** | | Multiple painless pinhead lesions, central depression, dilated canals |
| **Superficial suppurative** | **Baelz's disease** | Painless swelling, induration, crusting, superficial ulceration |
| **Deep suppurative** | Cheilitis glandularis apostematosa, **myxadenitis labialis** | Deep infection, abscess, fistula, scar |"""
            },
            {
                "title": "3. Clinical Features",
                "content": """### Features *(TOM p553)*
* **Age:** adults, sometimes children.
* **Site:** lower lip more than upper.
* **Swelling:** labial salivary glands enlarge and may be nodular.
* **Signs:** duct orifices inflamed and dilated, seen as **small red macules**.
* **Palpation:** viscid mucus seeps from the openings of the everted lip on pressure.
* **Volkmann's cheilitis:** more severe suppurative form; lip considerably and permanently enlarged; episodes of pain and tenderness; crust and scales hide the duct orifices.
* **Malignant change:** apparently premalignant; epidermoid carcinoma in **18 to 35 percent**."""
            },
            {
                "title": "4. Diagnosis and Management",
                "content": """* **Diagnosis:** everted hypertrophic lip with secretion on pressure *(TOM p553)*.
* **Vermilionectomy (lip shave)** or surgical stripping, because of the high incidence of malignancy; satisfactory cosmetic result *(TOM p553)*.
* **Excision of an elongated ellipse** when the lip is grossly enlarged *(TOM p554)*."""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **Simple, superficial, deep:** Baelz is superficial *(TOM p553)*.
* **Premalignant, unlike granulomatous cheilitis** *(TOM p553)*.

**Must-draw:** Everted lower lip with red duct openings and mucus, and a section of the three types. """ + _VIEW
            }
        ],
        "comparisons": [
            _cmp("Glandular versus Granulomatous Cheilitis (TOM p553-554)", "Feature|Glandular|Granulomatous",
                 "Tissue|Labial salivary glands|Granulomatous swelling of the lip",
                 "Pressure|Mucus from the ducts|No pitting; no mucus described",
                 "Malignancy|18 to 35 percent|Not described",
                 "Syndrome|None|Melkersson-Rosenthal",
                 "Treatment|Vermilionectomy|Triamcinolone injection, cheiloplasty"),
        ],
        "must_draw": "Everted swollen lower lip with rows of red dilated duct openings and drops of mucus; three small sections: dilated ducts, surface crust, deep abscess with fistula.",
        "viva_questions": _vq(
            "Define cheilitis.|Inflammation of the lip [TOM p553]",
            "Which lip is affected in glandular cheilitis?|The lower lip more often [TOM p553]",
            "Name the three types.|Simple, superficial suppurative and deep suppurative [TOM p553]",
            "What is Baelz's disease?|Superficial suppurative type [TOM p553]",
            "What is myxadenitis labialis?|Deep suppurative type, with abscess and fistula [TOM p553]",
            "What is Volkmann's cheilitis?|A more severe suppurative form with permanent enlargement [TOM p553]",
            "What happens on pressing the lip?|Viscid mucus seeps from the duct openings [TOM p553]",
            "How do the duct orifices look?|Small red macules [TOM p553]",
            "Is it premalignant?|Yes, epidermoid carcinoma in 18 to 35 percent [TOM p553]",
            "Name the etiological factors.|Sun, heredity, salivary gland inflammation, dust, tobacco, emotional disturbance [TOM p553]",
            "Treatment of choice?|Vermilionectomy or lip shave [TOM p553]",
            "What if the lip is grossly enlarged?|Excision of an elongated ellipse of tissue [TOM p554]"
        )
    },
    {
        "id": "om_m20_granulomatous_cheilitis",
        "title": "Granulomatous Cheilitis (Orofacial Granulomatosis)",
        "badge": "Short Essay Model",
        "category": _CAT,
        "reading_time": "7 min read",
        "key_points": [
            "Also Miescher's syndrome or cheilitis granulomatosa, described in 1945 (TOM p554).",
            "Diffuse, soft, non-pitting swelling, especially of the lower lip; later like hard rubber (TOM p554).",
            "Female predilection; adults and children (TOM p554).",
            "Part of Melkersson-Rosenthal syndrome (TOM p554).",
            "Triamcinolone 0.1 percent injected weekly for 7 to 10 weeks (TOM p554)."
        ],
        "clinical_pearl": "A swollen lip that does not go down with an antihistamine is not angioedema. Look for bowel and chest disease (TOM p554).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": _BOOK + """
* **Long Essay (15 Marks):** Describe the etiology, clinical features, differential diagnosis and management of orofacial granulomatosis.
* **Short Notes (5 Marks each):** (a) TB: Cheilitis granulomatosa; (b) Miescher's syndrome; (c) Differential diagnosis of diffuse lip swelling.
* **Brief Answers (2 Marks each):** (1) Systemic causes; (2) Melkersson-Rosenthal syndrome; (3) Consistency of the swelling; (4) Injection schedule; (5) How angioedema differs.

**Background** *(TOM p554)*: described in **1945 by Miescher**; unknown etiology; related to cheilitis glandularis only by clinical similarity."""
            },
            {
                "title": "2. Etiology",
                "content": """### Causes *(TOM p554)*
| Local | Systemic |
| :--- | :--- |
| Chronic oral or dental infection | Chronic granulomatous disease |
| Embedded foreign material | Crohn's disease |
| Allergy to cosmetics, foods, oral hygiene products, dental restorative materials | Sarcoidosis |
| | Tuberculosis |"""
            },
            {
                "title": "3. Clinical Features",
                "content": """### Features *(TOM p554)*
* **Age and sex:** adults and children; female predilection.
* **Swelling:** diffuse, especially the lower lip. Soft, **no pitting**; later firm like **hard rubber**.
* **Attack:** may bring fever, headache and even visual disturbance.
* **Function:** cosmetic problem; difficulty in eating, drinking, speaking.
* **Surface:** scaling, fissuring, vesicles or pustules in some.
* **Nodes:** regional nodes enlarged in some.
* **Skin and mucosa:** normal color or erythematous.
* **Melkersson-Rosenthal syndrome:** with fissured tongue and facial paralysis."""
            },
            {
                "title": "4. Differential Diagnosis",
                "content": """### How Others Differ *(TOM p554)*
| Condition | Point of difference |
| :--- | :--- |
| **Cheilitis glandularis** | Labial salivary glands involved |
| **Angioedema** | Recurrent; subsides with an antihistaminic |
| **Sarcoidosis** | Fatigue and lethargy |
| **Crohn's disease** | Gastrointestinal symptoms |
| **Lymphangioma** | Congenital |"""
            },
            {
                "title": "5. Management",
                "content": """### Treatment *(TOM p554)*
1. **Topical anesthetic gel** over the lesion.
2. **Triamcinolone acetonide 0.1 percent** injected into the lip, **weekly for 7 to 10 weeks**.
3. **Cheiloplasty:** surgical stripping of the lip.

**In-book wording:** the same paragraph first says injections "every few weeks may be effective", then gives the weekly schedule."""
            },
            {
                "title": "6. Viva Pearls & Must-Draw",
                "content": """* **Soft, then rubber** *(TOM p554)*.
* **Lip, tongue, face:** Melkersson-Rosenthal *(TOM p554)*.

**Must-draw:** Swollen lip profile, the Melkersson-Rosenthal triad, and the differential list. """ + _VIEW
            }
        ],
        "comparisons": [
            _cmp("Granulomatous Cheilitis versus Angioedema (TOM p554)", "Feature|Granulomatous cheilitis|Angioedema",
                 "Course|Persists; becomes firm|Recurrent, subsides",
                 "Antihistaminic|No response described|Responds"),
        ],
        "must_draw": "Profile with a diffusely swollen lower lip; triad of swollen lip, fissured tongue and facial palsy; injection site with the weekly schedule.",
        "viva_questions": _vq(
            "Give synonyms of granulomatous cheilitis.|Orofacial granulomatosis, Miescher's syndrome, cheilitis granulomatosa [TOM p554]",
            "Who described it and when?|Miescher in 1945 [TOM p554]",
            "Name the systemic causes.|Chronic granulomatous disease, Crohn's disease, sarcoidosis and tuberculosis [TOM p554]",
            "Name the local causes.|Dental infection, foreign material and allergy [TOM p554]",
            "Does the swelling pit?|No [TOM p554]",
            "What does it feel like later?|Hard rubber [TOM p554]",
            "Which symptoms may accompany an attack?|Fever, headache and visual disturbance [TOM p554]",
            "Which syndrome includes it?|Melkersson-Rosenthal syndrome [TOM p554]",
            "How is angioedema separated?|It subsides with an antihistaminic [TOM p554]",
            "How is Crohn's disease separated?|Gastrointestinal symptoms [TOM p554]",
            "Which steroid is injected?|0.1 percent triamcinolone acetonide [TOM p554]",
            "What is the schedule?|Weekly for 7 to 10 weeks [TOM p554]",
            "What is applied before the injection?|Topical anesthetic gel [TOM p554]"
        )
    },
    {
        "id": "om_m20_angular_cheilitis",
        "title": "Angular Cheilitis (Perleche)",
        "badge": "Short Essay Model",
        "category": _CAT,
        "reading_time": "6 min read",
        "key_points": [
            "Synonyms: perleche, angular cheilosis, cheilocandidiasis (TOM p554).",
            "Causes: Candida, staphylococci, streptococci, overclosure, deficiency (TOM p554).",
            "Triangular erythema and edema, commonly at both angles (TOM p555).",
            "Rhagades: linear fissures radiating from the angle in denture wearers (TOM p555).",
            "Fusidic acid at least four times a day; miconazole for Candida (TOM p555)."
        ],
        "clinical_pearl": "An edentulous patient with cracked corners needs the vertical dimension checked before any cream (TOM p554).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": _BOOK + """
* **Long Essay (15 Marks):** Describe the causes, clinical features and management of angular cheilitis.
* **Short Notes (5 Marks each):** (a) TB: Angular cheilitis; (b) Causes of angular cheilitis; (c) Treatment by organism.
* **Brief Answers (2 Marks each):** (1) Perleche; (2) Rhagades; (3) Role of vertical dimension; (4) Vitamins involved; (5) Fusidic acid."""
            },
            {
                "title": "2. Causes",
                "content": """### Causes *(TOM p554-555)*
* **Microorganisms:** particularly **Candida albicans**; also staphylococci and streptococci.
* **Mechanical:** overclosure in edentulous patients or dentures without proper vertical dimension: folds collect saliva, skin is macerated, fissured and infected. Prognathism in the young; trauma from flossing.
* **Nutritional:** riboflavin, folate and iron deficiency with superimposed infection; protein deficiency.
* **Skin disease:** atopic dermatitis of the face; seborrheic dermatitis.
* **Others:** hypersalivation, Down's syndrome, large tongue, dribbling; rarely a developmental sinus at the angle."""
            },
            {
                "title": "3. Clinical Features",
                "content": """### Features *(TOM p555)*
* **Age:** young children and adults.
* **Symptoms:** dryness and burning at the corners.
* **Appearance:** roughly **triangular** erythema and edema at one or, commonly, both angles.
* **Signs:** wrinkled, macerated epithelium; later deep fissures that look ulcerated but do not tend to bleed; superficial crust.
* **Rhagades:** linear furrows radiating from the angle, in severe forms, especially denture wearers.
* **Course:** untreated lesions tend to remit spontaneously."""
            },
            {
                "title": "4. Management",
                "content": """### Treatment *(TOM p555)*
1. **Remove the cause.**
2. **Vitamin B and iron** supplements.
3. **Staphylococcal:** swab first, then **fusidic acid** ointment or cream at least **four times a day**.
4. **Candidal:** **miconazole** cream locally with an oral gel.
5. **Gentian violet** in some cases."""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **Fold, saliva, crack, germ** *(TOM p554)*.
* **Swab before you smear** *(TOM p555)*.

**Must-draw:** Both angles with triangular erythema and rhagades, and how overclosure makes the fold. """ + _VIEW
            }
        ],
        "comparisons": [
            _cmp("Staphylococcal versus Candidal Angular Cheilitis (TOM p555)", "Feature|Staphylococcal|Candidal",
                 "Drug|Fusidic acid|Miconazole",
                 "Use|At least four times a day after a swab|Cream with an oral gel"),
        ],
        "must_draw": "Mouth with a red triangle and radiating fissures at each angle; profile with normal and lost vertical dimension showing the saliva-filled fold.",
        "viva_questions": _vq(
            "Give synonyms of angular cheilitis.|Perleche, angular cheilosis and cheilocandidiasis [TOM p554]",
            "Which organism is most often involved?|Candida albicans [TOM p554]",
            "Which bacteria may be involved?|Staphylococci and streptococci [TOM p554]",
            "How do poor dentures cause it?|Overclosure makes folds where saliva collects [TOM p554]",
            "Which deficiencies cause it?|Riboflavin, folate, iron and protein [TOM p554]",
            "Which skin disease is associated?|Atopic dermatitis of the face [TOM p554]",
            "What shape is the lesion?|Roughly triangular [TOM p555]",
            "What are rhagades?|Linear fissures radiating from the angle of the mouth [TOM p555]",
            "Do the fissures bleed?|They do not tend to bleed [TOM p555]",
            "What is the natural course?|Tendency to spontaneous remission [TOM p555]",
            "Drug for staphylococcal infection?|Fusidic acid, at least four times a day [TOM p555]",
            "Drug for candidal infection?|Miconazole cream with an oral gel [TOM p555]",
            "Which supplements are given?|Vitamin B and iron [TOM p555]"
        )
    },
    {
        "id": "om_m20_contact_cheilitis",
        "title": "Contact, Eczematous and Drug-induced Cheilitis",
        "badge": "Short Essay Model",
        "category": _CAT,
        "reading_time": "6 min read",
        "key_points": [
            "Contact cheilitis: lip inflammation from irritants or sensitizers in direct contact (TOM p555).",
            "Lipstick is a leading cause: castor oil, lanolin, perfume, azo dyes, eosin (TOM p555).",
            "Patch test when allergy is suspected (TOM p556).",
            "Trace and avoid the substance; 1 percent triamcinolone acetonide for relief (TOM p556).",
            "Etretinate and isotretinoin dry and crack the lips in most patients (TOM p557)."
        ],
        "clinical_pearl": "Ask about lipstick, lip salve, toothpaste, mango and new crowns, in that order (TOM p555; the order is extra).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definition",
                "content": _PRED + """
* **Long Essay (15 Marks):** Describe contact cheilitis with its causes, features, diagnosis and management.
* **Short Notes (5 Marks each):** (a) Contact cheilitis; (b) Lipstick cheilitis; (c) Eczematous cheilitis; (d) Drug-induced cheilitis.
* **Brief Answers (2 Marks each):** (1) Eosin; (2) Propolis; (3) Patch test; (4) Retinoids and the lip; (5) Topical steroid used.

### Formal Verbatim Definition
> **Contact cheilitis (TOM p555):** "Contact cheilitis is an inflammatory reaction of the lips provoked by the irritants or sensitizing action of chemical agents in direct contact with them.\""""
            },
            {
                "title": "2. Causes of Contact Cheilitis",
                "content": """### Sources *(TOM p555)*
| Source | Substances |
| :--- | :--- |
| **Lipstick** | Mineral oils and waxes; castor oil (dye solvent); lanolin (emollient preservative); perfume; azo dyes; **eosin**, a bromofluorescein derivative; sunscreen |
| **Lip salves, medicaments** | Lanolin; phenyl salicylates; antibiotics |
| **Mouthwash, dentifrice** | Peppermint, cinnamon, clove, spearmint; bactericidal agents; **propolis**, a bee-collected resin |
| **Dental preparations** | Mercury and eugenol (even without stomatitis); epimine containing crown and bridge materials |
| **Foods** | Orange, mango, artichoke |
| **Objects** | Metal hair clips, metal pencils, cobalt paint on blue pencil |"""
            },
            {
                "title": "3. Clinical Features, Diagnosis and Management",
                "content": """### Clinical Features *(TOM p555)*
* **Site:** the book says lipstick cheilitis is usually confined to the vermilion borders "but more often extends beyond that".
* **Signs:** persistent irritation and scaling, or acute edema and vesiculation.

### Diagnosis *(TOM p556)*
Acute eczematous change makes it easy; **patch test** if allergy is suspected.

### Management *(TOM p556)*
* **Trace and avoid** the substance.
* **Topical steroid** for symptoms: most commonly **1 percent triamcinolone acetonide** (as printed)."""
            },
            {
                "title": "4. Eczematous and Drug-induced Cheilitis",
                "content": """### Eczematous Cheilitis *(TOM p555)*
Lips are involved secondary to **atopic eczema**; consider contact dermatitis. Treat with emollient and topical steroid.

### Drug-induced Cheilitis *(TOM p557-558)*
* **Hemorrhagic crusting** of the lips is a feature of **Stevens-Johnson syndrome**, commonly caused by drugs.
* May be isolated, from allergy or a pharmacological effect.
* **Aromatic retinoids** (etretinate, isotretinoin): dryness and cracking in most patients."""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **Bees and lips:** propolis is a well-known sensitizer *(TOM p555)*.
* **Blood crust means drug reaction** *(TOM p557)*.

**Must-draw:** The lip in the center with the six groups of contactants around it. """ + _VIEW
            }
        ],
        "comparisons": [
            _cmp("Contact, Eczematous and Drug-induced Cheilitis (TOM p555-557)", "Feature|Contact|Eczematous|Drug-induced",
                 "Cause|Substance touching the lip|Atopic eczema|Allergy or drug effect",
                 "Look|Scaling, edema, vesicles|Eczema|Dry cracks or hemorrhagic crust",
                 "Treatment|Avoid; topical steroid|Emollient, topical steroid|Not stated"),
        ],
        "must_draw": "Inflamed lips in the center with arrows from lipstick, salve, toothpaste, dental material, fruit and metal objects; patch test beside it.",
        "viva_questions": _vq(
            "Define contact cheilitis.|Inflammatory reaction of the lips to irritants or sensitizers in direct contact [TOM p555]",
            "What is castor oil for in lipstick?|A solvent for the dyes [TOM p555]",
            "What is lanolin for in lipstick?|Emollient preservative [TOM p555]",
            "What is eosin?|A bromofluorescein derivative used as lipstick color [TOM p555]",
            "What is propolis?|A resin collected by bees, a known sensitizer in toothpaste [TOM p555]",
            "Which dental materials may cause it?|Mercury, eugenol and epimine containing materials [TOM p555]",
            "Which foods may cause it?|Oranges, mangoes and artichokes [TOM p555]",
            "How is allergy confirmed?|Patch test [TOM p556]",
            "Which topical steroid is named?|1 percent triamcinolone acetonide [TOM p556]",
            "What is the key step in treatment?|Trace and avoid the offending substance [TOM p556]",
            "How is atopic eczema of the lips treated?|Emollient and topical steroid [TOM p555]",
            "Which syndrome shows hemorrhagic lip crusts?|Stevens-Johnson syndrome [TOM p557]",
            "Which drugs dry and crack the lips?|Etretinate and isotretinoin [TOM p557]"
        )
    },
    {
        "id": "om_m20_actinic_cheilitis",
        "title": "Actinic Cheilitis (Farmer's Lip, Sailor's Lip)",
        "badge": "15-Mark Essay Model",
        "category": _CAT,
        "reading_time": "8 min read",
        "key_points": [
            "Premalignant squamous cell lesion from long-term solar radiation (TOM p556).",
            "Lower lip of fair-skinned outdoor workers; less in females and blacks (TOM p556).",
            "Dry scales that bleed in tiny points when removed; blurred vermilion margin (TOM p556).",
            "5 percent fluorouracil three times daily for 10 days in mild cases (TOM p556).",
            "Vermilionectomy or CO2 laser; then sunscreen with para-aminobenzoic acid (TOM p556-557)."
        ],
        "clinical_pearl": "If you cannot trace the line between lip and skin, the sun has erased it. Biopsy any ulcer or induration (TOM p556; biopsy advice is extra).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definition",
                "content": _BOOK + """
* **Long Essay (15 Marks):** Define actinic cheilitis. Describe its etiology, clinical features, signs of malignant change and management.
* **Short Notes (5 Marks each):** (a) TB: Actinic cheilitis; (b) Signs of malignant transformation; (c) Vermilionectomy; (d) Topical fluorouracil.
* **Brief Answers (2 Marks each):** (1) Farmer's lip; (2) Why the lower lip; (3) Fluorouracil regimen; (4) Complications of lip shave; (5) Prevention.

### Formal Verbatim Definition
> **Actinic cheilitis (TOM p556):** "It is a premalignant squamous cell lesion resulting from long-term exposure to solar radiation and may be found at the vermilion border of lip as well as other sun exposed surfaces.\""""
            },
            {
                "title": "2. Etiology and Who Gets It",
                "content": """### Etiology *(TOM p556)*
**Chronic sun exposure:** hot dry regions, outdoor workers, fair-skinned people.

### Distribution *(TOM p556)*
* **Lower lip** more than upper: receives more radiation.
* **Adults.**
* **Less in females:** sunscreen effect of lipstick.
* **Less in blacks:** protection by melanin."""
            },
            {
                "title": "3. Clinical Features",
                "content": """### Stages of the Lesion *(TOM p556)*
1. **Early:** redness and edema.
2. **Dry and scaly;** removal shows **tiny bleeding points**.
3. **Thick horny scales** with distinct edges; removed by the patient, they re-form in a few days.
4. Epithelium palpably thick, small grayish white plaques; vertical fissures and crusts, particularly in cold weather.
5. **Margin** between vermilion and skin is blurred.
6. **Vesicles** rupture to superficial erosions; secondary infection.
7. **Warty nodules** that vary in size with edema and inflammation.

### Signs of Malignant Change *(TOM p556)*
* Ulceration.
* Red and white blotchy look with an indistinct vermilion border.
* Generalized atrophy or focal whitish thickening.
* Persistent flaking and crusting.
* Induration at the base of a keratotic lesion."""
            },
            {
                "title": "4. Management",
                "content": """### Options *(TOM p556)*
| Treatment | Details |
| :--- | :--- |
| **5 percent fluorouracil** | Mild cases; **three times daily for 10 days**; brisk erosion, healing within **3 weeks**. Sequence: erythema, vesiculation, erosion, ulceration, necrosis, epithelialization |
| **Podophyllin** | In some cases |
| **CO2 snow or liquid nitrogen** | On a swab stick for superficial lesions |
| **Vermilionectomy (lip shave)** | Local anesthesia; scalpel excision of the vermilion; labial mucosa advanced to the skin. Complications: paresthesia, lip pruritus, labial scar tension |
| **CO2 laser ablation** | Vaporizes the vermilion; good results, no paresthesia or significant scarring reported |
| **Electrodesiccation** | Deep tissue dehydration by electrodes in the tissue |

### Prevention *(TOM p556-557)*
Regular sunscreen lip salve. A waterproof liquid or gel with **para-aminobenzoic acid** probably protects best."""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **Three, ten, three:** three times a day, ten days, healed in three weeks *(TOM p556)*.
* **Lipstick protects** *(TOM p556)*.

**Must-draw:** Normal lip and actinic lip side by side with the blurred margin, and a treatment ladder. """ + _VIEW
            }
        ],
        "comparisons": [
            _cmp("Vermilionectomy versus CO2 Laser (TOM p556)", "Feature|Vermilionectomy|CO2 laser",
                 "Method|Scalpel, mucosal advancement|Vaporizes the vermilion",
                 "Paresthesia|Possible|Not reported",
                 "Scar|Labial scar tension|No significant scarring"),
            _cmp("Actinic versus Exfoliative Cheilitis (TOM p556-557)", "Feature|Actinic|Exfoliative",
                 "Patient|Outdoor worker, adult|Girl, younger group",
                 "Cause|Sun|Lip sucking or biting, stress",
                 "Potential|Premalignant|Not described"),
        ],
        "must_draw": "Lower lip, normal half with a sharp vermilion line and actinic half with blurred line, scales, fissures, white plaque and ulcer; ladder: fluorouracil, cryotherapy, laser, vermilionectomy, sunscreen.",
        "viva_questions": _vq(
            "Give other names of actinic cheilitis.|Actinic cheilosis, farmer's lip and sailor's lip [TOM p556]",
            "Is it premalignant?|Yes [TOM p556]",
            "Why is the lower lip affected more?|It receives more solar radiation [TOM p556]",
            "Why is it less common in females?|Sunscreen effect of lipstick [TOM p556]",
            "Why is it less common in blacks?|Protective effect of melanin [TOM p556]",
            "What is seen when scales are removed?|Tiny bleeding points [TOM p556]",
            "What happens to the vermilion margin?|It becomes blurred [TOM p556]",
            "Name signs of malignant change.|Ulceration, blotchy red and white look, atrophy, persistent crusting, induration [TOM p556]",
            "Fluorouracil regimen?|5 percent, three times daily for 10 days [TOM p556]",
            "How soon does the lip heal after fluorouracil?|Within 3 weeks [TOM p556]",
            "What is vermilionectomy?|Excision of the vermilion with advancement of labial mucosa [TOM p556]",
            "Name its complications.|Paresthesia, lip pruritus and scar tension [TOM p556]",
            "Advantage of the CO2 laser?|No paresthesia or significant scarring [TOM p556]",
            "Which sunscreen agent is preferred?|Para-aminobenzoic acid [TOM p557]"
        )
    },
    {
        "id": "om_m20_exfoliative_plasma",
        "title": "Exfoliative Cheilitis and Plasma Cell Cheilitis",
        "badge": "Short Notes Model",
        "category": _CAT,
        "reading_time": "6 min read",
        "key_points": [
            "Exfoliative (factitious) cheilitis: persistent scaling and flaking of the vermilion (TOM p557).",
            "Young girls who bite or suck the lips; stress (TOM p557).",
            "Starts in the middle of the lower lip (TOM p557).",
            "Reassurance, psychotherapy, hydrocortisone with iodoquinol (TOM p557).",
            "Plasma cell cheilitis needs histology; responds to strong steroids (TOM p557)."
        ],
        "clinical_pearl": "Watch the patient while you take the history. The lip licking or biting you see is the diagnosis (TOM p557).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": _PRED + """
* **Long Essay (15 Marks):** Classify cheilitis and describe exfoliative cheilitis.
* **Short Notes (5 Marks each):** (a) Exfoliative cheilitis; (b) Plasma cell cheilitis; (c) Factitious lesions of the lip.
* **Brief Answers (2 Marks each):** (1) Factitious cheilitis; (2) Role of psychotherapy; (3) Iodoquinol; (4) Sites of plasma cell infiltrate; (5) Diagnosis of plasma cell cheilitis.

### Formal Verbatim Definitions
> **Exfoliative cheilitis (TOM p557):** "It is a chronic superficial inflammatory disorder of the vermilion border of lips characterized by persistent scaling and flaking."

> **Plasma cell cheilitis (TOM p557):** "It is an idiopathic benign inflammatory condition characterized by dense plasma cell infiltrate in the mucosa close to the body orifice.\""""
            },
            {
                "title": "2. Exfoliative Cheilitis",
                "content": """### Causes *(TOM p557)*
* **Chronic injury:** repeated lip sucking, chewing or other manipulation.
* **Personality disorder:** emotional disturbance, psychological difficulty, stress.

### Clinical Features *(TOM p557)*
* **Age and sex:** younger group; most are **girls**.
* **Site:** begins in the **middle of the lower lip**, spreads to the whole lower lip or both lips.
* **Symptoms:** irritation or burning.
* **Signs:** scaling and crusting of the vermilion for months or years.
* **Perioral skin:** erythema.

### Management *(TOM p557)*
1. **Reassurance and psychotherapy:** many patients get relief.
2. **Hydrocortisone cream** in chronic cases.
3. **Hydrocortisone with iodoquinol** (antibacterial and antimycotic) cream.
4. **Others:** topical silver nitrate, salicylic acid, antibacterial and antifungal preparations."""
            },
            {
                "title": "3. Plasma Cell Cheilitis",
                "content": """### Features *(TOM p557)*
* **Sites of the infiltrate:** penis, vulva, lips, buccal mucosa, palate, gingiva, tongue, epiglottis, larynx.
* **Lip:** circumscribed patches of erythema, usually lower lip, in the **elderly**.
* **Diagnosis:** not possible clinically; plasma cells on histopathology.
* **Management:** powerful topical steroid or intradermal triamcinolone."""
            },
            {
                "title": "4. Viva Pearls & Must-Draw",
                "content": """* **Young girl, flakes; old person, red patch** *(TOM p557)*.
* **Treat the mind first, then the lip** *(TOM p557)*.

**Must-draw:** Scaling lower lip with the spread arrows, and a red patch with a plasma cell infiltrate. """ + _VIEW
            }
        ],
        "comparisons": [
            _cmp("Exfoliative versus Plasma Cell Cheilitis (TOM p557)", "Feature|Exfoliative|Plasma cell",
                 "Age|Younger, girls|Elderly",
                 "Look|Scaling, crusting|Circumscribed erythema",
                 "Cause|Habit, stress|Idiopathic",
                 "Diagnosis|Clinical|Histopathology",
                 "Treatment|Reassurance, hydrocortisone|Powerful topical steroid, triamcinolone"),
        ],
        "must_draw": "Lower lip with scales spreading from the middle and red perioral skin; second lip with a circumscribed red patch and an inset of plasma cells under the epithelium.",
        "viva_questions": _vq(
            "Synonym of exfoliative cheilitis?|Factitious cheilitis [TOM p557]",
            "Define exfoliative cheilitis.|Chronic superficial inflammation of the vermilion with persistent scaling and flaking [TOM p557]",
            "Which habits cause it?|Lip sucking and chewing [TOM p557]",
            "Who is usually affected?|Young girls [TOM p557]",
            "Where does it start?|Middle of the lower lip [TOM p557]",
            "What is seen on the perioral skin?|Erythema [TOM p557]",
            "What is the first treatment?|Reassurance and psychotherapy [TOM p557]",
            "What is iodoquinol?|An antibacterial and antimycotic agent [TOM p557]",
            "Define plasma cell cheilitis.|Idiopathic benign inflammation with dense plasma cell infiltrate near a body orifice [TOM p557]",
            "How does it look?|Circumscribed patches of erythema, usually on the lower lip [TOM p557]",
            "Can it be diagnosed clinically?|No, histopathology is needed [TOM p557]",
            "How is it treated?|Powerful topical steroids or intradermal triamcinolone [TOM p557]"
        )
    },
    {
        "id": "om_m20_carcinoma_lip",
        "title": "Carcinoma of the Lip",
        "badge": "15-Mark Essay Model",
        "category": _CAT,
        "reading_time": "7 min read",
        "key_points": [
            "Squamous cell carcinoma is the commonest malignancy of the vermilion zone (TOM p558).",
            "Peak in the 6th and 7th decades; males; lower lip (TOM p558).",
            "Begins on the vermilion to one side of the midline (TOM p558).",
            "Upper lip cancer metastasizes earlier and more often (TOM p558).",
            "Mostly well differentiated; good prognosis before metastasis (TOM p559)."
        ],
        "clinical_pearl": "A crust on one side of the lower lip that keeps coming back in an outdoor worker is carcinoma until biopsy says no (TOM p558; the rule is extra).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": _PRED + """
* **Long Essay (15 Marks):** Describe the etiology, clinical features, spread and management of carcinoma of the lip.
* **Short Notes (5 Marks each):** (a) Carcinoma of the lip; (b) Papillary and ulcerative forms; (c) Metastasis from lip carcinoma.
* **Brief Answers (2 Marks each):** (1) Preceding lesion; (2) Usual site; (3) Nodes involved first; (4) Upper versus lower lip; (5) Prognosis."""
            },
            {
                "title": "2. Etiology and Clinical Features",
                "content": """### Who and Where *(TOM p558)*
* **Cause:** chronic sunlight in light-skinned people; preceded by **actinic cheilitis**, an innocuous looking white plaque.
* **Age and sex:** 6th and 7th decades; males.
* **Site:** lower lip, vermilion border, **to one side of the midline**; may be covered with crust because there is no saliva.

### Symptoms *(TOM p558)*
Difficulty in speech and eating, inability to close the mouth, pain, bleeding, paresthesia.

### Signs *(TOM p558)*
1. Small area of thickening, induration, ulceration or irregularity.
2. Or a small warty growth or fissure.
3. **Crater-like** lesion, velvety red base, rolled indurated borders.
4. Enlarges as a **papillary** or an **ulcerative** form.
5. Untreated: total destruction of the lip, invasion of cheek, gums and mandible."""
            },
            {
                "title": "3. Spread",
                "content": """### Growth *(TOM p558)*
* **Papillary:** slow; infiltrates deeper tissue relatively late.
* **Ulcerative:** invades early.

### Metastasis *(TOM p558-559)*
* Usually **ipsilateral**.
* **Upper lip** earlier and more frequently than lower lip.
* **Submaxillary and submental** nodes first, then deep cervical.
* Direct extension and lymphatic channels."""
            },
            {
                "title": "4. Diagnosis and Management",
                "content": """* **Clinical:** ulcerative growth with destruction of the lip *(TOM p559)*.
* **Laboratory:** mainly **well-differentiated** malignancy *(TOM p559)*.
* **Surgery:** good prognosis if treated before metastasis. Best results in early lesions when the **entire lip mucosal field** is removed *(TOM p559)*.
* Margins, radiotherapy and staging are not given here; see TOM Chapter 13."""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **Lower lip is common, upper lip is quick** *(TOM p558)*.
* **Crust, not slough:** the lip is dry *(TOM p558)*.

**Must-draw:** Crater on one side of the lower lip, the two growth forms, and the node path. """ + _VIEW
            }
        ],
        "comparisons": [
            _cmp("Papillary versus Ulcerative Carcinoma of the Lip (TOM p558)", "Feature|Papillary|Ulcerative",
                 "Growth|Slow, outward|Destructive",
                 "Deep invasion|Relatively late|Early"),
            _cmp("Carcinoma of the Lower versus Upper Lip (TOM p558)", "Feature|Lower lip|Upper lip",
                 "Frequency|Most common|Less common",
                 "Metastasis|Later, less often|Earlier, more often"),
        ],
        "must_draw": "Front view: crater-like ulcer with rolled border on one side of the lower lip; sections of papillary and ulcerative forms; arrows to submental, submandibular and deep cervical nodes.",
        "viva_questions": _vq(
            "Commonest malignancy of the vermilion zone?|Squamous cell carcinoma [TOM p558]",
            "Peak age?|6th and 7th decades [TOM p558]",
            "Commoner sex?|Males [TOM p558]",
            "Which lip is usually affected?|The lower lip [TOM p558]",
            "Where on the lip does it begin?|Vermilion border, to one side of the midline [TOM p558]",
            "Which lesion precedes it?|Actinic cheilitis [TOM p558]",
            "Why is it covered with crust?|Absence of saliva [TOM p558]",
            "Describe the typical ulcer.|Crater-like, velvety red base, rolled indurated borders [TOM p558]",
            "Which form invades early?|Ulcerative [TOM p558]",
            "Which lip metastasizes earlier?|The upper lip [TOM p558]",
            "Which nodes are involved first?|Submaxillary and submental [TOM p558]",
            "How differentiated is it?|Mainly well differentiated [TOM p559]",
            "When is the prognosis good?|If treated before metastasis [TOM p559]",
            "What gives the best result in early lesions?|Removal of the entire lip mucosal field [TOM p559]"
        )
    },
    {
        "id": "om_m20_chapping_artery",
        "title": "Chapping of the Lips, Actinic Elastosis and Caliber Persistent Artery",
        "badge": "Short Notes Model",
        "category": _CAT,
        "reading_time": "6 min read",
        "key_points": [
            "Chapping: keratin of the vermilion loses its plasticity in cold or hot dry wind (TOM p559).",
            "Actinic elastosis: collagen degeneration by UV light in the elderly (TOM p559).",
            "Three forms: cutis rhomboidalis, Dubreuilh's elastoma, nodular elastoidosis (TOM p559).",
            "Caliber persistent artery: a main branch reaches the surface without narrowing (TOM p559).",
            "Its ulcer pulsates and mimics squamous cell carcinoma (TOM p560)."
        ],
        "clinical_pearl": "Feel a lip ulcer before you cut it. Lateral pulsation means an artery lies just under the surface (TOM p560).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definition",
                "content": _PRED + """
* **Long Essay (15 Marks):** Describe the miscellaneous disorders of the lip.
* **Short Notes (5 Marks each):** (a) Caliber persistent artery; (b) Actinic elastosis; (c) Chapping of the lips.
* **Brief Answers (2 Marks each):** (1) Cutis rhomboidalis; (2) Cause of the ulcer in caliber persistent artery; (3) Treatment of chapping; (4) Senile elastosis; (5) Direction of pulsation.

### Formal Verbatim Definition
> **Caliber persistent artery (TOM p559):** "A caliber persistent artery is defined as an artery with a diameter larger than normal near a mucosal or external surface.\""""
            },
            {
                "title": "2. Chapping of the Lips",
                "content": """### Features *(TOM p559)*
* **Nature:** reaction to adverse environment; vermilion keratin loses its plasticity.
* **Cause:** freezing cold or hot dry wind; acute sunburn looks similar.
* **Clinical:** sore, cracked, scaly; licking and picking make it worse.
* **Management:** petroleum jelly; avoid the cause."""
            },
            {
                "title": "3. Actinic (Solar, Senile) Elastosis",
                "content": """### Features *(TOM p559)*
* **Cause:** prolonged **UV** light; collagen degeneration in the dermis. The effect depends on the thickness of the stratum corneum, melanin, clothing and sunscreen.
* **Site and age:** sun-exposed labial mucosa of the elderly.
* **Signs:** white area of atrophic epithelium with scarring of the lamina propria.
* **Appearance:** leathery, lax, wrinkled, with pigment changes.

### Three Forms *(TOM p559)*
| Form | Look |
| :--- | :--- |
| **Cutis rhomboidalis** | Thick skin with furrows in a rhomboidal network |
| **Dubreuilh's elastoma** | Diffuse plaque-like lesions |
| **Nodular elastoidosis** | Nodular lesion |

No treatment is given in the source."""
            },
            {
                "title": "4. Caliber Persistent Artery",
                "content": """### Features *(TOM p559-560)*
* The main arterial branch extends to the superficial tissue **without reduction in diameter**.
* **Age:** adults, from loss of tone in the connective tissue.
* **Site:** either lip; sometimes bilateral.
* **Appearance:** linear, arcuate or papular elevation.
* **Ulcer:** chronic, from continual pulsation of the large artery parallel to the surface; may be mistaken for squamous cell carcinoma.
* **Sign:** visible pulsation, in a **lateral** direction.
* **Management:** none necessary; biopsy sometimes, to avoid misdiagnosis."""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **Licking wets for a second and dries for an hour** *(licking worsens chapping, TOM p559; the phrase is extra)*.
* **An ulcer with a pulse** *(TOM p560)*.

**Must-draw:** Section of a normal lip artery that branches and narrows, beside one that stays wide under an ulcer. """ + _VIEW
            }
        ],
        "comparisons": [
            _cmp("Caliber Persistent Artery versus Carcinoma of the Lip (TOM p558-560)", "Feature|Caliber persistent artery|Carcinoma",
                 "Ulcer|Chronic, over a linear elevation|Crater, rolled indurated border",
                 "Pulsation|Present, lateral|Absent (extra)",
                 "Treatment|None needed|Surgery"),
        ],
        "must_draw": "Two lip sections: normal artery dividing and narrowing toward the surface; wide artery running parallel to the surface under an ulcer, with lateral pulsation arrows; small lips showing chapping and rhomboidal furrows.",
        "viva_questions": _vq(
            "What causes chapping?|Freezing cold or hot dry wind [TOM p559]",
            "What happens to the keratin in chapping?|It loses its plasticity [TOM p559]",
            "What makes chapping worse?|Licking the lips and picking the scales [TOM p559]",
            "Treatment of chapping?|Petroleum jelly and avoiding the cause [TOM p559]",
            "Give synonyms of actinic elastosis.|Solar elastosis and senile elastosis [TOM p559]",
            "Which tissue degenerates?|Collagen in the dermis [TOM p559]",
            "Name its three clinical forms.|Cutis rhomboidalis, Dubreuilh's elastoma and nodular elastoidosis [TOM p559]",
            "Define caliber persistent artery.|An artery of larger than normal diameter near a mucosal or external surface [TOM p559]",
            "Why is it seen in adults?|Loss of tone in the connective tissue [TOM p559]",
            "How does the lesion look?|Linear, arcuate or papular elevation [TOM p559]",
            "What causes the ulcer?|Continual pulsation of the artery parallel to the surface [TOM p560]",
            "Which lesion does it mimic?|Squamous cell carcinoma [TOM p560]",
            "In which direction does it pulsate?|Lateral [TOM p560]"
        )
    },
]
