# -*- coding: utf-8 -*-
"""
TOM Reference Chapter 45 (Emergency Drugs Used in Dentistry, PDF p992-999).
Every fact carries its PDF page. Table 45.1 was checked on the page image.
Doubtful places are kept as printed and marked. Photographs of equipment and the multiple choice questions are not reproduced.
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


_CAT = "Oral Medicine: Drugs"
_PRED = "### Likely Questions (Predicted - No Past University Papers Available)"
_BOOK = "### Likely Questions (The Textbook's Own Questions, TOM p999, Marked TB; Others Predicted)"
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
        "id": "om_m45_" + tid, "title": title, "badge": badge, "category": _CAT,
        "reading_time": f"{max(5, round(words / 90))} min read",
        "key_points": points, "clinical_pearl": pearl,
        "sections": [_sec(f"{i}. {s['title']}", s["content"]) for i, s in enumerate(sections, 1)],
        "comparisons": comparisons, "must_draw": must_draw, "viva_questions": _vq(*viva),
    }


_LONG, _SHORT = "15-Mark Essay Model", "Short Essay Model"

CHAPTERS = [

    _topic("principles_kit", "Emergency Management, the Emergency Kit and Its Maintenance", _LONG, [
        "Over 60 percent of dental emergencies are syncope; hyperventilation 7 percent (TOM p992).",
        "Prevent by a full medical history (TOM p992).",
        "Airway, breathing, circulation first; drugs after (TOM p992).",
        "Essential drugs: oxygen, adrenaline, nitroglycerin, salbutamol, antihistamine, aspirin (TOM p993).",
        "Kit: fixed place, sign, list with expiry dates, replaced after use (TOM p999)."
    ], "Open the airway before you open the drug box (TOM p992).", [
        _lq([("S", "(a) Emergency kit in dental office (TB); (b) Maintenance of the emergency kit; (c) Emergency equipment."), ("L", "Describe the emergency drugs and equipment to be kept in a dental office."), ("B", "(1) Commonest dental emergency; (2) ABC of resuscitation; (3) Six essential drugs; (4) Contents of ACLS training; (5) Oropharyngeal airway.")],
            [("Prevention", "In all cases of emergencies, the best and foremost method of managing medical emergencies is by preventing them from occurring.", "TOM p992")]),
        _sec("Principles", """### Facts *(TOM p992)*
* Most likely **during and after local anesthesia**, mainly in extraction and endodontics.
* **Syncope over 60 percent; hyperventilation 7 percent.**
* Prevent with a **comprehensive medical history** and changes to treatment.
* The key aim is to prevent or correct **insufficient oxygenation of brain and heart**.
* Assess and treat **airway, breathing, circulation** (ABC). Usually only then consider drugs.
* Regular training in **BLS**; advanced cardiac or pediatric life support for remote areas.

### ACLS Training Covers *(TOM p992-993)*
Airway adjuncts and intubation, monitoring and rhythm recognition, defibrillation and cardioversion, cardiovascular drugs, acid-base balance, venipuncture, resuscitation of infants."""),
        _sec("Two Groups of Drugs", """### Classification *(TOM p993)*

| Group | Drugs |
| :--- | :--- |
| **Essential** | **Oxygen, epinephrine, nitroglycerin, salbutamol, antihistamine, aspirin** |
| **Additional** | Glucagon, ephedrine, atropine, corticosteroid, morphine or nitrous oxide, naloxone, lorazepam, midazolam, flumazenil |

Keep the kit **simple** and design it to your own training; no proprietary kit suits everyone. In most emergencies drugs are not needed."""),
        _sec("Table 45.1: The Kit", """### Emergency Kit for the Dental Office *(TOM p999)*

