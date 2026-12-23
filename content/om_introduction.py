# -*- coding: utf-8 -*-
"""
TOM Reference Chapter 1 (Oral Diseases: An Introduction, PDF p28-29).
Every fact carries its PDF page. The chapter has no questions of its own.

Topics
 1. Oral Medicine: Definitions, History, Goals and Objectives
 2. Scope of Oral Medicine, the Medically Compromised Patient and Hospital Dentistry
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
_BOOK = "### Likely Questions (The Textbook's Own Questions, TOM p935, Marked TB; Others Predicted)"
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
        "id": "om_m01_" + tid, "title": title, "badge": badge, "category": _CAT,
        "reading_time": f"{max(5, round(words / 90))} min read",
        "key_points": points, "clinical_pearl": pearl, "sections": sections,
        "comparisons": comparisons, "must_draw": must_draw, "viva_questions": _vq(*viva),
    }


_LONG, _SHORT = "15-Mark Essay Model", "Short Essay Model"

CHAPTERS = [

    _topic("definition_history_goals", "Oral Medicine: Definitions, History, Goals and Objectives", _SHORT, [
        "Stomatology: structure, function and disease of the oral cavity (TOM p28).",
        "Diagnosis: a process of evaluation and the opinion that results (TOM p28).",
        "1926: William Gies asks for oral medicine in the curriculum (TOM p28).",
        "1933: definition accepted; 1945: American Academy formed (TOM p28).",
        "Goal: education, research and service (TOM p28)."
    ], "Oral medicine treats the patient without the knife: diagnosis, medical care and the medically compromised (TOM p28).", [
        _lq([("L", "Define oral medicine. Describe its history, goals and objectives."), ("S", "(a) Definition of oral medicine; (b) Goals and objectives of oral medicine; (c) History of oral medicine."), ("B", "(1) Define stomatology; (2) Define diagnosis; (3) Define oral diagnosis; (4) Who was William Gies; (5) When was the American Academy of Oral Medicine formed.")],
            [("Stomatology", "Stomatology is the science of structure, function, and disease of the oral cavity.", "TOM p28"),
             ("Diagnosis", "Diagnosis is the process of evaluating patient's health as well as the resulting opinions formulated by the clinician.", "TOM p28"),
             ("Oral diagnosis", "Oral diagnosis is the art of using scientific knowledge to identify oral disease processes and to distinguish one disease from another.", "TOM p28"),
             ("Oral medicine (accepted in 1933)", "Oral medicine is that area of special competence in dentistry concerned with diseases involving the oral and paraoral structures. It includes the principles of medicine that relate to the mouth as well as research in biological, pathological, and clinical spheres. Oral medicine also includes the diagnosis and medical management of diseases specific to the orofacial tissues and oral manifestations of systemic diseases. It further includes the management of behavioral disorders, the oral and dental treatment of medically compromised patients", "TOM p28"),
             ("Oral medicine (second definition)", "diagnosis and treatment of oral lesions as well as non-surgical management of temporomandibular joint disorders and facial pain and dental treatment for medically compromised patients in an outpatient sitting, or in an inpatient sitting under general anesthesia, including specialty care in periodontics and endodontic", "TOM p28")]),
        _sec("2. Study Methods and Aim", """### Aim of Dental Education *(TOM p28)*
To see how well it prepares practitioners to serve patients. A good practitioner needs a thorough understanding of the **basic sciences** related to dentistry.

### Study Methods of Stomatology *(TOM p28)*
1. Examination of related **histories**.
2. Evaluation of clinical **signs and symptoms**.
3. **Biochemical, microscopic and radiological** procedures, to establish a diagnosis and a plan of therapeutic management."""),
        _sec("3. History", """### Dates and Names *(TOM p28)*

| Year | Event |
| :--- | :--- |
| **1926** | **William Gies**, Columbia University, recommended that oral medicine topics be covered in the dental curriculum |
| **1933** | Definition of oral medicine accepted by the international association of oral medicine |
| **1945** | **American Academy of Oral Medicine** formed |
| **1989** | WHO study "trends in oral healthcare, a global perspective": a greater role is required of oral medicine professionals in future |

The text gives the 1933 definition after the 1945 academy; both dates are as printed."""),
        _sec("4. Goal and Objectives", """### Goal *(TOM p28)*
To provide **education, research and service** for healthcare professionals and the public.

| Objective | Meaning |
| :--- | :--- |
| **Education** | Predoctoral, postdoctoral and continuing education training for the healthcare professional |
| **Research** | Activities in the field of biology as related to oral disease |
| **Service** | To society and healthcare professionals; training the professional to provide current and future patient care |

Changing trends in epidemiology suggest that oral medicine professionals will come across and must diagnose **various different oral diseases** in future."""),
        _sec("5. Viva Pearls & Must-Draw", """* **Gies 1926, definition 1933, Academy 1945, WHO study 1989** *(TOM p28)*.
