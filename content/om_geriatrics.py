# -*- coding: utf-8 -*-
"""
TOM Reference Chapter 52 (Geriatrics: Role of Oral Physician and Interdisciplinary Management, PDF p1053-1059).
Every fact carries its PDF page. The book's own long question is on PDF p1059; its MCQs are not reproduced.
Page 1060 is the title page of the appendices, so the chapter ends on p1059.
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
_BOOK = "### Likely Questions (The Textbook's Own Questions, TOM p1059, Marked TB; Others Predicted)"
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
        "id": "om_m52_" + tid, "title": title, "badge": badge, "category": _CAT,
        "reading_time": f"{max(5, round(words / 90))} min read",
        "key_points": points, "clinical_pearl": pearl,
        "sections": [_sec(f"{i}. {s['title']}", s["content"]) for i, s in enumerate(sections, 1)],
        "comparisons": comparisons, "must_draw": must_draw, "viva_questions": _vq(*viva),
    }


_LONG, _SHORT = "15-Mark Essay Model", "Short Essay Model"

CHAPTERS = [

    _topic("classification", "Geriatric Dentistry: Definition and Classification", _LONG, [
        "Care of the aged with chronic disease (TOM p1053).",
        "Age groups: 65 to 74, 75 to 84, 85 and above (TOM p1054).",
        "Four disability groups, well to severely disabled (TOM p1054).",
        "Winkler: hardy and senile elderly (TOM p1054).",
        "WHO goal: 20 teeth present (TOM p1055)."
    ], "Plan by function, not by birthday: the frail 66-year-old needs more care than the hardy 80-year-old (groups TOM p1054; advice added).", [
        _lq([("L", "Define geriatric dentistry. Classify the geriatric population and state the goals of the oral physician."), ("S", "(a) Classification of the elderly by age; (b) Classification by disability; (c) Sheldon Winkler's classification; (d) Role of the oral physician."), ("B", "(1) Old-old group; (2) Frail elderly; (3) Hardy elderly; (4) Senile aged syndrome; (5) WHO oral health goal.")],
            [("Geriatric dentistry", "Geriatric dentistry refers to the branch of dentistry that lays stress on dental care for the aged with a special attention on patients suffering from chronic diseases and morbid ailments in addition to other physiological, physical and/or psychological changes.", "TOM p1053")]),
        _sec("Why It Matters", """### Numbers and Aims *(TOM p1053)*
* **WHO "active aging":** policies that improve health, independence and productivity of older people.
* Oral health is a **benchmark and a determinant** of quality of life. Longer life is not always healthy life.
* It is **hard to separate** normal aging from disease: some problems are tissue changes, some are ordinary diseases made worse by age.
* Oral disease causes pain, poor speech, chewing, swallowing and diet, changed looks, anxiety, depression.
* **Oral cancer:** nearly 8,000 deaths a year, more than half at 65 or over.
* **India:** 81 million elderly in 2002, projected 137 million by 2021. Life expectancy 63 years in 2000, projected 74 by 2045 to 2050.
* WHO asks for care of oral conditions to restore **chewing**."""),
        _sec("Classification", """### A. By Age *(TOM p1054)*

| Group | Age |
| :--- | :--- |
| **Young-old** | 65 to 74 |
| **Old** | 75 to 84 |
| **Old-old** | 85 and above |

### B. By Disability, D.C.N.A. *(TOM p1054)*

| Group | Health | Living |
| :--- | :--- | :--- |
| **Well** | One or two **minor** chronic conditions | Independent |
| **Frail** | Minor and **major** debilitating conditions, with drugs | Self-sufficient **with support**; few in institutions |
| **Functionally dependent** | Same, but incapacitated | **Homebound** or institution |
| **Severely disabled, medically compromised** | Needs steady maintenance | Sanatorium, **skilled nursing** |

### C. Sheldon Winkler *(TOM p1054)*
* **Hardy elderly:** excellent body and mind.
* **Senile elderly (senile aged syndrome):** disabled physically and emotionally; handicapped, chronically ill, truly aged."""),
        _sec("Role of the Oral Physician", """### Goals *(TOM p1055, p1058)*