| Group | Drug | Use | Strength | Dose | Route |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Anti-allergy** | Epinephrine | Anaphylaxis, acute asthma | 1:1000 | 0.3 mg | Subcutaneous |
| **Opioid antagonist** | Naloxone | Opioid overdose | 0.4 mg/mL | 0.4 to 2 mg | IV, SC |
| **Antihistamine** | Benadryl | Allergic reaction | 10 mg/mL | 50 mg | IM, IV |
| **Anticonvulsant** | Diazepam; midazolam | Prolonged seizure; status epilepticus | 5 mg/mL (midazolam) | 5 to 10 mg | IM, IV |
| **Oxygen** | Oxygen | Respiratory distress | 100 percent | 10 L/min | Inhaled |
| **Vasodilator** | Nitroglycerin | Acute angina | 0.4 mg/spray | 0.4 mg | Sublingual |
| **Stimulant** | Aromatic ammonia | Syncope | Inhalant | 0.3 mL | Inhaled |
| **Antihypoglycemic** | Glucose | Hypoglycemia | Few teaspoonfuls | | Oral |
| **Analgesic** | Morphine | Myocardial infarct | 10 mg/mL | 10 mg | Printed oral |"""),
        _sec("Equipment and Maintenance", """### Equipment *(TOM p997)*
Oxygen cylinder, delivery system, **Ambu bag**, syringes and needles, tourniquets, **Magill's forceps**, suction and tips, **oropharyngeal airways**, endotracheal tubes, **laryngoscope**. Users must be trained.

### Maintenance: Seven Rules *(TOM p999)*
1. Freely available.
2. **Constant place.**
3. **Sign board** showing where it is.
4. All staff oriented to it.
5. **Periodic check** of equipment, shortage and expiry dates.
6. **List with expiry dates** on the cover.
7. **Replace at once** after use."""),
        _sec("Viva Pearls & Must-Draw", """* **The commonest emergency needs no drug:** syncope recovers with position and oxygen *(syncope TOM p992; treatment line added)*."""),
    ], [
        _cmp("Essential versus Additional Drugs (TOM p993)", "Point|Essential|Additional", "Meaning|Every office must have|Helpful, by training", "Examples|Oxygen, adrenaline, aspirin|Naloxone, atropine, glucagon"),
        _cmp("BLS versus ACLS (TOM p992)", "Point|BLS|ACLS", "Who|All dental staff|Remote areas, advanced users", "Content|Airway, breathing, circulation|Rhythm, defibrillation, drugs"),
    ], "Open box with six essential drugs, sign board above, list with expiry dates on the lid; beside it an Ambu bag and airway.", [
        "Commonest emergency in the dental office?|Syncope, over 60 percent [TOM p992]", "Second commonest?|Hyperventilation, 7 percent [TOM p992]", "When are emergencies most likely?|During and after local anesthesia [TOM p992]", "Best way to manage an emergency?|Prevent it [TOM p992]", "What comes before drugs?|Airway, breathing and circulation [TOM p992]", "Six essential emergency drugs?|Oxygen, epinephrine, nitroglycerin, salbutamol, antihistamine and aspirin [TOM p993]", "Which two organs must stay oxygenated?|Brain and heart [TOM p992]", "Where is the drug list kept?|On the cover of the kit with expiry dates [TOM p999]", "What is done after a drug is used?|It is replaced immediately [TOM p999]", "Use of Magill's forceps?|Listed as emergency equipment to grasp in the throat, function added [TOM p997]", "Name four items of airway equipment.|Ambu bag, oropharyngeal airway, endotracheal tube and laryngoscope [TOM p997]", "Naloxone dose in the kit table?|0.4 to 2 mg [TOM p999]", "Dose of Benadryl in the table?|50 mg [TOM p999]", "Dose of diazepam in the table?|5 to 10 mg [TOM p999]"]),

    _topic("oxygen_adrenaline", "Oxygen, Adrenaline and Chlorpheniramine", _LONG, [
        "Oxygen in every emergency except hyperventilation (TOM p993).",
        "10 liters per minute by face mask (TOM p993).",
        "Adrenaline: drug of choice in acute allergy (TOM p993).",
        "1:1000 for IM and SC; 1:10000 for IV (TOM p993).",
        "Chlorpheniramine: less sedative; not in acute asthma (TOM p994)."
    ], "Anaphylaxis: adrenaline into the muscle first, antihistamine and steroid later to stop the relapse (TOM p993).", [
        _lq([("L", "Describe the drugs used in the management of anaphylactic shock."), ("S", "(a) Adrenaline as an emergency drug; (b) Oxygen in dental emergencies; (c) Antihistamines in emergency."), ("B", "(1) Contraindication of oxygen; (2) Dose of adrenaline by age; (3) Beta 2 effects of adrenaline; (4) Two concentrations of adrenaline; (5) Biphasic anaphylaxis.")],
            [("Oxygen", "Oxygen is indicated in all medical emergencies except hyperventilation.", "TOM p993"),
             ("Adrenaline", "It is the drug of choice for the management of the acute allergic reactions especially, the respiratory and cardiovascular manifestations of allergic reaction.", "TOM p993")]),
        _sec("Oxygen", """### The Most Important Drug *(TOM p993)*