* **Goal in three words:** education, research, service *(TOM p28)*."""),
    ], [
        _cmp("Stomatology, Diagnosis and Oral Diagnosis (TOM p28)", "Term|What it is|Key word", "Stomatology|Study of structure, function and disease of the oral cavity|Science", "Diagnosis|Evaluating the patient's health and the opinion formed|Process", "Oral diagnosis|Identifying oral disease and telling one from another|Art"),
        _cmp("The Two Definitions of Oral Medicine (TOM p28)", "Point|1933 definition|Second definition", "Starts with|Area of special competence in dentistry|Diagnosis and treatment of oral lesions", "TMJ and facial pain|Not named|Non-surgical management named", "Behavioral disorders|Named|Not named", "Setting|Not stated|Outpatient, or inpatient under general anesthesia"),
    ], "Time line 1926, 1933, 1945, 1989 above a triangle marked education, research, service.", [
        "Define stomatology?|The science of structure, function and disease of the oral cavity [TOM p28]", "Diagnosis is a process or an opinion?|Both: the process of evaluating health and the resulting opinions [TOM p28]", "Oral diagnosis is the art of what?|Using scientific knowledge to identify oral disease and distinguish one from another [TOM p28]", "Who first asked for oral medicine in the curriculum?|William Gies of Columbia University [TOM p28]", "In which year?|1926 [TOM p28]", "When was the definition of oral medicine accepted?|1933 [TOM p28]", "When was the American Academy of Oral Medicine formed?|1945 [TOM p28]", "First words of the 1933 definition?|That area of special competence in dentistry [TOM p28]", "Which structures does it concern?|Oral and paraoral structures [TOM p28]", "Which three spheres of research does it name?|Biological, pathological and clinical [TOM p28]", "Which group of patients does it name last?|Medically compromised patients [TOM p28]", "How does oral medicine manage TMJ disorders?|Non-surgically [TOM p28]", "Goal of oral medicine?|Education, research and service [TOM p28]", "Three levels of education?|Predoctoral, postdoctoral and continuing [TOM p28]", "What does research cover?|Biology as related to oral disease [TOM p28]", "What does service include?|Training the professional for current and future patient care [TOM p28]", "Which body reported trends in oral healthcare in 1989?|The WHO [TOM p28]", "What did it foresee?|A greater role for oral medicine professionals [TOM p28]", "Three study methods of stomatology?|History, signs and symptoms, and biochemical, microscopic and radiological procedures [TOM p28]", "Ultimate aim of dental education?|To prepare practitioners to serve patients [TOM p28]"]),

    _topic("scope_hospital_dentistry", "Scope of Oral Medicine, the Medically Compromised Patient and Hospital Dentistry", _LONG, [
        "Oral health is an essential part of overall health (TOM p28).",
        "Scope: mucosa, salivary glands, orofacial pain, TMJ (TOM p28).",
        "Four reasons for more medically compromised patients (TOM p29).",
        "Hospital: referral center for the most complex patients (TOM p29).",
        "Imaging helps in pain, not in mucosal lesions (TOM p29)."
    ], "Know the medical background before starting: treatment may fail, or harm the patient (TOM p29).", [
        _lq([("L", "Discuss the scope of oral medicine and its role in the care of medically compromised patients."), ("S", "(a) Oral health and overall health; (b) Role of the hospital dental department; (c) Role of imaging in oral medicine."), ("B", "(1) What does the word oral include; (2) Why are medically compromised patients increasing; (3) Name four conditions treated in oral medicine practice; (4) Which hospital patients get oral complications; (5) What is a consultation.")]),
        _sec("2. Oral Health", """### Mouth and Body *(TOM p28)*
The mouth is our primary connection to the world: it takes in water and nutrients to sustain life. **Oral health is an essential and integral part of overall health throughout life** and is much more than healthy teeth.

* **"Oral" means the whole mouth:** teeth, gums, hard and soft palate, linings of the mouth and throat, tongue, lips, salivary glands, chewing muscles, upper and lower jaws.
* **Good oral health means management of:** tooth decay, gum disease, chronic oral pain, oral cancer, birth defects such as cleft lip and palate.
* **It includes the ability to** chew, swallow, speak and smile."""),
        _sec("3. Scope of Practice", """### Field *(TOM p28)*
Chiefly the diagnosis and medical management of patients with complex medical disorders involving the **oral mucosa and salivary glands**, and **orofacial pain and TMJ disorders**. Also dental care for patients whose disease affects dental treatment: **cancer, diabetes, cardiovascular and infectious diseases**.

| Services given | Conditions seen |
| :--- | :--- |
| Physical and medical evaluation | Vesiculobullous and ulcerative mucosal diseases |
| Head and neck examination | Painful and burning mucosa |
| Laboratory analysis | Infectious oral diseases |
| Oral diagnosis | Oral conditions arising from medical treatment |
| Oral therapeutics | Oral manifestations of systemic diseases; salivary gland dysfunction |

