# -*- coding: utf-8 -*-
"""
Oral Medicine and Radiology Pro - Part A: Oral Medicine
TOM Reference Chapter 21: Gingival and Periodontal Diseases (PDF pages 561-589)
with DMR Reference Chapter 22: Periodontal Diseases (PDF pages 435-448)

Essay topics:
1. Normal Periodontium
2. Epidemiology and Classification
3. Hereditary Gingival Fibromatosis
4. Gingivitis: Classification, Stages, Features, Management
5. Gingivitis with Local and Systemic Factors; Plasma Cell Gingivitis
6. Gingival Enlargement: Acute and Chronic Inflammatory
7. Drug-influenced and Combined Enlargement
8. Pregnancy and Puberty Enlargement
9. Necrotizing Ulcerative Gingivitis
10. Non-plaque-induced Gingival Diseases
11. Gingival Recession and Trauma
12. Carcinoma of the Gingiva
13. Etiology and Pathogenesis of Periodontitis; Pockets
14. Periodontal Abscess
15. Chronic Periodontitis
16. Aggressive Periodontitis
17. Prepubertal Periodontitis, NUP and Papillon-Lefevre Syndrome
18. Tooth Mobility, Occlusal Trauma and Local Factors
19. Radiographic Assessment: Value, Limitations, Healthy Periodontium
20. Radiographic Stages, Osseous Defects, Furcation, Therapy, Differential Diagnosis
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


_CAT = "Oral Medicine: Teeth and Periodontium"
_PRED = "### Likely Questions (Predicted - No Past University Papers in Workspace)"
_VIEW = "View the vector diagram in the **Diagrams & Spotters** tab."

CHAPTERS = [
    {
        "id": "om_m21_normal_periodontium",
        "title": "Normal Periodontium: Gingiva, Periodontal Ligament and Alveolar Process",
        "badge": "Short Essay Model",
        "category": _CAT,
        "reading_time": "9 min read",
        "key_points": [
            "Periodontium: gingiva, periodontal ligament, cementum and alveolar bone (TOM p561).",
            "Healthy adult gingiva is pale coral pink, firm and stippled; a child's is redder and not stippled (TOM p562).",
            "The col lies below the contact, between the buccal and lingual papillae (TOM p562).",
            "Periodontal ligament width in function is 0.25 to 0.40 mm (TOM p562).",
            "Alveolar crest lies 1 to 1.5 mm from the cementoenamel junction (TOM p563; DMR p436)."
        ],
        "clinical_pearl": "Loss of stippling in an adult is a warning sign. In a child it is normal, because the child's gingiva has no stippling to lose (TOM p562, p581).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": _PRED + """
* **Long Essay (15 Marks):** Describe the normal periodontium with its clinical and radiographic features.
* **Short Notes (5 Marks each):** (a) Gingival fibers; (b) Principal fibers of the periodontal ligament; (c) Col; (d) Frenum attachments.
* **Brief Answers (2 Marks each):** (1) Color of normal gingiva; (2) Width of the ligament; (3) Transseptal fibers; (4) Alveolar bone proper; (5) Lymphatic drainage of the gingiva.

### Formal Verbatim Definitions
> **Gingiva (TOM p562):** "It is the part of the oral mucosa which covers the alveolar process of the jaws and surrounds the neck of the teeth."

> **Alveolar process (TOM p562):** "Alveolar process may be defined as the part of the maxilla and mandible that forms and support the socket of the teeth."

**Periodontium:** *peri*, around; *odontos*, tooth *(TOM p561)*."""
            },
            {
                "title": "2. Gingiva",
                "content": """### Parts and Appearance *(TOM p562)*
| Feature | Details |
| :--- | :--- |
| **Divisions** | Marginal, attached, interdental |
| **Free gingiva** | Thin delicate edge, closely adherent to the tooth; blends into redder, glossier, unstippled alveolar mucosa |
| **Adult** | Pale coral pink, dense, firm, does not bleed easily; stippled or orange peel surface |
| **Child** | Not stippled; redder and more delicate |
| **Interdental tissue** | Roughly pyramidal, almost to the contact area |
| **Col** | Concavity below the contact, covered with epithelial remnants of the enamel organs of the two adjacent teeth |
| **Epithelial attachment (cuff)** | Modified stratified squamous epithelium, about **0.2 cm** vertically |

### Fibers (Gingival Ligament) *(TOM p562)*
1. **Dentogingival:** most numerous.
2. **Alveologingival.**
3. **Dentoperiosteal.**
4. **Circular:** encircle the tooth and hold the free gingiva in position.
5. **Transseptal (interdental):** from tooth to tooth.

### Supply *(TOM p562)*
* **Blood:** vessels of the periodontal ligament, supraperiosteal arterioles, arterioles from the crest of the interdental septa; branches of the alveolar arteries and a plexus of lingual, buccinator, mental and palatine arteries.
* **Nerves:** from the periodontal ligament; labial, buccal and palatal nerves.
* **Veins:** inferior alveolar, posterior superior dental, infraorbital and palatal.
* **Lymph:** upper gingiva and posterior lower gingiva to the **submandibular** nodes; anterior lower gingiva to the **submental** nodes."""
            },
            {
                "title": "3. Periodontal Ligament and Frenum",
                "content": """### Composition *(TOM p562)*
Collagen and oxytalan fibers, fibroblasts, ground substance and interstitial tissue, cementoblasts, osteoblasts, osteoclasts, epithelial rests of **Malassez**, thin walled blood vessels, lymphatics and tactile sensory nerves. A few lymphocytes lie just below the epithelial attachment. The free gingival group runs from cementum into the gingiva without attachment to bone.

### Principal Fibers *(TOM p562)*
| Group | Course |
| :--- | :--- |
| **Transseptal** | Over the alveolar crest, into cementum of adjacent teeth |
| **Alveolar crest** | Coronally in cementum, apically in bone |
| **Horizontal** | Cementum to bone at the same level |
| **Oblique** | Coronally in bone, apically in cementum |
| **Apical** | Apex to bone |
| **Interradicular** | Furcation to interradicular septum; only in furcated teeth |

### Frenum Attachment *(TOM p562)*
| Type | Attachment |
| :--- | :--- |
| **I** | Mucogingival junction |
| **II** | Attached gingiva, not to the papilla |
| **III** | Papilla, not to the palatal or lingual surface |
| **IV** | Crosses the papilla to the palatal or lingual papilla |"""
            },
            {
                "title": "4. Alveolar Process",
                "content": """### Structure *(TOM p562-563)*