* **20 teeth present** is a WHO goal.
* Know the patient's **whole health** and how it links to the mouth.
* Give **time, listening**, emotional and physical support: doctor and friend.
* **Team:** medical, dental, nursing, social worker, occupational therapist, paramedical staff; **mobile and portable units** for the homebound.
* Teach geriatric dentistry before and after graduation, and to doctors, nurses, caregivers and patients."""),
        _sec("Viva Pearls & Must-Draw", """* **65, 75, 85:** ten-year steps give the three age groups *(TOM p1054)*."""),
    ], [
        _cmp("Well versus Frail Elderly (TOM p1054)", "Point|Well|Frail", "Conditions|One or two minor|Minor and major, on drugs", "Living|Independent|With support"),
        _cmp("Hardy versus Senile Elderly (TOM p1054)", "Point|Hardy|Senile", "Body and mind|Excellent|Disabled"),
        _cmp("Dependent versus Severely Disabled (TOM p1054)", "Point|Functionally dependent|Severely disabled", "Place|Home or institution|Skilled nursing"),
    ], "Age line marked 65, 75 and 85 above a four-step staircase from well to severely disabled.", [
        "Young-old age range?|65 to 74 years [TOM p1054]", "Old age range?|75 to 84 years [TOM p1054]", "Old-old age range?|85 years and above [TOM p1054]", "Who are the frail elderly?|Those with minor and major chronic conditions on drugs, living with support [TOM p1054]", "Who are functionally dependent?|Incapacitated patients who cannot live alone [TOM p1054]", "Winkler's two groups?|Hardy and senile elderly [TOM p1054]", "Other name of senile elderly?|Senile aged syndrome [TOM p1054]", "WHO oral health goal for the elderly?|20 teeth present [TOM p1055]", "Where are the severely disabled cared for?|Sanatorium or skilled nursing facility [TOM p1054]", "Life expectancy in India in 2000?|63 years [TOM p1053]", "Which WHO policy supports older people?|Active aging [TOM p1053]", "Who needs mobile dental units?|Homebound and hospitalized patients [TOM p1058]"]),

    _topic("age_changes", "Age Changes in the Oral Cavity", _LONG, [
        "Pulp shrinks; canals may sclerose (TOM p1054).",
        "Recession exposes roots to caries (TOM p1054).",
        "Mucosa thin, smooth, dry; slow healing (TOM p1054).",
        "Saliva less, ropy, low in ptyalin (TOM p1054).",
        "Bone loss 3 percent per decade after 40, 9 after menopause (TOM p1054)."
    ], "Look for the canal on the film before opening an old tooth: it may be sclerosed (TOM p1054; advice added).", [
        _lq([("L", "Discuss the age change affecting the structure of oral cavity. (TB)"), ("S", "(a) Age changes in salivary glands; (b) Age changes in bone; (c) Age changes in the tongue and taste; (d) Age changes in teeth."), ("B", "(1) Effect of low ptyalin; (2) Bone loss per decade; (3) Lingual varicosities; (4) Root caries in the elderly; (5) Achlorhydria.")], None),
        _sec("Teeth, Periodontium and Mucosa", """### Hard and Soft Tissue *(TOM p1054)*

| Part | Change | Result |
| :--- | :--- | :--- |
| **Enamel** | Loses translucency, **perikymata, imbrication lines** | Flat, smooth look |
| **Pulp** | **Secondary dentin, pulp stones** | Small pulp, sclerosed canals |
| **Periodontium** | More disease, **recession** | **Root caries** |
| **Mucosa** | **Thin, smooth, dry**; altered immunity | Easy injury, **slow healing** |

Mucosal **atrophy** comes from dietary deficiency."""),
        _sec("Salivary Glands", """### From Duct Atrophy to Gastritis *(TOM p1054)*
1. **Intermediate duct cells atrophy**.
2. Flow falls; **ptyalin down, mucus up**; saliva viscous and ropy.
3. Dry inelastic mucosa, **cracked lips, fissured tongue**.
4. Sore spots under the denture, **poor retention**.
5. Hard to chew and swallow: soft or liquid diet; **cooked starch** poorly digested.
6. No cleansing: food sticks, **infection**.
7. Often with **achlorhydria**, which causes gastritis, most common in the **edentulous**."""),
        _sec("Bone and Joint", """### Bone Numbers *(TOM p1054)*

| Point | Value |
| :--- | :--- |
| **Cortical porosity, age 40 to 80** | **4 to 10 percent** |
| **Bone loss after 40** | **3 percent** a decade |
| **After menopause** | **9 percent** a decade |

* Cortex thins; trabeculae are lost.
* Mandible **moves forward: edge-to-edge** incisors, faster attrition.
* Extraction and alveolar atrophy change the **profile**.
* Mandible resorbs; chewing muscles and their bony processes shrink.
* **TMJ** may show arthritic change."""),
        _sec("Taste, Smell and Tongue", """### Senses *(TOM p1054)*
