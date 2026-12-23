# -*- coding: utf-8 -*-
"""
TOM Reference Chapter 4 (Case History, PDF p47-84).
Every fact carries its PDF page. Misprints and places where the chapter disagrees with itself are kept and marked.


Topics
 1. Case History: Definitions, Types of Diagnosis and Steps
 2. Age: Diseases by Age and Child Dose
 3. Name, Sex, Address, Occupation and Religion
 4. Chief Complaint and History of Present Illness
 5. History of Pain, Swelling and Ulcer
 6. Past Dental and Medical History, Consultation
 7. Personal, Family and Other History
 8. Steps of Examination, Build and Pulse
 9. Blood Pressure, Temperature and Respiration
10. Clubbing, Cyanosis and Icterus
11. Skin, Head, Jaws, TMJ and Masticatory Muscles
12. Lymph Nodes, Nose, Eyes, Ears and Neck
13. Intraoral Soft Tissue Examination
14. Examination of Salivary Glands
15. Teeth: Nomenclature, Percussion and Mobility
16. Dental Arch, Occlusion, Pocket and Furcation
17. Pulp Vitality Testing
18. Examination of Gingiva
19. Swelling: Inspection
20. Swelling: Palpation, Special Tests and Aspiration
21. Examination of Ulcer
22. Examination of Sinus and Fistula
23. Examination of Cranial Nerves
24. Establishing the Diagnosis, ASA Classification, Prescription and Case Format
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


_CAT = "Oral Medicine: Basics"
_PRED = "### Likely Questions (Predicted - No Past University Papers in Workspace)"
_BOOK = "### Likely Questions (The Textbook's Own Questions, TOM p84, Marked TB; Others Predicted)"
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
        "id": "om_m04_" + tid, "title": title, "badge": badge, "category": _CAT,
        "reading_time": f"{max(5, round(words / 90))} min read",
        "key_points": points, "clinical_pearl": pearl, "sections": sections,
        "comparisons": comparisons, "must_draw": must_draw, "viva_questions": _vq(*viva),
    }


_LONG, _SHORT = "15-Mark Essay Model", "Short Essay Model"

CHAPTERS = [

    _topic("definition_diagnosis_types", "Case History: Definitions, Types of Diagnosis and Steps", _LONG, [
        "A planned professional conversation (TOM p47-48).",
        "Diagnosis uses observe, listen, touch and smell (TOM p47).",
        "Nine types of diagnosis (TOM p47-48).",
        "Seven steps from personal information to treatment plan (TOM p48).",
        "Take the history in a friendly private room (TOM p47)."
    ], "Let the patient feel that you are a friend, keenly interested in them as a person (TOM p47).", [
        _lq([("L", "Define case history. Describe the diagnostic procedure and types of diagnosis."), ("S", "(a) Types of diagnosis; (b) Definitions of case history; (c) Establishing rapport."), ("B", "(1) Provisional diagnosis; (2) Diagnosis ex juvantibus; (3) Diagnosis of exclusion; (4) Provocative diagnosis; (5) Direct diagnosis.")],
            [("Case history (introduction)", "A case history can be considered to be a planned professional conversation that enables the patient to communicate his symptoms, feeling and fears to the clinician so that the nature of the patient's real and suspected illness and mental attitudes may be determined.", "TOM p47"),
             ("Case history", "Planned professional conversation which enables the patient to communicate his/her fears to the clinician and recorded in the patient's own words so as to obtain an insight into the nature of patient's illness and his/her attitudes to them", "TOM p48"),
             ("Case history (dental dictionary)", "A detailed and concise compilation of all physical, dental, social and mental factors relative and necessary for diagnosis, prognosis and treatment planning", "TOM p48"),
             ("Case history (American Health Society)", "A detailed account of facts affecting development of condition of a person under treatment or study especially in medicine, psychiatry and dentistry", "TOM p48")]),
        _sec("2. Rapport", """### The Setting *(TOM p47)*
* **Interest, warmth and compassion** of the dentist establish rapport; a kind, considerate approach gains confidence.
* Ideally take the history in a **consultation room or private office**, with decor and furnishing unlike the dental operatory. A friendly atmosphere helps the patient talk freely."""),
        _sec("3. Types of Diagnosis", """### Nine Types *(TOM p47-48)*
Diagnosis means "through knowledge": acquiring data about the patient and complaint by **observing, listening, touching and smelling**; made by history, physical examination and investigation.

| Type | Meaning |
| :--- | :--- |
| **Clinical** | From history and examination |
| **Pathological** | After pathological examination |
| **Direct** | By typical **pathognomonic** features |
| **Provisional (working)** | Initial diagnosis from which further investigation is required |
| **Deductive** | After due consideration of all facts of history, examination and investigation |
| **Differential** | By similarities and differences between similar conditions |
| **Exclusion** | All other possible causes excluded |
| **Ex juvantibus** | From **response to treatment** |
| **Provocative** | Condition is **induced** to prove it: re-exposure to a suspected substance in allergy |"""),
        _sec("4. Diagnostic Procedure", """### Seven Steps *(TOM p48)*
1. Personal information.
2. Taking and recording history.
3. Examining the patient.
4. Provisional diagnosis from history and examination.
5. Necessary investigations.
6. Final diagnosis from their results.
7. Treatment plan and **medical risk assessment**."""),
        _sec("5. Viva Pearls & Must-Draw", """* **Provisional comes before investigation, final after it** *(TOM p48)*."""),
    ], [
        _cmp("Provisional versus Final Diagnosis (TOM p47-48)", "Point|Provisional|Final", "Based on|History and examination|Results of investigation as well", "Use|Tells what to investigate|Tells what to treat"),
        _cmp("Ex Juvantibus versus Provocative (TOM p48)", "Type|Proof", "Ex juvantibus|The treatment works", "Provocative|The condition can be induced"),
    ], "Seven step staircase from personal information to treatment plan.", [
        "Case history is what kind of conversation?|Planned professional conversation [TOM p47-48]", "In whose words is it recorded?|The patient's own words [TOM p48]", "Which senses are used in diagnosis?|Observe, listen, touch and smell [TOM p47]", "Clinical diagnosis is made from?|History and examination [TOM p47]", "Direct diagnosis is made from?|Pathognomonic features [TOM p47]", "Other name of provisional diagnosis?|Working diagnosis [TOM p47]", "Diagnosis ex juvantibus?|Based on response to treatment [TOM p48]", "Diagnosis of exclusion?|All other possible causes are excluded [TOM p48]", "Example of provocative diagnosis?|Re-exposure to a suspected substance in allergy [TOM p48]", "How many steps in the diagnostic procedure?|Seven [TOM p48]", "Last step?|Treatment plan and medical risk assessment [TOM p48]", "Best place to take a history?|Consultation room or private office [TOM p47]"]),

    _topic("age_diseases_child_dose", "Age: Diseases by Age and Child Dose", _LONG, [
        "Age helps diagnosis, treatment planning and dose (TOM p49-50).",
        "Approach: 1:2 with a child, 1:1 with an adult (TOM p49).",
        "Young: age over age plus 12 (TOM p50).",
        "Clark as printed: age at next birthday over 24 (TOM p50).",
        "Diling: age over 20 (TOM p50)."
    ], "Complete absence of teeth at 4 to 5 years points to hereditary ectodermal dysplasia (TOM p49).", [
        _lq([("L", "Discuss the importance of age in case history."), ("S", "(a) Child dose (TB); (b) Diseases present since birth; (c) Diseases seen in infancy."), ("B", "(1) Young's rule; (2) Causes of delayed eruption; (3) Ankylosed deciduous tooth; (4) Behavior management ratio; (5) Three diseases of old age.")]),
        _sec("2. Child Dose", """### Three Rules *(TOM p50, read from the page image)*

| Rule | Formula |
| :--- | :--- |
| **Young** | Child's age / (age + 12) x adult dose |
| **Clark** (as printed) | Child age at next birthday / 24 x adult dose |
| **Diling** (as printed) | Age / 20 x adult dose |

**Worked example (extra):** age 6, adult dose 500 mg. Young: 6/18 x 500 = 167 mg. Clark as printed: 7/24 x 500 = 146 mg. Diling: 6/20 x 500 = 150 mg. (Extra: elsewhere the next birthday rule is called Cowling's, and Clark's rule uses weight.)"""),
        _sec("3. Treatment Planning", """### Why Age Matters *(TOM p49)*
