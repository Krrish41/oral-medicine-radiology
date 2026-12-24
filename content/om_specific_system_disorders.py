# -*- coding: utf-8 -*-
"""
TOM Reference Chapter 30 (Specific System Disorders, PDF p764-810), with the renal osteodystrophy page of DMR Reference Chapter 29 (p708).
Every fact carries its PDF page. Misprints and places where the chapter disagrees with itself are kept and marked.

Topics
 1. Basic Life Support in the Dental Office
 2. Cardiovascular Disease: Symptoms, Signs and Examination of the Heart
 3. Antibiotic Prophylaxis in Cardiac Patients and Cardiac Transplantation
 4. Angina Pectoris
 5. Myocardial Infarction
 6. Rheumatic Fever and Rheumatic Heart Disease
 7. Hypertension
 8. Infective Bacterial Endocarditis
 9. Congestive Cardiac Failure
10. Congenital Heart Disease and Coarctation of the Aorta
11. Bronchial Asthma
12. Chronic Obstructive Pulmonary Disease and Pulmonary Foreign Bodies
13. Renal Failure and Uremia
14. Renal Osteodystrophy (Renal Rickets)
15. Kidney Transplantation: Oral Manifestations and Dental Care
16. Viral Hepatitis
17. Inflammatory Bowel Disease
18. Gastroesophageal Reflux Disease and Diseases of the Esophagus
19. Jaundice
20. Peptic Ulceration
21. Auriculotemporal (Frey's) Syndrome
22. Bell's Palsy
23. Motor System Disease
24. Multiple Sclerosis
25. Cerebral Palsy
26. Epilepsy
27. Parkinson's Disease and Orofacial Dyskinesia
28. Wegener's Granulomatosis
29. Sarcoidosis
30. Midline Lethal Granuloma and Chronic Granulomatous Disease
31. Scleroderma (Systemic Sclerosis)
32. Kawasaki Disease
33. Pityriasis Rosea and Incontinentia Pigmenti
34. Acanthosis Nigricans
35. Ehlers-Danlos Syndrome
36. Tuberous Sclerosis
37. Seborrheic Keratosis, Sebaceous Hyperplasia, Actinic Lentigo and Melasma
38. Xeroderma Pigmentosum and Clouston Syndrome
39. Muscular Dystrophy
40. Myotonias and Paramyotonia
41. Hemifacial Spasm and Meige's Syndrome (Oromandibular Dystonia)
42. Myasthenia Gravis
43. Dermatomyositis
44. Moebius Syndrome
45. Primary Immune Deficiency
46. Drug Allergy and Anaphylaxis
47. Syncope and Shock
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


_CAT = "Oral Medicine: Systemic Diseases"
_PRED = "### Likely Questions (Predicted - No Past University Papers Available)"
_BOOK = "### Likely Questions (The Textbook's Own Questions, TOM p810, Marked TB; Others Predicted)"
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
        "id": "om_m30_" + tid, "title": title, "badge": badge, "category": _CAT,
        "reading_time": f"{max(5, round(words / 90))} min read",
        "key_points": points, "clinical_pearl": pearl, "sections": sections,
        "comparisons": comparisons, "must_draw": must_draw, "viva_questions": _vq(*viva),
    }


_LONG, _SHORT = "15-Mark Essay Model", "Short Essay Model"

CHAPTERS = [
    _topic("basic_life_support", "Basic Life Support in the Dental Office", _LONG, [
        "ABC: Airway, Breathing, Circulation (TOM p765).",
        "CPR within 3 minutes of the heart stopping (TOM p765).",
        "Supine, brain level with the heart, feet raised 10 to 15 degrees; pregnant woman turned to her left (TOM p765).",
        "Head tilt chin lift pulls the tongue off the posterior pharyngeal wall (TOM p765).",
        "Rescue breathing 12 per minute; chest compression 1.5 to 2 inches at 80 to 100 per minute (TOM p766)."
    ], "Noise means partial airway obstruction; silence means complete obstruction (TOM p765).", [
        _lq([("L", "Describe the steps of basic life support for a patient who becomes unconscious in the dental chair. (TB)"),
             ("S", "(a) Head tilt chin lift; (b) Mouth to mouth breathing; (c) Chest compression."),
             ("B", "(1) ABC of life support; (2) Position of an unconscious pregnant patient; (3) Where to feel the pulse.")],
            [("Basic life support", "Basic life support is the attempt to restore lung and heart functions mainly by following ABC of basic life support, i.e. Airway, Breathing and Circulation.", "TOM p765")], _BOOK),
        _sec("2. Why and When", """### Principle *(TOM p765)*
* When the heart stops, **respiratory failure and cardiac arrest** follow. **CPR within 3 minutes** of cessation of heart activity is a must.
* Any patient found unconscious in the dental chair needs basic life support."""),
        _sec("3. Positioning", """### Position of the Patient *(TOM p765)*
* **Supine:** brain at the same level as the heart, feet raised slightly at **10 to 15 degrees**.
* **Avoid head down:** gravity forces the abdominal viscera up into the diaphragm and restricts its movement.
* **Pregnant woman:** lower the chair back to supine, turn her on her **left side**, with a blanket or pillow under her back to hold the position."""),
        _sec("4. Airway", """### Opening the Airway *(TOM p765)*
Remove any **head support** from the chair first: it flexes the neck and makes the airway harder to keep open.

| Method | How |
| :--- | :--- |
| **Head tilt** | Rescuer's hand on the forehead, firm backward pressure with the palm |
| **Head tilt chin lift** | Fingers of one hand under the symphysis region lift the tip of the mandible and bring the chin forward; the tongue, attached to the mandible, comes off the posterior pharyngeal wall |
| **Head tilt neck lift** | One hand beneath the neck lifts and supports it |

### Foreign Material *(TOM p765)*
* **Partial** obstruction makes **noise**; **complete** obstruction is **silent**.
* Roll the patient to one side with the head below the level of the heart. Put two fingers in the mouth and remove anything found in the whole oral cavity."""),
        _sec("5. Breathing", """### Check, Then Ventilate *(TOM p765-766)*
1. Cheek close to the victim's nose and mouth, eyes on the chest: **look, listen and feel for 5 to 10 seconds**.
2. **Mouth to mouth:** pinch the nose closed, give **two full breaths**, let the patient exhale passively, and continue at **12 to 14 per minute**.
3. **Mouth to nose:** when the mouth cannot be used or sealed. Keep the head tilted back with one hand on the forehead, lift the mandible and seal the lips with the other, and blow through the nose until the chest expands.
4. Afterwards give atmospheric air ventilation. If breath does not go in, **reposition the head** and try again. If still blocked, give an **abdominal thrust**."""),
        _sec("6. Circulation", """### Pulse and Compression *(TOM p766)*
1. Feel the **carotid pulse for 5 to 10 seconds** at the side of the neck.
2. **Pulse present, no breathing:** rescue breathing, **1 breath every 5 seconds (12 per minute)**.
3. **Chest compression:** heel of one hand on the **lower part of the sternum**, the other hand directly on top. Depress the sternum **1.5 to 2 inches**.
4. **20 compressions to every 4 breaths**, at **80 to 100 per minute** *(as printed)*. Check for return of the pulse every minute.
5. Continue without interruption until advanced life support is available.