* Smell and taste decrease; oral motor skill is disturbed.
* **Filiform papillae lost: smooth tongue**.
* Next most common: **varicosities** on the ventral surface."""),
        _sec("Viva Pearls & Must-Draw", """* **One cause, many effects:** start with low saliva and you can explain caries, sore spots, loose dentures and poor diet *(TOM p1054)*."""),
    ], [
        _cmp("Young versus Old Tooth (TOM p1054)", "Point|Young|Old", "Pulp|Large|Small, stones", "Surface|Perikymata seen|Smooth"),
        _cmp("Normal versus Aged Saliva (TOM p1054)", "Point|Normal|Aged", "Ptyalin|Normal|Low", "Mucus|Normal|High", "Texture|Watery (extra)|Ropy"),
        _cmp("Bone Loss: After 40 versus After Menopause (TOM p1054)", "Point|After 40|After menopause", "Per decade|3 percent|9 percent"),
    ], "Young and old tooth in section side by side; mandible young and old; tongue smooth on top with ventral varicosities.", [
        "Two surface marks lost from old enamel?|Perikymata and imbrication lines [TOM p1054]", "Why does the pulp become small?|Secondary dentin and pulp stones [TOM p1054]", "Why is root caries common?|Gingival recession exposes the root [TOM p1054]", "Describe aged mucosa.|Thin, smooth, dry and easily injured [TOM p1054]", "Which gland cells atrophy?|Lining cells of the intermediate ducts [TOM p1054]", "Two changes in saliva?|Less ptyalin and more mucus [TOM p1054]", "Effect of low ptyalin?|Poor digestion of cooked starch [TOM p1054]", "Which stomach problem goes with xerostomia?|Achlorhydria with gastritis [TOM p1054]", "Cortical porosity at 40 and 80?|About 4 and 10 percent [TOM p1054]", "Bone loss per decade after 40?|About 3 percent [TOM p1054]", "Bone loss per decade after menopause?|9 percent [TOM p1054]", "Which papillae are lost?|Filiform [TOM p1054]", "Second most common tongue change?|Ventral varicosities [TOM p1054]", "Incisor relation in old age?|Edge-to-edge [TOM p1054]"]),

    _topic("common_diseases", "Common Oral Diseases in the Elderly", _LONG, [
        "Periodontal inflammation is a risk factor for heart disease (TOM p1054-1055).",
        "C-reactive protein, fibrinogen, TNF-alpha rise; HDL falls (TOM p1054-1055).",
        "90 percent of oral cancers are squamous cell carcinoma (TOM p1055).",
        "Drugs cause xerostomia, lichenoid reaction, gingival growth (TOM p1055).",
        "Bisphosphonates: osteonecrosis of the jaw (TOM p1055)."
    ], "Before extracting for an osteoporosis patient ask about bisphosphonates (risk TOM p1055; advice added).", [
        _lq([("L", "Describe the common oral diseases of geriatric patients."), ("S", "(a) Periodontal disease and cardiovascular disease; (b) Classification of oral lesions in the elderly; (c) Oral cancer in the elderly; (d) Drug-induced oral changes."), ("B", "(1) C-reactive protein; (2) Bisphosphonate-related osteonecrosis; (3) Denture associated lesions; (4) Causes of dysphagia; (5) Tongue lesions of the elderly.")], None),
        _sec("Periodontal Disease and the Heart", """### The Link *(TOM p1054-1055)*

| Substance | Change | Effect |
| :--- | :--- | :--- |
| **C-reactive protein** | Up | Marker of systemic inflammation; also up in heart disease |
| **Fibrinogen** | Up | **Thrombus**: stroke, infarction |
| **TNF-alpha** | Up | Liver makes more **triglyceride**, less **HDL** |
| **Cytokines** | Up | Start or worsen cardiovascular disease |

* Periodontal microbes have been found in **arterial plaques**.
* **Organisms:** *S. mutans, Lactobacillus, P. gingivalis, T. denticola, S. aureus, S. viridans*: caries, periodontal disease, salivary infection.
* Many systemic diseases show **first in the mouth**."""),
        _sec("Common Oral Lesions", """### Table 52.1 *(TOM p1055)*

| Class | Lesions |
| :--- | :--- |
| **1. Normal variation** | Linea alba, Fordyce's granules, leukoedema |
| **2. Tongue** | Fissured, coated, atrophic, geographic, hairy; varicosities |
| **3. Reactive** | Fibrous hyperplasia, traumatic fibroma, traumatic ulcer, pyogenic granuloma |
| **4. Premalignant, malignant** | Leukoplakia, lichen planus, nicotine stomatitis, actinic cheilitis, betel chewers mucosa, submucous fibrosis, squamous cell carcinoma |
| **5. Pigmented** | Hemangioma, melanotic macule, amalgam tattoo, nevus |
| **6. Inflammatory** | Atrophic glossitis, angular cheilitis, erythematous candidiasis, papillary hyperplasia |
| **7. Infectious** | Pseudomembranous candidiasis, squamous papilloma |
| **8. Vesiculobullous** | Aphthae, recurrent herpes, pemphigus vulgaris, cicatricial pemphigoid |
| **9. Salivary** | Sialadenitis, Sjogren's, mucocele |
| **10. Denture** | Stomatitis, hyperplasia, suction irritation |
| **11. Bony** | Torus palatinus |
| **12. Dental, periodontal** | Root and coronal caries, recession, furcation, mobility, drifting |"""),
        _sec("Mucosa, Cancer and Systemic Effects", """### Main Points *(TOM p1055)*