* **Clear the airway first:** foreign body, blood, vomit, soft tissue. **Head tilt and chin lift** or **jaw thrust**.
* **Oropharyngeal (Guedel) airway** holds the tongue forward: only in the **unconscious**; contraindicated if reflexes are active.
* Breathing: face mask at **10 L/min**. Not breathing: **positive pressure ventilation**."""),
        _sec("Adrenaline: Indications", """### Three Uses *(TOM p993)*
1. **Anaphylactic shock** (type 1 hypersensitivity): cardiovascular collapse 90 percent, pulmonary edema (printed) 49, bronchospasm 30, angioedema 25. Onset may be delayed up to **6 hours**; biphasic in **5 percent**. Add high flow oxygen; second line **chlorpheniramine and hydrocortisone** prevent relapse.
2. **Acute asthmatic attack.**
3. **Cardiac arrest.**"""),
        _sec("Adrenaline: Action", """### Receptor by Receptor *(TOM p993)*

| Receptor | Effect | Benefit |
| :--- | :--- | :--- |
| **Alpha** | Vessels contract, pressure rises | Brain and coronary perfusion |
| **Beta 1** | Force and rate rise | Cardiac output; but more oxygen demand, ischemia |
| **Beta 2** | Bronchi relax | Airflow restored |
| **Beta 2** | Mast cells release less **histamine** | Stops the cause |

**Weak points:** dysrhythmia and short action."""),
        _sec("Adrenaline: Dose", """### 1:1000, by Age *(TOM p993)*

| Age (years) | Volume (mL) | Dose (micrograms) |
| :--- | :--- | :--- |
| 2 | 0.2 | 200 |
| 3 to 4 | 0.3 | 300 |
| 5 | 0.4 | 400 |
| 6 to 12 | 0.5 | 500 |
| **Adult** | **0.5 to 1.0** | **500 to 1000** |

**1:1000** for IM and SC; **1:10 000** for IV only. Table 45.1 gives 0.3 mg SC *(TOM p999)*.

**[NOTE]** Extra, not in the source: current guidelines use the **IM** route in the outer thigh, not SC, and **0.5 mg** (0.5 mL of 1:1000) for an adult, repeated after 5 minutes if needed.

**Caution** *(TOM p994)*: supraventricular and ventricular tachydysrhythmia; pregnancy: less placental flow, premature labor."""),
        _sec("Chlorpheniramine", """### Antihistamine *(TOM p994)*