**The specialist** performs a comprehensive or specialized examination, gives consultation, may perform and interpret laboratory tests, performs or prescribes treatment, or refers *(TOM p28-29)*.

A basic understanding of diseases and their effect on oral tissue lets the dentist recognize a **major systemic disease** and plan correctly *(TOM p28)*."""),
        _sec("4. Medically Compromised Patients", """### Why Their Number Grows *(TOM p29)*
1. The **population ages**; many older patients have several conditions.
2. Medical care is more effective and **cost** matters: many are treated as **ambulatory** patients, live in the community and seek dental care.
3. Sophisticated treatment **prolongs life**.
4. The level of and **access to dental care** has improved, so more patients want treatment whatever their medical status.

So behavior disorders and oral signs of systemic disease are seen at an increasing rate and need prompt care by experienced specialists.

### What the Dentist Must Know *(TOM p29)*
* The **medical background before beginning** dental therapy. Therapy might fail because of the compromised status, or result in **morbidity or death**.
* Medically important diseases as well as dental problems; a philosophy attuned to the patient.
* A **rational approach** in diagnosis, medical risk assessment and treatment."""),
        _sec("5. Hospital, Consultation and Imaging", """### Hospital Dental Department *(TOM p29)*
The hospital is often the setting for the most complex cases. A hospital that wishes to give the highest level of care must have a **dental department**, which serves as a **community referral center**.

* **Hospitalized patients likely to have oral complications:** bone marrow transplantation, hematological malignancy, poorly controlled diabetes, major bleeding disorder, advanced heart disease.
* **Why treat there:** sophisticated diagnostic and life-sustaining equipment, and expert consultants in all areas nearby.

### Consultation *(TOM p29)*
Most difficult and unusual problems come as consultations. The dentist must know the proper method of **requesting and answering** them.

### Imaging *(TOM p29)*
Its role varies with the problem. **Orofacial pain** often needs imaging to find the origin. For **soft-tissue lesions of the oral mucosa** imaging gives no new diagnostic information."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Four reasons:** older people, ambulatory care, longer life, better access *(TOM p29)*.
* **Ask for a film in pain, not in a mucosal ulcer** *(TOM p29)*."""),
    ], [
        _cmp("Clinic versus Hospital Setting (TOM p29)", "Point|Dental clinic|Hospital department", "Patient|Ambulatory, lives in the community|Severe systemic disease, most complex", "Support|Referral when needed|Life-sustaining equipment and consultants near", "Role|Routine and compromised care|Community referral center"),
        _cmp("Where Imaging Helps (TOM p29)", "Problem|Imaging", "Orofacial pain|Often needed to find the origin", "Soft-tissue lesion of oral mucosa|No new diagnostic information"),
    ], "Mouth in the center with spokes to mucosa, salivary glands, pain, TMJ, systemic disease and compromised patients.", [
        "Is oral health separate from general health?|No, it is an essential and integral part of overall health [TOM p28]", "What does the word oral cover?|The whole mouth, from teeth and gums to salivary glands, chewing muscles and jaws [TOM p28]", "Four basic functions of a healthy mouth?|Chewing, swallowing, speaking and smiling [TOM p28]", "Which birth defects are counted in oral health?|Cleft lip and palate [TOM p28]", "Two tissues at the center of oral medicine?|Oral mucosa and salivary glands [TOM p28]", "Which pain does it manage?|Orofacial pain and temporomandibular joint disorders [TOM p28]", "Four diseases that affect dental treatment?|Cancer, diabetes, cardiovascular and infectious diseases [TOM p28]", "Name four conditions treated in practice?|Vesiculobullous, ulcerative, burning mucosa and salivary gland dysfunction [TOM p28]", "First reason for more compromised patients?|The population continues to age [TOM p29]", "Effect of cost on hospital stay?|Patients are treated as ambulatory to avoid hospitalization [TOM p29]", "Third reason?|Sophisticated medical treatment prolongs life [TOM p29]", "Fourth reason?|Better level of and access to dental care [TOM p29]", "What may follow if the medical background is ignored?|Failure of therapy, morbidity or death [TOM p29]", "Five inpatients at risk of oral complications?|Marrow transplant, blood malignancy, poor diabetic control, bleeding disorder and advanced heart disease [TOM p29]", "What should a hospital dental department be?|A community referral center [TOM p29]", "Why is the hospital best for the complex patient?|Life-sustaining equipment and expert consultants are near [TOM p29]", "How do most difficult problems reach the dentist?|As consultations [TOM p29]", "What must the dentist know about consultations?|How to request and how to answer them [TOM p29]", "When is imaging useful?|In orofacial pain, to find the origin [TOM p29]", "When does imaging add nothing?|In soft-tissue lesions of the oral mucosa [TOM p29]", "What may the specialist do after examination?|Consult, order or interpret tests, treat or refer [TOM p28-29]", "What three things need a rational approach?|Diagnosis, medical risk assessment and treatment [TOM p29]"]),
]