* **Benign:** varices, melanotic macules, fibromas, Fordyce's granules, exostoses, tori. Tongue enlarged in the edentulous.
* **Drugs:** xerostomia, lichenoid reaction, gingival hyperplasia.
* **Prone to:** ulcers, fungi, herpes simplex and zoster, erosive lichen planus, pemphigus, pemphigoid, burning mouth. **Why:** weak immunity, poor nutrition, chronic disease, cognitive change.
* **Oral cancer:** tongue, lips, buccal mucosa, floor of mouth, posterior oropharynx. **90 percent squamous**; 10 percent salivary, bone, lymphoid.
* **Long-term bisphosphonate:** osteonecrosis of the jaw.
* **Diabetes:** gingival **microangiopathy**, altered neutrophils, collagen breakdown: advanced periodontitis.
* **Chronic gut disease:** tooth **erosion**.
* **Arthritis:** 49 percent at 65 and over; osteoarthritis commonest, rheumatoid mainly in women; condyle degenerates.
* **Smell and taste loss:** Alzheimer's, Parkinson's, multiple sclerosis; diabetes; reflux, ulcers.
* **Dysphagia:** more than a third; neuromuscular disease, smoking, head and neck surgery.
* **Orofacial pain:** mainly neuropathic."""),
        _sec("Viva Pearls & Must-Draw", """* **HDL falls, the rest rise** in chronic periodontitis *(TOM p1054-1055)*."""),
    ], [
        _cmp("Osteoarthritis versus Rheumatoid Arthritis (TOM p1055)", "Point|Osteoarthritis|Rheumatoid", "Frequency|Commonest|Less", "Sex|Not stated|Mainly female", "Condyle|Degenerates|Degenerates"),
        _cmp("Denture Lesion versus Reactive Lesion (TOM p1055)", "Point|Denture|Reactive", "Examples|Stomatitis, suction irritation|Fibroma, pyogenic granuloma"),
    ], "Inflamed gingiva with arrows to blood (CRP, fibrinogen, TNF-alpha up; HDL down), then to a narrowed artery, heart and brain.", [
        "Marker of systemic inflammation raised in gingivitis?|C-reactive protein [TOM p1054]", "Why is raised fibrinogen dangerous?|It favors thrombus with stroke or infarction [TOM p1054]", "Effect of TNF-alpha on lipids?|More triglycerides, less HDL [TOM p1054-1055]", "Where were periodontal microbes found?|In arterial plaques [TOM p1054]", "Commonest oral cancer in the elderly?|Squamous cell carcinoma, about 90 percent [TOM p1055]", "Typical sites of oral cancer?|Tongue, lips, buccal mucosa, floor of mouth and posterior oropharynx [TOM p1055]", "Jaw risk of long-term bisphosphonates?|Osteonecrosis [TOM p1055]", "Three drug effects in the mouth?|Xerostomia, lichenoid reaction and gingival hyperplasia [TOM p1055]", "Why is periodontitis advanced in diabetes?|Microangiopathy, altered neutrophils and collagen breakdown [TOM p1055]", "Tooth change in chronic gastrointestinal disease?|Erosion [TOM p1055]", "Share of people of 65 with arthritis?|About 49 percent [TOM p1055]", "Three denture lesions?|Stomatitis, hyperplasia and suction irritation [TOM p1055]", "Three nerve diseases that affect smell and taste?|Alzheimer's, Parkinson's and multiple sclerosis [TOM p1055]"]),

    _topic("medical_heart", "Heart, Blood and Diabetes in the Older Patient", _LONG, [
        "Raise the chair slowly to avoid orthostatic hypotension (TOM p1056).",
        "No elective care for 6 months after infarction (TOM p1056).",
        "Endocarditis: amoxicillin 2 g, 1 hour before (TOM p1056).",
        "Check INR the same day or within 24 hours (TOM p1056).",
        "Low sugar in the old: confusion, not anxiety (TOM p1056)."
    ], "An old diabetic who suddenly becomes confused in the chair has low sugar until proved otherwise (TOM p1056; advice added).", [
        _lq([("L", "Discuss the dental management of an elderly patient with cardiovascular disease and diabetes."), ("S", "(a) Dental care after myocardial infarction; (b) Infective endocarditis prophylaxis; (c) Patient on anticoagulants; (d) Hypoglycemia in the elderly."), ("B", "(1) Orthostatic hypotension; (2) INR; (3) Drugs that increase warfarin effect; (4) Low-molecular-weight heparin; (5) Angina not relieved by nitroglycerin.")], None),
        _sec("Heart and Blood Pressure", """### Chairside Rules *(TOM p1056)*