**[NOTE]** The ratio and rate are the book's own. Current resuscitation guidelines use other figures: check a current guideline before clinical use (extra, not in the source)."""),
        _sec("7. Viva Pearls & Must-Draw", """* **Left side for the pregnant patient; feet up, never head down** *(TOM p765)*.
* **Remove the headrest first** *(TOM p765)*."""),
    ], [
        _cmp("Pulse and Breathing: What to Do (TOM p765-766)", "Finding|Action", "Breathing blocked|Reposition the head, then abdominal thrust", "Pulse present, no breathing|12 breaths per minute", "No pulse|Chest compression with breaths"),
        _cmp("Mouth to Mouth versus Mouth to Nose (TOM p765-766)", "Feature|Mouth to mouth|Mouth to nose", "Used when|Routine|Mouth cannot be used or sealed", "Sealed|Nose pinched|Lips closed", "Head|Tilted back|Tilted back, hand on forehead"),
    ], "Side view of the head tilt chin lift with the tongue leaving the pharyngeal wall, and the hands on the lower sternum.", [
        "What does ABC stand for?|Airway, Breathing and Circulation [TOM p765]", "Within what time must CPR start?|Within 3 minutes [TOM p765]", "How high are the feet raised?|10 to 15 degrees [TOM p765]",
        "Why is head down avoided?|The abdominal viscera are forced into the diaphragm [TOM p765]", "Position of a pregnant patient?|Supine, turned to the left side with a pillow under her back [TOM p765]", "Why remove the headrest?|It flexes the neck [TOM p765]",
        "How does the chin lift open the airway?|It pulls the tongue off the posterior pharyngeal wall [TOM p765]", "Sound of partial obstruction?|Noise [TOM p765]", "Sound of complete obstruction?|Silence [TOM p765]",
        "How long do you look, listen and feel?|5 to 10 seconds [TOM p765]", "Rate of mouth to mouth breathing?|12 to 14 per minute [TOM p765]", "Which pulse is checked?|Carotid, for 5 to 10 seconds [TOM p766]", "Depth of chest compression?|1.5 to 2 inches [TOM p766]", "Printed ratio of compressions to breaths?|20 to 4 [TOM p766]"]),

    _topic("cardiac_examination", "Cardiovascular Disease: Symptoms, Signs and Examination of the Heart", _LONG, [
        "Symptoms: dyspnea, orthopnea, edema, pain, palpitation, syncope (TOM p766).",
        "Signs: anemia, obesity, cyanosis, clubbing, cold skin, pulse change (TOM p766).",
        "Apex beat: 5th intercostal space within the midclavicular line (TOM p766).",
        "First sound mitral closure; second sound aortic and pulmonary closure (TOM p766).",
        "Murmur is turbulent flow across abnormal valves (TOM p766)."
    ], "Blue lips point to central cyanosis. A pale cold hand points to poor circulation, that is, peripheral cyanosis (TOM p766).", [
        _lq([("L", "Describe the symptoms and signs of cardiovascular disease and the examination of the heart."),
             ("S", "(a) Heart sounds; (b) Cyanosis; (c) Dyspnea and orthopnea."),
             ("B", "(1) Apex beat; (2) Murmur; (3) Clubbing; (4) Palpitation.")],
            [("Dyspnea", "It refers to breathlessness on physical exertion", "TOM p766"), ("Orthopnea", "It is difficulty in breathing while lying down.", "TOM p766"), ("Palpitation", "It refers to awareness of the heartbeat.", "TOM p766")]),
        _sec("2. Symptoms", """### What the Patient Says *(TOM p766)*

| Symptom | Meaning |
| :--- | :--- |
| **Dyspnea** | Breathlessness on physical exertion |
| **Orthopnea** | Difficulty in breathing lying down. Pressure rises in the right atrium and ventricle, more blood flows into the lungs, and they become stiff and congested |
| **Edema** | Feet and ankles; suggests cardiac failure, from retention of salt and water |
| **Pain** | Cardiac ischemia and pericarditis |
| **Palpitation** | Awareness of the heartbeat: anxiety, paroxysmal tachycardia, atrial fibrillation |
| **Syncope** | Fall in cardiac output, in peripheral resistance, or both |"""),
        _sec("3. General Signs", """### What You See and Feel *(TOM p766)*

| Sign | Significance |
| :--- | :--- |
| **Anemia** | Pallor of skin and mucous membrane |
| **Obesity** | Cardiac disease is more likely |
| **Peripheral cyanosis** | Impaired circulation: vasoconstriction, low output or stress |
| **Central cyanosis** | Poor oxygen saturation, or a right to left shunt |
| **Clubbing** | Congenital heart disease; advanced infective endocarditis |
| **Temperature** | Skin may be cold in cardiac failure and syncope |
| **Arterial pulse** | Changes in arrhythmia, reduced output, pulmonary embolism, aortic stenosis |
| **Blood pressure** | Rises with stress or tachycardia |"""),
        _sec("4. Examination of the Heart", """### Inspect, Palpate, Percuss, Listen *(TOM p766)*
1. **Inspection:** an enlarged heart shows as a prominence to the left of the sternum.
2. **Palpation, apex beat:** normally **within the midclavicular line in the 5th intercostal space**. Displaced in cardiac enlargement and in fibrosis, collapse or removal of a lung.
3. **Dullness:** noted in pericardial effusion and emphysema *(as printed)*.
4. **Auscultation:** heart sounds and murmurs."""),
        _sec("5. Heart Sounds", """### Four Sounds and the Murmur *(TOM p766)*

| Sound | Cause | Changes |
| :--- | :--- | :--- |
| **First** | Closure of the mitral valve; loud at the apex | Louder in anxiety and thyrotoxicosis (tachycardia) and mitral stenosis; softer in myocarditis, cardiomyopathy, mitral regurgitation |
| **Second** | Closure of the aortic and pulmonary valves | Altered in bundle branch block, increased ventricular stroke volume, and left or right shunt |
| **Third** | At the apex in young people | In older people: mitral regurgitation, cardiomyopathy |
| **Fourth** | Forceful left ventricular distension before the first sound | Hypertension, cardiomyopathy, ischemic heart disease, left ventricular hypertrophy |
| **Murmur** | Turbulent flow | Abnormal heart valves |"""),
        _sec("6. Viva Pearls & Must-Draw", """* **A third sound is normal in the young and a warning in the old** *(TOM p766)*.
* **Ankle edema plus breathlessness lying flat: think of cardiac failure and treat the patient sitting up** *(TOM p766, p773)*."""),
    ], [
        _cmp("Peripheral versus Central Cyanosis (TOM p766)", "Feature|Peripheral|Central", "Cause|Poor circulation|Poor oxygen saturation or right to left shunt", "Seen in|Vasoconstriction, low output, stress|Right to left shunt"),
        _cmp("First versus Second Heart Sound (TOM p766)", "Feature|First|Second", "Valve closing|Mitral|Aortic and pulmonary", "Changed by|Mitral stenosis, tachycardia|Bundle branch block, shunt"),
    ], "Front of the chest with the sternum, midclavicular line and apex beat in the 5th space, and a strip with the four heart sounds.", [
        "Define dyspnea.|Breathlessness on physical exertion [TOM p766]", "Define orthopnea.|Difficulty in breathing while lying down [TOM p766]", "What does ankle edema suggest?|Cardiac failure [TOM p766]", "Two cardiac causes of chest pain?|Ischemia and pericarditis [TOM p766]",
        "What is palpitation?|Awareness of the heartbeat [TOM p766]", "Cause of central cyanosis?|Improper oxygen saturation or a right to left shunt [TOM p766]", "When is clubbing seen?|Congenital heart disease and advanced infective endocarditis [TOM p766]", "Where is the apex beat?|5th intercostal space within the midclavicular line [TOM p766]",
        "What displaces the apex beat?|Cardiac enlargement and fibrosis, collapse or removal of a lung [TOM p766]", "Which valve gives the first sound?|Mitral [TOM p766]", "Which valves give the second sound?|Aortic and pulmonary [TOM p766]", "When is the first sound soft?|Myocarditis, cardiomyopathy and mitral regurgitation [TOM p766]",
        "What does a fourth sound suggest?|Hypertension, cardiomyopathy, ischemic disease or left ventricular hypertrophy [TOM p766]", "What causes a murmur?|Turbulent flow across abnormal valves [TOM p766]"]),

    _topic("cardiac_prophylaxis", "Antibiotic Prophylaxis in Cardiac Patients and Cardiac Transplantation", _LONG, [
        "Needed in prosthetic valves, previous endocarditis, shunts, valvular disease, most congenital defects (TOM p767).",
        "Not needed in repaired defects over 6 months, bypass graft, pacemaker, functional murmurs (TOM p767).",
        "Rule: prophylaxis when gingival or mucosal bleeding is likely (TOM p767).",
        "Amoxicillin 3 g one hour before, 1.5 g 6 hours after (TOM p773).",
        "Transplant patients: immunosuppressed for life; may need steroid supplement (TOM p773)."
    ], "Ask one question of the procedure: will the gingiva bleed? Ask one of the heart: is a valve or patch abnormal? Two yes answers mean prophylaxis (TOM p767).", [
        _lq([("L", "Discuss antibiotic prophylaxis for dental procedures in patients with cardiovascular disease."),
             ("S", "(a) Cardiac conditions that need prophylaxis; (b) Dental procedures that do not need prophylaxis; (c) Cardiac transplantation."),
             ("B", "(1) Prophylactic dose of amoxicillin; (2) Regimen in penicillin allergy; (3) Prophylaxis for intraligamentary injection.")]),
        _sec("2. Cardiac Conditions", """### Who Needs It *(TOM p767)*

| Recommended | Not recommended |
| :--- | :--- |
| Prosthetic valve, including bioprosthetic and homograft | Surgical repair of atrial septal defect, ventricular septal defect or patent ductus arteriosus, without residual symptoms beyond **6 months** |
| Previous bacterial endocarditis | Previous coronary artery bypass graft |
| Surgically constructed systemic pulmonary shunt | Mitral valve prolapse **without** regurgitation |
| Rheumatic and other acquired valvular dysfunction, even after valve surgery | Heart murmurs |
| Cardiomyopathy | Previous rheumatic fever without valvular dysfunction *(printed rheumatoid fever)* |
| Mitral valve prolapse **with** regurgitation | Cardiac pacemaker, implanted defibrillator |
| Most congenital heart malformations | |"""),
        _sec("3. Dental Procedures", """### The General Rule *(TOM p767)*
* **Recommended:** procedures likely to cause gingival or mucosal bleeding, including professional cleaning; surgery involving respiratory mucosa (including the maxillary sinus); incision and drainage of infected tissue; intraligamentary injection.
* **Not recommended:** procedures not likely to cause gingival bleeding, injection of local anesthetic, shedding of primary teeth, new denture insertion.

### Tables 30.3 and 30.4 *(TOM p772)*

| Requires prophylaxis | Does not require prophylaxis |
| :--- | :--- |
| Dental extractions | Restoration of decayed teeth |
| Periodontal procedures: surgery, scaling and root planing, probing, recall maintenance | Replacement of missing teeth, with or without retraction cord |
| Implant placement; reimplantation of avulsed teeth | Local anesthetic injections (nonintraligamentary) |
| Endodontic instrumentation or surgery **only beyond the apex** | Intracanal endodontic treatment; post placement and build-up |
| Subgingival antibiotic fibers or strips | Rubber dam placement |
| Initial placement of orthodontic **bands**, not brackets | Postoperative suture removal |
| Intraligamentary local anesthetic injections | Placement of removable prosthodontic or orthodontic appliances |
| Prophylactic cleaning of teeth or implants where bleeding is anticipated | Oral impressions, fluoride treatments, oral radiographs, orthodontic appliance adjustment, shedding of primary teeth |"""),
        _sec("4. Doses", """### Prophylactic Regimen *(TOM p773)*

| Patient | Drug and dose |
| :--- | :--- |
| **Standard** | Amoxicillin **3 g** by mouth 1 hour before; **1.5 g** 6 hours after the first dose |
| **Penicillin allergy** | Erythromycin ethyl succinate **800 mg** or erythromycin stearate **1 g** by mouth 2 hours before |
| **Penicillin allergy, alternative** | Clindamycin **300 mg** 1 hour before and **150 mg** 6 hours after the first dose |

**[NOTE]** These are the book's doses and indications. Current guidelines are narrower and use other doses (for example amoxicillin 2 g once): this note is extra, not in the source."""),
        _sec("5. Cardiac Transplantation", """### The Patient *(TOM p773)*
* On **immunotherapy for life**. Too little leads to **rejection**; too much risks **infection and neoplasm**.
* **Opportunistic infections** (fungal, protozoal and viral) are common.

### Dental Care *(TOM p773)*
1. Plan carefully around the lowered immunity: look at the **WBC count and hemoglobin**.
2. Take the consent of the patient's **physician** and consider antibiotic prophylaxis.
3. Many are on long-term steroids: give **steroid supplements**."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Bands yes, brackets no** *(TOM p772)*.
* **Inside the canal no, beyond the apex yes** *(TOM p772)*.
* **Intraligamentary injection is the only local anesthetic injection that needs cover** *(TOM p767, p772)*."""),
    ], [
        _cmp("Pairs That Examiners Like (TOM p767, p772)", "Needs prophylaxis|Does not", "Mitral prolapse with regurgitation|Mitral prolapse without regurgitation", "Orthodontic bands|Brackets", "Beyond the apex|Inside the canal", "Intraligamentary injection|Other local anesthetic injections", "Prosthetic valve|Pacemaker"),
        _cmp("Too Little versus Too Much Immunotherapy (TOM p773)", "Dose|Danger", "Too little|Rejection", "Too much|Infection and neoplasm"),
    ], "A flowchart: cardiac condition at risk, then procedure that bleeds, then the dose box with the penicillin allergy branch.", [
        "Is prophylaxis needed with a prosthetic valve?|Yes [TOM p767]", "Is it needed with a pacemaker?|No [TOM p767]", "Is it needed after a coronary bypass graft?|No [TOM p767]", "Mitral prolapse: when is it needed?|When there is valvular regurgitation [TOM p767]",
        "Repaired septal defect: when is it not needed?|Beyond 6 months without residual symptoms [TOM p767]", "Which local anesthetic injection needs cover?|Intraligamentary [TOM p767, p772]", "Do orthodontic brackets need cover?|No, only the initial placement of bands [TOM p772]", "Does root canal treatment need cover?|Only instrumentation or surgery beyond the apex [TOM p772]",
        "Does probing need cover?|Yes [TOM p772]", "Amoxicillin dose before treatment?|3 g one hour before [TOM p773]", "Second amoxicillin dose?|1.5 g 6 hours after the first [TOM p773]", "Clindamycin regimen?|300 mg 1 hour before and 150 mg 6 hours after [TOM p773]",
        "Risk of too much immunotherapy?|Infection and neoplasm [TOM p773]", "Which blood values matter in a transplant patient?|WBC count and hemoglobin [TOM p773]"]),

    _topic("angina_pectoris", "Angina Pectoris", _LONG, [
        "Hypoxia of cardiac muscle: demand exceeds supply (TOM p767).",
        "Stable, nocturnal, unstable, Prinzmetal's, postinfarction (TOM p767).",
        "45 to 65 years, male to female 4:1; crushing substernal pain of 3 to 5 minutes (TOM p767).",
        "Nitroglycerine 0.5 mg or isosorbide dinitrate 5 mg under the tongue (TOM p768).",
        "Defer general anesthesia or sedation for 3 months after an attack (TOM p768)."
    ], "Jaw pain that comes with effort and goes with rest is cardiac until proved otherwise (TOM p768).", [
        _lq([("L", "Define angina pectoris. Describe its types, clinical features, diagnosis, management and dental considerations."),
             ("S", "(a) Types of angina; (b) Angina in the dental chair; (c) Anginal pain versus dental pain."),
             ("B", "(1) Prinzmetal's angina; (2) Unstable angina; (3) Dose of sublingual nitroglycerine.")],
            [("Angina pectoris", "It is hypoxia of the cardiac muscles, resulting from an imbalance between the oxygen consumption and oxygen supply of the cardiac muscles.", "TOM p767")]),
        _sec("2. Etiology", """### Causes *(TOM p767)*
* **Coronary artery disease** and coronary artery **spasm**, associated with **atherosclerosis**.
* Limited **oxygen carrying capacity** of blood, or excessive oxygen demand.
* **Predisposing:** physical or emotional stress, tobacco. Stress releases **catecholamine** and causes tachycardia.
* Pain for **more than half an hour**: consider myocardial infarction or an acute abdominal condition."""),
        _sec("3. Types", """### Five Forms *(TOM p767)*

| Type | Features |
| :--- | :--- |
| **Stable** | With known effort; relieved by rest and nitrates. Worse with cold weather, smoking, emotional upset, high altitude, sexual excitement, straining at stools |
| **Nocturnal** | Middle of the night, from left ventricular failure; may be set off by dreams that release catecholamine |
| **Unstable (peri-infarction)** | **20 percent** have an infarct within **4 months** |
| **Prinzmetal's** | Early morning, **ST segment elevation**, coronary spasm (smoking, hyperventilation); responds to nifedipine and nitrates |
| **Postinfarction** | **2 days to 8 weeks** after an infarct |

**Unstable angina includes:** recent angina (less than **60 days**); stable angina that becomes more severe in intensity, frequency and duration; angina at rest; angina after myocardial infarction."""),
        _sec("4. Clinical Features", """### Presentation *(TOM p767-768)*
* **45 to 65 years; male to female 4:1.**
* **Pain:** substernal, **crushing**, radiating to both arms, ulnar border of the left arm, jaw, teeth, occipital region or epigastrium. Lasts **3 to 5 minutes**. Pressure or a heavy weight on the chest.
* **Breathlessness or fatigue** from low cardiac output.
* **Relief on stopping exertion**; the person holds a fixed position during the attack.
* **Signs:** variable pulse rate, generalized facial or circumoral pallor, cold perspiration."""),
        _sec("5. Diagnosis", """### History First *(TOM p768)*
A typical history may be enough. Examination is often normal; clues are gallop rhythm (third sound), left ventricular enlargement, thickened vessels, absent pulse, and the systolic murmur of mitral regurgitation or papillary muscle dysfunction.

| Test | Use |
| :--- | :--- |
| **ECG** | Normal at rest in **50 percent** |
| **Stress testing** | Bicycle ergometer or treadmill |
| **Thallium stress test** | Thallium injected during exercise; regional perfusion seen by gamma camera |
| **Echocardiography and Doppler** | Regional wall motion; left ventricular thrombus |
| **Coronary angiogram** | Site and severity of the block |"""),
        _sec("6. Prevention and Management", """### Prevention *(TOM p768)*
Avoid exertion and walking uphill; **diazepam 5 to 10 mg 6 to 8 hourly**; nitrates and calcium antagonists; weight loss, no smoking; **low dose aspirin**.

### The Attack *(TOM p768)*
* **Nitroglycerine tablet or sublingual spray (printed as amyl nitrite)** under the tongue at once: **0.5 mg glyceryl trinitrate or 5 mg isosorbide dinitrate**.
* **Prophylaxis:** sublingual isosorbide dinitrate before treatment, or before a stressful phase of it."""),
        _sec("7. Dental Considerations", """### In the Clinic *(TOM p768)*
* Cardiac pain is referred to the jaws and teeth through overlap with the **fifth cranial nerve** and may bring the patient to the dentist.
* **Anginal jaw pain:** severe, starts with exertion, disappears with rest.
* **Known angina:** give short acting sublingual isosorbide dinitrate before treatment, in addition to any long acting nitrate. Dental stress, such as an extraction, can start an attack.
* **Defer** any procedure needing general anesthesia or conscious sedation for **3 months** after a recent attack."""),
        _sec("8. Viva Pearls & Must-Draw", """* **3 to 5 minutes is angina; over 30 minutes is infarction** *(TOM p767-768)*.
* **Rest relieves stable angina; Prinzmetal's comes at rest in early morning** *(TOM p767)*."""),
    ], [
        _cmp("Angina versus Myocardial Infarction (TOM p767-769)", "Feature|Angina|Infarction", "Duration|3 to 5 minutes|Over 30 minutes", "Mechanism|Imbalance of supply and demand|Thrombotic occlusion, necrosis", "Relief|Rest and nitrates|Not relieved", "Enzymes|Not described|CPK, SGOT, LDH raised", "Dental delay|3 months for general anesthesia or sedation|3 weeks for all procedures"),
        _cmp("Anginal Jaw Pain versus Toothache (TOM p768)", "Feature|Anginal|Dental", "Onset|With exertion|Not linked to exertion", "Rest|Disappears|Does not disappear", "Nerve link|Overlap with the fifth nerve|Direct"),
    ], "Chest and jaw outline showing the areas of radiation, with a time bar: 3 to 5 minutes against 30 minutes.", [
        "Define angina pectoris.|Hypoxia of cardiac muscle from an imbalance of oxygen consumption and supply [TOM p767]", "Age and sex?|45 to 65 years, male to female 4:1 [TOM p767]", "How long does anginal pain last?|3 to 5 minutes [TOM p767]", "Nature of the pain?|Crushing, substernal [TOM p767]",
        "Where does the pain radiate?|Both arms, ulnar border of the left arm, jaw, teeth, occiput and epigastrium [TOM p767]", "How many with unstable angina get an infarct?|20 percent within 4 months [TOM p767]", "ECG change in Prinzmetal's angina?|ST segment elevation [TOM p767]", "Cause of Prinzmetal's angina?|Coronary spasm [TOM p767]",
        "When does postinfarction angina occur?|2 days to 8 weeks after the infarct [TOM p767]", "Resting ECG in angina?|Normal in 50 percent [TOM p768]", "Dose of glyceryl trinitrate?|0.5 mg under the tongue [TOM p768]", "Dose of isosorbide dinitrate?|5 mg [TOM p768]",
        "Why is cardiac pain felt in the jaws?|Overlap with the fifth cranial nerve [TOM p768]", "How long is general anesthesia deferred?|3 months after a recent attack [TOM p768]"]),

    _topic("myocardial_infarction", "Myocardial Infarction", _LONG, [
        "Thrombotic occlusion or prolonged spasm; process complete in 6 hours (TOM p768).",
        "Anginal attack over 30 minutes is infarction by definition (TOM p768).",
        "ST elevation is the earliest ECG change; ECG diagnostic in only 80 percent (TOM p768).",
        "CPK, SGOT, LDH and AST raised; cold spot on scintigram (TOM p768-769).",
        "Defer all dental procedures for 3 weeks (TOM p769)."
    ], "A normal ECG does not rule out an infarct. In early disease the history may be the only positive finding (TOM p768).", [
        _lq([("L", "Describe the clinical features, diagnosis, management and dental considerations of myocardial infarction."),
             ("S", "(a) Diagnosis of myocardial infarction; (b) Emergency management in the dental office; (c) Dental care after an infarct."),
             ("B", "(1) Cold spot; (2) Prophylactic lidocaine; (3) Serum enzymes in infarction.")],
            [("Myocardial infarction", "It results from thrombotic occlusion (or sometimes prolonged spasm) of the infarct-related blood vessels.", "TOM p768"), ("Infarction by time", "An anginal attack lasting longer than 30 minutes is considered by definition to be myocardial infarction.", "TOM p768")]),
        _sec("2. Pathogenesis", """### Course *(TOM p768)*
Ischemia and necrosis spread from the **subendocardial to the subpericardial** region. The entire process takes **6 hours**."""),
        _sec("3. Clinical Features", """### Presentation *(TOM p768)*
* **Symptoms:** nausea, vomiting, tachycardia, grossly irregular pulse, breathlessness; severe unremitting chest pain with radiation, as in angina.
* **Signs:** pallor, diaphoresis, pulmonary edema, muffled heart sounds. Blood pressure rises at first, then may fall, especially in **cardiogenic shock**.
* **Second and third days:** mild fever of **38 to 39 degrees C**."""),
        _sec("4. Diagnosis", """### Clues and Tests *(TOM p768-769)*

| Test | Finding |
| :--- | :--- |
| **History** | May be the only guide in early disease |
| **Clinical picture** | Collapse, unremitting chest pain, change in heart rate, hypotension |
| **ECG** | Characteristic or compatible in only **80 percent**, so it cannot always exclude infarction. Earliest change: **ST segment elevation** with the onset of pain |
| **Blood** | Polymorphonuclear leukocytosis with high ESR in the first week, from tissue necrosis |
| **Serum enzymes** | CPK, SGOT, LDH and AST raised |
| **Radionuclide scan** | Normal muscle is labeled; badly perfused muscle is not: the **cold spot** |
| **Positron emission tomography** | Also very useful |"""),
        _sec("5. Management", """### Emergency Steps *(TOM p769)*

| Step | Detail |
| :--- | :--- |
| **CPR** | At once if there is cardiopulmonary arrest |
| **Prophylactic lidocaine** | For life-threatening arrhythmia (premature ventricular contraction, ventricular tachycardia) before transport: **10 percent, IM in the deltoid, 4 to 6 mg/kg** |
| **Chest pain** | Sublingual nitroglycerine **0.3 to 0.4 mg every 5 to 10 minutes**; morphine hydrochloride **15 mg subcutaneously** |
| **Nitrous oxide** | **35 percent** with oxygen reduces the pain |
| **Heparin** | **2000 to 5000 units every 6 to 8 hours** |
| **Aspirin** | Daily aspirin improves survival, but the book adds that it is not now recommended for daily use |"""),
        _sec("6. Dental Considerations", """### After an Infarct *(TOM p769)*
1. **Timing:** defer **all** dental procedures for **3 weeks** after an acute infarct. After that, simple emergency treatment with the physician's advice.
2. **Premedication:** the patient withstands stress poorly. Oral benzodiazepine **5 mg** in the waiting room **45 minutes** before.
3. **Anticoagulants:** careful history; bleeding instructions for extraction. The **cardiologist** reduces the dose before surgery. **Sudden withdrawal** may cause thrombosis or embolism."""),
        _sec("7. Viva Pearls & Must-Draw", """* **Never stop an anticoagulant yourself** *(TOM p769)*.
* **ST elevation first, enzymes and ESR later** *(TOM p768)*."""),
    ], [
        _cmp("Early versus Later Findings (TOM p768)", "Time|Finding", "With the pain|ST segment elevation", "6 hours|Necrosis complete", "Second and third day|Fever of 38 to 39 degrees C", "First week|Leukocytosis and high ESR"),
        _cmp("Dental Timing in Heart Disease (TOM p768-769)", "Condition|Wait", "Recent angina, for general anesthesia or sedation|3 months", "Acute infarct, all procedures|3 weeks, then emergencies only"),
    ], "Heart with a blocked coronary artery and a dead wedge spreading from the inner to the outer wall, beside an ECG with ST elevation.", [
        "Cause of myocardial infarction?|Thrombotic occlusion or prolonged spasm of the coronary vessel [TOM p768]", "Direction of necrosis?|Subendocardial to subpericardial [TOM p768]", "How long does the process take?|6 hours [TOM p768]", "How long an anginal attack means infarction?|Longer than 30 minutes [TOM p768]",
        "Earliest ECG change?|ST segment elevation [TOM p768]", "How often is the ECG characteristic?|Only 80 percent [TOM p768]", "Which enzymes rise?|CPK, SGOT, LDH and AST [TOM p768]", "What is a cold spot?|Poorly perfused myocardium that does not take up the radionuclide [TOM p769]",
        "Dose of prophylactic lidocaine?|10 percent, 4 to 6 mg/kg IM in the deltoid [TOM p769]", "Dose of nitroglycerine?|0.3 to 0.4 mg every 5 to 10 minutes [TOM p769]", "Dose of morphine?|15 mg subcutaneously [TOM p769]", "Dose of heparin?|2000 to 5000 units every 6 to 8 hours [TOM p769]",
        "How long is dental treatment deferred?|3 weeks [TOM p769]", "Danger of stopping anticoagulants suddenly?|Thrombosis or embolism [TOM p769]"]),

    _topic("rheumatic_fever", "Rheumatic Fever and Rheumatic Heart Disease", _LONG, [
        "Follows streptococcal infection by 1 to 3 weeks (TOM p769).",
        "6 to 16 years, peak 8 years (TOM p769).",
        "Major: carditis, polyarthritis, chorea, subcutaneous nodule, erythema marginatum, ECG change (TOM p769).",
        "Salicylates are almost specific for the pain (TOM p770).",
        "Benzathine penicillin G 1.2 million units monthly (TOM p770)."
    ], "Fever within 3 months of a dental procedure in a rheumatic patient goes to the physician, not to the dentist's prescription pad (TOM p770).", [
        _lq([("L", "Describe the clinical features, diagnostic criteria, management and dental considerations of rheumatic fever."),
             ("S", "(a) Jones criteria; (b) Prophylaxis of rheumatic fever; (c) Dental care in rheumatic heart disease."),
             ("B", "(1) Chorea; (2) Erythema marginatum; (3) Peak age of rheumatic fever.")],
            [("Rheumatic fever", "It is an inflammatory complication that may follow group of streptococcal infection; manifested by one or more of the following arthritis, carditis and chorea.", "TOM p769")]),
        _sec("2. Onset and Clinical Features", """### Presentation *(TOM p769)*
* Comes **1 to 3 weeks** after the streptococcal infection. **6 to 16 years, peak at 8.**
* **Symptoms:** sore throat, temperature of **38 to 39 degrees C**, **chorea** (involuntary movement), symptoms of acute carditis.
* **Joints:** successive joints become red, tender and painful: wrists, ankles, elbows, knees.
* **Signs:** subcutaneous nodules, murmur, erythema marginatum, epistaxis, abdominal pain."""),
        _sec("3. Diagnosis", """### Table 30.1 *(TOM p769)*
The table is headed **Dukes** diagnostic criteria for rheumatic heart disease; the text calls them the **Jones criteria** and asks for **at least two major criteria** *(TOM p770)*.

| Major | Minor |
| :--- | :--- |
| Carditis | Fever |
| Polyarthritis | Arthralgia |
| Chorea | Previous rheumatic fever or rheumatic heart disease |
| Subcutaneous nodule | Raised ESR and positive C-reactive protein |
| Erythema marginatum | Protein raised |
| Characteristic ECG change *(listed as major in this book; the usual Jones list puts it under minor: extra)* | |

**History:** a preceding streptococcal infection, with arthritis and carditis predominating."""),
        _sec("4. Management", """### Treatment and Prophylaxis *(TOM p770)*
* **Bed rest and sedation** in the acute episode.
* **Salicylates** are almost specific for the pain.
* **Prophylaxis against beta hemolytic streptococci**, one of:
  * benzathine penicillin G **1.2 million units** by injection once a month
  * oral penicillin **200,000 units** twice daily
  * sulfadiazine **1 g** by mouth once a day
* Stopped after **20 to 39 years** of age *(as printed)*."""),
        _sec("5. Dental Considerations", """### Preventing Bacteremia and Endocarditis *(TOM p770)*
1. **History** of rheumatic fever and mitral valve prolapse. If present, give **prophylactic antibiotics** before the procedure.
2. **Chlorhexidine** mouth rinse immediately before treatment.
3. Keep the procedure **atraumatic**.
4. **Febrile illness within 3 months:** refer to a physician."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Jones is rheumatic fever; Duke is infective endocarditis. The heading of Table 30.1 mixes them** *(TOM p769-771)*.
* **Joints are attacked one after another** *(TOM p769)*."""),
    ], [
        _cmp("Rheumatic Fever versus Infective Endocarditis (TOM p769-772)", "Feature|Rheumatic fever|Infective endocarditis", "Nature|Inflammatory reaction after infection|Bacteria growing on the valve", "Age|6 to 16 years|Middle age", "Criteria|Jones|Duke", "Drug|Salicylates, penicillin prophylaxis|High dose penicillin with gentamicin"),
        _cmp("Major versus Minor Criteria (TOM p769)", "Major|Minor", "Polyarthritis|Arthralgia", "Carditis|Previous rheumatic fever", "Chorea|Fever", "Subcutaneous nodule|Raised ESR and C-reactive protein"),
    ], "A child's outline with the major criteria marked on heart, joints, hands, skin and elbows, with an ECG strip.", [
        "When does rheumatic fever follow the infection?|1 to 3 weeks [TOM p769]", "Peak age?|8 years [TOM p769]", "What is chorea?|Involuntary movement [TOM p769]", "Which joints are involved?|Wrist, ankles, elbows and knees [TOM p769]",
        "Name the major criteria in Table 30.1.|Carditis, polyarthritis, chorea, subcutaneous nodule, erythema marginatum and characteristic ECG change [TOM p769]", "Is arthralgia major or minor?|Minor [TOM p769]", "How many major criteria does the text ask for?|At least two [TOM p770]", "Drug almost specific for the pain?|Salicylates [TOM p770]",
        "Monthly prophylaxis?|Benzathine penicillin G 1.2 million units [TOM p770]", "Oral penicillin dose?|200,000 units twice daily [TOM p770]", "Sulfadiazine dose?|1 g once a day [TOM p770]", "Which mouth rinse is used before treatment?|Chlorhexidine [TOM p770]", "Fever within 3 months of treatment?|Refer to a physician [TOM p770]"]),

    _topic("hypertension", "Hypertension", _LONG, [
        "Commonest significant medical condition in dental practice; normal 120/80 (TOM p770).",
        "Diastolic 90, 100, 110 and 120 start stages I to IV (TOM p770).",
        "Primary (essential) and secondary (renal, pheochromocytoma, adrenal, CNS) (TOM p770).",
        "Drug effects: nifedipine gingival enlargement, lichenoid reaction, scalded mouth, xerostomia (TOM p770).",
        "Limit epinephrine; control pain and anxiety (TOM p770-771)."
    ], "Measure the blood pressure at every visit. The dentist is often the first to find hypertension (TOM p770).", [
        _lq([("L", "Classify hypertension. Describe its clinical features, oral effects of drugs and dental management."),
             ("S", "(a) Stages of hypertension; (b) Dental considerations of hypertension (TB); (c) Oral side effects of antihypertensive drugs."),
             ("B", "(1) Scalded mouth syndrome; (2) Odontalgia in hypertension; (3) Secondary hypertension.")],
            [("Hypertensive crisis", "Hypertensive crisis is a sudden rise of arterial blood pressure to a very high level (160/100 or 250/150 mm Hg) with clinical and pathological manifestations.", "TOM p770")], _BOOK),
        _sec("2. Stages", """### Four Stages *(TOM p770)*

| Stage | Diastolic (mm Hg) | Systolic (mm Hg) |
| :--- | :--- | :--- |
| **I, mild** | 90 to 99 | 140 to 160 |
| **II, moderate** | 100 to 109 | 160 to 170 |
| **III, severe** | 110 to 119 | 170 to 190 |
| **IV, very severe (malignant)** | More than 120 | 190 |"""),
        _sec("3. Types and Causes", """### Primary and Secondary *(TOM p770)*
* **Primary (essential, idiopathic):** hereditary or environmental: high sodium intake, excess alcohol, inactivity, smoking, stress.
* **Secondary:** renal parenchymal disease, renal artery disease, pheochromocytoma, adrenal cortical hyperfunction, central nervous system lesion."""),
        _sec("4. Clinical Features", """### Symptoms and Signs *(TOM p770)*
* **Occipital headache**, dizziness, nausea, vomiting, malaise, shortness of breath, nose bleed, sometimes chest pain. In mild forms, extensive bleeding during operation.
* Blood pressure above **160/100**, cardiac enlargement, narrow retinal arterioles.
* May lead to hemorrhage, myocardial infarction, cardiac decompression *(as printed)* and renal failure.
* **Hypertensive crisis** endangers heart, brain and kidney.

### Oral Effects *(TOM p770)*
* **Odontalgia:** hyperemia or congestion of the pulp from the raised pressure.

| Drug | Oral side effect | Management *(TOM p771)* |
| :--- | :--- | :--- |
| **Nifedipine** (calcium channel blocker) | Gingival enlargement | Excellent oral hygiene |
| **Thiazides, methyldopa, propranolol** | Lichenoid reaction | Topical corticosteroid |
| **ACE inhibitors** | Taste impairment; burning mouth (**scalded mouth syndrome**) | |
| **Many antihypertensives** | Xerostomia | Pilocarpine, sugarless mint or gum, less caffeine |"""),
        _sec("5. Dental Significance", """### Why It Matters *(TOM p770)*
* It affects treatment planning, premedication, choice of anesthetic, and duration and extent of the operation.
* **Undetected** hypertension raises the risk of angina, infarction and cerebrovascular accident during dental care.
* Finding it is a valuable service to the patient."""),
        _sec("6. Dental Management", """### Step by Step *(TOM p770-771)*
1. **Identify:** keep equipment to measure blood pressure; check known patients at **each visit**.
2. **Control pain** during and after the procedure.
3. **Reduce stress:** no struggling under inhalation analgesia or general anesthesia; adequate presedation. Very anxious: **diazepam 5 mg or oxazepam 30 mg** the night before and one hour before.
4. **Limit epinephrine:** many also have cardiovascular disease, and it causes vasoconstriction.
5. **Interactions:** NSAIDs reduce the effect of ACE inhibitors. Vasopressors with nonselective beta blockers can provoke a hypertensive episode.
6. **Refer** if the pressure is high.
7. **Emergency extraction:** hospitalize, use local hemostatic measures and premedicate.

### Crisis in the Chair *(TOM p771)*
Semisitting rest, then oxygen, then diazepam very slowly, then the physician. Meanwhile **intravenous frusemide**, and a **10 mL** *(as printed)* **nifedipine capsule** broken and sprinkled under the tongue."""),
        _sec("7. Viva Pearls & Must-Draw", """* **Steps of 10 in the diastolic: 90, 100, 110, 120** *(TOM p770)*.
* **Gingival overgrowth in a hypertensive: ask about nifedipine** *(TOM p770)*."""),
    ], [
        _cmp("Primary versus Secondary Hypertension (TOM p770)", "Feature|Primary|Secondary", "Other name|Essential, idiopathic|None given", "Cause|Heredity, environment|Kidney, pheochromocytoma, adrenal cortex, CNS"),
        _cmp("Drug and Mouth (TOM p770)", "Drug|Effect", "Nifedipine|Gingival enlargement", "Methyldopa, thiazides, propranolol|Lichenoid reaction", "ACE inhibitors|Scalded mouth, taste loss"),
    ], "A blood pressure ladder with the four stages, beside a mouth marked with the four drug effects.", [
        "Normal blood pressure?|120/80 mm Hg [TOM p770]", "Diastolic in stage I?|90 to 99 mm Hg [TOM p770]", "Diastolic in stage III?|110 to 119 mm Hg [TOM p770]", "Other name for stage IV?|Malignant hypertension [TOM p770]", "Other names for primary hypertension?|Essential or idiopathic [TOM p770]",
        "Give causes of secondary hypertension.|Renal disease, pheochromocytoma, adrenal cortical hyperfunction and CNS lesion [TOM p770]", "Typical headache?|Occipital [TOM p770]", "Why does a hypertensive patient have odontalgia?|Hyperemia or congestion of the pulp [TOM p770]", "Drug that enlarges the gingiva?|Nifedipine [TOM p770]",
        "What is scalded mouth syndrome?|Burning mouth caused by ACE inhibitors [TOM p770]", "Why limit epinephrine?|It causes vasoconstriction in patients who often have cardiovascular disease [TOM p771]", "NSAIDs and ACE inhibitors?|NSAIDs reduce their effect [TOM p771]", "Position in a crisis?|Semisitting [TOM p771]", "Oxazepam dose for anxiety?|30 mg the night before and one hour before [TOM p770]"]),

    _topic("infective_endocarditis", "Infective Bacterial Endocarditis", _LONG, [
        "Bacteria of low virulence on damaged endocardium; viridans streptococci from the mouth (TOM p771).",
        "Sterile platelet-fibrin clot is the nidus (TOM p771).",
        "Weakness, weight loss, low-grade fever, petechiae of conjunctiva and oral mucosa (TOM p771).",
        "Duke: 2 major, or 1 major with 3 minor, or 5 minor (TOM p771-772).",
        "Penicillin 20,000,000 units with gentamicin for 2 weeks (TOM p772)."
    ], "Unexplained fever for a week in a patient with valve disease is endocarditis until excluded (TOM p771).", [
        _lq([("L", "Describe the pathogenesis, clinical features, diagnosis, management and prevention of infective endocarditis."),
             ("S", "(a) Duke criteria; (b) The mouth as a source of endocarditis; (c) Prevention of endocarditis in dental practice."),
             ("B", "(1) Vegetation; (2) Oral bacteremia; (3) Osler's nodes and Janeway lesions.")]),
        _sec("2. Pathogenesis", """### From Mouth to Valve *(TOM p771)*
Most cases are bacterial; some are **mycotic**. Dental cases are caused by bacteria of **low virulence** that slowly attack a **damaged endocardium** (subacute bacterial endocarditis).

1. A dental procedure releases bacteria into the blood, mostly **viridans streptococci**, especially with poor oral hygiene and extraction.
2. In a normal person the blood soon becomes sterile.
3. On a damaged heart surface there is a **sterile platelet-fibrin clot**, which is the **nidus** for bacterial growth.
4. The friable vegetations shed bacteria and **septic emboli**.

**Organisms:** alpha hemolytic streptococci, enterococci, pneumococci, staphylococci, group A streptococci.

**Consequences:** impaired valve function, congestive heart failure, myocardial abscess, infected emboli in brain, kidney and spleen."""),
        _sec("3. Predisposing Factors", """### Who Is at Risk *(TOM p771)*
* Rheumatic or congenital cardiac or vascular defect, bicuspid aortic valve, luetic (syphilitic) aortic valve disease *(printed leutic)*, idiopathic hypertrophic subaortic stenosis, mitral valve prolapse.
* Surgical correction of a congenital valvular defect within **6 months**.
* Hypertrophic cardiomyopathy.
* Surgical trauma and dental extraction are commonly related in time to the onset."""),
        _sec("4. Clinical Features", """### Presentation *(TOM p771)*
* Any age, most common in **middle age**.
* Progressive weakness, loss of weight, dyspnea, anorexia, muscle and joint pains, **low-grade fever**.
* **Petechiae in the conjunctiva and oral mucosa** from septic emboli.
* Larger emboli lodge in spleen, kidney, lungs and brain."""),
        _sec("5. Diagnosis", """### When to Suspect *(TOM p771)*
Valvular disease with **unexplained fever for a week or more**, embolic phenomena or unexplained anemia. Often made by excluding other conditions.

### Duke Criteria, Table 30.2 *(TOM p771)*

| Major | Minor |
| :--- | :--- |
| **1. Positive blood culture:** typical organisms from two separate cultures, or persistently positive cultures (more than 12 hours apart), or all of 3 or 3 of 4 cultures drawn at least 1 hour apart | **1.** Predisposing cardiac condition or intravenous drug use |
| **2. Endocardial involvement:** positive echocardiogram or new valvular regurgitation | **2.** Fever above 38 degrees C (100.4 degrees F) |
| | **3. Vascular:** major arterial emboli, septic pulmonary infarcts, mycotic aneurysm, intracranial hemorrhage, conjunctival hemorrhages, **Janeway lesions** |
| | **4. Immunologic:** glomerulonephritis, **Osler's nodes, Roth spots**, rheumatoid factor |
| | **5. Microbiologic:** positive culture that does not meet the major criterion, or serology of active infection |
| | **6.** Echocardiogram consistent with endocarditis but not meeting the major criterion |

**Diagnosis is established** with **2 major**, or **1 major and 3 minor**, or **5 minor** criteria *(TOM p772)*."""),
        _sec("6. Management", """### Treatment *(TOM p772)*
* **Penicillin 20,000,000 units with gentamicin for 2 weeks.**
* **Early removal of the infected valve** with sterile replacement."""),
        _sec("7. Dental Considerations and Prevention", """### The Mouth as Source *(TOM p772)*
* The **gingival sulcus** is an important entry point. **Cautery of the gingival crevice** before extraction markedly reduces transient bacteremia.
* Foci of infection cause bacteremia even without a dental procedure.

### Prevention *(TOM p772)*
1. History of rheumatic fever, valvular disease or murmur.
2. **Prophylactic antibiotic** when a predisposing heart disease is present (procedures and doses: see the topic on antibiotic prophylaxis).
3. Consult the physician if the history is doubtful. Tell every patient at risk to report a **febrile illness within 3 months**.
4. **Antibacterial mouthwash** just before treatment.
5. **Atraumatic** technique."""),
        _sec("8. Viva Pearls & Must-Draw", """* **Damaged valve plus bacteremia equals endocarditis; either alone is not enough** *(TOM p771)*.
* **2, then 1 and 3, then 5: the Duke count** *(TOM p772)*."""),
    ], [
        _cmp("Vascular versus Immunologic Signs (TOM p771)", "Vascular|Immunologic", "Janeway lesions|Osler's nodes", "Conjunctival hemorrhage|Roth spots", "Mycotic aneurysm, emboli|Glomerulonephritis, rheumatoid factor"),
        _cmp("Normal versus Damaged Valve After Bacteremia (TOM p771)", "Valve|What happens", "Normal|Blood becomes sterile after a transient phase", "Damaged|Bacteria grow on the platelet-fibrin clot"),
    ], "Four steps: bleeding gingiva, bacteria in the vessel, clot on a damaged valve, emboli to brain, kidney and spleen.", [
        "Which organism causes most oral bacteremia?|Viridans streptococci [TOM p771]", "What is the nidus?|A sterile platelet-fibrin clot on the damaged surface [TOM p771]", "Is endocarditis always bacterial?|No, it may be mycotic [TOM p771]", "Commonest age?|Middle age [TOM p771]",
        "Oral sign?|Petechial hemorrhage from septic emboli [TOM p771]", "When do you suspect it?|Valve disease with unexplained fever for a week or more [TOM p771]", "Two major Duke criteria?|Positive blood culture and endocardial involvement [TOM p771]", "Which group are Osler's nodes in?|Immunologic, minor [TOM p771]",
        "Which group are Janeway lesions in?|Vascular, minor [TOM p771]", "How many criteria confirm it?|2 major, or 1 major and 3 minor, or 5 minor [TOM p772]", "Antibiotic treatment?|Penicillin 20,000,000 units with gentamicin for 2 weeks [TOM p772]", "Main entry point in the mouth?|Gingival sulcus [TOM p772]",
        "What reduces bacteremia before extraction?|Cautery of the gingival crevice and an antibacterial rinse [TOM p772]", "How soon after repair is a patient still at risk?|Within 6 months [TOM p771]"]),

    _topic("cardiac_failure", "Congestive Cardiac Failure", _LONG, [
        "The heart cannot maintain an output sufficient for the body (TOM p772).",
        "Low output: lesion in the heart. High output: extra cardiac condition (TOM p772).",
        "Breathlessness, blood-tinged sputum, pitting edema, raised jugular venous pressure (TOM p772).",
        "Digoxin, diuretics, vasodilators, oxygen, bed rest (TOM p772-773).",
        "Chair emergency: sit up, 100 percent oxygen, frusemide and aminophylline (TOM p773)."
    ], "Blue lips and swollen ankles in the waiting room are reasons to keep the chair upright (TOM p772-773).", [
        _lq([("L", "Define congestive cardiac failure. Describe its classification, causes, features, management and dental considerations."),
             ("S", "(a) High output and low output failure; (b) Acute pulmonary edema in the dental office."),
             ("B", "(1) First line drug in cardiac failure; (2) Oral sign of cardiac failure.")],
            [("Congestive cardiac failure", "It is the condition where the heart fails to maintain an output sufficient for the needs of the body.", "TOM p772")]),
        _sec("2. Classification and Causes", """### Two Kinds *(TOM p772)*

| Type | Mechanism | Causes |
| :--- | :--- | :--- |
| **Low output** | Primary lesion of the heart reduces contractility and output | Ischemic, rheumatoid *(as printed)* and congenital heart disease, cardiomyopathy, valvular endocarditis; hypertension, aortic aneurysm |
| **High output** | No primary heart lesion; an extra cardiac condition raises the workload | Thyrotoxicosis, anemia, hypoproteinemia, beriberi, AV fistula, cirrhosis |"""),
        _sec("3. Clinical Features", """### Presentation *(TOM p772)*
* **Symptoms:** breathlessness after moderate exertion, chronic productive cough with **blood-tinged sputum**, wheezing, bronchospasm, dyspnea, anorexia.
* **Signs:** **pitting edema** of the legs, generalized edema, enlarged liver, congested neck veins, **raised jugular venous pressure**.
* **Mouth:** **cyanosis of lips, tongue and oral mucosa**.
* **Diagnosis** is clinical: breathlessness, generalized edema and raised jugular venous pressure."""),
        _sec("4. Management", """### Treatment *(TOM p772-773)*
1. **Complete bed rest.**
2. **Digoxin**, the first line drug.
3. **Diuretics**, because sodium and water are always retained.
4. **Vasodilators**, for example nitroprusside **5 to 10 mg/min** *(as printed; check the unit)*.
5. **Oxygen**.
6. **Massage of the legs** to maintain peripheral circulation."""),
        _sec("5. Dental Considerations", """### Acute Pulmonary Edema in the Chair *(TOM p773)*
1. Watch for the early sign: **cyanosis of lips and tongue**.
2. **Sitting or semisitting** position.
3. **100 percent oxygen.**
4. Injection **frusemide and aminophylline**.
5. Call a **physician** at once."""),
        _sec("6. Viva Pearls & Must-Draw", """* **High output failure is a normal heart asked to do too much** *(TOM p772)*.
* **Do not lay the patient flat** *(TOM p766, p773)*."""),
    ], [
        _cmp("Low versus High Output Failure (TOM p772)", "Feature|Low output|High output", "Heart lesion|Present|Absent at first", "Cardiac output|Reduced|Increased", "Example|Ischemic heart disease|Thyrotoxicosis, anemia"),
    ], "Outline of a patient sitting up, marked with cyanosed lips, raised neck veins, large liver and pitting ankle edema.", [
        "Define congestive cardiac failure.|The heart fails to maintain an output sufficient for the needs of the body [TOM p772]", "What is low output failure?|A primary heart lesion reduces contractility and output [TOM p772]", "What is high output failure?|An extra cardiac condition raises the workload and the output [TOM p772]",
        "Name causes of high output failure.|Thyrotoxicosis, anemia, hypoproteinemia, beriberi, AV fistula and cirrhosis [TOM p772]", "Type of edema?|Pitting, in the legs [TOM p772]", "Sputum?|Blood-tinged [TOM p772]", "Which venous sign?|Raised jugular venous pressure [TOM p772]", "Oral sign?|Cyanosis of lips, tongue and mucosa [TOM p772]",
        "First line drug?|Digoxin [TOM p772]", "Why give diuretics?|Sodium and water are retained [TOM p773]", "Position in pulmonary edema?|Sitting or semisitting [TOM p773]", "Injections for acute pulmonary edema?|Frusemide and aminophylline [TOM p773]"]),

    _topic("congenital_heart", "Congenital Heart Disease and Coarctation of the Aorta", _LONG, [
        "Commoner in children than rheumatic disease (TOM p773).",
        "Persistent ductus, atrial septal defect, ventricular septal defect, pulmonary stenosis (TOM p773).",
        "Bluish red mucosa, gingivitis, fissured tongue, delayed eruption, skimmed milk teeth (TOM p773).",
        "No epinephrine retraction cord; antibiotic cover (TOM p773).",
        "Coarctation: large mandibular arteries; arterial bleeding after extraction (TOM p773-774)."
    ], "Before an extraction in a young hypertensive with funnel-shaped incisor pulps, think of coarctation: the socket may bleed from an artery (TOM p774).", [
        _lq([("L", "Describe the types, oral manifestations and dental management of congenital heart disease."),
             ("S", "(a) Oral manifestations of congenital heart disease; (b) Coarctation of the aorta; (c) Persistent ductus arteriosus."),
             ("B", "(1) Skimmed milk teeth; (2) Atrial septal defect.")],
            [("Coarctation of aorta", "It is a developmental anomaly characterized by marked diminution in the caliber of aortic arch, just distal to where the left subclavian artery arises.", "TOM p773")]),
        _sec("2. General Features and Types", """### Children *(TOM p773)*
Breathlessness, inability to thrive, growth retardation, **central cyanosis**.

| Defect | What happens | Features |
| :--- | :--- | :--- |
| **Persistent ductus arteriosus** | The fetal channel to the aorta stays open; blood recirculates through the lungs and loads the heart | Commoner in women; growth retardation, dyspnea, cyanosis, cardiac failure; surgery in some |
| **Atrial septal defect** | Shunt from the left atrium to the right side; right heart and pulmonary artery enlarge | Females more; dyspnea, cardiac failure, arrhythmia; surgical closure |
| **Ventricular septal defect** | | Usually asymptomatic |
| **Pulmonary stenosis** | Alone, or with a septal defect | If large: dyspnea, fatigue, syncope |"""),
        _sec("3. Oral Manifestations", """### In the Mouth *(TOM p773)*
* **Bluish red mucosa** with severe marginal gingivitis and bleeding.
* **Tongue:** deeply fissured and edematous.
* **Delayed eruption** of both dentitions; **enamel hypoplasia**.
* **Skimmed milk appearance:** bluish white teeth, with vasodilatation in the pulps."""),
        _sec("4. Management and Dental Considerations", """### Care *(TOM p773)*
* Diagnosis is clinical: bluish mucosa with the symptoms of the defect.
* **Antibiotic prophylaxis** for operative procedures; **cardiac surgery** corrects the anomaly.
* **Adequate analgesia; avoid general anesthesia.**
* **Conscious sedation with nitrous oxide** if the physician approves.
* **Avoid gingival retraction cord containing epinephrine.**"""),
        _sec("5. Coarctation of the Aorta", """### A Narrow Aortic Arch *(TOM p773-774)*
* Marked narrowing just distal to the origin of the **left subclavian artery**.
* **Secondary hypertension**; cerebral aneurysm with hemorrhage.
* **Mouth:** marked enlargement of the **mandibular arteries** and their branches to the teeth. **Arterial hemorrhage follows extraction.**
* **Pulps of the four maxillary incisors** enlarged and funnel-shaped, filling much of crown and root."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Blue gums and milky teeth in a small child: ask about the heart** *(TOM p773)*.
* **The book sends the blood in coarctation through the mandibular arteries** *(TOM p774)*."""),
    ], [
        _cmp("Atrial Septal Defect versus Persistent Ductus (TOM p773)", "Feature|Atrial septal defect|Persistent ductus", "Site|Between the atria|Ductus arteriosus, open after birth", "Effect|Right heart enlarges|Blood recirculates through the lungs", "Sex|Females more|Commoner in women", "Treatment|Surgical closure|Surgery in some cases"),
        _cmp("Congenital Heart Disease versus Coarctation in the Mouth (TOM p773-774)", "Feature|Congenital heart disease|Coarctation", "Pulp|Vasodilatation, skimmed milk crown|Funnel-shaped, in maxillary incisors", "Bleeding|Gingival|Arterial, after extraction"),
    ], "Aortic arch with the narrow segment just beyond the left subclavian artery, and an incisor with a wide funnel-shaped pulp.", [
        "What is persistent ductus arteriosus?|Failure of the ductus arteriosus to close [TOM p773]", "Which side enlarges in atrial septal defect?|The right side of the heart and the pulmonary artery [TOM p773]", "Which defect is usually asymptomatic?|Ventricular septal defect [TOM p773]", "Color of the oral mucosa?|Bluish red [TOM p773]",
        "What are skimmed milk teeth?|Bluish white teeth with vasodilated pulps [TOM p773]", "Eruption in congenital heart disease?|Delayed in both dentitions [TOM p773]", "Tongue?|Deeply fissured and edematous [TOM p773]", "Which retraction cord is avoided?|One containing epinephrine [TOM p773]",
        "General anesthesia?|Avoid it [TOM p773]", "Site of coarctation?|Just distal to the left subclavian artery [TOM p773]", "Danger of extraction in coarctation?|Arterial hemorrhage [TOM p774]", "Pulp change in coarctation?|Enlarged funnel-shaped pulps of the maxillary incisors [TOM p774]", "Pressure change in coarctation?|Secondary hypertension [TOM p773]"]),

    _topic("bronchial_asthma", "Bronchial Asthma", _LONG, [
        "Reversible spasm of bronchial smooth muscle; 4 to 5 percent of people (TOM p774).",
        "Extrinsic (allergic), intrinsic (nonallergic), mixed, status asthmaticus (TOM p774).",
        "Wheeze, cough, labored breathing; ends with a thick mucous plug (TOM p774).",
        "Terbutaline and similar drugs first; aminophylline, steroids, cromolyn, omalizumab (TOM p774).",
        "In the chair: stop, position, 0.5 mL of 1:1000 adrenaline, aerosol, oxygen (TOM p775)."
    ], "Ask the patient to bring the inhaler. The dental chair itself can start an attack (TOM p774).", [
        _lq([("L", "Describe the types, predisposing factors, clinical features, management and dental considerations of bronchial asthma."),
             ("S", "(a) Status asthmaticus; (b) Extrinsic and intrinsic asthma; (c) Acute asthma in the dental chair."),
             ("B", "(1) Omalizumab; (2) Drugs that can start asthma; (3) Position in asthma.")],
            [("Bronchial asthma", "It is initially a spontaneously, reversible, spasmodic contraction of the smooth muscles of bronchi resulting in bronchiolar narrowing.", "TOM p774"), ("Status asthmaticus", "It is persistent exacerbation of asthma.", "TOM p774")]),
        _sec("2. Types and Triggers", """### Four Types *(TOM p774)*

| Type | Triggers |
| :--- | :--- |
| **Extrinsic (allergic)** | **Air:** house dust, feathers, animal dander, furniture stuffing, fungal spores, pollens. **Food:** cow's milk, eggs, fish, chocolate, shellfish, tomatoes. **Drugs:** penicillin, vaccines, aspirin. Family and atopic history (hay fever, rose fever, eczema) |
| **Intrinsic (nonallergic, idiopathic, infective)** | Respiratory infection, usually viral; prolonged exercise; emotional stress, including the dental office |
| **Mixed** | Both |
| **Status asthmaticus** | Persistent exacerbation |

As the attack goes on, **mucosal edema and inflammatory infiltrate** add to the resistance."""),
        _sec("3. Clinical Features", """### The Attack *(TOM p774)*
* Commoner in children, especially **boys**; also older people.
* Fullness in the chest, then **wheezing, coughing, labored breathing**, sneezing, gasping.
* **Severe:** anxious and agitated, heart rate **130 per minute**, cyanosed lips, perspiration, flushed face and upper torso. Easier sitting or standing with chest, shoulders and head fixed.
* **End of attack:** intense cough with a **thick, tenacious mucous plug**, then relief.

| Form | Course |
| :--- | :--- |
| **Extrinsic** | Starts within minutes of exposure; fewer attacks through adolescence, may disappear |
| **Intrinsic** | More fulminant and severe, poorer prognosis, signs persist between attacks |
| **Status asthmaticus** | Persists in spite of drugs for hours or days. Fatigue, dehydration, severe hypoxia, cyanosis, peripheral vascular shock, drug intoxication. Death from **respiratory acidosis** |"""),
        _sec("4. Diagnosis", """### Tests *(TOM p774)*
Symptoms, **pulmonary function test**, expiratory wheeze in the attack. **Raised total IgE and specific IgE.**"""),
        _sec("5. Management", """### Drugs *(TOM p774)*

| Drug | Action |
| :--- | :--- |
| **Terbutaline, isoproterenol, metaproterenol** | First line; dilate and prevent bronchial constriction |
| **Aminophylline, theophylline** | Inhibit breakdown of cyclic AMP |
| **Hydrocortisone, prednisone** | Lessen the antigen-antibody reaction; inhaled steroid is combined with a bronchodilator |
| **Omalizumab** | Recombinant humanized monoclonal **anti-IgE** antibody; lowers serum IgE |
| **Cromolyn sodium** | Protects mast cells |
| **Antihistamines** | Printed as useful because they dry and obstruct *(doubtful; see the Viva PDF)* |

**Emergency:** inhale **0.1 mg isoproterenol** or **1:1000 epinephrine** by nebulizer, or inject **0.1 mL of 1:1000 epinephrine**. Oxygen by nasal catheter. **5 percent glucose in water** for hydration."""),
        _sec("6. Dental Considerations", """### Planning *(TOM p774-775)*
* Patient brings the inhaler. **Avoid inhalation anesthetics or analgesics:** they may start an attack.
* Seasonal asthma: treat in the quiet season. **Steroid users may need more steroid.**

### Attack in the Chair *(TOM p775)*
1. **Stop** and let the patient take any comfortable position.
2. **0.5 mL of 1:1000 adrenaline** subcutaneously or intramuscularly; steroid if prolonged.
3. **Aerosol spray:** relief within seconds.
4. **Oxygen** by full face mask, nasal hood or cannula."""),
        _sec("7. Viva Pearls & Must-Draw", """* **Extrinsic improves with age, intrinsic does not** *(TOM p774)*.
* **Aspirin and penicillin can both start an attack** *(TOM p774)*."""),
    ], [
        _cmp("Extrinsic versus Intrinsic Asthma (TOM p774)", "Feature|Extrinsic|Intrinsic", "Trigger|Allergen|Infection, exercise, emotion", "Family history|Positive|Not a feature", "Severity|Less severe with age|More fulminant", "Prognosis|May disappear|Poorer"),
        _cmp("Two Epinephrine Doses in the Book (TOM p774-775)", "Place|Dose of 1:1000", "General emergency management|0.1 mL by injection, or nebulized", "Attack in the dental chair|0.5 mL subcutaneous or intramuscular"),
    ], "Two bronchiole sections: normal, and asthmatic with thick muscle, edematous mucosa and a mucous plug.", [
        "How common is asthma?|4 to 5 percent of the population [TOM p774]", "Other name for extrinsic asthma?|Allergic asthma [TOM p774]", "Triggers of intrinsic asthma?|Infection, exercise and emotional stress [TOM p774]", "Three drugs that can trigger extrinsic asthma?|Penicillin, vaccines and aspirin [TOM p774]",
        "How does an attack end?|Intense coughing with a thick mucous plug, then relief [TOM p774]", "Heart rate in a severe attack?|130 per minute [TOM p774]", "Cause of death in status asthmaticus?|Respiratory acidosis [TOM p774]", "Which immunoglobulin is raised?|IgE [TOM p774]", "What is omalizumab?|A humanized monoclonal anti-IgE antibody [TOM p774]",
        "Action of xanthines?|They inhibit breakdown of cyclic AMP [TOM p774]", "Action of cromolyn sodium?|It protects mast cells [TOM p774]", "Which anesthetics are avoided?|Inhalation anesthetics [TOM p774]", "Adrenaline dose in the chair?|0.5 mL of 1:1000 SC or IM [TOM p775]", "First step in the chair?|Stop the procedure and position the patient comfortably [TOM p775]"]),

    _topic("copd_foreign_bodies", "Chronic Obstructive Pulmonary Disease and Pulmonary Foreign Bodies", _LONG, [
        "COPD: chronic bronchitis and emphysema; smoking is the commonest cause (TOM p775).",
        "Chronic bronchitis: productive cough 3 months a year for over 2 consecutive years (TOM p775).",
        "Pink puffer: emphysema. Blue bloater: chronic bronchitis (TOM p775).",
        "Dental: upright, short visits, no rubber dam, no general anesthesia (TOM p775).",
        "Foreign bodies: dentures are radiolucent; prevent with rubber dam or throat pack (TOM p776)."
    ], "The rubber dam is avoided in COPD but is the best protection against an inhaled foreign body. Know which patient you have (TOM p775-776).", [
        _lq([("L", "Describe the types, clinical features, management and dental considerations of chronic obstructive pulmonary disease."),
             ("S", "(a) Pink puffer and blue bloater; (b) Pulmonary foreign bodies in dentistry."),
             ("B", "(1) Definition of chronic bronchitis; (2) Alpha 1-antitrypsin; (3) Why a denture is missed on a radiograph.")],
            [("Chronic obstructive pulmonary disease", "It is characterized by airway obstruction and breathlessness.", "TOM p775"),
             ("Chronic bronchitis", "It is defined as a condition in which there is mucus producing cough present, for at least 3 months of the year, for more than 2 consecutive years", "TOM p775"),
             ("Emphysema", "It is dilatation of air spaces distal to terminal bronchioles with destruction of alveoli reducing alveolar surface area for respiratory exchange.", "TOM p775")]),
        _sec("2. Causes", """### Why It Develops *(TOM p775)*
**Smoking** (commonest); chronic recurrent infection, air pollution, occupational inhalants; rarely, lack of **alpha 1-antitrypsin** (emphysema)."""),
        _sec("3. Clinical Features", """### Two Pictures *(TOM p775)*
* **Early morning mucoid cough**, purulent in exacerbation.
* **Pink puffer (printed pink panter), emphysema:** hyperventilation keeps the blood gases normal; vasodilatation makes the patient pink, "due to CO2 retention" *(as printed)*.
* **Blue bloated, chronic bronchitis:** cannot keep up hyperventilation and becomes hypoxic. **Central cyanosis, ankle edema and raised jugular venous pressure of cor pulmonale**; wheeze, dyspnea, cough.
* **Cutaneous vasculitis** in some cases of emphysema. **Late:** blood-tinged sputum and fever."""),
        _sec("4. Management", """### Treatment *(TOM p775)*
* **Stop smoking.**
* **Bronchodilators:** ipratropium bromide, oxitropium, theophylline.
* **Antibiotic at the first sign of chest infection:** amoxicillin, trimethoprim or tetracycline.
* **Oxygen:** intermittent in chronic disease, continuous in an acute exacerbation."""),
        _sec("5. Dental Considerations in COPD", """### In the Chair *(TOM p775)*
1. **Upright**; lying flat causes breathlessness.
2. **Avoid rubber dam:** partial airway obstruction is badly tolerated.
3. **Short sessions**, because of cough, wheeze and dyspnea.
4. **Inhalation analgesia** only if necessary, with an anesthesiologist. **Avoid general anesthesia.**
5. **Theophylline interactions:** care with epinephrine, erythromycin and clindamycin."""),
        _sec("6. Pulmonary Foreign Bodies", """### Recognition *(TOM p776)*
* **Sudden violent coughing, shortness of breath, chest pain**; obstruction of the main passage causes cyanosis and asphyxia.
* **Dental sources:** part of a tooth, restoration, operating instrument, lost prosthesis.
* **Dentures are an important indirect cause:** they impair tactile sense, so a bone passes the point of reflex recovery before it is felt. They can also become embedded in soft tissue or block the airway or food passage, as in car accidents.
* **Denture material is radiolucent**, so the film may miss it.

### Prevention *(TOM p776)*
**Rubber dam or throat pack** almost entirely removes the risk. Take dentures out during **sleep, unconsciousness and before surgery**."""),
        _sec("7. Viva Pearls & Must-Draw", """* **Pink puffs, blue bloats: emphysema, then bronchitis** *(TOM p775)*.
* **3 months, 2 years: the definition of chronic bronchitis** *(TOM p775)*."""),
    ], [
        _cmp("Pink Puffer versus Blue Bloater (TOM p775)", "Feature|Pink puffer|Blue bloater", "Disease|Emphysema|Chronic bronchitis", "Breathing|Hyperventilation maintained|Not maintained", "Blood gas|Near normal|Hypoxic", "Signs|Pink|Central cyanosis, ankle edema, raised jugular pressure"),
        _cmp("Rubber Dam (TOM p775-776)", "Situation|Use", "COPD|Avoid", "Risk of inhaling an instrument or tooth|Use; or a throat pack"),
    ], "Normal alveoli against large emphysematous air spaces, with a pink and a blue patient beside them.", [
        "Commonest cause of COPD?|Smoking [TOM p775]", "Define chronic bronchitis.|Mucus producing cough for at least 3 months a year for more than 2 consecutive years [TOM p775]", "Enzyme deficiency in emphysema?|Alpha 1-antitrypsin [TOM p775]", "Which disease gives the pink puffer?|Emphysema [TOM p775]",
        "Which disease gives the blue bloated look?|Chronic bronchitis [TOM p775]", "Name three bronchodilators.|Ipratropium bromide, oxitropium and theophylline [TOM p775]", "Chair position in COPD?|Upright [TOM p775]", "Why no rubber dam in COPD?|Partial airway obstruction is poorly tolerated [TOM p775]",
        "Which drugs interact with theophylline?|Epinephrine, erythromycin and clindamycin [TOM p775]", "Classic symptoms of a pulmonary foreign body?|Sudden violent cough, breathlessness and chest pain [TOM p776]", "Why do denture wearers swallow bones?|The denture impairs tactile sense [TOM p776]", "Why may a denture be missed on a radiograph?|It is radiolucent [TOM p776]",
        "How is inhalation prevented?|Rubber dam or throat pack [TOM p776]", "When are dentures removed?|Sleep, unconsciousness and before surgery [TOM p776]"]),

    _topic("renal_failure", "Renal Failure and Uremia", _LONG, [
        "Causes: glomerulonephritis, pyelonephritis (E. coli), hemolytic uremic condition, diabetes and others (TOM p776).",
        "90 percent of renal patients have oral manifestations (TOM p776).",
        "Ammonia taste, xerostomia, uremic stomatitis, low caries, enamel hypoplasia, loss of lamina dura (TOM p776).",
        "Dialyze before surgery; control bleeding; protect the access arm (TOM p777).",
        "Avoid NSAIDs, tetracycline, steroids, phenacetin, benzyl penicillin (TOM p777)."
    ], "A mouth with little hygiene, much sugar and almost no caries suggests a high salivary urea (TOM p776).", [
        _lq([("L", "Describe the etiology, clinical features, oral manifestations and dental management of a patient with renal failure."),
             ("S", "(a) Oral manifestations of renal failure; (b) Uremic stomatitis; (c) Drugs avoided in dialysis patients."),
             ("B", "(1) Uremic frost; (2) Peritoneal dialysis; (3) Uremic thrombopathy.")],
            [("Uremia", "It is a clinical condition caused by the retention of urinary constituents in the blood.", "TOM p778")]),
        _sec("2. Etiology", """### Causes *(TOM p776)*
* **Glomerulonephritis:** streptococcal or non-streptococcal; irreversible. The chronic form progresses slowly but steadily to renal failure or uremia in a few years, or as many as **30 years**.
* **Pyelonephritis:** bacterial, *E. coli*; helped by urinary obstruction, sepsis of bacterial endocarditis or staphylococcal infection. Sudden fever, shaking chills, aching pain in one or both costovertebral areas or flanks, bladder symptoms.
* **Hemolytic uremic condition:** *E. coli*.
* **Others:** polycystic disease, nephrosclerosis, collagen vascular disease, hereditary, diabetic, analgesic abuse, obstructive, gouty and neoplastic nephropathy."""),
        _sec("3. Clinical Features", """### System by System *(TOM p776)*

| System | Features |
| :--- | :--- |
| **Gastrointestinal** | Nausea, vomiting, anorexia, parotitis, gastritis, bleeding |
| **Neuromuscular** | Headache, myoclonic jerks, peripheral neuropathy, paralysis, seizures, asterixis |
| **Blood and immunity** | Normocytic normochromic anemia, coagulation defects, less erythropoietin, lymphocytopenia, infections |
| **Endocrine and metabolic** | Renal osteodystrophy, secondary hyperparathyroidism, impaired growth, loss of libido and sexual function, amenorrhea |
| **Cardiovascular** | Hypertension, congestive heart failure, cardiomyopathy, pericarditis, arrhythmia |
| **Skin** | Pallor, hyperpigmentation, ecchymosis, **uremic frost**, pruritus, reddish brown distal nail beds |

### Uremia *(TOM p778)*
Headache, itching, nausea, convulsions and eventually **coma**. **Urinous breath.**"""),
        _sec("4. Oral Manifestations", """### In the Mouth *(TOM p776, p778)*
* Present in **90 percent** of renal patients in one study.
* **Ammonia taste and smell**, worst in the morning: urea in saliva breaks down to ammonia.
* **Xerostomia:** salivary gland involvement, chemical inflammation, dehydration, mouth breathing.
* **Uremic stomatitis** with an acute rise in BUN:
  * **Erythematopultaceous form:** red mucosa with a thick exudate and pseudomembrane. Removing the membrane exposes dry, red, swollen mucosa.
  * **Ulcerative form:** frank ulceration with a red and pultaceous coat.
* **Low caries activity** despite high sugar intake and poor hygiene, from raised salivary urea nitrogen.
* **Enamel hypoplasia** if disease starts young. **Pulpal narrowing and calcification**, severe tooth erosion.
* **Bleeding tendency:** uremic thrombopathy. **Candidiasis** is more likely.
* **Radiograph:** narrow pulps, loss of **lamina dura**."""),
        _sec("5. Management", """### Medical and Surgical *(TOM p776-777)*
* **Hemodialysis:** removes nitrogenous and toxic products from blood.
* **Peritoneal dialysis:** **1 to 2 liters** of dialysate in the peritoneal cavity for varying times. No risk of air embolism or blood leak.
* **Drugs listed:** gentamicin, penicillin, acetaminophen, codeine, morphine, diazepam, amitriptyline, chlorpheniramine, phenytoin, lidocaine.
* **Kidney transplantation** in end stage failure, with continuous immunosuppression."""),
        _sec("6. Dental Considerations", """### Practical Rules *(TOM p777)*
1. Many dialysis patients have **oral neglect**.
2. **Dialyze before surgery** if possible: hydration, electrolytes, urea nitrogen and creatinine move toward normal.
3. **Bleeding:** desmopressin, cryoprecipitate, conjugated estrogens.
4. **Access arm:** no cramped position, no blood pressure cuff. Avoid long sitting with the leg dependent; let the patient **walk a few minutes every hour**.
5. **Endocarditis risk from the access site:** amoxicillin **3 g 1 hour before**, then **500 mg every 8 hours for 1 to 2 days** (as printed; the current AHA dose is a single 2 g: extra).
6. **Candidiasis:** nystatin mouthwash, printed as 5,000,000 m/mL QID *(check the unit)*, from the day before until two days after treatment.

### Drugs to Avoid in Dialysis *(TOM p777)*

| Drug | Reason |
| :--- | :--- |
| **NSAIDs** | Sodium retention; impair diuretics; prevent aldosterone production; acidosis |
| **Tetracycline and steroids** | Antianabolic; raise urea nitrogen to twice the baseline |
| **Phenacetin** | Nephrotoxic |
| **Benzyl penicillin** | High potassium content; can be neurotoxic |
| **Others** | Absorbed antacids, large doses of carbenicillin, ascorbic acid, ammonium chloride, laxatives |"""),
        _sec("7. Viva Pearls & Must-Draw", """* **Ammonia protects from caries but burns the mucosa** *(TOM p776)*.
* **Never use the fistula arm for the cuff** *(TOM p777)*."""),
    ], [
        _cmp("Two Forms of Uremic Stomatitis (TOM p776)", "Feature|Erythematopultaceous|Ulcerative", "Surface|Thick exudate and pseudomembrane|Frank ulcer with pultaceous coat", "Mucosa|Red|Red"),
        _cmp("Hemodialysis versus Peritoneal Dialysis (TOM p776)", "Feature|Hemodialysis|Peritoneal", "Site|Blood through a machine|1 to 2 liters in the peritoneal cavity", "Air embolism, blood leak|Possible|No risk"),
    ], "A kidney linked to an open mouth: urea in saliva, ammonia, uremic stomatitis; and a dialysis arm marked with no cuff.", [
        "Which organism causes pyelonephritis?|E. coli [TOM p776]", "How many renal patients have oral signs?|90 percent [TOM p776]", "Why is there an ammonia taste?|Salivary urea breaks down to ammonia [TOM p776]", "Two forms of uremic stomatitis?|Erythematopultaceous and ulcerative [TOM p776]", "Why is caries low?|Raised salivary urea nitrogen [TOM p776]",
        "Type of anemia?|Normocytic normochromic [TOM p776]", "Pulp change on the radiograph?|Narrowing and calcification [TOM p776]", "Why do uremic patients bleed?|Uremic thrombopathy [TOM p778]", "Volume of dialysate in peritoneal dialysis?|1 to 2 liters [TOM p776]", "Drugs that control bleeding?|Desmopressin, cryoprecipitate and conjugated estrogens [TOM p777]",
        "Where should blood pressure not be measured?|On the dialysis access arm [TOM p777]", "Why avoid tetracycline?|It is antianabolic and raises urea nitrogen [TOM p777]", "Why avoid benzyl penicillin?|High potassium content; may be neurotoxic [TOM p777]", "Final stage of uremia?|Coma [TOM p778]"]),

    _topic("renal_osteodystrophy", "Renal Osteodystrophy (Renal Rickets)", _LONG, [
        "Bone change of chronic renal failure (DMR p708).",
        "Kidney fails to hydroxylate vitamin D: low calcium, high phosphate, secondary hyperparathyroidism (TOM p777; DMR p708).",
        "Restless legs, foot drop, growth retardation, fractures (TOM p777).",
        "Low density, thin cortex, lost lamina dura; sometimes sclerosis (TOM p777; DMR p708).",
        "Bone change may persist after transplantation (DMR p708)."
    ], "A successful kidney transplant does not always cure the bone: the enlarged parathyroids keep working (DMR p708).", [
        _lq([("L", "Describe the pathogenesis, clinical and radiographic features and management of renal osteodystrophy."),
             ("S", "(a) Radiographic features of renal osteodystrophy; (b) Vitamin D and the kidney."),
             ("B", "(1) Restless leg syndrome; (2) Renal rickets.")],
            [("Renal osteodystrophy (TOM)", "It occurs due to defect in hydroxylation of 25-HCC to 1, 25-DHCC a process that normally occurs in kidney.", "TOM p777"),
             ("Renal osteodystrophy (DMR)", "In this case the bone changes result from chronic renal failure.", "DMR p708")]),
        _sec("2. Pathogenesis", """### From Kidney to Bone *(TOM p777; DMR p708)*
1. The kidney does not hydroxylate **25(OH)D into 1,25(OH)2D**.
2. 1,25(OH)2D drives active calcium transport in the **duodenum and upper jejunum**, so absorption falls: **hypocalcemia**.
3. Less renal phosphorus excretion: **hyperphosphatemia**.
4. Prolonged low calcium stimulates the parathyroids: **secondary hyperparathyroidism**.
5. Systemic **metabolic acidosis** accompanies it."""),
        _sec("3. Clinical Features", """### Presentation *(TOM p777; DMR p708)*
* Those of chronic renal failure.
* **Myopathy:** cramps; **restless leg syndrome**, legs jump at night.
* **Neuropathy:** paresthesia (sensory), **foot drop** (motor); delayed gastric emptying, diarrhea and postural hypotension (autonomic).
* **Endocrine:** hyperprolactinemia, hyperparathyroidism, amenorrhea, loss of libido.
* **Hypertension in 80 percent:** sodium retention, more renin, angiotensin-I and aldosterone. Atherosclerosis is common.
* **Acidosis;** cellular and humoral immunity impaired.
* **Children:** growth retardation, frequent fractures. **Adults:** gradual softening and bowing of bones."""),
        _sec("4. Radiographic Features", """### Jaws and Skeleton

| Feature | TOM p777 | DMR p708 |
| :--- | :--- | :--- |
| **General look** | Generalized loss of density | Like rickets and hyperparathyroidism; generalized loss of density |
| **Cortex** | Thin; thinner at the mandibular angle | Thin or less apparent boundaries |
| **Trabeculae** | Medullary space increased at the expense of trabeculae | Vary in number with the density; look **granular** |
| **Sclerosis** | Other bones may show areas of sclerosis | Occasionally increased density; jaws may be more or less dense |
| **Lamina dura** | Lost | Absent, or less apparent where bone is sclerosed |
| **Teeth** | | Hypoplasia and hypocalcification, with loss of any radiographic enamel |
| **Brown tumor** | | Occasionally |"""),
        _sec("5. Differential Diagnosis", """### Consider *(DMR p708)*
* **Osteoporosis:** low density without renal failure.
* **Osteopetrosis:** dense bone, when renal osteodystrophy is sclerotic."""),
        _sec("6. Management", """### Treatment *(TOM p777)*
* Keep plasma calcium and potassium near normal.
* **Hydroxylated synthetic vitamin D analogues** for hypocalcemia.
* **Restrict high phosphate food** (milk, cheese, eggs) and give **phosphate binding drugs**.
* Bone changes may **persist after a successful transplant**, because the hyperplastic parathyroids keep PTH high *(DMR p708)*."""),
        _sec("7. Viva Pearls & Must-Draw", """* **Low calcium, high phosphate, high PTH** *(TOM p777; DMR p708)*.
* **The bone may be darker or whiter: both are described** *(DMR p708)*."""),
    ], [
        _cmp("Renal Osteodystrophy versus Primary Hyperparathyroidism (TOM p777; DMR p690, p708)", "Feature|Renal osteodystrophy|Primary hyperparathyroidism", "Start|Kidney|Parathyroid gland", "Calcium|Low|High", "Lamina dura|Lost|Lost"),
        _cmp("Child versus Adult (TOM p777; DMR p708)", "Age|Bone change", "Child|Growth retardation, fractures", "Adult|Softening and bowing"),
    ], "A chain from kidney to gut to parathyroid to bone, ending in a jaw with thin cortex, granular trabeculae and no lamina dura.", [
        "Other name for renal osteodystrophy?|Renal rickets [DMR p708]", "Which step fails in the kidney?|Hydroxylation of 25(OH)D to 1,25(OH)2D [DMR p708]", "Where does active vitamin D act?|Duodenum and upper jejunum [DMR p708]", "Serum calcium?|Low [TOM p777]", "Serum phosphate?|High [TOM p777]",
        "Which gland becomes overactive?|Parathyroid [DMR p708]", "What is restless leg syndrome?|Legs jump at night [TOM p777]", "How many have hypertension?|80 percent [TOM p777]", "Trabecular pattern?|Granular [DMR p708]", "What happens to the lamina dura?|It is lost or less apparent [TOM p777; DMR p708]",
        "Can enamel disappear on the film?|Yes, from hypoplasia and hypocalcification [DMR p708]", "Which foods are restricted?|Milk, cheese and eggs [TOM p777]", "Does a transplant always cure the bone?|No, PTH may stay high [DMR p708]"]),

    _topic("kidney_transplantation", "Kidney Transplantation: Oral Manifestations and Dental Care", _LONG, [
        "Done for end stage renal failure; immunosuppression for life of the graft (TOM p778).",
        "Moon face and buffalo hump from steroids (TOM p778).",
        "Pale mucosa, large salivary glands, xerostomia, low caries, candidiasis (TOM p778).",
        "Loss of lamina dura, ground glass, socket sclerosis (TOM p778).",
        "Steroid cover: double the dose or 100 mg hydrocortisone IM (TOM p778)."
    ], "Clear every focus of infection before the transplant. Afterwards wait for the maintenance dose (TOM p778).", [
        _lq([("L", "Describe the oral manifestations and dental management of a kidney transplant patient."),
             ("S", "(a) Steroid cover for dental treatment; (b) Radiological features after kidney transplantation."),
             ("B", "(1) Buffalo hump; (2) Side effect of cyclosporine; (3) When to resume routine dental care.")]),
        _sec("2. The Operation and Its Drugs", """### Background *(TOM p778)*
* Kidney from a living first degree relative (sibling, parent, child) or a recently expired source.
* Most problems come from the **immunosuppressive drugs**:
  * **Steroids:** fat on the upper body, moon face, round shoulders and a **buffalo hump** at the base of the neck.
  * **Fungal infection:** poor migration and phagocytosis of leukocytes and macrophages.
  * **Cyclosporine:** hepatic dysfunction, because it is metabolized only in the liver."""),
        _sec("3. Oral Manifestations", """### In the Mouth *(TOM p778)*

| Part | Change |
| :--- | :--- |
| **Mucosa** | Pale; less color difference between attached gingiva and alveolar mucosa; petechiae, ecchymosis; burning, tender and dry; wounds break down |
| **Salivary glands** | Enlarged; less flow; xerostomia |
| **Taste and smell** | Odor of urea; metallic taste |
| **Teeth** | Enamel hypoplasia, dark brown stains on the crowns, malocclusion, **low caries rate** |
| **Gingiva** | More calculus, low-grade inflammation, bleeding |
| **Tongue** | Candidiasis; erosive glossitis |"""),
        _sec("4. Radiological Features", """### Jaws *(TOM p778)*
Demineralization with loss of trabeculation, sometimes **ground glass** appearance, **loss of lamina dura** and **socket sclerosis**. Diagnosis is made from the history."""),
        _sec("5. Dental Considerations", """### Before and After *(TOM p778)*
1. **Before transplantation:** remove potential sources of infection.
2. **After:** postpone routine treatment until the **maintenance dose** of immunosuppressant is reached.
3. Oral infection is reported as often as pneumonia or urinary infection. Find the site and cause fast: culture, sensitivity, smear, aspiration or biopsy.
4. **Consult the physician; broad spectrum antibiotic** before treatment.
5. **Complete blood count** with differential and platelet count before surgery: corticosteroids can cause myelosuppression.

### If the Patient Takes Steroids *(TOM p778)*
* Long acting anesthetic such as **bupivacaine**; mild sedative; postoperative pain relief.
* **Alternate day therapy:** treat on the **off day**.
* **Daily therapy:** **double** the oral dose the day before, the day of, and two days after treatment.
* **Or:** hydrocortisone hemisuccinate **100 mg IM** just before treatment and an extra **20 mg** early that evening."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Double for four days: the day before, the day, and two days after** *(TOM p778)*.
* **Low caries and heavy calculus go together in kidney disease** *(TOM p778)*."""),
    ], [
        _cmp("Two Ways to Give Steroid Cover (TOM p778)", "Method|Detail", "Oral|Double the dose the day before, the day of and two days after", "Injection|100 mg hydrocortisone IM before, 20 mg extra that evening"),
        _cmp("Before versus After Transplantation (TOM p778)", "Before|After", "Eliminate all infection|Wait for the maintenance dose", "Routine care possible|Antibiotic, blood count and physician's advice"),
    ], "A timeline: infection cleared, transplant, waiting period, maintenance dose, then dental treatment with steroid cover.", [
        "Why is a kidney transplant done?|End stage renal failure [TOM p778]", "Which drug causes a buffalo hump?|Corticosteroid [TOM p778]", "Which drug harms the liver?|Cyclosporine [TOM p778]", "Taste complaint?|Metallic [TOM p778]", "Stain on the teeth?|Dark brown [TOM p778]", "Caries rate?|Low [TOM p778]",
        "Salivary glands?|Enlarged with less flow [TOM p778]", "Radiographic bone pattern?|Ground glass at times [TOM p778]", "What happens in the socket?|Socket sclerosis [TOM p778]", "When is routine dental care resumed?|When the maintenance dose is reached [TOM p778]",
        "Which day is chosen in alternate day steroid therapy?|The off day [TOM p778]", "Hydrocortisone dose before treatment?|100 mg IM [TOM p778]", "Which blood test before surgery?|Complete blood count with differential and platelets [TOM p778]"]),

    _topic("hepatitis", "Viral Hepatitis", _LONG, [
        "A orofecal; B, C and D parenteral; D needs HBsAg (TOM p779).",
        "Dentists have 3 to 4 times the exposure of other people (TOM p779).",
        "Prodromal 1 to 2 weeks, icteric 6 to 8 weeks, then recovery (TOM p779).",
        "Bilirubin above 3 mg/dL; SGPT and SGOT up 10 times (TOM p779).",
        "Vaccine for B protects against D; none for C (TOM p779)."
    ], "Look at the palate and under the tongue: icterus shows there (TOM p779).", [
        _lq([("L", "Classify viral hepatitis. Describe its clinical features, laboratory findings, management, prevention and dental considerations."),
             ("S", "(a) Hepatitis B; (b) Phases of hepatitis; (c) Prevention of hepatitis in dental practice."),
             ("B", "(1) Australia antigen; (2) Delta agent; (3) Hepatitis C and lichen planus.")],
            [("Hepatitis", "It is an acute and inflammatory infection caused by hepatitis A, B, C, D and NANB viruses.", "TOM p779")]),
        _sec("2. Types", """### Viruses *(TOM p779)*

| Type | Spread | Key points |
| :--- | :--- | :--- |
| **A (infectious)** | Orofecal; poor hygiene | Children; most infective the week **before** symptoms; lifelong immunity |
| **B (serum)** | Blood, blood products, needles, close contact; saliva, semen, vaginal secretions | **5 to 10 percent** become carriers; worse than A |
| **C** | IV drug users, renal dialysis | Milder than B; linked to **lichen planus, lymphoma and cryoglobulinemia** |
| **D (delta agent)** | Parenteral | Incomplete virus; replicates only with **HBsAg**; features as in B |
| **G (GB virus-C)** | | Often with C; milder than C |
| **Post-transfusion** | TTV, SEN D, SEN H | Not transmitted during dentistry |"""),
        _sec("3. Phases and Clinical Features", """### Course *(TOM p779)*
1. **Prodromal, 1 to 2 weeks:** anorexia, nausea, malaise, fever.
2. **Icteric, 6 to 8 weeks:** anorexia, nausea, vomiting, pain in the right upper abdomen, enlarged liver and spleen.
3. **Convalescent:** symptoms go; liver tests may stay abnormal.

Most resolve within **4 months**; some become fulminating or chronic.

* **Symptoms:** malaise, arthralgia, **morbilliform rash**, anorexia, vomiting, myalgia, high fever, tender large liver, upper respiratory symptoms, **distaste for cigarettes**.
* **Signs:** jaundice, dark urine, whitish stools, splenomegaly.
* **Mouth:** **icterus** of the palate and sublingual region."""),
        _sec("4. Laboratory Findings", """### Tests *(TOM p779)*

| Test | Result |
| :--- | :--- |
| **Bilirubin** | Above 3 mg/dL |
| **SGPT, SGOT** | Up **10 times** |
| **Alkaline phosphatase, LDH** | Slightly raised |
| **White cells** | Leukopenia, leukocytosis and atypical lymphocytes |
| **HBsAg (Australia antigen)** | Demonstrated |"""),
        _sec("5. Management", """### Treatment *(TOM p779)*
* Bed rest; isolate blood and saliva contaminated objects; gloves, apron, sterilized instruments.
* **High calorie diet**, in the morning, because nausea comes in the evening.
* No kissing, spitting, sexual contact, or sharing of food, cigarettes or utensils.

| Type | Drug |
| :--- | :--- |
| **A** | Symptomatic; resolves within one month |
| **Chronic B** | Lamivudine or interferon for **1 to 3 years** |
| **Chronic C** | Ribavirin with interferon alpha or pegylated interferon |
| **D and G** | Alpha interferon |"""),
        _sec("6. Prevention", """### By Type *(TOM p779)*
* **A:** gamma globulin for contacts who may have ingested fecal matter or received as little as **0.0004 mL** of infected blood.
* **B:** vaccine of non-infectious surface antigen from carriers' plasma, for all high-risk groups.
* **C:** no vaccine. Do not share needles or personal items; tattoos only with strict precautions.
* **D:** hepatitis B vaccine protects."""),
        _sec("7. Dental Considerations", """### In Practice *(TOM p779-780)*
1. Dentists are **3 to 4 times** more exposed; contaminated needles carry B, C and other types.
2. **Prothrombin time and bleeding time** before surgery: clotting factors may be deficient.
3. **Universal precautions:** a carrier dentist can infect patients.
4. Masks, gloves, strict asepsis.
5. **Less aerosol:** slow speed handpiece and air syringe *(as printed)*."""),
        _sec("8. Viva Pearls & Must-Draw", """* **No B, no D** *(TOM p779)*.
* **Oral lichen planus: think of hepatitis C** *(TOM p779)*."""),
    ], [
        _cmp("Hepatitis A versus B (TOM p779)", "Feature|A|B", "Name|Infectious|Serum", "Route|Orofecal|Parenteral, close contact", "Carrier|None described|5 to 10 percent", "Severity|Low mortality|Greater mortality and morbidity", "Prevention|Gamma globulin|Vaccine"),
        _cmp("Vaccines (TOM p779)", "Virus|Protection", "B|Surface antigen vaccine", "C|None", "D|Through the B vaccine"),
    ], "Four virus cards (A, B, C, D) with their route, beside a palate and sublingual area tinted yellow.", [
        "Route of hepatitis A?|Orofecal [TOM p779]", "Other name for hepatitis B?|Serum hepatitis [TOM p779]", "How many B patients become carriers?|5 to 10 percent [TOM p779]", "Which virus needs HBsAg?|Hepatitis D [TOM p779]", "Which oral disease is linked to hepatitis C?|Lichen planus [TOM p779]",
        "How long is the icteric phase?|6 to 8 weeks [TOM p779]", "When is hepatitis A most infective?|The week before symptoms [TOM p779]", "Bilirubin level?|Above 3 mg/dL [TOM p779]", "Rise of SGPT and SGOT?|10 times [TOM p779]", "What is Australia antigen?|HBsAg [TOM p779]",
        "Drug for chronic hepatitis B?|Lamivudine or interferon [TOM p779]", "Is there a vaccine for hepatitis C?|No [TOM p779]", "Tests before surgery?|Prothrombin time and bleeding time [TOM p780]", "Oral sign?|Icterus of the palate and sublingual region [TOM p779]"]),

    _topic("inflammatory_bowel_disease", "Inflammatory Bowel Disease", _LONG, [
        "Ulcerative colitis: mucosa and submucosa of the colon (TOM p780).",
        "Crohn's disease: whole wall of a portion of small gut (TOM p780).",
        "Oral lesions may be the first finding (TOM p780).",
        "Cobblestone buccal mucosa, linear ulcers, swollen indurated lip (TOM p780).",
        "Sulfasalazine, prednisolone with azathioprine; thalidomide for persistent oral lesions (TOM p780)."
    ], "Linear ulcers with folds in the vestibule of a teenager who has abdominal cramps: think of the gut (TOM p780).", [
        _lq([("L", "Describe the types, clinical features, oral manifestations and management of inflammatory bowel disease."),
             ("S", "(a) Oral manifestations of Crohn's disease; (b) Ulcerative colitis versus Crohn's disease."),
             ("B", "(1) Cobblestone mucosa; (2) Biopsy in Crohn's disease.")],
            [("Ulcerative colitis", "It is an inflammatory disease that is confined to the mucosa and submucosa of colon", "TOM p780"), ("Crohn's disease", "It is an inflammatory disease involving the entire wall of a portion of small gut.", "TOM p780")]),
        _sec("2. Clinical Features", """### General *(TOM p780)*
* Teenagers more than adults.
* Cramping upper and lower abdominal pain, fever, **bloody diarrhea**, weight loss, malnutrition.
* **Anorectal fistulae**, segmental narrowing of the bowel, rectal bleeding.
* **Erythema nodosum** of the skin in some."""),
        _sec("3. Oral Manifestations", """### In the Mouth *(TOM p780)*
* **Sites:** buccal mucosa, vestibule and lip.
* **Aphthous ulcer-like lesions.**
* **Orofacial granulomatosis:** nodular mass in the mucobuccal fold.
* **Cobblestone** swelling of the buccal mucosa.
* **Linear hyperplastic folds with ulceration.**
* **Swollen, indurated lip.**"""),
        _sec("4. Diagnosis", """### Clue and Proof *(TOM p780)*
Linear ulceration and granulomatous lesion with bowel symptoms. **Biopsy: non-necrotizing granulomatous inflammation.**"""),
        _sec("5. Management", """### Treatment *(TOM p780)*
* **Sulfasalazine:** its metabolites concentrate in intestinal tissue.
* **Prednisolone with azathioprine.**
* **Oral lesions:** topical and intralesional corticosteroid; **thalidomide** if persistent.
* **Dental:** therapy may need changing. Long steroid use brings **hyperglycemia and osteoporosis**, both bad for dental treatment."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Colitis is shallow and colonic; Crohn's goes through the wall** *(TOM p780)*.
* **Non-necrotizing granuloma separates it from tuberculosis, which shows caseation** *(TOM p780; tuberculosis is in TOM Ch 27)*."""),
    ], [
        _cmp("Ulcerative Colitis versus Crohn's Disease (TOM p780)", "Feature|Ulcerative colitis|Crohn's disease", "Site|Colon|Portion of small gut", "Depth|Mucosa and submucosa|Entire wall"),
    ], "Two bowel walls, one with a shallow and one with a full thickness lesion, beside a cobblestone cheek with a linear ulcer.", [
        "Two types of inflammatory bowel disease?|Ulcerative colitis and Crohn's disease [TOM p780]", "Depth of ulcerative colitis?|Mucosa and submucosa [TOM p780]", "Depth of Crohn's disease?|Entire wall [TOM p780]", "Which age group?|Teenagers more than adults [TOM p780]", "Type of diarrhea?|Bloody [TOM p780]",
        "Skin lesion?|Erythema nodosum [TOM p780]", "Commonest oral sites?|Buccal mucosa, vestibule and lip [TOM p780]", "Pattern of the buccal mucosa?|Cobblestone [TOM p780]", "Biopsy finding?|Non-necrotizing granulomatous inflammation [TOM p780]", "Sulfa drug used?|Sulfasalazine [TOM p780]",
        "Drug for persistent oral lesions?|Thalidomide [TOM p780]", "Two dental hazards of steroid therapy?|Hyperglycemia and osteoporosis [TOM p780]"]),

    _topic("gerd_esophagus", "Gastroesophageal Reflux Disease and Diseases of the Esophagus", _SHORT, [
        "Reflux lowers oral pH below 5.5 and dissolves enamel (TOM p781).",
        "Erosion is commonest on palatal surfaces (TOM p781).",
        "Caries is not increased (TOM p781).",
        "Plummer-Vinson: web, dysphagia, atrophic mucosa, microcytic anemia (TOM p781).",
        "Tetracycline taken dry can ulcerate the esophagus (TOM p782)."
    ], "Smooth, hard, dished-out palatal surfaces mean acid. Soft brown dentin means caries (TOM p781).", [
        _lq([("L", "Discuss the oral effects of gastroesophageal reflux disease and the esophageal diseases of dental interest."),
             ("S", "(a) Dental erosion in reflux disease; (b) Plummer-Vinson syndrome; (c) Erosion versus caries."),
             ("B", "(1) Critical pH; (2) Drug-induced esophageal ulcer; (3) Dysphagia.")],
            [("Plummer-Vinson syndrome", "It is characterized by an esophageal web with resulting dysphagia, particularly in the upper segment of esophagus, as well as by atrophic changes in the mucous membrane of mouth and by a hypochromic microcytic anemia", "TOM p781"),
             ("Dysphagia", "It is difficulty in swallowing which may result from mechanical obstruction in the esophagus or from disorders of the nervous system that prevent the coordinated reflex contraction of the appropriate muscles", "TOM p781")]),
        _sec("2. How Reflux Erodes Teeth", """### Mechanism *(TOM p781)*
* Regurgitated gastric contents bring the mouth **below pH 5.5**, and enamel dissolves.
* Commonest on the **palatal surfaces**; softer, opaque dentin is exposed.
* Extent depends on frequency, quantity and duration.
* **Fresh** dentin is smooth and shiny; **old** exposure may be stained."""),
        _sec("3. Caries in Reflux Disease", """### Not Increased *(TOM p781)*
Possibly because the acid interferes with formation of the dental biofilm."""),
        _sec("4. Management of Erosion", """### Treatment *(TOM p781)*
Erosion is **irreversible**; only restoration repairs it. **Early recognition and patient education** are the most effective treatment, with good dental care and acid control."""),
        _sec("5. Diseases of the Esophagus", """### Three Conditions *(TOM p781-782)*

| Condition | Key points |
| :--- | :--- |
| **Plummer-Vinson syndrome** | Web in the upper esophagus, dysphagia, atrophic oral mucosa, hypochromic microcytic anemia |
| **Dysphagia** | Mechanical obstruction, or nervous disorder of the reflex |
| **Esophageal ulcer** | With tetracycline, after a dry swallow, especially at bedtime. Severe retrosternal burning pain |

### Dental Considerations *(TOM p782)*
* The dentist may detect it first: refer promptly.
* Prevent **aspiration** during treatment.
* Tell patients to take tetracycline with **enough liquid**."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Palatal erosion points to stomach acid** *(TOM p781)*.
* **Never prescribe tetracycline to be swallowed dry at night** *(TOM p782)*."""),
    ], [
        _cmp("Erosion versus Caries (TOM p781)", "Feature|Erosion|Caries", "Surface|Hard, dished out|Soft, discolored", "Cause|Acid|Bacterial breakdown of sugars", "Color of dentin|Smooth, shiny when fresh|Discolored"),
    ], "Section of an upper incisor with the palatal enamel dissolved, next to a carious tooth.", [
        "At what pH does enamel start to dissolve in reflux?|Below 5.5 [TOM p781]", "Which surfaces are eroded?|Palatal [TOM p781]", "What does fresh eroded dentin look like?|Smooth and shiny [TOM p781]", "Is caries increased in reflux disease?|No [TOM p781]", "Why is it not increased?|Acid may interfere with the biofilm [TOM p781]",
        "Is erosion reversible?|No, it needs restoration [TOM p781]", "Where is the web in Plummer-Vinson syndrome?|Upper esophagus [TOM p781]", "Anemia in Plummer-Vinson syndrome?|Hypochromic microcytic [TOM p781]", "Oral change in Plummer-Vinson syndrome?|Atrophic mucosa [TOM p781]",
        "Which antibiotic causes esophageal ulcers?|Tetracycline [TOM p782]", "Symptom of esophageal ulcer?|Severe retrosternal burning pain [TOM p782]", "How should tetracycline be taken?|With adequate liquid [TOM p782]"]),

    _topic("jaundice", "Jaundice", _SHORT, [
        "A symptom, not a disease: excess bilirubin (TOM p781).",
        "Appears above 2 to 3 mg/dL (TOM p781).",
        "Hemolytic, obstructive, hepatocellular (TOM p781).",
        "Icterus of sclera, palate and sublingual area (TOM p781).",
        "Severe jaundice bleeds after surgery (TOM p781)."
    ], "Do not extract a tooth from a yellow patient until the physician has seen them (TOM p781).", [
        _lq([("L", "Define jaundice. Describe its types, causes, clinical and oral features and dental importance."),
             ("S", "(a) Types of jaundice; (b) Oral manifestations of jaundice."),
             ("B", "(1) Gilbert's syndrome; (2) Bilirubin level at which jaundice appears.")],
            [("Jaundice", "It is a symptom rather than a disease, resulting from excess of bilirubin in circulation.", "TOM p781")]),
        _sec("2. Types", """### Three Types *(TOM p781)*

| Type | Cause |
| :--- | :--- |
| **Hemolytic** | Excess destruction of red cells: inherited cell abnormality, acute disease, drugs, poison, acquired immune disease |
| **Obstructive** | Gallstone; outside pressure on the biliary passage from infection or neoplasm |
| **Hepatocellular** | Hepatitis; alcoholic and postnecrotic cirrhosis |"""),
        _sec("3. Causes", """### Mechanisms *(TOM p781)*
* **Hemolysis** with excess pigment.
* **Gilbert's syndrome:** common congenital hyperbilirubinemia.
* **Transport disease:** the liver cannot move bilirubin into bile.
* Primary biliary cirrhosis, cystic fibrosis, traumatic biliary stricture."""),
        _sec("4. Clinical and Oral Features", """### Signs *(TOM p781)*
* Yellow skin, mucosa and **sclera** at a serum level above **2 to 3 mg/dL**.
* **Dark urine** (urobilinogen), pale stools, pruritus, abdominal pain.
* **Pallor** of anemia, seen on the nails. **Splenomegaly** from reticuloendothelial activity.
* **Mouth:** icterus of the **palate and sublingual area**. In severe jaundice, spontaneous bleeding, or severe bleeding after oral or periodontal surgery.

The book also says that the yellow of the sclera is caused by **hypercarotenemia** *(TOM p781)*. This conflicts with its own definition by bilirubin."""),
        _sec("5. Diagnosis and Management", """### Next Step *(TOM p781)*
Icterus on examination and raised serum bilirubin. **Send the patient to a physician** for consultation and treatment."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Stone blocks, cell breaks, liver fails: the three types** *(TOM p781)*."""),
    ], [
        _cmp("Three Types of Jaundice (TOM p781)", "Type|Where the fault lies|Example", "Hemolytic|Before the liver|Red cell destruction", "Hepatocellular|In the liver|Hepatitis, cirrhosis", "Obstructive|After the liver|Gallstone"),
    ], "A line from red cell to liver to bile duct with the three blocks marked, and a yellow sclera and palate.", [
        "Is jaundice a disease?|No, a symptom [TOM p781]", "Which pigment is raised?|Bilirubin [TOM p781]", "At what level does it appear?|Above 2 to 3 mg/dL [TOM p781]", "Name the three types.|Hemolytic, obstructive and hepatocellular [TOM p781]", "Cause of obstructive jaundice?|Gallstone or pressure on the biliary passage [TOM p781]",
        "Cause of hepatocellular jaundice?|Hepatitis and cirrhosis [TOM p781]", "What is Gilbert's syndrome?|A common congenital hyperbilirubinemia [TOM p781]", "Why is the urine dark?|Increased urobilinogen [TOM p781]", "Color of the stools?|Pale [TOM p781]", "Oral sites of icterus?|Palate and sublingual area [TOM p781]",
        "Surgical danger?|Severe bleeding [TOM p781]", "What should the dentist do?|Refer to a physician [TOM p781]"]),

    _topic("peptic_ulcer", "Peptic Ulceration", _LONG, [
        "Mucosal ulcer from the action of pepsin (TOM p782).",
        "Duodenum most, then stomach, then lower third of esophagus (TOM p782).",
        "Burning epigastric pain before food or 1 to 3 hours after; relieved by food (TOM p782).",
        "Lip vascular lesions: microcherry, glomeruli, venous lake (TOM p782).",
        "Avoid aspirin; antacids cut antibiotic absorption by 75 to 85 percent (TOM p782)."
    ], "Give penicillin V, not G, and never with an antacid-bound tetracycline or erythromycin in the same hour (TOM p782).", [
        _lq([("L", "Describe the clinical features, oral manifestations, management and dental considerations of peptic ulcer."),
             ("S", "(a) Vascular lesions of the lip in peptic ulcer; (b) Drug precautions in peptic ulcer."),
             ("B", "(1) Coffee ground vomitus; (2) Microcherry; (3) Omeprazole.")]),
        _sec("2. Predisposing Factors", """### Acid and Gastrin *(TOM p782)*
* **Vagal:** thought, sight, smell or taste of food, through the anterior hypothalamus. **Hypoglycemia and mental stress** act the same way.
* **Gastrin:** food distends the antrum, and the hormone acts on the acid cells."""),
        _sec("3. Clinical Features", """### Presentation *(TOM p782)*
* **Site, in increasing frequency:** lower third of esophagus, stomach, duodenum.
* **Burning epigastric pain** just before eating or **1 to 3 hours after**, with nausea and vomiting. **Relieved by food.**
* **Bleeding** if an artery is eroded: black tarry stools; more rarely vomited blood that looks like **coffee grounds**, from reaction with acid.
* **Complications:** massive bleeding, obstruction, perforation, intractability."""),
        _sec("4. Oral Manifestations", """### Vascular Lesions of the Lip *(TOM p782)*
Rare. Inner surface of the **labial commissure**, males more.

| Type | Look |
| :--- | :--- |
| **Microcherry** | Small, sharp red dot |
| **Glomeruli** | Cluster of tortuous thin walled vessels, 1 to 2 mm or more |
| **Venous lake** | Dilated submucosal vein like a tiny varix |"""),
        _sec("5. Management", """### Drugs *(TOM p782)*

| Drug | Action |
| :--- | :--- |
| **Sedative** | Reduces mental stress |
| **Antacids** (calcium carbonate, magnesium and aluminum hydroxide) | Neutralize acid; 1 to 3 hours after meals and at bedtime |
| **Anticholinergic** | Less acid from the mucosa |
| **Cimetidine, famotidine, nizatidine, ranitidine** | Block H2 receptors on parietal cells |
| **Sucralfate** | Covers and protects the ulcer |
| **Omeprazole** | Inhibits the enzyme system at the secretory surface of parietal cells |"""),
        _sec("6. Dental Considerations", """### Prescribing *(TOM p782)*
1. **Avoid aspirin** and related drugs.
2. **Penicillin V**, not G, by mouth. *(The book writes "resistance of the former to gastric acid": penicillin V is the resistant one.)*
3. **Anticholinergics:** dry mouth, thick mucus, discomfort with complete dentures, more **cervical caries**.
4. **Antacids bind erythromycin and tetracycline:** absorption falls by **75 to 85 percent** if taken within **1 hour**.
5. **Sedate** the anxious patient."""),
        _sec("7. Viva Pearls & Must-Draw", """* **Food relieves it** *(TOM p782)*.
* **Coffee grounds and tar: blood changed by acid** *(TOM p782)*."""),
    ], [
        _cmp("Three Vascular Lesions (TOM p782)", "Lesion|Vessel", "Microcherry|Red dot", "Glomeruli|Tortuous cluster", "Venous lake|Dilated vein"),
        _cmp("Penicillin V versus G by Mouth (TOM p782)", "Drug|Gastric acid", "Penicillin V|Resists it: use", "Penicillin G|Destroyed: avoid by mouth"),
    ], "Stomach and duodenum with the three ulcer sites numbered by frequency, and a lip commissure with the three vascular lesions.", [
        "Which enzyme causes peptic ulcer?|Pepsin [TOM p782]", "Commonest site?|Duodenum [TOM p782]", "When does pain come?|Just before eating or 1 to 3 hours after [TOM p782]", "What relieves the pain?|Food [TOM p782]", "Why does vomit look like coffee grounds?|Blood reacts with acid [TOM p782]",
        "Three lip lesions?|Microcherry, glomeruli and venous lake [TOM p782]", "Oral site of the vascular lesions?|Inner surface of the labial commissure [TOM p782]", "Action of omeprazole?|Inhibits the acid secreting enzyme system of parietal cells [TOM p782]", "Action of sucralfate?|Covers the ulcer [TOM p782]", "Name two H2 blockers.|Cimetidine and ranitidine [TOM p782]",
        "Which analgesic is avoided?|Aspirin [TOM p782]", "Which oral penicillin is used?|Penicillin V [TOM p782]", "Which antibiotics bind to antacids?|Erythromycin and tetracycline [TOM p782]", "How much absorption is lost?|75 to 85 percent within 1 hour [TOM p782]"]),

    _topic("freys_syndrome", "Auriculotemporal (Frey's) Syndrome", _LONG, [
        "Gustatory sweating: flushing and sweating in the auriculotemporal area (TOM p783).",
        "Misdirected parasympathetic fibers reach sweat glands and vessels (TOM p783).",
        "Follows parotidectomy, ramus surgery, parotitis, birth trauma, abscess drainage (TOM p783).",
        "Minor starch iodine test turns bluish black (TOM p783).",
        "Glycopyrrolate, botulinum toxin, physical barrier (TOM p783)."
    ], "A patient who sweats in front of the ear while eating chocolate has just performed the test for you (TOM p783).", [
        _lq([("L", "Describe the pathogenesis, etiology, clinical features, diagnosis and management of Frey's syndrome."),
             ("S", "(a) Minor starch iodine test; (b) Pathogenesis of gustatory sweating."),
             ("B", "(1) Crocodile tears; (2) Chorda tympani syndrome; (3) Botulinum toxin in Frey's syndrome.")],
            [("Frey's syndrome", "It is characterized by flushing and sweating of facial skin along the region of distribution of auriculotemporal nerve.", "TOM p783")]),
        _sec("2. Pathogenesis", """### Wrong Connection *(TOM p783)*
1. The **auriculotemporal nerve** is sensory to the preauricular and temporal skin and carries **parasympathetic** fibers to the parotid.
2. Damage, then scar around the nerve.
3. Fibers regenerate, are misdirected and join the **sympathetic** fibers of the sweat glands and skin vessels.
4. Food then causes salivation **and** sweating with vasodilatation.

### Variants *(TOM p783)*
* **Chorda tympani syndrome:** injury to the submandibular gland.
* **Gustatory lacrimation syndrome:** facial nerve injury **proximal to the geniculate ganglion**."""),
        _sec("3. Etiology", """### Causes *(TOM p783)*
Removal of a parotid tumor or the mandibular ramus, superficial parotidectomy, parotitis, birth trauma, incision of a parotid abscess, radical neck dissection. In some, **transaxonal excitation** rather than true misdirection."""),
        _sec("4. Clinical Features", """### Presentation *(TOM p783)*
* No age or sex predilection.
* **Preauricular flushing and sweating** on eating or seeing food; more with **tart** food; sometimes pain.
* **Pilocarpine** brings profuse sweating; **atropine** stops it.
* Local skin temperature rises up to **2 degrees C**.
* **Cutaneous hyperesthesia** in front of and above the ear.
* **Crocodile tears:** profuse lacrimation on eating, especially hot and spicy food."""),
        _sec("5. Diagnosis: Minor Starch Iodine Test", """### Steps *(TOM p783)*
1. Coat the preauricular area with **1 percent iodine**.
2. Let it dry, then apply **starch**.
3. Give **chocolate** to start sweating.
4. **Positive:** **bluish black** color where sweat appears."""),
        _sec("6. Management", """### Options *(TOM p783)*

| Method | Detail |
| :--- | :--- |
| **Nerve section** | Intracranial division of the auriculotemporal nerve |
| **Physical barrier at surgery** | Porcine dermal collagen, fascia lata, temporalis muscle |
| **Local drugs** | Atropine, scopolamine, glycopyrrolate, topical or injected; commonest **1 percent glycopyrrolate** lotion or cream |
| **Botulinum toxin** | Blocks acetylcholine release by irreversible presynaptic binding |
| **Oxybutynin chloride** | Systemic antimuscarinic |
| **Diluted formalin soaks** | Block acetylcholine at the sweat receptor; apply beforehand |"""),
        _sec("7. Viva Pearls & Must-Draw", """* **Parasympathetic nerve, sympathetic target, acetylcholine at both** *(TOM p783)*.
* **Iodine, dry, starch, chocolate, blue-black** *(TOM p783)*."""),
    ], [
        _cmp("Three Wrongly Wired Syndromes (TOM p783)", "Syndrome|Injury|Result", "Frey's|Auriculotemporal nerve|Sweating and flushing", "Chorda tympani|Submandibular gland|Variation of Frey's syndrome", "Gustatory lacrimation|Facial nerve above the geniculate ganglion|Tears on eating"),
        _cmp("Pilocarpine versus Atropine (TOM p783)", "Drug|Effect on the sweating", "Pilocarpine|Profuse", "Atropine|Abolished"),
    ], "Side of the face with the auriculotemporal nerve, the cut fibers turning from the parotid to a sweat gland, and the blue-black patch.", [
        "Other names for auriculotemporal syndrome?|Frey's syndrome and gustatory sweating [TOM p783]", "Which fibers are misdirected?|Parasympathetic fibers to the parotid [TOM p783]", "What do they join?|Sympathetic fibers of sweat glands and vessels [TOM p783]", "Commonest surgical cause?|Parotid surgery [TOM p783]", "Which nerve injury gives gustatory lacrimation?|Facial nerve proximal to the geniculate ganglion [TOM p783]",
        "What is the chorda tympani variant?|It follows injury to the submandibular gland [TOM p783]", "Which test is used?|Minor starch iodine test [TOM p783]", "Strength of iodine?|1 percent [TOM p783]", "Positive color?|Bluish black [TOM p783]", "What makes the patient sweat in the test?|Chocolate [TOM p783]",
        "Rise of skin temperature?|Up to 2 degrees C [TOM p783]", "How does botulinum toxin act?|It blocks release of acetylcholine [TOM p783]", "Name a barrier used at surgery.|Fascia lata, temporalis muscle or porcine collagen [TOM p783]", "What are crocodile tears?|Profuse lacrimation while eating [TOM p783]"]),

    _topic("bells_palsy", "Bell's Palsy", _LONG, [
        "Idiopathic paralysis of the 7th nerve (TOM p783).",
        "Cortical lesion: opposite lower face only. Trunk or brainstem lesion: whole half of the face (TOM p783).",
        "Women, middle age, spring and fall; abrupt, one side (TOM p784).",
        "Eye does not close, forehead does not wrinkle, corner of mouth drops (TOM p784).",
        "Steroids or ACTH, vasodilator, nicotinic acid, decompression or anastomosis (TOM p784)."
    ], "Ask the patient to wrinkle the forehead. If it moves, the lesion is above the nucleus (TOM p783).", [
        _lq([("L", "Describe the etiology, clinical features, oral manifestations and management of Bell's palsy. (TB)"),
             ("S", "(a) Upper versus lower motor neuron facial palsy; (b) Dental causes of facial paralysis."),
             ("B", "(1) Mask-like face; (2) Melkersson-Rosenthal syndrome; (3) Food retention in Bell's palsy.")], (), _BOOK),
        _sec("2. Pathogenesis", """### Which Part of the Face *(TOM p783)*
* The cortical tract to the lower face **crosses**; upper face fibers are ipsilateral proximal to the nucleus *(as printed)*. The book prints the motor nucleus as "ambiguous".
* **Cortical lesion:** contralateral **lower** face palsy.
* **Brainstem, main trunk or peripheral lesion:** **total hemifacial** palsy."""),
        _sec("3. Etiology", """### Causes *(TOM p783-784)*
* **Cold:** possibly a chance finding.
* **Trauma:** extraction and local anesthetic injection.
* **Surgery:** parotid tumor removal with section of the nerve.
* **Ischemia near the stylomastoid foramen:** edema, compression in the bony canal, paralysis.
* **Familial.**
* **Facial canal and middle ear neoplasm**, usually with **sensorineural hearing loss**.
* **Tumors** of the cranial base, parapharyngeal space and infratemporal fossa.
* Multiple sclerosis, change of atmospheric pressure, pregnancy."""),
        _sec("4. Clinical Features", """### Presentation *(TOM p784)*
* **Women**, middle age; more in **spring and fall**. **Abrupt**, usually unilateral.
* **Prodrome** in some: pain in the ear, temple, mastoid or angle of the jaw.
* **Eye** cannot close; watering leads to infection. **No wrinkles on that side.**
* **Smile:** the corner of the mouth does not rise; forehead and eyebrow do not move. **Mask-like face.**
* **Corner of the mouth drops;** saliva dribbles. Speech and eating are hard; slurred speech.
* **Food collects** in the buccal and labial folds: weak **buccinator**.
* **Taste** on the anterior tongue is sometimes lost or altered.
* Associated with **Melkersson-Rosenthal syndrome**."""),
        _sec("5. Management", """### Treatment *(TOM p784)*
* **Systemic steroids or ACTH injection:** successful.
* **Vasodilator** such as histamine: helps some.
* **Nicotinic acid:** physiologic flushing dose.
* **Surgical decompression**, or **anastomosis** of the facial with the **hypoglossal** nerve: partial function returns."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Forehead spared: cortex. Forehead lost: nerve** *(TOM p783)*.
* **Facial palsy with deafness: look for a tumor of the facial canal or middle ear** *(TOM p784)*."""),
    ], [
        _cmp("Cortical Lesion versus Nerve Lesion (TOM p783)", "Feature|Cortical|Brainstem, trunk or peripheral", "Side|Opposite|Same", "Forehead|Spared|Paralyzed", "Lower face|Paralyzed|Paralyzed"),
        _cmp("Bell's Palsy versus Tumor (TOM p784)", "Feature|Bell's palsy|Tumor of facial canal or middle ear", "Cause|Idiopathic|Neoplasm", "Hearing|Not a listed feature|Sensorineural loss"),
    ], "A face trying to smile: open eye, smooth forehead and dropped mouth corner on one side, beside a small cortex-to-face diagram.", [
        "Which nerve is paralyzed?|Facial, the 7th [TOM p783]", "Result of a cortical lesion?|Contralateral lower face palsy [TOM p783]", "Result of a trunk lesion?|Total hemifacial paralysis [TOM p783]", "Where does ischemia act?|Near the stylomastoid foramen [TOM p784]", "Two dental causes?|Extraction and local anesthetic injection [TOM p784]",
        "Sex predilection?|Women [TOM p784]", "Seasons?|Spring and fall [TOM p784]", "Why does food collect in the vestibule?|Weakness of the buccinator [TOM p784]", "Eye sign?|It cannot be closed [TOM p784]", "Which syndrome is associated?|Melkersson-Rosenthal [TOM p784]",
        "Which drugs have been successful?|Systemic steroids or ACTH [TOM p784]", "Which nerve is joined to the facial nerve?|Hypoglossal [TOM p784]", "What does hearing loss suggest?|Neoplasm of the facial canal or middle ear [TOM p784]"]),

    _topic("motor_system_disease", "Motor System Disease", _LONG, [
        "Neurodegenerative: progressive weakness and wasting (TOM p785).",
        "Cranial nerve motor cells, anterior horn and pyramidal tract degenerate (TOM p785).",
        "Three types: progressive muscular atrophy, progressive bulbar palsy, amyotrophic lateral sclerosis (TOM p785).",
        "Steppage gait and stork legs; fasciculation; tongue weakness (TOM p785).",
        "Riluzole helps a little; usually fatal (TOM p785)."
    ], "A wasted tongue that twitches is a nerve disease, not a local one (TOM p785).", [
        _lq([("L", "Describe the types, clinical features and oral importance of motor system disease."),
             ("S", "(a) Amyotrophic lateral sclerosis; (b) Progressive bulbar palsy."),
             ("B", "(1) Lou Gehrig's disease; (2) Stork-leg appearance; (3) Riluzole.")],
            [("Motor system disease", "Motor system disease is neurodegenerative disorder which is characterized by progressive weakness and wasting of muscles.", "TOM p785")]),
        _sec("2. Etiopathogenesis", """### Where It Strikes *(TOM p785)*
Motor neurons of the **cranial nerves**, **anterior horn** of the spinal cord and **pyramidal tract**. Autosomal recessive."""),
        _sec("3. Three Types", """### Comparison *(TOM p785)*

| Type | Age and sex | Features |
| :--- | :--- | :--- |
| **Progressive muscular atrophy** | Childhood; males; strongly hereditary | Difficulty in walking, leg pain, paresthesia; atrophy of foot, leg and hand; **foot drop, steppage gait, stork legs** |
| **Progressive bulbar palsy** | Children and young adults; no sex difference | Difficulty in swallowing, phonation and chewing; hoarseness; facial weakness. Atrophy of face, masseter, temporalis and tongue, with fasciculation; palate and vocal cords impaired |
| **Amyotrophic lateral sclerosis (Lou Gehrig's disease)** | **40 to 50 years**; males | Weak spastic limbs, difficulty in swallowing and talking, hoarseness; symmetric atrophy, flaccidity, slowness, loss of palatal movement |"""),
        _sec("4. Amyotrophic Lateral Sclerosis: More Detail", """### Precipitating Factors *(TOM p785)*
Fatigue, alcohol intoxication, trauma; syphilis, influenza, typhoid, epidemic encephalitis.

### Fasciculation *(TOM p785)*
Small, synchronous subcutaneous contractions of shoulders and thighs.

### Tongue by Stage *(TOM p785)*

| Stage | Tongue and speech |
| :--- | :--- |
| **Early** | Slightly weak; articulation little affected |
| **Middle** | General weakness and spasticity; less rate, range and force |
| **Late** | Speech virtually unintelligible |"""),
        _sec("5. Diagnosis and Management", """### Diagnosis and Treatment *(TOM p785)*
Dysphagia, steppage gait, stork legs, tongue weakness and fasciculation are diagnostic. **Riluzole** (antiglutamate) gives some improvement. There is no specific treatment and the disease is usually **fatal**."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Legs, bulb, limbs plus bulb: the three types** *(TOM p785)*."""),
    ], [
        _cmp("Bulbar Palsy versus Amyotrophic Lateral Sclerosis (TOM p785)", "Feature|Progressive bulbar palsy|Amyotrophic lateral sclerosis", "Age|Children, young adults|40 to 50 years", "Sex|Equal|Males", "Limbs|Not described|Weak and spastic", "Tongue|Atrophy, fasciculation|Weakness grows in stages"),
    ], "Three figures: a child with stork legs, a face with a wasted tongue, and an adult with weak limbs and twitching shoulders.", [
        "Three types of motor system disease?|Progressive muscular atrophy, progressive bulbar palsy and amyotrophic lateral sclerosis [TOM p785]", "Which cells degenerate?|Motor neurons of cranial nerves, anterior horn and pyramidal tract [TOM p785]", "Inheritance?|Autosomal recessive [TOM p785]", "Type seen in childhood?|Progressive muscular atrophy [TOM p785]",
        "Gait in progressive muscular atrophy?|Steppage gait with foot drop [TOM p785]", "Other name for amyotrophic lateral sclerosis?|Lou Gehrig's disease [TOM p785]", "Its age group?|40 to 50 years [TOM p785]", "What is fasciculation?|Small synchronous subcutaneous muscle contraction [TOM p785]", "Where is it seen?|Shoulders and thighs; also face and tongue in bulbar palsy [TOM p785]",
        "Late speech change?|Virtually unintelligible [TOM p785]", "Drug used?|Riluzole [TOM p785]", "Outcome?|Usually fatal [TOM p785]"]),

    _topic("multiple_sclerosis", "Multiple Sclerosis", _LONG, [
        "Disseminated sclerosis: autoimmune disease of the central nervous system (TOM p785).",
        "Onset 20 to 40 years, slight female predilection (TOM p785).",
        "Charcot's triad: intention tremor, nystagmus, dysarthria or scanning speech (TOM p786).",
        "Bilateral trigeminal neuralgia, facial palsy, reduced mouth opening (TOM p786).",
        "Beta-interferon, mitoxantrone, glatiramer (TOM p786)."
    ], "Trigeminal neuralgia on both sides in a young patient is multiple sclerosis until proved otherwise (TOM p786).", [
        _lq([("L", "Describe the etiology, clinical features, oral manifestations and management of multiple sclerosis."),
             ("S", "(a) Charcot's triad; (b) Oral manifestations of multiple sclerosis."),
             ("B", "(1) Staccato speech; (2) Trigeminal neuralgia in multiple sclerosis.")]),
        _sec("2. Etiology", """### Theories *(TOM p785)*
* **Allergic:** hypersensitivity of nervous tissue to antigen-antibody reaction.
* **Altered coagulation:** scattered venous thromboses.
* **Transitory local vasoconstriction**, brought on by emotion or fatigue."""),
        _sec("3. Clinical Features", """### Presentation *(TOM p785-786)*
* **20 to 40 years**, slight female predilection, familial cases.
* Fatigue, weakness and stiffness of the limbs, **ataxia**, paresthesia.
* Mood shifts toward friendliness and cheerfulness.
* **Eyes:** visual impairment (retrobulbar neuritis), nystagmus, diplopia.
* **Staccato speech:** short, detached sounds.
* **Charcot's triad:** intention tremor, nystagmus, and dysarthria with scanning speech."""),
        _sec("4. Oral Manifestations", """### Face and Jaws *(TOM p786)*
* Facial and **jaw weakness**; **reduced mouth opening** from stiff weak muscles.
* **Trigeminal neuralgia, usually bilateral.**
* **Facial palsy.**"""),
        _sec("5. Diagnosis and Management", """### Diagnosis *(TOM p786)*
Bilateral trigeminal neuralgia with speech difficulty and visual problems.

### Treatment *(TOM p786)*
**Beta-interferon, mitoxantrone, glatiramer**; drugs for muscle fatigue; physical and occupational therapy."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Eye, speech, tremor: Charcot** *(TOM p786)*.
* **Facial palsy may also be its sign, so take a full nerve history** *(TOM p784, p786)*."""),
    ], [
        _cmp("Trigeminal Neuralgia: Ordinary versus Multiple Sclerosis (TOM p786)", "Feature|In multiple sclerosis", "Side|Usually bilateral", "With it|Speech difficulty, visual problems, limb weakness"),
        _cmp("Multiple Sclerosis versus Parkinson's Disease (TOM p785-787)", "Feature|Multiple sclerosis|Parkinson's disease", "Age|20 to 40 years|Over 50 years", "Tremor|On intention|Pill-rolling", "Speech|Staccato, scanning|Slow, dysarthric"),
    ], "Head and body outline marked with eyes, speech, both trigeminal areas, stiff hand and unsteady legs.", [
        "Other name for multiple sclerosis?|Disseminated sclerosis [TOM p785]", "Nature of the disease?|Autoimmune [TOM p785]", "Age of onset?|20 to 40 years [TOM p785]", "Name Charcot's triad.|Intention tremor, nystagmus and dysarthria with scanning speech [TOM p786]", "What is staccato speech?|Short, detached sounds or words [TOM p786]",
        "Which nerve inflammation impairs vision?|Retrobulbar neuritis [TOM p786]", "Mood change?|Toward friendliness and cheerfulness [TOM p786]", "Side of trigeminal neuralgia?|Usually bilateral [TOM p786]", "Why is mouth opening reduced?|Stiff and weak muscles [TOM p786]", "Other facial nerve sign?|Facial palsy [TOM p786]", "Three drugs?|Beta-interferon, mitoxantrone and glatiramer [TOM p786]", "Three theories of cause?|Allergic, altered coagulation and transitory vasoconstriction [TOM p785]"]),

    _topic("cerebral_palsy", "Cerebral Palsy", _SHORT, [
        "Motor disorders from nonprogressive brain damage before or after birth (TOM p786).",
        "Causes: anoxia and ischemia in labor; TORCH-type infections (TOM p786).",
        "Spastic, dyskinetic, ataxic or combined (TOM p786).",
        "Drooling, enamel hypoplasia, malocclusion, tapered maxilla with high palate (TOM p786).",
        "Early physiotherapy; benzhexol, atropine or scopolamine for drooling (TOM p786)."
    ], "The brain damage does not progress, but contractures and dental disease do. Start care early (TOM p786).", [
        _lq([("L", "Describe the causes, forms, oral manifestations and management of cerebral palsy."),
             ("S", "(a) Oral manifestations of cerebral palsy; (b) Dyskinetic cerebral palsy."),
             ("B", "(1) Lead-pipe movement; (2) Sialorrhea.")],
            [("Cerebral palsy", "The term cerebral palsy refers to a group of disorders with motor manifestations due to nonprogressive brain damage, occurring before or after birth.", "TOM p786")]),
        _sec("2. Causes", """### Origin *(TOM p786)*
**Anoxia and ischemia during labor.** **Congenital infection:** toxoplasmosis, rubella, cytomegalovirus, herpes simplex, syphilis, influenza."""),
        _sec("3. Clinical Forms", """### Spastic, Dyskinetic, Ataxic or Mixed; One to Four Limbs *(TOM p786)*
* **Spastic:** legs commonly; dysarthria, difficulty in chewing and swallowing; sometimes seizures with mental retardation.
* **Dyskinetic:** **athetotic** purposeless movement of agonists and antagonists, worse with voluntary activity; head movement and facial grimacing.
* **Lead-pipe movement:** from excessive muscle tone."""),
        _sec("4. Oral Manifestations", """### In the Mouth *(TOM p786)*
* **Sialorrhea (drooling).**
* **Enamel hypoplasia.**
* **Malocclusion** from abnormal muscle behavior; upper teeth inclined.
* **Maxilla** tapered and ovoid with a **high arched palate**."""),
        _sec("5. Diagnosis and Management", """### Diagnosis *(TOM p786)*
Lead-pipe movement with hemiplegia; delayed motor skills.

### Treatment *(TOM p786)*
* **Physiotherapy** as early as possible, to prevent contractures. Orthopedic surgery in some.
* **Seizures:** dantrolene sodium, diazepam or L-dopa *(as printed)*.
* **Drooling:** benzhexol, atropine, scopolamine."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Nonprogressive is the key word of the definition** *(TOM p786)*."""),
    ], [
        _cmp("Spastic versus Dyskinetic (TOM p786)", "Feature|Spastic|Dyskinetic", "Movement|Stiff legs|Athetotic, purposeless", "Mouth|Dysarthria, difficulty in chewing|Facial grimacing", "Voluntary effort|Difficult|Increases the movement"),
    ], "Narrow ovoid maxillary arch with a high palate, beside a stiff limb and a writhing limb.", [
        "Is the brain damage progressive?|No [TOM p786]", "Cause during labor?|Anoxia and ischemia [TOM p786]", "Name four congenital infections.|Toxoplasmosis, rubella, cytomegalovirus and syphilis [TOM p786]", "Three forms?|Spastic, dyskinetic and ataxic [TOM p786]", "What is athetosis?|Purposeless movement of agonists and antagonists [TOM p786]", "Cause of lead-pipe movement?|Excessive muscle tone [TOM p786]",
        "Salivary complaint?|Drooling [TOM p786]", "Shape of the maxillary arch?|Tapered and ovoid, high palate [TOM p786]", "Tooth defect?|Enamel hypoplasia [TOM p786]", "Drugs for drooling?|Benzhexol, atropine and scopolamine [TOM p786]", "Why start physiotherapy early?|To prevent contractures [TOM p786]", "Which limbs are often involved in the spastic form?|Legs [TOM p786]"]),

    _topic("epilepsy", "Epilepsy", _LONG, [
        "Sudden discharge of cerebral neurons with convulsions (TOM p786).",
        "Grand mal is commonest: aura, tonic, clonic, postictal (TOM p787).",
        "Petit mal: child stares, then carries on (TOM p787).",
        "Put nothing in the mouth; help after 5 minutes; IV diazepam (TOM p787).",
        "Phenytoin: gingival hyperplasia; avoid aspirin, azoles, metronidazole (TOM p787)."
    ], "Do not force anything between the teeth. The tongue is bitten at the start, so it is already too late (TOM p787).", [
        _lq([("L", "Classify epilepsy. Describe grand mal seizure, its emergency care and the dental considerations in epilepsy."),
             ("S", "(a) Phases of grand mal epilepsy; (b) Emergency care of a seizure; (c) Oral effects of phenytoin."),
             ("B", "(1) Status epilepticus; (2) Petit mal; (3) Drug of choice in petit mal.")],
            [("Epilepsy", "It is a disorder, which results due to a sudden discharge by cerebral neurons, resulting in convulsive movements.", "TOM p786"), ("Status epilepticus", "It is the period of recurrent seizure attacks, without recovery between each attack.", "TOM p787")]),
        _sec("2. Other Causes of Convulsion", """### Not Always Epilepsy *(TOM p786)*
High fever, brain tumor, head injury, hypoglycemia, hypocalcemia, drug toxicity."""),
        _sec("3. Types", """### Classification *(TOM p787)*

| Type | Features |
| :--- | :--- |
| **Grand mal** | Commonest; begins in childhood |
| **Petit mal** | Second commonest; only in children, often gone by the second decade. No aura, little movement. Loses consciousness, **stares into space**, then resumes activity at once |
| **Psychomotor (complex partial)** | Aura of hallucination or **deja vu**; impaired consciousness; purposeless movements, bizarre or violent behavior, may wander or undress |
| **Jacksonian** | Clonic movement starts in a distal limb or the face, spreads, then becomes generalized with loss of consciousness |
| **Simple partial** | One localized brain area; **no loss of consciousness** |
| **Status epilepticus** | Repeated attacks without recovery between |"""),
        _sec("4. Grand Mal: Four Phases", """### Sequence *(TOM p787)*
1. **Aura:** epigastric discomfort, emotion, hallucination of hearing, vision or smell.
2. **Tonic:** within seconds to a minute, unconsciousness, cry, tonic spasm. Respiratory muscles go into spasm and the patient becomes **cyanotic**.
3. **Clonic:** jerking, incontinence, **tongue biting**, jaw clamped shut, foaming. Injury from nearby objects.
4. **Postictal:** headache, confusion, lethargy, temporary neurological deficit, deep sleep."""),
        _sec("5. Management", """### During the Seizure *(TOM p787)*
1. Keep the patient away from fire, water, machinery and furniture.
2. **Do not insert anything in the mouth.** Keep the airway open.
3. When it stops, turn to the **recovery (semiprone) position**.
4. Over **5 minutes**, or a repeat without regaining consciousness: call for urgent medical help. **Intravenous diazepam.**

### Drugs *(TOM p787)*

| Seizure | Drug |
| :--- | :--- |
| **Grand mal, psychomotor, Jacksonian** | **Phenytoin**, often with phenobarbital; **primidone** if resistant |
| **Petit mal** | **Ethosuximide** (few side effects) |
| **Others** | Trimethadione, paramethadione, acetazolamide |"""),
        _sec("6. Dental Considerations", """### Phenytoin and the Mouth *(TOM p787)*
* **Gingival hyperplasia**, worse with local inflammation. The drug level in gingival tissue and its effect on mast cells also matter.
* **Other effects:** megaloblastic anemia, lymphadenopathy, connective tissue change. It **blocks parathyroid hormone on bone**, with bone and root changes.
* **Aspirin, azoles and metronidazole** interfere with phenytoin: contraindicated."""),
        _sec("7. Viva Pearls & Must-Draw", """* **Aura, tonic, clonic, sleep** *(TOM p787)*.
* **Plaque control limits phenytoin overgrowth** *(from the role of local inflammation, TOM p787)*."""),
    ], [
        _cmp("Grand Mal versus Petit Mal (TOM p787)", "Feature|Grand mal|Petit mal", "Aura|Present|Absent", "Movements|Tonic and clonic|Little or none", "Age|Begins in childhood|Only in children", "After|Confusion, sleep|Normal activity at once", "Drug|Phenytoin|Ethosuximide"),
        _cmp("Simple versus Complex Partial Seizure (TOM p787)", "Feature|Simple partial|Complex partial", "Consciousness|Not lost|Impaired", "Other name|None given|Psychomotor"),
    ], "Four boxes in line (aura, tonic, clonic, postictal) and a figure in the semiprone recovery position.", [
        "Commonest type of epilepsy?|Grand mal [TOM p787]", "Four phases of grand mal?|Aura, tonic, clonic and postictal [TOM p787]", "In which phase is the tongue bitten?|Clonic phase; the management text says at the start of the seizure [TOM p787]", "What does petit mal look like?|The child stares into space [TOM p787]", "What precedes a psychomotor seizure?|Aura with hallucination or deja vu [TOM p787]",
        "What is Jacksonian epilepsy?|It begins in one part and spreads [TOM p787]", "Is consciousness lost in simple partial seizure?|No [TOM p787]", "Should you put a gag in the mouth?|No, insert nothing [TOM p787]", "When do you call for help?|After 5 minutes or if it recurs without recovery [TOM p787]", "Which drug is given IV?|Diazepam [TOM p787]",
        "Drug of choice in grand mal?|Phenytoin [TOM p787]", "Drug of choice in petit mal?|Ethosuximide [TOM p787]", "Oral side effect of phenytoin?|Gingival hyperplasia [TOM p787]", "Which drugs interfere with phenytoin?|Aspirin, azoles and metronidazole [TOM p787]"]),

    _topic("parkinsons_dyskinesia", "Parkinson's Disease and Orofacial Dyskinesia", _LONG, [
        "Loss of dopamine and norepinephrine in the basal ganglion (TOM p787).",
        "Triad: rigidity, tremor, bradykinesia (TOM p787).",
        "Pill-rolling tremor, shuffling gait, mask-like face, drooling (TOM p787-788).",
        "Levodopa: bizarre chewing and sucking; orthostatic hypotension (TOM p788).",
        "Orofacial dyskinesia: over 60, phenothiazine or poor dentures (TOM p788)."
    ], "Raise the chair slowly and hold the arm: levodopa drops the blood pressure on standing (TOM p788).", [
        _lq([("L", "Describe the clinical features, oral manifestations, management and dental considerations of Parkinson's disease."),
             ("S", "(a) Orofacial dyskinesia; (b) Oral effects of levodopa."),
             ("B", "(1) Pill-rolling movement; (2) Triad of Parkinson's disease; (3) Bromocriptine.")]),
        _sec("2. Causes", """### Parkinson's Disease *(TOM p787)*
* Major chronic disability **over 50 years**.
* Depletion of **dopamine and norepinephrine** in the basal ganglion.
* Encephalitis, trauma, carbon monoxide, atherosclerosis, metal poisoning, brain tumor."""),
        _sec("3. Clinical Features", """### Triad and More *(TOM p787)*
* **Rigidity, tremor, bradykinesia** (slowness in starting movement).
* Insidious: mild stiffness of the limbs and hand tremor first.
* **Pill-rolling:** thumb and fingers rub against one another.
* **Slow shuffling gait**, stooped.
* **Dysarthria.** Later all voluntary movement falls and tremor grows."""),
        _sec("4. Oral Manifestations", """### Face and Mouth *(TOM p788)*
* **Mask-like face** from rigid muscles.
* **Drooling** from difficulty in swallowing.
* **Tremor of tongue and mandible.**
* **Levodopa effect:** purposeless chewing, grinding and sucking, tongue thrusting."""),
        _sec("5. Management", """### Drugs *(TOM p788)*
* **Levodopa:** dramatic reversal.
* **Mild disease:** anticholinergics: trihexyphenidyl, benztropine, ethopropazine.
* **Propranolol** for tremor. **Bromocriptine**, dopamine receptor agonist.

### Dental Considerations *(TOM p788)*
1. **Diazepam before treatment:** anxiety increases tremor and rigidity.
2. **Rise slowly** from supine: levodopa causes orthostatic hypotension."""),
        _sec("6. Orofacial Dyskinesia", """### Features and Treatment *(TOM p788)*
* **Causes:** extrapyramidal disorder, **phenothiazine** therapy, dentures in gross malocclusion. Over **60 years**.
* Severe involuntary **dystonic** movements of face, mouth and neck: lip-smacking, lip-licking, pouting, protrusion of tongue and mandible.
* **Correct the denture occlusion**; anti-Parkinsonism drugs in some."""),
        _sec("7. Viva Pearls & Must-Draw", """* **Two mask-like faces: Parkinson's (rigid, both sides) and Bell's palsy (paralyzed)** *(TOM p784, p788)*.
* **An old denture wearer who smacks the lips: check the occlusion and the drug list** *(TOM p788)*."""),
    ], [
        _cmp("Parkinson's Disease versus Orofacial Dyskinesia (TOM p787-788)", "Feature|Parkinson's disease|Orofacial dyskinesia", "Age|Over 50|Over 60", "Movement|Rigid, slow, tremor|Lip-smacking, tongue protrusion", "Drug link|Treated with levodopa|Caused by phenothiazine", "Dental cause|None|Dentures in malocclusion"),
    ], "Stooped figure with a shuffling step and pill-rolling hand, beside a face with a mask-like look and drooling.", [
        "Which transmitters are depleted?|Dopamine and norepinephrine [TOM p787]", "Name the triad.|Rigidity, tremor and bradykinesia [TOM p787]", "What is bradykinesia?|Slowness in starting movements [TOM p787]", "What is the hand tremor called?|Pill-rolling [TOM p787]", "Describe the gait.|Slow, shuffling and stooped [TOM p787]", "Face?|Expressionless or mask-like [TOM p788]",
        "Why does the patient drool?|Rigid muscles make swallowing difficult [TOM p788]", "Oral effect of levodopa?|Purposeless chewing, grinding and sucking [TOM p788]", "Danger on standing up?|Orthostatic hypotension from levodopa [TOM p788]", "Why sedate the patient?|Anxiety increases tremor and rigidity [TOM p788]",
        "Drug that causes orofacial dyskinesia?|Phenothiazine [TOM p788]", "Dental treatment of orofacial dyskinesia?|Correct the denture occlusion [TOM p788]", "What is bromocriptine?|A dopamine receptor agonist [TOM p788]"]),

    _topic("wegeners_granulomatosis", "Wegener's Granulomatosis", _LONG, [
        "Necrotizing granulomatous disease of vessels, kidney and airway (TOM p788).",
        "Generalized, localized and superficial types (TOM p788).",
        "4th to 5th decade, slight male predilection (TOM p788).",
        "Strawberry gingivitis; palatal perforation (TOM p788).",
        "Cotrimoxazole; cyclophosphamide with prednisolone (TOM p789)."
    ], "Red, granular, bleeding interdental papillae plus a stuffy bloody nose: test the kidneys today (TOM p788).", [
        _lq([("L", "Describe the types, clinical features, oral manifestations, diagnosis and management of Wegener's granulomatosis."),
             ("S", "(a) Strawberry gingivitis; (b) Oral manifestations of Wegener's granulomatosis."),
             ("B", "(1) Cause of death in Wegener's granulomatosis; (2) Role of cotrimoxazole.")],
            [("Wegener's granulomatosis", "It is a granulomatous involvement of blood vessels resulting in necrosis of tissue.", "TOM p788")]),
        _sec("2. Etiology and Types", """### Three Clinical Types *(TOM p788)*
Cause unknown; thought to be an aberrant hypersensitivity to an unknown antigen.

| Type | Sites |
| :--- | :--- |
| **Generalized (classic)** | Upper respiratory tract, lung and kidney |
| **Localized (limited)** | Oral and nasal cavity and lungs |
| **Superficial** | Skin and mucosa |"""),
        _sec("3. Clinical Features", """### Presentation *(TOM p788)*
* **4th or 5th decade**; slightly more males.
* **Nasal stuffiness** with chronic, sometimes bloody discharge; then cough, hemoptysis, fever, joint pain. Rhinitis, sinusitis, otitis, eye symptoms; malaise, weight loss.
* **Skin:** hemorrhagic or vesicular lesions.
* **Kidney:** glomerulonephritis, leading to uremia and renal failure.
* **Prognosis:** usually fatal; mean survival **5 months** *(as printed)*; death from kidney involvement."""),
        _sec("4. Oral Manifestations", """### In the Mouth *(TOM p788)*
* Starts with **tumor-like vegetations** in mouth and nose. Inflammation begins in the **interdental papilla** and spreads fast into the periodontium.
* **Strawberry gingivitis**, the commonest: ulcerated, friable, granular, inflamed, hyperplastic, hemorrhagic gingiva.
* **Ulcers** on any surface, usually perforating.
* **Palate:** ulceration spreads from the nose; septum destroyed; **perforation**.
* **Teeth** loosen and may exfoliate; **poor healing after extraction**.
* Cranial nerve palsy, **jaw claudication**, labial nodule, **oroantral fistula**, parotid swelling.
* **Radiograph:** alveolar bone loss *(TOM p789)*."""),
        _sec("5. Diagnosis", """### Tests *(TOM p789)*
* Strawberry gingivitis with necrotic ulceration.
* **Laboratory:** "cytoplasmic localization is present" *(incomplete as printed)*.
* **Histology:** chronic inflammatory cells and **multinucleated giant cells**.
* **Differential:** agranulocytosis, leukemia, lymphoma: blood picture and histology."""),
        _sec("6. Management", """### Treatment *(TOM p789)*
* **Cotrimoxazole** (trimethoprim with sulfamethoxazole): adjuvant or sole therapy in localized and generalized forms.
* **Cyclophosphamide 12 mg/kg/day** *(as printed; check the dose)* with **prednisolone 1 mg/kg**: complete remission.
* Cyclosporine, intravenous pooled immunoglobulin, local irradiation."""),
        _sec("7. Viva Pearls & Must-Draw", """* **Nose, lung, kidney, and a strawberry gum** *(TOM p788)*."""),
    ], [
        _cmp("Wegener's versus Midline Lethal Granuloma (TOM p788-790)", "Feature|Wegener's|Midline lethal granuloma", "Lung and kidney|Involved|Not involved", "Gingiva|Strawberry gingivitis|Not a feature", "Giant cells|Present|Not described", "Treatment|Cyclophosphamide, prednisolone, cotrimoxazole|Radiation, corticosteroid"),
        _cmp("Gingiva That Bleeds and Swells (TOM p789)", "Disease|Told apart by", "Wegener's|Giant cells; nose, lung, kidney", "Leukemia, agranulocytosis|Blood picture", "Lymphoma|Histology"),
    ], "Gingiva with granular strawberry-like papillae, and a body outline with nose, lung and kidney marked.", [
        "Which three systems are involved?|Vascular, renal and respiratory [TOM p788]", "Three clinical types?|Generalized, localized and superficial [TOM p788]", "Age group?|4th or 5th decade [TOM p788]", "First symptom?|Nasal stuffiness with chronic discharge [TOM p788]", "Which skin lesions?|Hemorrhagic or vesicular [TOM p788]", "Cause of death?|Kidney involvement [TOM p788]",
        "What is strawberry gingivitis?|Granular, friable, hemorrhagic, hyperplastic gingiva [TOM p788]", "Where does oral inflammation begin?|Interdental papilla [TOM p788]", "What happens after extraction?|Poor healing [TOM p788]", "Which cells are seen?|Multinucleated giant cells [TOM p789]", "What is cotrimoxazole?|Trimethoprim with sulfamethoxazole [TOM p789]", "Dose of prednisolone?|1 mg/kg body weight [TOM p789]"]),

    _topic("sarcoidosis", "Sarcoidosis", _LONG, [
        "Multisystem granulomatous disease of unknown cause; depressed cell-mediated immunity (TOM p789).",
        "Young adults, females, blacks (TOM p789).",
        "Lung, skin, nodes, salivary glands, spleen, bone (TOM p789).",
        "Heerfordt's: parotid, uveitis, facial palsy, fever (TOM p789).",
        "Kveim-Siltzbach test; asteroid and Schaumann bodies (TOM p789-790)."
    ], "Parotid swelling plus a red eye plus facial palsy: ask for a chest radiograph (TOM p789).", [
        _lq([("L", "Describe the clinical features, oral manifestations, radiological stages, diagnosis and management of sarcoidosis."),
             ("S", "Sarcoidosis (TB). (a) Heerfordt's syndrome; (b) Kveim-Siltzbach test; (c) Chest stages of sarcoidosis."),
             ("B", "(1) Lupus pernio; (2) Lofgren's syndrome; (3) Asteroid bodies.")],
            [("Heerfordt's syndrome", "It consists of parotid enlargement, anterior uveitis, facial paralysis and fever.", "TOM p789"), ("Lofgren's syndrome", "It consists of erythema nodosum, bilateral hilar lymphadenopathy and arthralgia.", "TOM p789")], _BOOK),
        _sec("2. Nature", """### Names and Immunity *(TOM p789)*
Boeck's sarcoid, Besnier-Boeck-Schaumann disease. **Delayed hypersensitivity is depressed** (impaired cell-mediated immunity) and serum immunoglobulin is raised or abnormal (lymphoproliferation)."""),
        _sec("3. Clinical Features", """### General *(TOM p789)*
* Young adults, females, more in blacks.
* Malaise, fever, weight loss, fatigue, cough.
* **Bilateral hilar lymphadenopathy** and pulmonary infiltration.
* **Lupus pernio:** multiple raised red-violet patches in groups; slow; no ulcer or crust.
* **Erythema nodosum:** tender red nodules on the lower leg.
* **Eye:** anterior uveitis; keratoconjunctivitis sicca if the lacrimal gland is involved."""),
        _sec("4. Oral Manifestations", """### Rare *(TOM p789)*

| Site | Lesion |
| :--- | :--- |
| **Salivary gland** | Enlarged; xerostomia, then caries and buccal ulceration |
| **Lip** | Small papular nodules or plaques, or like herpes or fever blister |
| **Palate, buccal mucosa** | Bleb-like with clear yellowish fluid, or solid nodules |"""),
        _sec("5. Radiological Features", """### Jaw and Chest *(TOM p789)*
**Jaw:** ill-defined radiolucency that erodes the cortex, **without expansion**.

| Chest stage | Finding |
| :--- | :--- |
| **0** | Normal |
| **1** | Bilateral hilar nodes; clear lungs; early |
| **2** | Hilar nodes with lung changes around the hili |
| **3** | No enlarged nodes; patchy or striped change in both lungs; may merge, with bullae |"""),
        _sec("6. Diagnosis", """### Tests *(TOM p789-790)*
* **Kveim-Siltzbach test:** intradermal injection of a saline suspension of known human sarcoid tissue. **One month later** any palpable nodule is excised and examined for epithelial tubercles.
* **Raised serum angiotensin converting enzyme** *(printed without the word enzyme)*.
* **Histology:** asteroid bodies and Schaumann bodies."""),
        _sec("7. Management", """### Treatment *(TOM p790)*
* **No symptoms:** no treatment; may resolve in **2 years**.
* **Symptoms:** corticosteroid.
* **Refractory:** methotrexate, azathioprine, chlorambucil, cyclophosphamide."""),
        _sec("8. Viva Pearls & Must-Draw", """* **Heerfordt: gland, eye, face, fever. Lofgren: legs, lungs, joints** *(TOM p789)*."""),
    ], [
        _cmp("Heerfordt's versus Lofgren's Syndrome (TOM p789)", "Heerfordt's|Lofgren's", "Parotid enlargement|Bilateral hilar nodes", "Anterior uveitis|Erythema nodosum", "Facial paralysis, fever|Arthralgia"),
        _cmp("Kveim Test versus Mantoux Test (TOM p726, p789)", "Feature|Kveim-Siltzbach|Mantoux", "Injected|Human sarcoid tissue|PPD", "Read|One month, by histology|By size of induration", "Disease|Sarcoidosis|Tuberculosis"),
    ], "Four small chest outlines for stages 0 to 3, and a face with parotid swelling, red eye and facial palsy.", [
        "Other name for sarcoidosis?|Boeck's sarcoid [TOM p789]", "Which immunity is impaired?|Cell-mediated [TOM p789]", "Who is affected?|Young adults, females, more in blacks [TOM p789]", "What is lupus pernio?|Raised red-violet skin patches that do not ulcerate [TOM p789]", "Components of Heerfordt's syndrome?|Parotid enlargement, anterior uveitis, facial paralysis and fever [TOM p789]",
        "Components of Lofgren's syndrome?|Erythema nodosum, hilar nodes and arthralgia [TOM p789]", "Jaw radiograph?|Ill-defined radiolucency without expansion [TOM p789]", "Chest stage 1?|Bilateral hilar nodes with clear lungs [TOM p789]", "Chest stage 3?|Lung changes without enlarged nodes [TOM p789]", "What is injected in the Kveim test?|Saline suspension of human sarcoid tissue [TOM p789]",
        "When is it read?|One month later [TOM p789]", "Two histological bodies?|Asteroid and Schaumann bodies [TOM p790]", "When is no treatment needed?|In the asymptomatic patient [TOM p790]"]),

    _topic("midline_granuloma_cgd", "Midline Lethal Granuloma and Chronic Granulomatous Disease", _LONG, [
        "Midline lethal granuloma: idiopathic destruction of nose, palate, face, pharynx (TOM p790).",
        "Linked to T cell lymphoproliferative disorder (TOM p790).",
        "No lung or kidney lesion; radiation of 5000 rad (TOM p790).",
        "Chronic granulomatous disease: X-linked leukocyte enzyme defect (TOM p790).",
        "It cannot kill catalase-positive organisms; neutrophil function test (TOM p790-791)."
    ], "A hole in the middle of the palate has a short list: gumma, Wegener's, mucormycosis, midline lethal granuloma. Biopsy decides (TOM p790).", [
        _lq([("L", "Describe the etiology, clinical features, diagnosis and management of midline lethal granuloma."),
             ("S", "Midline lethal granuloma (TB). (a) Chronic granulomatous disease; (b) Differential diagnosis of midline lethal granuloma."),
             ("B", "(1) Catalase-positive organisms; (2) Dose of radiation in midline lethal granuloma.")],
            [("Midline lethal granuloma", "It is described as idiopathic progressive destruction of nose, palate, face and pharynx.", "TOM p790")], _BOOK),
        _sec("2. Midline Lethal Granuloma: Nature", """### Etiology *(TOM p790)*
Also malignant granuloma, midline lethal granulomatous ulceration, midline nonhealing granuloma.
* Dysfunction of the immune mechanism of granuloma formation.
* Fulminant **hypersensitivity** to an unidentified antigen.
* **Vascular allergy**, like the Arthus phenomenon or periarteritis nodosa.
* Associated with **T cell lymphoproliferative disorders**."""),
        _sec("3. Midline Lethal Granuloma: Clinical Features", """### Course *(TOM p790)*
1. Adults. A **stuffy nose** for a month to several years, then superficial **ulceration of the palate or nasal septum**, sometimes painful.
2. Spreads from the palate into the nose and then outside.
3. **Palatal, nasal and malar bones** necrose and sequestrate; the entire palate is often lost.
4. Purulent discharge from eyes and nose; sinus tracts; face sloughs, leaving an opening into the nasopharynx and mouth.
5. **Death** from exhaustion, or hemorrhage from a large vessel."""),
        _sec("4. Midline Lethal Granuloma: Diagnosis and Management", """### Diagnosis *(TOM p790)*
**Biopsy:** extensive necrosis, some inflammatory cells, occasional new capillaries.
* **Wegener's granulomatosis** has lung and kidney disease.
* **Noma:** location is the difference; here it is the midline.

### Treatment *(TOM p790)*
**Radiation, 5000 rad:** remission of over **15 years** reported. **Corticosteroids** help some."""),
        _sec("5. Chronic Granulomatous Disease", """### Defect *(TOM p790)*
Uncommon, **X-linked**. Leukocyte enzyme defect with less oxidative metabolism: **catalase-positive** organisms, including staphylococci, are not destroyed.

### Clinical Features *(TOM p790-791)*
* Mostly males; infants and children.
* Infection of nodes, lung, liver, spleen, bone and skin. Facial necrosis and granulomas. Abscess, septicemia, pneumonia, pericarditis, meningitis, osteomyelitis.

### Mouth *(TOM p791)*
* **Sessile, lobulated, firm, nontender nodules** of normal color, with little redness.
* Later a deep painless central ulcer with a rolled nonerythematous border, **like squamous cell carcinoma**.
* Diffuse stomatitis; **benign migratory glossitis**.

### Diagnosis and Treatment *(TOM p791)*
* **Neutrophil function test.**
* Localized lesion: conservative excision and reconstruction.
* Intralesional and systemic corticosteroid, low-dose radiotherapy, methotrexate, dapsone, sulfasalazine, hydroxychloroquine. None is universally effective *(the book words this for orofacial granulomatosis)*."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Lethal granuloma stays in the midline and spares lung and kidney** *(TOM p790)*.
* **Boy with repeated staphylococcal abscesses: test the neutrophils** *(TOM p790-791)*."""),
    ], [
        _cmp("Midline Lethal Granuloma versus Noma (TOM p728, p790)", "Feature|Midline lethal granuloma|Noma", "Location|Midline: palate, nose|Cheek", "Patient|Adult|Debilitated child", "Cause|Unknown, T cell link|Bacterial"),
        _cmp("Two Granulomatous Diseases (TOM p790-791)", "Feature|Midline lethal granuloma|Chronic granulomatous disease", "Age|Adults|Infants and children", "Defect|Immune, idiopathic|Leukocyte enzyme, X-linked", "Oral lesion|Destroyed palate|Sessile nodules"),
    ], "Face and palate with destruction kept to the midline, and a neutrophil holding living staphylococci it cannot kill.", [
        "Which sites does midline lethal granuloma destroy?|Nose, palate, face and pharynx [TOM p790]", "Which cell disorder is linked?|T cell lymphoproliferative disorder [TOM p790]", "First symptom?|Stuffy nose [TOM p790]", "How does it differ from Wegener's granulomatosis?|No lung or kidney disease [TOM p790]", "Radiation dose?|5000 rad [TOM p790]", "Cause of death?|Exhaustion or hemorrhage [TOM p790]", "Biopsy?|Extensive necrosis with some inflammatory cells [TOM p790]",
        "Inheritance of chronic granulomatous disease?|X-linked [TOM p790]", "Which organisms are not killed?|Catalase-positive, including staphylococci [TOM p790]", "Which cell is defective?|Leukocyte [TOM p790]", "Oral lesion?|Sessile, lobulated, nontender nodules [TOM p791]", "Which cancer can its ulcer imitate?|Squamous cell carcinoma [TOM p791]", "Diagnostic test?|Neutrophil function test [TOM p791]"]),

    _topic("scleroderma", "Scleroderma (Systemic Sclerosis)", _LONG, [
        "Hidebound disease: hard tight skin, fibrosis of connective tissue and vessels (TOM p791).",
        "Systemic form; localized form is morphea or linear (TOM p791).",
        "30 to 50 years, female 3:1; Raynaud's phenomenon first (TOM p791).",
        "Mask-like and mouse facies, microstomia, tobacco pouch mouth, stiff tongue, short frenum (TOM p792).",
        "Ligament space 2 to 4 times wider with intact lamina dura; angle of mandible resorbed (TOM p792)."
    ], "Look at the lingual frenum first: its shortening is usually the first oral change (TOM p792).", [
        _lq([("L", "Describe the types, etiology, clinical, oral and radiographic features and management of scleroderma."),
             ("S", "(a) Oral manifestations of scleroderma; (b) Radiographic features of scleroderma; (c) Morphea."),
             ("B", "(1) Raynaud's phenomenon; (2) En coup de sabre; (3) Tobacco pouch mouth; (4) Mouse facies.")],
            [("Scleroderma", "It is rare collagen disorder, which is characterized by hardening and tightening of the skin that can manifest as either localized or systemic form.", "TOM p791")]),
        _sec("2. Types", """### Classification *(TOM p791-792)*

| Type | Features |
| :--- | :--- |
| **Systemic (progressive systemic sclerosis)** | Diffuse; skin and internal organs |
| **Localized: morphea (circumscribed)** | Skin only; sides of chest and thighs; months to many years. Violaceous patches enlarge, harden, lose hair and sweating, then become depressed hypo- or hyperpigmented areas; rigid, atrophic, shiny |
| **Localized: linear** | Face, scalp, frontoparietal region, or a thin band along a limb with muscle, bone and joint below. **En coup de sabre:** a furrow with a raised ridge on one side, like a sabre cut |

Greek *sclero*, hard, and *derma*, skin."""),
        _sec("3. Etiology", """### Theories *(TOM p791)*
* **Endocrine:** thyroid and parathyroid disturbance.
* **Vascular:** endarteritis obliterans.
* **Nervous:** lesions follow nerves.
* **Toxic or infectious:** shock, pneumonia, influenza, diphtheria, exanthematous disease.
* **Allergic:** antigen-antibody reaction.
* **Environmental:** silica dust, vinyl chloride, benzene, tryptophan."""),
        _sec("4. Clinical Features: Systemic Form", """### Presentation *(TOM p791)*
* Begins in childhood or young adults; peak **30 to 50 years; females 3:1**. Starts on face, hand or trunk.
* **First sign: Raynaud's phenomenon**, paroxysmal vasospasm of the fingers.
* Indurated edema, neuralgia, paresthesia; within months the skin is **tight and hard** and movement is limited.
* Hyperpigmentation, telangiectasia, subcutaneous calcification; internal organs, including kidney.
* **Acroosteolysis:** terminal phalanges resorb; claw-like fingers.
* May go with **Parry-Romberg syndrome** (progressive hemifacial atrophy)."""),
        _sec("5. Oral Manifestations", """### Face and Mouth *(TOM p792)*
Sites: tongue, soft palate, lips, larynx. Mild edema, then atrophy and induration.

| Part | Change |
| :--- | :--- |
| **Face** | Smooth, taut, **mask-like**; atrophied nasal alae give the pinched nose of **mouse facies** |
| **Lips** | Thin, rigid; **microstomia**; furrows radiate from the vermilion: **tobacco pouch or purse string mouth** |
| **Tongue** | Hard, rigid, loses papillae, livid; at the end a stiff reduced body on the floor. Speech and swallowing difficult |
| **Lingual frenum** | Usually the **first** oral change: shortens, becomes tendinous, disappears |
| **Nerve** | Mandibular resorption may press on the inferior alveolar nerve |
| **Joint** | Tight tissues: **pseudoankylosis** |
| **Others** | Dysphagia (esophagus), salivary hypofunction, gingival hyperplasia from calcium channel blockers |"""),
        _sec("6. Radiographic Features", """### Jaws *(TOM p792-793)*
* **Periodontal ligament** two to four times normal width, most in posterior teeth, **lamina dura intact**.
* **Resorption at the angle of the mandible**, bilateral and symmetrical, smooth sharp border, where the masseter is attached.
* **Condyle and coronoid** partly or completely resorbed, from abnormal muscle pull or soft tissue pressure.

The `DMR Reference` description is in the topic Progressive Systemic Sclerosis: Jaw Changes, in the bone disease chapter *(DMR p675)*."""),
        _sec("7. Diagnosis and Management", """### Diagnosis *(TOM p793)*
Claw-like ulcerated fingers, Raynaud's phenomenon, shiny skin, tobacco pouch mouth. **Anticentromere and anti-Scl-70 antibodies.**

### Treatment *(TOM p793)*
* **D-penicillamine:** less cross-linking of collagen and immunosuppression.
* **Extracorporeal photochemotherapy** for skin.
* **ACE inhibitor and calcium channel blocker** for hypertension.
* **Dental:** stretching exercises with an increasing number of **tongue blades** between the posterior teeth; bilateral commissure removal if not enough. A resorbed angle may **fracture**: avoid trauma."""),
        _sec("8. Viva Pearls & Must-Draw", """* **Wide ligament, sound lamina dura, eaten angle** *(TOM p792)*.
* **CREST-like signs in the hand, purse string at the mouth** *(features from TOM p791-792; the word CREST is extra, not in the source)*."""),
    ], [
        _cmp("Systemic versus Localized Scleroderma (TOM p791-792)", "Feature|Systemic|Morphea|Linear", "Extent|Skin and organs|Skin patch|Band with muscle and bone", "Site|Face, hands, trunk|Chest, thighs|Face, scalp, limb", "Named sign|Raynaud's phenomenon|Hidebound patch|En coup de sabre"),
        _cmp("Widened Ligament Space (TOM p791-792)", "Cause|Clue", "Scleroderma|All teeth, posterior most, lamina dura intact, tight skin", "Other causes|Check for a tumor or trauma from occlusion (extra, not in this chapter)"),
    ], "A tooth with a wide ligament space and intact lamina dura, a mandible with both angles resorbed, and a purse string mouth.", [
        "Other name for scleroderma?|Hidebound disease or systemic sclerosis [TOM p791]", "First sign of the systemic form?|Raynaud's phenomenon [TOM p791]", "Sex ratio?|Female 3:1 [TOM p791]", "What is acroosteolysis?|Resorption of the terminal phalanges [TOM p791]", "What is en coup de sabre?|A furrow with an elevated ridge, like a sabre cut [TOM p792]", "What gives mouse facies?|Atrophied nasal alae with a pinched nose [TOM p792]", "First oral change?|Shortening of the lingual frenum [TOM p792]",
        "What is tobacco pouch mouth?|Furrows radiating from the vermilion border [TOM p792]", "How wide is the ligament space?|Two to four times normal [TOM p792]", "Is the lamina dura lost?|No, it is intact [TOM p792]", "Where does the mandible resorb?|At the angle, bilaterally [TOM p792]", "Which antibodies are found?|Anticentromere and anti-Scl-70 [TOM p793]", "Which drug reduces skin thickening?|D-penicillamine [TOM p793]", "How is mouth opening improved?|Stretching with increasing tongue blades [TOM p793]"]),

    _topic("kawasaki", "Kawasaki Disease", _SHORT, [
        "Mucocutaneous lymph node syndrome: vasculitis of medium and large arteries (TOM p793).",
        "3 months to 12 years; fever over 38.5 degrees C for 5 days (TOM p793).",
        "Four of five criteria needed (TOM p793).",
        "Strawberry tongue; cracked cherry red lips (TOM p793).",
        "Intravenous gammaglobulin; watch for coronary aneurysm (TOM p793)."
    ], "A feverish child with cracked cherry lips needs a heart examination, not a mouth ulcer gel (TOM p793).", [
        _lq([("L", "Describe the clinical features, oral manifestations, diagnostic criteria and management of Kawasaki disease."),
             ("S", "(a) Diagnostic criteria of Kawasaki disease; (b) Oral manifestations of Kawasaki disease."),
             ("B", "(1) Strawberry tongue; (2) Cardiac sequelae of Kawasaki disease.")],
            [("Kawasaki disease", "Kawasaki disease, or mucocutaneous lymph node syndrome, is a vasculitis that affects medium and large arteries with a corresponding cutaneous lymph node syndrome.", "TOM p793")]),
        _sec("2. Clinical Features", """### Presentation *(TOM p793)*
* Children, **3 months to 12 years**. Acute edema and erythema of hands and feet, fever, rash.
* Fever must exceed **38.5 degrees C (101.3 degrees F) for 5 days**.
* Bilateral conjunctival congestion; indurative edema; red palms and soles; fingers and toes **peel at 2 to 3 weeks**.
* Polymorphous rash of the torso without vesicles or crusts.
* Acute **nonpurulent** cervical lymph node swelling.
* **Heart:** myocarditis within a week of the fever; aneurysm; myocardial infarction."""),
        _sec("3. Oral Manifestations", """### In the Mouth *(TOM p793)*
* **Strawberry tongue:** red swollen papillae, diffuse redness of mouth and pharynx, sometimes gingival ulcers.
* **Lips:** cracked, cherry red, swollen, bleeding.
* **Facial palsy** sometimes."""),
        _sec("4. Diagnosis", """### Four of Five Criteria *(TOM p793)*
1. Edema, erythema or desquamation of the extremities
2. Polymorphous exanthem
3. Bilateral conjunctival injection
4. Oral erythema and strawberry tongue
5. Acute cervical adenopathy

**Laboratory:** proteinuria, leukocytosis, raised ESR, positive C-reactive protein."""),
        _sec("5. Management", """### Treatment *(TOM p793)*
**Intravenous gammaglobulin**, the most effective. Aspirin or systemic steroid in some."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Eyes, mouth, hands, rash, nodes** *(TOM p793)*.
* **Strawberry tongue also belongs to scarlet fever, which has a streptococcal throat** *(TOM p729, p793)*."""),
    ], [
        _cmp("Kawasaki Disease versus Scarlet Fever (TOM p729, p793)", "Feature|Kawasaki|Scarlet fever", "Cause|Vasculitis|Streptococcus", "Tongue|Strawberry|Strawberry, then raspberry", "Danger|Coronary aneurysm|Streptococcal complications", "Treatment|Gammaglobulin, aspirin|Penicillin"),
    ], "A child with five numbered criteria: hands, rash, eyes, tongue and neck node; with the heart marked in red.", [
        "Other name for Kawasaki disease?|Mucocutaneous lymph node syndrome [TOM p793]", "Which vessels are affected?|Medium and large arteries [TOM p793]", "Age range?|3 months to 12 years [TOM p793]", "Fever needed for diagnosis?|Above 38.5 degrees C for 5 days [TOM p793]", "How many criteria are needed?|4 of 5 [TOM p793]", "Are the nodes purulent?|No [TOM p793]",
        "Tongue sign?|Strawberry tongue [TOM p793]", "Lips?|Cracked, cherry red, swollen and hemorrhagic [TOM p793]", "When do palms and soles peel?|Within 2 to 3 weeks [TOM p793]", "When does myocarditis occur?|Within a week after the fever [TOM p793]", "Most effective treatment?|Intravenous gammaglobulin [TOM p793]", "Two serious cardiac sequelae?|Aneurysm and myocardial infarction [TOM p793]"]),

    _topic("pityriasis_incontinentia", "Pityriasis Rosea and Incontinentia Pigmenti", _SHORT, [
        "Pityriasis rosea: herald spot 7 to 10 days before the rash; self-limiting (TOM p793-794).",
        "Ovoid lesions along skin cleavage lines with silvery scales (TOM p794).",
        "Incontinentia pigmenti: Bloch-Sulzberger, sex-linked dominant, females only (TOM p794).",
        "Vesicular, verrucous, hyperpigmented, atrophic stages (TOM p794).",
        "Peg and cone teeth, missing teeth, delayed eruption (TOM p794)."
    ], "Cone-shaped teeth in a girl with swirled brown skin: incontinentia pigmenti (TOM p794).", [
        _lq([("L", "Describe the clinical and oral features of pityriasis rosea and incontinentia pigmenti."),
             ("S", "(a) Pityriasis rosea; (b) Incontinentia pigmenti; (c) Stages of incontinentia pigmenti."),
             ("B", "(1) Herald spot; (2) Why the name incontinentia pigmenti; (3) Teeth in Bloch-Sulzberger syndrome.")],
            [("Pityriasis rosea", "It is an acute skin eruption of unknown etiology.", "TOM p793")]),
        _sec("2. Pityriasis Rosea: Clinical Features", """### Skin *(TOM p793-794)*
* Young adults, no sex predilection, **spring and autumn**. Mild headache, low fever, cervical nodes.
* **Herald spot:** bright red, **3 to 4 cm**, 7 to 10 days before the general rash.
* **Rash:** superficial light red macules or papules, **ovoid with the long axis along the lines of cleavage**, thin silvery scales."""),
        _sec("3. Pityriasis Rosea: Mouth and Treatment", """### Oral Lesion *(TOM p794)*
* With or after the skin rash. **Buccal mucosa**; also tongue and palate.
* Erythematous macule, with or without a grayish desquamating center; single or multiple, irregular, sometimes raised border; few mm to **1 to 2 cm**.
* **Histology:** acanthosis, focal parakeratosis with microvesicles, or scattered leukocytes in the epithelium.
* **No treatment:** rapid spontaneous regression."""),
        _sec("4. Incontinentia Pigmenti: Clinical Features", """### Skin Stages *(TOM p794)*
Appears shortly after birth, **only in females**. Red and vesiculobullous lesions of trunk and limbs often disappear and reappear, then give way to white keratotic, lichenoid, papillary or verrucous lesions for some months. Brownish gray streaked macules may follow in infants.

| Stage | Feature |
| :--- | :--- |
| **Vesicular** | Vesiculobullous lesions of trunk and limbs; resolves within **4 months** |
| **Verrucous** | Verrucous plaques; resolves by **6 months** |
| **Hyperpigmentation** | Brown swirling pattern |
| **Atrophy and depigmentation** | Pale atrophic skin |

* **Name:** melanin drops out of the epithelium into chromatophores of the upper dermis (incontinence).
* **Others:** cataract, optic atrophy, strabismus, retrolental fibroplasia, nervous system and skeletal lesions."""),
        _sec("5. Incontinentia Pigmenti: Mouth, Diagnosis and Care", """### Teeth *(TOM p794)*
Both dentitions: delayed eruption, **peg and cone shaped crowns**, missing and malformed teeth, additional cusps.

* **Biopsy:** intraepithelial clefts filled with **eosinophils**; melanin in macrophages.
* **Care:** orthodontic and prosthetic correction."""),
        _sec("6. Viva Pearls & Must-Draw", """* **One herald, then a crowd** *(TOM p793-794)*.
* **Blister, wart, swirl, scar: the four stages in order** *(TOM p794)*."""),
    ], [
        _cmp("Pityriasis Rosea versus Incontinentia Pigmenti (TOM p793-794)", "Feature|Pityriasis rosea|Incontinentia pigmenti", "Age|Young adults|Birth", "Sex|Equal|Females only", "Cause|Unknown|Sex-linked dominant", "Oral effect|Macule on the mucosa|Defects of the teeth", "Course|Self-limiting|Passes through four stages"),
    ], "A back with one large herald patch and small ovals along cleavage lines, beside cone-shaped incisors.", [
        "What is the herald spot?|The primary lesion, 7 to 10 days before the rash [TOM p793]", "Its size?|3 to 4 cm [TOM p794]", "How do lesions of pityriasis rosea lie?|Long axis along the lines of cleavage [TOM p794]", "Seasons of pityriasis rosea?|Spring and autumn [TOM p793]", "Commonest oral site?|Buccal mucosa [TOM p794]", "Treatment of pityriasis rosea?|None, it is self-limiting [TOM p794]",
        "Other name for incontinentia pigmenti?|Bloch-Sulzberger syndrome [TOM p794]", "Its inheritance?|Sex-linked dominant [TOM p794]", "Name its four stages.|Vesicular, verrucous, hyperpigmentation, and atrophy with depigmentation [TOM p794]", "Why is it called incontinence?|Melanin drops into the upper dermis [TOM p794]", "Shape of the teeth?|Peg and cone [TOM p794]", "Cell seen in the clefts?|Eosinophil [TOM p794]"]),

    _topic("acanthosis_nigricans", "Acanthosis Nigricans", _SHORT, [
        "Velvety brownish skin; benign, malignant and pseudo forms (TOM p795).",
        "Malignant form: adenocarcinoma of the stomach (TOM p795).",
        "Pseudoacanthosis is commonest, with endocrinopathy (TOM p795).",
        "Oral lesions are commonest in the malignant form (TOM p795).",
        "Shaggy tongue, papillomatous lips, velvety white cheek (TOM p795)."
    ], "Papillomatous lips and a shaggy tongue in an older patient call for a stomach examination (TOM p795).", [
        _lq([("L", "Describe the types, clinical features and oral manifestations of acanthosis nigricans."),
             ("S", "(a) Malignant acanthosis nigricans; (b) Oral manifestations of acanthosis nigricans."),
             ("B", "(1) Pseudoacanthosis nigricans; (2) Tongue in acanthosis nigricans.")],
            [("Acanthosis nigricans", "It is acquired dermatological disorder characterized by velvety brownish discoloration of the skin.", "TOM p795")]),
        _sec("2. Types", """### Three Forms *(TOM p795)*

| Type | Features |
| :--- | :--- |
| **Benign** | At birth or later childhood; genetic, dominant |
| **Malignant** | With internal malignancy such as **adenocarcinoma of the stomach**; older people |
| **Pseudoacanthosis nigricans** | Commonest; with endocrinopathy |"""),
        _sec("3. Clinical Features", """### Skin *(TOM p795)*
**Axilla, palms, soles, face and neck.** Symmetric. From mild pigment with small papillary patches, to heavy pigment with aggressive verrucous lesions over much of the skin. Generalized pruritus."""),
        _sec("4. Oral Manifestations", """### Commonest in the Malignant Form *(TOM p795)*
* **Tongue and lips** most, then buccal mucosa.
* **Tongue:** long filiform papillae; shaggy, papillomatous dorsum.
* **Lips:** enlarged with papillomatous growths, most at the angle of the mouth.
* **Buccal mucosa:** velvety white, occasional papillary lesion.
* **Gingiva:** hyperplasia; interdental gingiva may cover the teeth and interfere with eating."""),
        _sec("5. Diagnosis and Management", """### Tests and Treatment *(TOM p795)*
Brown skin with velvety white buccal mucosa (the book prints "scleroderma" in this sentence: a misprint). **Histology:** marked acanthosis with peculiar parakeratosis. **Keratolytic** improves the look of the benign form."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Mouth involved: think malignant** *(TOM p795)*."""),
    ], [
        _cmp("Benign versus Malignant Form (TOM p795)", "Feature|Benign|Malignant", "Age|Birth or childhood|Older", "Cause|Dominant inheritance|Internal cancer, stomach", "Mouth|Less often|Commonly involved"),
    ], "Neck and axilla with dark velvety folds, and a shaggy tongue with papillomatous lip corners.", [
        "Look of the skin?|Velvety brownish [TOM p795]", "Three types?|Benign, malignant and pseudoacanthosis nigricans [TOM p795]", "Commonest type?|Pseudoacanthosis nigricans [TOM p795]", "Which cancer is linked?|Adenocarcinoma of the stomach [TOM p795]", "What goes with the pseudo form?|Endocrinopathy [TOM p795]", "Common skin sites?|Axilla, palms, soles, face and neck [TOM p795]",
        "Which form has most oral lesions?|Malignant [TOM p795]", "Commonest oral sites?|Tongue and lips [TOM p795]", "What happens to the filiform papillae?|Hypertrophy, giving a shaggy surface [TOM p795]", "Buccal mucosa?|Velvety white [TOM p795]", "Gingival change?|Hyperplasia that may cover the teeth [TOM p795]", "Histology?|Marked acanthosis with parakeratosis [TOM p795]"]),

    _topic("ehlers_danlos", "Ehlers-Danlos Syndrome", _SHORT, [
        "Cutis hyperelastica: inherited defect of collagen synthesis (TOM p795).",
        "Stretchy skin, loose joints, fragile vessels, poor healing (TOM p795).",
        "Papyraceous (cigarette paper) scars (TOM p795).",
        "Gorlin sign: tongue tip touches the nose (TOM p795).",
        "Fragile mucosa, jaw dislocation, pulp stones (TOM p795)."
    ], "The clotting time is normal, yet the patient bleeds: the vessel wall is at fault (TOM p795).", [
        _lq([("L", "Describe the clinical and oral manifestations of Ehlers-Danlos syndrome and its dental importance."),
             ("S", "(a) Oral manifestations of Ehlers-Danlos syndrome; (b) Scars in Ehlers-Danlos syndrome."),
             ("B", "(1) Gorlin sign; (2) Rubber man.")],
            [("Ehlers-Danlos syndrome", "It is also called as cutis hyperelastica and it is a group of hereditary disorders of connective tissue.", "TOM p795")]),
        _sec("2. Clinical Features", """### Body *(TOM p795)*
* **Hyperelastic skin** ("rubber man"), hyperextensible joints, fragile skin and vessels, bruising, defective healing.
* **Rupture of large arteries and intestine:** life-threatening.
* **Face:** hypertelorism, wide nasal bridge, epicanthic folds, protruding ears, frontal bossing.
* **Movable subcutaneous nodules:** fibrosed fat lobules.
* **Papyraceous scars:** spread instead of contracting, like **crumpled cigarette paper**."""),
        _sec("3. Oral Manifestations", """### Mouth *(TOM p795)*
* **Mucosa:** normal color, very fragile, bruises easily.
* **Gingiva:** bleeds after toothbrushing.
* **Gorlin sign:** the tongue tip touches the nose.
* **TMJ:** hypermobile, repeated dislocation.
* **Teeth:** dentinoenamel junction not scalloped, irregular dentin, **pulp stones**, enamel hypoplasia."""),
        _sec("4. Diagnosis", """### Tests *(TOM p795)*
**Clotting time normal; capillary fragility test usually positive.**"""),
        _sec("5. Management", """### Care *(TOM p795)*
No specific treatment. Operate carefully: healing is poor."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Stretch, bruise, dislocate** *(TOM p795)*."""),
    ], [
        _cmp("Ehlers-Danlos versus Marfan's Syndrome (TOM p795, p835-836)", "Feature|Ehlers-Danlos|Marfan's", "Skin|Hyperelastic, fragile|Not the main sign", "Skeleton|Loose joints|Long spider fingers", "Vessel danger|Rupture of large arteries|Aorta", "Mouth|Fragile mucosa, Gorlin sign|High palate, bifid uvula"),
    ], "A face touching the nose with the tongue, stretched skin of the forearm, and a wide thin scar.", [
        "Other name for Ehlers-Danlos syndrome?|Cutis hyperelastica [TOM p795]", "Which protein is defective?|Collagen [TOM p795]", "What is Gorlin sign?|The tongue tip can touch the nose [TOM p795]", "What do the scars resemble?|Crumpled cigarette paper [TOM p795]", "What are the subcutaneous nodules?|Fibrosed lobules of fat [TOM p795]", "Life-threatening event?|Rupture of large arteries or intestine [TOM p795]",
        "Joint problem in the jaw?|Repeated dislocation of the TMJ [TOM p795]", "Dentinoenamel junction?|It lacks normal scalloping [TOM p795]", "Pulp change?|Pulp stones [TOM p795]", "Clotting time?|Normal [TOM p795]", "Capillary fragility test?|Usually positive [TOM p795]", "Surgical precaution?|Careful surgery because healing is poor [TOM p795]"]),

    _topic("tuberous_sclerosis", "Tuberous Sclerosis", _SHORT, [
        "Epiloia, Bourneville syndrome; autosomal dominant (TOM p795).",
        "Adenoma sebaceum: angiofibromas of the nasolabial fold (TOM p796).",
        "Shagreen patch, ash-leaf spot, seizures, mental retardation (TOM p796).",
        "Heart rhabdomyoma; angiomyolipoma (TOM p796).",
        "Pitted enamel; fibrous papules of the anterior gingiva (TOM p796)."
    ], "Pits on the front teeth plus small bumps beside the nose plus fits: tuberous sclerosis (TOM p796).", [
        _lq([("L", "Describe the clinical features, oral manifestations and management of tuberous sclerosis."),
             ("S", "(a) Skin lesions of tuberous sclerosis; (b) Oral lesions of tuberous sclerosis."),
             ("B", "(1) Adenoma sebaceum; (2) Shagreen patch; (3) Ash-leaf spot.")]),
        _sec("2. Clinical Features", """### Skin, Brain, Heart *(TOM p796)*

| Lesion | What it is |
| :--- | :--- |
| **Facial angiofibroma (adenoma sebaceum)** | Smooth papules on the nasolabial fold; also under nail margins |
| **Shagreen patch** | Skin like shark-skin shagreen cloth |
| **Ash-leaf spot** | On the skin surface |
| **Brain** | Seizures, mental retardation; potato-like tubers at autopsy |
| **Cardiac rhabdomyoma** | Heart tumor that hampers the myocardium |
| **Angiomyolipoma** | Tumor of vessel, smooth muscle and fat |"""),
        _sec("3. Oral Manifestations", """### Mouth *(TOM p796)*
* **Pitting enamel defect** on the facial surface of permanent teeth.
* **Fibrous papules**, most on the anterior gingiva. Sometimes diffuse gingival enlargement."""),
        _sec("4. Diagnosis", """### Clinical and Biopsy *(TOM p796)*
Facial angiofibroma, shagreen patch, mental retardation and heart tumor (printed here as cardiac angiolipoma). Biopsy of the gingival lesion: **nonspecific fibrous hyperplasia**."""),
        _sec("5. Management", """### Care *(TOM p796)*
Anticonvulsants for seizures. **Phenytoin makes oral hygiene very important.**"""),
        _sec("6. Viva Pearls & Must-Draw", """* **Two reasons for large gingiva: the disease itself and phenytoin** *(TOM p796)*."""),
    ], [
        _cmp("Three Skin Signs (TOM p796)", "Sign|Look", "Adenoma sebaceum|Smooth papules at the nasolabial fold", "Shagreen patch|Shark-skin texture", "Ash-leaf spot|Spot on the skin surface"),
        _cmp("Gingival Enlargement (TOM p796)", "Cause|Clue", "Tuberous sclerosis|Fibrous papules, anterior gingiva", "Phenytoin|Drug history"),
    ], "Face with papules in the nasolabial folds, pitted incisors, and a brain and heart with tumors.", [
        "Other name for tuberous sclerosis?|Epiloia or Bourneville syndrome [TOM p795]", "Inheritance?|Autosomal dominant [TOM p795]", "What is adenoma sebaceum?|Facial angiofibroma [TOM p796]", "Site of adenoma sebaceum?|Nasolabial fold [TOM p796]", "What does a shagreen patch resemble?|Shark skin [TOM p796]", "Two brain features?|Seizure and mental retardation [TOM p796]", "Why the name tuberous?|Potato-like tubers in the brain [TOM p796]",
        "Heart tumor?|Rhabdomyoma [TOM p796]", "Tooth defect?|Pits on the facial surface of permanent teeth [TOM p796]", "Site of oral fibrous papules?|Anterior gingiva [TOM p796]", "Biopsy of the gingival lesion?|Nonspecific fibrous hyperplasia [TOM p796]", "Why is oral hygiene vital?|Phenytoin is given [TOM p796]"]),

    _topic("skin_spots_growths", "Seborrheic Keratosis, Sebaceous Hyperplasia, Actinic Lentigo and Melasma", _SHORT, [
        "Seborrheic keratosis: stuck-on brown lesion of basal cells (TOM p796).",
        "Leser-Trelat sign: sudden crop with itching means internal cancer (TOM p796).",
        "Sebaceous hyperplasia: yellow papule with a dimple; sebum on pressing (TOM p796).",
        "Actinic lentigo: sun damage, dorsum of hand, 40 to 70 years (TOM p797).",
        "Melasma: mask of pregnancy (TOM p797)."
    ], "Press the lesion: sebum means sebaceous hyperplasia, but biopsy still excludes basal cell carcinoma (TOM p796).", [
        _lq([("L", "Discuss the benign spots and growths of the facial skin that a dentist may see."),
             ("S", "(a) Seborrheic keratosis; (b) Melasma; (c) Actinic lentigo; (d) Sebaceous hyperplasia."),
             ("B", "(1) Leser-Trelat sign; (2) Dermatosis papulosa nigra; (3) Mask of pregnancy.")],
            [("Seborrheic keratosis", "It is a skin lesion which is characterized by benign proliferation of epidermal basal cells.", "TOM p796"), ("Sebaceous hyperplasia", "It is localized proliferation of sebaceous gland of skin.", "TOM p796"),
             ("Melasma", "It is symmetric hyperpigmentation of sun exposed skin, face and neck.", "TOM p797")]),
        _sec("2. Seborrheic Keratosis", """### Features *(TOM p796)*
* Older people, seen from the fourth decade; face, trunk, extremities.
* Multiple small tan to brown macules that enlarge and look **stuck on**; surface fissured, pitted, verrucous; under **2 cm**.
* **Dermatosis papulosa nigra:** in black people; small dark brown papules of the zygomatic and periorbital region.
* **Leser-Trelat sign:** sudden appearance with pruritus: **internal malignancy**.
* **Histology:** exophytic basal cells, surface keratin, acanthosis, papillomatosis. **Treatment:** liquid nitrogen cryotherapy."""),
        _sec("3. Sebaceous Hyperplasia", """### Features *(TOM p796)*
* Older people, fourth decade; **cheeks and forehead**. Painless, soft, yellow and white, with a **central depression** where the duct ends.
* **Compression test:** thick yellow sebum comes out.
* **Histology:** enlarged glands around central ducts. **Excisional biopsy** separates it from basal cell carcinoma."""),
        _sec("4. Actinic Lentigo", """### Features *(TOM p797)*
* Solar lentigo, age spot, liver spot, senile lentigo: **ultraviolet damage**.
* **40 to 70 years**, white people; dorsum of hand, face, arms.
* Multiple uniform brown to tan macules, well demarcated and irregular, under **5 mm**.
* **Histology:** elongated club-shaped rete pegs. **Treatment:** topical retinoic acid; ruby laser *(printed Q-shaped; Q-switched is meant)*."""),
        _sec("5. Melasma", """### Features *(TOM p797)*
* Usually with pregnancy: **mask of pregnancy**. Adult women.
* Midface, forehead, upper lip, chin. **Bilateral** light to dark brown macules, few mm to **2 cm**; may darken.
* **Histology:** more melanin in the epidermis. **Treatment:** **3 percent hydroquinone and tretinoin**."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Sudden crop: search for cancer. Slow spots: sun and age** *(TOM p796-797)*."""),
    ], [
        _cmp("Four Facial Lesions (TOM p796-797)", "Lesion|Look|Size|Treatment", "Seborrheic keratosis|Stuck-on, verrucous|Under 2 cm|Cryotherapy", "Sebaceous hyperplasia|Yellow with a dimple|Not given|Excisional biopsy", "Actinic lentigo|Flat uniform brown|Under 5 mm|Retinoic acid, laser", "Melasma|Bilateral flat brown|Few mm to 2 cm|Hydroquinone, tretinoin"),
    ], "One face with the four lesions: stuck-on plaque, dimpled yellow papule, small sun spots, and a symmetrical butterfly of melasma.", [
        "Which cells proliferate in seborrheic keratosis?|Epidermal basal cells [TOM p796]", "How do the lesions look?|Stuck onto the skin [TOM p796]", "What is Leser-Trelat sign?|Sudden seborrheic keratosis with pruritus, linked to internal malignancy [TOM p796]", "What is dermatosis papulosa nigra?|Small dark papules of the zygomatic and periorbital skin in black people [TOM p796]", "Treatment of seborrheic keratosis?|Cryotherapy with liquid nitrogen [TOM p796]",
        "What does the compression test show?|Sebum [TOM p796]", "Which cancer must sebaceous hyperplasia be separated from?|Basal cell carcinoma [TOM p796]", "Other names for actinic lentigo?|Age spot, liver spot and solar lentigo [TOM p797]", "Cause of actinic lentigo?|Ultraviolet light [TOM p797]", "Rete pegs in actinic lentigo?|Elongated and club-shaped [TOM p797]",
        "Other name for melasma?|Mask of pregnancy [TOM p797]", "Treatment of melasma?|3 percent hydroquinone and tretinoin [TOM p797]"]),

    _topic("xeroderma_clouston", "Xeroderma Pigmentosum and Clouston Syndrome", _SHORT, [
        "Xeroderma pigmentosum: autosomal recessive defect of DNA excision repair (TOM p797).",
        "Skin cancer at an early age; carcinoma of lower lip and tongue (TOM p797).",
        "Clouston: hidrotic ectodermal dysplasia, autosomal dominant, GJB6 (TOM p797).",
        "Triad: nail dystrophy, alopecia, palmoplantar hyperkeratosis (TOM p797).",
        "Conical teeth, hypodontia, taurodontism (TOM p798)."
    ], "Lip cancer in a child or young adult: look for freckles and sunburn, and examine the brothers and sisters (TOM p797).", [
        _lq([("L", "Describe xeroderma pigmentosum and its oral importance."),
             ("S", "(a) Xeroderma pigmentosum; (b) Clouston syndrome; (c) Dental management of hidrotic ectodermal dysplasia."),
             ("B", "(1) DNA defect in xeroderma pigmentosum; (2) Triad of Clouston syndrome.")],
            [("Clouston syndrome", "Clouston syndrome (or hidrotic ectodermal dysplasia) is characterized by the clinical triad of nail dystrophy, alopecia, and palmoplantar hyperkeratosis.", "TOM p797")]),
        _sec("2. Xeroderma Pigmentosum", """### Features *(TOM p797)*
* A genodermatosis with **multiple cutaneous malignancies**; autosomal recessive; defective **excision repair of DNA**.
* Early age: easy sunburn, freckled pigmentation, patchy depigmentation; subnormal intelligence.
* **Actinic keratosis** early, turning into basal or squamous cell carcinoma.
* **Mouth:** squamous cell carcinoma of the **lower lip and tongue**.

### Management *(TOM p797)*
5-fluorouracil for actinic keratosis; genetic counseling before marriage; avoid sun, wear protective clothing."""),
        _sec("3. Clouston Syndrome: General Features", """### Features *(TOM p797-798)*
* Autosomal dominant; **GJB6 gene (13q12)**, connexin 30.
* **Face:** frontal bossing, sunken cheeks, saddle nose, thick everted lips, wrinkled pigmented periorbital skin, large low set ears.
* **Hair:** wiry, brittle, pale in infancy; total alopecia by puberty in some. Eyebrows, lashes and body hair sparse.
* **Nails:** milky white, later dystrophic, thick, separated from the bed. (The book also says onychodystrophy is "not common".)
* **Skin:** palmoplantar hyperkeratosis, not constant, from childhood and worse with age; hyperpigmentation over joints. The book also lists scaling, fever and heat intolerance from **anhidrosis**."""),
        _sec("4. Clouston Syndrome: Mouth and Care", """### Teeth *(TOM p798)*
* **Conical or peg teeth**, hypodontia or complete anodontia, delayed permanent eruption.
* **Radiograph:** wide pulp canals, altered lower teeth, increased crown to root ratio, **taurodontism**.
* **Diagnosis:** the triad (nail dystrophy, hypotrichosis, hyperkeratosis).
* **Care:** endosseous implants and medical management."""),
        _sec("5. Viva Pearls & Must-Draw", """* **Hidrotic means sweat glands work, yet the book mentions anhidrosis** *(TOM p797-798)*: listed as doubtful."""),
    ], [
        _cmp("Two Genodermatoses (TOM p797-798)", "Feature|Xeroderma pigmentosum|Clouston syndrome", "Inheritance|Autosomal recessive|Autosomal dominant", "Defect|DNA excision repair|Connexin 30 (GJB6)", "Mouth|Carcinoma of lip and tongue|Conical and missing teeth"),
    ], "Freckled face with a lip ulcer under the sun, beside a jaw with conical teeth, a thick nail and a bald scalp.", [
        "Inheritance of xeroderma pigmentosum?|Autosomal recessive [TOM p797]", "What is defective?|Excision repair of DNA [TOM p797]", "Which cancers develop in the skin?|Basal cell and squamous cell carcinoma [TOM p797]", "Oral sites of carcinoma?|Lower lip and tongue [TOM p797]", "Topical drug for actinic keratosis?|5-fluorouracil [TOM p797]", "Two preventive steps?|Avoid sun and wear protective clothing [TOM p797]",
        "Other name for Clouston syndrome?|Hidrotic ectodermal dysplasia [TOM p797]", "Which gene?|GJB6, coding connexin 30 [TOM p797]", "Triad of Clouston syndrome?|Nail dystrophy, alopecia and palmoplantar hyperkeratosis [TOM p797]", "Tooth shape?|Conical or pegged [TOM p798]", "Radiographic tooth form?|Taurodontism with wide pulp canals [TOM p798]", "Dental treatment?|Endosseous implants [TOM p798]"]),

    _topic("muscular_dystrophy", "Muscular Dystrophy", _SHORT, [
        "Genetic degeneration of muscle with progressive weakness (TOM p798).",
        "Severe generalized familial form; mild restricted form (TOM p798-799).",
        "Boys, before 6 years; falls, waddling gait, large then wasted muscle (TOM p799).",
        "Tapir lips, open bite, diastema (TOM p799).",
        "Creatinine phosphokinase raised; death from cardiac failure (TOM p799)."
    ], "A boy who cannot whistle or smile and falls when he runs needs an enzyme test (TOM p799).", [
        _lq([("L", "Describe the types, clinical features and oral manifestations of muscular dystrophy."),
             ("S", "(a) Oral manifestations of muscular dystrophy; (b) Types of muscular dystrophy."),
             ("B", "(1) Tapir lips; (2) Waddling gait.")],
            [("Muscular dystrophy", "It is genetically determined disease characterized by degeneration of muscle leading to progressive weakness.", "TOM p798")]),
        _sec("2. Types", """### Two Forms *(TOM p798-799)*

| Type | Course |
| :--- | :--- |
| **Severe generalized familial** | Rapid; early childhood; strong familial transmission |
| **Mild restricted** | Slow proximal myopathy of **shoulder and face**; weak familial incidence; autosomal dominant. Cannot raise arms above the head or close the eyes |"""),
        _sec("3. Clinical Features", """### Presentation *(TOM p799)*
* Males; usually before **6 years**, rarely after 15.
* First, inability to walk or run and easy falling, with **enlarged weak** muscles. Later atrophy, flaccid limbs, **waddling gait**, weak scapular muscles, altered posture.
* **Heart:** cardiomegaly, tachycardia; many die of **sudden cardiac failure**."""),
        _sec("4. Oral Manifestations", """### Face and Jaws *(TOM p799)*
* Muscles of mastication, face, eye, larynx and pharynx are involved **late**.
* Teeth lose alignment from lack of muscle tension; **severe open bite, diastema**.
* **Tapir lips:** loose and protruding; cannot whistle or smile.
* **TMJ:** locking and clicking."""),
        _sec("5. Diagnosis and Management", """### Tests and Care *(TOM p799)*
* Muscle fibers gradually disappear. **Serum creatinine phosphokinase** raised in all males.
* No treatment. Physical therapy prolongs use of muscle groups."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Big but weak, then small and weak** *(TOM p799)*."""),
    ], [
        _cmp("Muscular Dystrophy versus Myotonia (TOM p798-799)", "Feature|Muscular dystrophy|Myotonia", "Basic fault|Muscle degenerates|Muscle relaxes slowly", "Lips and face|Tapir lips|Myopathic facies, ptosis", "Jaw joint|Locking, clicking|Recurrent dislocation"),
        _cmp("Two Forms of Dystrophy (TOM p798-799)", "Feature|Severe|Mild", "Speed|Rapid|Slow", "Muscles|Generalized|Shoulder and face"),
    ], "A boy with big calves and a waddling stance, beside a profile with loose protruding lips and an open bite.", [
        "What degenerates in muscular dystrophy?|Muscle [TOM p798]", "Which sex?|Males mostly [TOM p799]", "Usual age of onset?|Before 6 years [TOM p799]", "Gait?|Waddling [TOM p799]", "Muscles of the mild form?|Shoulder and face [TOM p799]", "What are tapir lips?|Loose, protruding lips [TOM p799]",
        "Effect on the bite?|Open bite and diastema [TOM p799]", "Why do teeth lose alignment?|Lack of muscle tension [TOM p799]", "Enzyme raised?|Creatinine phosphokinase [TOM p799]", "Common cause of death?|Sudden cardiac failure [TOM p799]", "TMJ sign?|Locking and clicking [TOM p799]", "Is there a cure?|No, only physical therapy [TOM p799]"]),

    _topic("myotonias", "Myotonias and Paramyotonia", _SHORT, [
        "Abnormally slow relaxation after contraction (TOM p799).",
        "Dystrophic, congenita (Thomsen) and Becker types (TOM p799).",
        "Myopathic facies and swan neck; ptosis; cataract; testicular atrophy (TOM p799).",
        "Percussion contraction; recurrent jaw dislocation (TOM p799).",
        "Paramyotonia: cramp on cold, mask face, excellent prognosis (TOM p800)."
    ], "Ask the patient to shut the eyes hard, then open them: slow opening is myotonia (TOM p799).", [
        _lq([("L", "Describe the types and clinical features of the myotonias."),
             ("S", "(a) Dystrophic myotonia; (b) Paramyotonia."),
             ("B", "(1) Percussion contraction; (2) Swan neck; (3) Thomsen's disease.")],
            [("Myotonias", "Myotonias are the disorders characterized by abnormally slow relaxation after muscle contraction.", "TOM p799")]),
        _sec("2. Types", """### Three Forms *(TOM p799)*

| Type | Features |
| :--- | :--- |
| **Myotonic dystrophy** | Autosomal dominant; wasting and weakness |
| **Myotonia congenita (Thomsen's disease)** | Autosomal dominant, incomplete penetrance in some; **no weakness** |
| **Becker type** | Late childhood; muscle hypertrophy |"""),
        _sec("3. Clinical Features", """### Muscles *(TOM p799)*
* **Atrophy** of hands and forearms; also face, jaws, neck and eyelid levators. Weakness.
* Contraction brings a **severe but painless spasm** with delayed relaxation.
* **Face:** ptosis; wasted masseter and sternocleidomastoid; narrow lower face: **myopathic facies and swan neck**.
* **Percussion contraction:** prolonged contraction on physical or electrical stimulus.
* Weak monotonous nasal voice, **dysphagia**.
* **TMJ:** recurrent dislocation. **Eyes:** strong closure is prolonged.
* Testicular atrophy, **cataract**, hypothyroidism with cold extremities, slow pulse, loss of hair, cardiac change."""),
        _sec("4. Diagnosis and Management", """### Histology *(TOM p799)*
Scattered enlarged fibers; **central nuclei in long rows**; true hypertrophy in some; degeneration with nuclear proliferation, basophilic cytoplasm and phagocytosis. **No specific treatment.**"""),
        _sec("5. Paramyotonia", """### Cold Brings the Cramp *(TOM p800)*
* Nonprogressive, autosomal dominant, **no wasting** (the summary box wrongly says "associated with").
* **Cold** causes cramp, stiffness and weakness of face, neck, fingers and hands. Cramp goes within an **hour**; weakness may last days.
* Eyelids close; **mask-like face**. **Tongue** cramps after cold drinks: blurred speech; percussion can cause it.
* No specific treatment; **excellent prognosis**, improving in adult life."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Slow to let go: myotonia. Slow in the cold: paramyotonia** *(TOM p799-800)*."""),
    ], [
        _cmp("Myotonic Dystrophy versus Paramyotonia (TOM p799-800)", "Feature|Myotonic dystrophy|Paramyotonia", "Course|Progressive wasting|Nonprogressive, no wasting", "Trigger|Any contraction|Cold", "Face|Myopathic, swan neck|Mask-like", "Prognosis|No treatment|Excellent"),
    ], "Thin lower face with drooping lids and a swan neck, and a hand that opens slowly; a snowflake beside the cramped face.", [
        "Define myotonia.|Abnormally slow relaxation after muscle contraction [TOM p799]", "Other name for myotonia congenita?|Thomsen's disease [TOM p799]", "Which type has muscle hypertrophy?|Becker type [TOM p799]", "Which type has no weakness?|Thomsen's disease [TOM p799]", "What makes the swan neck?|Atrophy of masseter and sternocleidomastoid [TOM p799]", "What is percussion contraction?|Prolonged contraction after a physical or electrical stimulus [TOM p799]",
        "Jaw problem?|Recurrent dislocation [TOM p799]", "Eye disease?|Cataract [TOM p799]", "Nuclei on histology?|Central, in long rows [TOM p799]", "Trigger of paramyotonia?|Cold [TOM p800]", "How long does the cramp last?|It may disappear within an hour [TOM p800]", "Prognosis of paramyotonia?|Excellent [TOM p800]"]),

    _topic("hemifacial_spasm_meige", "Hemifacial Spasm and Meige's Syndrome (Oromandibular Dystonia)", _SHORT, [
        "Hemifacial spasm: rapid painless one-sided twitching from facial nerve compression (TOM p799-800).",
        "Starts around the eye, lasts seconds (TOM p800).",
        "Meige's: blepharospasm with oromandibular dystonia, bilateral, female 2:1 (TOM p803).",
        "Grimacing, jaw spasm, lip pursing, lingual dystonia (TOM p803-804).",
        "Decompression for the first; botulinum toxin, baclofen, clonazepam for the second (TOM p800, p804)."
    ], "One side is a compressed nerve. Both sides is a brain disorder (TOM p800, p803).", [
        _lq([("L", "Describe the clinical features and management of Meige's syndrome."),
             ("S", "(a) Hemifacial spasm; (b) Oromandibular dystonia."),
             ("B", "(1) Blepharospasm; (2) Site of nerve compression in hemifacial spasm.")],
            [("Hemifacial spasm", "It is a disease characterized by a repeated, rapid, painless, irregular, nonrhythmic, uncontrollable, unilateral contraction of the facial muscles.", "TOM p799-800"),
             ("Meige's syndrome", "Meige’s syndrome is a combination of two forms of dystonia; blepharospasm and oromandibular dystonia (OMD).", "TOM p803")]),
        _sec("2. Hemifacial Spasm", """### Features *(TOM p799-800)*
* **Cause:** compression of the facial nerve in the canal, near the **stylomastoid foramen**.
* Begins in the **periorbital** muscles and spreads to half of the face.
* Triggered by fatigue, tension or facial activity; lasts a **few seconds**. Twitching may become sustained spasm.
* **Long standing:** mild contracture, lid closure, lip pursing.
* **Treatment:** decompression of the nerve in its canal. Good prognosis; remission and recurrence over years."""),
        _sec("3. Meige's Syndrome: Nature and Cause", """### Background *(TOM p803)*
* Focal dystonia of the lower face, jaw, tongue and larynx; also **Brueghel's syndrome**, because the painter is said to have shown it in the 16th century. Henry Meige described ten patients.
* Cause obscure. Adult form without blepharospasm: **GCH1 gene, 14q22**. Possibly defective inhibition by the basal ganglion, thalamus and medulla. Stress, fatigue and depression aggravate it."""),
        _sec("4. Meige's Syndrome: Clinical and Oral Features", """### Presentation *(TOM p803-804)*
* Middle aged or elderly, **female 2:1**.
* Repetitive nonrhythmic **symmetric** spasms; start in the orbicularis oculi on one side, soon both, then lower face, jaw and tongue.
* **Eyes:** uncontrollable closing, photophobia, closure during speech.
* **Mouth:** sustained grimacing, spasm of jaw closing and opening, puckering, pursing, mouth retraction, **lingual dystonia**. Dysphagia, dysarthria. Varies from day to day; worse on chewing and speaking. The summary box adds **periodontitis and pooling of saliva**.
* **Imaging:** condylar degeneration; barium swallow shows bilateral valleculae and pyriform sinuses outlined; MRI shows diffuse **cerebral atrophy**."""),
        _sec("5. Meige's Syndrome: Management", """### Treatment *(TOM p804)*
* **Baclofen, clonazepam, trihexyphenidyl**, multivitamins: symptomatic relief.
* **Botulinum toxin** suppresses the dystonia. No cure.
* Team: dentist, physical and occupational therapist, psychologist, neurologist."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Hemifacial spasm twitches; Bell's palsy cannot move** *(TOM p784, p800)*."""),
    ], [
        _cmp("Hemifacial Spasm versus Meige's Syndrome (TOM p800, p803)", "Feature|Hemifacial spasm|Meige's syndrome", "Side|One|Both", "Origin|Facial nerve compression|Basal ganglion (proposed)", "Jaw and tongue|Not involved|Involved", "Treatment|Decompression|Baclofen, clonazepam, botulinum toxin"),
    ], "Two faces: one twitching on one side only, one with both eyes shut and the mouth pursed.", [
        "Where is the nerve compressed in hemifacial spasm?|In the facial canal near the stylomastoid foramen [TOM p800]", "Where does hemifacial spasm begin?|Periorbital muscles [TOM p800]", "How long does a spasm last?|A few seconds [TOM p800]", "Is it painful?|No [TOM p799]", "Treatment of hemifacial spasm?|Decompression of the nerve [TOM p800]", "Two parts of Meige's syndrome?|Blepharospasm and oromandibular dystonia [TOM p803]", "Other name for Meige's syndrome?|Brueghel's syndrome [TOM p803]",
        "Sex ratio in Meige's syndrome?|Female 2:1 [TOM p803]", "First muscle involved?|Orbicularis oculi [TOM p803]", "Which gene is mapped?|GCH1 on 14q22 [TOM p803]", "MRI finding?|Diffuse cerebral atrophy [TOM p804]", "Injection used?|Botulinum toxin [TOM p804]"]),

    _topic("myasthenia_gravis", "Myasthenia Gravis", _LONG, [
        "Autoimmune; antibodies coat acetylcholine receptors (TOM p800).",
        "Middle-aged women; thymus hyperplasia or tumor (TOM p800).",
        "Ptosis, diplopia, dysarthria, sorrowful face (TOM p800).",
        "Jaw drops, dysphagia, tongue may block the airway (TOM p800).",
        "Pyridostigmine, neostigmine; steroids; thymectomy; plasmapheresis (TOM p801)."
    ], "A patient whose jaw tires halfway through a meal and whose lids droop by evening has myasthenia gravis (TOM p800).", [
        _lq([("L", "Describe the etiology, clinical features, oral manifestations and management of myasthenia gravis."),
             ("S", "(a) Oral manifestations of myasthenia gravis; (b) Role of the thymus."),
             ("B", "(1) Sorrowful face; (2) Lymphorrhage; (3) Plasmapheresis.")],
            [("Myasthenia gravis", "It is an autoimmune chronic disease characterized by progressive weakness of the skeletal muscles, particularly those innervated by the cranial nerves.", "TOM p800")]),
        _sec("2. Etiology", """### Neuromuscular Junction *(TOM p800)*
* Circulating antibodies **coat the acetylcholine receptors**: transmission fails and the muscle tires.
* **Thymus** hyperplasia or tumor.
* Pregnancy, menstruation, hyperthyroidism."""),
        _sec("3. Clinical Features", """### Presentation *(TOM p800)*
* Middle age, women. **Rapid weakness after minute activity.**
* **Eyes:** ptosis, diplopia, unable to focus. **Speech:** dysarthria.
* Drooping, **sorrowful face**. Neck so weak that the head needs support.
* Loses weight, may become bedridden. Death often from **respiratory failure**."""),
        _sec("4. Oral Manifestations", """### Mouth *(TOM p800)*
* Difficulty in **chewing and swallowing; the jaw drops**. Slow slurred speech, altered taste.
* Regurgitation of food.
* Weak tongue and palate. The tongue may **fall back and block the airway**."""),
        _sec("5. Diagnosis", """### Tests *(TOM p801)*
* Ptosis, diplopia, dysphagia, sorrowful face.
* **Serum AChR (antibody) raised** *(printed as acetylcholine level)*.
* **Biopsy:** small lymphocytes, **lymphorrhages**, around small vessels in muscle."""),
        _sec("6. Management", """### Treatment *(TOM p801)*
* **Anticholinesterases:** pyridostigmine, edrophonium, neostigmine IM; stronger within minutes.
* **Corticosteroid** with them. **Thymectomy** if there is a thymoma.
* **Plasmapheresis:** temporary value in severe exacerbation."""),
        _sec("7. Viva Pearls & Must-Draw", """* **Weakness that grows with use** *(TOM p800)*.
* **Keep the tongue forward and treat with the chair raised** *(from the airway risk, TOM p800; the chair position is extra)*."""),
    ], [
        _cmp("Myasthenia Gravis versus Bell's Palsy (TOM p784, p800)", "Feature|Myasthenia gravis|Bell's palsy", "Fault|Neuromuscular junction|7th nerve", "Eye|Lid droops|Lid will not close", "Side|Usually both|One", "Fatigue|Marked|Not a feature"),
        _cmp("Normal versus Myasthenic Junction (TOM p800)", "Junction|Receptor", "Normal|Free for acetylcholine", "Myasthenic|Coated by antibody"),
    ], "A nerve ending and muscle plate with receptors covered by antibodies, beside a face with drooping lids and jaw.", [
        "Nature of myasthenia gravis?|Autoimmune [TOM p800]", "Which receptor is blocked?|Acetylcholine receptor [TOM p800]", "Which gland is linked?|Thymus [TOM p800]", "Who is affected?|Middle-aged women [TOM p800]", "Two eye signs?|Ptosis and diplopia [TOM p800]", "Facial expression?|Sorrowful [TOM p800]", "Danger from the tongue?|Posterior collapse with airway obstruction [TOM p800]",
        "Cause of death?|Respiratory failure [TOM p800]", "What is a lymphorrhage?|A focal collection of small lymphocytes around vessels in muscle [TOM p801]", "Three anticholinesterases?|Pyridostigmine, edrophonium and neostigmine [TOM p801]", "When is thymectomy done?|When there is a thymoma [TOM p801]", "Use of plasmapheresis?|Temporary help in severe exacerbation [TOM p801]"]),

    _topic("dermatomyositis", "Dermatomyositis", _LONG, [
        "Unknown cause; edema, dermatitis, myositis, sometimes neuritis and mucositis (TOM p801).",
        "Any age, most in the 5th decade; proximal limb weakness (TOM p801).",
        "Heliotrope lids; calcinosis cutis and universalis (TOM p801).",
        "Stomatitis; tongue swollen, then hard and atrophic (TOM p801).",
        "Pulp chambers calcified; creatinuria, aldolase raised (TOM p801)."
    ], "Lilac eyelids and a patient who cannot rise from the chair: dermatomyositis (TOM p801).", [
        _lq([("L", "Describe the clinical, oral, radiographic and laboratory features of dermatomyositis."),
             ("S", "(a) Oral manifestations of dermatomyositis; (b) Calcinosis in dermatomyositis."),
             ("B", "(1) Heliotrope rash; (2) Pulp change in dermatomyositis.")]),
        _sec("2. Clinical Features", """### Skin and Muscle *(TOM p801)*
Also called polymyositis; acute or chronic. Gradual onset with vague prodrome. No sex predilection.
* Red eruption, edema, tenderness and weakness of the **proximal limb muscles**, sometimes fever. Weakness spreads to face, neck, larynx, pharynx and heart.
* **Skin:** violaceous erythema and edema of **eyelids, malar area, dorsa of hands**. **Heliotrope (lilac)** change of face and fingers. Puffy skin leaves a reticulated telangiectatic erythema.
* **Calcinosis cutis:** calcium carbonate nodules with foreign body reaction. **Calcinosis universalis:** generalized masses in soft tissue.
* **Death** from respiratory muscle failure, or confinement to bed."""),
        _sec("3. Oral Manifestations", """### Mouth *(TOM p801)*
* **Diffuse stomatitis and pharyngitis:** extremely common. Mucosa dark red or bluish.
* **Tongue:** swollen, then hard, then atrophic; may be rigid from calcinosis.
* **Telangiectasia** of the vermilion and cheeks. Trouble with eating and phonation.
* **Teeth:** purplish black intrinsic stain."""),
        _sec("4. Radiographic Features", """### Pulp *(TOM p801)*
Severe **calcification and obliteration of the pulp chambers** in both dentitions."""),
        _sec("5. Diagnosis and Management", """### Laboratory *(TOM p801)*
* **Muscle:** degeneration, hyalinization, vacuolization, fragmentation, phagocytosis.
* Mild anemia or leukocytosis; **creatinuria** constant; transaminase and **aldolase** raised.

### Treatment *(TOM p801)*
**Corticosteroids**, with doubtful effect in the text. The summary box calls them effective."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Pulp and skin both calcify** *(TOM p801)*."""),
    ], [
        _cmp("Dermatomyositis versus Scleroderma (TOM p791-792, p801)", "Feature|Dermatomyositis|Scleroderma", "Skin|Lilac, puffy|Hard, tight", "Muscle|Weak proximal muscles|Limited by the skin", "Tooth and jaw|Pulp obliterated|Wide ligament space, angle resorbed", "Tongue|Swollen, then hard|Hard, stiff"),
        _cmp("Calcinosis Cutis versus Universalis (TOM p801)", "Term|Extent", "Cutis|Skin nodules", "Universalis|Throughout the soft tissues"),
    ], "Face with lilac eyelids, arms with weak shoulders, and a molar with an obliterated pulp chamber.", [
        "Other name in the book?|Polymyositis [TOM p801]", "Commonest decade?|5th [TOM p801]", "Which muscles weaken first?|Proximal limb muscles [TOM p801]", "What is heliotrope change?|Lilac color of the face and fingers [TOM p801]", "What is calcinosis cutis?|Calcium carbonate nodules in the skin [TOM p801]", "What is calcinosis universalis?|Generalized calcified masses in soft tissue [TOM p801]", "Commonest oral lesion?|Diffuse stomatitis with pharyngitis [TOM p801]",
        "Late change of the tongue?|Hard and atrophic [TOM p801]", "Tooth stain?|Purplish black, intrinsic [TOM p801]", "Pulp on the radiograph?|Calcified and obliterated [TOM p801]", "Constant urinary finding?|Creatinuria [TOM p801]", "Two raised enzymes?|Transaminase and aldolase [TOM p801]", "Treatment?|Corticosteroids, of doubtful effect [TOM p801]"]),

    _topic("moebius_syndrome", "Moebius Syndrome", _SHORT, [
        "Congenital nonprogressive facial and abducent nerve palsy (TOM p801).",
        "Expressionless face, cannot suck, smile, whistle or close the eye (TOM p801-802).",
        "Limb defects, club foot, Poland anomaly (TOM p802).",
        "Fissured or deviated tongue, open bite, high palate (TOM p802).",
        "Team care with occlusal, eye and orthognathic surgery (TOM p803)."
    ], "A baby who cannot suck and never smiles may have no facial nerve function (TOM p802).", [
        _lq([("L", "Describe the clinical features, oral manifestations and management of Moebius syndrome."),
             ("S", "(a) Oral manifestations of Moebius syndrome."), ("B", "(1) Nerves involved in Moebius syndrome; (2) Poland anomaly.")],
            [("Moebius syndrome", "Moebius syndrome is a congenital disturbance which is described in most studies as congenital facial weakness combined with abnormal ocular abduction.", "TOM p801")]),
        _sec("2. Background", """### Names and Causes *(TOM p801)*
* Extremely rare; a few hundred cases. **Moebius, 1888.** Congenital facial diplegia, congenital oculofacial paralysis, nuclear agenesis, congenital nuclear aplasia.
* **Suggested causes:** dysplastic or degenerative mishap, myopathy, peripheral neuropathy, vascular, drugs, trauma in gestation; a few autosomal dominant families."""),
        _sec("3. Clinical Features", """### General *(TOM p801-802)*
* **Facial palsy**, alone or with ocular muscle weakness; other cranial nerves too. No wrinkles.
* **Infancy:** cannot suck; feeding, swallowing and choking problems. Motor, speech and hearing trouble.
* **Eye:** cannot close it or raise the brow; ptosis, strabismus, lacrimation; limited movement if the oculomotor nerve is involved.
* Cannot whistle, puff the cheeks or smile.
* **Skin:** cafe au lait spots, webbed axilla. **Limbs:** club foot, missing or webbed fingers, low muscle tone.
* **Poland anomaly:** hypoplastic or absent pectoralis major, with small limbs."""),
        _sec("4. Oral Manifestations", """### Mouth *(TOM p802)*
* **Facial diplegia** with an open mouth is the most noticeable feature.
* **Tongue:** deviates to the paralyzed side (hypoglossal); macroglossia, fissures, weakness or atrophy.
* **Lips:** incompetent; hypoplastic upper, everted lower lip; drooping angles; microstomia.
* **Jaws:** small mandible, high or gothic palate; premature molar contact causes **anterior open bite**. Wide nasal apertures.
* **Imaging:** pontine calcification, cerebellar hypoplasia, absent medial colliculus *(printed medical)*, open bite."""),
        _sec("5. Management", """### Team *(TOM p803)*
Oral physician, pedodontist, orthodontist, oral surgeon. Occlusal, ocular and orthognathic surgery."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Sixth and seventh nerves** *(TOM p801)*.
* **Bell's palsy comes suddenly in an adult; Moebius is present at birth** *(TOM p784, p801)*."""),
    ], [
        _cmp("Moebius Syndrome versus Bell's Palsy (TOM p784, p801-802)", "Feature|Moebius|Bell's palsy", "Onset|Birth|Sudden, middle age", "Side|Often both|One", "Eye movement|Impaired|Normal", "Limbs|May be deformed|Normal"),
    ], "Expressionless child's face with fixed eyes and open mouth, tongue deviated, and an anterior open bite.", [
        "Which two nerves define Moebius syndrome?|Facial and abducent [TOM p801]", "Is it progressive?|No [TOM p801]", "When was it described?|1888 [TOM p801]", "First feeding problem?|Inability to suck [TOM p802]", "What is Poland anomaly?|Hypoplasia or absence of the pectoralis major with small limbs [TOM p802]", "Skin pigmentation?|Cafe au lait [TOM p802]", "Where does the tongue deviate?|To the paralyzed side [TOM p802]",
        "Bite defect?|Anterior open bite [TOM p802]", "Shape of the palate?|High, gothic [TOM p802]", "Brain finding?|Calcification in the pons and cerebellar hypoplasia [TOM p802]", "Most noticeable facial feature?|Facial diplegia with inability to close the mouth [TOM p802]", "Who treats it?|A team including oral physician, pedodontist, orthodontist and oral surgeon [TOM p803]"]),

    _topic("primary_immunodeficiency", "Primary Immune Deficiency", _LONG, [
        "Inborn defect of B cells, T cells or both (TOM p804).",
        "B-cell defect: bacterial infection, sinusitis (TOM p804-805).",
        "T-cell defect: candidiasis and herpes (TOM p805).",
        "DiGeorge's: no thymus or parathyroid function, hypocalcemia (TOM p804).",
        "Gammaglobulin; IgA-depleted blood in IgA deficiency (TOM p805)."
    ], "Name the germ and you name the cell: bacteria for B, Candida and virus for T (TOM p805).", [
        _lq([("L", "Classify primary immune deficiency. Describe the clinical and oral features and dental management."),
             ("S", "(a) DiGeorge's syndrome; (b) Sex-linked agammaglobulinemia; (c) Dental management in immune deficiency."),
             ("B", "(1) Ataxia telangiectasia; (2) Blood transfusion in IgA deficiency.")],
            [("Primary immune deficiency", "These are hereditary abnormalities characterized by an inborn defect of the immune system.", "TOM p804")]),
        _sec("2. Types and Features", """### Five Forms *(TOM p804-805)*

| Type | Defect | Clinical picture |
| :--- | :--- | :--- |
| **Sex-linked agammaglobulinemia** | B cell; no antibody of any class, including secretory | From **6 months**: bacterial infection of lung, meninges, skin, sinus. Small nodes, adenoids, tonsils. More rheumatoid arthritis, dermatomyositis, lymphoma, leukemia |
| **Primary adult immunoglobulin deficiency** | One or two Ig classes | Silent until adult life; gram-positive infection of the respiratory tract |
| **Thymic hypoplasia (DiGeorge's, Nezelof's)** | T cell; normal immunoglobulin. Thymus and parathyroid abnormal | Hypocalcemia and tetany; viral and fungal infection, especially *Candida albicans* |
| **Severe combined immunodeficiency** (printed secondary combined) | T and B cell; sex-linked or autosomal recessive; low lymphocytes | First weeks of life; bacterial, viral, fungal; candidiasis. Death in the **first year** without a matched marrow transplant |
| **With ataxia telangiectasia** | T and B cell; autosomal recessive | Cerebellar ataxia when the child begins to walk; telangiectasia of conjunctiva, ears and malar area at about **3 years**; gonadal dysgenesis; lymphoreticular malignancy |"""),
        _sec("3. Oral Manifestations", """### Mouth *(TOM p805)*
* **T-cell deficiency:** chronic candidiasis, herpes simplex.
* **B-cell deficiency:** recurrent bacterial infection, **chronic maxillary sinusitis**.
* **Congenital defects:** cleft palate, micrognathia, bifid uvula, short philtrum.
* **Ulcers** occasionally; not diagnostic."""),
        _sec("4. Management", """### Medical and Dental *(TOM p805)*
* Clear local infection; **antifungal before dental treatment**.
* **B-cell disease:** continuous human gammaglobulin, with an **extra dose the day before oral surgery**.
* **Selective IgA deficiency:** **IgA-depleted blood** only. Normal blood contains IgA, a foreign protein to this patient, and can cause a severe reaction."""),
        _sec("5. Viva Pearls & Must-Draw", """* **DiGeorge's: D for deficient calcium** *(TOM p804)*.
* **Repeated infection is the clue to all** *(TOM p805)*."""),
    ], [
        _cmp("B-Cell versus T-Cell Deficiency (TOM p804-805)", "Feature|B cell|T cell", "Organisms|Bacteria|Viruses, fungi", "Mouth|Bacterial infection, sinusitis|Candidiasis, herpes", "Example|Sex-linked agammaglobulinemia|DiGeorge's syndrome", "Immunoglobulin|Low|Normal"),
        _cmp("Three Timings (TOM p804-805)", "Age|Disease", "First weeks|Severe combined immunodeficiency", "6 months|Sex-linked agammaglobulinemia", "Adult|Primary adult immunoglobulin deficiency"),
    ], "Two branches, B cell and T cell, with the organisms, the mouth lesion and the named disease under each.", [
        "Cell defective in sex-linked agammaglobulinemia?|B cell [TOM p804]", "When does it begin?|At 6 months [TOM p804]", "Two thymic hypoplasia syndromes?|DiGeorge's and Nezelof's [TOM p804]", "Why does tetany occur in DiGeorge's syndrome?|Lack of parathyroid hormone causes hypocalcemia [TOM p804]", "Oral infections in T-cell deficiency?|Candidiasis and herpes simplex [TOM p805]", "Sinus disease in B-cell deficiency?|Chronic maxillary sinusitis [TOM p805]",
        "Outcome of severe combined deficiency without transplant?|Death in the first year [TOM p805]", "When does telangiectasia appear?|At about 3 years [TOM p805]", "When does ataxia appear?|When the child begins to walk [TOM p805]", "Congenital oral defects?|Cleft palate, micrognathia, bifid uvula and short philtrum [TOM p805]", "Cover before oral surgery in B-cell disease?|Extra gammaglobulin the day before [TOM p805]", "Blood for IgA deficiency?|IgA-depleted blood [TOM p805]"]),

    _topic("drug_allergy", "Drug Allergy and Anaphylaxis", _LONG, [
        "IgE on mast cells releases histamine and SRS-A (TOM p805).",
        "Urticaria, angioneurotic edema, serum sickness, generalized anaphylaxis (TOM p805-806).",
        "Anaphylaxis: seconds to 30 to 40 minutes; skin first (TOM p806).",
        "Epinephrine 1:1000 IM; 100 percent oxygen; hydrocortisone 100 mg IV (TOM p806).",
        "Aminophylline 250 mg IV over 10 minutes for bronchospasm (TOM p806)."
    ], "Itching and wheals after an injection are the first bell. Have epinephrine in your hand before the wheeze (TOM p806).", [
        _lq([("L", "Describe the mechanism, clinical types and management of drug allergy in dental practice."),
             ("S", "(a) Management of anaphylaxis; (b) Angioneurotic edema; (c) Serum sickness."),
             ("B", "(1) SRS-A; (2) Dose of epinephrine in angioneurotic edema.")],
            [("Drug allergy", "Allergy or hypersensitivity is an unwanted response of the body to the complete dose of drug.", "TOM p805")]),
        _sec("2. Mechanism", """### Four Steps *(TOM p805)*
1. Earlier exposure leaves **IgE fixed to basophils and mast cells**.
2. The drug, food or airborne antigen returns, joins the antibody, binds complement and opens the mast cell: **histamine and slow reacting substance (SRS-A)**.
3. **Vasodilatation and capillary permeability:** edema.
4. **Bronchial smooth muscle** constricts if IgE is bound in the lung."""),
        _sec("3. Localized Reactions", """### Urticaria and Angioneurotic Edema *(TOM p805-806)*
* **Urticaria (superficial vessels):** pruritus, then **wheals** on an erythematous base; macular, papular or nodular rash.
* **Angioneurotic edema (deeper vessels):** large diffuse swelling under normal skin: lips, tongue, eyelids, larynx, bronchi. Allergen or idiopathic. **Hereditary form:** autosomal dominant lack of an alpha-2 globulin that inhibits the first complement component and kallikrein. Dangerous only if tongue base or larynx closes the airway.

### Serum Sickness *(TOM p806)*
* After tetanus antitoxin, rabies antiserum or drugs that bind body protein.
* **Immune complexes** in vessels fix complement and attract leukocytes.
* Fever, swelling, nodes, joint and muscle pain, rash; less often neuritis, kidney disease, myocardial ischemia."""),
        _sec("4. Generalized Anaphylaxis", """### Features *(TOM p806)*
* IgE reaction with histamine, bradykinin and SRS-A. Greater risk with **injected** drugs, family history, asthma, **penicillin**.
* Onset in **seconds**, or after **30 to 40 minutes**.

| System | Sign |
| :--- | :--- |
| **Skin (first)** | Urticaria, angioedema, erythema, pruritus |
| **Lung** | Dyspnea, wheeze, asthma |
| **Gut** | Vomiting, cramps, diarrhea |
| **Circulation** | Hypotension, then shock |

**Death** from respiratory failure, shock or laryngeal edema."""),
        _sec("5. Management", """### By Reaction *(TOM p806)*

| Reaction | Treatment |
| :--- | :--- |
| **Skin rash** | Chlorpheniramine, oral or IM |
| **Angioneurotic edema** | Epinephrine 1:1000 **0.5 mL subcutaneous**, or **0.2 mL slowly IV**; then diphenhydramine **50 mg four times daily** |
| **Severe symptoms** | Hydrocortisone sodium succinate or epinephrine injection |
| **Serum sickness** | Recovers in **1 to 3 weeks**; aspirin for joints, antihistamine for rash |

### Collapse in Anaphylaxis *(TOM p806)*
1. Supine. 2. Open airway. 3. **100 percent oxygen.**
4. **Epinephrine 1:1000 IM**, printed as "if the blood pressure falls below 60 mm Hg".
5. Bronchospasm: **aminophylline 250 mg IV over 10 minutes**; faster can cause fatal arrhythmia.
6. IV infusion. 7. Monitor pulse, pressure and breathing. 8. **Hydrocortisone 100 mg IV.** 9. Antihistamine. 10. Physician and hospital.

**[NOTE]** Current guidelines give IM epinephrine at once in anaphylaxis, without waiting for a blood pressure of 60 (extra, not in the source).

**[WARNING]** The "0.2 mL slowly IV" for angioneurotic edema is printed for **1:1000** *(TOM p806)*, but the same book keeps 1:1000 for IM and SC and only **1:10 000 for IV** *(TOM p993)*. Do not give undiluted 1:1000 IV; the first choice today is IM into the outer thigh (extra)."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Shallow vessel: wheal. Deep vessel: angioedema** *(TOM p805-806)*.
* **There is no time to call consultants** *(TOM p806)*."""),
    ], [
        _cmp("Urticaria versus Angioneurotic Edema (TOM p805-806)", "Feature|Urticaria|Angioneurotic edema", "Vessels|Superficial|Deep, subcutaneous", "Skin|Red with wheals|Normal over the swelling", "Danger|Low|Airway if tongue or larynx"),
        _cmp("Anaphylaxis versus Serum Sickness (TOM p806)", "Feature|Anaphylaxis|Serum sickness", "Mechanism|IgE and mast cell|Immune complex", "Onset|Seconds to 40 minutes|Not immediate", "Course|May kill|Recovers in 1 to 3 weeks"),
    ], "Mast cell with IgE releasing histamine to vessel, bronchus and skin, and a ladder of the emergency steps.", [
        "Which antibody is fixed to mast cells?|IgE [TOM p805]", "Two mediators?|Histamine and SRS-A [TOM p805]", "Which vessels are involved in urticaria?|Superficial [TOM p805]", "Hereditary angioneurotic edema: what is deficient?|An alpha-2 globulin that inhibits the first complement component [TOM p805]", "When is angioneurotic edema dangerous?|When the tongue base or larynx is involved [TOM p806]", "Mechanism of serum sickness?|Immune complexes with complement [TOM p806]", "First system to show anaphylaxis?|Skin [TOM p806]",
        "Longest delay of anaphylaxis?|30 to 40 minutes [TOM p806]", "Epinephrine in angioneurotic edema?|0.5 mL of 1:1000 subcutaneously [TOM p806]", "Route of epinephrine in collapse?|Intramuscular [TOM p806]", "Drug for bronchospasm?|Aminophylline 250 mg IV over 10 minutes [TOM p806]", "Danger of fast aminophylline?|Fatal cardiac arrhythmia [TOM p806]", "Hydrocortisone dose?|100 mg IV [TOM p806]", "Drug for a simple rash?|Chlorpheniramine [TOM p806]"]),

    _topic("syncope_shock", "Syncope and Shock", _LONG, [
        "Syncope: transient loss of consciousness from cerebral anoxia (TOM p806).",
        "Fear, pain, sight of blood, fasting, heat (TOM p806).",
        "Early fast pulse, late slow pulse (TOM p806).",
        "Lay flat with legs raised; ammonia; oxygen (TOM p807).",
        "Shock: ashen, clammy, thready pulse; Ringer's lactate, hydrocortisone 100 mg, adrenaline (TOM p807)."
    ], "Yawning and a pale sweating face come before the faint. Drop the chair back now (TOM p806-807).", [
        _lq([("L", "Describe the causes, stages, clinical features and management of syncope in the dental office."),
             ("S", "(a) Presyncope; (b) Clinical features and management of shock."),
             ("B", "(1) Other names for syncope; (2) Types of shock; (3) Ammonia ampule.")],
            [("Syncope", "It is a transient loss of consciousness due to cerebral anoxia.", "TOM p806")]),
        _sec("2. Syncope: Causes", """### Triggers *(TOM p806)*
* Simple faint, swoon, psychogenic or vasodepressor syncope.
* Young people and those in poor health. **Anxiety, fear, sight of blood, pain, exhaustion, fasting, heat**; emotion releases catecholamine.
* Chief cause: cerebral anoxia or anemia. Loss of **one liter of blood** causes fainting."""),
        _sec("3. Syncope: Stages", """### From Warning to Recovery *(TOM p806-807)*

| Stage | Features |
| :--- | :--- |
| **Early presyncope** | Falls gently and recovers soon if it stops here. Warm neck and face, cold sweat, nausea; pressure at or just below baseline; **rapid heart**; pale or ashen face |
| **Late presyncope** | Dilated pupils, yawning, hyperpnea, cold hands and feet, hypotension, **bradycardia**, visual disturbance, dizziness |
| **Syncope** | Unconscious; irregular, jerky, gasping breathing; dilated pupils, death-like look; twitching; low pressure and pulse |
| **Post-syncope** | Rapid recovery if positioned well; pallor, nausea, weakness and sweating for minutes to hours |"""),
        _sec("4. Syncope: Management", """### Steps *(TOM p807)*
1. **Supine, legs raised**; lower the chair back so that the head is below the feet.
2. Loosen tight clothing and belt.
3. Open airway. Aromatic spirit or a cold sponge to the face.
4. **100 percent oxygen** if cyanosed; record vital signs.
5. Crushed **ammonia ampule** under the nose.
6. After recovery, raise slowly to **semi-reclining**, not sitting.
7. **Prevention:** treat supine or semi-reclining, consider premedication, avoid fasting."""),
        _sec("5. Shock: Types and Features", """### True Shock *(TOM p807)*
If syncope (primary shock) persists, secondary or true shock follows. **Hemorrhagic, hypovolemic, septic or anaphylactic.**
* Unconscious, ashen gray face, **cold clammy skin**. Pale mucosa; lips, nails, fingertips and ear lobes grayish blue.
* **Weak thready pulse**; expressionless face, sunken eyes; dilated pupils that react feebly."""),
        _sec("6. Shock: Management", """### Steps *(TOM p807)*
1. Find the **cause**: blood loss, pain, emotion, toxemia, anaphylaxis.
2. Head lower than feet. Blanket, and a hot water bottle between the thighs.
3. Airway. Stop bleeding: pressure pack, ligation, crushing of bone.
4. **Ringer's lactate**; packed cells if hemoglobin falls from toxemia.
5. **100 percent oxygen**; monitor pressure, pulse, respiration.
6. **Hydrocortisone sodium hemisuccinate 100 mg** in 5 mL sterile water.
7. **Mephentermine** for hypotension. **Atropine** in 5 mL, slowly, till the radial pulse is felt.
8. **Adrenaline:** one ampule of 1:1000 in 10 mL sterile water IV.
9. Broad spectrum antibiotic IV; narcotic analgesic."""),
        _sec("7. Viva Pearls & Must-Draw", """* **Heart rate tells the stage: fast first, slow later** *(TOM p806)*.
* **A faint clears when the patient lies flat; shock does not** *(TOM p807)*."""),
    ], [
        _cmp("Syncope versus Shock (TOM p806-807)", "Feature|Syncope|Shock", "Duration|Transient|Persists", "Recovery|Rapid with position|Needs fluids and drugs", "Cause|Cerebral anoxia from emotion, pain|Blood loss, sepsis, anaphylaxis", "Eyes|Dilated pupils|Sunken; pupils react feebly"),
        _cmp("Early versus Late Presyncope (TOM p806)", "Feature|Early|Late", "Heart rate|Rapid|Slow", "Skin|Warm neck, cold sweat|Cold hands and feet", "Blood pressure|Near baseline|Low"),
    ], "Dental chair tipped back with the patient's legs raised, beside a pulse graph that is fast, then slow, then normal.", [
        "Define syncope.|Transient loss of consciousness due to cerebral anoxia [TOM p806]", "Other names?|Simple faint, swoon, psychogenic or vasodepressor syncope [TOM p806]", "Common triggers?|Anxiety, sight of blood, pain, fasting and heat [TOM p806]", "Blood loss that causes fainting?|One liter [TOM p806]", "Heart rate early?|Rapid [TOM p806]", "Heart rate late?|Slow [TOM p806]", "First step in management?|Supine position with legs raised [TOM p807]",
        "What is held under the nose?|A crushed ammonia ampule [TOM p807]", "Position after recovery?|Semi-reclining [TOM p807]", "Four types of shock?|Hemorrhagic, hypovolemic, septic and anaphylactic [TOM p807]", "Pulse in shock?|Weak and thready [TOM p807]", "Fluid used?|Ringer's lactate [TOM p807]", "Steroid dose in shock?|Hydrocortisone 100 mg in 5 mL sterile water [TOM p807]", "Drug for hypotension?|Mephentermine [TOM p807]"]),
]