* **Absence of teeth:** complete absence (true anodontia) at 4 to 5 years is most often **hereditary ectodermal dysplasia**.
* **Delayed eruption:** rickets, cretinism, local factors such as fibromatous gingivae. Take a radiograph for the permanent bud; if present, extract the deciduous tooth.
* **Ankylosed deciduous teeth** block permanent teeth: remove surgically to prevent malocclusion, periodontal disturbance and caries.
* **Behavior:** in children the dentist deals with child and parent, **1:2**; in adults **1:1**. Come down to the child's level in position and conversation."""),
        _sec("4. Birth and Infancy", """### Table 4.1: Present Since Birth *(TOM p49)*

| Site | Diseases |
| :--- | :--- |
| **Jaw** | Agnathia, macrognathia, facial hemihypertrophy, facial hemiatrophy, cleft palate |
| **Lip** | Commissural pits and fistulas, double lip, cleft lip, hereditary intestinal polyposis syndrome |
| **Gingiva** | Congenital epulis of the newborn, fibromatosis gingiva |
| **Mucosa** | Pigmented cellular nevus, cystic hygroma, Fordyce granule |
| **Tongue** | Microglossia, macroglossia, aglossia, ankyloglossia, cleft tongue, fissured tongue, median rhomboidal glossitis, lingual thyroid nodule |
| **Salivary glands** | Aplasia, atresia, aberrancy, developmental lingual salivary gland depression |
| **Teeth; TMJ** | Predeciduous dentition; aplasia or congenital hypoplasia of the condyle |
| **Others** | Teratoma, erythroblastosis fetalis, hemophilia |
| **Heart** | Atrial and ventricular septal defect, patent ductus arteriosus, pulmonary stenosis, aortic stenosis, tetralogy of Fallot |
| **Respiratory; CNS** | Bronchiolitis, cystic fibrosis; congenital myopathy, aqueduct stenosis |
| **Alimentary** | Meckel's diverticulum: a small wide-mouthed sac from the ileum, a common congenital anomaly. Annular pancreas: circles the 2nd and 3rd part of duodenum; gastric outlet obstruction |

### Table 4.2: Infancy *(TOM p49)*
* **Oral:** palatal cyst of the newborn, dental lamina cyst of the newborn, heterotrophic oral gastrointestinal cyst (as printed), hemangioma, fibrosarcoma, hemangioendothelioma, hemangiopericytoma, embryonic rhabdomyosarcoma, melanotic ameloblastoma, Hurler's syndrome, acute suppurative osteomyelitis, Letterer-Siwe disease, progeria, infantile cortical hyperostosis, fibrous dysplasia, sprue, thalassemia.
* **Systemic:** congenital heart disease, bronchiectasis, pneumonia."""),
        _sec("5. Children, Young Adults and Older Patients", """### Table 4.3: Children and Young Adults *(TOM p50)*
* **Tongue, mucosa, infection:** focal epithelial hyperplasia, retrocuspid papilla, fissured tongue, benign migratory glossitis, lingual varices, papilloma, pemphigus, noma, primary herpetic stomatitis, recurrent aphthous stomatitis, acute lymphonodular pharyngitis, infectious mononucleosis, scarlet fever, diphtheria, oral submucous fibrosis (20 to 40 years), Reiter's syndrome (20 to 30 years), sarcoidosis.
* **Cysts:** benign cervical lymphoepithelial, lymphoepithelial, epidermoid and dermoid, thyroglossal duct, nasoalveolar (12 to 75 years), eruption, dentigerous (2nd decade).
* **Teeth and periodontium:** dental caries, nursing bottle caries, pulp polyp, juvenile periodontitis, Papillon-Lefevre syndrome, peripheral ossifying fibroma.
* **Odontogenic tumors:** ameloblastic fibroodontoma, central odontogenic fibroma, odontogenic myxoma (2nd and 3rd decade), benign cementoblastoma, dentinoma, peripheral cemental dysplasia.
* **Bone:** chronic focal sclerosing osteomyelitis, chronic osteomyelitis with proliferative periostitis, osteoid osteoma, benign osteoblastoma, benign chondroblastoma (5 to 25 years), chondromyxoid fibroma (under 25 years), osteoma (young adult), torus palatinus, rickets.
* **Tumors and blood:** basal cell carcinoma, squamous cell carcinoma, nasopharyngeal angiofibroma (16 years), pleomorphic adenoma, Kaposi's sarcoma, Ewing's sarcoma, osteosarcoma, rhabdomyosarcoma, alveolar soft part sarcoma, primary lymphoma of bone, Burkitt's lymphoma, Hodgkin's disease, acute leukemia, sickle cell anemia.
* **Systemic:** congenital and rheumatoid heart disease, asthma, acquired bronchiectasis, pneumonia, jaundice, smallpox, juvenile diabetes, typhoid, cretinism.

### Table 4.4: Adults and Older Patients *(TOM p50)*
* **Teeth and periodontium:** attrition, abrasion, gingival recession, periodontitis, ANUG, dentinal sclerosis, cementicles, pulp stone and fibrosis, root resorption, gingival cyst of the adult, peripheral giant cell granuloma, atrophic diffuse sclerosing osteomyelitis.
* **Mucosa:** lichen planus, leukoplakia, leukoedema, erythroplakia, carcinoma in situ, necrotizing sialometaplasia, herpes zoster.
* **Salivary:** Sjogren's syndrome (over 40), adenoid cystic, mucoepidermoid and acinic cell carcinoma, canicular (canalicular), pleomorphic and oxyphilic adenoma, adenolymphoma.
* **Odontogenic and cysts:** ameloblastoma (30 to 50), adenoameloblastoma, squamous odontogenic tumor, ameloblastic fibrosarcoma, peripheral odontogenic fibroma, primary intraosseous carcinoma, median anterior maxillary cyst (40 to 60), nasoalveolar, lingual (7 to 99) and lymphoepithelial cyst (15 to 65).
* **Carcinoma and others:** gingiva, lip, tongue, floor of mouth and buccal mucosa, spindle cell, verrucous, adenoid squamous, basal cell carcinoma, keratoacanthoma (50 to 70), malignant melanoma, fibroma, lipoma, leiomyoma, malignant schwannoma, olfactory neuroblastoma.
* **Jaw bone:** myxoma, osteoma, chondroma, fibrosarcoma, liposarcoma, torus mandibularis, solitary plasma cell myeloma, multiple myeloma, osteomalacia.
* **Nerve and vessel:** trigeminal, glossopharyngeal and sphenopalatine neuralgia, orolingual paresthesia, temporal arteritis, hereditary hemorrhagic telangiectasia.
* **Blood:** pernicious and iron deficiency anemia, chronic leukemia, macroglobulinemia, Hodgkin's disease.
* **Systemic:** diabetes, hypertension, hypotension, congestive cardiac failure, myocardial infarction, renal failure, chronic valvular disease, angina and coronary heart disease, hepatitis, peptic ulcer, asthma.

(The grouping under heads is added here; the entries are the book's.)"""),
        _sec("6. Viva Pearls & Must-Draw", """* **12, 24, 20: Young, Clark, Diling** *(TOM p50)*."""),
    ], [
        _cmp("Three Child Dose Rules (TOM p50)", "Rule|Numerator|Denominator", "Young|Age|Age + 12", "Clark (printed)|Age at next birthday|24", "Diling|Age|20"),
        _cmp("Child versus Adult Approach (TOM p49)", "Patient|Ratio|Whom to manage", "Child|1:2|Child and parent", "Adult|1:1|Patient"),
    ], "Life line from birth to old age with four typical diseases at each stage; three dose formulas below.", [
        "Young's rule?|Age over age plus 12, times adult dose [TOM p50]", "Clark's rule as printed?|Age at next birthday over 24, times adult dose [TOM p50]", "Diling's rule?|Age over 20, times adult dose [TOM p50]", "No teeth at 4 to 5 years: likely cause?|Hereditary ectodermal dysplasia [TOM p49]", "Two systemic causes of delayed eruption?|Rickets and cretinism [TOM p49]", "Why remove an ankylosed deciduous tooth?|To prevent malocclusion, periodontal disturbance and caries [TOM p49]", "Approach ratio in children?|1:2 [TOM p49]", "Two gingival diseases present at birth?|Congenital epulis and fibromatosis gingiva [TOM p49]", "What is Meckel's diverticulum?|A small wide-mouthed sac from the ileum [TOM p49]", "Two newborn cysts?|Palatal cyst and dental lamina cyst [TOM p49]", "Age of nasopharyngeal angiofibroma?|16 years [TOM p50]", "Age of ameloblastoma?|30 to 50 years [TOM p50]", "Age of dentigerous cyst?|Second decade [TOM p50]", "Age of submucous fibrosis?|20 to 40 years [TOM p50]"]),

    _topic("sex_address_occupation_religion", "Name, Sex, Address, Occupation and Religion", _LONG, [
        "Name: identity, record, communication, comfort (TOM p48).",
        "Females: anemia, caries, thyroid, Sjogren (TOM p51).",
        "Mumbai: tongue cancer; Chennai: buccal mucosa (TOM p51).",
        "Sandblaster: erosion; carpenter and tailor: abrasion (TOM p51).",
        "Lead, bismuth, cadmium stain the marginal gingiva (TOM p51)."
    ], "Ask the job before you name the lesion: notched incisor, blue gum line and lip cancer each have a trade (TOM p51-52).", [
        _lq([("L", "Discuss the importance of personal information in case history."), ("S", "(a) Occupational diseases of oral importance; (b) Geographic distribution of oral disease; (c) Diseases more common in females and males."), ("B", "(1) Countryman's lip; (2) Chutta; (3) Student's elbow; (4) Drugs causing gynecomastia; (5) Registration number.")]),
        _sec("2. Name and Sex", """### Name and Registration Number *(TOM p48, p51-52)*
A patient likes to be called by name; a child by a **pet name**. Uses: **identification, record, communication, psychological benefit**. A unique **registration number** lets later visits be linked to past treatment.

### Sex: Tables 4.5 and 4.6 *(TOM p51)*

| More common in females | More common in males |
| :--- | :--- |
| Iron deficiency anemia, sickle cell anemia, idiopathic thrombocytopenic purpura | Pernicious anemia, Hodgkin's disease, multiple myeloma, solitary plasma cell myeloma |
| Caries; juvenile periodontitis | Attrition; caries in deciduous teeth |
| Thyroid disease, Sjogren's syndrome, myasthenia gravis | Wegener's granulomatosis, Reiter's syndrome, herpes simplex, North American blastomycosis |
| Pleomorphic adenoma, adenoameloblastoma | Basal cell adenoma, adenolymphoma, ameloblastic fibrodontoma |
| Central cementifying fibroma, peripheral cemental dysplasia, torus palatinus, nasoalveolar cyst | Osteoid fibroma (as printed), benign osteoblastoma, chondrosarcoma, Ewing's sarcoma, liposarcoma |
| Peripheral and central giant cell granuloma, peripheral ossifying fibroma | Leukoplakia, carcinoma in situ, keratoacanthoma |
| Cicatricial pemphigoid, recurrent aphthous stomatitis, malignant melanoma | Carcinoma of buccal mucosa, basal cell, verrucous and adenoid cystic squamous cell carcinoma |

### Points in Management *(TOM p50-51)*
* **Gifts** to children vary with sex. The text says females are more conscious of esthetics and more emotional, so care is needed.
* **Abuse:** the text states that failure to thrive, educational, emotional and sexual abuse are more common in females.
* **Dose:** smaller body weight, lower dose. Consider **menstruation, pregnancy, lactation**; drugs can affect the fetus.
* **Antihypertensives** interfere with sexual function in males, not females.
* **Gynecomastia:** ketoconazole, metronidazole, chlorpromazine, digitalis. Ketoconazole causes loss of libido in men, not women."""),
        _sec("3. Address", """### Oral Disease *(TOM p51)*
Full postal address for future correspondence.
* **Caries and mottled enamel** depend on fluoride in domestic water.
* India: cancer of the lip is very rare; **tongue and buccal mucosa** form the bulk. **Mumbai: tongue. Chennai: buccal mucosa.**
* Caries more in modern **industrialized** areas; periodontal disease more in **rural** areas.
* Habits: **chutta** (Tamil Nadu), **gutkha** (Bihar), **hukli** (Bhavnagar, Gujarat), **bajjar** dry snuff (women of Gujarat).

### Medical Disease *(TOM p51)*

| Disease | Place |
| :--- | :--- |
| Filariasis | Orissa |
| Leprosy | Bankura, West Bengal |
| Gall bladder disease | West Bengal, Bangladesh |
| Peptic ulcer | North Western and Southern India |
| Sleeping sickness; hydatid disease | South Africa; Australia |
| Kangri cancer | Kashmir |
| Anemia, malnourishment | Rural |
| Obesity, atherosclerosis, industry related disease | Urban |
| Tropical disease | Tropical countries |"""),
        _sec("4. Occupation", """### Trade and Disease *(TOM p51-52)*

| Disease | Occupation |
| :--- | :--- |
| **Attrition** | Air with abrasive dust; opening pins notches the incisal edge |
| **Abrasion** | Carpenters, shoemakers, tailors holding nails, tacks, pins in the teeth |
| **Gingival staining** (dark stippling of marginal gingiva) | Work with **lead, bismuth, cadmium** |
| **Erosion** | **Sandblaster**: refer for pulmonary silicosis |
| **Hepatitis B** | Dentists, surgeons, blood bank staff |
| **Cheilitis glandularis** | Chronic sun, wind, dust |
| **Carcinoma of lip** (countryman's lip) | Outdoor work |
| **Varicose veins** | Bus conductors, traffic policemen |
| **Urinary bladder neoplasm** | Aniline dye workers |
| **Carcinoma of scrotum** | Chimney sweepers, tar and oil workers |
| **Medial semilunar cartilage injury** | Football players, miners |
| **Enlarged bursa** | Student's elbow, tennis elbow, house-maid knee |
| **Mesothelioma** | Asbestos exposure; the text's example is an ice cream vendor |
| **Repetitive strain injury, migraine** | Office work |
| **Cirrhosis, tuberculosis** | Barmen |

**Financial status** changes the treatment; tuberculosis is more common in poor living conditions *(TOM p51)*. **Time:** working parents may not keep a child's appointments *(TOM p52)*."""),
        _sec("5. Religion", """### Religion *(TOM p52)*
* **Carcinoma of penis, phimosis, subprepucial infection:** hardly seen in Jews and Muslims, owing to circumcision.
* **Intussusception:** sometimes seen after the month-long fast of Ramjan."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Erosion in a sandblaster: look at the lungs** *(TOM p51)*."""),
    ], [
        _cmp("Attrition, Abrasion, Erosion by Trade (TOM p51)", "Lesion|Trade", "Attrition|Dusty air", "Abrasion|Carpenter, tailor, shoemaker", "Erosion|Sandblaster"),
        _cmp("Mumbai versus Chennai (TOM p51)", "City|Common oral cancer", "Mumbai|Tongue", "Chennai|Buccal mucosa"),
    ], "Four workers with the mark of the trade: tailor with notch, painter with gum line, farmer with lip ulcer, sandblaster with erosion.", [
        "Four uses of the name?|Identification, record, communication and psychological benefit [TOM p48]", "Three diseases commoner in females?|Iron deficiency anemia, Sjogren's syndrome and caries [TOM p51]", "Three commoner in males?|Leukoplakia, attrition and pernicious anemia [TOM p51]", "Drugs causing gynecomastia?|Ketoconazole, metronidazole, chlorpromazine and digitalis [TOM p51]", "Common oral cancer site in Mumbai?|Tongue [TOM p51]", "In Chennai?|Buccal mucosa [TOM p51]", "What is chutta?|A form of tobacco common in Tamil Nadu [TOM p51]", "Where is kangri cancer seen?|Kashmir [TOM p51]", "Metals that stain the marginal gingiva?|Lead, bismuth and cadmium [TOM p51]", "Who gets abrasion from the trade?|Carpenters, shoemakers and tailors [TOM p51]", "Who gets erosion?|Sandblasters [TOM p51]", "Why send them to a physician?|For pulmonary silicosis [TOM p51]", "What is countryman's lip?|Carcinoma of the lip in outdoor workers [TOM p52]", "Cancer of chimney sweepers?|Carcinoma of scrotum [TOM p51]", "Cancer of aniline dye workers?|Urinary bladder [TOM p51]", "Why is penile cancer rare in Jews and Muslims?|Circumcision [TOM p52]"]),

    _topic("chief_complaint_present_illness", "Chief Complaint and History of Present Illness", _LONG, [
        "Reason for seeking treatment, in the patient's own words (TOM p52).",
        "Record complaints in chronological order (TOM p52).",
        "If simultaneous, in order of severity (TOM p52).",
        "Onset, cause, duration, progress, relapse, treatment (TOM p53).",
        "A negative history also counts (TOM p53)."
    ], "Do not interrupt: the diagnosis is often in the patient's first sentences (rule TOM p52).", [
        _lq([("L", "Discuss chief complaint and history of present illness."), ("S", "(a) Chief complaint; (b) Causes of loose teeth; (c) Causes of xerostomia; (d) History of present illness."), ("B", "(1) Define chief complaint; (2) Negative history; (3) Causes of halitosis; (4) Causes of paresthesia; (5) Causes of burning sensation.")],
            [("Chief complaint", "It is the patient's response to the dentist's questions. Chief complaint is the reason for which the patient has come to doctor or the reason for seeking the treatment.", "TOM p52")]),
        _sec("2. Recording", """### Rules *(TOM p52)*
* In the **patient's own words**; first attention is given to it.
* **Chronological order;** complaints that start together, by **severity**.
* Do **not interrupt** if possible.
* It aids diagnosis and treatment planning."""),
        _sec("3. Common Complaints and Causes (Table 4.7)", """### Causes *(TOM p52)*

| Complaint | Causes |
| :--- | :--- |
| **Pain** | Pulpal, gingival and periodontal, mucous membrane disease; salivary gland infection; jaw bone lesion; lymph node inflammation; TMJ disorder; maxillary sinus, ear, tonsillar, CNS disease; psychosis; angina pectoris; neuralgia; neuritis; esophageal diverticulum; Eagle's and Trotter's syndrome |
| **Burning sensation** | Idiopathic burning tongue, psychosis, neurosis, viral, fungal and chronic bacterial infection, geographic tongue, fissured tongue, xerostomia, generalized mucosal disease, anemia, achlorhydria, multiple sclerosis, vitamin deficiency |
| **Bleeding** | Gingivitis, periodontal disease, inflammatory hyperplasia, allergy, traumatized tumor, hemangioma, injury, coagulation factor deficiency |
| **Loose teeth** | Periodontal disease, trauma, normal resorption of deciduous teeth, pulpoperiodontal disease, malignant tumor, chondroma, myxoma, hemangioma, histiocytosis X, familial hypophosphatemia, Papillon-Lefevre syndrome, AIDS |
| **Recent occlusal problem** | Periodontal disease, injury, periapical abscess, cyst and tumor of tooth bearing region, fibrous dysplasia |
| **Delayed eruption** | Malposed or impacted teeth, cyst, odontoma, tumor, sclerosed bone, maldevelopment, cleidocranial dysplasia, hypothyroidism |
| **Xerostomia** | Local inflammation, infection and fibrosis of major gland, dehydration, tranquilizers and antihistamines, autoimmune disease (Sjogren's, Mikulicz's), chemotherapy, post-radiation, psychosis |
| **Swelling** | Inflammation and infection, inflammatory hyperplasia, cyst, retention phenomenon, benign tumor, malignant tumor |
| **Bad taste** | Aging, heavy smoking, poor hygiene, hypertension, medication, psychosis, neurological disorder, caries, periodontal disease, ANUG, low salivary flow, uremia, intraoral malignancy |
| **Paresthesia, anesthesia** | Injury to regional nerve (needle, jaw fracture), malignancy, sedative and hypnotic drugs, diabetes, pernicious anemia, multiple sclerosis, acute jaw infection, psychosis |
| **Halitosis** | Poor hygiene, periodontal disease, third molar opercula, decayed tooth, ANUG, oral cancer, spicy food, tobacco, nasal infection, tonsillitis, pharyngeal infection and tumor, gastric problems, diabetes, uremia |"""),
        _sec("4. History of Present Illness", """### Questions to Ask *(TOM p53)*
From the **beginning of the first symptom** to the time of examination:
1. When did the problem start?
2. What did you notice first?
3. Any problems or symptoms related to this?
4. Did it get better or worse at any time?
5. What have you done to treat it?
6. Have you consulted anyone else?

### Points to Record *(TOM p53)*

| Point | Detail |
| :--- | :--- |
| **Mode of onset** | Sudden or gradual, in days, weeks, months |
| **Cause of onset** | Anything that may have precipitated it |
| **Duration** | Number of days |
| **Progress** | Intermittent, recurrent, constant, increasing or decreasing; aggravating and relieving factors |
| **Relapse and remission** | Similar complaint in the past |
| **Treatment** | Mode, and the doctor who treated |
| **Negative history** | Sinus on the cheek with **no watery discharge at meals** excludes parotid fistula |"""),
        _sec("5. Viva Pearls & Must-Draw", """* **Watery discharge at meals: parotid fistula. None: think of another sinus** *(TOM p53)*."""),
    ], [
        _cmp("Chief Complaint versus Present Illness (TOM p52-53)", "Point|Chief complaint|Present illness", "Content|Reason for coming|Story of that complaint", "Words|Patient's own|Collected by questions", "Order|Chronological|First symptom to examination"),
        _cmp("Burning versus Pain (TOM p52)", "Complaint|Think first of", "Burning|Anemia, candidal and other infection, dry mouth", "Pain|Pulp, periodontium, sinus, TMJ"),
    ], "Patient's speech bubble leading to six boxes: onset, cause, duration, progress, relapse, treatment.", [
        "Define chief complaint?|The reason for which the patient seeks treatment [TOM p52]", "In whose words?|The patient's own words [TOM p52]", "Order of recording?|Chronological [TOM p52]", "If two start together?|In order of severity [TOM p52]", "Three causes of burning mouth?|Anemia, xerostomia and fungal infection [TOM p52]", "Two causes of loose teeth in children besides disease?|Trauma and normal resorption [TOM p52]", "Two drug groups causing xerostomia?|Tranquilizers and antihistamines [TOM p52]", "Two endocrine or bone causes of delayed eruption?|Hypothyroidism and cleidocranial dysplasia [TOM p52]", "Two systemic causes of halitosis?|Diabetes and uremia [TOM p52]", "Two syndromes causing oral pain?|Eagle's and Trotter's [TOM p52]", "Where does the present history begin?|At the first symptom [TOM p53]", "What is a negative history?|Absence of a symptom that excludes a disease [TOM p53]", "Example?|No watery discharge at meals excludes parotid fistula [TOM p53]", "How is progress described?|Intermittent, recurrent, constant, increasing or decreasing [TOM p53]"]),

    _topic("history_pain_swelling_ulcer", "History of Pain, Swelling and Ulcer", _LONG, [
        "Pain: site, onset, intensity, nature, duration, movement (TOM p53).",
        "Momentary: seconds; protracted: day to day (TOM p53).",
        "Swelling that grows before meals: salivary retention (TOM p54).",
        "Recurrence after removal may mean malignancy (TOM p54).",
        "Inflammatory ulcer hurts; carcinoma is painless (TOM p54)."
    ], "A painless ulcer is the one to fear (TOM p54).", [
        _lq([("L", "Describe the history to be taken in a patient with pain."), ("S", "(a) History of a swelling; (b) History of an ulcer; (c) Nature and duration of pain."), ("B", "(1) Protracted pain; (2) Momentary pain; (3) Rapidly growing masses; (4) Mass with fever; (5) Questions for a patient with pain.")]),
        _sec("2. Pain", """### Points to Record *(TOM p53)*

| Point | Detail |
| :--- | :--- |
| **Site** | Patient points to it and outlines the spread; deep or superficial |
| **Origin and onset** | Spontaneous; induced by yawning, chewing, hot or cold; triggered by touch or movement of skin, lip, tongue |
| **Intensity** | Mild or severe; verbal or by a scale |
| **Nature** | Burning, throbbing, scalding, shooting, stabbing, vague aching, splitting, dull, lancinating, cutting, boring, constricting, gripping, scorching, pounding, heavy, pressing, sharp, bright, gnawing, cramping, squeezing, searing |
| **Duration** | **Momentary:** seconds. **Protracted:** from one day to the next |
| **Movement** | Radiation, referred pain, shifting or migration |
| **Localization** | Localized or diffuse, radiating, spreading, enlarging, migrating |
| **Function** | Talking, brushing, shaving, washing, turning the head, lying down; tension, fatigue, time of day |
| **Neurological signs** | Hyperesthesia, anesthesia, dysesthesia; change in vision, hearing, smell, taste; weakness; ocular, nasal, cutaneous signs |
| **Temporal behavior** | Intermittent or continuous; do not be misled by relief from analgesics |
| **Others** | Progression, time of occurrence, periodicity, precipitating and relieving factors |

### Six Questions *(TOM p53-54)*
Sharp or dull? Spontaneous or provoked? Constant or periodic? Builds gradually or paroxysmal? Worse at any time of day? Short or long?"""),
        _sec("3. Swelling", """### Rate of Growth *(TOM p54)*

| Growth | Think of |
| :--- | :--- |
| **Enlarges just before eating** | Salivary gland retention phenomenon |
| **Slow** | Reactive hyperplasia, chronic infection, cyst, benign tumor |
| **Moderately rapid** (week to about 2 months) | Chronic infection, cyst, malignancy |
| **Rapid** | Abscess, infected cyst, aneurysm, salivary retention, hematoma |
| **With fever** | Infection, lymphoma |

### Other Points *(TOM p54)*
* **Duration:** acute or chronic. **Progress:** gradual or rapid.
* **Symptoms:** pain (nature, site, onset), difficulty in breathing, swallowing, movement; disfigurement.
* **Associated:** fever, other swellings, loss of weight.
* **Secondary changes:** softening, ulceration, inflammation.
* **Impairment of function.**
* **Recurrence:** may indicate malignant change; a cyst recurs if its wall was left."""),
        _sec("4. Ulcer", """### Points *(TOM p54)*
* **Onset and duration.**
* **Pain:** inflammatory ulcers painful; epithelial (squamous) or basal cell carcinoma **painless**.
* **Discharge:** serum, blood, pus.
* **Associated disease:** tuberculosis, nephritis, diabetes, syphilis."""),
        _sec("5. Viva Pearls & Must-Draw", """* **Bigger before meals: salivary. Fever with a lump: infection or lymphoma** *(TOM p54)*."""),
    ], [
        _cmp("Slow versus Rapid Swelling (TOM p54)", "Growth|Causes", "Slow|Hyperplasia, cyst, benign tumor", "Rapid|Abscess, hematoma, aneurysm, infected cyst"),
        _cmp("Inflammatory versus Carcinomatous Ulcer (TOM p54)", "Point|Inflammatory|Carcinoma", "Pain|Present|Absent"),
    ], "Face with pain map and arrows; graph of three growth rates: slow, moderate, rapid.", [
        "First thing to ask a patient in pain?|To point to the area and outline the spread [TOM p53]", "Momentary pain lasts?|Seconds [TOM p53]", "Protracted pain?|Continues from one day to the next [TOM p53]", "Three kinds of movement of pain?|Radiation, referral and migration [TOM p53]", "Which sensory changes may accompany pain?|Hyperesthesia, anesthesia or dysesthesia [TOM p53]", "What may hide the true temporal behavior?|Analgesics [TOM p53]", "Swelling that enlarges before meals?|Salivary retention phenomenon [TOM p54]", "Three slow growing swellings?|Cyst, benign tumor and reactive hyperplasia [TOM p54]", "Three rapid ones?|Abscess, hematoma and aneurysm [TOM p54]", "Mass with fever?|Infection or lymphoma [TOM p54]", "Swelling recurs after removal: meaning?|Possible malignant change, or cyst wall left behind [TOM p54]", "Is a carcinomatous ulcer painful?|No [TOM p54]", "Four diseases associated with ulcers?|Tuberculosis, nephritis, diabetes and syphilis [TOM p54]"]),

    _topic("past_dental_medical_history", "Past Dental and Medical History, Consultation", _LONG, [
        "Past dental history shows attitude and past complications (TOM p54).",
        "Four goals of a medical history (TOM p54).",
        "Consult: known, unknown, high risk, more information (TOM p54-55).",
        "Questionnaire by body systems (TOM p55).",
        "Medicine: anything taken that is not food (TOM p55)."
    ], "Ask what the patient takes, not only what they suffer from: medicine is anything taken into the body that is not food (TOM p55).", [
        _lq([("L", "Discuss the importance of past medical history in dental practice."), ("S", "(a) Consultation letter; (b) Medical questionnaire; (c) Past dental history; (d) Indications for medical consultation."), ("B", "(1) Four goals of medical history; (2) Cardiovascular questions; (3) Questions for bleeding disorders; (4) Drug history; (5) Allergy history.")]),
        _sec("2. Past Dental History", """### What It Tells *(TOM p54)*
The **attitude** to dental care, reaction to the dentist, and how conscious the patient has been of good oral health.

**Components:** restorative, periodontic, endodontic and surgical treatment; reasons for loss of teeth; untoward complications; orthodontic appliances; prostheses; radiation or other treatment of oral and facial lesions."""),
        _sec("3. Past Medical History", """### Four Goals *(TOM p54)*
1. **Assist diagnosis of oral disease.** In HSV infection: negative history of recurrent herpes labialis and close contact with a patient with herpes.
2. **Detect underlying systemic disease** of which the patient is unaware.
3. **Manage the patient:** treatment is modified to the disease.
4. **Decide on consultation** with another professional.

### When to Consult *(TOM p54-55)*
* **Known** medical problem and a stressful dental procedure.
* **Unknown** problem found on history, examination or laboratory study.
* **High risk** patient: an obese patient may have hypertension.
* **Additional information** needed that may alter care.

### Consultation Letter *(TOM p55)*
Place, date; patient's name; referring doctor's name; addressed to Dr X. Body: patient has to undergo a stressful procedure under local anesthesia; medical history reveals the disease; please advise on **fitness, type of local anesthesia, precautions**. Signatures of patient and doctor with dates; return address."""),
        _sec("4. Medical Questionnaire (Table 4.8)", """### By System *(TOM p55)*

| System | Ask about |
| :--- | :--- |
| **General** | Physician's care now or recently; hospitalized in the past **2 years**; prescription or nonprescription medicines; allergy (**aspirin, sulfur drugs, penicillin or other antibiotic, codeine or narcotic, dental anesthetic**, any other); nervousness at dental treatment |
| **Cardiovascular** | Chest discomfort on exertion, eating or rest; tightness; palpitation; fainting; ankle edema; breathlessness; high or low blood pressure; murmur |
| **Respiratory** | Dyspnea on exertion; wheeze, cough, excess sputum; coughing blood |
| **Blood** | Prolonged bleeding after cut or extraction; easy bruising; transfusion; frequent infections; anemia |
| **Nervous** | Head injury; seizures, blackouts; headaches; pain, numbness, tingling; paralysis |
| **Metabolic, endocrine** | Weight change; hyper- or hypothyroidism; sweating hands; easy fatigue |
| **Gastrointestinal, hepatic, biliary** | Difficulty swallowing; heartburn, belching; nausea, vomiting; vomited blood; abdominal pain; bowel change; diarrhea; bright red or black stools |
| **Genitourinary** | Frequency; difficulty or pain; brown or red urine; irregular periods |"""),
        _sec("5. Particulars to Record", """### Six Heads *(TOM p55-56)*
* **Systemic problems**, duration, treatment, benefit. Special attention: **diabetes, asthma, bleeding disorders, hypertension, myocardial infarction, hepatitis B, diphtheria, rheumatoid heart disease, tuberculosis, gonorrhea**.
* **Chest pain.**
* **Allergy** to drug or food; asthma, eczema, hay fever, urticaria, angioedema.
* **Previous hospitalization** and purpose. **Blood transfusion.**
* **Accidents, operations, fractures.**
* **Drug history:** present medication.

**General evaluation** before treatment identifies a systemic condition that may influence treatment, and lowers the risk of complications *(TOM p56)*."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Known, unknown, high risk, more information: four reasons to write a letter** *(TOM p54-55)*."""),
    ], [
        _cmp("Past Dental versus Past Medical History (TOM p54)", "Point|Dental|Medical", "Shows|Attitude and past complications|Risk and hidden disease", "Leads to|Better cooperation|Changed plan or consultation"),
        _cmp("Known versus Unknown Medical Problem (TOM p54)", "Problem|Found by", "Known|Told by the patient", "Unknown|History, examination or laboratory study"),
    ], "Body outline with each system linked to one key question; a sample consultation letter beside it.", [
        "What does a past dental history reveal first?|The patient's attitude to dental care [TOM p54]", "Goals of medical history?|Aid diagnosis, detect disease, guide management and decide on consultation [TOM p54]", "Four conditions for consultation?|Known, unknown, high risk and additional information [TOM p54-55]", "Example of a high risk patient?|An obese patient who may have hypertension [TOM p54]", "Three things asked of the physician in the letter?|Fitness, type of local anesthesia and precautions [TOM p55]", "How far back is hospitalization asked?|2 years [TOM p55]", "Five common allergens asked?|Aspirin, sulfur drugs, penicillin, codeine and dental anesthetic [TOM p55]", "Two blood questions?|Prolonged bleeding and easy bruising [TOM p55]", "Two cardiac questions?|Chest discomfort and ankle edema [TOM p55]", "Meaning of black stools question?|It belongs to the gastrointestinal system review [TOM p55]", "Define medicine to the patient?|Anything taken into the body that is not food [TOM p55]", "Name allergic disorders to ask for?|Asthma, eczema, hay fever, urticaria and angioedema [TOM p56]"]),

    _topic("personal_family_history", "Personal, Family and Other History", _LONG, [
        "Habit: note frequency per day and years (TOM p56).",
        "Thumb sucking: maxillary anterior proclination (TOM p56).",
        "Mouth breathing: anterior marginal gingivitis, caries (TOM p56).",
        "Soft diet: caries; coarse diet: attrition (TOM p56).",
        "Insomnia: primary thyrotoxicosis (TOM p57)."
    ], "Horizontal brushing abrades the neck; bruxism wears the biting edge (TOM p56).", [
        _lq([("L", "Discuss the significance of personal history in dentistry."), ("S", "(a) Oral habits and their effects; (b) Diet history; (c) Family history; (d) Menstrual and obstetric history."), ("B", "(1) Bobby pin habit; (2) Bruxism; (3) Tongue thrusting; (4) Masochistic habit; (5) Three smoking habits.")]),
        _sec("2. Habits", """### Habit and Effect *(TOM p56-57)*

| Habit | Effect |
| :--- | :--- |
| **Bad hygiene, wrong brushing** | Caries, periodontal disease; **horizontal** brushing: cervical abrasion |
| **Thumb, lip, finger sucking** | Proclination of maxillary anteriors |
| **Tongue thrusting** | Anterior and posterior open bite, proclination |
| **Mouth breathing** | Anterior marginal gingivitis, caries |
| **Bobby pin opening** (teenage girls) | Notching of incisors, denuded labial enamel |
| **Nail, pencil, lip biting** | Proclined upper, retroclined lower anteriors |
| **Bruxism** | Attrition |
| **Masochistic habit** | Child strips the gingiva of a lower cuspid with a finger nail; bone may be exposed |
| **Tobacco** | Khaini, manipuri tobacco, mawa, mishri, pan, snuff, zarda |
| **Smoking** | Bidi, chutta, cigarette, dhumti, hookah |
| **Drinking and drugs** | Alcohol, charas, ganja, marijuana |

Record **frequency per day** and **length in years**."""),
        _sec("3. Diet", """### Appetite and Diet *(TOM p56-57)*
Regular or irregular; vegetarian, mixed, spicy.

| Diet | Effect |
| :--- | :--- |
| **Soft, refined** | Sticks to teeth: more caries |
| **Coarse** | More attrition |
| **Carbohydrate** | More caries; **phosphate** diet prevents caries |
| **Vitamin, calcium, phosphorus lack** | Enamel hypoplasia, dentin defects; vitamin D can lower caries |
| **Fluoride** | Influences the caries process |"""),
        _sec("4. Other Personal Points", """### Sleep to Travel *(TOM p57)*
* **Bowel and micturition:** regular or not. **Sleep:** insomnia in **primary thyrotoxicosis**.
* **Social status:** middle and high: caries, arteriosclerosis, heart disease, acute appendicitis. Low: periodontitis, tuberculosis, anemia of malnourishment.
* **Menstrual and obstetric:** premenstrual tension, painful periods, oral contraceptives, miscarriage, abortion. Heavy bleeding at childbirth in hematological disorder; endocrine disease disturbs pregnancy, labor, lactation; cardiac failure may be triggered by pregnancy and labor.
* **Domestic and marital:** family relations, hobbies, fears, exercise. The text also lists homosexuality as a possible source of personal and social stress (an outdated entry; it is not a disease: extra note).
* **Home:** overcrowding or loneliness; pets.
* **Travel:** abroad; **malaria** from an endemic area."""),
        _sec("5. Family and Other Past History", """### Family *(TOM p57)*
Diseases that recur in families: **hemophilia, diabetes mellitus, hypertension, heart disease**.

### Other *(TOM p57)*
* Past laboratory investigations; hospitalizations and operations.
* **Immunization:** chickenpox, mumps, measles; oral signs may mimic these.
* **Allergy** to drug or allergen."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Suck: protrude. Thrust: open bite. Grind: wear** *(TOM p56)*."""),
    ], [
        _cmp("Soft versus Coarse Diet (TOM p56)", "Diet|Effect", "Soft|Caries", "Coarse|Attrition"),
        _cmp("High versus Low Social Status (TOM p57)", "Status|Diseases", "Middle and high|Caries, arteriosclerosis, appendicitis", "Low|Periodontitis, tuberculosis, anemia"),
    ], "Four side views of incisors: thumb sucking, tongue thrust, lip biting, pin notch.", [
        "Effect of thumb sucking?|Anterior proclination of maxillary teeth [TOM p56]", "Effect of tongue thrusting?|Open bite and proclination [TOM p56]", "Effect of mouth breathing?|Anterior marginal gingivitis and caries [TOM p56]", "Effect of horizontal brushing?|Cervical abrasion [TOM p56]", "Effect of bobby pin opening?|Notched incisors [TOM p56]", "Effect of bruxism?|Attrition [TOM p56]", "Lip biting moves lower anteriors which way?|Retroclination [TOM p56]", "Two things to note about tobacco?|Frequency per day and years of habit [TOM p56]", "Which diet prevents caries?|Phosphate diet [TOM p57]", "Insomnia suggests?|Primary thyrotoxicosis [TOM p57]", "Which vitamin can reduce caries?|Vitamin D [TOM p57]", "Four familial diseases?|Hemophilia, diabetes, hypertension and heart disease [TOM p57]", "Why ask about immunization?|Oral signs may mimic chickenpox, mumps and measles [TOM p57]", "What is the masochistic habit?|A child strips the gingiva with a finger nail [TOM p57]"]),

    _topic("examination_steps_build_pulse", "Steps of Examination, Build and Pulse", _LONG, [
        "Inspection, palpation, auscultation, probing, percussion (TOM p57).",
        "Bimanual palpation: floor of mouth (TOM p57).",
        "Build: asthenic, sthenic, hypersthenic, pyknic (TOM p57-58).",
        "Pulse 60 to 100 per minute (TOM p58).",
        "Pulse pressure 40 to 60 mm Hg as printed (TOM p58)."
    ], "Never feel a pulse with your thumb: you may count your own (TOM p58).", [
        _lq([("L", "Describe the examination of pulse."), ("S", "(a) Methods of palpation; (b) Types of build; (c) Characters of pulse; (d) Pulse pressure."), ("B", "(1) Bidigital palpation; (2) Water hammer pulse; (3) Sites of pulse; (4) Cachexia; (5) Dicrotic pulse.")],
            [("Inspection", "It is referred to as passive visualization of the lesion.", "TOM p57")]),
        _sec("2. Steps of Clinical Examination", """### Five Methods *(TOM p57)*

| Method | Use |
| :--- | :--- |
| **Inspection** | Passive visualization; a mirror inside the mouth |
| **Palpation, bilateral** | Compare symmetrical structures of both sides, as TMJ |
| **Palpation, bidigital** | Two fingers; thinner structures |
| **Palpation, bimanual** | Both hands, one supports and one manipulates; **floor of mouth** |
| **Auscultation** | TMJ movement, venous malformation |
| **Probing** | Carious lesion |
| **Percussion** | Periapical infection |

Palpation gives **consistency and fixity**."""),
        _sec("3. Build", """### Types *(TOM p57-58)*
Poorly, moderately or well built.

| Build | Look |
| :--- | :--- |
| **Asthenic** | Lean, underweight |
| **Sthenic** | Athletic |
| **Hypersthenic** | Thick muscular, heavy bones |
| **Pyknic** | Heavy, rounded |
| **Cachexia** | Abnormally low tissue mass from malnutrition |"""),
        _sec("4. Pulse", """### Significance and Site *(TOM p58)*
Index of severity of illness and of abnormality of heart and vessels: hypertension, hypotension, shock, fever, thyrotoxicosis.

| Pulse | Site |
| :--- | :--- |
| **Radial** | Ventral aspect of wrist |
| **Brachial** (printed branchial) | Medial to biceps tendon in the antecubital fossa |
| **Carotid** | Medial to sternocleidomastoid, inferior and medial to the angle of mandible |

**Technique:** note warmth of the hand. Radial artery a few centimeters proximal to the wrist, just medial to the radius. Use tips of **index and middle fingers**, not the thumb; do not press hard.

### Points to Note *(TOM p58-59)*
* **Rate:** normal **60 to 100** per minute.
* **Rhythm:** irregularly irregular in **atrial fibrillation** (printed arterial); regularly irregular in ventricular ectopic.
* **Volume:** shows pulse pressure, normal **40 to 60 mm Hg** (as printed). **Narrow:** left ventricular failure, mitral stenosis, aortic stenosis. **Wide:** aortic and mitral regurgitation, pregnancy, anemia.
* **Tension and force:** diastolic and systolic pressure.
* **Other:** arterial wall, peripheral pulses. Delay of the left "temporal" pulse against the right: **coarctation of aorta** (as printed)."""),
        _sec("5. Character of Pulse", """### Named Pulses *(TOM p59)*

| Pulse | Description | Cause |
| :--- | :--- | :--- |
| **Water hammer** | | Aortic regurgitation |
| **Pulsus paradoxus** | | Pericardial effusion |
| **Anacrotic** (printed anaerotic) | Slow rising, twice beating, both in systole, in carotid | Aortic stenosis |
| **Bisferiens** (printed bisferingus) | Rapid rising, twice beating, both in systole | Idiopathic hypertrophied subaortic stenosis |
| **Dicrotic** | First beat in systole, second in diastole | Typhoid fever, congestive cardiac failure, cardiac tamponade after open heart surgery |"""),
        _sec("6. Viva Pearls & Must-Draw", """* **Twice in systole: anacrotic slow, bisferiens fast. Once each: dicrotic** *(TOM p59)*."""),
    ], [
        _cmp("Bidigital versus Bimanual Palpation (TOM p57)", "Type|Tool|Use", "Bidigital|Two fingers|Lip and thin tissue", "Bimanual|Both hands|Floor of mouth"),
        _cmp("Narrow versus Wide Pulse Pressure (TOM p58)", "Pressure|Causes", "Narrow|Left ventricular failure, mitral and aortic stenosis", "Wide|Aortic and mitral regurgitation, anemia, pregnancy"),
    ], "Hand with radial artery and two fingers; five pulse wave tracings with their names.", [
        "Five steps of examination?|Inspection, palpation, auscultation, probing and percussion [TOM p57]", "Palpation for the floor of mouth?|Bimanual [TOM p57]", "Palpation for thin structures?|Bidigital [TOM p57]", "Two uses of auscultation?|TMJ movement and venous malformation [TOM p57]", "Lean and underweight build?|Asthenic [TOM p57]", "Heavy and rounded build?|Pyknic [TOM p58]", "Normal pulse rate?|60 to 100 per minute [TOM p58]", "Normal pulse pressure as printed?|40 to 60 mm Hg [TOM p58]", "Why not use the thumb?|You may feel your own pulse [TOM p58]", "Irregularly irregular pulse?|Atrial fibrillation [TOM p58]", "Water hammer pulse?|Aortic regurgitation [TOM p59]", "Pulsus paradoxus?|Pericardial effusion [TOM p59]", "Dicrotic pulse?|Typhoid and congestive cardiac failure [TOM p59]", "Carotid pulse is felt where?|Medial to sternocleidomastoid, below and medial to the angle of mandible [TOM p58]"]),

    _topic("bp_temperature_respiration", "Blood Pressure, Temperature and Respiration", _LONG, [
        "Normal BP 120/80 mm Hg; diastolic above 90 is abnormal (TOM p59).",
        "Cuff 1 to 2 inches above the elbow crease (TOM p59).",
        "Oral temperature 37 C; axilla 1 degree lower (TOM p59).",
        "Continuous, remittent, intermittent fever (TOM p59-60).",
        "Respiration 14 to 18 per minute (TOM p60)."
    ], "Feel the pulse vanish before you listen: this avoids the silent gap of the hypertensive (TOM p59).", [
        _lq([("L", "Describe recording of blood pressure and its significance."), ("S", "(a) Types of fever; (b) Errors in blood pressure recording; (c) Respiration; (d) Benefits and harm of fever."), ("B", "(1) Silent gap; (2) Quotidian fever; (3) Hypothermia; (4) Tachypnea; (5) Conversion of Fahrenheit to Celsius.")]),
        _sec("2. Blood Pressure", """### Facts *(TOM p59)*
* **Normal** 120/80; systolic 120 to 140, diastolic 80; above 90 abnormal.
* **Systolic** depends on stroke volume and arterial stiffness; **diastolic** on peripheral resistance.
* **Varies with** emotion, exercise, meal, alcohol, tobacco, full bladder, temperature, pain.
* **Diagnoses** hypertension, hypotension, aortic incompetence.
* **Unequal arms:** supravalvular aortic stenosis (right higher), preductal coarctation, unilateral occlusive disease of aorta.

### Procedure *(TOM p59)*
1. **Equipment:** stethoscope, sphygmomanometer.
2. **Position:** seated, right arm supported at **heart level**.
3. **Cuff:** balloon centered over the **brachial artery** (about three quarters across, lateral to medial); snug; lower border **1 to 2 inches** above the elbow crease.
4. **Pump:** palpate the radial pulse; go **20 to 30 mm Hg** above the point where it disappears. This avoids missing the **silent gap**.
5. **Systolic:** stethoscope just distal to the elbow crease; deflate **3 mm Hg per heart beat**; first sound.
6. **Diastolic:** point where the sound disappears.

### False High Reading *(TOM p59)*
Cuff too loose, not fully deflated before applying, or too small for the arm. Anxiety and pain raise true pressure."""),
        _sec("3. Temperature", """### Recording *(TOM p59)*
* Mercury thermometer in mouth or axilla for **1 minute**; mouth about **1 degree higher**.
* Normal **36 to 37.5 C**; oral 37 C. Lowest **2 to 4 am**, highest in the afternoon.
* **Fever:** more than 1 degree, or any rise above the maximum normal.
* Fahrenheit to Celsius: **subtract 32, multiply by 5/9**.

### Types of Fever *(TOM p59-60)*

| Type | Pattern | Example |
| :--- | :--- | :--- |
| **Continuous** | Always up; swing not over 1 degree in 24 hours | Lobar pneumonia, typhoid, infective endocarditis |
| **Remittent** | Always up; swing over 1 degree | Typhoid |
| **Intermittent** | Some hours, then normal. Daily: **quotidian**; alternate days: **tertian**; every 3rd day: **quartan** (printed quatrian) | Malaria, kala azar, pyemia, septicemia |
| **Septic** | Swing over 5 degrees | Septicemia |
| **Low grade** | Evenings, not over 37.8 | Tuberculosis |
| **Hyperpyrexia** | Very high | Tetanus, malaria, septicemia, heat stroke, encephalitis, hemorrhage |

* **Benefit:** endogenous pyrogen activates T cells and host defense.
* **Harm:** hypercatabolism, nitrogen and weight loss, fluid and electrolyte loss, convulsions, brain damage, circulatory overload, arrhythmia.
* **Hypothermia:** hypothyroidism, hypopituitarism, hypoglycemia, alcohol, barbiturates, ketoacidosis, cold, autonomic dysfunction."""),
        _sec("4. Respiration", """### Counting *(TOM p60)*
Used under anesthesia and in early postoperative days. Count with the pulse by watching the **abdomen**; one inspiration and expiration is one cycle. Normal **14 to 18** per minute.

| Finding | Cause |
| :--- | :--- |
| **Tachypnea** | Fever, shock, hypoxia, cerebral disturbance, metabolic acidosis, tetany, hysteria |
| **Bradypnea** (slow, deep) | Cerebral compression |
| **Snoring** (inspiratory) | Paralysis of soft palate |
| **Expiratory wheeze** | Bronchitis, asthma |"""),
        _sec("5. Viva Pearls & Must-Draw", """* **120/80, 37, 72 to 100, 16:** learn the vital signs as a set (pulse 60 to 100 *(TOM p58)*; others *(TOM p59-60)*)."""),
    ], [
        _cmp("Continuous versus Remittent versus Intermittent (TOM p59-60)", "Fever|Touches normal|Swing in 24 hours", "Continuous|No|Not over 1 degree", "Remittent|No|Over 1 degree", "Intermittent|Yes|Hours of fever only"),
        _cmp("Systolic versus Diastolic (TOM p59)", "Point|Systolic|Diastolic", "Sound|First heard|Disappears", "Controlled by|Stroke volume, stiffness|Peripheral resistance"),
    ], "Arm with cuff 1 to 2 inches above the crease and stethoscope; three fever charts.", [
        "Normal blood pressure?|120/80 mm Hg [TOM p59]", "Abnormal diastolic?|Above 90 mm Hg [TOM p59]", "Where is the lower border of the cuff?|1 to 2 inches above the elbow crease [TOM p59]", "How high is the cuff pumped?|20 to 30 mm Hg above disappearance of the pulse [TOM p59]", "Why palpate first?|To avoid missing the silent gap [TOM p59]", "Rate of deflation?|3 mm Hg per heart beat [TOM p59]", "Effect of a small cuff?|Falsely high reading [TOM p59]", "Normal oral temperature?|37 C [TOM p59]", "When is temperature lowest?|2 to 4 am [TOM p59]", "Swing in remittent fever?|More than 1 degree in 24 hours [TOM p60]", "Fever on alternate days?|Tertian [TOM p60]", "Low grade fever is typical of?|Tuberculosis [TOM p60]", "One benefit of fever?|Endogenous pyrogen activates T cells [TOM p60]", "Normal respiratory rate?|14 to 18 per minute [TOM p60]", "Slow deep breathing suggests?|Cerebral compression [TOM p60]"]),

    _topic("clubbing_cyanosis_icterus", "Clubbing, Cyanosis and Icterus", _LONG, [
        "Clubbing: bulbous soft part of the terminal phalanx (TOM p60).",
        "Cyanosis: more reduced hemoglobin in capillary blood (TOM p60).",
        "Tongue is blue in central, spared in peripheral (TOM p61).",
        "Icterus: sclera first (TOM p61).",
        "Carotene spares the sclera (TOM p61)."
    ], "Yellow palms with white eyes: it is carrots, not the liver (TOM p61).", [
        _lq([("L", "Discuss clubbing, cyanosis and icterus."), ("S", "(a) Causes of clubbing; (b) Central and peripheral cyanosis; (c) Icterus."), ("B", "(1) Pseudoclubbing; (2) Sites to look for icterus; (3) Hypercarotenemia; (4) Clubbing in heroin addicts; (5) Mixed cyanosis.")],
            [("Clubbing", "Clubbing is bulbous enlargement of soft part of the terminal phalanges of the nail", "TOM p60"), ("Cyanosis", "Cyanosis is the bluish discoloration due to increased amount of reduced Hb (more than 5 mg%) in capillary blood", "TOM p60"), ("Icterus", "In jaundice, there is icteric tint of the skin, due to presence of bilirubin, which varies from faint yellow of viral hepatitis to dark olive greenish yellow color of obstructive jaundice", "TOM p61")]),
        _sec("2. Clubbing", """### Causes *(TOM p60)*

| Group | Causes |
| :--- | :--- |
| **Pulmonary** | Bronchogenic carcinoma, lung abscess, bronchiectasis, tuberculosis with secondary infection |
| **Cardiac** | Infective endocarditis, cyanotic congenital heart disease |
| **Alimentary** | Ulcerative colitis, Crohn's disease, biliary cirrhosis |
| **Endocrine** | Myxedema, acromegaly |
| **Miscellaneous** | Hereditary, idiopathic; **upper limb only** in heroin addicts from chronic obstructive phlebitis |

**Pseudoclubbing:** in hyperthyroidism (as printed) bone resorption gives a **drumstick** finger."""),
        _sec("3. Cyanosis", """### Types *(TOM p60-61)*
Printed threshold "more than 5 mg%"; 5 g per 100 mL is the usual figure (extra).

| Type | Look at | Causes |
| :--- | :--- | :--- |
| **Central** | **Tongue** and the peripheral sites | Cyanotic congenital heart disease, congestive failure; chronic obstructive lung disease, collapse, fibrosis, pulmonary obstruction; high altitude |
| **Peripheral** | Nailbed, tip of nose, skin of palm, toes; **tongue spared** | Cold, viscous blood, shock |
| **Mixed** | Both | Acute left ventricular failure, mitral stenosis; the text also puts abnormal pigments (**sulfonamides, aniline dye**) here |"""),
        _sec("4. Icterus", """### Where to Look *(TOM p61)*
Sclera, nailbed, lobule of ear, tip of nose, under surface of tongue.

**Color:** faint yellow in viral hepatitis; dark olive greenish yellow in **obstructive jaundice**.

**Hypercarotenemia:** carotene unequally spread in face, palms, soles, **not in the sclera**; mostly in vegetarians."""),
        _sec("5. Viva Pearls & Must-Draw", """* **Tongue separates central from peripheral; sclera separates jaundice from carotene** *(TOM p61)*."""),
    ], [
        _cmp("Central versus Peripheral Cyanosis (TOM p61)", "Point|Central|Peripheral", "Tongue|Blue|Normal", "Cause|Heart, lung, altitude|Cold, shock, viscosity"),
        _cmp("Jaundice versus Hypercarotenemia (TOM p61)", "Point|Jaundice|Hypercarotenemia", "Pigment|Bilirubin|Carotene", "Sclera|Yellow|White", "Palms and soles|May be yellow|Yellow"),
    ], "Normal and clubbed finger side by side; two faces: blue tongue, and pink tongue with blue nose.", [
        "Define clubbing?|Bulbous enlargement of the soft part of the terminal phalanx [TOM p60]", "Three pulmonary causes?|Bronchogenic carcinoma, lung abscess and bronchiectasis [TOM p60]", "Two cardiac causes?|Infective endocarditis and cyanotic heart disease [TOM p60]", "Two alimentary causes?|Ulcerative colitis and Crohn's disease [TOM p60]", "Clubbing only in the upper limb?|Heroin addicts [TOM p60]", "What is pseudoclubbing?|Drumstick finger from bone resorption [TOM p60]", "What causes cyanosis?|Excess reduced hemoglobin in capillary blood [TOM p60]", "Site that proves central cyanosis?|Tongue [TOM p61]", "Three sites of peripheral cyanosis?|Nailbed, tip of nose and palm [TOM p61]", "Three causes of peripheral cyanosis?|Cold, raised viscosity and shock [TOM p61]", "Drug causing cyanosis by pigment?|Sulfonamides [TOM p61]", "Five sites for icterus?|Sclera, nailbed, ear lobule, tip of nose and under the tongue [TOM p61]", "How is carotenemia told apart?|The sclera is not yellow [TOM p61]", "Color in obstructive jaundice?|Dark olive greenish yellow [TOM p61]"]),

    _topic("skin_head_jaws_tmj", "Skin, Head, Jaws, TMJ and Masticatory Muscles", _LONG, [
        "Pallor, lemon tint, orange tint, coffee patches (TOM p61).",
        "Normal opening 35 to 50 mm (TOM p62).",
        "Normal lateral movement 8 to 10 mm (TOM p62).",
        "Pretragus and intra-auricular palpation (TOM p62).",
        "Palpate muscles both sides at 3 lb (TOM p81)."
    ], "Exclude trigeminal neuralgia, angina and temporal arteritis before you treat a joint (TOM p62).", [
        _lq([("L", "Describe the examination of the temporomandibular joint."), ("S", "(a) TMJ examination (TB); (b) Palpation of masticatory muscles; (c) Skin changes of diagnostic value; (d) History of headache."), ("B", "(1) Normal interincisal opening; (2) Pretragus palpation; (3) Lateral pterygoid palpation; (4) Four disorders mimicking TMJ pain; (5) Dependent edema.")]),
        _sec("2. Skin", """### What to Note *(TOM p61)*
Rashes, sores, lumps, itching, sun exposure; petechiae (blood dyscrasia); macule, papule, vesicle, bulla.

| Sign | Meaning |
| :--- | :--- |
| **Pallor** | Severe anemia; also hypopituitarism, shock, syncope, left heart failure, Raynaud's disease |
| **Pale lemon yellow** | Hemolytic jaundice |
| **Dark yellow or orange** | Obstructive jaundice; plain yellowness in carotenemia |
| **Thick, greasy, loose** | Acromegaly |
| **Dry, inelastic, ridge on pinching** | Dehydration |
| **Atrophied** | Age, glucocorticoids |
| **Pigment of skin and buccal mucosa** | Addison's disease, in areas of friction |
| **Milky coffee patches** | von Recklinghausen's disease |
| **Morning edema of face** | Acute nephritis |
| **Pale, glossy, doughy, pitting** | Dependent edema |"""),
        _sec("3. Head and Jaws", """### Headache *(TOM p61)*
Nature (persistent or intermittent, one or both sides, familial, stress), site, radiation, severity (keeps awake?), timing and duration, character, aggravation, relief.

**Head circumference:** growth faster than normal for sex, age and size: **hydrocephalus**.

### Jaws *(TOM p61-62)*
* **Landmarks:** mandibular border, angle, condyle, coronoid process, maxillary bone, lingual notch, maxillary sinus.
* **Tenderness:** joint, temporalis, masseter; with mouth open: lateral pterygoid and buccinator (distal and lateral to upper molars), medial pterygoid (pterygomandibular ligament, medial aspect of anterior faucial pillar).
* **Trauma:** motor vehicle, bicycle, blow to face or chin."""),
        _sec("4. Temporomandibular Joint", """### Points *(TOM p62)*
* **History:** rheumatoid arthritis, degenerative joint disease, osteoarthritis. **Exclude:** trigeminal and glossopharyngeal neuralgia, multiple sclerosis, temporal arteritis, migraine, angina pectoris, pulpoperiodontal disease, salivary inflammation, duct blockage, otitis, sinusitis, psychogenic pain.
* **Symmetry:** gross asymmetry reflects growth disturbance.
* **Opening:** adult maximum interincisal **35 to 50 mm**; note where pain begins.
* **Movement:** deviation on opening; lateral slide from midline **8 to 10 mm**.
* **Ask:** click or pop? limitation or deviation? locked or dislocated? pain in other joints?

### Palpation *(TOM p62)*

| Method | How |
| :--- | :--- |
| **Pretragus** | Index fingers in both pretragus depressions while the patient opens and closes slowly |
| **Intra-auricular** | Small finger in the ear canal, pressing **anteriorly** |

**Shows:** symmetry of rotation and translation, tenderness, clicking, crepitus, subluxation. A **stethoscope** locates the sound. Pain of the anterior wall of the meatus suggests arthritic change."""),
        _sec("5. Masticatory Muscles", """### Palpation *(TOM p62, p81)*
Both sides together with **3 lb** pressure, for tenderness and **trigger points**.

| Muscle | Method |
| :--- | :--- |
| **Temporalis** | Three sections: anterior, middle, superior (as printed) |
| **Masseter** | From zygomatic arch to angle of mandible. Superficial: from outside against the ramus. Deep: index finger inside, just in front of the anterior border of ramus; bimanual is best |
| **Lateral pterygoid** | Finger along the buccal side of maxillary teeth to the **tuberosity**, then up and medially |
| **Medial pterygoid** | Finger just **medial and posterior** to the mandibular block site; forms a sling with masseter |

Page 62 describes the medial pterygoid from the medial aspect of the mandible in the floor of mouth; both are given."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Open 35 to 50, slide 8 to 10, press 3 pounds** *(TOM p62, p81)*."""),
    ], [
        _cmp("Pretragus versus Intra-auricular (TOM p62)", "Method|Finger|Place", "Pretragus|Index|Depression in front of the tragus", "Intra-auricular|Little|Ear canal, pressing forward"),
        _cmp("Lateral versus Medial Pterygoid (TOM p81)", "Muscle|Where to press", "Lateral|Behind the tuberosity, up and medial", "Medial|Medial and behind the block injection site"),
    ], "Side of the face with TMJ, pretragus finger, and ruler at the incisors 35 to 50 mm; masseter and pterygoid sling.", [
        "Normal interincisal opening?|35 to 50 mm [TOM p62]", "Normal lateral movement?|8 to 10 mm [TOM p62]", "Two methods of TMJ palpation?|Pretragus and intra-auricular [TOM p62]", "Finger used in the ear canal?|Small finger, pressing anteriorly [TOM p62]", "What does tenderness of the anterior meatal wall suggest?|Arthritic change [TOM p62]", "Name four conditions to exclude?|Trigeminal neuralgia, temporal arteritis, migraine and angina [TOM p62]", "Pressure for muscle palpation?|3 lb [TOM p81]", "How is the lateral pterygoid reached?|Behind the maxillary tuberosity, upward and medially [TOM p81]", "How is the medial pterygoid reached?|Medial and posterior to the mandibular block site [TOM p81]", "Best palpation of masseter?|Bimanual, inside and outside [TOM p62]", "Skin of dehydration?|Dry, inelastic, stays in a ridge [TOM p61]", "Milky coffee patches?|von Recklinghausen's disease [TOM p61]", "Morning swelling of the face?|Acute nephritis [TOM p61]", "Fast growing head of an infant?|Hydrocephalus [TOM p61]"]),

    _topic("lymph_nodes_neck", "Lymph Nodes, Nose, Eyes, Ears and Neck", _LONG, [
        "Normal nodes are difficult to palpate (TOM p62).",
        "Tender: infection; slow painless enlargement: systemic disease (TOM p62).",
        "Stand behind, neck slightly flexed (TOM p63).",
        "Deep cervical: turn the head, relax sternomastoid (TOM p63).",
        "Jugular distension above 2 cm: right heart failure (TOM p64)."
    ], "Nodes that grow slowly without infection send you to the axilla, groin and spleen (TOM p62).", [
        _lq([("L", "Describe examination of the lymph nodes of the head and neck."), ("S", "(a) Causes of lymph node enlargement; (b) Palpation of deep cervical nodes; (c) Examination of the neck."), ("B", "(1) Position of patient for node palpation; (2) Jugular venous distension; (3) Generalized lymphadenopathy; (4) Thyroid swelling on swallowing; (5) Epistaxis.")]),
        _sec("2. Significance and Inspection", """### Meaning *(TOM p62)*
* **Tender,** warm red skin: draining active infection.
* **Gradually enlarging group** without infection: infectious mononucleosis, HIV lymphadenopathy, lymphoma. Examine **axilla, inguinal region, spleen**.

### Inspection *(TOM p62)*
* **Position:** tells the group and helps diagnosis.
* **Number:** generalized in Hodgkin's disease, lymphatic leukemia, lymphosarcoma.
* **Pressure effect:** nodes at the root of the neck cause swelling and venous engorgement of face and neck."""),
        _sec("3. Palpation", """### Technique *(TOM p62-63)*
For number, situation, temperature, surface, margin, consistency. Use the **palmar aspect of fingers**, rolling with slight pressure. Stand **behind** the patient, neck slightly **flexed**.

**Nodes of Fig. 4.22:** submental, submandibular, parotid, preauricular, postauricular, occipital, anterior cervical, supraclavicular, posterior cervical.

| Node | Where |
| :--- | :--- |
| **Preauricular** | Anterior to the tragus |
| **Postauricular, occipital** | Mastoid and base of skull |
| **Submental** | Under the chin; stand in front, neck flexed (figure) |
| **Submandibular, sublingual** | Further back |
| **Deep cervical** | Patient erect, head turned to relax **sternomastoid**; thumb and finger under its anterior and posterior borders; repeat on the other side |
| **Posterior cervical** | Posterior triangle, near the anterior border of trapezius |
| **Supraclavicular** | Just above the clavicle, lateral to sternomastoid |"""),
        _sec("4. Causes of Enlargement", """### Four Groups *(TOM p63)*

| Group | Causes |
| :--- | :--- |
| **Inflammatory** | Acute and chronic lymphadenitis, septic, tuberculosis, syphilis, filariasis, lymphogranuloma inguinale |
| **Neoplastic** | Primary: lymphosarcoma. Secondary: carcinoma, sarcoma, malignant melanoma |
| **Hematological** | Hodgkin's disease, non-Hodgkin's lymphoma, chronic lymphatic leukemia |
| **Immunological** | AIDS, serum sickness, drug reaction, SLE, rheumatoid arthritis |"""),
        _sec("5. Other Parts", """### Nose to Neck *(TOM p63-64)*

| Part | Note |
| :--- | :--- |
| **Nose** | Obstruction causes mouth breathing, dry mouth, sore throat; long standing: **deviated septum**. Infection may reach the orbit from the sinus. Epistaxis may signal cerebral hemorrhage. Discharge: purulent, bloody, watery, mucoid |
| **Paranasal sinus** | Apical abscess of the upper jaw may drain into the maxillary sinus: acute sinusitis |
| **Eyes** | Vision; color of sclera and conjunctiva (anemia, liver disease); pain, diplopia, lid edema |
| **Ears** | Impaired hearing, discharge, tinnitus |
| **Neck** | Movement, lumps, nodes; **thyroid** mass moves with the trachea on swallowing |
| **External jugular vein** | Patient at **45 degrees**; distension over **2 cm** above the sternal notch: severe right heart failure |"""),
        _sec("6. Viva Pearls & Must-Draw", """* **Behind the patient, neck flexed; for the deep chain, head turned** *(TOM p63)*."""),
    ], [
        _cmp("Infective versus Systemic Node (TOM p62)", "Point|Infection|Systemic disease", "Tender|Yes|Usually not", "Skin|Warm, red|Normal", "Spread|Local group|Axilla, groin, spleen"),
        _cmp("Hematological versus Immunological Causes (TOM p63)", "Group|Examples", "Hematological|Hodgkin's, leukemia", "Immunological|AIDS, SLE, drug reaction"),
    ], "Side of head and neck with nine numbered node groups and the sternomastoid.", [
        "Are normal nodes easy to feel?|No, difficult to palpate [TOM p62]", "Tender node means?|Draining an area of active infection [TOM p62]", "Distant sites to examine?|Axilla, inguinal region and spleen [TOM p62]", "Position of the examiner?|Behind the patient, neck slightly flexed [TOM p63]", "Part of the hand used?|Palmar aspect of the fingers [TOM p62]", "How are deep cervical nodes felt?|Head turned to relax the sternomastoid, thumb and finger under its borders [TOM p63]", "Where are posterior cervical nodes?|Posterior triangle near the trapezius [TOM p63]", "Where are supraclavicular nodes?|Just above the clavicle, lateral to sternomastoid [TOM p63]", "Four groups of causes?|Inflammatory, neoplastic, hematological and immunological [TOM p63]", "Three immunological causes?|AIDS, SLE and rheumatoid arthritis [TOM p63]", "Neck mass that moves with swallowing?|Thyroid [TOM p64]", "Angle for the jugular vein?|45 degrees [TOM p64]", "Abnormal jugular distension?|More than 2 cm above the sternal notch [TOM p64]", "It indicates?|Severe right side heart failure [TOM p64]"]),

    _topic("intraoral_soft_tissue", "Intraoral Soft Tissue Examination", _LONG, [
        "Set: mirror, probe, tweezers, explorer (TOM p64).",
        "Best operator position: 10 or 11 o'clock (TOM p65).",
        "Congenital fissure transverse, syphilitic longitudinal (TOM p65).",
        "Chancre rubbery hard, carcinoma stony hard (TOM p66).",
        "Ranula: bluish, translucent, one side (TOM p67)."
    ], "Palpate a tongue ulcer with the tongue at rest: a protruded, tense tongue feels falsely indurated (TOM p66).", [
        _lq([("L", "Describe the examination of the tongue."), ("S", "(a) Examination of palate; (b) Examination of lip; (c) Examination of floor of mouth; (d) Position of the operator."), ("B", "(1) Diagnostic instruments; (2) Site of ulcers on the tongue; (3) Perforation of the palate; (4) Deviation of tongue; (5) Ranula versus dermoid.")]),
        _sec("2. Instruments and Position", """### Set *(TOM p64)*
Mouth mirror (retraction, **indirect vision**), tweezers, probe, explorer. Never look directly at upper teeth.

### Operator *(TOM p65)*
Low seated or standing erect, spine not bent; patient's head at **elbow level**; ideal **10 or 11 o'clock**. Do not rest arms on the patient's shoulder; keep eye contact; drape; no instruments on the chest.

| Region | Stand |
| :--- | :--- |
| **Upper left posterior** | Behind, left hand round the head |
| **Lower left posterior** | Behind |
| **Upper and lower right posterior** | At the side |"""),
        _sec("3. Tongue", """### Inspection *(TOM p65-66)*
* **Volume:** massive in lymphangioma, hemangioma, neurofibroma.
* **Papillae, margins,** crenation, fasciculation, bald areas, fissures, ulcers, keratosis.
* **Color:** white leukoplakia, candidiasis; red when a plaque is shed; blue venous hemangioma; **black hairy** in heavy smokers or Aspergillus; yellow tint in jaundice; central cyanosis.
* **Fissures:** congenital **transverse**; syphilitic **longitudinal**.

| Ulcer | Site |
| :--- | :--- |
| **Dental** | Side, against a sharp tooth or denture |
| **Tuberculous** | Lip and side of tongue (as printed) |
| **Gummatous** | Dorsum |
| **Carcinomatous** | Margin |

* **Mobility:** cannot protrude: **ankyloglossia**, short frenum. **Deviation:** nerve damage of that half, as in carcinoma.
* **Tongue thrust** on swallowing.

### Palpation *(TOM p66)*
Tongue relaxed inside the mouth. **Induration:** epithelioma; may occur in gumma; absent in tuberculosis. **Bleeding** on palpation: malignancy. Feel for a sharp tooth; feel the back of the tongue."""),
        _sec("4. Palate and Lip", """### Palate *(TOM p66)*
* **Look for** cleft, perforation, ulcer, swelling, fistula, papillary hyperplasia, tori, burns, hyperkeratinization, operation scar (a hole may persist after closure).
* **Cleft:** extent (uvula, soft, hard palate); is the septum free or attached to one side?
* **Perforation** of hard palate: usually **gumma**.
* **Palpation:** tender fluctuant swelling near the alveolus: **alveolar abscess**; soft midline swelling: **gumma**.

### Lip *(TOM p66)*

| Finding | Points |
| :--- | :--- |
| **Cleft** | Complete or incomplete; bilateral complete with cleft palate and protuberant premaxilla |
| **Pigment** | Addison's disease, Peutz-Jeghers syndrome |
| **Chancre** | Painless, dull red; **rubbery hard** |
| **Carcinoma** | **Stony hard** |
| **Ectopic salivary tumor** | Upper lip, slow, lobulated |
| **Macrocheilia** | Thick lip, often upper |
| **Cheilitis glandularis** | Lower lip enlarged, firm, everted |
| **Cheilitis granulomatosa** | Diffuse lower lip swelling, soft, no pitting |
| **Mucous retention cyst** | Inner surface |
| **Benign neoplasm** | Firm, lobulated |"""),
        _sec("5. Floor of Mouth, Cheek and Throat", """### Floor of Mouth *(TOM p67)*
Tongue tip to the palate exposes the floor.

| Lesion | Points |
| :--- | :--- |
| **Ranula** | One side, bluish, **translucent**, fluctuant; Wharton's duct seen over it; plunging type extends to the submandibular region |
| **Sublingual dermoid** | **Midline**, tense, fluctuant, **not translucent**; may reach the submental region |
| **Hemangioma** | Red |
| **Carcinoma** | Indurated base, fixed |
| **Ankyloglossia** | Tongue fused to the floor |

### Cheek *(TOM p67)*
* **See:** aphthous ulcer, leukoplakia, mucous cyst, lipoma, mixed salivary tumor, papilloma, carcinoma. **White:** linea alba, leukoedema, hyperkeratosis. **Red:** ulcer, nodule, scar, malignancy. **Pigment:** Addison's, Peutz-Jeghers.
* **Feel:** mucous cyst smooth, movable, fluctuant; papilloma solid, irregular, mobile; carcinoma fixed, indurated.

### Tonsil and Pharynx *(TOM p67)*
Tonsil: color, size, discharge, tenderness. Airway. Faucial pillars: nodules, patches. Posterior wall: swelling, lymphoid hyperplasia, adenoid, postnasal discharge."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Ranula shines at the side, dermoid is dull in the middle** *(TOM p67)*."""),
    ], [
        _cmp("Ranula versus Sublingual Dermoid (TOM p67)", "Point|Ranula|Dermoid", "Site|One side|Midline", "Light|Translucent|Not translucent", "Spread|Submandibular|Submental"),
        _cmp("Chancre versus Carcinoma of Lip (TOM p66)", "Point|Chancre|Carcinoma", "Feel|Rubbery hard|Stony hard"),
        _cmp("Congenital versus Syphilitic Fissure (TOM p65)", "Fissure|Direction", "Congenital|Transverse", "Syphilitic|Longitudinal"),
    ], "Tongue with ulcer sites marked: margin, side, dorsum; floor of mouth with ranula at the side and dermoid in the midline.", [
        "Four diagnostic instruments?|Mirror, probe, tweezers and explorer [TOM p64]", "Ideal operator position?|10 or 11 o'clock [TOM p65]", "Where to stand for the upper left posterior region?|Behind the patient [TOM p65]", "Direction of congenital fissures?|Transverse [TOM p65]", "Site of gummatous ulcer?|Dorsum of tongue [TOM p65]", "Site of carcinomatous ulcer?|Margin of tongue [TOM p65]", "Tongue deviates on protrusion: why?|Nerve supply of that half is damaged [TOM p65]", "Induration is absent in which ulcer?|Tuberculous [TOM p66]", "Usual cause of a hole in the hard palate?|Gumma [TOM p66]", "Feel of a chancre?|Rubbery hard [TOM p66]", "Feel of lip carcinoma?|Stony hard [TOM p66]", "Which swelling of the floor is translucent?|Ranula [TOM p67]", "Midline swelling of the floor?|Sublingual dermoid [TOM p67]", "Black hairy tongue is seen in?|Heavy smokers or Aspergillus infection [TOM p65]", "Two causes of lip and cheek pigment?|Addison's disease and Peutz-Jeghers syndrome [TOM p66-67]"]),

    _topic("salivary_gland_examination", "Examination of Salivary Glands", _LONG, [
        "Parotid swelling fills the hollow below the ear lobule (TOM p67).",
        "Clench: is it fixed to masseter (TOM p67).",
        "Stensen's duct: opposite the upper second molar (TOM p68).",
        "Facial nerve: spared in benign, involved in malignant (TOM p68).",
        "Lemon juice test for submandibular stone (TOM p68)."
    ], "Fluctuation is a late sign in parotid abscess, because the fascia is strong (TOM p67).", [
        _lq([("L", "Describe the clinical examination of parotid and submandibular glands."), ("S", "(a) Test for stone in the submandibular duct; (b) Bimanual palpation of submandibular gland; (c) Stensen's duct."), ("B", "(1) Position of the parotid; (2) Facial nerve in parotid tumors; (3) Mikulicz's disease; (4) Wharton's duct; (5) Blood from the parotid duct.")]),
        _sec("2. Parotid Gland", """### Examination *(TOM p67-68)*
* **Position:** below, behind and slightly in front of the lobule. Swelling obliterates the normal hollow below the lobule. Node swellings are mistaken for it and vice versa.
* **Note** extent, size, shape, consistency. **Mobility:** test over the clenched masseter.
* **Skin:** in abscess edematous, pitting, warm, tender; **fluctuation very late** (strong fascia). Scar, fistula, infiltration by malignancy.
* **Stensen's duct:** opposite the crown of the **upper second molar**. Retract the cheek; press the gland. **Purulent saliva:** suppurative parotitis. **Blood:** malignancy. Terminal part felt **bidigitally**: index inside, thumb outside.
* **Fistula:** of the gland or the duct?
* **Facial nerve:** not involved in benign, involved in malignant growth.
* **Nodes:** preauricular, parotid, submandibular.
* **Jaw movement:** restricted when malignancy reaches the periarticular tissue of the TMJ."""),
        _sec("3. Submandibular Gland", """### History *(TOM p68)*
**Colicky pain and swelling at meals:** duct obstruction. Swelling here is more often **lymph node** than gland. If a stone is suspected, sucking **lemon or lime** brings the swelling at once.

**Mikulicz's disease:** submandibular, parotid and lacrimal glands enlarged.

### Wharton's Duct *(TOM p68)*
Seen with a torch on either side of the lingual frenum. Inflamed orifice; pus on pressing an infected gland.

**Dry sweet test:** put a dry sweet on each orifice and lemon juice on the dorsum; after **2 minutes** the sweet over the blocked duct is **dry**.

### Bimanual Palpation *(TOM p68)*
1. One finger in the floor of mouth, **medial to the alveolus, lateral to the tongue**, pressed down.
2. Fingers of the other hand outside, just medial to the inferior border of mandible, pushed up.
3. Both lobes are felt; separates enlarged **gland** from enlarged **nodes**."""),
        _sec("4. Mucobuccal Fold", """### Points *(TOM p68)*
Color, texture, swelling, fistula. Palpate over the roots; press laterally over upper molar roots for tenderness of the **buccinator insertion**."""),
        _sec("5. Viva Pearls & Must-Draw", """* **Pus: infection. Blood: malignancy. Nothing: stone** *(TOM p68)*."""),
    ], [
        _cmp("Benign versus Malignant Parotid Tumor (TOM p67-68)", "Point|Benign|Malignant", "Facial nerve|Spared|Involved", "Duct|Clear|Blood", "Jaw movement|Free|May be restricted"),
        _cmp("Stensen's versus Wharton's Duct (TOM p68)", "Duct|Gland|Opening", "Stensen's|Parotid|Opposite the upper second molar", "Wharton's|Submandibular|Beside the lingual frenum"),
    ], "Bimanual palpation of submandibular gland in section; floor of mouth with a sweet on each duct orifice, one dry.", [
        "Where is the parotid?|Below, behind and slightly in front of the ear lobule [TOM p67]", "Early sign of parotid swelling?|The hollow below the lobule is lost [TOM p67]", "How is fixity to masseter tested?|By clenching the teeth [TOM p67]", "Why is fluctuation late?|Strong parotid fascia [TOM p67]", "Opening of Stensen's duct?|Opposite the crown of the upper second molar [TOM p68]", "Blood from the duct means?|Malignant growth [TOM p68]", "Facial nerve in a benign tumor?|Not involved [TOM p68]", "Colicky pain at meals?|Submandibular duct obstruction [TOM p68]", "Commonest cause of submandibular swelling?|Lymph node enlargement [TOM p68]", "How long are the sweets kept?|2 minutes [TOM p68]", "Which sweet stays dry?|The one over the duct with the stone [TOM p68]", "Glands enlarged in Mikulicz's disease?|Submandibular, parotid and lacrimal [TOM p68]", "What does bimanual palpation separate?|Enlarged gland from enlarged nodes [TOM p68]"]),

    _topic("teeth_nomenclature_percussion_mobility", "Teeth: Nomenclature, Percussion and Mobility", _LONG, [
        "Systems: Zsigmondy-Palmer, Universal, FDI, Dane (TOM p68-69).",
        "FDI 55: upper right deciduous second molar (TOM p69).",
        "Vertical percussion: periapical; horizontal: periodontium (TOM p69).",
        "Stains and calculus graded +, ++, +++ (TOM p69).",
        "Millar: 0 to 3, 1 mm limit (TOM p70)."
    ], "Tap a normal neighbor first, then the suspect; watch the eyes for the blink (TOM p69).", [
        _lq([("L", "Discuss examination of teeth."), ("S", "(a) Tooth numbering systems; (b) Percussion test; (c) Tooth mobility; (d) Differences between primary and permanent teeth."), ("B", "(1) FDI system; (2) Universal system; (3) Depressibility test; (4) Adaptive mobility; (5) Calculus grading.")]),
        _sec("2. Nomenclature", """### Four Systems *(TOM p68-69)*

| System | Permanent | Deciduous |
| :--- | :--- | :--- |
| **Zsigmondy and Palmer** (oldest; printed Zsingmondy, palmar) | 1 to 8 in four quadrants | A to E in four quadrants |
| **Universal** | 1 to 32: upper right third molar 1, upper left 16, lower left 17, lower right 32 | A to T: upper right second molar A to J, lower left second molar K to T |
| **FDI** (two digit) | Quadrants 1 to 4 | Quadrants 5 to 8 |
| **Dane** | Upper **+**, lower **-**: + 8 to + 1, + 1 to + 8 | With a zero: + 05 to + 01 |

FDI: first digit quadrant, second digit tooth. **55** (say five-five) is the deciduous upper right second molar; **36** the lower left permanent first molar.

**FDI chart:** 18 to 11, 21 to 28 above; 48 to 41, 31 to 38 below. Deciduous 55 to 51, 61 to 65 above; 85 to 81, 71 to 75 below.

(In the Dane system proper the sign lies on the mesial side of the number; the printed rows show all signs in front: extra note.)"""),
        _sec("3. What to Look For", """### Findings *(TOM p69)*
* **Caries:** pit and fissure, smooth surface, cervical; defective restoration, recurrent caries, root pieces.
* **Number:** missing; supernumerary (mesiodens, paramolar, distomolar); retained deciduous, impacted, ankylosed, neonatal teeth, anodontia.
* **Form:** fusion, Talon's cusp, dens evaginatus, taurodontism.
* **Structure:** enamel hypoplasia, mottled enamel, sclerosis, pulp calcification, resorption, hypercementosis, eruption sequestra, delayed eruption.
* **Wear:** attrition, abrasion, erosion. **Deposits:** plaque, calculus, stains.

### Primary versus Permanent (Table 4.9) *(TOM p69)*

| Point | Primary | Permanent |
| :--- | :--- | :--- |
| **Number** | 20 | 32 |
| **Anterior crown** | Wider mesiodistally than cervicoincisally | Longer cervicoincisally |
| **Buccal cervical ridge** | Prominent | Not marked |
| **Roots** | Narrow, thin | Bulky |
| **Cervical constriction** | Marked | Not marked |
| **Molar roots** | Flare from the cervical third | No such flare |
| **Furcation** | Near cervical line, short trunk | Away, long trunk |
| **Color** | Lighter: thin enamel, different refractive index | Yellowish: thicker, more translucent enamel |
| **Enamel and dentin** | Thinner | Thicker |
| **Pulp chamber; horns** | Larger; higher | Smaller; lower |
| **Cervical enamel rods** | Inclined **occlusally** | Inclined **cervically** |
| **Accessory canals** | More | Fewer |
| **Contact areas** | Broader, flatter | Less broad |"""),
        _sec("4. Deposits and Percussion", """### Stains and Calculus *(TOM p69)*

| Grade | Extent |
| :--- | :--- |
| **+** | Cervical portion only |
| **++** | Up to the middle third |
| **+++** | Whole facial or lingual surface |

Calculus is a local irritant: expect gingival inflammation.

### Percussion *(TOM p69)*

| Test | Positive means |
| :--- | :--- |
| **Vertical** | **Periapical** pathology |
| **Horizontal** | **Periodontal** problem |

Quick, moderate blow; first with the finger, low intensity, then with an instrument handle. Tap **adjacent teeth first**. Read body movement and the **blink reflex**."""),
        _sec("5. Mobility and Depressibility", """### Tests of the Attachment *(TOM p69-70)*
* **Mobility:** move the tooth **laterally** with the handles of two instruments.
* **Depressibility:** move it **vertically**. If positive, chance of saving the tooth is **poor to hopeless**.
* **Pathologic mobility:** inflammation, parafunction, iatrogenic. **Adaptive mobility:** short roots, poor crown to root ratio.

| Grade | Glickman *(TOM p70)* | Millar, 1950 *(TOM p70)* |
| :--- | :--- | :--- |
| **0** | | No movement beyond physiologic |
| **1** | Slightly more than normal | Greater than normal |
| **2** | Moderately more than normal | Up to 1 mm buccolingually |
| **3** | Severe, faciolingual or mesiodistal, with vertical displacement | Over 1 mm, with ability to depress |"""),
        _sec("6. Viva Pearls & Must-Draw", """* **Up and down hurts: apex. Side to side hurts: ligament** *(TOM p69)*."""),
    ], [
        _cmp("Vertical versus Horizontal Percussion (TOM p69)", "Test|Blow|Finds", "Vertical|Along the long axis|Periapical disease", "Horizontal|From the side|Periodontal disease"),
        _cmp("Glickman versus Millar (TOM p70)", "Point|Glickman|Millar", "Grades|I to III|0 to 3", "Measure|Words|1 mm"),
        _cmp("Pathologic versus Adaptive Mobility (TOM p70)", "Type|Cause", "Pathologic|Inflammation, parafunction, iatrogenic", "Adaptive|Short root, poor crown to root ratio"),
    ], "Tooth chart in FDI and Universal numbers; tooth with vertical and horizontal blows and the tissue each tests.", [
        "Oldest recording system?|Zsigmondy and Palmer [TOM p68]", "Universal letter of the upper right second deciduous molar?|A [TOM p68]", "FDI 55?|Deciduous upper right second molar [TOM p69]", "FDI 36?|Lower left permanent first molar [TOM p69]", "Sign for upper teeth in the Dane system?|Plus [TOM p69]", "Vertical percussion finds?|Periapical pathology [TOM p69]", "Horizontal percussion finds?|Periodontal problem [TOM p69]", "Which tooth is tapped first?|The adjacent one [TOM p69]", "Calculus ++?|Up to the middle third [TOM p69]", "Millar's grade 2?|Mobility up to 1 mm buccolingually [TOM p70]", "Millar's grade 3?|Over 1 mm and depressible [TOM p70]", "Positive depressibility means?|Poor to hopeless chance of retaining the tooth [TOM p70]", "Cause of adaptive mobility?|Short roots or poor crown to root ratio [TOM p70]", "Enamel rods in the cervical third of primary teeth?|Inclined occlusally [TOM p69]", "Why are primary teeth lighter?|Thinner enamel with a different refractive index [TOM p69]"]),

    _topic("arch_occlusion_furcation", "Dental Arch, Occlusion, Pocket and Furcation", _LONG, [
        "Angle I, II, III by upper first molar cusps (TOM p71).",
        "Dewey: five types of Class I (TOM p71).",
        "Deciduous: flush, mesial step, distal step (TOM p71).",
        "Pocket: walk the probe parallel to the long axis (TOM p71).",
        "Furcation I to IV with Naber's probe (TOM p71-72)."
    ], "Class II is one cusp back, Class III one space forward (TOM p71).", [
        _lq([("L", "Describe the examination of dental arch and occlusion."), ("S", "(a) Angle's classification; (b) Furcation involvement; (c) Deciduous molar relation; (d) Dewey's modification."), ("B", "(1) Class II division 2; (2) Naber's probe; (3) Mesial step; (4) Walking the probe; (5) Class III subdivision.")],
            [("Furcation involvement", "The term furcation involvement refers to the invasion of the bifurcation and trifurcation of multirooted teeth by the periodontal disease.", "TOM p71")]),
        _sec("2. Angle's Classification", """### Classes *(TOM p71)*

| Class | Molar relation |
| :--- | :--- |
| **I** | **Mesiobuccal** cusp of upper first molar in the buccal groove of the lower first molar |
| **II** | Lower arch **distal**: **distobuccal** cusp of the upper in the buccal groove of the lower |
| **II div 1** | Proclined upper incisors, abnormal muscular activity |
| **II div 2** | Lingually inclined upper centrals; laterals tipped labially, overlapping them |
| **II subdivision** | Class II one side, Class I the other |
| **III** | Lower arch **mesial**: mesiobuccal cusp of the upper between lower first and second molars |
| **III subdivision** | Class III one side, Class I the other |

### Dewey's Types of Class I *(TOM p71)*

| Type | Feature |
| :--- | :--- |
| **I** | Crowded anteriors |
| **II** | Proclined maxillary incisors |
| **III** | Anterior cross bite |
| **IV** | Posterior cross bite |
| **V** | Permanent molar drifted **mesially** after early loss of second deciduous molar or second premolar |"""),
        _sec("3. Deciduous Dentition", """### Second Molar Distal Surfaces *(TOM p71)*
* **Flush terminal plane:** in a straight line.
* **Mesial step:** lower is more mesial.
* **Distal step:** lower is more distal.

Also look for orthodontic anomalies, abnormal jaw relation, occlusal interference."""),
        _sec("4. Pocket and Furcation", """### Pocket *(TOM p71)*
True or false. Insert the probe **parallel to the vertical axis** and **walk** it round each surface to find the deepest penetration.

### Furcation *(TOM p71-72)*
**Naber's probe** with a blast of **warm air**.

| Grade | Finding |
| :--- | :--- |
| **I** | Incipient bone loss; slight catch |
| **II** | Partial loss; probe goes up to the middle |
| **III** | Total loss; through and through |
| **IV** | As III, with **recession** exposing the furcation |"""),
        _sec("5. Viva Pearls & Must-Draw", """* **Catch, halfway, through, seen: furcation I to IV** *(TOM p72)*."""),
    ], [
        _cmp("Class II versus Class III (TOM p71)", "Point|II|III", "Lower arch|Distal|Mesial", "Cusp in the groove|Distobuccal|None; mesiobuccal cusp lies behind the first molar"),
        _cmp("Furcation III versus IV (TOM p72)", "Grade|Gingiva", "III|Covers the opening", "IV|Receded, opening visible"),
    ], "Three molar pairs for Angle I, II, III; four molars for furcation I to IV with the probe.", [
        "Key cusp of Class I?|Mesiobuccal cusp of the upper first molar [TOM p71]", "Where does it rest?|In the buccal groove of the lower first molar [TOM p71]", "Class II: which cusp sits in the groove?|Distobuccal [TOM p71]", "Class II division 2 incisors?|Centrals lingually inclined, laterals overlapping [TOM p71]", "Class III?|Lower arch mesial to normal [TOM p71]", "Dewey type III?|Anterior cross bite [TOM p71]", "Dewey type V?|Permanent molar drifted mesially [TOM p71]", "Flush terminal plane?|Distal surfaces of second deciduous molars in a straight line [TOM p71]", "How is the pocket probe held?|Parallel to the vertical axis of the tooth [TOM p71]", "Probe for the furcation?|Naber's [TOM p71]", "Furcation grade I?|Slight catch, incipient bone loss [TOM p72]", "Grade III?|Through and through opening [TOM p72]", "What does grade IV add?|Gingival recession exposing the furcation [TOM p72]"]),

    _topic("pulp_vitality_testing", "Pulp Vitality Testing", _LONG, [
        "Four tests: electric, thermal, anesthetic, test cavity (TOM p72-73).",
        "Electric: dry tooth, electrolyte, avoid restoration (TOM p72).",
        "Cold response: vital pulp, normal or not (TOM p72).",
        "Abnormal heat response: endodontic treatment (TOM p72).",
        "Anesthetic test: one tooth at a time, from the back (TOM p73)."
    ], "Test cavity comes last: drill slowly, dry and without anesthesia (TOM p73).", [
        _lq([("L", "Describe the methods of pulp vitality testing."), ("S", "(a) Electric pulp test; (b) Thermal tests; (c) Anesthetic test; (d) Test cavity."), ("B", "(1) Agent for cold test; (2) Electrolyte in electric test; (3) False response; (4) Heat test materials; (5) Meaning of response to cold.")]),
        _sec("2. Electric Pulp Test", """### Principle *(TOM p72)*
Nerve stimulation by an increasing current. **Response:** vital pulp. **No response:** may mean necrosis.

### Procedure *(TOM p72)*
1. **Describe** the test, to reduce anxiety and bias.
2. **Isolate** with cotton rolls and saliva ejector; air dry.
3. **Electrolyte** (toothpaste) on the electrode, against dry enamel of the occlusobuccal or incisobuccal surface. Do **not touch a restoration or gingiva**: false response.
4. **Retract the cheek** with the free hand; this contact **completes the circuit**.
5. **Turn the rheostat slowly;** the patient says "tingling" or "warmth". Record the number."""),
        _sec("3. Thermal Tests", """### Meaning *(TOM p72)*
Response to **cold:** vital pulp, normal or abnormal. **Abnormal response to heat:** pulpal or periapical disorder needing **endodontic treatment**.

| Test | Methods |
| :--- | :--- |
| **Heat** *(TOM p72-73)* | Warm air on the dried exposed surface; for more heat, **hot burnisher** or **hot gutta percha** |
| **Cold** *(TOM p73)* | Cold air on crown and gingival margin; **ethyl chloride** spray under rubber dam; more commonly a **cotton pellet** soaked in it; **ice** in wet gauze on the facial surface, compared with a control tooth |

Ethyl chloride evaporates fast, absorbs heat and cools the tooth."""),
        _sec("4. Anesthetic Test and Test Cavity", """### Anesthetic Test *(TOM p73)*
Only for a patient **in pain at the time**, when usual tests cannot identify the tooth.
1. Infiltration or intraligament injection at the **most posterior** suspected tooth.
2. If pain persists, go to the next tooth **mesially** until it stops.
3. Not known whether upper or lower: **inferior alveolar block**.

### Test Cavity *(TOM p73)*
When other methods fail. Drill through the dentinoenamel junction of an **unanesthetized** tooth at **slow speed, no water**.
* **Pain:** vital; place **sedative cement** and look elsewhere.
* **No pain:** go on to the pulp chamber; if necrotic, endodontic treatment may continue without anesthesia."""),
        _sec("5. Viva Pearls & Must-Draw", """* **Cold tells if the pulp lives, heat tells if it is sick** *(TOM p72)*."""),
    ], [
        _cmp("Cold versus Heat Test (TOM p72-73)", "Point|Cold|Heat", "Agent|Ethyl chloride, ice|Burnisher, gutta percha", "Meaning|Pulp is vital|Abnormal response: treat the canal"),
        _cmp("Electric Test versus Test Cavity (TOM p72-73)", "Point|Electric|Cavity", "Damage|None|Tooth is cut", "When|Routine|Last resort"),
    ], "Tooth with electrode and toothpaste, cotton pellet, gutta percha and bur: four tests round one tooth.", [
        "Four types of pulp testing in the text?|Electric, thermal, anesthetic and test cavity [TOM p72-73]", "What does the electric tester stimulate?|Pulp nerves [TOM p72]", "Electrolyte used?|Toothpaste [TOM p72]", "What must the electrode not touch?|Restoration or gingiva [TOM p72]", "What completes the circuit?|The operator's hand on the patient's cheek [TOM p72]", "Words used by the patient?|Tingling or warmth [TOM p72]", "Response to cold means?|The pulp is vital [TOM p72]", "Abnormal response to heat?|Pulpal or periapical disorder needing endodontics [TOM p72]", "Two materials for more heat?|Hot burnisher and hot gutta percha [TOM p73]", "Common agent for cold?|Ethyl chloride on a cotton pellet [TOM p73]", "When is the anesthetic test used?|Only while the patient has pain and other tests fail [TOM p73]", "Which tooth is injected first?|The most posterior suspected tooth [TOM p73]", "Speed and coolant for test cavity?|Slow speed without water [TOM p73]", "What is placed if the test cavity hurts?|Sedative cement [TOM p73]"]),

    _topic("gingiva_examination", "Examination of Gingiva", _SHORT, [
        "Coral pink, firm, resilient, stippled (TOM p73).",
        "Earliest sign of periodontitis: deep red line at the free edge (TOM p73).",
        "Scurvy: spongy, swollen, bleeding (TOM p73).",
        "Lead: swollen gums and blue line (TOM p73).",
        "Periodontitis adds bone loss and pocket (TOM p73)."
    ], "Spongy bleeding gums are scurvy; bleeding without sponginess may be uremia (TOM p73).", [
        _lq([("L", "Describe normal gingiva and its examination."), ("S", "(a) Features of normal gingiva; (b) Cancrum oris; (c) Signs of gingivitis and periodontitis."), ("B", "(1) Color of gingiva; (2) Stippling; (3) Earliest sign of periodontitis; (4) Blue line; (5) Epulis.")],
            [("Size of gingiva", "It corresponds to the sum total of the bulk of cellular and intercellular elements and their vascular supply", "TOM p73"), ("Position of gingiva", "The level at which the gingival margin is placed on the tooth", "TOM p73")]),
        _sec("2. Normal Gingiva", """### Seven Features *(TOM p73)*

| Feature | Normal |
| :--- | :--- |
| **Color** | Coral pink; physiological melanin may be seen |
| **Size** | Bulk of cells, intercellular elements and vessels; change is common in disease |
| **Contour** | Depends on tooth shape and alignment, proximal contact, embrasures |
| **Shape** | Governed by proximal tooth surface and embrasures |
| **Consistency** | Firm and resilient, except the free margin |
| **Surface** | Orange peel, stippled |
| **Position** | Level of the margin on the tooth |"""),
        _sec("3. Changes in Disease", """### Findings *(TOM p73)*

| Disease | Sign |
| :--- | :--- |
| **Early periodontitis** | Deep red line along the free edge |
| **Gingivitis** | Bleeding on slight probing; red, spongy, swollen, edematous; acute or chronic, localized or generalized |
| **Periodontitis** | Inflammation of gingiva, bone, cementum, ligament: signs of gingivitis with **recession, bone loss, foul smell, pocket** |
| **Vincent stomatitis** | Inflammatory condition of the gingiva |
| **Cancrum oris** | Painful purple-red indurated papule on the alveolar margin near molar or premolar; ulcerates, exposes bone, spreads to cheek and lip |
| **Lead poisoning** | Swollen gums, dental abscess, blue line |
| **Scurvy** | Bleeding, swollen, spongy, tender |
| **Uremia** | Bleeds, not as spongy as scurvy |
| **Epulis** | Swelling of the alveolar margins |
| **Age** | Recession |"""),
        _sec("4. Viva Pearls & Must-Draw", """* **Pocket and bone loss turn gingivitis into periodontitis** *(TOM p73)*."""),
    ], [
        _cmp("Gingivitis versus Periodontitis (TOM p73)", "Point|Gingivitis|Periodontitis", "Tissue|Gingiva|Gingiva, bone, cementum, ligament", "Bone loss|No|Yes", "Pocket, foul smell|Not listed|Yes"),
        _cmp("Scurvy versus Uremia (TOM p73)", "Point|Scurvy|Uremia", "Bleeding|Yes|Yes", "Sponginess|Marked|Less"),
    ], "Three gingival strips: coral pink stippled, red swollen, and receded with a pocket and bone loss.", [
        "Normal color?|Coral pink [TOM p73]", "Normal pigment of gingiva?|Melanin [TOM p73]", "Normal consistency?|Firm and resilient, except the free margin [TOM p73]", "Normal surface?|Orange peel or stippled [TOM p73]", "What governs contour?|Tooth shape, alignment, contact and embrasures [TOM p73]", "Earliest sign of periodontitis?|Deep red line along the free edge [TOM p73]", "First lesion of cancrum oris?|Painful purple-red indurated papule [TOM p73]", "Where does it start?|Alveolar margin near molars or premolars [TOM p73]", "Blue line on the gum?|Lead poisoning [TOM p73]", "Gums in scurvy?|Swollen, spongy, tender and bleeding [TOM p73]", "First sign of gingivitis on probing?|Bleeding [TOM p73]", "What is epulis?|Swelling of the alveolar margins of the gums [TOM p73]"]),

    _topic("swelling_inspection", "Swelling: Inspection", _LONG, [
        "Site, color, contour, shape, size, surface, edge, skin, number (TOM p73-74).",
        "Say spherical, never circular (TOM p74).",
        "Smooth surface: mass from below the epithelium (TOM p74).",
        "Moves on swallowing: thyroid, thyroglossal cyst (TOM p74).",
        "Moves on tongue protrusion: thyroglossal cyst (TOM p74)."
    ], "A black punctum on a skin lump is a sebaceous cyst until proved otherwise (TOM p74).", [
        _lq([("L", "If patient is having swelling since 3 month, how will you proceed to diagnose the condition? (TB)"), ("S", "(a) Inspection of a swelling; (b) Surface of a swelling; (c) Movements of a neck swelling; (d) Color of oral swellings."), ("B", "(1) Black punctum; (2) Peau d'orange; (3) Transmitted pulsation; (4) Impulse on coughing; (5) Cauliflower surface.")]),
        _sec("2. Site and Color", """### Situation *(TOM p73)*
**Dermoid:** midline or lines of embryonic fusion. **Nasopalatine cyst:** maxillary anterior region.

### Color *(TOM p73-74)*

| Color | Reason |
| :--- | :--- |
| **Pink** | Normal: blood shows through semitransparent epithelium; whiter where keratin increases. The text calls masticatory mucosa light pink but gives lining areas (buccal, vestibule, floor) as examples, as printed |
| **White** | Many pathological changes |
| **Red** | Thin epithelium, more vessels, loss of collagen |
| **Red-purple** | Hemangioma |
| **Yellow** | Fat below the basement membrane: **Fordyce's granule** |
| **Brown, blue, black** | Melanin, hemosiderin, heavy metal; nevus, melanoma |"""),
        _sec("3. Shape and Surface", """### Shape and Size *(TOM p74)*
Contour differs from normal. Ovoid, pear, kidney shaped, **spherical** or irregular. Not "circular": the depth is unknown. Record vertical and horizontal size.

### Surface *(TOM p74)*
Normal mucosa is smooth and glistening, except rugae and attached gingiva.

| Surface | Lesions |
| :--- | :--- |
| **Smooth** (arises beneath epithelium) | Fibroma, osteoma, chondroma, hemangioma, intradermal and compound nevus, minor salivary tumor, cyst, retention phenomenon, lipoma, schwannoma, neuroblastoma, space abscess, bullous pemphigoid |
| **Ulcerated** | Malignant counterparts: smooth early, ulcerated after trauma |
| **Cauliflower** | Squamous cell carcinoma; many branches in papilloma |
| **Corrugated, papillomatous** (arises in epithelium) | Papilloma, verruca vulgaris, seborrheic keratosis, keratoacanthoma, verrucous carcinoma, exophytic growth |

**Edges:** clear or indistinct; sessile or pedunculated."""),
        _sec("4. Skin, Number and Movement", """### Skin Over It *(TOM p74)*

| Skin | Meaning |
| :--- | :--- |
| **Red, edematous** | Inflammation |
| **Tense, glossy, prominent veins** | Sarcoma with rapid growth |
| **Black punctum** | Sebaceous cyst |
| **Scar** | Operation, injury, suppuration |
| **Peau d'orange** | Small lymphatics blocked |

### Number and Movement *(TOM p74)*
* **Multiple:** neurofibromatosis. **Solitary:** lipoma, dermoid cyst.
* **Pulsation: expansible** from the arterial wall (aneurysm, vascular growth, carotid body tumor); **transmitted** from a nearby artery.
* **With respiration:** upper abdominal viscera.
* **Impulse on coughing:** continuous with abdominal, pleural, spinal or cranial cavity.
* **On swallowing:** thyroid, thyroglossal cyst, subhyoid bursitis, pre- and paratracheal nodes.
* **On tongue protrusion:** thyroglossal cyst.
* **Pressure effect:** axillary swelling with arm edema: nodes; wasting of distal limb: traumatic swelling; neck swelling: venous engorgement."""),
        _sec("5. Viva Pearls & Must-Draw", """* **Smooth from below, rough from the surface** *(TOM p74)*."""),
    ], [
        _cmp("Smooth versus Papillomatous Surface (TOM p74)", "Surface|Origin|Example", "Smooth|Beneath epithelium|Fibroma, lipoma, cyst", "Papillomatous|In epithelium|Papilloma, verrucous carcinoma"),
        _cmp("Expansible versus Transmitted Pulsation (TOM p74, p77)", "Type|Source|Fingers", "Expansible|Wall of artery|Raised and separated", "Transmitted|Nearby artery|Raised only"),
        _cmp("Thyroid versus Thyroglossal Cyst (TOM p74)", "Movement|Thyroid|Thyroglossal cyst", "Swallowing|Yes|Yes", "Tongue protrusion|No|Yes"),
    ], "Four swellings in section: smooth, ulcerated, cauliflower, papillomatous; neck with arrows for swallowing and tongue protrusion.", [
        "Common site of dermoid swelling?|Midline or lines of embryonic fusion [TOM p73]", "Why not call a swelling circular?|Its depth is unknown; say spherical [TOM p74]", "Yellow spot of the cheek?|Fordyce's granule [TOM p74]", "Smooth surface means the mass arises where?|Beneath the epithelium [TOM p74]", "Cauliflower surface?|Squamous cell carcinoma [TOM p74]", "Two corrugated lesions?|Papilloma and verruca vulgaris [TOM p74]", "Black punctum?|Sebaceous cyst [TOM p74]", "Cause of peau d'orange?|Blocked small lymphatics of the skin [TOM p74]", "Tense glossy skin with veins?|Rapidly growing sarcoma [TOM p74]", "Multiple swellings?|Neurofibromatosis [TOM p74]", "Impulse on coughing means?|Continuity with a body cavity [TOM p74]", "Neck swelling moving with tongue protrusion?|Thyroglossal cyst [TOM p74]", "Axillary swelling with arm edema?|Lymph nodes [TOM p74]"]),

    _topic("swelling_palpation_aspiration", "Swelling: Palpation, Special Tests and Aspiration", _LONG, [
        "Temperature with the back of the hand (TOM p74).",
        "Soft, cheesy, rubbery, firm, bony hard (TOM p75).",
        "Fluctuation in two planes at right angles (TOM p75).",
        "Paget's test: small cyst softer at the center (TOM p75).",
        "Aspirate every fluid mass before surgery (TOM p77)."
    ], "Aspiration may save you from opening an innocent looking lump that is a dangerous vascular tumor (TOM p77).", [
        _lq([("L", "Describe palpation of a swelling and the special tests."), ("S", "(a) Paget test (TB); (b) Translucent test (TB); (c) Fluctuation; (d) Aspiration; (e) Compressibility and reducibility."), ("B", "(1) Rubbery consistency; (2) Fluid thrill; (3) Expansile pulsation; (4) Straw colored fluid; (5) Sulfur granules.")]),
        _sec("2. Basic Palpation", """### Points *(TOM p74-75)*
* **Temperature:** dorsal aspect of the hand, compared with the other side. Raised in inflammation, superficial aneurysm, arteriovenous shunt, large recent hematoma.
* **Tenderness:** inflammatory tender; neoplastic not.
* **Size, shape, extent:** depth, and poorly, moderately or well-defined.
* **Surface** (palmar surface of fingers): smooth cyst, lobular lipoma, nodular matted nodes, irregular rough carcinoma.
* **Edge** (finger tip): benign **smooth**; malignant **irregular**, ill-defined as it infiltrates; acute inflammation indistinct. A border cannot be felt if both tissues have the same consistency. Fibrosis from the reaction round a tumor blurs the border."""),
        _sec("3. Consistency", """### Terms *(TOM p75)*

| Term | Meaning |
| :--- | :--- |
| **Soft** | Easily compressible |
| **Cheesy** | Finer, granular, no rebound |
| **Rubbery** | Firm, compresses slightly, rebounds at once |
| **Firm** | Not readily compressed |
| **Bony hard** | |

**Modified by:** thick muscle or fibrous cover, a dense capsule, depth.

### Tables 4.10 and 4.11 *(TOM p75-76)*

| Grade | Normal | Pathological |
| :--- | :--- | :--- |
| **Soft** | Fat, fascia, veins, loose and glandular connective tissue, minor and sublingual glands | Cyst, Warthin's tumor, papillary cystic adenoma, vascular tumor, varicosity, cystic hygroma, fatty tumor, myxoma, plexiform neuroblastoma, inflammatory hyperplasia, emphysema, mucocele, ranula |
| **Cheesy** | Brain | Sebaceous, dermoid, epidermoid cyst; tubercular node |
| **Rubbery** | Skin, relaxed muscle, encapsulated gland, arteries, liver | Cyst under tension, **lymphoma**, myxoma, myoblastoma, aneurysm, pyogenic space infection, edematous tissue (printed edentulous), early hematoma |
| **Firm** | Fibrous tissue, tensed and large muscle, cartilage | Infection, benign and malignant soft tissue tumor, osteosarcoma, chondrosarcoma, metastatic carcinoma, infected parotid, submaxillary gland or node |
| **Bony hard** | Bone, enamel, dentin, cementum, cartilage | Osteoma, exostosis, osteogenic sarcoma, chondroma, chondrosarcoma |"""),
        _sec("4. Special Tests", """### Fluid *(TOM p75-76)*

| Test | Method | Meaning |
| :--- | :--- | :--- |
| **Fluctuation** | One finger of each hand, far apart; press one pole, the other finger rises. Repeat in **two planes at right angles** | Liquid or gas |
| **Paget's test** | Very small swelling: press the center | **Softer center:** fluid. **Firmer center:** solid |
| **Fluid thrill** | Tap one pole; wave felt at the other. Small swelling: three fingers, tap the middle | Fluid |
| **Translucency** | Dark room or a **roll of paper** on one side; torch on the opposite **side**, not on top | Clear fluid: water, serum, lymph, plasma |

### Contents and Vessels *(TOM p76-77)*

| Test | Finding |
| :--- | :--- |
| **Impulse on coughing** | Felt by the grasping hand: opens to a cavity |
| **Reducibility** | Disappears; returns only with cough or gravity: hernia, varicocele, meningocele |
| **Compressibility** | Shrinks, not fully; returns at once: hemangioma |
| **Pulsatility** | Fingers raised and separated: **expansile**. Raised only: **transmitted** |

### Fixity *(TOM p77)*
* **To skin:** pinch the skin, or move it over the swelling. **Sebaceous cyst:** bound to skin, free below. **Freely movable:** benign, encapsulated.
* **Fixed:** old inflammation with fibrosis; malignancy invading from skin or from the deep.
* **Neck:** moves on swallowing: attached to hyoid, larynx, trachea, thyroid, parathyroid. Rises on tongue protrusion: thyroglossal duct cyst.
* **To deep tissue:** subcutaneous tumor free of contracted muscle; muscle tumor moves when it is relaxed; **bone swelling is always fixed**."""),
        _sec("5. Aspiration and Other Examination", """### Aspirate *(TOM p77)*

| Fluid | Lesion |
| :--- | :--- |
| **Straw colored, shiny cholesterol crystals** | Odontogenic, fissural cysts |
| **Thick yellowish white, granular** | Epidermoid cyst, keratocyst |
| **Yellowish cheesy, thickest** | Dermoid cyst |
| **Sebum** | Sebaceous cyst |
| **Dark amber** | Thyroglossal duct cyst |
| **Colorless, cloudy, frothy lymph** | Hygroma, lymphoma (as printed) |
| **Blue blood** | Early hematoma, hemangioma, varicosity |
| **Bright red blood** | Aneurysm, arteriovenous fistula |
| **Pus** | Painful warm fluctuant swelling |
| **Pus with yellow sulfur granules** | Actinomycosis |
| **Sticky clear viscous** | Retention phenomenon |

Done before surgery.

### Less Often Done *(TOM p77)*
* **Percussion:** resonant over hernia; tenderness in Brodie's abscess; hydatid thrill.
* **Auscultation:** bruit or murmur over pulsatile swelling.
* **Measurement** at intervals; wasting distally. **Nearby joint** movement.
* **Pressure effect:** nerve palsy, weak distal pulse, bone erosion (aneurysm, dermoid cyst of skull)."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Reducible goes and stays; compressible goes and returns** *(TOM p76)*."""),
    ], [
        _cmp("Reducible versus Compressible (TOM p76)", "Point|Reducible|Compressible", "On pressure|Disappears fully|Shrinks", "On release|Needs cough or gravity|Returns at once", "Example|Hernia|Hemangioma"),
        _cmp("Paget's Test: Cystic versus Solid (TOM p75)", "Swelling|Center", "Fluid|Softer than edge", "Solid|Firmer than edge"),
        _cmp("Keratocyst versus Dermoid Aspirate (TOM p77)", "Cyst|Fluid", "Keratocyst|Yellowish white, granular keratin", "Dermoid|Thick yellowish cheesy"),
    ], "Four small sketches: two finger fluctuation, Paget's center press, torch and paper roll, tapping wave.", [
        "Part of the hand for temperature?|Dorsal aspect [TOM p74]", "Three non-inflammatory causes of warmth?|Superficial aneurysm, arteriovenous shunt and large recent hematoma [TOM p74]", "Consistency of lymphoma?|Rubbery [TOM p76]", "Consistency of a tubercular node?|Cheesy [TOM p76]", "In how many planes is fluctuation tested?|Two, at right angles [TOM p75]", "When is Paget's test used?|In a very small swelling [TOM p75]", "Softer center in Paget's test?|Fluid [TOM p75]", "Which fluids are translucent?|Water, serum, lymph and plasma [TOM p75]", "Where is the torch held?|On one side, not on top [TOM p75-76]", "Reducible swelling: example?|Hernia, varicocele or meningocele [TOM p76]", "Compressible swelling: example?|Hemangioma [TOM p76]", "Fingers raised and separated?|Expansile pulsation [TOM p77]", "Straw colored fluid with shiny particles?|Odontogenic or fissural cyst [TOM p77]", "Aspirate of a keratocyst?|Thick yellowish white granular [TOM p77]", "Aspirate of thyroglossal duct cyst?|Dark amber [TOM p77]", "Sulfur granules?|Actinomycosis [TOM p77]", "Lump bound to skin but free below?|Sebaceous cyst [TOM p77]"]),

    _topic("ulcer_examination", "Examination of Ulcer", _LONG, [
        "Ulcer: break in continuity of skin and epithelium (TOM p77).",
        "Edges: undermined, punched out, sloping, beaded, rolled (TOM p77-78).",
        "Floor is seen, base is felt (TOM p79).",
        "Wash leather slough: gumma (TOM p78).",
        "Neoplastic ulcers are never tender (TOM p79)."
    ], "Rolled edge, hard base, bleeding on touch and no pain: biopsy today (signs TOM p78-79).", [
        _lq([("L", "Discuss in detail examination of ulcer. (TB)"), ("S", "(a) Edges of an ulcer; (b) Floor and base of ulcer; (c) Discharge from an ulcer; (d) Healing ulcer."), ("B", "(1) Undermined edge; (2) Rodent ulcer; (3) Punched out edge; (4) Wash leather slough; (5) Everted edge.")],
            [("Ulcer", "An ulcer is a break in continuity of the skin and epithelium.", "TOM p77")]),
        _sec("2. Size, Number, Position", """### Inspection *(TOM p77)*
Press **sterile gauze** on the ulcer to record size and shape. Bigger ulcers take longer to heal.

| Ulcer | Shape |
| :--- | :--- |
| **Tuberculous** | Oval; joined ones have an irregular crescentic border |
| **Syphilitic** | Circular or semilunar; joined ones **serpiginous** |
| **Carcinomatous** | Irregular |

* **More than one:** tuberculous, gummatous, varicose, soft chancre.
* **Rodent ulcer:** upper face, above the line from angle of mouth to ear lobule, often near the **inner canthus**.
* **Malignant ulcer:** lips, tongue, breast, penis."""),
        _sec("3. Edges", """### Types *(TOM p77-78)*

| Edge | Ulcer | Reason |
| :--- | :--- | :--- |
| **Undermined** | **Tuberculosis** | Spreads in subcutaneous tissue faster than in skin; overhang thin, friable, reddish blue |
| **Punched out** | **Gumma**, deep trophic ulcer | Drops at a right angle; activity limited to the ulcer |
| **Sloping** | **Healing** traumatic or venous ulcer | Reddish purple, new healthy epithelium |
| **Raised, pearly white, beaded** | **Rodent ulcer** | Invasive cellular disease, necrotic center |
| **Rolled (everted)** | **Squamous cell carcinoma**, ulcerated adenocarcinoma | Fast growth heaps up and spills over |

**Spreading:** inflamed, edematous edge. **Healing:** from center outward **red** granulation, **blue** zone (thin epithelium), **white** zone (scar)."""),
        _sec("4. Floor, Discharge, Surroundings", """### Floor: the Exposed Surface *(TOM p78)*
* **Red granulation:** healthy, healing. **Pale, smooth** granulation: healing (as printed).
* **Wash leather slough:** pathognomonic of **gumma**.
* **Black mass:** malignant melanoma.

### Discharge *(TOM p79)*
Scanty serous: healing. Purulent: spreading, inflamed. Serosanguineous: tuberculous or malignant.

### Surrounding Area *(TOM p79)*
Glossy, red, edematous: acute inflammation. Eczematous, pigmented: varicose. Scar or wrinkling: old tuberculosis."""),
        _sec("5. Palpation", """### Points *(TOM p79)*
* **Tenderness:** acute exquisitely; chronic slightly; **neoplastic never**.
* **Edge:** marked induration in carcinoma.
* **Base:** that on which the ulcer rests; pick it up between **thumb and index finger**. Marked induration: squamous cell carcinoma, **hunterian chancre**.
* **Depth** in millimeters.
* **Bleeding on touch:** malignant.
* **Deep relation:** gumma fixed to bone below; malignancy fixed by infiltration."""),
        _sec("6. Viva Pearls & Must-Draw", """* **TB undermines, gumma punches, healing slopes, rodent beads, carcinoma rolls** *(TOM p77-78)*."""),
    ], [
        _cmp("Floor versus Base (TOM p79)", "Point|Floor|Base", "Is|Exposed surface|Tissue on which it rests", "Examined by|Eye|Finger"),
        _cmp("Tuberculous, Gummatous and Carcinomatous Ulcer (TOM p77-79)", "Point|Tuberculous|Gummatous|Carcinomatous", "Edge|Undermined|Punched out|Rolled", "Shape|Oval|Circular|Irregular", "Floor or discharge|Serosanguineous|Wash leather slough|Bleeds on touch"),
    ], "Five edges in section: undermined, punched out, sloping, beaded, rolled; with floor and base labelled.", [
        "Define ulcer?|A break in continuity of the skin and epithelium [TOM p77]", "How is the size recorded exactly?|By pressing sterile gauze on it [TOM p77]", "Undermined edge?|Tuberculosis [TOM p77]", "Punched out edge?|Gummatous or deep trophic ulcer [TOM p78]", "Sloping edge?|Healing ulcer [TOM p78]", "Beaded pearly edge?|Rodent ulcer [TOM p78]", "Rolled edge?|Squamous cell carcinoma [TOM p78]", "Usual site of rodent ulcer?|Upper face near the inner canthus [TOM p77]", "Wash leather slough?|Gummatous ulcer [TOM p78]", "Black floor?|Malignant melanoma [TOM p78]", "Three zones of a healing edge?|Red, blue and white [TOM p77]", "Difference of floor and base?|Floor is seen, base is felt [TOM p79]", "Are neoplastic ulcers tender?|Never [TOM p79]", "Two ulcers with an indurated base?|Squamous cell carcinoma and hunterian chancre [TOM p79]", "Shape of joined syphilitic ulcers?|Serpiginous [TOM p77]"]),

    _topic("sinus_fistula_examination", "Examination of Sinus and Fistula", _SHORT, [
        "Sinus: blind track; fistula joins two epithelial surfaces (TOM p79).",
        "Multiple sinuses: actinomycosis (TOM p79).",
        "Preauricular sinus: root of helix or tragus (TOM p79).",
        "Branchial fistula: lower third of neck (TOM p79).",
        "Gutta percha point and radiograph show the depth (TOM p79)."
    ], "A single sinus over an irregular lower jaw is osteomyelitis; many with yellow granules is actinomycosis (TOM p79).", [
        _lq([("L", "Describe the examination of a sinus or fistula."), ("S", "(a) Sinus and fistula; (b) Tracing a sinus with gutta percha; (c) Preauricular sinus and branchial fistula."), ("B", "(1) Define sinus; (2) Define fistula; (3) Sprouting granulation; (4) Tuberculous sinus; (5) Discharge of actinomycosis.")],
            [("Sinus", "A sinus is a blind track leading from the surface down to the tissue.", "TOM p79"), ("Fistula", "Fistula is communicating tract between two epithelial surfaces.", "TOM p79")]),
        _sec("2. Inspection", """### Points *(TOM p79)*
Both are lined by **granulation tissue**, which may later become epithelialized.

| Point | Finding |
| :--- | :--- |
| **Number** | Mostly single; **multiple** in actinomycosis; ulcerative colitis may give multiple fistulae |
| **Preauricular sinus** | Failure of fusion of ear tubercles; root of helix or tragus; runs up and back |
| **Branchial fistula** | Failure of fusion of second arch with the fifth; lower third of neck in front of sternocleidomastoid |
| **Osteomyelitis** | Single sinus over an irregular lower jaw |
| **Opening** | **Sprouting granulation:** foreign body below. **Wide, thin blue undermined margin:** tuberculosis |
| **Discharge** | Pus in osteomyelitis; **sulfur granules** in actinomycosis |
| **Surrounding skin** | Scar: chronic osteomyelitis or healed tuberculosis; dermatitis and pigmentation: Crohn's disease |"""),
        _sec("3. Palpation and Tracing", """### Points *(TOM p79)*
* **Tenderness:** inflammatory source. **Wall:** thick in chronic sinus (fibrosis).
* **Mobility:** osteomyelitis sinus is **fixed to bone**, which is irregular, thick, tender.
* **Lump nearby:** tuberculous lymphadenitis.
* **Probe:** direction, depth, foreign body, link with a hollow viscus, fresh discharge on withdrawal.
* **Depth:** insert a radiopaque **gutta percha point** and take a radiograph."""),
        _sec("4. Viva Pearls & Must-Draw", """* **One end: sinus. Two ends: fistula** *(TOM p79)*."""),
    ], [
        _cmp("Sinus versus Fistula (TOM p79)", "Point|Sinus|Fistula", "Ends|One, blind|Two epithelial surfaces", "Example|Osteomyelitis sinus|Branchial fistula"),
        _cmp("Osteomyelitis versus Actinomycosis (TOM p79)", "Point|Osteomyelitis|Actinomycosis", "Number|Single|Multiple", "Discharge|Pus|Sulfur granules"),
    ], "Blind track and through track in section; jaw with a gutta percha point leading to the apex.", [
        "Define sinus?|A blind track from the surface to the tissue [TOM p79]", "Define fistula?|A tract between two epithelial surfaces [TOM p79]", "Lining of both?|Granulation tissue [TOM p79]", "Disease with multiple sinuses?|Actinomycosis [TOM p79]", "Site of preauricular sinus?|Root of helix or tragus [TOM p79]", "Site of branchial fistula?|Lower third of neck in front of sternocleidomastoid [TOM p79]", "Single sinus over the lower jaw?|Osteomyelitis [TOM p79]", "Sprouting granulation at the mouth of a sinus?|Foreign body below [TOM p79]", "Margins of a tuberculous sinus?|Thin, blue and undermined [TOM p79]", "Sulfur granules?|Actinomycosis [TOM p79]", "Why is a chronic sinus thick walled?|Fibrosis [TOM p79]", "How is depth found?|Gutta percha point and radiograph [TOM p79]", "Dermatitis round a fistula?|Crohn's disease [TOM p79]"]),

    _topic("cranial_nerve_examination", "Examination of Cranial Nerves", _LONG, [
        "Tested in order from I to XII (TOM p79).",
        "V: clench, resist, jaw jerk, von Frey hairs (TOM p80).",
        "VII: wrinkle, close eyes, whistle; lemon juice (TOM p80).",
        "IX: no accurate test; X: say ah, gag reflex (TOM p80).",
        "XII: tongue deviates (TOM p80)."
    ], "Smell must be tested with coffee or lemon, not an irritant: irritants reach the trigeminal nerve (TOM p80).", [
        _lq([("L", "Describe examination of the cranial nerves of dental importance."), ("S", "(a) Examination of trigeminal nerve; (b) Examination of facial nerve; (c) Examination of vagus and hypoglossal nerves."), ("B", "(1) von Frey hairs; (2) Jaw jerk; (3) Chorda tympani test; (4) Gag reflex; (5) Olfactory nerve test.")]),
        _sec("2. Smell and Sight", """### Olfactory (I) *(TOM p79-80)*
Close one nostril; patient sniffs strongly at **coffee or lemon extract**; repeat on the other side. Valid only if the airway is patent and the substance does not merely irritate the mucosa.

### Optic (II) *(TOM p80)*
Visual acuity and fields: **wall chart**, or print of various sizes at various distances; **ophthalmoscope** for the fundus."""),
        _sec("3. Trigeminal (V)", """### Motor *(TOM p80)*
* **Clench:** feel force and bulk of masseter and temporalis on both sides. Lateral jaw movement against a finger tests the **pterygoids**.
* **Resistance:** thumb on the molar table (as printed), fingers on body and ramus; patient moves jaw forward, sideways, upward; head steadied.
* **Jaw jerk:** index finger above the mental eminence pressed down and back, struck lightly with a **percussion hammer**. Abnormal: weakness or fault of the proprioceptive reflex arc.

### Sensory *(TOM p80)*
**Graded von Frey hairs** (fibers calibrated by the force that bends them), **esthesiometer** with pistol grip, calibrated thermal device."""),
        _sec("4. Facial (VII)", """### Tests *(TOM p80)*
* **Motor:** wrinkle forehead, frown, close eyelids tightly, open and retract the mouth, blow out cheeks, pucker lips, screw up nose, whistle, speak.
* **Taste and saliva:** gustosalivary reflex. If **chorda tympani** is affected, saliva does not increase after **lemon juice or citric acid** on that side."""),
        _sec("5. IX, X and XII", """### Last Nerves *(TOM p80)*

| Nerve | Supply | Test |
| :--- | :--- | :--- |
| **Glossopharyngeal IX** | Taste and sensation of posterior tongue, sensation of pharynx and soft palate, motor to stylopharyngeus | **No accurate test**: motor role is minor |
| **Vagus X** | Chief motor nerve of pharynx and larynx; sensory to pharynx and fauces | **"Ah":** symmetrical rise of soft palate, uvula shortens. **Gag reflex** on touching the posterior pharynx |
| **Hypoglossal XII** | Motor to tongue | Deviation on protrusion, atrophy, push against each cheek, tongue jerk |

The chapter gives no separate test for III, IV, VI, VIII and XI."""),
        _sec("6. Viva Pearls & Must-Draw", """* **V chews, VII smiles, X lifts the palate, XII moves the tongue** (memory aid; tests *(TOM p80)*)."""),
    ], [
        _cmp("Trigeminal versus Facial (TOM p80)", "Point|V|VII", "Motor|Muscles of mastication|Muscles of expression", "Test|Clench, jaw jerk|Wrinkle, whistle, close eyes", "Other|Sensation of face and mouth|Taste, saliva"),
        _cmp("Vagus versus Hypoglossal (TOM p80)", "Nerve|Ask|Look", "X|Say ah|Soft palate rises evenly", "XII|Put out the tongue|Deviation, wasting"),
    ], "Face with six test points: nostril, eye chart, clenched masseter, wrinkled forehead, open mouth with palate, tongue deviating.", [
        "Order of examination?|I to XII [TOM p79]", "Two substances for smell?|Coffee and lemon extract [TOM p79]", "Two conditions for a valid smell test?|Patent airway and no chemical irritation [TOM p80]", "How is optic acuity tested?|Wall chart or print at various distances [TOM p80]", "Motor test of V?|Clench and palpate masseter and temporalis [TOM p80]", "Test for pterygoids?|Lateral jaw movement against a finger [TOM p80]", "What are von Frey hairs?|Fibers graded by the force needed to bend them [TOM p80]", "Where is the jaw jerk struck?|On a finger above the mental eminence [TOM p80]", "Three motor tests of VII?|Wrinkle forehead, close eyes and whistle [TOM p80]", "Test of chorda tympani?|Lemon juice should raise salivary flow [TOM p80]", "Why can IX not be tested accurately?|Its motor role in the palate is minor [TOM p80]", "What moves when the patient says ah?|The soft palate rises symmetrically [TOM p80]", "Sign of XII palsy?|Deviation of the tongue on protrusion [TOM p80]"]),

    _topic("diagnosis_asa_prescription", "Establishing the Diagnosis, ASA Classification, Prescription and Case Format", _LONG, [
        "Provisional, investigate, final (TOM p81).",
        "ASA PS1 to PS6 (TOM p82).",
        "PS2: consult first; PS4: emergency care only (TOM p82).",
        "Prescription: super, in, sub, transcription (TOM p82).",
        "Write numbers in words; never presign (TOM p82)."
    ], "Finish the whole antibiotic course, even when feeling better: say it aloud to every patient (TOM p82).", [
        _lq([("L", "Discuss medical risk assessment with ASA classification."), ("S", "(a) Parts of a prescription; (b) Guidelines for prescription writing; (c) Provisional and final diagnosis; (d) Case history format."), ("B", "(1) ASA PS3; (2) BDS and TDS; (3) SOS; (4) Superscription; (5) Transcription.")]),
        _sec("2. Provisional to Final", """### Provisional Diagnosis *(TOM p81)*
From all records and clinical findings, keeping the **differential diagnosis** in mind. List every item that shows an abnormality or suggests a significant health problem.

### Investigations *(TOM p81)*
Radiological, hematological, urine, biochemical, histopathological, microbiological; special ones such as sialography and MRI. Example: proximal caries is confirmed by a radiograph and graded incipient, moderate, advanced, severe.

### Final Diagnosis *(TOM p81)*
Critical evaluation of history, examination, radiology and laboratory results. **Primary complaint first**, then concurrent problems; old conditions as "history" or "previously diagnosed". If none is definite: idiopathic, unexplained, functional or symptomatic. **Inform the patient.**"""),
        _sec("3. ASA Physical Status (Table 4.12)", """### Six Levels *(TOM p82)*

| Level | Patient | Examples | Dental significance |
| :--- | :--- | :--- | :--- |
| **PS1** | Normal healthy | No disturbance; not very young or very old; good exercise tolerance | Routine treatment |
| **PS2** | Mild systemic disease | No limitation; one controlled disease: hypertension or diabetes without systemic effects; smoker without COPD; mild obesity; pregnancy | **Medical consultation** first; routine treatment |
| **PS3** | Severe systemic disease | Some limitation; controlled CHF, stable angina, old heart attack, poorly controlled hypertension, morbid obesity, chronic renal failure, intermittent bronchospasm | "Treatment medication is required" (as printed) |
| **PS4** | Severe disease, constant threat to life | Unstable angina, symptomatic COPD or CHF, hepatorenal failure | **Emergency** dental treatment |
| **PS5** | Moribund | Not expected to live over **24 hours** without surgery; multiorgan failure, sepsis, uncontrolled coagulopathy | Not advisable |
| **PS6** | Brain-dead | Organ donor | |

**Risk assessment** finds the need for consultation and deviations from health that affect dental care. The plan depends on the clinician and facilities *(TOM p81)*."""),
        _sec("4. Prescription", """### Abbreviations *(TOM p81-82)*

| Short | Printed Latin | Meaning (extra) |
| :--- | :--- | :--- |
| **OD** | Omni die | Once daily |
| **BID, BDS** | Bis in die; bis in die summendus | Twice daily |
| **TID, TDS** | Ter in die; ter die sumendum | Three times daily |
| **QID, QDS** | Quater in die; quater die sumendum | Four times daily |
| **SOS** | Si opus sit | When required (book) |
| **HS** | Hora somni | At bedtime |
| **Rx** | "Take though" (thou) | Take |

### Parts *(TOM p82)*

| Part | Content |
| :--- | :--- |
| **Superscription** | Dentist's name, address, telephone; patient's name, address, age; date |
| **Inscription** | Drug (generic, proprietary or both) and dosage |
| **Subscription** | Directions to the **pharmacist**: quantity, refills, label |
| **Transcription** | Instructions to the **patient** on the label |
| **Signature and degree** | Required by law only for certain controlled substances (schedule II), as printed |

### Guidelines *(TOM p82)*
1. Full history of drugs, prescribed and over the counter.
2. A separate blank for each drug; no printed trade names.
3. **Never presign;** store pads securely.
4. Write numbers **in words**.
5. Enough drug at right intervals for a therapeutic level.
6. Keep a record.
7. Specific label; explain verbally; stress completing the course.
8. Explain side effects and alcohol; ask to call if they occur.
9. Consider cost.

### Surgical Record *(TOM p82)*
Type of anesthesia and agent, anesthetist, surgeon, closure, drainage. **Follow up** from discharge till normal active life."""),
        _sec("5. Case History Format", """### Heads *(TOM p83-84)*
1. **Personal:** name, age, sex, case number, occupation, religion, address, date.
2. **Chief complaint; present illness; past illness; medical; dental.**
3. **Personal history:** marital and educational status, oral hygiene, other habits. **Family history.**
4. **General examination:** attitude, build, gait; temperature, pulse, respiration, blood pressure; pallor, icterus, clubbing, cyanosis.
5. **Extraoral:** symmetry, lip seal, TMJ, lymph nodes, ear, nose.
6. **Hard tissue:** teeth present, arch irregularity, caries, fracture, tenderness, wasting disease, discoloration, calculus, stains, facets, mobility, furcation.
7. **Soft tissue:** tongue (size, dorsum, ventral surface, margin, frenum, papillae); cheek; lips (color, vermilion, commissures, ulcer); hard and soft palate (discoloration, papillary hyperplasia, swelling, ulcer, burns); floor of mouth; gingiva (color, contour, consistency, texture, position, size, bleeding, exudate, frenal attachment).
8. **Provisional diagnosis, investigation, final diagnosis.**
9. **Treatment plan:** medical or emergency phase, planned treatment."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Super: who. In: what. Sub: to the chemist. Trans: to the patient** *(TOM p82)*."""),
    ], [
        _cmp("ASA PS2 versus PS3 versus PS4 (TOM p82)", "Level|Limitation|Example", "PS2|None|Controlled diabetes", "PS3|Some|Stable angina", "PS4|Threat to life|Unstable angina"),
        _cmp("Subscription versus Transcription (TOM p82)", "Part|Addressed to", "Subscription|Pharmacist", "Transcription|Patient"),
    ], "Sample prescription with its five parts labelled; ladder of ASA 1 to 6 from green to black.", [
        "Order of diagnosis?|Provisional, investigations, final [TOM p81]", "Which problem is named first in the final diagnosis?|The primary complaint [TOM p81]", "Terms used when no diagnosis is definite?|Idiopathic, unexplained, functional and symptomatic [TOM p81]", "ASA PS1?|Normal healthy patient [TOM p82]", "ASA class of a pregnant patient?|PS2 [TOM p82]", "ASA class of stable angina?|PS3 [TOM p82]", "ASA class of unstable angina?|PS4 [TOM p82]", "Dental care in PS4?|Emergency treatment only [TOM p82]", "PS5?|Moribund, not expected to survive 24 hours without surgery [TOM p82]", "PS6?|Brain-dead organ donor [TOM p82]", "HS on a prescription?|Hora somni, at bedtime [TOM p82]", "Inscription contains?|Drug and dosage [TOM p82]", "Subscription is for whom?|The pharmacist [TOM p82]", "Transcription is for whom?|The patient [TOM p82]", "Why write numbers in words?|So that the prescription cannot be altered [TOM p82]", "Two rules for prescription pads?|Never presign and store securely [TOM p82]"]),
]