| Condition | Do this |
| :--- | :--- |
| **Hypertension** | Treat **reclined**; raise the chair **gradually**; sit a while before standing |
| **Heart failure, coronary disease** | **Stress reduction protocol** |
| **All staff** | Trained in **cardiopulmonary resuscitation** |
| **Angina** | Judge severity; **not relieved by nitroglycerin: emergency department** |
| **Myocardial infarction** | **No elective care for 6 months**: risk of angina, arrhythmia, new infarction |"""),
        _sec("Infective Endocarditis", """### Prophylaxis *(TOM p1056)*
* **Who:** previous endocarditis, prosthetic valve or implant, valvular heart disease.
* **Standard:** **amoxicillin 2 g, 1 hour before**.
* **Penicillin allergy:** clindamycin **600 mg**.

*Extra: newer guidelines advise against clindamycin for this use and limit prophylaxis to the highest-risk hearts; follow the current guideline.*"""),
        _sec("Aspirin and Anticoagulants", """### Bleeding *(TOM p1056)*
* **Aspirin** lowers platelet aggregation. **Antibiotics for 7 days or more** and **NSAIDs** also raise bleeding.
* **INR** must be optimal: check on the **day** or in the last **24 hours**.
* **Warfarin is increased by** aspirin, NSAIDs, antibiotics, **azole antifungals**.
* **Low-molecular-weight heparin:** no aPTT monitoring, but costlier. Heparin stops when the oral dose gives the target INR."""),
        _sec("Diabetes Mellitus", """### Older Patients Differ *(TOM p1056)*
* Poor control harms **memory**, so compliance falls.
* **Hypoglycemia:** young: tremor, seizure, loss of consciousness. Old: **confused, agitated**, focal nerve signs.
* **Fasting** or cannot eat after treatment: consult the physician, monitor sugar more, **reduce the drug dose**.
* Infections are more likely: treat with **urgency**."""),
        _sec("Viva Pearls & Must-Draw", """* **Six months** is the waiting time after both infarction and stroke *(TOM p1056)*."""),
    ], [
        _cmp("Low Sugar: Young versus Old (TOM p1056)", "Point|Young|Old", "Signs|Tremor, seizure, faint|Confusion, agitation, focal signs", "Easy to see|Yes|No, subtle"),
        _cmp("Low-Molecular-Weight versus Unfractionated Heparin (TOM p1056)", "Point|Low-molecular-weight|Unfractionated", "aPTT monitoring|Not needed|Needed", "Cost|Higher|Lower"),
        _cmp("Amoxicillin versus Clindamycin in This Book (TOM p1056)", "Point|Amoxicillin|Clindamycin", "Dose|2 g|600 mg", "Use|Standard|Penicillin allergy"),
    ], "Dental chair raised in three steps with a clock; beside it a calendar of 6 months and an INR slip dated within 24 hours.", [
        "How do you prevent orthostatic hypotension?|Raise the chair gradually and let the patient sit before standing [TOM p1056]", "Position for hypertensive patients?|Reclined [TOM p1056]", "Delay after myocardial infarction?|At least 6 months for elective care [TOM p1056]", "Angina not relieved by nitroglycerin?|Send to the emergency department [TOM p1056]", "Endocarditis prophylaxis dose?|Amoxicillin 2 g 1 hour before [TOM p1056]", "Dose in penicillin allergy in this book?|Clindamycin 600 mg [TOM p1056]", "Who needs endocarditis prophylaxis in this book?|Previous endocarditis, prosthetic valve or implant, valvular disease [TOM p1056]", "When is INR checked?|On the day or in the preceding 24 hours [TOM p1056]", "Three drug groups that enhance warfarin?|NSAIDs, antibiotics and azole antifungals [TOM p1056]", "Advantage of low-molecular-weight heparin?|No aPTT monitoring [TOM p1056]", "Signs of hypoglycemia in the elderly?|Confusion, agitation and focal nerve signs [TOM p1056]", "Which skill must all staff have?|Cardiopulmonary resuscitation [TOM p1056]", "Why treat diabetic infections urgently?|They are more likely, especially with poor control [TOM p1056]"]),

    _topic("medical_neuro", "Arthritis, Osteoporosis, Nerve Disease and Cancer", _LONG, [
        "Arthritis: short visits late morning or early afternoon (TOM p1056).",
        "Osteoporosis: pillows, gentle force (TOM p1056).",
        "Parkinsonism: tremor, rigidity, bradykinesia, posture (TOM p1056).",
        "Stroke: 6 months; short instructions for aphasia (TOM p1056-1057).",
        "Mucosal lesion of 3 to 4 weeks: biopsy (TOM p1057)."
    ], "Remove hopeless teeth before radiotherapy, never casually after it (TOM p1057; wording added).", [
        _lq([("L", "Describe the dental management of elderly patients with parkinsonism, stroke and cancer."), ("S", "(a) Dental care in arthritis; (b) Osteoporosis; (c) Parkinsonism; (d) Tardive dyskinesia; (e) Role of the dentist in cancer care."), ("B", "(1) Four signs of parkinsonism; (2) Best appointment time in arthritis; (3) Fragility fracture; (4) Aphasia; (5) Osteoradionecrosis.")],
            [("Parkinsonism", "Parkinsonism refers to the constellation of symptoms that present primarily as disturbances in motor function due to pathological changes originating outside of the nervous system\u2019s pyramidal tracts.", "TOM p1056")]),
        _sec("Arthritis", """### Joint Care *(TOM p1055-1056)*