* **Competitive antagonist of histamine** at the receptor; does **not** stop its release. Alternative: diphenhydramine.
* **Uses:** delayed allergy; definitive management after acute allergy; as a **local anesthetic** in patients allergic to local anesthetics.
* Less sedative than diphenhydramine.
* **Adverse:** CNS depression, low blood pressure; **thickens bronchial secretion: contraindicated in acute asthma**.
* **Dose:** skin allergy **4 mg every 4 to 6 hours**, maximum 24 mg/day; oral, IM, SC, IV."""),
        _sec("Viva Pearls & Must-Draw", """* **1 in 1000 means 1 mg in 1 mL**, so 0.5 mL is 500 micrograms *(from the table, TOM p993)*."""),
    ], [
        _cmp("Adrenaline versus Antihistamine (TOM p993-994)", "Point|Adrenaline|Chlorpheniramine", "Action|Opposes the effects, stops release|Blocks the receptor", "Role|First, life saving|Second, prevents relapse", "Asthma|Useful|Contraindicated"),
        _cmp("Two Strengths of Adrenaline (TOM p993)", "Point|1:1000|1:10 000", "Route|IM, SC|IV"),
    ], "Patient with arrows: alpha on vessels, beta 1 on heart, beta 2 on bronchi and mast cell; syringe in the thigh labelled 0.5 mL of 1:1000.", [
        "Most important drug in the kit?|Oxygen [TOM p993]", "In which emergency is oxygen not given?|Hyperventilation [TOM p993]", "Flow rate of oxygen by mask?|10 liters per minute [TOM p993]", "When is a Guedel airway contraindicated?|In conscious or semiconscious patients [TOM p993]", "Drug of choice in anaphylaxis?|Adrenaline [TOM p993]", "Strength for intramuscular use?|1:1000 [TOM p993]", "Strength for intravenous use?|1:10 000 [TOM p993]", "Adult volume of 1:1000 adrenaline?|0.5 to 1.0 mL [TOM p993]", "Dose at 5 years?|0.4 mL, 400 micrograms [TOM p993]", "Beta 2 effects of adrenaline?|Bronchodilation and less histamine release [TOM p993]", "Alpha effect of adrenaline?|Vasoconstriction and a rise in blood pressure [TOM p993]", "Second-line drugs in anaphylaxis?|Chlorpheniramine and hydrocortisone [TOM p993]", "How often is anaphylaxis biphasic?|In 5 percent [TOM p993]", "Why is an antihistamine avoided in acute asthma?|It thickens bronchial secretions [TOM p994]", "Dose of chlorpheniramine for skin allergy?|4 mg every 4 to 6 hours [TOM p994]", "Do antihistamines stop histamine release?|No, they block its receptor [TOM p994]"]),

    _topic("chest_asthma", "Nitrates, Salbutamol, Aspirin and Nitrous Oxide", _LONG, [
        "Nitroglycerin becomes nitric oxide, raises cGMP, relaxes vessels (TOM p994).",
        "Sublingual 0.3 to 1 mg; relief in 3 minutes (TOM p994).",
        "No relief in 10 minutes: suspect infarction (TOM p994).",
        "Aspirin at least 162 mg at once in infarction (TOM p994).",
        "Salbutamol inhaled: beta 2 agonist (TOM p994)."
    ], "Chest pain in the chair: sit up, oxygen, nitrate. Still there at 10 minutes: aspirin and an ambulance (times TOM p994; ambulance added).", [
        _lq([("L", "A patient develops chest pain during extraction. Discuss the drugs you would use."), ("S", "(a) Nitroglycerin; (b) Aspirin in myocardial infarction; (c) Salbutamol; (d) Nitrous oxide in infarction."), ("B", "(1) Mechanism of nitrates; (2) Storage of nitroglycerin tablets; (3) Dose of aspirin in infarction; (4) Angina defined; (5) Contraindications of aspirin.")],
            [("Angina", "Angina, defined as discomfort due to myocardial ischemia, occurs whenever there is an imbalance between myocardial oxygen supply and demand.", "TOM p994")]),
        _sec("Nitroglycerin and Amyl Nitrite", """### Action *(TOM p994)*
Smooth muscle: nitroglycerin becomes **nitric oxide**, activates **soluble guanylate cyclase**, raises **cGMP**, and the muscle relaxes. Cardiac work falls, coronary supply rises.