* Forms with eruption, gives attachment to the forming ligament and **disappears after the tooth is lost**.
* **Alveolar bone proper** (cribriform plate) and **supporting bone:** cortical plates and spongy bone.
* The crest has a thin cortical layer, lies **1 to 1.5 mm** from the cementoenamel junction, is parallel to that junction in posterior teeth, and meets the **lamina dura** at a sharp angle."""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **Oblique fibers climb to bone:** coronal end in bone *(TOM p562)*.
* **Lower front gingiva drains to the chin nodes** *(TOM p562)*.

**Must-draw:** Tooth in its socket with the gingival parts and the principal fiber groups labelled. """ + _VIEW
            }
        ],
        "comparisons": [
            _cmp("Adult versus Child Gingiva (TOM p562)", "Feature|Adult|Child",
                 "Color|Pale coral pink|Redder",
                 "Surface|Stippled, orange peel|Not stippled",
                 "Texture|Dense, firm|More delicate"),
        ],
        "must_draw": "Longitudinal section of a tooth: free gingiva, attached gingiva, alveolar mucosa, alveolar crest, lamina dura, and crest, horizontal, oblique, apical and interradicular fibers.",
        "viva_questions": _vq(
            "What makes up the periodontium?|Gingiva, periodontal ligament, cementum and alveolar bone [TOM p561]",
            "Color of normal gingiva?|Pale coral pink [TOM p562]",
            "What is stippling compared to?|An orange peel surface [TOM p562]",
            "What is the col?|A depression in the interdental tissue just below the contact area [TOM p562]",
            "Which gingival fibers are most numerous?|Dentogingival fibers [TOM p562]",
            "What do circular fibers do?|Maintain the position of the free gingiva [TOM p562]",
            "Width of the periodontal ligament in function?|0.25 to 0.40 mm [TOM p562]",
            "Direction of oblique fibers?|From bone coronally to cementum apically [TOM p562]",
            "Which fibers are seen only in furcated teeth?|Interradicular fibers [TOM p562]",
            "What is a type IV frenum?|It crosses the papilla to the lingual or palatal papilla [TOM p562]",
            "Where does the anterior lower gingiva drain?|Submental nodes [TOM p562]",
            "Distance of the alveolar crest from the CEJ?|1 to 1.5 mm [TOM p563; DMR p436]",
            "What happens to the alveolar process after tooth loss?|It disappears [TOM p562]"
        )
    },
    {
        "id": "om_m21_classification",
        "title": "Epidemiology and Classification of Periodontal Diseases",
        "badge": "15-Mark Essay Model",
        "category": _CAT,
        "reading_time": "8 min read",
        "key_points": [
            "Affects a majority of adults after 35 to 40 years; age and oral hygiene explain over 90 percent of severity variance (TOM p561).",
            "The 1999 classification came from the International Workshop of the American Academy of Periodontology (TOM p563).",
            "Localized: under 30 percent of sites; generalized: over 30 percent (TOM p563).",
            "Attachment loss: slight 1-2 mm, moderate 3-4 mm, severe 5 mm or more (TOM p563).",
            "DMR uses the 1st European Workshop scheme: gingivitis, periodontitis, systemic conditions (DMR p438)."
        ],
        "clinical_pearl": "Clinical attachment loss is what separates periodontitis from gingivitis. Extent is counted in sites, severity in millimeters (TOM p563, p578).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Long Essay is the First Part of the Textbook's Own Question, p589; Others Predicted)
* **Long Essay (15 Marks):** Classify periodontal diseases and conditions. Add a note on the extent and severity of periodontitis.
* **Short Notes (5 Marks each):** (a) 1999 classification; (b) Epidemiology of periodontal disease; (c) European Workshop classification; (d) Clinical attachment loss.
* **Brief Answers (2 Marks each):** (1) Localized and generalized periodontitis; (2) Severity by attachment loss; (3) Necrotizing periodontal disease; (4) Abscesses of the periodontium; (5) Systemic conditions affecting the periodontium."""
            },
            {
                "title": "2. Epidemiology",
                "content": """### Earlier Concept, until the Late 1970s *(TOM p561)*
* A major global health problem affecting the majority of adults after **35 to 40 years**.
* Starts as gingivitis in youth and, untreated, leads to progressive periodontitis.
* More than **90 percent** of the variance in severity is explained by age and oral hygiene.

### Recent Studies *(TOM p561)*
They stress **extent** (percentage of sites) and **severity** (amount of lost support). Share of people with one or several pockets of 6 mm or more:

| Region | Range (percent) |
| :--- | :--- |
| **Africa** | 1 to 74 |
| **North and South America** | 8 to 22 |
| **Eastern Mediterranean** | 2 to 36 |
| **Europe** | 2 to 40 |
| **South East Asia** | 2 to 64 |
| **Western Pacific** | 1 to 22 |"""
            },
            {
                "title": "3. Classification of 1999",
                "content": """### Table 21.1 *(TOM p563)*
1. **Gingival diseases:** dental plaque-induced; non-plaque-induced.
2. **Chronic periodontitis:** localized; generalized.
3. **Aggressive periodontitis:** localized; generalized.
4. **Periodontitis as a manifestation of systemic diseases.**
5. **Necrotizing periodontal disease:** NUG; NUP.
6. **Abscesses of the periodontium:** gingival; periodontal; pericoronal.
7. **Periodontitis associated with endodontic lesion:** endodontic-periodontal; periodontal-endodontic; combined.
8. **Developmental or acquired deformities and conditions:** localized tooth-related factors; mucogingival deformities around teeth; mucogingival deformities on the edentulous ridge; occlusal trauma.

**Footnotes:** plaque-induced gingival disease may occur without attachment loss, or with loss that is stable and not progressing.

| Clinical attachment loss | Severity |
| :--- | :--- |
| **1 or 2 mm** | Slight |
| **3 or 4 mm** | Moderate |
| **5 mm or more** | Severe |"""
            },
            {
                "title": "4. Classification in DMR Reference",
                "content": """### 1st European Workshop in Periodontology *(DMR p438-439)*
| Group | Members |
| :--- | :--- |
| **Acute gingivitis** | Trauma; acute ulcerative; acute herpetic gingivostomatitis; acute nonspecific |
| **Chronic gingivitis** | Hyperplastic; desquamative |
| **Acute periodontitis** | Acute periodontal abscess |
| **Chronic periodontitis** | Early; moderate; severe |
| **Early onset periodontitis** | Prepubertal; juvenile; rapidly progressive |
| **Systemic conditions** | Pregnancy, uncontrolled diabetes, drugs (epanutin, nifedipine), HIV, leukemia, Down's syndrome, Langerhans' cell disease, Papillon-Lefevre syndrome, secondary metastases |

Periodontal disease is a group of distinct yet related disorders; gingivitis is limited to the marginal gingiva, periodontitis involves loss of alveolar bone *(DMR p435)*."""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **30 percent of sites** divides localized from generalized *(TOM p563)*.
* **Juvenile periodontitis is the old name; aggressive periodontitis the 1999 name** *(TOM p582)*.

**Must-draw:** Tree of the eight groups of the 1999 classification. """ + _VIEW
            }
        ],
        "comparisons": [
            _cmp("1999 Workshop versus European Workshop (TOM p563; DMR p438)", "Feature|1999, TOM|European, DMR",
                 "Basis|Clinical manifestations|Inflammatory disease and systemic conditions",
                 "Young patients|Aggressive periodontitis|Early onset periodontitis",
                 "Extra groups|Endodontic lesions, deformities|Systemic list with syndromes"),
            _cmp("Gingivitis versus Periodontitis (TOM p566, p578; DMR p435)", "Feature|Gingivitis|Periodontitis",
                 "Attachment loss|None, or stable|Present",
                 "Bone|Not lost|Alveolar bone lost",
                 "Reversible|Yes|Tissue is destroyed"),
        ],
        "must_draw": "Eight-branch tree of the 1999 classification with a ruler beside it: 1-2 mm slight, 3-4 mm moderate, 5 mm or more severe, and a 30 percent line for extent.",
        "viva_questions": _vq(
            "After which age is a majority of adults affected?|35 to 40 years [TOM p561]",
            "What explains more than 90 percent of the variance of severity?|Age and oral hygiene [TOM p561]",
            "Who organized the 1999 workshop?|American Academy of Periodontology [TOM p563]",
            "Define localized periodontitis.|Fewer than 30 percent of sites involved [TOM p563]",
            "Define generalized periodontitis.|More than 30 percent of sites involved [TOM p563]",
            "Slight attachment loss?|1 or 2 mm [TOM p563]",
            "Severe attachment loss?|5 mm or more [TOM p563]",
            "Name the necrotizing periodontal diseases.|NUG and NUP [TOM p563]",
            "Name the three abscesses.|Gingival, periodontal and pericoronal [TOM p563]",
            "Which region had the widest range of deep pockets?|Africa, 1 to 74 percent [TOM p561]",
            "Which classification does DMR follow?|1st European Workshop in Periodontology [DMR p438]",
            "Name the early onset types in DMR.|Prepubertal, juvenile and rapidly progressive [DMR p438]"
        )
    },
    {
        "id": "om_m21_fibromatosis",
        "title": "Hereditary Gingival Fibromatosis (Elephantiasis Gingivae)",
        "badge": "Short Essay Model",
        "category": _CAT,
        "reading_time": "6 min read",
        "key_points": [
            "Diffuse enlargement that develops irrespective of effective plaque removal (TOM p563).",
            "Mostly autosomal dominant; may be isolated or part of a syndrome (TOM p563).",
            "Commonest syndrome: hypertrichosis, epilepsy and mental retardation (TOM p563-564).",
            "Firm, leathery, pebbled, normal or pale tissue; painless, no hemorrhage; may block eruption (TOM p564).",
            "Surgery exposes the teeth but recurrence is common (TOM p565)."
        ],
        "clinical_pearl": "Clean mouth, big pale gums, unerupted teeth: think fibromatosis. The enlargement improves dramatically after the teeth are extracted (TOM p563-565).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definition",
                "content": """### Likely Questions (Elephantiasis Gingivae is the Textbook's Own Short Question, p589; Others Predicted)
* **Long Essay (15 Marks):** Classify gingival enlargement and describe hereditary gingival fibromatosis.
* **Short Notes (5 Marks each):** (a) Elephantiasis gingivae; (b) Syndromes with gingival fibromatosis; (c) Histology of gingival fibromatosis; (d) Management of gingival fibromatosis.
* **Brief Answers (2 Marks each):** (1) Synonyms; (2) Inheritance; (3) Surface texture; (4) Effect on eruption; (5) Recurrence.

### Formal Verbatim Definition *(TOM p563)*
> "Hereditary gingival fibromatosis is an uncommon condition characterized by diffuse gingival enlargement, sometimes covering major parts or total tooth surfaces."

**Synonyms:** elephantiasis gingivae, congenital macrogingivae, fibromatosis gingiva *(TOM p563)*."""
            },
            {
                "title": "2. Genetics and Associations",
                "content": """### Associations *(TOM p563-564)*
* **Isolated** entity or **part of a syndrome**. Most cases follow an **autosomal dominant** trait.
* Associated features: hypertrichosis, mental retardation, epilepsy, hearing loss, growth retardation, abnormalities of the extremities.
* **Commonest syndrome:** hypertrichosis, epilepsy and mental retardation."""
            },
            {
                "title": "3. Clinical Features",
                "content": """### Clinical Features *(TOM p564)*
| Feature | Finding |
| :--- | :--- |
| **Age** | At birth, or with eruption of deciduous or permanent teeth |
| **Appearance** | Dense, smooth, diffuse or nodular overgrowth of one or both arches; **pebbled** surface |
| **Color** | Normal or pale; sometimes pink |
| **Consistency** | Firm, leathery, dense; prevents normal eruption |
| **Symptoms** | No pain, no tendency for hemorrhage |
| **Extent** | May hide the crowns of fully erupted teeth |
| **Effect** | Spacing of teeth, change in profile and facial appearance |"""
            },
            {
                "title": "4. Radiology, Diagnosis and Management",
                "content": """### Radiology *(TOM p564)*
Significant **bone loss** can be present; the soft tissue is also visible.

### Diagnosis *(TOM p564-565)*
* **Clinical:** diffuse fibrous overgrowth, readily diagnosed.
* **Histology:** thickened epithelium with **elongated rete pegs**; bulk is dense fibrous connective tissue with coarse collagen bundles, few fibroblasts and few vessels.

### Management *(TOM p565)*
* **Surgical removal** of excess tissue with exposure of the teeth; recurrence is common.
* **Extraction of teeth** gives dramatic improvement."""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **HEM:** Hypertrichosis, Epilepsy, Mental retardation (memory aid is extra) *(TOM p564)*.
* **Plaque is not the cause** *(TOM p563)*.

**Must-draw:** Arch with pebbled gingiva covering most of the crowns, beside its histology. """ + _VIEW
            }
        ],
        "comparisons": [
            _cmp("Hereditary Fibromatosis versus Dilantin Enlargement (TOM p563-571)", "Feature|Hereditary fibromatosis|Dilantin enlargement",
                 "Cause|Autosomal dominant trait|Anticonvulsant drug",
                 "Onset|Birth or tooth eruption|As early as two weeks of therapy",
                 "Surface|Pebbled, sometimes nodular|Bead like, then cauliflower or warty",
                 "Rete pegs|Elongated|Long, thin, test-tube",
                 "Management|Surgery, extraction|Replace the drug, plaque control, surgery"),
        ],
        "must_draw": "Two arches with thick pebbled gingiva leaving only the incisal edges visible, and a histology panel with long rete pegs over dense collagen.",
        "viva_questions": _vq(
            "Give two synonyms.|Elephantiasis gingivae and congenital macrogingivae [TOM p563]",
            "How is it inherited?|Mostly autosomal dominant [TOM p563]",
            "Does plaque control prevent it?|No, it develops irrespective of plaque removal [TOM p563]",
            "Name the commonest syndrome features.|Hypertrichosis, epilepsy and mental retardation [TOM p563-564]",
            "When does it appear?|At birth or with eruption of teeth [TOM p564]",
            "Describe the surface.|Characteristic pebbled surface, sometimes nodular [TOM p564]",
            "Describe the consistency.|Firm, leathery and dense [TOM p564]",
            "Is it painful?|No, and it does not tend to bleed [TOM p564]",
            "How does it affect eruption?|Prevents normal eruption of teeth [TOM p564]",
            "Radiographic finding?|Significant bone loss can be present [TOM p564]",
            "Histology?|Thick epithelium, elongated rete pegs and dense coarse collagen [TOM p564-565]",
            "What improves it dramatically?|Extraction of the teeth [TOM p565]"
        )
    },
    {
        "id": "om_m21_gingivitis",
        "title": "Gingivitis: Pathogenesis, Stages, Clinical Features and Management",
        "badge": "15-Mark Essay Model",
        "category": _CAT,
        "reading_time": "9 min read",
        "key_points": [
            "Bacterial enzymes and endotoxin widen the spaces between junctional epithelial cells (TOM p565).",
            "Stage I 2-4 days, II 4-7 days, III 14-21 days, IV periodontal destruction (TOM p566).",
            "Earliest signs: more gingival fluid and bleeding on gentle probing (TOM p566).",
            "Color change starts in the interdental papilla, then margin, then attached gingiva (TOM p566).",
            "Reversible; plaque control plus 0.2 percent chlorhexidine for 2 weeks; recall every 6 months (TOM p567-568)."
        ],
        "clinical_pearl": "Bleeding on probing appears before the patient notices anything. A radiograph gives no direct evidence of gingivitis (TOM p566; DMR p439).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definition",
                "content": _PRED + """
* **Long Essay (15 Marks):** Define and classify gingivitis. Describe its stages, clinical features and management.
* **Short Notes (5 Marks each):** (a) Stages of gingivitis; (b) Pathogenesis of plaque-associated gingivitis; (c) Characteristics of plaque-induced gingival disease; (d) Management of gingivitis.
* **Brief Answers (2 Marks each):** (1) Papillary gingivitis; (2) Diffuse gingivitis; (3) Earliest signs; (4) Established lesion; (5) Role of chlorhexidine.

### Formal Verbatim Definition *(TOM p565)*
> **Gingivitis:** "It is the inflammation of the gingiva." """
            },
            {
                "title": "2. Pathogenesis and Classification",
                "content": """### Pathogenesis *(TOM p565)*
* Organisms in the sulcus make **collagenase, hyaluronidase, protease, chondroitin sulfatase and endotoxin**.
* These damage epithelial and connective tissue cells, collagen, ground substance and glycocalyx.
* Spaces between **junctional epithelial cells** widen, so bacterial agents or bacteria reach the connective tissue.

### Classification *(TOM p565-566)*
| Basis | Type | Meaning |
| :--- | :--- | :--- |
| **Course** | Acute | Sudden, short, can be painful; a less severe form is subacute |
| | Recurrent | Returns after treatment or spontaneous disappearance |
| | Chronic | Slow, long, painless unless complicated |
| **Distribution** | Localized | Single tooth or a group of teeth |
| | Generalized | Entire mouth |
| | Marginal | Margin, with some contiguous attached gingiva |
| | Papillary | Interdental papilla, often into the margin |
| | Diffuse | Margin, papilla and attached gingiva |"""
            },
            {
                "title": "3. Stages",
                "content": """### Four Stages *(TOM p566)*
| Stage | Plaque age | Changes |
| :--- | :--- | :--- |
| **I, initial** | 2 to 4 days | Dilated capillaries, more blood flow; **no clinical signs** |
| **II, early** | 4 to 7 days | Erythema from proliferating capillaries and loops between rete pegs; bleeding on probing |
| **III, established** | 14 to 21 days | Engorged, congested vessels; venous return impaired, sluggish flow; moderate to severe inflammation |
| **IV, advanced** | Not stated | Extends into alveolar bone: phase of periodontal destruction |"""
            },
            {
                "title": "4. Clinical Features and Management",
                "content": """### Clinical Features *(TOM p566)*
* **Earliest:** increased gingival fluid, bleeding from the sulcus on gentle probing.
* **Color:** redder with more vessels or less keratin; paler with fewer vessels and more keratin; reddish blue or deep blue with venous stasis.
* **Consistency:** spongy, pits on pressure, soft.
* **Enlargement** may change the contour.

### Characteristics of All Plaque-induced Gingival Diseases, Table 21.2 *(TOM p566)*
1. Signs and symptoms confined to gingiva.
2. Plaque initiates or worsens the lesion.
3. Inflammation: enlarged contour, red or blue-red hue, raised sulcular temperature, bleeding on provocation, more exudate.
4. Stable attachment on a periodontium with no loss, or on a stable but reduced periodontium.
5. Reversible on removing the cause.
6. Possible precursor of attachment loss.

### Management *(TOM p567-568)*
* Remove plaque and local irritants; eliminate retentive factors such as crowding and overhanging restorations.
* Reinforce oral hygiene and demonstrate brushing.
* **Chlorhexidine digluconate 0.2 percent**, undiluted, for 2 weeks if needed.
* Follow-up every **6 months**.

### Radiograph *(DMR p439)*
No direct evidence of soft tissue involvement in gingivitis."""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **2-4, 4-7, 14-21:** the days of plaque for the first three stages *(TOM p566)*.
* **Papilla first** *(TOM p566)*.

**Must-draw:** Four gingival sections showing the stages, with the days below. """ + _VIEW
            }
        ],
        "comparisons": [
            _cmp("Acute versus Chronic Gingivitis (TOM p565)", "Feature|Acute|Chronic",
                 "Onset|Sudden|Slow",
                 "Duration|Short|Long",
                 "Pain|Can be painful|Painless unless complicated"),
        ],
        "must_draw": "Timeline of four gingival sections: normal looking with dilated capillaries, red with capillary loops, swollen with congested vessels, and bone involvement.",
        "viva_questions": _vq(
            "Define gingivitis.|Inflammation of the gingiva [TOM p565]",
            "Name bacterial products that injure the gingiva.|Collagenase, hyaluronidase, protease, chondroitin sulfatase and endotoxin [TOM p565]",
            "What is diffuse gingivitis?|Involves the margin, interdental papilla and attached gingiva [TOM p566]",
            "When does stage I occur?|Within 2 to 4 days of plaque accumulation [TOM p566]",
            "Which stage has no clinical signs?|Stage I, the initial lesion [TOM p566]",
            "When does bleeding on probing appear?|Stage II, at 4 to 7 days [TOM p566]",
            "When is the lesion established?|After 14 to 21 days [TOM p566]",
            "What is stage IV?|Extension into alveolar bone, the phase of periodontal destruction [TOM p566]",
            "Earliest signs of gingival inflammation?|Increased gingival fluid and bleeding on gentle probing [TOM p566]",
            "Where does the color change start?|In the interdental papillae [TOM p566]",
            "Why is gingiva sometimes blue?|Venous stasis [TOM p566]",
            "Which rinse is used and for how long?|Chlorhexidine digluconate 0.2 percent for 2 weeks [TOM p568]",
            "Does gingivitis show on a radiograph?|No direct evidence [DMR p439]"
        )
    },
    {
        "id": "om_m21_systemic_gingivitis",
        "title": "Gingivitis with Local and Systemic Factors; Plasma Cell Gingivitis",
        "badge": "Short Essay Model",
        "category": _CAT,
        "reading_time": "9 min read",
        "key_points": [
            "Enamel pearls occur in 1.1 to 5.7 percent of molars, mostly the maxillary second molar (TOM p566).",
            "Pregnancy gingivitis appears in the second trimester and regresses on parturition (TOM p567).",
            "Acute myeloid leukemia is the leukemia most often linked with gingival change (TOM p567).",
            "Cyclic neutropenia: neutrophil count fluctuates every 14 to 36 days (TOM p567).",
            "Plasma cell gingivitis is allergic and lies on the oral aspect of the attached gingiva (TOM p568)."
        ],
        "clinical_pearl": "Fiery red attached gingiva in a clean mouth, with burning and cracked lip corners: ask about chewing gum and toothpaste before you scale (TOM p568).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": _PRED + """
* **Long Essay (15 Marks):** Describe the systemic factors that modify gingivitis.
* **Short Notes (5 Marks each):** (a) Plasma cell gingivitis; (b) Scurvy and the gingiva; (c) Leukemia-associated gingivitis; (d) Local contributing factors in gingivitis.
* **Brief Answers (2 Marks each):** (1) Enamel pearl; (2) Biologic width; (3) Puberty gingivitis; (4) Cyclic neutropenia; (5) Atypical gingivostomatitis."""
            },
            {
                "title": "2. Local Contributing Factors",
                "content": """### Local Factors *(TOM p566-567)*
| Factor | Point |
| :--- | :--- |
| **Tooth anomalies** | Enamel pearls (1.1 to 5.7 percent of molars, maxillary second molar most) and cemental tears |
| **Restorations** | Subgingival margins; violation of the **biologic width** |
| **Root fracture** | And perforation during endodontic therapy; pocket from extra plaque |
| **Cervical root resorption** | Inflammation when it communicates with the sulcus |
| **Others** | Deep bite, palatogingival groove, shallow vestibule |"""
            },
            {
                "title": "3. Systemic Factors",
                "content": """### Gingivitis Due to Systemic Factors *(TOM p567)*
| Condition | Key facts |
| :--- | :--- |
| **Puberty** | Exaggerated response to plaque with high estrogen and testosterone |
| **Menstrual cycle** | Changes usually not detectable; gingival fluid rises by **20 percent in 75 percent** of women during ovulation |
| **Pregnancy** | Second trimester, regresses on parturition; reversed by high plaque control. **Pyogenic granuloma of pregnancy:** vascular mass from the proximal gingiva, pedunculated, may ulcerate and bleed |
| **Diabetes mellitus** | Type I in children; less exaggerated under good control |
| **Leukemia** | Swelling, redness or blueness, sponginess, glazed look; most often **acute myeloid** |
| **Cyclic neutropenia** | Periodicity 14 to 36 days; oral ulceration, exaggerated response to plaque |
| **Drugs** | Oral contraceptives; reversed by stopping |
| **Vitamin C deficiency (scurvy)** | Bleeding, swollen gums, loosened teeth, slow wound healing |

**Scurvy mechanism:** defective collagen, less osteoid, impaired osteoblasts, increased capillary permeability, hyporeactive peripheral vessels, sluggish flow, traumatic hemorrhages *(TOM p567)*."""
            },
            {
                "title": "4. Plasma Cell Gingivitis",
                "content": """### Plasma Cell Gingivitis *(TOM p568)*
* **Synonyms:** atypical gingivostomatitis, atypical gingivitis.
* **Cause:** allergy to ingredients of chewing gum, dentifrice or diet.
* **Who:** women and young adults.
* **Site:** oral aspect of the **attached gingiva**, unlike plaque-induced gingivitis.
* **Symptoms:** sore, burning mouth; scaling of the lips; angular cheilitis.
* **Appearance:** entire free and attached gingiva edematous, friable, granular, **bright red**; bleeds on the slightest provocation.
* **Histology:** lamina propria infiltrated by **plasma cells**.
* **Management:** stop exposure to the allergen."""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **Hormones exaggerate; plaque initiates** *(TOM p567)*.
* **Site tells the cause:** margin for plaque, attached gingiva for plasma cell gingivitis *(TOM p568)*.

**Must-draw:** Plaque gingivitis at the margin beside plasma cell gingivitis of the whole attached gingiva, with a wheel of systemic factors. """ + _VIEW
            }
        ],
        "comparisons": [
            _cmp("Plaque-induced versus Plasma Cell Gingivitis (TOM p566, p568)", "Feature|Plaque-induced|Plasma cell",
                 "Cause|Bacterial plaque|Allergen",
                 "Site|Margin and papilla|Oral aspect of the attached gingiva",
                 "Symptoms|Bleeding|Soreness, burning, cheilitis",
                 "Treatment|Plaque control|Stop the allergen"),
        ],
        "must_draw": "Two gingival panels, one with a red margin only and one with bright red free and attached gingiva, plus a wheel labelled puberty, pregnancy, diabetes, leukemia, neutropenia, drugs and vitamin C.",
        "viva_questions": _vq(
            "Which tooth most often has enamel pearls?|Maxillary second molar [TOM p566]",
            "How can a restoration harm the gingiva?|Subgingival margin or violation of the biologic width [TOM p567]",
            "Which hormones act at puberty?|Estrogens and testosterone [TOM p567]",
            "How much does gingival fluid rise in ovulation?|By 20 percent in 75 percent of women [TOM p567]",
            "In which trimester does pregnancy gingivitis appear?|Second [TOM p567]",
            "Which leukemia most often affects the gingiva?|Acute myeloid leukemia [TOM p567]",
            "Periodicity of cyclic neutropenia?|14 to 36 days [TOM p567]",
            "Which vitamin deficiency causes scurvy?|Vitamin C [TOM p567]",
            "Why do gums bleed in scurvy?|Defective collagen and increased capillary permeability [TOM p567]",
            "Synonym of plasma cell gingivitis?|Atypical gingivostomatitis [TOM p568]",
            "Its cause?|Allergy to chewing gum, dentifrice or diet components [TOM p568]",
            "Its histology?|Plasma cell infiltrate in the lamina propria [TOM p568]",
            "Its treatment?|Stop exposure to the allergen [TOM p568]"
        )
    },
    {
        "id": "om_m21_inflammatory_enlargement",
        "title": "Gingival Enlargement: Classification, Gingival Abscess and Chronic Inflammatory Enlargement",
        "badge": "15-Mark Essay Model",
        "category": _CAT,
        "reading_time": "9 min read",
        "key_points": [
            "Five groups: inflammatory, drug induced, combined, systemic, neoplastic (TOM p568).",
            "Gingival abscess: foreign body forced into the gingiva; margin or papilla; fluctuant in 24 to 48 hours (TOM p568).",
            "Chronic type: slight ballooning, then a life preserver-like bulge (TOM p569).",
            "Mouth breathing enlarges the anterior gingiva (TOM p569).",
            "Antibiotics only after scaling, for lymphadenopathy, abscess or suppuration (TOM p570)."
        ],
        "clinical_pearl": "A gingival abscess needs no pocket: it starts from a bristle or a piece of food. A periodontal abscess starts in a deep pocket (TOM p568, p579).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": _PRED + """
* **Long Essay (15 Marks):** Classify gingival enlargement. Describe chronic inflammatory enlargement and its management.
* **Short Notes (5 Marks each):** (a) Gingival abscess; (b) Mouth breathing and the gingiva; (c) Chronic inflammatory enlargement; (d) Management of gingival enlargement.
* **Brief Answers (2 Marks each):** (1) Combined enlargement; (2) Life preserver-like bulge; (3) Cause of gingival abscess; (4) Discrete enlargement; (5) When antibiotics are given."""
            },
            {
                "title": "2. Classification",
                "content": """### Classification *(TOM p568)*
| Group | Examples |
| :--- | :--- |
| **Inflammatory** | Acute or chronic |
| **Drug induced** | Dilantin, nifedipine, cyclosporine |
| **Combined** | Inflammatory plus fibrotic |
| **Systemic disease** | Leukemia, Crohn's disease |
| **Neoplastic** | Benign and malignant tumors of gingiva |"""
            },
            {
                "title": "3. Acute Inflammatory Enlargement (Gingival Abscess)",
                "content": """### Cause *(TOM p568)*
Bacteria are carried deep when a **toothbrush bristle, piece of apple core or lobster shell** is forced into the gingiva.

### Features *(TOM p568)*
* **Marginal gingiva or interdental papilla**; localized, painful, rapidly expanding, sudden.
* Early: red, smooth, shiny swelling. In **24 to 48 hours:** fluctuant, pointed, with an orifice and exudate.
* Adjacent teeth are sensitive to percussion.
* **Histology:** purulent focus in connective tissue, surrounded by polymorphonuclear leukocytes, edema and vascular engorgement.

### Management *(TOM p568)*
Topical anesthetic; incise the fluctuant area and gently widen it to drain; clean with warm water; cover with gauze. After the bleeding stops, rinse every **2 hours** with a glassful of water."""
            },
            {
                "title": "4. Chronic Inflammatory Enlargement",
                "content": """### Etiology *(TOM p569)*
* Prolonged plaque from poor hygiene, abnormal tooth relation, lack of function, overhanging margins, badly contoured restorations or pontics.
* Food impaction, irritation from clasps or saddles, nasal obstruction.
* **Mouth breathing:** anterior region.

### Features *(TOM p569)*
* Papillary or marginal, localized or generalized. **Slight ballooning**, then a **life preserver-like bulge**, then covers part of the crown.
* Deep red or bluish red, soft, friable, smooth and shiny; bleeds easily.
* Slow and painless unless infected or injured.
* **Discrete mass:** sessile or pedunculated, tumor-like; may shrink and flare; painful ulcer between the mass and the gingiva.
* **Histology:** chronic inflammation, many inflammatory cells, vascular engorgement.

### Management *(TOM p569-570)*
1. Supragingival and subgingival scaling, root planing; oral hygiene; 0.2 percent chlorhexidine if plaque control is poor.
2. **Antibiotics** for submandibular or submental lymphadenopathy, localized abscess or suppuration, after scaling and root planing.
3. **Surgery** for residual enlargement: gingivoplasty, gingivectomy or flap.

### Combined Enlargement *(TOM p571)*
Both inflammatory and fibrous components; localized or generalized."""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **Soft, red and bleeding: inflammatory. Firm, pink and dry: fibrous** *(TOM p569-570)* (short form is extra).

**Must-draw:** Gingival abscess with a bristle, and the life preserver-like bulge around a tooth. """ + _VIEW
            }
        ],
        "comparisons": [
            _cmp("Gingival versus Periodontal Abscess (TOM p568, p579)", "Feature|Gingival abscess|Periodontal abscess",
                 "Start|Foreign body in healthy or inflamed gingiva|Deep occluded pocket, 5 to 8 mm",
                 "Site|Margin or papilla|Along the root, up to the apex",
                 "Bone|Not involved|Cortical plate may be destroyed",
                 "Tooth|Sensitive to percussion|Tender and mobile"),
        ],
        "must_draw": "Left: bristle in the interdental papilla with a pointed red swelling. Right: ring-shaped soft bulge around the necks of the lower incisors.",
        "viva_questions": _vq(
            "Classify gingival enlargement.|Inflammatory, drug induced, combined, systemic and neoplastic [TOM p568]",
            "What causes a gingival abscess?|A foreign substance forced into the gingiva with bacteria [TOM p568]",
            "Site of a gingival abscess?|Marginal gingiva or interdental papilla [TOM p568]",
            "When does it become fluctuant?|Within 24 to 48 hours [TOM p568]",
            "How often does the patient rinse after drainage?|Every 2 hours [TOM p568]",
            "What habit causes anterior enlargement?|Mouth breathing [TOM p569]",
            "What is the early shape of chronic enlargement?|A life preserver-like bulge around the teeth [TOM p569]",
            "Color of chronic inflammatory enlargement?|Deep red or bluish red [TOM p569]",
            "Is it painful?|No, unless complicated by infection or trauma [TOM p569]",
            "When are antibiotics given?|With lymphadenopathy, localized abscess or suppuration, after scaling [TOM p570]",
            "How is residual enlargement treated?|Gingivoplasty, gingivectomy or flap surgery [TOM p570]",
            "What is combined enlargement?|Inflammatory and fibrous components together [TOM p571]"
        )
    },
    {
        "id": "om_m21_drug_enlargement",
        "title": "Drug-influenced Gingival Enlargement: Dilantin, Cyclosporine and Nifedipine",
        "badge": "15-Mark Essay Model",
        "category": _CAT,
        "reading_time": "8 min read",
        "key_points": [
            "Dilantin enlargement may begin two weeks after starting therapy (TOM p570).",
            "Bead-like papillae, then cauliflower, warty or pebbled, lobulated with clefts (TOM p570).",
            "Nifedipine causes overgrowth in 20 percent of cases (TOM p571).",
            "Histology: long, thin test-tube rete pegs (TOM p571).",
            "Replace: valproate for dilantin, tacrolimus for cyclosporine, another antihypertensive for nifedipine (TOM p571)."
        ],
        "clinical_pearl": "Plaque does not start dilantin enlargement, but it adds a secondary inflammation. Good hygiene limits the lesion and cannot reverse it alone (TOM p570).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Drug-induced Gingival Enlargement is the Textbook's Own Short Question, p589; Others Predicted)
* **Long Essay (15 Marks):** Classify gingival enlargement and describe drug-influenced enlargement with its management.
* **Short Notes (5 Marks each):** (a) Drug-induced gingival enlargement; (b) Dilantin hyperplasia; (c) Cyclosporine and the gingiva; (d) Replacement drugs.
* **Brief Answers (2 Marks each):** (1) Test-tube rete pegs; (2) Onset with dilantin; (3) Incidence with nifedipine; (4) Role of plaque; (5) Tacrolimus."""
            },
            {
                "title": "2. Dilantin Sodium",
                "content": """### Dilantin Sodium (Anticonvulsant) *(TOM p570)*
* **Onset:** as early as **two weeks**.
* **Site:** generalized; worst in the maxillary and mandibular **anterior** regions.
* **Appearance:** painless **bead like** enlargement of one or two papillae; stippling increases; finally cauliflower, warty or pebbled; lobulated with **clefts**.
* **Palpation:** dense, resilient, insensitive; little tendency to bleed.
* **Significance:** may cover much of the crown and interfere with occlusion; hinders plaque control, so secondary inflammation follows.
* **Plaque** does not seem to initiate it; hygiene limits severity but does not reverse it alone."""
            },
            {
                "title": "3. Cyclosporine and Nifedipine",
                "content": """### Cyclosporine *(TOM p570)*
* Potent immunosuppressive: prevents organ transplant rejection; used in autoimmune disease.
* Similar to dilantin. Starts in the **interproximal papillae**, more in anterior facial areas; partly covers the crown.
* Usually pink, dense, resilient; stippled or granular; little bleeding.

### Nifedipine *(TOM p570-571)*
* **Calcium channel blocker:** dilates coronary arteries and arterioles; used in acute and chronic coronary insufficiency.
* Overgrowth in **20 percent**. Clinical and histological picture as with dilantin."""
            },
            {
                "title": "4. Diagnosis and Management",
                "content": """### Diagnosis *(TOM p571)*
* **Clinical:** enlargement with a history of the drug.
* **Histology:** thick stratified squamous epithelium with a thin keratinized layer; rete pegs extremely long and thin, **test-tube pegs**, with confluence; mitotic figures are seldom seen.

### Management *(TOM p571)*
| Drug | Replacement, with the physician |
| :--- | :--- |
| **Dilantin sodium** | Sodium valproate |
| **Nifedipine** | Antihypertensive other than a calcium channel blocker |
| **Cyclosporine A** | Tacrolimus |

* Gingival and periodontal care as for combined enlargement.
* Follow-up planned for **3 months** initially."""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **Three drugs, three jobs:** fits, grafts, heart *(TOM p570)*.
* **Do not stop the drug yourself: consult the physician** *(TOM p571)*.

**Must-draw:** Bead-like papillae growing into lobules with clefts, beside test-tube rete pegs. """ + _VIEW
            }
        ],
        "comparisons": [
            _cmp("The Three Drugs (TOM p570-571)", "Feature|Dilantin|Cyclosporine|Nifedipine",
                 "Class|Anticonvulsant|Immunosuppressive|Calcium channel blocker",
                 "Use|Epilepsy|Transplant, autoimmune disease|Coronary insufficiency",
                 "Clue|Two weeks, bead like|Pink, papillae first|20 percent of cases",
                 "Replace with|Sodium valproate|Tacrolimus|Another antihypertensive"),
        ],
        "must_draw": "Three stages of lower anterior gingiva: bead-like papilla, lobulated growth with clefts, crowns half covered; plus a histology panel of long thin test-tube pegs.",
        "viva_questions": _vq(
            "Name three drugs causing gingival enlargement.|Dilantin sodium, cyclosporine and nifedipine [TOM p568]",
            "How soon can dilantin enlargement start?|Two weeks after therapy begins [TOM p570]",
            "First sign with dilantin?|Painless bead like enlargement of the papillae [TOM p570]",
            "Which region is worst affected?|Maxillary and mandibular anterior region [TOM p570]",
            "Does plaque initiate it?|It does not seem to [TOM p570]",
            "Use of cyclosporine?|Prevents organ transplant rejection [TOM p570]",
            "What class is nifedipine?|Calcium channel blocker [TOM p570]",
            "Incidence with nifedipine?|20 percent of cases [TOM p571]",
            "Characteristic rete pegs?|Extremely long, thin test-tube pegs [TOM p571]",
            "Replacement for dilantin?|Sodium valproate [TOM p571]",
            "Replacement for cyclosporine?|Tacrolimus [TOM p571]",
            "Initial follow-up?|3 months [TOM p571]"
        )
    },
    {
        "id": "om_m21_pregnancy_puberty",
        "title": "Pregnancy-induced and Puberty-induced Gingival Enlargement",
        "badge": "Short Essay Model",
        "category": _CAT,
        "reading_time": "7 min read",
        "key_points": [
            "Marginal type: bright red or magenta, friable, worse interproximally, bleeds spontaneously (TOM p572).",
            "Pregnancy tumor is an inflammatory reaction to local irritants, after the 3rd month (TOM p572).",
            "Mushroom like, flattened by tongue and cheek; deep red pinpoint markings (TOM p572).",
            "Scale in the second trimester; enlargement subsides one month postpartum (TOM p572).",
            "Puberty: bulbous papillae, often only on the facial side (TOM p572)."
        ],
        "clinical_pearl": "The pregnancy tumor is not a tumor. Remove the irritant, wait for one month after delivery, and excise only what is left (TOM p572).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": _PRED + """
* **Long Essay (15 Marks):** Describe hormonal influences on the gingiva with emphasis on pregnancy-induced enlargement.
* **Short Notes (5 Marks each):** (a) Pregnancy tumor; (b) Puberty-induced enlargement; (c) Management of pregnancy enlargement; (d) Marginal enlargement in pregnancy.
* **Brief Answers (2 Marks each):** (1) Time of appearance; (2) Shape of the pregnancy tumor; (3) Safe trimester for scaling; (4) Why facial gingiva enlarges in puberty; (5) Histology of pregnancy tumor."""
            },
            {
                "title": "2. Pregnancy: Clinical Features",
                "content": """### Marginal Enlargement *(TOM p572)*
More prominent **interproximally**; bright red or magenta, soft, friable, smooth and shiny; bleeds spontaneously or on slight provocation. May be marginal or generalized, single or multiple tumor-like masses *(TOM p571)*.

### Pregnancy Tumor *(TOM p572)*
| Feature | Finding |
| :--- | :--- |
| **Nature** | Inflammatory reaction to local irritants |
| **Time** | Usually after the **3rd month** |
| **Shape** | Discrete, **mushroom like**, flattened sphere from the margin or, more often, the interproximal space |
| **Base** | Sessile or pedunculated |
| **Spread** | Lateral; pressure of tongue and cheek keeps it flat |
| **Color** | Dusky red or magenta, glistening, numerous deep red pinpoint markings |
| **Consistency** | Semifirm; variable softness and friability |
| **Pain** | None, unless debris collects or it interferes with occlusion: painful ulceration |"""
            },
            {
                "title": "3. Pregnancy: Diagnosis and Management",
                "content": """### Histology *(TOM p572)*
Numerous newly formed, engorged capillaries lined by **cuboidal endothelial cells**; epithelium with intracellular or extracellular edema, prominent intercellular bridges and leukocytic infiltration.

### Management *(TOM p572)*
1. **Prevention:** remove local irritants, fastidious oral hygiene; **0.2 percent chlorhexidine** twice daily for 2 weeks after prophylaxis.
2. **Subgingival scaling and root planing:** in the **second trimester**.
3. **Surgery:** enlargement usually subsides **one month postpartum**; excise the residue if it hinders plaque control or mastication."""
            },
            {
                "title": "4. Puberty-induced Enlargement",
                "content": """### Features *(TOM p572-573)*
* Both sexes, in areas of local irritants; usually associated with the inflammatory type.
* Marginal and interdental gingiva; **prominent bulbous interproximal papillae**.
* Sometimes only the **facial** gingiva: the tongue cleans the lingual surface.
* **Histology:** chronic inflammatory cells, prominent edema, degenerative changes.

### Management *(TOM p573)*
Spontaneous reduction after puberty, but it does not disappear until local irritants are removed."""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **Hormone plus irritant:** both are needed in pregnancy and puberty *(TOM p572-573)*.

**Must-draw:** Mushroom-like interproximal mass flattened against the teeth, and bulbous papillae of puberty. """ + _VIEW
            }
        ],
        "comparisons": [
            _cmp("Pregnancy versus Puberty Enlargement (TOM p572-573)", "Feature|Pregnancy|Puberty",
                 "Patient|Pregnant woman, after the 3rd month|Both sexes at puberty",
                 "Shape|Marginal, or mushroom like mass|Bulbous papillae",
                 "Color|Bright red, magenta|As in inflammatory enlargement",
                 "Course|Subsides one month postpartum|Shrinks after puberty",
                 "Key step|Scaling in second trimester|Remove local irritants"),
        ],
        "must_draw": "Lower incisors with a flattened mushroom-like red mass from one interproximal space showing pinpoint dots, and a second panel with swollen bulb-like papillae.",
        "viva_questions": _vq(
            "When does a pregnancy tumor appear?|After the 3rd month [TOM p572]",
            "Is it a true tumor?|No, an inflammatory reaction to local irritants [TOM p572]",
            "Describe its shape.|Discrete, mushroom like, flattened spherical mass [TOM p572]",
            "Why is it flattened?|Pressure from the tongue and cheek [TOM p572]",
            "What marks its surface?|Numerous deep red pinpoint markings [TOM p572]",
            "Its histology?|Many engorged capillaries lined by cuboidal endothelial cells [TOM p572]",
            "When is scaling done in pregnancy?|Second trimester [TOM p572]",
            "When does the enlargement subside?|One month postpartum [TOM p572]",
            "Chlorhexidine schedule?|0.2 percent twice daily for 2 weeks [TOM p572]",
            "Typical sign in puberty?|Prominent bulbous interproximal papillae [TOM p572]",
            "Why is the lingual side spared in puberty?|The tongue prevents heavy accumulation of irritants [TOM p572]",
            "Does it vanish after puberty?|Only when local irritants are removed [TOM p573]"
        )
    },
    {
        "id": "om_m21_nug",
        "title": "Necrotizing Ulcerative Gingivitis (Trench Mouth, Vincent's Infection)",
        "badge": "15-Mark Essay Model",
        "category": _CAT,
        "reading_time": "13 min read",
        "key_points": [
            "Endogenous infection by fusiform bacilli and spirochetes, also Bacteroides intermedius (TOM p573).",
            "Age 16 to 30 years; stress, smoking, malnutrition, AIDS predispose (TOM p573).",
            "Punched out, crater like ulcers of papillae and margin with a gray slough and linear erythema (TOM p573).",
            "Metallic taste, fetid odor, woody teeth, spontaneous bleeding (TOM p573).",
            "Swab, 3 percent hydrogen peroxide rinses, penicillin or erythromycin with metronidazole 400 mg (TOM p574)."
        ],
        "clinical_pearl": "The slough of ANUG peels off easily, that of diphtheria with difficulty and that of syphilis not at all (TOM p575).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definition",
                "content": """### Likely Questions (Long Essay is the Textbook's Own Question, p589; Others Predicted)
* **Long Essay (15 Marks):** Write in detail about the etiology, clinical features, differential diagnosis and management of necrotizing ulcerative gingivitis.
* **Short Notes (5 Marks each):** (a) Vincent's infection; (b) Predisposing factors of ANUG; (c) ANUG versus herpetic gingivostomatitis; (d) Staging of NUG.
* **Brief Answers (2 Marks each):** (1) Synonyms; (2) Causative organisms; (3) Pseudomembrane; (4) Stage IV; (5) Drugs of choice.

### Formal Verbatim Definition *(TOM p573)*
> "It is an endogenous oral infection that is characterized by necrosis of gingiva."

**Synonyms:** trench mouth, Vincent's infection, acute ulceromembranous gingivitis, fusospirochetal gingivitis, acute ulcerative gingivitis *(TOM p573)*."""
            },
            {
                "title": "2. Etiology",
                "content": """### Etiology *(TOM p573)*
| Group | Factors |
| :--- | :--- |
| **Bacteria** | Fusiform bacilli and spirochetes; *Bacteroides intermedius* |
| **Local** | Poor hygiene, marginal gingivitis, faulty restorations, deep pockets, trauma from maloccluded teeth, **smoking** |
| **Nutritional** | Vitamin C and B2 deficiency, marked malnutrition |
| **Debilitating disease** | Leukemia, aplastic anemia, syphilis, severe gastrointestinal disturbance, AIDS |
| **Psychosomatic** | Stress, increased adrenocortical secretion |

Organisms act on the tissue directly or by triggering inflammation."""
            },
            {
                "title": "3. Clinical Features and Stages",
                "content": """### Clinical Features *(TOM p573)*
* **Age 16 to 30 years**; also children of low socioeconomic groups in underdeveloped countries.
* **Symptoms:** sudden pain, tenderness, profuse salivation, **metallic taste**, spontaneous bleeding, loss of taste, less pleasure from smoking, **fetid odor**.
* **Teeth:** seem extruded, sensitive to pressure, **woody**, slightly mobile.
* **Lesion:** **punched out, crater like** ulcers on papillae and margin; **gray pseudomembranous slough** marked off by linear erythema; removal leaves a raw surface. Blunted papillae.
* May reach cheek, lip, tongue, palate, pharynx. Untreated: periodontal destruction and denuded roots.
* **Systemic:** enlarged regional nodes, slight fever; in severe cases high fever, fast pulse, loss of appetite, lassitude.

### Stages *(TOM p573-574)*
| Stage | Extent |
| :--- | :--- |
| **I** | Tips of the interdental papillae; marked bleeding on probing |
| **II** | Marginal gingiva, punched out |
| **III** | Attached gingiva as well |
| **IV** | Bone denuded |

**Radiograph:** in severe cases with extensive cratering, destruction of the underlying crestal bone *(DMR p439)*."""
            },
            {
                "title": "4. Diagnosis and Differential Diagnosis",
                "content": """### Histology *(TOM p574)*
Epithelium replaced by a pseudomembrane of fibrin, necrotic cells, neutrophils and microorganisms; hyperemic connective tissue with dense PMN infiltrate; plasma cells at the periphery.

### ANUG versus Acute Herpetic Gingivostomatitis, Table 21.3 *(TOM p574)*
| ANUG | Herpetic gingivostomatitis |
| :--- | :--- |
| Host and bacteria, probably fusospirochetal | Specific virus |
| Necrotizing | Diffuse erythema; vesicle ruptures |
| Punched out margin; membrane peels off leaving raw areas | Slight depression, oval or spherical ulcer |
| Rare in children | Mostly children |
| No definite duration | 7 to 10 days |

### ANUG, Diphtheria and Secondary Syphilis, Table 21.4 *(TOM p575)*
| Feature | ANUG | Diphtheria | Secondary syphilis |
| :--- | :--- | :--- | :--- |
| **Cause** | Fusospirochetes | *Corynebacterium diphtheriae* | *Treponema pallidum* |
| **Site** | Marginal gingiva | Throat, fauces, tonsil | Any site; rarely marginal gingiva |
| **Membrane** | Removed easily | Removed with difficulty | Not detachable |
| **Pain** | Painful | Less | Minimal |
| **Serology** | Normal | Normal | Abnormal |
| **Contagion** | Doubtful | Contagious | Direct contact only |

### Others *(TOM p574)*
Agranulocytosis (blood picture, little inflammation); cytostatic or immunosuppressive therapy (history); benign mucous pemphigoid (erosion, no necrosis, adults); pemphigus (chronic, older, skin); lichen planus of pemphigoid type (not acute, no odor, whitish); gonococcal stomatitis (grayish membrane, raw bleeding surface); syphilitic gingivitis; candidiasis (white, wipes off, fungi); tubercular ulcer (less acute); streptococcal gingivostomatitis (posterior erythema, no necrosis)."""
            },
            {
                "title": "5. Management & Must-Draw",
                "content": """### Management *(TOM p574)*
1. **Isolate and dry; topical anesthetic; after 2 to 3 minutes** swab off the pseudomembrane; clean with warm water; remove superficial calculus.
2. **Rinse every 2 hours** with equal parts of warm water and **3 percent hydrogen peroxide**; 0.12 percent chlorhexidine twice daily is also effective.
3. **Antibiotics** in severe disease with lymphadenopathy: penicillin V 250 or 500 mg 6 hourly, or erythromycin 250 or 500 mg 6 hourly, with **metronidazole 400 mg 8 hourly**, for 7 days.
4. **Scaling** if sensitivity permits; complete curettage and root planing later.
5. **Support:** copious fluids, nutritional supplements.

**Must-draw:** Four stages of NUG and the punched out papilla with gray slough. """ + _VIEW
            }
        ],
        "comparisons": [
            _cmp("ANUG versus Herpetic Gingivostomatitis (TOM p574)", "Feature|ANUG|Herpetic",
                 "Cause|Fusospirochetes and host|Virus",
                 "First lesion|Necrosis of the papilla|Vesicle",
                 "Age|Rare in children|Mostly children",
                 "Duration|Not definite|7 to 10 days"),
        ],
        "must_draw": "Lower incisors with blunted, punched out papillae under a gray slough and a red line, followed by small panels of stages I to IV ending in bare bone.",
        "viva_questions": _vq(
            "Why is it called trench mouth?|It was prevalent in combat trenches [TOM p573]",
            "Which organisms cause it?|Fusiform bacilli and spirochetes [TOM p573]",
            "Commonest age?|16 to 30 years [TOM p573]",
            "Typical taste and odor?|Metallic taste and fetid odor [TOM p573]",
            "Describe the lesion.|Punched out, crater like ulcer of papilla and margin with a gray slough [TOM p573]",
            "How do the teeth feel?|Slightly extruded, with a woody sensation [TOM p573]",
            "Which vitamins are concerned?|Vitamin C and vitamin B2 [TOM p573]",
            "What is stage IV NUG?|Denudation of bone [TOM p574]",
            "Which rinse is used?|Equal warm water and 3 percent hydrogen peroxide every 2 hours [TOM p574]",
            "Metronidazole dose?|400 mg 8 hourly for 7 days [TOM p574]",
            "Which membrane cannot be detached?|That of secondary syphilis [TOM p575]",
            "How does ANUG differ from diphtheria in site?|ANUG affects marginal gingiva, diphtheria the throat, fauces and tonsil [TOM p575]",
            "How long does herpetic gingivostomatitis last?|7 to 10 days by the table [TOM p574]",
            "Can ANUG show on a radiograph?|Yes, crestal bone destruction in severe cases with cratering [DMR p439]"
        )
    },
    {
        "id": "om_m21_nonplaque",
        "title": "Non-plaque-induced Gingival Diseases: Bacterial, Viral, Fungal and Systemic",
        "badge": "15-Mark Essay Model",
        "category": _CAT,
        "reading_time": "10 min read",
        "key_points": [
            "Bacterial: Neisseria gonorrhoeae, Treponema pallidum, streptococci, Mycobacterium chelonae (TOM p574).",
            "Primary herpes: vesicles rupture in about 24 hours; incubation one week; heals in 10 to 14 days (TOM p574-575).",
            "Zoster: unilateral painful ulcers of gingiva, tongue and palate (TOM p575).",
            "Linear gingival erythema: red band of the free gingiva, no pocket, not cured by plaque control (TOM p575).",
            "Allergy: type I by IgE, or more often type IV by T cells (TOM p576)."
        ],
        "clinical_pearl": "A thin red line along the free gingiva that ignores good brushing is a sign of immunosuppression, not of poor hygiene (TOM p575).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": _PRED + """
* **Long Essay (15 Marks):** Discuss non-plaque-induced gingival diseases.
* **Short Notes (5 Marks each):** (a) Primary herpetic gingivostomatitis; (b) Linear gingival erythema; (c) Desquamative gingivitis; (d) Gingiva in leukemia.
* **Brief Answers (2 Marks each):** (1) Latency of herpes simplex; (2) Shingles; (3) Gingival candidiasis; (4) Histoplasmosis; (5) Allergic reaction types."""
            },
            {
                "title": "2. Bacterial and Viral",
                "content": """### Bacterial *(TOM p574)*
* Rare: non-plaque organisms override innate immunity, in immunocompromised or other individuals.
* *Neisseria gonorrhoeae*, *Treponema pallidum*, streptococci, *Mycobacterium chelonae*.
* Fiery red, edematous, painful ulcers; asymptomatic chancres or mucous patches; or atypical inflamed gingivitis. **Biopsy with microbiology** gives the cause.

### Herpetic Gingivostomatitis *(TOM p574-575)*
* **Herpes simplex virus** enters a nerve ending, travels to the **trigeminal ganglion** and stays latent for years.
* **Incubation** one week. Painful severe gingivitis; discrete spherical **gray vesicles** on gingiva, labial and buccal mucosa, soft palate, pharynx, sublingual mucosa and tongue.
* Rupture after about **24 hours**: small ulcers with a red raised halo and yellowish or grayish white center. Fever and lymphadenopathy.
* Heals without scars in **10 to 14 days**.
* **Treatment:** careful plaque removal; acyclovir or valacyclovir in severe cases and immunodeficiency.

### Herpes Zoster *(TOM p575)*
* **Varicella-zoster virus:** chickenpox in children, reactivated in adults as shingles.
* **Unilateral**, severe pain; gingiva, tongue, palate; heals in 1 to 2 weeks.
* **Treatment:** soft or liquid diet, rest, atraumatic plaque removal, diluted chlorhexidine, antiviral drug."""
            },
            {
                "title": "3. Fungal",
                "content": """### Fungal *(TOM p575)*
| Disease | Features | Diagnosis and treatment |
| :--- | :--- | :--- |
| **Candidiasis** | Proteinase-positive *Candida albicans*; low defense, low saliva, smoking, steroids, broad-spectrum antibiotics. Red attached gingiva, granular surface | Culture, smear, biopsy. Nystatin, amphotericin B, miconazole |
| **Linear gingival erythema** | Sign of immunosuppression; distinct red band limited to the **free gingiva**; no attachment loss or pocket | Does not respond to plaque control |
| **Histoplasmosis** | *Histoplasma capsulatum*; granulomatous; acute or chronic pulmonary disease. Nodular or papillary, later ulcerative and painful with loss of gingiva; may look malignant | Clinical picture, histopathology, culture |"""
            },
            {
                "title": "4. Systemic Manifestations",
                "content": """### Mucocutaneous Disorders *(TOM p575)*
* **Desquamative lesions and ulcers:** lichen planus, pemphigoid, pemphigus vulgaris, erythema multiforme, lupus erythematosus.
* **Others presenting as desquamative gingivitis:** factitious injury, graft versus host disease, Wegener's granulomatosis, foreign body gingivitis, Kindler syndrome, squamous cell carcinoma.

### Allergic Reactions *(TOM p576)*
* Uncommon: mucosa needs a much higher concentration of allergen than skin.
* **Type I** (immediate, IgE) or, more often, **type IV** (delayed, T cells).
* Due to dental restorative materials, or to oral hygiene products, food and chewing gum.

### Hematological *(TOM p576)*
* **Leukemia:** swelling (leukemic infiltration and plaque), ulceration, petechiae, erythema; commoner in acute forms. Spontaneous bleeding from **thrombocytopenia**. Aim: prevent infection and bleeding; strict oral hygiene.
* **Iron deficiency anemia:** enlargement in some cases."""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **Both sides: simplex. One side: zoster** *(TOM p574-575)* (short form is extra).

**Must-draw:** Panels of herpetic ulcers, unilateral zoster and the linear erythematous band. """ + _VIEW
            }
        ],
        "comparisons": [
            _cmp("Primary Herpes versus Zoster (TOM p574-575)", "Feature|Herpetic gingivostomatitis|Herpes zoster",
                 "Virus|Herpes simplex|Varicella-zoster",
                 "Distribution|Widespread|Unilateral",
                 "Healing|10 to 14 days|1 to 2 weeks",
                 "Clue|Fever, vesicles, soreness|Severe pain on one side"),
            _cmp("Linear Gingival Erythema versus Plaque Gingivitis (TOM p566, p575)", "Feature|Linear gingival erythema|Plaque gingivitis",
                 "Site|Free gingiva, distinct band|Papilla, margin",
                 "Response to plaque control|None|Resolves",
                 "Meaning|Immunosuppression|Poor hygiene"),
        ],
        "must_draw": "Three gingival panels: scattered round ulcers with red halos; ulcers on one side of the midline only; a thin bright red band along the free margin.",
        "viva_questions": _vq(
            "Name bacteria causing non-plaque gingival infection.|Neisseria gonorrhoeae, Treponema pallidum, streptococci and Mycobacterium chelonae [TOM p574]",
            "Where does herpes simplex stay latent?|Trigeminal ganglion [TOM p574]",
            "When do the vesicles rupture?|After about 24 hours [TOM p574]",
            "Incubation period of primary herpes?|One week [TOM p575]",
            "Does it scar?|No, it heals without scarring in 10 to 14 days [TOM p575]",
            "Which antivirals are used?|Acyclovir or valacyclovir [TOM p575]",
            "How is zoster recognized?|Unilateral lesions with severe pain [TOM p575]",
            "What is linear gingival erythema?|A distinct red band limited to the free gingiva, a sign of immunosuppression [TOM p575]",
            "Typical gingival candidiasis?|Red attached gingiva with a granular surface [TOM p575]",
            "What can histoplasmosis resemble?|A malignant tumor [TOM p575]",
            "Name three causes of desquamative gingivitis.|Lichen planus, pemphigoid and pemphigus vulgaris [TOM p575]",
            "Which allergic type is more frequent in the mouth?|Type IV, mediated by T cells [TOM p576]",
            "Why do leukemic patients bleed?|Thrombocytopenia [TOM p576]"
        )
    },
    {
        "id": "om_m21_recession_trauma",
        "title": "Gingival Recession, Traumatic Lesions and Foreign Body Reaction",
        "badge": "Short Essay Model",
        "category": _CAT,
        "reading_time": "6 min read",
        "key_points": [
            "Miller's classes I to IV depend on the mucogingival junction and interdental loss (TOM p576).",
            "Classes I and II: complete root coverage; III and IV: partial or none (TOM p576).",
            "Aspirin, cocaine, chlorhexidine and paraformaldehyde cause chemical injury (TOM p577).",
            "Heavy brushing, abrasive paste and horizontal strokes cause physical injury (TOM p577).",
            "Amalgam tattoo is the common foreign body reaction (TOM p577)."
        ],
        "clinical_pearl": "Look between the teeth before promising root coverage. If interdental bone or papilla is lost, the class is III or IV and full coverage will fail (TOM p576).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": _PRED + """
* **Long Essay (15 Marks):** Classify gingival recession and discuss its causes and management.
* **Short Notes (5 Marks each):** (a) Miller's classification; (b) Traumatic lesions of the gingiva; (c) Factitious injury; (d) Foreign body reaction of the gingiva.
* **Brief Answers (2 Marks each):** (1) Class II recession; (2) Aspirin burn; (3) Pizza burn; (4) Root coverage in class III; (5) Oral piercing."""
            },
            {
                "title": "2. Miller's Classification",
                "content": """### Gingival Recession, Miller *(TOM p576)*
| Class | Marginal recession | Interdental loss | Root coverage |
| :--- | :--- | :--- | :--- |
| **I** | Does not reach the mucogingival junction | None | Complete |
| **II** | To or beyond the junction | None | Complete |
| **III** | To or beyond the junction | Bone and/or soft tissue loss, or malpositioned teeth | Partial or none |
| **IV** | To or beyond the junction | Severe loss and/or severe malposition | Partial or none |

**Management:** periodontal plastic surgery."""
            },
            {
                "title": "3. Traumatic Lesions",
                "content": """### Traumatic Lesions *(TOM p577)*
| Injury | Causes |
| :--- | :--- |
| **Chemical** | Chlorhexidine desquamation, acetylsalicylic acid (aspirin) burn, cocaine burn, sloughing from dentifrice detergents, paraformaldehyde necrosis |
| **Physical** | Heavy brushing force, abrasive dentifrice, horizontal strokes; damage to the interdental papilla |
| **Factitious** | Picking or scratching with fingernail or pins, oral piercing, overuse of toothpicks; leads to recession |
| **Thermal** | Hot beverages, pizza, melted cheese; palatal and labial mucosa; painful, red or sloughing, vesicles, ulcers, petechiae or erosions |"""
            },
            {
                "title": "4. Foreign Body Reaction",
                "content": """### Foreign Body Reaction *(TOM p577)*
* Foreign material enters gingival connective tissue through ulcerated epithelium.
* Common example: **amalgam tattoo**.
* **Chewing sticks** can leave a piece of stick in the gingiva, with inflammation."""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **I and II: bone between the teeth intact. III and IV: lost** *(TOM p576)*.

**Must-draw:** Four teeth with Miller's classes and the mucogingival line. """ + _VIEW
            }
        ],
        "comparisons": [
            _cmp("Class I to IV at a Glance (TOM p576)", "Class|Reaches mucogingival junction|Interdental loss|Coverage",
                 "I|No|No|Complete",
                 "II|Yes|No|Complete",
                 "III|Yes|Yes, or malposition|Partial or none",
                 "IV|Yes|Severe|Partial or none"),
        ],
        "must_draw": "Four teeth in a row with a dashed mucogingival line: recession short of the line, to the line, to the line with a lost papilla, and to the line with severe interdental loss.",
        "viva_questions": _vq(
            "Whose classification of recession is used?|Miller's [TOM p576]",
            "Define class I.|Recession not reaching the mucogingival junction, no interdental loss [TOM p576]",
            "Define class II.|Recession to or beyond the junction with no interdental loss [TOM p576]",
            "What is added in class III?|Interdental bone or soft tissue loss, or malposition of teeth [TOM p576]",
            "Which classes allow complete root coverage?|I and II [TOM p576]",
            "What treatment is used?|Periodontal plastic surgery [TOM p576]",
            "Name three chemical injuries.|Aspirin burn, cocaine burn and chlorhexidine desquamation [TOM p577]",
            "Which brushing motion is harmful?|Horizontal movement [TOM p577]",
            "What is a factitious injury?|Self-inflicted, such as scratching with a fingernail or pin [TOM p577]",
            "Which sites suffer thermal burns?|Palatal and labial mucosa [TOM p577]",
            "Name foods that burn.|Hot beverages, pizza and melted cheese [TOM p577]",
            "Common foreign body reaction?|Amalgam tattoo [TOM p577]"
        )
    },
    {
        "id": "om_m21_carcinoma_gingiva",
        "title": "Carcinoma of the Gingiva",
        "badge": "Short Essay Model",
        "category": _CAT,
        "reading_time": "7 min read",
        "key_points": [
            "Squamous cell carcinoma linked with tobacco; 5th and 6th decades (TOM p577).",
            "Mandible more than maxilla; edentulous premolar-molar area; fixed gingiva (TOM p577).",
            "Loose teeth may be the first symptom; bone is invaded early (TOM p577).",
            "Three patterns of bone loss: permeated, moth-eaten and pressure (TOM p577).",
            "Lesions under 3 cm: 80 percent cured by surgery (TOM p578)."
        ],
        "clinical_pearl": "One loose tooth in a tobacco user with a clean mouth is carcinoma until the film and biopsy say otherwise. Periodontitis has smooth, sclerotic margins; carcinoma does not (TOM p577).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": _PRED + """
* **Long Essay (15 Marks):** Describe carcinoma of the gingiva and its differentiation from periodontitis.
* **Short Notes (5 Marks each):** (a) Clinical features of gingival carcinoma; (b) Radiographic types of bone destruction; (c) Periodontitis versus carcinoma of gingiva; (d) Invasion in gingival carcinoma.
* **Brief Answers (2 Marks each):** (1) Permeated type; (2) Moth-eaten type; (3) Pressure type; (4) Commonest site; (5) Cure rate."""
            },
            {
                "title": "2. Clinical Features",
                "content": """### Clinical Features *(TOM p577)*
* **Type and cause:** squamous cell carcinoma; tobacco habits.
* **Age:** 5th and 6th decades.
* **Site:** mandibular more than maxillary gingiva; mostly **edentulous** areas; **fixed** more than free gingiva; premolar-molar area.
* **Spread:** in the maxilla, to the sinus, palate or tonsillar pillars; early to periosteum and bone.
* **Appearance:** ulceration, purely erosive, exophytic, granular or verrucous.
* **Symptom:** loosening of teeth may come first."""
            },
            {
                "title": "3. Radiographic Features",
                "content": """### Bone Destruction *(TOM p577)*
| Type | Appearance |
| :--- | :--- |
| **Permeated** | Ragged ill-defined margins, like water soaking into sand; destroys the mandibular canal |
| **Moth-eaten** | Remnants of bony fragments |
| **Pressure** | Dished out concavity with relatively smooth margins |

Also rarefaction with small bony remnants, cortical destruction and pathologic fracture."""
            },
            {
                "title": "4. Diagnosis and Management",
                "content": """### Periodontitis versus Carcinoma, Table 21.5 *(TOM p577)*
| Feature | Periodontitis | Carcinoma of gingiva |
| :--- | :--- | :--- |
| **Bone margin** | Smooth, well defined | Infiltrative, ill-defined |
| **Sclerosis** | Around the margin | None |
| **Small bony fragments** | None | In most cases |
| **Extent** | Generalized; if localized, a specific cause exists | Localized |

**Diagnosis:** ulcerative growth with a tobacco history; **biopsy** shows squamous cell carcinoma *(TOM p577-578)*.

**Management:** surgery; localized lesions under **3 cm** were cured in **80 percent** *(TOM p578)*.

DMR adds: extensive localized destruction with a very invasive tendency; correlate clinically *(DMR p447)*."""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **Fragments and fuzzy edges mean cancer** *(TOM p577)*.

**Must-draw:** The three patterns of bone destruction beside horizontal periodontitis. """ + _VIEW
            }
        ],
        "comparisons": [
            _cmp("Three Patterns of Bone Destruction (TOM p577)", "Feature|Permeated|Moth-eaten|Pressure",
                 "Margin|Ragged, ill-defined|Irregular with fragments|Relatively smooth",
                 "Picture|Water into sand|Moth-eaten cloth|Dished out",
                 "Note|Destroys the mandibular canal|Bony remnants|Concavity"),
        ],
        "must_draw": "Three jaw segments: ragged permeated edge, moth-eaten area with islands of bone, smooth dished out concavity; a fourth with even horizontal loss for periodontitis.",
        "viva_questions": _vq(
            "Commonest cancer of the gingiva?|Squamous cell carcinoma [TOM p577]",
            "Habit responsible?|Tobacco [TOM p577]",
            "Age group?|5th and 6th decades [TOM p577]",
            "Which jaw is affected more?|Mandible [TOM p577]",
            "Which area of the arch?|Edentulous premolar-molar area [TOM p577]",
            "First symptom in some patients?|Loosening of teeth [TOM p577]",
            "Why is bone invaded early?|Periosteum and bone lie close beneath the gingiva [TOM p577]",
            "Name the three radiographic types.|Permeated, moth-eaten and pressure [TOM p577]",
            "What is the permeated type compared to?|Water permeating into sand [TOM p577]",
            "How does the bone margin differ in periodontitis?|Smooth and well defined with sclerosis [TOM p577]",
            "Where are residual bony fragments found?|In most carcinomas, not in periodontitis [TOM p577]",
            "Cure rate of lesions under 3 cm?|80 percent by surgical excision [TOM p578]"
        )
    },
    {
        "id": "om_m21_pocket",
        "title": "Periodontitis: Etiology, Pathogenesis and Periodontal Pockets",
        "badge": "15-Mark Essay Model",
        "category": _CAT,
        "reading_time": "10 min read",
        "key_points": [
            "Clinically detectable attachment loss separates periodontitis from gingivitis (TOM p578).",
            "Gingival pocket: no tissue destruction. Periodontal pocket: destruction (TOM p578).",
            "Suprabony: base coronal to bone. Infrabony: base apical to bone (TOM p578-579).",
            "Collagen is lost first, then the junctional epithelium migrates and detaches (TOM p579).",
            "Pockets do not show on films; use a probe, guttapercha or silver points (TOM p579)."
        ],
        "clinical_pearl": "A radiograph shows where bone was, not where the pocket is. Only a probe finds a pocket; a guttapercha point shows its depth on the film (TOM p579).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definition",
                "content": _PRED + """
* **Long Essay (15 Marks):** Define periodontitis. Discuss its etiology and the pathogenesis of the periodontal pocket.
* **Short Notes (5 Marks each):** (a) Classification of pockets; (b) Pathogenesis of the pocket; (c) Open contacts; (d) Management of pockets.
* **Brief Answers (2 Marks each):** (1) False pocket; (2) Infrabony pocket; (3) Role of neutrophils; (4) Guttapercha points; (5) Secondary local factors.

### Formal Verbatim Definition *(TOM p578)*
> "Periodontitis is defined as an inflammatory disease of the supporting tissues of the teeth caused by specific microorganism resulting in progressive destruction of the periodontal ligament and alveolar bone with pocket formation, recession or both."

**Three clinical manifestations:** chronic, aggressive, and as a manifestation of systemic disease *(TOM p578)*."""
            },
            {
                "title": "2. Etiology",
                "content": """### Etiology *(TOM p578)*
* **Multifactorial:** host and environment.
* **Open contact:** food debris is trapped; more bone loss than at closed contacts.
* **Microorganisms:** mainly **anaerobic** plaque bacteria on the root; chronic inflammation, pocket, apical migration, bone loss.
* **Immune system:** neutrophils, granulocytes and monocytes destroy bacteria and protect.
* **Secondary local factors:** calculus, carious cavities, overhanging margins, perforation by pins or posts, overerupted opposing teeth, impinging partial dentures.

### Course *(TOM p578)*
Gingivitis spreads to the root surface: bone resorption, pocket, ligament damage, tooth loss. Complications: **periodontal abscess and osteomyelitis**."""
            },
            {
                "title": "3. Classification of Pockets",
                "content": """### Pockets *(TOM p578-579)*
| Type | Other names | Meaning |
| :--- | :--- | :--- |
| **Gingival** | Relative, false | Gingival enlargement without destruction |
| **Periodontal** | Absolute, true | Destruction of supporting tissue; loosening and exfoliation |
| **Suprabony** | Supracrestal, supra-alveolar | Base **coronal** to the alveolar bone |
| **Infrabony** | Intrabony, subcrestal, intra-alveolar | Base **apical** to the adjacent bone |"""
            },
            {
                "title": "4. Pathogenesis and Features of the Pocket",
                "content": """### Pathogenesis *(TOM p579)*
1. Microorganisms and their products deepen the sulcus.
2. Inflammation of the connective tissue wall.
3. Exudate degenerates connective tissue and gingival fibers.
4. **Collagen is destroyed** just apical to the junctional epithelium by collagenase and lysosomal enzymes of PMNs and macrophages.
5. Apical part of the **junctional epithelium proliferates** along the root in finger-like projections.
6. Coronal part **detaches** as PMNs invade it; the base of the sulcus shifts apically.

### Features *(TOM p579)*
* Bleeding, suppuration, mobility, diastema; pus on digital pressure.
* Localized or deep bone pain; inner wall painful to a probe.
* Bluish red, thickened margin; bluish red vertical zone from the margin to the alveolar mucosa.
* **Film:** pocket not seen; **guttapercha or calibrated silver points** show the attachment level.
* **Laboratory:** circulatory stagnation and destroyed gingival fibers give the discoloration.

### Management *(TOM p579)*
Irrigation with chemotherapeutic agents (squeeze bottle, blunt needle); **flap surgery** to eliminate pockets."""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **False pocket: gingiva goes up. True pocket: attachment goes down** *(TOM p578)*.

**Must-draw:** Normal sulcus, gingival, suprabony and infrabony pockets side by side. """ + _VIEW
            }
        ],
        "comparisons": [
            _cmp("Suprabony versus Infrabony Pocket (TOM p578-579; DMR p439-443)", "Feature|Suprabony|Infrabony",
                 "Base|Coronal to bone crest|Apical to bone crest",
                 "Bone loss pattern|Horizontal (extra link)|Vertical or angular (extra link)",
                 "Synonym|Supracrestal|Subcrestal, intra-alveolar"),
            _cmp("Gingival versus Periodontal Pocket (TOM p578)", "Feature|Gingival|Periodontal",
                 "Cause of depth|Enlarged gingiva|Loss of attachment",
                 "Supporting tissue|Intact|Destroyed",
                 "Name|False, relative|True, absolute"),
        ],
        "must_draw": "Four tooth sections: normal sulcus; tall gingiva with intact bone; pocket base above a lowered crest; pocket base below the crest beside an angular defect.",
        "viva_questions": _vq(
            "Define periodontitis.|Inflammatory disease of the supporting tissues with progressive destruction of ligament and bone, with pocket, recession or both [TOM p578]",
            "What separates it from gingivitis?|Clinically detectable attachment loss [TOM p578]",
            "Which bacteria are mainly responsible?|Anaerobic bacteria [TOM p578]",
            "Why is an open contact harmful?|Food debris is trapped and more bone is lost [TOM p578]",
            "What is a false pocket?|Sulcus deepened by enlarged gingiva without tissue destruction [TOM p578]",
            "What is an infrabony pocket?|Its base is apical to the adjacent alveolar bone [TOM p579]",
            "Which tissue is destroyed first?|Collagen fibers just apical to the junctional epithelium [TOM p579]",
            "Which enzymes are responsible?|Collagenase and lysosomal enzymes of PMNs and macrophages [TOM p579]",
            "Why does the epithelium detach?|PMNs invade its coronal end and cohesion is lost [TOM p579]",
            "Can a pocket be seen on a radiograph?|No, it is a soft tissue change [TOM p579]",
            "What is placed to show its depth?|Guttapercha or calibrated silver points [TOM p579]",
            "Name two complications of periodontitis.|Periodontal abscess and osteomyelitis [TOM p578]"
        )
    },
    {
        "id": "om_m21_periodontal_abscess",
        "title": "Periodontal Abscess",
        "badge": "Short Essay Model",
        "category": _CAT,
        "reading_time": "6 min read",
        "key_points": [
            "Culmination of long chronic periodontitis (TOM p579).",
            "Orifice of a 5 to 8 mm pocket is occluded and bacteria multiply (TOM p579).",
            "Sudden extreme pain, swelling over the root, mobile tender tooth, pus from the crevice (TOM p579).",
            "Drain from the depth of the abscess to the gingiva (TOM p580).",
            "Extract if the root is denuded beyond the apical third (TOM p580)."
        ],
        "clinical_pearl": "Impacted foreign particles can also block the pocket. In a patient with repeated abscesses, test for uncontrolled diabetes (DMR p444, p447).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": _PRED + """
* **Long Essay (15 Marks):** Describe the pathogenesis, features and management of periodontal abscess.
* **Short Notes (5 Marks each):** (a) Periodontal abscess; (b) Gingival versus periodontal abscess; (c) Drainage of a periodontal abscess; (d) Perio-endo lesion.
* **Brief Answers (2 Marks each):** (1) Critical pocket depth; (2) Where pus exudes; (3) When to extract; (4) Radiographic change; (5) Histology."""
            },
            {
                "title": "2. Pathogenesis",
                "content": """### Pathogenesis
* Pre-existing pocket of about **5 to 8 mm**; soft tissue fits the neck of the tooth so tightly that the orifice is occluded *(TOM p579)*.
* DMR adds occlusion by **foreign particles** lodged in the pocket *(DMR p444)*.
* Bacteria multiply in the depth; pus forms; swelling can destroy the cortical plate *(TOM p579)*."""
            },
            {
                "title": "3. Clinical Features and Diagnosis",
                "content": """### Clinical Features *(TOM p579)*
* Starts at the gingival crevice and extends along one or more root surfaces, often to the apical region.
* Sudden onset, **extreme pain**, distension, discomfort.
* Swelling of the soft tissue over the root; tooth **tender and mobile**; pus from the crevice.

### Diagnosis
* **Histology:** central cavity of pus, walled off by the root on one side and connective tissue on the other *(TOM p579)*.
* **Radiograph:** a generalized radiolucency may form if it persists; some bone may re-form after treatment *(DMR p444)*. An extensive area of loss at the upper premolar is shown as a **perio-endo lesion** *(DMR p444)*."""
            },
            {
                "title": "4. Management",
                "content": """### Management *(TOM p580)*
1. **Analgesics and antibiotics.**
2. **Incision and drainage** of the fluctuant abscess, from the depth of the cavity to the gingiva, extending into the soft tissue of the root surface.
3. **Tooth retained** if surrounding tissue is normal: debride the root, remove granulation tissue, treat for new attachment and regeneration.
4. **Extraction** and curettage of the socket if roots are denuded beyond the apical third."""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **Pus at the crevice points to the periodontium** *(TOM p579)*.

**Must-draw:** Tooth with a blocked deep pocket, pus along the root and the line of incision. """ + _VIEW
            }
        ],
        "comparisons": [
            _cmp("Save or Extract (TOM p580)", "Decision|Condition|Step",
                 "Save|Surrounding tissue normal|Root debridement, regeneration",
                 "Extract|Root denuded beyond the apical third|Extraction and curettage"),
        ],
        "must_draw": "Section of a tooth with a deep pocket whose mouth is closed, yellow pus spreading beside the root, bulging gingiva and a dashed incision from the depth to the margin.",
        "viva_questions": _vq(
            "What usually precedes a periodontal abscess?|A long period of chronic periodontitis [TOM p579]",
            "At what pocket depth does it occur?|About 5 to 8 mm [TOM p579]",
            "What event triggers it?|Occlusion of the pocket orifice [TOM p579]",
            "What else can block the pocket?|Foreign particles [DMR p444]",
            "Main symptom?|Sudden extreme pain [TOM p579]",
            "Where does pus come out?|From the gingival crevice [TOM p579]",
            "State of the tooth?|Tender and mobile [TOM p579]",
            "Histology?|Pus cavity between the root and a connective tissue wall [TOM p579]",
            "Direction of the incision?|From the depth of the abscess cavity to the gingiva [TOM p580]",
            "When is the tooth extracted?|When the root is denuded beyond its apical third [TOM p580]",
            "Radiographic change if it persists?|A generalized radiolucency [DMR p444]",
            "Which systemic disease favors these abscesses?|Uncontrolled diabetes [DMR p447]"
        )
    },
    {
        "id": "om_m21_chronic_periodontitis",
        "title": "Chronic Periodontitis",
        "badge": "15-Mark Essay Model",
        "category": _CAT,
        "reading_time": "11 min read",
        "key_points": [
            "Commonest form; slowly progressive, usually painless; adults, but also children (TOM p580-581).",
            "Extent: low 1-10, medium 11-20, high over 20 sites (TOM p580).",
            "Smoking risk 2.5 to 7.0; it also impairs the response to therapy (TOM p580).",
            "Films: blunted crest, horizontal, vertical and furcation loss, widened PDL, floating teeth (TOM p581).",
            "Scaling in mild to moderate disease; flap surgery in moderate to severe disease (TOM p582)."
        ],
        "clinical_pearl": "Diabetes and periodontitis worsen each other: poor control increases bone loss and periodontitis reduces glycemic control (TOM p581).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": _PRED + """
* **Long Essay (15 Marks):** Describe the etiology, clinical and radiographic features and management of chronic periodontitis.
* **Short Notes (5 Marks each):** (a) Risk factors; (b) Radiographic features; (c) Management of chronic periodontitis; (d) Diabetes and periodontitis.
* **Brief Answers (2 Marks each):** (1) Extent in sites; (2) Floating teeth; (3) Smoking risk; (4) Percussion sound; (5) Desensitizing agents."""
            },
            {
                "title": "2. Nature and Classification",
                "content": """### Nature *(TOM p580)*
* Most common form; prevalent in adults, also seen in children. Slowly progressive, with possible acute exacerbation at any stage.
* **Constant features:** inflammation, bleeding on probing, reduced resistance to probing, loss of attachment and bone.
* **Variable features:** enlargement, recession, furcation involvement, mobility, drifting, exfoliation.
* Only a few individuals have advanced destruction; it affects specific teeth; progress is continuous with brief exacerbations and occasional remission.

### Classification *(TOM p580)*
| Extent | Sites | Severity | Attachment loss |
| :--- | :--- | :--- | :--- |
| **Low** | 1 to 10 | **Mild** | 1-2 mm |
| **Medium** | 11 to 20 | **Moderate** | 3-4 mm |
| **High** | Over 20 | **Severe** | More than 5 mm |"""
            },
            {
                "title": "3. Risk Factors",
                "content": """### Risk Factors *(TOM p580-581)*
* **Microbial plaque:** crucial; the course is governed by host risk factors.
* **Age:** cumulative effect over a lifetime.
* **Smoking:** risk **2.5 to 7.0**; poorer response to therapy.
* **PMN:** reduced number or function.
* **Drugs:** phenytoin, nifedipine, cyclosporine.
* **Hormones:** pregnancy, puberty, menopause.
* **Immunosuppression:** drugs, HIV.
* **Nutrition:** vitamin C deficiency increases gingival bleeding.
* **Diabetes mellitus:** two-way relation.
* **Psychogenic:** stress; immunosuppressive effects.
* **Genetic:** high inherited component; cytokine gene polymorphisms, not yet confirmed."""
            },
            {
                "title": "4. Clinical and Radiographic Features",
                "content": """### Clinical *(TOM p581)*
* Both sexes equally; older ages; usually generalized, some areas deeper.
* **Painless**; exposed roots sensitive to heat and cold; sometimes deep pain in the jaw.
* Gingiva pale to magenta, slightly or moderately swollen; loss of stippling; bleeding.
* Pockets of variable depth; recession in later stages exposes cementum.
* **Mobility** in advanced cases; **dull sound** on tapping; open embrasures.

### Radiographic *(TOM p581)*
* Blunting of the crest; loss of the corticated interdental margin; irregular edges.
* Horizontal, vertical or furcation loss; widened ligament space.
* **Floating teeth** in severe disease.

### Histology *(TOM p582)*
Lymphocytes and plasma cells; the inflamed area approaches the crest and the crestal fibers."""
            },
            {
                "title": "5. Management & Must-Draw",
                "content": """### Management *(TOM p582)*
1. Remove local irritants and prevent their return: the **primary goal**.
2. **Scaling and root planing** in mild to moderate disease.
3. **Flap surgery** in moderate to severe disease, furcation involvement, irregular bony defects, or teeth needing root alteration.
4. Antibiotics and analgesics around surgery.
5. **Chlorhexidine 0.2 percent** twice daily for 2 weeks after surgery.
6. **Desensitizing agents and topical fluoride** for at least 12 weeks after surgery.
7. Interdental cleaning aids.

**Must-draw:** Progress from normal to floating tooth, with the crest falling. """ + _VIEW
            }
        ],
        "comparisons": [
            _cmp("Chronic versus Aggressive Periodontitis (TOM p580-583)", "Feature|Chronic|Aggressive",
                 "Speed|Slow|Rapid",
                 "Age|Mostly adults|Circumpubertal, under 30 years",
                 "Plaque|Main factor|Inconsistent with the destruction",
                 "Family|Inherited component|Familial aggregation",
                 "Bone loss|Horizontal and vertical|Vertical at first molars and incisors (DMR p445)"),
        ],
        "must_draw": "Four stages of a lower molar: normal crest, blunted crest, half the root exposed with furcation loss, and a tooth floating in soft tissue.",
        "viva_questions": _vq(
            "Most common form of periodontitis?|Chronic periodontitis [TOM p580]",
            "What is high extent?|More than 20 sites [TOM p580]",
            "What is moderate severity?|3 to 4 mm clinical attachment loss [TOM p580]",
            "Risk attributed to tobacco?|Between 2.5 and 7.0 [TOM p580]",
            "How does diabetes relate to it?|Poor control worsens it, and periodontitis lowers glycemic control [TOM p581]",
            "Is it painful?|Usually painless [TOM p581]",
            "What sound does the tooth give on tapping?|A rather dull sound [TOM p581]",
            "First radiographic sign?|Blunting of the alveolar crest [TOM p581]",
            "When are floating teeth seen?|In severe periodontitis [TOM p581]",
            "Which cells infiltrate the gingiva?|Lymphocytes and plasma cells [TOM p582]",
            "Primary goal of treatment?|Removal of local irritants and prevention of their accumulation [TOM p582]",
            "When is flap surgery done?|In moderate to severe cases, furcation involvement and irregular defects [TOM p582]",
            "How long are desensitizing agents used after surgery?|At least 12 weeks [TOM p582]"
        )
    },
    {
        "id": "om_m21_aggressive_periodontitis",
        "title": "Aggressive Periodontitis",
        "badge": "15-Mark Essay Model",
        "category": _CAT,
        "reading_time": "11 min read",
        "key_points": [
            "Primary features: healthy patient, rapid destruction, familial aggregation (TOM p583).",
            "Actinobacillus actinomycetemcomitans dominates the localized form (TOM p582).",
            "Localized: circumpubertal, first molars and incisors, robust antibody response (TOM p583).",
            "Generalized: under 30, at least three other permanent teeth, poor antibody response (TOM p583).",
            "Films: vertical, arch or saucer-shaped loss with left-right symmetry (DMR p445)."
        ],
        "clinical_pearl": "The gingiva can look pink and healthy while the probe sinks deep. Probe first molars and incisors in every teenager, and call the brothers and sisters (TOM p583).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Aggressive Periodontitis is the Textbook's Own Short Question, p589; Others Predicted)
* **Long Essay (15 Marks):** Describe aggressive periodontitis: etiology, classification, features and management.
* **Short Notes (5 Marks each):** (a) Aggressive periodontitis; (b) Localized aggressive periodontitis; (c) Host response; (d) Antibiotics in aggressive periodontitis.
* **Brief Answers (2 Marks each):** (1) Primary features; (2) Main organism; (3) LAP and GAP; (4) Self-arresting loss; (5) Radiographic symmetry.

### Concept *(TOM p582)*
Formerly **early onset periodontitis**. Since the **1999** workshop, a group of rare, often severe, rapidly progressive forms, often with early onset and clustering in families."""
            },
            {
                "title": "2. Etiology and Pathogenesis",
                "content": """### Microorganisms *(TOM p582)*
| Form | Organisms |
| :--- | :--- |
| **Localized** (localized juvenile) | *Actinobacillus actinomycetemcomitans*; also *Capnocytophaga*, *Eikenella corrodens*, *Prevotella intermedia*, *Campylobacter rectus*; Gram positive streptococci, peptostreptococci, actinomycetes |
| **Generalized** (rapidly progressive) | *Porphyromonas gingivalis*, *Bacteroides forsythus*, *A. actinomycetemcomitans* |

### Host Response *(TOM p582)*
* A short course suggests a virulent infection, a susceptible host, or both.
* Intense PMN infiltrate; plasma cells make mainly **IgG**, less IgA; IgG in crevicular fluid is a line of defense.
* Reduced autologous mixed lymphocyte reaction; raised response to B-cell mitogen; high **PGE2 and IL-1 beta**; T-helper cells depressed against T-suppressor cells.
* Specific antibody higher in crevicular fluid than in blood.
* **PMN migration and function reduced**, with familial aggregation; other reports describe a hyperinflammatory state (autosomal dominant)."""
            },
            {
                "title": "3. Characteristics and Classification",
                "content": """### Primary Features *(TOM p583)*
1. Non-contributory medical history.
2. Rapid attachment loss and bone destruction.
3. Familial aggregation.

### Secondary Features *(TOM p583)*
Deposits inconsistent with destruction; raised *A. actinomycetemcomitans* (and *P. gingivalis* in some Far East populations); phagocyte abnormalities; hyper-responsive macrophages; loss may be **self-arresting**.

### Localized and Generalized Forms *(TOM p583)*
| Feature | Localized (LAP) | Generalized (GAP) |
| :--- | :--- | :--- |
| **Age** | Circumpubertal | Usually under 30; may be older |
| **Teeth** | First molar and incisor; at least two permanent teeth, one a first molar; no more than two others | At least three permanent teeth other than first molars and incisors |
| **Antibody** | Robust | Poor |
| **Course** | Not stated | Pronounced episodic destruction |

They may be phenotypic variations of one disease, or different diseases with a common presentation."""
            },
            {
                "title": "4. Clinical and Radiographic Features",
                "content": """### Clinical *(TOM p583)*
* Middle to late teens up to 30 years. In the generalized form most teeth are affected without a definite pattern.
* Gingiva acutely inflamed, proliferated, ulcerated and **fiery red**; or **pink and free of inflammation** with deep pockets.
* Some patients: weight loss, mental depression, general malaise.

### Radiographic *(DMR p444-445)*
* **Localized:** vertical loss at first molars and/or incisors, maxillary teeth more often; strong **left-right symmetry**; arch or **saucer-shaped** defects; incisors migrate with diastema. Usually no soft tissue inflammation or plaque.
* **Generalized:** three teeth to the whole dentition; rapid vertical, angular or horizontal loss.
* DMR lists three types: localized juvenile, generalized juvenile and rapidly progressing periodontitis."""
            },
            {
                "title": "5. Management & Must-Draw",
                "content": """### Management *(TOM p583-584)*
* Scaling and root planing; flap surgery for moderate to severe cases, furcation and irregular defects; 0.2 percent chlorhexidine for 2 weeks; desensitizing agents and fluoride for 12 weeks; interdental aids.
* **Early diagnosis** allows conservative therapy with a more predictable outcome.
* **Tetracycline** 250 mg four times daily for at least 1 week with mechanical therapy; begin about 1 hour before surgery. **Doxycycline** 100 mg a day is an alternative.
* **Refractory cases:** tetracycline-resistant *Actinobacillus*; after susceptibility tests, **amoxicillin with metronidazole**.

**Must-draw:** Symmetrical saucer-shaped loss at first molars and incisors. """ + _VIEW
            }
        ],
        "comparisons": [
            _cmp("Localized versus Generalized Aggressive Periodontitis (TOM p583; DMR p445)", "Feature|Localized|Generalized",
                 "Onset|Around puberty|Usually under 30 years",
                 "Teeth|First molars and incisors|At least three others",
                 "Antibody|Robust|Poor",
                 "Bone loss|Vertical, symmetrical|Vertical, angular or horizontal"),
        ],
        "must_draw": "Panoramic outline with vertical saucer-shaped defects at all first molars and the incisors, mirrored left and right, with a gap between the upper central incisors.",
        "viva_questions": _vq(
            "Former name of aggressive periodontitis?|Early onset periodontitis [TOM p582]",
            "Main organism of the localized form?|Actinobacillus actinomycetemcomitans [TOM p582]",
            "Organisms of the generalized form?|Porphyromonas gingivalis, Bacteroides forsythus and A. actinomycetemcomitans [TOM p582]",
            "Give the three primary features.|Non-contributory history, rapid destruction and familial aggregation [TOM p583]",
            "Which teeth are affected in LAP?|First molars and incisors [TOM p583]",
            "Antibody response in LAP and GAP?|Robust in LAP, poor in GAP [TOM p583]",
            "How many other teeth define GAP?|At least three permanent teeth other than first molars and incisors [TOM p583]",
            "What cell defect is important?|Reduced PMN migration and function [TOM p582]",
            "Which mediators are raised?|PGE2 and IL-1 beta [TOM p582]",
            "Radiographic pattern in LAP?|Vertical, saucer-shaped, with left-right symmetry [DMR p445]",
            "Tetracycline dose?|250 mg four times daily for at least 1 week [TOM p584]",
            "Combination for refractory cases?|Amoxicillin and metronidazole [TOM p584]",
            "Can the gingiva look normal?|Yes, pink but with deep pockets on probing [TOM p583]"
        )
    },
    {
        "id": "om_m21_papillon_prepubertal",
        "title": "Prepubertal Periodontitis, Necrotizing Ulcerative Periodontitis and Papillon-Lefevre Syndrome",
        "badge": "Short Essay Model",
        "category": _CAT,
        "reading_time": "9 min read",
        "key_points": [
            "Prepubertal periodontitis starts with or just after eruption of primary teeth; autosomal recessive (TOM p584).",
            "Generalized form: acute, all primary teeth, refractory to antibiotics; localized responds (TOM p584).",
            "NUP: deep interdental bony craters without deep pockets; seen with AIDS (TOM p584).",
            "Papillon-Lefevre triad: palmoplantar hyperkeratosis, periodontal destruction, calcified dura (TOM p585).",
            "Primary teeth are lost by 5 years, permanent teeth by 20 years (TOM p585; DMR p447-448)."
        ],
        "clinical_pearl": "Bone loss seems to stop once the tooth is gone. One school therefore advises early extraction, to keep bone for a denture or an implant (DMR p448).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Papillon-Lefevre Syndrome is the Textbook's Own Short Question, p589; Others Predicted)
* **Long Essay (15 Marks):** Discuss the causes of premature loss of teeth in children, with emphasis on prepubertal periodontitis and Papillon-Lefevre syndrome.
* **Short Notes (5 Marks each):** (a) Papillon-Lefevre syndrome; (b) Prepubertal periodontitis; (c) Necrotizing ulcerative periodontitis; (d) Localized versus generalized prepubertal periodontitis.
* **Brief Answers (2 Marks each):** (1) Triad; (2) Inheritance; (3) Dura; (4) Why NUP has no deep pocket; (5) Age of tooth loss."""
            },
            {
                "title": "2. Prepubertal Periodontitis",
                "content": """### Prepubertal Periodontitis *(TOM p584)*
Very rare; begins during or immediately after eruption of the primary teeth. Defects of **neutrophils and monocytes**; autosomal recessive; associated with Papillon-Lefevre syndrome.

| Feature | Generalized | Localized |
| :--- | :--- | :--- |
| **Course** | Extremely acute, very rapid | Slow |
| **Teeth** | All primary; permanent may be spared | Few |
| **Gingiva** | Inflamed, destroyed | May look normal |
| **Systemic** | Leukocytosis, otitis media, skin and upper respiratory infection | Otitis media infrequent |
| **Therapy** | Refractory to antibiotics | Responds to scaling and antibiotics |"""
            },
            {
                "title": "3. Necrotizing Ulcerative Periodontitis",
                "content": """### NUP *(TOM p584)*
* Follows repeated long-term episodes of NUG; can be associated with **AIDS**.
* Infiltrate extends to bone: deep **crater like osseous lesion**, mostly **interdental**. Ulceration is frequent.
* **No deep conventional pockets:** the necrosis destroys the junctional epithelium, which removes the mechanism of deepening.
* **Treatment:** with a physician; local, topical and systemic antimicrobials based on laboratory tests.
* **AIDS** *(DMR p447)*: more frequent and severe disease, rapid progress to **sequestration** and loss of several teeth; no response to standard therapy."""
            },
            {
                "title": "4. Papillon-Lefevre Syndrome",
                "content": """### Triad *(TOM p585)*
1. **Hyperkeratosis** of palms and soles: reddened, scaly, rough.
2. **Prepubertal destruction** of periodontal bone, usually extensive generalized horizontal loss.
3. **Calcification of the dura.**

### Inheritance
| Source | Statement |
| :--- | :--- |
| **TOM p585** | Autosomal recessive |
| **DMR p447** | Autosomal dominant |

Both are kept; autosomal recessive is the usual statement in other texts (extra).

### Course *(TOM p585; DMR p447-448)*
* Begins after eruption of the primary second molars. Inflamed, swollen gingiva, **severe halitosis**.
* Primary dentition lost by **5 years**, permanent by **20 years**.
* DMR calls it **hyperkeratosis palmoplantaris** and notes that bone loss stops once the tooth is lost.

### Diagnosis and Management *(TOM p585-586)*
* Palms and periodontal destruction together; dural calcification on the radiograph.
* **Histology:** chronic inflammation of the pocket wall, mainly plasma cells; much osteoclastic and little osteoblastic activity.
* Oral prophylaxis and flap surgery. **Early removal** of teeth is one school of thought *(DMR p448)*."""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **Palms, periodontium, pachymeninx:** the three Ps (memory aid is extra) *(TOM p585)*.

**Must-draw:** The triad: rough palm, floating teeth, calcified dura in the skull. """ + _VIEW
            }
        ],
        "comparisons": [
            _cmp("NUG versus NUP (TOM p573, p584)", "Feature|NUG|NUP",
                 "Tissue|Gingiva|Gingiva, attachment and bone",
                 "Lesion|Punched out papilla|Interdental osseous crater",
                 "Pocket|Not a feature|No deep conventional pocket",
                 "Background|Stress, smoking, malnutrition|Repeated NUG, AIDS"),
        ],
        "must_draw": "Three linked panels: thick scaly palm and sole, a child's jaw with teeth standing without bone, and a skull outline with a calcified midline dura.",
        "viva_questions": _vq(
            "When does prepubertal periodontitis start?|During or just after eruption of the primary teeth [TOM p584]",
            "Its inheritance?|Autosomal recessive [TOM p584]",
            "Which form resists antibiotics?|Generalized [TOM p584]",
            "Which cells are defective?|Neutrophils and monocytes [TOM p584]",
            "Why are deep pockets absent in NUP?|Necrosis destroys the junctional epithelium [TOM p584]",
            "Which disease is associated with NUP?|AIDS [TOM p584]",
            "Give the triad of Papillon-Lefevre syndrome.|Palmoplantar hyperkeratosis, prepubertal periodontal destruction and calcification of the dura [TOM p585]",
            "Its inheritance?|Autosomal recessive in TOM, autosomal dominant in DMR [TOM p585; DMR p447]",
            "By what age are primary teeth lost?|5 years [TOM p585; DMR p447]",
            "By what age are permanent teeth lost?|20 years [TOM p585; DMR p447-448]",
            "Type of bone loss?|Extensive generalized horizontal loss [TOM p585; DMR p447]",
            "Why do some advise early extraction?|Bone loss is arrested once the tooth is lost [DMR p448]",
            "Its other name in DMR?|Hyperkeratosis palmoplantaris [DMR p447]"
        )
    },
    {
        "id": "om_m21_mobility_occlusal",
        "title": "Tooth Mobility, Occlusal Trauma, Open Contacts and Local Irritants",
        "badge": "Short Essay Model",
        "category": _CAT,
        "reading_time": "7 min read",
        "key_points": [
            "Mobility beyond the physiologic range is pathologic (TOM p585).",
            "Trauma from occlusion: cortical layer resorbs first, then the space widens as an adaptation (TOM p585).",
            "Hourglass ligament space in single roots; apex and furcation in multirooted teeth (TOM p585; DMR p446).",
            "Occlusal trauma: wide space, less definite lamina dura, hypercementosis, root fracture (DMR p446).",
            "Malalignment does not cause disease but gives it an environment (DMR p446)."
        ],
        "clinical_pearl": "A wide ligament space all around with normal crestal bone suggests occlusal trauma rather than periodontitis: check wear facets and habits (DMR p446).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definition",
                "content": _PRED + """
* **Long Essay (15 Marks):** Discuss the causes and radiographic features of tooth mobility.
* **Short Notes (5 Marks each):** (a) Occlusal trauma; (b) Tooth mobility; (c) Open contacts; (d) Local irritating factors.
* **Brief Answers (2 Marks each):** (1) Physiologic mobility; (2) Hourglass shape; (3) Hypercementosis; (4) Mobility in pregnancy; (5) Tipped teeth.

### Formal Verbatim Definition *(TOM p585)*
> "Mobility beyond the physiologic range is termed as abnormal or pathologic mobility." """
            },
            {
                "title": "2. Causes of Mobility",
                "content": """### Causes *(TOM p585)*
A slight physiologic mobility varies between teeth and with the time of day.

| Cause | Mechanism |
| :--- | :--- |
| **Trauma from occlusion** | Cortical layer resorbed, less fiber support; later adaptation with a widened space |
| **Loss of support** | Depends on severity and distribution of bone loss |
| **Inflammation** | Extension from the gingiva or periapical region |
| **Periodontal surgery** | Temporary increase |
| **Systemic** | Pregnancy: physicochemical changes in the periodontal tissue |
| **Bone destruction** | Osteomyelitis, jaw tumor |"""
            },
            {
                "title": "3. Radiographic Features",
                "content": """### Mobility *(TOM p585; DMR p446)*
* Widened ligament space. **Single root:** hourglass shape. **Multirooted:** at the apices and in the furcation.
* Angular bone loss around the tooth.

### Occlusal Trauma *(DMR p446)*
* **Clinical:** mobility, wear facets, unusual response to percussion, contributory habits.
* **Film:** widened ligament space; less definition of the lamina dura; bone loss; altered trabeculation (more and larger); hypercementosis; root fractures."""
            },
            {
                "title": "4. Open Contacts and Local Irritants",
                "content": """### Open Contacts *(DMR p446; TOM p578)*
* More often associated with periodontal disease. Similar risk: uneven heights of adjacent **marginal ridges**, tipped teeth.
* Abnormal alignment does not cause the disease but provides the environment; early and excessive bone loss.

### Local Irritants on the Film *(DMR p446)*
Calculus (spurs or massive), overhanging or poorly contoured margins, crowns with insufficient contour below the gingiva."""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **Hourglass means one root rocking about its middle** *(DMR p446)* (explanation is extra).

**Must-draw:** Hourglass space of a single root and widened furcation in a molar. """ + _VIEW
            }
        ],
        "comparisons": [
            _cmp("Occlusal Trauma versus Periodontitis on the Film (DMR p439, p446)", "Feature|Occlusal trauma|Periodontitis",
                 "Ligament space|Widened, hourglass|May be widened",
                 "Lamina dura|Less definite|Crestal part lost first",
                 "Crest|Bone loss may occur|Eroded, blunted",
                 "Root|Hypercementosis, fracture|Calculus on the root"),
        ],
        "must_draw": "Incisor with an hourglass-shaped dark space around the root, and a molar with widening at both apices and the furcation; arrows for the rocking force.",
        "viva_questions": _vq(
            "What is pathologic mobility?|Mobility beyond the physiologic range [TOM p585]",
            "Does a healthy tooth move?|Yes, slightly, varying with the tooth and time of day [TOM p585]",
            "First change in trauma from occlusion?|Resorption of the cortical layer of bone [TOM p585]",
            "Why are teeth mobile in pregnancy?|Physicochemical changes in the periodontal tissues [TOM p585]",
            "Name two bone diseases causing mobility.|Osteomyelitis and jaw tumor [TOM p585]",
            "Shape of the space in a single root?|Hourglass [TOM p585; DMR p446]",
            "Where is it wide in multirooted teeth?|At the apices and furcation [TOM p585; DMR p446]",
            "Clinical signs of occlusal trauma?|Mobility, wear facets and unusual response to percussion [DMR p446]",
            "What happens to the lamina dura?|Its definition decreases [DMR p446]",
            "What root changes occur?|Hypercementosis and root fracture [DMR p446]",
            "Does malalignment cause periodontal disease?|No, it provides an environment for it [DMR p446]",
            "Name local irritants seen on films.|Calculus, overhanging margins and poorly contoured crowns [DMR p446]"
        )
    },
    {
        "id": "om_m21_radiographic_assessment",
        "title": "Radiographic Assessment of the Periodontium: Uses, Limitations and Healthy Features",
        "badge": "15-Mark Essay Model",
        "category": _CAT,
        "reading_time": "11 min read",
        "key_points": [
            "Bitewing and periapical paralleling films are best; 80 kVp or more; slightly light films (DMR p436).",
            "OPG underestimates minor and overestimates major bone loss (DMR p436).",
            "Radiographs show less destruction than is present, and no soft tissue relation (TOM p586; DMR p435-436).",
            "Healthy crest: thin, smooth, corticated, sharp angle with the lamina dura (TOM p586; DMR p437).",
            "Crest to CEJ: 1-1.5 mm (TOM p563; DMR p436) or 2-3 mm (DMR p437)."
        ],
        "clinical_pearl": "Bone loss on a film is history, not activity. A treated patient still shows it, so a radiograph cannot tell a treated case from an untreated one (DMR p436-437).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definition",
                "content": _PRED + """
* **Long Essay (15 Marks):** Discuss the role and limitations of radiographs in the diagnosis of periodontal disease.
* **Short Notes (5 Marks each):** (a) Radiographic features of a healthy periodontium; (b) Limitations of radiographs; (c) Radiographs used in periodontal disease; (d) Digital subtraction radiography.
* **Brief Answers (2 Marks each):** (1) Bone loss; (2) Recommended kVp; (3) OPG in periodontal disease; (4) Intraoral grid; (5) Only reliable feature of health.

### Formal Verbatim Definition *(TOM p586)*
> **Bone loss:** "Bone loss can be defined as a difference between the present septal bone height and the assumed normal bone height for any particular patient, bearing in mind that the normal bone height varies with age." """
            },
            {
                "title": "2. What Radiographs Show",
                "content": """### Uses *(TOM p586; DMR p435)*
* **Amount of bone**, condition of the alveolar crest, furcation loss, width of the ligament space.
* **Local factors:** calculus, poorly contoured or overextended restorations.
* **Tooth:** root length and morphology, crown to root ratio.
* **Anatomy:** maxillary sinus against the deformity; missing, supernumerary or impacted teeth.
* **Pathology:** caries, periapical lesions, root resorption.
* **Permanent record** through the disease; outcome of treatment, especially **guided tissue regeneration**.

### Which Radiograph *(TOM p586; DMR p436)*
| Method | Point |
| :--- | :--- |
| **Bitewing, periapical (paralleling)** | Useful for the periodontium; **80 kVp or more**; slightly light films for cortical margins |
| **Intraoral grid** | Measures bone height |
| **OPG** | Not recommended alone; underestimates minor, overestimates major loss; reasonable overview |
| **Computer processing** | Better detection of bone loss |
| **Digital subtraction, densitometry** | Detects small loss between films taken at different times |"""
            },
            {
                "title": "3. Limitations",
                "content": """### Limitations *(TOM p586; DMR p435-436)*
1. **Two dimensions:** overlapped bony defects are missed; buccal and lingual crests cannot be separated; one wall hides the rest; dense tooth or restoration hides defects and calculus.
2. **Earliest lesions** are not detectable.
3. **Root density** obscures bone height; furcation loss is hidden by a root or bone.
4. Shows **less severe** destruction than is present.
5. The **histological front** of the disease cannot be determined.
6. **Soft tissue** and its relation to hard tissue are not shown.
7. Does not tell a **treated from an untreated** case.
8. **Technique and beam position** alter the appearance; accurate reproducible methods are needed.
9. **Overexposure** causes burnout.
10. Panoramic images are inferior."""
            },
            {
                "title": "4. Healthy Periodontium",
                "content": """### Features *(TOM p586; DMR p436-437)*
* **Posterior:** thin, smooth, evenly corticated crest just below the CEJ, meeting the lamina dura at a **sharp angle**.
* **Anterior:** thin, even, **pointed** crest; cortication not always evident, as there is little bone between the teeth.
* **Ligament space:** thin and even, mesially and distally.
* A well mineralized cortical outline indicates **absence of activity** *(DMR p436)*.

### Distance from Crest to CEJ
| Source | Distance |
| :--- | :--- |
| **TOM p563; DMR p436** | 1 to 1.5 mm |
| **DMR p437** | 2 to 3 mm, "within normal limits" |

This relation is the **only reliable** radiographic feature; with no clinical attachment loss, there has been no periodontitis *(DMR p437)*.

### Absence of These Features *(DMR p437)*
Does not always mean disease: technique error, overexposure or normal variation of bone. Health cannot be decided from films alone *(DMR p436)*."""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **6 to 8 months** of significant attachment loss come before the first radiographic sign *(DMR p439)*.
* **Underestimate small, overestimate big:** the OPG rule *(DMR p436)*.

**Must-draw:** Healthy incisor and molar regions with the crest, lamina dura angle and CEJ distance. """ + _VIEW
            }
        ],
        "comparisons": [
            _cmp("Radiograph versus Clinical Probe (TOM p579, p586; DMR p435-437)", "Feature|Radiograph|Probe",
                 "Shows|Bone level, calculus, roots|Pocket depth, bleeding",
                 "Misses|Pocket, buccal and lingual levels|Root form, periapical disease (extra)",
                 "Timing|Record of the past|Present state (extra)"),
        ],
        "must_draw": "Two panels: pointed crests between incisors and flat corticated crests between molars, with a sharp angle to the lamina dura and an arrow marking the CEJ to crest distance.",
        "viva_questions": _vq(
            "Define bone loss.|Difference between the present septal bone height and the assumed normal height for that patient [TOM p586]",
            "Which films suit periodontal assessment?|Bitewing and paralleling periapical films [TOM p586; DMR p436]",
            "Recommended kilovoltage?|80 kVp or more [DMR p436]",
            "Why are slightly light films used?|To examine the cortical margins of bone [DMR p436]",
            "Weakness of an OPG?|Underestimates minor and overestimates major bone loss [DMR p436]",
            "What does digital subtraction detect?|Small bone loss between films taken at different times [DMR p436]",
            "Do films exaggerate destruction?|No, they show less than is present [TOM p586; DMR p435]",
            "What cannot be seen at all?|Soft tissue to hard tissue relationship [TOM p586; DMR p436]",
            "What does overexposure do?|Causes burnout of the crest [TOM p586; DMR p436]",
            "Shape of the healthy anterior crest?|Thin, even and pointed [TOM p586; DMR p437]",
            "Angle between crest and lamina dura?|Sharp [TOM p586; DMR p437]",
            "Normal crest to CEJ distance?|1 to 1.5 mm, or 2 to 3 mm on DMR p437 [TOM p563; DMR p436-437]",
            "How long before loss shows on a film?|6 to 8 months of significant attachment loss [DMR p439]"
        )
    },
    {
        "id": "om_m21_bone_loss_patterns",
        "title": "Radiographic Types of Periodontitis: Bone Loss, Osseous Defects, Furcation and Follow-up",
        "badge": "15-Mark Essay Model",
        "category": _CAT,
        "reading_time": "15 min read",
        "key_points": [
            "Early: localized erosion of the crest; blunted front teeth, rounded angle at the back (TOM p586; DMR p439).",
            "Horizontal loss: crest stays horizontal; it does not show current activity (TOM p586; DMR p439).",
            "Interproximal crater is the commonest bony deformity; visible when 1 mm or deeper (TOM p587; DMR p443).",
            "Hemiseptum is the one wall defect; proximal intrabony defect has three walls (TOM p587; DMR p443-444).",
            "Upper molar furcation loss gives a triangular shadow (TOM p588; DMR p443)."
        ],
        "clinical_pearl": "In Langerhans' cell histiocytosis bone is scooped out at the midroot while the crest stays intact. In periodontitis the crest always goes first (DMR p439, p447).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": _PRED + """
* **Long Essay (15 Marks):** Describe the radiographic features of early, moderate and advanced periodontitis.
* **Short Notes (5 Marks each):** (a) Osseous defects; (b) Horizontal bone loss; (c) Furcation involvement; (d) Radiographic differential diagnosis of periodontitis.
* **Brief Answers (2 Marks each):** (1) Hemiseptum; (2) Interproximal crater; (3) Alveolar dehiscence; (4) Unfavorable crown to root ratio; (5) Ice cream scoop defect.

### Formal Verbatim Definition *(TOM p587)*
> **Advanced periodontitis:** "It is defined as the bone loss which is so extensive that the remaining teeth show excessive mobility, drifting and are in jeopardy of being lost due to inadequate support." """
            },
            {
                "title": "2. Early and Moderate Periodontitis",
                "content": """### Early *(TOM p586; DMR p439)*
* Localized **erosion of the alveolar crest**. Anterior: blunting; sometimes a **chisel edge**. Posterior: loss of the sharp angle with the lamina dura; rounded, irregular, diffuse border.
* Attachment loss has been present for **6 to 8 months**, so even slight changes are not recent *(DMR p439)*.

### Moderate: Horizontal Bone Loss *(TOM p586-587; DMR p439)*
* Buccal and lingual plates and interdental bone are all resorbed; the crest stays horizontal (perpendicular to the tooth axis, or parallel to the occlusal plane).
* Localized or generalized (a quadrant or more); mild, moderate or severe.
* One film does not show **current activity**. After treatment, a dense alveolar cortex suggests a stable state.
* The full extent of loss is often not evident; teeth may be mobile *(DMR p439)*."""
            },
            {
                "title": "3. Osseous (Vertical) Defects",
                "content": """### Vertical Defects
Oblique, angular lesions at **one or two teeth**; hard to see because a cortical plate is superimposed *(DMR p441; TOM p587)*.

| Defect | Walls | Radiograph |
| :--- | :--- | :--- |
| **Interproximal crater** (commonest) | Buccal and lingual plates remain; roots form the others | Trough in the crest; irregular linear area of reduced density; **1 mm or more** deep to be seen; apical margin blends with bone (TOM p587; DMR p441-443) |
| **Proximal intrabony** | **Three:** hemiseptum, buccal and lingual plates | **V-shaped**, sharp, next to the root; crestal lamina at the coronal limit; guttapercha point shows depth (DMR p443; TOM p587) |
| **Two walled** | One side wall and the hemiseptum | Usually like the intrabony defect (DMR p444) |
| **Hemiseptum** | **One:** part of the septum on the adjacent tooth | Better demarcated, may be corticated (DMR p444); V-shaped, commoner distally, follows occlusal trauma with inflammation (TOM p587) |
| **Inconsistent bony margins** | Uneven loss of buccal or lingual plate | Irregular crest; forms rapidly, then constant; side not determined (TOM p587; DMR p444) |
| **Bony pocket** | Root and cortical bone | Seen only with high contrast (TOM p587) |

In the mandible the **external oblique ridge** may hide craters at the third molar *(DMR p443)*.

### Reaction of Surrounding Bone *(DMR p444)*
Acute: radiolucent, fewer trabeculae, may remineralize. Chronic: **sclerotic**, new bone on trabeculae. Usually mixed."""
            },
            {
                "title": "4. Advanced Disease, Furcation and Dehiscence",
                "content": """### Advanced *(TOM p587; DMR p444)*
Extensive horizontal loss or osseous defects, with excessive mobility and drifting.

### Furcation Involvement *(TOM p587-588; DMR p444)*
* Loss runs down the side of the root, removes the marginal bone and reaches the furcation.
* **First sign:** widened ligament space at the crest of the interradicular bone *(DMR p444)*.
* **Maxillary first molar:** mostly from the **mesial**; between the mesiobuccal or distobuccal and palatal roots: **triangular radiolucency** *(TOM p588)*. Commoner in maxillary molars, but hidden by the palatal root *(DMR p444)*.
* **Mandibular molar:** sharp image if both plates are lost, irregular if one. Hidden by the external oblique ridge or by convergent roots.

### Alveolar (Periodontal) Dehiscence *(TOM p588; DMR p444)*
Marginal bone dips apically and exposes the root, on the lingual or vestibular side; wide and irregular. TOM: a faint radiopaque line marks its apical limit. DMR: usually not seen well."""
            },
            {
                "title": "5. Follow-up, Differential Diagnosis & Must-Draw",
                "content": """### Signs of Successful Therapy *(DMR p446-447)*
* Margins become sclerotic and corticated; marrow spaces shrink. Denser bone may give an **illusion** of vertical growth.
* **False signs:** altered beam angle or low exposure with short developing suggests growth; high exposure with long developing suggests destruction.
* Loss of soft tissue pockets is not shown.
* **Unfavorable crown to root ratio:** length out of bone exceeds the root in bone.

### Differential Diagnosis *(DMR p447)*
* **Squamous cell carcinoma:** extensive localized invasive destruction.
* **Langerhans' cell histiocytosis:** single or multiple areas; epicenter at the **midroot**; **ice cream scoop**; crest intact.

### Systemic Influence *(DMR p447)*
Systemic disease does not cause periodontal disease but limits repair: diabetes (commonest; protein breakdown, vascular change, low resistance, abscesses), blood disorders (monocytic conditions, myelogenous leukemia, neutropenia, hemophilia, polycythemia vera), genetic (Papillon-Lefevre, Down's, hypophosphatemia, Chediak-Higashi), hormonal change, stress, AIDS.

**Must-draw:** Horizontal loss, crater, three wall defect, hemiseptum and furcation. """ + _VIEW
            }
        ],
        "comparisons": [
            _cmp("Horizontal versus Vertical Bone Loss (TOM p586-587; DMR p439-441)", "Feature|Horizontal|Vertical",
                 "Crest|Remains horizontal|Oblique, angular",
                 "Extent|Several teeth, or a quadrant|One or two teeth",
                 "Walls|Both plates and septum lost|One, two or three walls remain"),
            _cmp("Periodontitis versus Langerhans' Cell Histiocytosis (DMR p439, p447)", "Feature|Periodontitis|Histiocytosis",
                 "Epicenter|Alveolar crest|Midroot",
                 "Crest|Lost early|Intact",
                 "Shape|Horizontal or vertical|Ice cream scoop"),
        ],
        "must_draw": "Five panels: level lowered crest; trough-shaped crater; V-shaped defect with three walls; one-wall hemiseptum; molar with a dark furcation, and an upper molar with a triangular mesial shadow.",
        "viva_questions": _vq(
            "Earliest radiographic sign of periodontitis?|Localized erosion or blunting of the alveolar crest [TOM p586; DMR p439]",
            "What happens to the crest angle in posterior teeth?|The sharp angle with the lamina dura is lost and rounded [TOM p586; DMR p439]",
            "Define horizontal bone loss.|Loss of height with the crest still horizontal [TOM p586; DMR p439]",
            "Commonest bony deformity?|Interproximal crater [TOM p587]",
            "Minimum depth of a visible crater?|1 mm [TOM p587; DMR p443]",
            "How many walls has a proximal intrabony defect?|Three, a hemiseptum and two cortical plates [TOM p587; DMR p443]",
            "What is a hemiseptum?|The part of the interdental septum left on the adjacent tooth, a one wall defect [TOM p587; DMR p444]",
            "Shape of an infrabony defect?|V-shaped, next to the root [DMR p443]",
            "First sign of furcation invasion?|Widened ligament space at the interradicular crest [DMR p444]",
            "Sign of maxillary molar furcation loss?|Triangular radiolucency [TOM p588; DMR p443]",
            "What hides a third molar furcation?|External oblique ridge [DMR p444]",
            "What is alveolar dehiscence?|Marginal bone dips apically and exposes the root [TOM p588; DMR p444]",
            "What is an unfavorable crown to root ratio?|Length out of the bone exceeds the root length in bone [DMR p447]",
            "Which disease gives an ice cream scoop defect?|Langerhans' cell histiocytosis [DMR p447]",
            "Commonest systemic disease influencing periodontitis?|Diabetes mellitus [DMR p447]"
        )
    },
]