* 49 percent over 65 in the United States; limits activity in **11.6 percent**.
* **Rheumatoid:** poor hand skill, poor hygiene; **cervical spine instability**: take care in positioning.
* Stiffness improves in the day: **short visits, late morning or early afternoon**.
* Think of **bleeding, corticosteroid supplement, antibiotic cover** before invasive work."""),
        _sec("Osteoporosis", """### Weak Bone, Normal Chemistry *(TOM p1056)*
* Less density and mass; **chemical composition unchanged**. Fragility fracture from minimal trauma.
* **Estrogen** lack: more resorption, more urinary calcium; up to **half** of a woman's lifetime bone loss.
* **Not a contraindication**. Spine deformity: **pillows or folded blankets** for head and low back; protect neck and jaws from force."""),
        _sec("Movement Disorders", """### Parkinsonism and Tardive Dyskinesia *(TOM p1056)*

| Point | Parkinsonism | Tardive dyskinesia |
| :--- | :--- | :--- |
| **Signs** | **Rest tremor, rigidity, bradykinesia, posture** | **Spasms** of tongue, face, jaw muscles |
| **Who** | 1 percent over 60; onset about 55; **men 2 to 1** | Increasing **age**; **neuroleptic** drugs; affective disorders, sometimes spontaneous |
| **Dental** | Prostheses hard to use; **sharp and rotating tools risky**; poor hygiene, poor access | Chewing, swallowing trouble; **tooth wear, TMJ** dysfunction; poor cooperation |"""),
        _sec("Stroke", """### Cerebrovascular Accident *(TOM p1056-1057)*
* Major cause of disability over 65; **weak muscles** in and around the mouth.
* Dental procedures at least **6 months after** the stroke.
* **Aphasia:** simple short instructions, writing, **visual cues**."""),
        _sec("Cancer", """### Before, During, After *(TOM p1057)*

| Time | Do this |
| :--- | :--- |
| **Screening** | Lesion that lasts **3 to 4 weeks** after the cause is removed: **biopsy**. **Yearly** head, neck, oral exam even if edentulous |
| **Before** | Full clinical and radiographic exam as **early** as possible; **extract** unrestorable and hopeless periodontal teeth |
| **During** | Consult the **oncologist** first; check **platelets and white cells** |
| **After** | Extraction after radiotherapy may cause **osteoradionecrosis**; smooth rough prostheses, **reline or remake** poor ones |