| Point | Details |
| :--- | :--- |
| **Use** | Prevention and relief of **angina**; chest pain of infarction |
| **Give** | Patient **upright**, with oxygen. Sublingual tablet 300 mcg; **spray 400 mcg** preferred: fast, no special storage |
| **Dose** | **0.3 to 1 mg**; relief within **3 minutes**, lasts 20 to 30 minutes; may repeat |
| **If no relief in 10 minutes** | Suspect **myocardial infarction** |
| **Adverse** | Sudden hypotension, headache, flushing, tachycardia, **syncope**; tolerance; methemoglobinemia |
| **Contraindication** | Hypotension |
| **Storage** | Tablets unstable: replace within **3 weeks** of first use |"""),
        _sec("Salbutamol", """### Bronchodilator *(TOM p994)*
* Selective **beta 2 agonist**; little effect on heart or gut. Same group: albuterol, metaproterenol.
* **Acute asthma** and allergic reaction with bronchospasm.
* By **inhalation** or nebulizer: fastest onset, fewest adverse effects."""),
        _sec("Aspirin", """### In Acute Infarction *(TOM p994)*
* Reduces **mortality**; stops ischemia going on to injury and infarction. Only a **brief early period** gives the benefit.
* **At least 162 mg immediately** for pain suggesting infarction.
* **Contraindicated:** known hypersensitivity, severe asthma, history of significant gastric bleeding."""),
        _sec("Nitrous Oxide", """### For the Pain of Infarction *(TOM p994-995)*
* The pain raises sympathetic output and the oxygen demand of a starved myocardium.
* **50 percent nitrous oxide with 50 percent oxygen**: analgesia without loss of consciousness.
* Thought to alter membrane proteins that conduct nerve impulses."""),
        _sec("Viva Pearls & Must-Draw", """* **Angina or infarct?** Relief by nitrate in minutes points to angina *(TOM p994)*."""),
    ], [
        _cmp("Angina versus Myocardial Infarction (TOM p994)", "Point|Angina|Infarction", "Nitroglycerin|Relief in about 3 minutes|No relief by 10 minutes", "Pain|Shorter, milder|Longer, more severe", "Drug to add|None|Aspirin, nitrous oxide or morphine"),
        _cmp("Nitroglycerin Tablet versus Spray (TOM p994)", "Point|Tablet|Spray", "Dose|300 micrograms|400 micrograms", "Onset|Delayed by dissolving|Rapid", "Storage|Unstable|No special care"),
    ], "Heart with a narrowed coronary artery; arrow GTN to NO to cGMP to relaxed vessel; clock marks at 3 and 10 minutes.", [
        "Active product of nitroglycerin?|Nitric oxide [TOM p994]", "Second messenger raised?|Cyclic GMP [TOM p994]", "Time to relief of angina?|Within 3 minutes [TOM p994]", "Duration of action?|20 to 30 minutes [TOM p994]", "When is infarction suspected?|No relief within 10 minutes [TOM p994]", "Preferred form of nitroglycerin?|Spray, 400 micrograms [TOM p994]", "Position in chest pain?|Upright [TOM p994]", "Contraindication of nitroglycerin?|Hypotension [TOM p994]", "Dose of aspirin in infarction?|At least 162 mg [TOM p994]", "Three contraindications to emergency aspirin?|Hypersensitivity, severe asthma and gastric bleeding [TOM p994]", "Receptor for salbutamol?|Beta 2 [TOM p994]", "Best route for salbutamol?|Inhalation [TOM p994]", "Mixture of nitrous oxide for infarction?|50 percent with 50 percent oxygen [TOM p995]", "How long are opened nitroglycerin tablets kept?|About 3 weeks [TOM p994]"]),

    _topic("additional", "Additional Drugs: Anticonvulsant, Vasopressor, Glucose, Steroid, Atropine, Ammonia", _LONG, [
        "Benzodiazepine stops a seizure with less depression than a barbiturate (TOM p995).",
        "Glucagon 1 mg IM if the hypoglycemic patient is unconscious (TOM p995).",
        "Never give oral glucose to the unconscious (TOM p995).",
        "Hydrocortisone, not dexamethasone, in adrenal crisis (TOM p995).",
        "Atropine 0.5 mg/mL for bradycardia (TOM p995-996)."
    ], "Diabetic, confused and sweating: sugar by mouth if awake, glucagon in the deltoid if not (treatment TOM p995; signs added).", [
        _lq([("S", "(a) Management of hypoglycemia; (b) Benzodiazepines in emergency; (c) Atropine; (d) Hydrocortisone in emergency; (e) Aromatic ammonia."), ("L", "Describe the additional emergency drugs in a dental kit."), ("B", "(1) Hypoglycemia defined; (2) Glucagon; (3) Phenylephrine; (4) Contraindications of atropine; (5) Steroid contraindicated in adrenal insufficiency.")],
            [("Hypoglycemia", "Hypoglycemia, defined as a blood glucose concentration of less than 2.5 mmol/L, most commonly occurs in insulin-dependent diabetes.", "TOM p995")]),
        _sec("Six Drugs", """### Action, Use, Dose *(TOM p995-996)*