* Good oral health limits **mucositis, gland dysfunction, osteoradionecrosis**.
* Reconstruction may not restore form and function; **physical therapy** helps."""),
        _sec("Viva Pearls & Must-Draw", """* **Parkinson hands shake at rest** *(TOM p1056)*; hold the jaw and use a rubber dam and suction *(extra)*."""),
    ], [
        _cmp("Parkinsonism versus Tardive Dyskinesia (TOM p1056)", "Point|Parkinsonism|Tardive dyskinesia", "Movement|Slow, rigid, tremor|Spasms", "Cause|Outside pyramidal tracts|Often neuroleptics"),
        _cmp("Extraction Before versus After Radiotherapy (TOM p1057)", "Point|Before|After", "Advice|Do it|Avoid", "Risk|Low|Osteoradionecrosis"),
        _cmp("Arthritis versus Osteoporosis in the Chair (TOM p1056)", "Point|Arthritis|Osteoporosis", "Aid|Timing of visit|Pillows, gentle force"),
    ], "Four figures: arthritic hand with a clock, bent spine on pillows, stooped trembling patient, and a radiotherapy time line (extract before, avoid after).", [
        "Best appointment time in arthritis?|Late morning or early afternoon [TOM p1056]", "Neck risk in rheumatoid arthritis?|Cervical spine instability [TOM p1055]", "What stays normal in osteoporosis?|Basic chemical composition of bone [TOM p1056]", "Main hormone cause of osteoporosis?|Estrogen deficiency [TOM p1056]", "Is osteoporosis a contraindication to dental care?|No [TOM p1056]", "Four signs of parkinsonism?|Rest tremor, rigidity, bradykinesia and postural abnormality [TOM p1056]", "Mean age of onset of parkinsonism?|About 55 years [TOM p1056]", "Sex ratio in parkinsonism?|Two men to one woman [TOM p1056]", "Drugs linked to tardive dyskinesia?|Neuroleptics [TOM p1056]", "Muscles affected in tardive dyskinesia?|Lingual, facial and oromandibular [TOM p1056]", "Wait after a stroke?|At least 6 months [TOM p1056]", "How do you talk to a patient with aphasia?|Short simple instructions, writing and visual cues [TOM p1057]", "When is a mucosal lesion biopsied?|If it lasts 3 to 4 weeks after causes are removed [TOM p1057]", "How often are edentulous patients examined?|At least yearly [TOM p1057]", "Blood tests before emergency care in chemotherapy?|Platelets and white blood cells [TOM p1057]"]),

    _topic("dental_care", "Treatment and Prevention in the Elderly", _LONG, [
        "Visits at least every 6 months (TOM p1057).",
        "Fluoride: caries falls with each 500 ppm rise, 1000 to 2500 (TOM p1058).",
        "Nystatin suspension has nearly 50 percent sugar (TOM p1058).",
        "Chlorhexidine course every 3 to 6 months in high risk (TOM p1058).",
        "Nutrition, aging and health are one triad (TOM p1058)."
    ], "Dry mouth with natural teeth and candidiasis: avoid repeated nystatin suspension, it is half sugar (TOM p1058).", [
        _lq([("L", "Discuss the dental treatment considerations for the elderly patient."), ("S", "(a) Management of xerostomia in the elderly; (b) Management of oral candidiasis in the elderly; (c) Plaque control in the elderly; (d) Nutrition in the elderly; (e) Drugs for burning mouth syndrome."), ("B", "(1) Salivary stimulants; (2) Fluoride in toothpaste; (3) Sugar in nystatin; (4) Dose of clotrimazole troche; (5) Atraumatic restorative treatment.")], None),
        _sec("Common Disorders and Treatment", """### Table 52.2 *(TOM p1057)*

| Disease | Treatment |
| :--- | :--- |
| **Oral cancer** | Surgery, chemotherapy, radiotherapy |
| **Traumatic lesions** | Rinses: viscous **lidocaine 2 percent**, diphenhydramine 12.5 mg per 5 mL, dyclonine 1 percent, sucralfate. Systemic: penicillin, amoxicillin, erythromycin 500 mg qid |
| **Candidiasis** | Topical: **clotrimazole troche 10 mg, 5 times daily**; nystatin suspension 500,000 units, pastille 100,000 units. Systemic: **fluconazole 100 mg**, itraconazole 10 mg per mL, ketoconazole 200 to 400 mg daily |
| **Xerostomia** | Topical fluoride, hygiene. Substitutes: water, rinses, gels, artificial saliva. **Stimulants:** sugarless gum, mints, electrical, **pilocarpine, bromhexidine, cevimeline** |
| **Vesiculobullous, erosive** | Pain: lidocaine 2 percent or diphenhydramine, **5 mL, 4 to 5 times** daily, spit out; both with Kaopectate or Maalox **1:1:1**; dyclonine 0.1 percent; benzydamine; systemic analgesia. Support: fluids, ice, bland diet, ibuprofen. Systemic: **prednisolone** 5 mg, **azathioprine** 50 mg, 1 to 2 tablets |
| **Periodontal** | Brush and floss after meals, electric brush, floss holder, water irrigator, **chlorhexidine 0.12 percent**; metronidazole, tetracycline, clindamycin; surgery |
| **Edentulousness** | Prevent tooth loss; well-retained prostheses; **implants**; regular checks for stomatitis, ulcer, hyperplasia |
| **Neuropathic pain, burning mouth** | **Amitriptyline**, trazodone, paroxetine; clonazepam, gabapentin; **capsaicin**; alpha lipoic acid; electroconvulsive, cognitive behavioral, mind-body therapy; diet, life style |"""),
        _sec("Recall and Plaque Control", """### Prevention First *(TOM p1057-1058)*