| Drug | Action | Use | Dose | Beware |
| :--- | :--- | :--- | :--- | :--- |
| **Diazepam, midazolam** | End seizures without marked depression | Local anesthetic toxicity, epilepsy, febrile convulsion, **status epilepticus**, hyperventilation, thyroid storm | Both 5 mg/mL | Respiratory depression: titrate |
| **Methoxamine, phenylephrine** | Peripheral vasoconstriction, **no cardiac stimulation** | Hypotension with unknown heart status, syncope, overdose, after seizure | 10 mg/mL | High pressure, ventricular tachycardia; caution thyroid, bradycardia, atherosclerosis |
| **Glucagon** | Liver glycogenolysis, gluconeogenesis; lipolysis | **Unconscious** hypoglycemia with no IV access | **1 mg IM** (child to 12: 0.5 mg), deltoid or gluteal | |
| **Glucose 50 percent** | Raises sugar | Conscious: oral. Unconscious: **IV**, fastest | | Oral in unconscious: **aspiration** |
| **Hydrocortisone** | Replaces the lost stress response | **Acute adrenal insufficiency**; after acute allergy to prevent recurrence; before treatment in susceptible patients | 25 to 200 mg oral, IM, IV | Infection, ulcer, diabetes, unless life threatening |
| **Atropine** | Blocks the **vagus** on the SA node | Symptomatic **bradycardia**, very fearful patient | 0.5 mg/mL | **Glaucoma, prostate hypertrophy** |
| **Aromatic ammonia** | Irritates the airway; stimulates respiratory and vasomotor centers | **Vasodepressor syncope** | 0.3 mL silver-gray vaporole, crushed under the nose | COPD, asthma: bronchospasm |"""),
        _sec("Points to Explain", """### Why? *(TOM p995-996)*