* **Always remove acute infection and pain**, whatever the function level.
* Visit every **6 months**; more often if self-care is poor; edentulous patients too.
* Esthetic care improves self-esteem.
* **Brushes:** special handles, electric, sonic; holding devices after stroke or in arthritis. **Floss:** wide, Teflon-coated, holders, proximal brush, electric.
* **Chlorhexidine:** drug-related gingival growth or gingivitis; high caries risk: a course every **3 to 6 months**."""),
        _sec("Caries and Periodontal Care", """### Fluoride and Materials *(TOM p1058)*
* Less caries with every **500 ppm** more fluoride, **1000 to 2500 ppm**.
* Severe caries: fluoride glass ionomer for **Atraumatic Restorative Treatment (ART)**.
* **Hybrid or resin ionomer**; implants if bone is enough.
* **Poor surgical candidates:** bleeding disorder, heart-lung disease, immunosuppression: use **scaling, root planing, topical drugs**, sometimes systemic."""),
        _sec("Dry Mouth", """### Plan *(TOM p1058)*
* **2 percent methylcellulose** lubricant, sips of water, stimulants.
* Chlorhexidine, fluoride paste or gel, **varnish on roots**.
* Check often for **candidiasis**. **Nystatin suspension: nearly 50 percent sugar**, not for repeated use with natural teeth."""),
        _sec("Mind, Nutrition and Stomach", """### The Whole Patient *(TOM p1058)*
* **Two abilities:** give good service, and create **appreciation** for it. Success often depends on the patient's emotional state.
* **Nutrition, aging, health: one triad.** Less sugar and carbohydrate, more water. **Chewable antacids** hold much sugar. **Xylitol** lowers caries.
* **Over 70, more:** calcium, magnesium, vitamin D, fluoride, thiamine, niacin, folate, vitamin B, pantothenic acid, biotin, choline, vitamins C, E. **Less:** phosphorus, riboflavin, vitamin B, selenium (as printed).
* **NSAID gastropathy:** less mucosal **prostaglandin** and bicarbonate, slow emptying."""),
        _sec("Viva Pearls & Must-Draw", """* **Hidden sugar:** nystatin suspension and chewable antacids *(TOM p1058)*."""),
    ], [
        _cmp("Salivary Substitute versus Stimulant (TOM p1057-1058)", "Point|Substitute|Stimulant", "Examples|Water, gel, artificial saliva|Gum, pilocarpine, cevimeline", "Needs working gland|No (extra)|Yes (extra)"),
        _cmp("Nystatin Suspension versus Clotrimazole Troche (TOM p1057-1058)", "Point|Nystatin suspension|Clotrimazole troche", "Dose|500,000 units|10 mg, 5 times daily", "Sugar|Nearly 50 percent|Not stated"),
        _cmp("Surgical versus Local Periodontal Care (TOM p1058)", "Point|Surgery|Local care", "For|Fit patients|Bleeding, heart-lung, immune problems"),
    ], "Four panels: modified toothbrush, fluoride steps from 1000 to 2500 ppm, dry mouth plan, and sugar cubes beside a nystatin bottle.", [
        "Recall interval for the elderly?|At least every 6 months [TOM p1057]", "Clotrimazole troche dose?|10 mg five times daily [TOM p1057]", "Nystatin suspension dose?|500,000 units [TOM p1057]", "Fluconazole dose in the table?|100 mg [TOM p1057]", "Three drugs that stimulate saliva?|Pilocarpine, bromhexidine and cevimeline [TOM p1057]", "Mixture for painful mucosal lesions?|Viscous lidocaine, diphenhydramine and a covering agent, 1 to 1 to 1 [TOM p1057]", "Chlorhexidine strength for periodontal disease?|0.12 percent [TOM p1057]", "First drug listed for burning mouth syndrome?|Amitriptyline [TOM p1057]", "Which fluoride rise lowers caries?|Each 500 ppm from 1000 to 2500 ppm [TOM p1058]", "Why avoid nystatin suspension with natural teeth?|It is nearly 50 percent sugar [TOM p1058]", "Lubricant for xerostomia?|2 percent methylcellulose [TOM p1058]", "Which over-the-counter tablets hide sugar?|Mouth dissolving antacids [TOM p1058]", "Sugar substitute that lowers caries?|Xylitol [TOM p1058]", "Who is a poor candidate for periodontal surgery?|Patients with bleeding disorders, heart-lung disease or immunosuppression [TOM p1058]", "Why are NSAIDs riskier in old age?|Less gastric prostaglandin and bicarbonate [TOM p1058]"]),
]