* **Seizure:** stimulation is followed by depression. A **barbiturate** deepens it; a benzodiazepine does not to the same degree.
* **Why another vasopressor?** Adrenaline also raises heart work and irritability.
* **Causes of hypoglycemia:** insulin overdose; right dose but no food; exercise or stress. In the conscious a **sweet drink** is enough.
* **Adrenal crisis:** long steroid therapy shrinks the cortex; dental stress brings collapse with hypoglycemia and hypotension. **Dexamethasone and methylprednisolone are contraindicated** in it. Send to hospital.
* **Atropine overdose:** hot dry skin, dry mouth, blurred near vision, headache, disorientation, hallucinations."""),
        _sec("Viva Pearls & Must-Draw", """* **Ammonia does not help** respiratory depression caused by opioids; naloxone does *(TOM p996-997)*."""),
    ], [
        _cmp("Conscious versus Unconscious Hypoglycemia (TOM p995)", "Point|Conscious|Unconscious", "Give|Sweet drink, oral glucose|IV 50 percent dextrose or IM glucagon", "Danger|None|Aspiration if oral"),
        _cmp("Adrenaline versus Phenylephrine (TOM p993, p995)", "Point|Adrenaline|Phenylephrine", "Heart|Stimulated|Not directly", "Main use|Anaphylaxis|Hypotension of unknown cause"),
    ], "Decision tree: is the diabetic awake? yes, sweet drink; no, IV dextrose or glucagon 1 mg IM.", [
        "Why prefer a benzodiazepine to a barbiturate in seizure?|Less respiratory and cardiovascular depression [TOM p995]", "Main danger of benzodiazepines?|Respiratory depression [TOM p995]", "Blood glucose that defines hypoglycemia?|Less than 2.5 mmol/L [TOM p995]", "Glucagon dose in adults?|1 mg intramuscularly [TOM p995]", "Glucagon dose up to 12 years?|0.5 mg [TOM p995]", "Why no oral glucose in the unconscious?|Risk of aspiration [TOM p995]", "Fastest way to raise glucose?|Intravenous glucose [TOM p995]", "Steroid for acute adrenal insufficiency?|Hydrocortisone [TOM p995]", "Two steroids contraindicated in it?|Dexamethasone and methylprednisolone [TOM p995]", "Use of atropine?|Symptomatic bradycardia [TOM p995]", "Two contraindications of atropine?|Glaucoma and prostate hypertrophy [TOM p996]", "How does ammonia act?|Irritates the airway and stimulates the medullary centers [TOM p996]", "Contents of the ammonia vaporole?|0.3 mL [TOM p996]", "Advantage of phenylephrine?|Raises pressure without cardiac stimulation [TOM p995]"]),

    _topic("acls_antidotes", "ACLS Drugs and Antidotes", _LONG, [
        "ACLS drugs only for those who are trained (TOM p996).",
        "Lidocaine: ventricular rhythm; verapamil: supraventricular (TOM p996).",
        "Morphine: pain of infarction and cardiac failure (TOM p996).",
        "Naloxone acts in 2 minutes, lasts 30 (TOM p997).",
        "Flumazenil for benzodiazepine; physostigmine for delirium; procaine for vasospasm (TOM p996-997)."
    ], "Naloxone leaves before the opioid does: watch the breathing for longer than half an hour (TOM p997).", [
        _lq([("L", "Describe the antidotal drugs used in dental sedation emergencies."), ("S", "(a) Naloxone; (b) Flumazenil; (c) Lidocaine as antidysrhythmic; (d) Dopamine."), ("B", "(1) Physostigmine; (2) Procaine in the emergency kit; (3) Verapamil; (4) Emergence delirium; (5) Withdrawal with naloxone.")],
            [("Naloxone", "Naloxone is the only opioid antagonist free of any agonistic properties.", "TOM p997"),
             ("Lidocaine", "Lidocaine (xylocaine) is considered the primary antidysrhythmic drug in ACLS.", "TOM p996")]),
        _sec("ACLS Drugs", """### Essential List *(TOM p996)*
Epinephrine, oxygen, lidocaine, atropine, dopamine, morphine, verapamil.

| Drug | Action | Use | Beware |
| :--- | :--- | :--- | :--- |
| **Lidocaine** | Antidysrhythmic | **Ventricular**: premature beats above 6 a minute, sustained tachycardia, fibrillation that resists shock | Cardiac, circulatory and CNS depression |
| **Dopamine** | Precursor of norepinephrine. Low dose dilates **renal, mesenteric, cerebral** arteries; high dose alpha and beta | Significant hypotension **without hypovolemia** | Dysrhythmia, ischemia, vomiting |
| **Dobutamine** | Synthetic; beta 1 and alpha on the heart, **inotropic**; mild vasodilatation | | |
| **Morphine, meperidine** | Relieve pain and anxiety, so less cardiac work | Acute infarction, cardiac failure, severe pain | Respiratory depression; **contraindicated in injury, multiple trauma** |
| **Verapamil** | **Calcium channel blocker**; slows the AV node | **Paroxysmal supraventricular tachycardia** | **Not in ventricular tachycardia**: hypotension, fibrillation |

**Supplies:** dopamine 200, 400, 800 mg in 5 mL; morphine 8, 10, 15 mg/mL; meperidine 50, 100 mg/mL; verapamil 2.5 mg/mL."""),
        _sec("Antidotes", """### Four Categories *(TOM p996-997)*

| Antidote | Reverses | Key facts |
| :--- | :--- | :--- |
| **Naloxone** | Opioid respiratory depression, analgesia, sedation | Pure antagonist; may go down the endotracheal tube; works in **2 minutes**, lasts **30**: give a **second dose IM**; **withdrawal** in dependence. Adult 0.4 mg/mL, pediatric 0.2 mg/mL |
| **Nalbuphine** | Opioid respiratory depression | Agonist-antagonist: some analgesia stays |
| **Flumazenil** | **Parenteral** benzodiazepine | Rapid awakening, less amnesia; not after **oral** use; rebound anxiety |
| **Physostigmine** | **Emergence delirium** (anticholinergic syndrome) | Reversible anticholinesterase that crosses the blood-brain barrier; salivation, vomiting, bradycardia. **Keep atropine ready.** Not in asthma, diabetes, heart disease, gut or urinary obstruction |
| **Procaine** | **Vasospasm** after intra-arterial or extravascular injection | Vasodilator and anesthetic; **ester allergy**: sensitivity test |"""),
        _sec("Emergence Delirium", """### Picture *(TOM p997)*
The patient seems to **lose contact with reality**, moves more and makes unintelligible sounds."""),
        _sec("Viva Pearls & Must-Draw", """* **Rhythm rule:** lidocaine below the AV node, verapamil above it *(TOM p996; wording added)*."""),
    ], [
        _cmp("Lidocaine versus Verapamil (TOM p996)", "Point|Lidocaine|Verapamil", "Rhythm|Ventricular|Supraventricular", "Danger|CNS depression|Fatal in ventricular tachycardia"),
        _cmp("Naloxone versus Flumazenil (TOM p997)", "Point|Naloxone|Flumazenil", "Reverses|Opioid|Benzodiazepine", "Problem|Short action, withdrawal|Rebound anxiety, not for oral dose"),
        _cmp("Naloxone versus Nalbuphine (TOM p997)", "Point|Naloxone|Nalbuphine", "Nature|Pure antagonist|Agonist-antagonist", "Pain relief|Lost|Partly kept"),
    ], "Four locks and keys: opioid with naloxone, benzodiazepine with flumazenil, delirium with physostigmine, spasm with procaine.", [
        "Primary antidysrhythmic in ACLS?|Lidocaine [TOM p996]", "Rhythm treated by verapamil?|Paroxysmal supraventricular tachycardia [TOM p996]", "Where is verapamil dangerous?|Ventricular tachycardia [TOM p996]", "Low dose effect of dopamine?|Dilates renal, mesenteric and cerebral arteries [TOM p996]", "Indication for dopamine?|Hypotension without hypovolemia [TOM p996]", "Why morphine in infarction?|Relief of pain and anxiety lowers cardiac work [TOM p996]", "Pure opioid antagonist?|Naloxone [TOM p997]", "Onset and duration of naloxone?|2 minutes and 30 minutes [TOM p997]", "Risk of naloxone in an addict?|Severe withdrawal [TOM p997]", "Antagonist of benzodiazepines?|Flumazenil [TOM p997]", "When does flumazenil fail?|After oral benzodiazepine [TOM p997]", "Drug of choice for emergence delirium?|Physostigmine [TOM p997]", "Antidote to physostigmine?|Atropine [TOM p997]", "Why is procaine in the kit?|Vasodilation after intra-arterial or extravascular injection [TOM p997]", "What precedes procaine?|A sensitivity test [TOM p997]"]),
]
