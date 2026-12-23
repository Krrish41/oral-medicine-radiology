# -*- coding: utf-8 -*-
"""
TOM Reference Chapter 47 (Desensitizing Agents, Mouthwashes and Gum Paints, PDF p1006-1015).
Every fact carries its PDF page. Tables 47.2, 47.4 were read as page images.
The chapter's multiple choice questions (p1015) are not reproduced.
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
_PRED = "### Likely Questions (Predicted - No Past University Papers in Workspace)"
_BOOK = "### Likely Questions (The Textbook's Own Questions, TOM p1015, Marked TB; Others Predicted)"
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
        "id": "om_m47_" + tid, "title": title, "badge": badge, "category": _CAT,
        "reading_time": f"{max(5, round(words / 90))} min read",
        "key_points": points, "clinical_pearl": pearl,
        "sections": [_sec(f"{i}. {s['title']}", s["content"]) for i, s in enumerate(sections, 1)],
        "comparisons": comparisons, "must_draw": must_draw, "viva_questions": _vq(*viva),
    }


_LONG, _SHORT = "15-Mark Essay Model", "Short Essay Model"

CHAPTERS = [

    _topic("dh_basics", "Dentinal Hypersensitivity: Definition, Causes and Features", _LONG, [
        "Short, sharp pain from exposed dentin to a stimulus, with no other cause (TOM p1006).",
        "8 to 57 percent of dentate adults; peak 30 to 40 years (TOM p1006-1007).",
        "72 to 98 percent of periodontal patients (TOM p1007).",
        "Facial, cervical, left side; more in females (TOM p1007).",
        "Cold is the commonest trigger (TOM p1007)."
    ], "It is a diagnosis of exclusion: the last words of the definition say so (definition TOM p1006; wording added).", [
        _lq([("L", "Define dentinal hypersensitivity. Describe its etiopathogenesis and clinical features."), ("S", "(a) Dentinal hypersensitivity (TB); (b) Prevalence and distribution; (c) Role of acids in dentinal hypersensitivity."), ("B", "(1) Allodontia; (2) Abfraction; (3) Why the left side is affected more; (4) Commonest stimulus; (5) Peak age.")],
            [("Dentine hypersensitivity (international workshop)", "Dentine hypersensitivity is characterized by short, sharp pain arising from exposed dentine in response to stimuli, typically thermal, evaporative, tactile, osmotic or chemical and which cannot be ascribed to any other dental defect or pathology.", "TOM p1006"),
             ("Dentinal hypersensitivity (clinical description)", "It is clinically described as an exaggerated response to application of a stimulus to exposed dentine, regardless of its location.", "TOM p1006"),
             ("Allodynia", "pain resulting from a non-noxious stimuli to normal skin", "TOM p1006")]),
        _sec("Names", """### Terms *(TOM p1006)*
* Canadian Advisory Board, **2003**: replace "pathology" by "**disease**" in the definition.
* **Allodontia**: suggested from the IASP term allodynia.
* **Table 47.1:** dentin sensitivity; dentin or dentinal hypersensitivity; cervical, root or cemental hypersensitivity/sensitivity."""),
        _sec("Who and Where", """### Prevalence *(TOM p1006-1007)*

| Point | Details |
| :--- | :--- |
| **Adults** | **8 to 57 percent**; up to 30 percent at some time; 14.3 percent of dental patients |
| **Age** | 20 to 50 years, **peak 30 to 40** |
| **Periodontal patients** | **72 to 98 percent**: attachment loss, recession after surgery, cementum lost in scaling |
| **Sex** | **Females**: brush more vigorously for esthetic reasons |
| **Surface** | **Facial, cervical**: molars, canines, second premolars |
| **Side** | **Left**: right-handed brushers press more there |"""),
        _sec("Etiopathogenesis", """### How Dentin Is Exposed *(TOM p1007)*
1. **Tooth brushing**, too much or too little: trauma to prominent teeth, or plaque, gingivitis and recession.
2. **Low oral hygiene:** bone loss, root exposure; bacterial acids open the tubules.
3. **Periodontal therapy:** calculus and cementum removed.
4. **Non-bacterial acids, erosion:** diet, chemicals, drugs, reflux. Thin cervical enamel dissolves, tubules open; worse with **brushing straight after**.
5. **Occlusal force, abfraction:** tooth flexes, cervical enamel crystals fracture; a predisposing factor.
6. **Physiological:** age; **extrusion** of a tooth without antagonist."""),
        _sec("Clinical Features", """### Pain *(TOM p1007)*
* **Sharp, sudden, short**; some feel dull, lingering sensitiveness. Mild to extreme.
* **Cold** most often; also toothpick, brush, acidic food, sweets, hot liquids, cold winter air by mouth, triple syringe.
* One or two teeth, or all four quadrants; varies between teeth and people.
* Most teeth react to more than one stimulus, but not every sensitive tooth reacts."""),
        _sec("Viva Pearls & Must-Draw", """* **Two steps:** dentin must be exposed, and the tubules must be open *(facts TOM p1007-1008; summary added)*."""),
    ], [
        _cmp("Abrasion, Erosion and Abfraction as Causes (TOM p1007)", "Point|Abrasion|Erosion|Abfraction", "Cause|Brushing|Non-bacterial acid|Occlusal force", "Mechanism|Mechanical wear|Chemical dissolution|Flexing and enamel fracture"),
        _cmp("Too Much versus Too Little Brushing (TOM p1007)", "Point|Too much|Too little", "Step 1|Trauma|Plaque and gingivitis", "Result|Exposed dentin|Recession and exposed root"),
    ], "Tooth in section with gingival recession, exposed cervical dentin and open tubules; arrows for brush, acid, occlusal force and scaler.", [
        "What kind of pain is dentinal hypersensitivity?|Short, sharp pain from exposed dentin [TOM p1006]", "Five types of stimulus in the definition?|Thermal, evaporative, tactile, osmotic and chemical [TOM p1006]", "What did the Canadian board change in 2003?|Pathology was replaced by disease [TOM p1006]", "Meaning of allodontia?|A name for dentinal hypersensitivity derived from allodynia [TOM p1006]", "Prevalence in dentate adults?|8 to 57 percent [TOM p1006]", "Peak age?|30 to 40 years [TOM p1007]", "Frequency in periodontal patients?|72 to 98 percent [TOM p1007]", "Teeth most affected?|Molars, canines and second premolars [TOM p1007]", "Surface most affected?|Facial, near the cervical area [TOM p1007]", "Why is the left side affected more?|Right-handed brushers use more force there [TOM p1007]", "What is abfraction?|Cervical loss from occlusal force and tooth flexion [TOM p1007]", "Commonest stimulus?|Cold [TOM p1007]", "Two sources of non-bacterial acid?|Diet and gastric reflux [TOM p1007]", "How can a missing antagonist cause sensitivity?|The tooth extrudes and its root is exposed [TOM p1007]"]),

    _topic("dh_theories", "Theories of Dentinal Hypersensitivity", _LONG, [
        "Three: direct innervation, odontoblast receptor, hydrodynamic (TOM p1007).",
        "Hydrodynamic: Brannstrom, 1964; the accepted one (TOM p1007).",
        "Fluid moving outward excites A-delta fibers (TOM p1008).",
        "Cooling, drying, evaporation and hypertonic solutions hurt most (TOM p1008).",
        "About 75 percent complain of cold (TOM p1008)."
    ], "Block the tubule or quiet the nerve: every treatment follows from the hydrodynamic theory (theory TOM p1008; link added).", [
        _lq([("L", "Describe the theories of dentinal hypersensitivity."), ("S", "(a) Hydrodynamic theory; (b) Odontoblast receptor theory; (c) Evidence against direct innervation."), ("B", "(1) Proposer of the hydrodynamic theory; (2) Nerve fibers involved; (3) Two stimuli that draw fluid outward; (4) Difference between sensitive and non-sensitive dentin; (5) Plexus of Rashkow.")],
            [("Hydrodynamic theory", "This theory is based on the presence and movement of fluid inside the dentinal tubules. This centrifugal fluid movement, in turn, activates the nerve endings at the end of dentinal tubules or at the pulp-dentine complex.", "TOM p1007-1008")]),
        _sec("Two Rejected Theories", """### For and Against *(TOM p1007)*

| Theory | Says | Against |
| :--- | :--- | :--- |
| **Direct innervation** | Nerves run through dentin to the dentinoenamel junction; direct stimulation fires them | Outer dentin, the most sensitive part, has no proven nerves; plexus of Rashkow forms only after eruption, yet new teeth are sensitive; **bradykinin causes no pain**, **local anesthetic does not stop it** |
| **Odontoblast receptor** | Odontoblast is the receptor and passes the signal on | It is a matrix-forming, not excitable cell; **no synapse** with nerves |"""),
        _sec("Hydrodynamic Theory", """### Brannstrom, 1964 *(TOM p1007-1008)*
1. A stimulus moves the **fluid in the tubules**.
2. **Outward (centrifugal)** flow activates nerve endings at the pulp end, like touching a hair.
3. The pulp responds through **A-delta** fibers, in proportion to the pressure.

* Worst stimuli pull fluid outward: **cooling, drying, evaporation, hypertonic solutions**. **75 percent** complain of cold.
* **Evidence:** electron microscopy shows **wide open tubules** and a thin, under-calcified smear layer; non-sensitive dentin does not."""),
        _sec("Viva Pearls & Must-Draw", """* **Not all exposed dentin is sensitive**: the tubules must be open *(TOM p1008)*."""),
    ], [
        _cmp("Sensitive versus Non-sensitive Dentin (TOM p1008)", "Point|Sensitive|Non-sensitive", "Tubules|Many, wide, open|Narrow or closed", "Smear layer|Thin, under-calcified|Thicker"),
        _cmp("Three Theories (TOM p1007-1008)", "Point|Direct innervation|Odontoblast receptor|Hydrodynamic", "What is stimulated|Nerve in dentin|Odontoblast|Fluid in the tubule", "Status|Weak evidence|No synapse|Accepted"),
    ], "Three tubules side by side: nerve to the junction; odontoblast with a question mark at the nerve; fluid arrow outward pulling the nerve ending.", [
        "Three theories of dentinal pain?|Direct innervation, odontoblast receptor and hydrodynamic [TOM p1007]", "Who proposed the hydrodynamic theory?|Brannstrom, 1964 [TOM p1007]", "What moves in the hydrodynamic theory?|Fluid in the dentinal tubules [TOM p1008]", "Which direction hurts more?|Away from the pulp [TOM p1008]", "Which nerve fibers respond?|A-delta fibers [TOM p1008]", "Four stimuli that draw fluid outward?|Cooling, drying, evaporation and hypertonic solutions [TOM p1008]", "How many patients complain of cold?|About 75 percent [TOM p1008]", "SEM finding in hypersensitive dentin?|Widely open tubules [TOM p1007]", "Why is direct innervation doubted?|Local anesthetic on dentin does not stop the pain [TOM p1007]", "Second argument against direct innervation?|Bradykinin on dentin causes no pain [TOM p1007]", "When does the plexus of Rashkow form?|After eruption [TOM p1007]", "Why is the odontoblast theory doubted?|No synapses between odontoblasts and nerves [TOM p1007]", "Everyday comparison for the nerve response?|Touching a hair [TOM p1008]"]),

    _topic("dh_measuring", "Methods of Measuring Tooth Hypersensitivity", _LONG, [
        "Mechanical, chemical, electrical, evaporative, thermal, osmotic; VRS and VAS (TOM p1008).",
        "Explorer 5 to 10 g; Yeaple probe 10 to 70 g at 90 degrees (TOM p1008).",
        "Cold water 10 to 30 degrees, 3 seconds, rubber dam (TOM p1008-1009).",
        "Air: 1 second, 60 psi, at right angles (TOM p1009).",
        "VAS is better than VRS and reproducible (TOM p1009)."
    ], "Use one stimulus and one scale at every visit, or you cannot tell whether treatment worked (advice added; methods TOM p1008-1009).", [
        _lq([("L", "Describe the methods of measuring dentinal hypersensitivity."), ("S", "(a) Yeaple probe; (b) Visual analog scale; (c) Verbal rating scales; (d) Schiff's cold air score; (e) Thermal testing."), ("B", "(1) Force of the explorer; (2) Why cold is preferred to heat; (3) Osmotic test; (4) Pre-pain; (5) Disadvantage of VAS.")],
            [("Visual analog scale", "A visual analog scale (VAS) is a measurement instrument that tries to measure a characteristic or attitude that is believed to range across a continuum of values from none to an extreme amount of pain.", "TOM p1009")]),
        _sec("Stimulus Tests", """### Six Kinds *(TOM p1008-1009)*

| Test | Instrument | Method |
| :--- | :--- | :--- |
| **Mechanical** | Explorer, **Yeaple probe**, mechanical stimulator, scaling | Explorer **5 to 10 g** passed lightly; tip 500 square micrometers, so dentin is compressed and scratched |
| **Chemical** | Hypertonic NaCl, glucose, sucrose, CaCl2 | |
| **Electrical** | Pulp tester, dental pulp **stethoscope** | See below |
| **Evaporative** | Cold air blast, air thermal system, air jet stimulator, temtronic device | |
| **Thermal** | Electronic threshold device, **cold water**, heat | See below |
| **Osmotic** | Saturated **sucrose** at room temperature on cotton | **10 seconds**; no pain 0, pain 1 |

**Explorer score:** 0 none; 1 slight; 2 severe; 3 severe and lasting *(TOM p1008)*."""),
        _sec("Yeaple Probe and Electrical Test", """### Yeaple Probe *(TOM p1008)*
Handpiece with an explorer tine (printed line) in an adjustable **electromagnetic field**. Same area, **90 degrees**, static. **10 to 70 g in steps of 5 to 10 g**; answer is pain or no pain. Sensitive people react at a lower force.

### Electrical *(TOM p1008)*
* Works without fluid movement, through organic material of low resistance; sensitive teeth have a **lower threshold**, but non-sensitive teeth also respond.
* Pulsed direct current, 0 to 150 or 0 to 300 volts. **Saliva ejector** as reference electrode.
* Tip on tooth, switch on, turn the ramp dial; from 0 to 25 rms volts and above the patient feels **pre-pain**: remove the probe."""),
        _sec("Thermal Test", """### Cold *(TOM p1008-1009)*
* Cold shrinks the **fluid faster than the dentin**; negative pressure displaces the mechanoreceptors. Heat does the opposite, same result.
* **Why cold:** patients are more sensitive to it, tolerate it better, and **heat may harm the pulp**.
* **Water at 30, 25, 20, 15, 10 degrees C:** rubber dam, one tooth, plastic syringe, up to **3 seconds**, then the next lower temperature until a definite answer.
* **Air burst:** **1 second, 60 psi**, right angle, near the cementoenamel junction; 65 to 70 degrees C as printed."""),
        _sec("Rating Scales", """### Verbal Rating Scales *(TOM p1009)*

| Author | Scale |
| :--- | :--- |
| **Keel, 1948** | Slight, moderate, severe, agonizing |
| **Gedalia, 1987** | 1 no pain; 2 discomfort; 3 pain; 4 severe; 5 unbearable |
| **Hansen, 1992** | Pain before treatment, no pain after |
| **Thrash, 1992** | 0 no significant discomfort; 1 discomfort, no severe pain; 2 severe during stimulus; 3 severe, continues after |
| **Gilliam and Newman, 1993** | 0 none; 1 mild; 2 marked; 3 marked, lasting 10 seconds |
| **Schiff, 1998, cold air** | 0 no response; 1 responds, does not ask to stop; 2 asks to stop or moves away; 3 painful and asks to stop |

VRS restricts the choice of words (Huskinson 1974).

### Visual Analog Scale *(TOM p1009)*
Patient marks a line between no pain and extreme pain; measure in **millimeters from the left end**.

* **Better than VRS**; reproducible. Use **faces** if the patient cannot read.
* **Disadvantage:** answers spread over the whole scale whatever the real pain."""),
        _sec("Viva Pearls & Must-Draw", """* **Order of tests:** leave rest between stimuli, and do the most painful last *(extra)*."""),
    ], [
        _cmp("VRS versus VAS (TOM p1009)", "Point|VRS|VAS", "Form|Fixed words|Mark on a line", "Precision|Limited|Better", "Weak point|Few choices|Answers spread over the line"),
        _cmp("Explorer versus Yeaple Probe (TOM p1008)", "Point|Explorer|Yeaple probe", "Force|5 to 10 g by feel|10 to 70 g, set", "Movement|Passed lightly|Static at 90 degrees"),
        _cmp("Cold versus Hot Test (TOM p1009)", "Point|Cold|Hot", "Tolerated|Better|Less", "Danger to pulp|No|Yes"),
    ], "Four pictures: probe at 90 degrees with gram dial; syringe with cold water on isolated tooth; air blast; a 100 mm VAS line with a mark.", [
        "Force used with an explorer?|5 to 10 g [TOM p1008]", "What is a Yeaple probe?|A handpiece with an explorer in an adjustable electromagnetic field [TOM p1008]", "Range of the Yeaple probe?|10 to 70 g [TOM p1008]", "At what angle is it held?|90 degrees [TOM p1008]", "Solution in the osmotic test?|Saturated sucrose [TOM p1009]", "How long is it kept on?|10 seconds [TOM p1009]", "Two electrical instruments?|Pulp tester and dental pulp stethoscope [TOM p1008]", "What is the reference electrode?|A saliva ejector connecting the patient [TOM p1008]", "How long is cold water applied?|At most 3 seconds [TOM p1009]", "Why is cold preferred to heat?|Better tolerated and no pulp damage [TOM p1009]", "Pressure and time of the air blast?|60 psi for 1 second [TOM p1009]", "Score 2 on Schiff's scale?|Responds and asks to stop or moves away [TOM p1009]", "How is a VAS read?|Millimeters from the left end to the mark [TOM p1009]", "What if the patient cannot read?|Pictures of faces [TOM p1009]", "Disadvantage of VAS?|Answers spread over the whole scale [TOM p1009]"]),

    _topic("dh_management", "Diagnosis, Prevention and Management Strategy", _LONG, [
        "Exclude caries, crack, pulpitis, bleaching and others first (TOM p1008-1009).",
        "Air jet or probe on exposed dentin, mesiodistally (TOM p1009).",
        "No brushing for 2 hours after acid drinks (TOM p1010).",
        "Mild to moderate: home agent, review at 3 to 4 weeks (TOM p1010-1011).",
        "Severe or no relief: in-office; last, endodontics (TOM p1011)."
    ], "Remove the cause, or the desensitizer washes away and the pain returns (removing causes prevents recurrence, TOM p1010; wording added).", [
        _lq([("L", "Describe the diagnosis, prevention and management of dentinal hypersensitivity."), ("S", "(a) Differential diagnosis of dentinal hypersensitivity; (b) Prevention of dentinal hypersensitivity; (c) Instructions to patients."), ("B", "(1) Four questions in the history; (2) Test for a cracked tooth; (3) Dietary advice; (4) Site of erosion in reflux; (5) When is endodontic treatment done?")],
            [("DH and other conditions", "DH has features which are similar to other conditions like caries, fractured or chipped enamel/dentin, pain due to reversible pulpitis, and post-dental bleaching sensitivity.", "TOM p1009")]),
        _sec("History and Differential Diagnosis", """### Eight Questions *(TOM p1008)*
Nature of pain; number and location of teeth; area of the tooth; intensity; trigger; frequency and duration; recent restorative, periodontal or hygiene treatment; change in diet, aids or home bleaching.

### Differential Diagnosis *(TOM p1008)*
* **Tooth:** abscessed or non-vital tooth, **cracked tooth syndrome**, caries, defective or fractured restoration.
* **Sensitivity from:** diet, genes, drugs, **bleaching**.
* **Others:** bruxism, **barodontalgia**, gingival and periodontal pain; neurological, sinus, psychogenic, atypical facial pain."""),
        _sec("Clinical Tests", """### What Each Test Tells *(TOM p1009)*

| Test | Suggests |
| :--- | :--- |
| **Tapping** the tooth | Pulpitis or periodontal involvement |
| **Biting on a stick** | Fracture |
| **Transillumination, dye** | Fracture |
| **Pain after a new filling** | Restoration |
| **Air jet or probe** on dentin, mesiodistally, all teeth of the area | **Dentinal hypersensitivity** |

Grade it as slight, moderate, severe, or by VAS."""),
        _sec("Prevention", """### Remove the Cause *(TOM p1010)*
* **Brushing:** teach on a model; no hard brush, force or cervical scrubbing; no highly abrasive powder or paste. **Wait at least 2 hours after acidic drinks.**
* **Dietary acids:** carbonated drinks, citrus, wine, yogurt. Eat less and less often; then **milk or water**; use a **straw**, do not swish.
* **Occupation:** battery workers, wine tasters.
* **Endogenous acid:** reflux, eating disorders. Erosion of **palatal surfaces of upper front teeth**: refer; an **occlusal splint** protects the teeth.
* Also: poor hygiene, premature contacts, recession."""),
        _sec("Strategy", """### Seven Steps *(TOM p1011)*
1. Clinical and dietary history.
2. Differential diagnosis.
3. Manage causes.
4. **Mild to moderate:** at-home agent; review every **3 to 4 weeks** *(p1010)*.
5. **No relief or severe:** in-office.
6. **Extreme, single teeth:** endodontic therapy.
7. Regular review with prevention.

### Tell the Patient *(TOM p1011-1012)*
Sensitivity is inevitable once plaque and calculus are removed; it fades over weeks; plaque control matters; the agent is **not immediate**, it needs **2 to 6 weeks**."""),
        _sec("Viva Pearls & Must-Draw", """* **Lingering or night pain** points to pulpitis, not dentinal hypersensitivity *(extra)*."""),
    ], [
        _cmp("Exogenous versus Endogenous Acid (TOM p1010)", "Point|Exogenous|Endogenous", "Source|Drinks, citrus, wine, work|Reflux, eating disorder", "Help|Diet advice, straw|Physician, splint"),
        _cmp("Dentinal Hypersensitivity versus Cracked Tooth (TOM p1008-1009)", "Point|Hypersensitivity|Cracked tooth", "Test|Air on exposed dentin|Biting on a stick", "Aid|Probe|Light or dye"),
    ], "Ladder: history, exclude, remove cause, home agent (3 to 4 weeks), in-office, endodontics.", [
        "First step of management?|Detailed clinical and dietary history [TOM p1011]", "Four differential diagnoses?|Caries, cracked tooth, non-vital tooth and bleaching sensitivity [TOM p1008]", "What does pain on biting a stick suggest?|Fracture [TOM p1009]", "What does pain on tapping suggest?|Pulpitis or periodontal involvement [TOM p1009]", "Simple test for dentinal hypersensitivity?|Air jet or probe on the exposed dentin [TOM p1009]", "How long to wait before brushing after an acidic drink?|At least 2 hours [TOM p1010]", "Two drinks to take after an acidic drink?|Milk or water [TOM p1010]", "Two occupations at risk?|Battery workers and wine tasters [TOM p1010]", "Where does reflux erode teeth?|Palatal surfaces of maxillary anterior teeth [TOM p1010]", "How are these teeth protected?|Occlusal splint [TOM p1010]", "When is home treatment reviewed?|Every 3 to 4 weeks [TOM p1010]", "When is endodontic treatment considered?|Individual teeth that do not respond [TOM p1011]", "How long does a desensitizing paste take?|2 to 6 weeks [TOM p1012]"]),

    _topic("desens_agents", "Desensitizing Agents", _LONG, [
        "Two actions: quiet the nerve or plug the tubule (TOM p1010).",
        "Potassium salts block the nerve; strontium, fluoride, oxalate plug (TOM p1010-1011).",
        "Fluoride: calcium fluoride crystals; 2 percent sodium fluoride (TOM p1011).",
        "30 percent potassium oxalate: 98 percent less permeability (TOM p1011).",
        "Gluma: HEMA and glutaraldehyde (TOM p1011)."
    ], "Potassium for the nerve, everything else for the tubule (TOM p1010).", [
        _lq([("L", "Classify desensitizing agents. Describe at-home and in-office desensitizing therapy."), ("S", "(a) Ideal requisites of a desensitizing agent; (b) Potassium nitrate; (c) Gluma; (d) CPP-ACP; (e) Lasers in dentinal hypersensitivity."), ("B", "(1) Grossman's requisites; (2) Action of fluoride; (3) Potassium oxalate; (4) Bioglass; (5) Two protein precipitants.")],
            [("Action of potassium salts", "Potassium salts act by diffusion along the dentinal tubules and decreasing the excitability of the intradental nerve fibers by blocking the axonic action.", "TOM p1010")]),
        _sec("Ideal Requisites", """### Grossman *(TOM p1010)*
1. Not irritant to the pulp.
2. Painless.
3. Easy to apply.
4. Rapid.
5. **Long lasting.**
6. No staining.
7. Consistent."""),
        _sec("Classification", """### By Administration *(TOM p1010)*
**At home; in-office.**

### By Mechanism *(TOM p1010)*

| Group | Agents |
| :--- | :--- |
| **1. Nerve desensitization** | **Potassium nitrate** |
| **2. Plug tubules: ions, salts** | Aluminium, ammonium hexafluorosilicate, calcium hydroxide, carbonate, phosphate, silicate, dibasic sodium citrate, fluorosilicate, **potassium oxalate**, silicate, sodium monofluorophosphate, **sodium fluoride**, stannous fluoride, their combination, strontium acetate with fluoride, **strontium chloride** |
| **Protein precipitants** | **Formaldehyde, glutaraldehyde, silver nitrate**, strontium chloride hexahydrate, **zinc chloride** |
| **Phytocomplexes** | Rhubarb rhaponicum, Spinacia oleracea |
| **Fluoride iontophoresis** | |
| **Dentin sealers** | Glass ionomer, composite, dentinal adhesive, resinous desensitizer, varnish, sealant, methyl methacrylate |
| **Soft tissue grafting** | |
| **Lasers** | |
| **Homeopathic** | Plantago major, propolis |"""),
        _sec("At Home", """### Toothpaste, Mouthwash, Gum *(TOM p1010)*
Potassium nitrate, chloride, citrate; sodium fluoride; strontium chloride; dibasic sodium citrate; formaldehyde; sodium monofluorophosphate; stannous fluoride.

### Table 47.2 *(TOM p1011)*

| Agent | Trade names | Action |
| :--- | :--- | :--- |
| **Strontium chloride** | Thermoseal, Eanisam, Desent, Senolin, Toss | Blocks tubules; stimulates **secondary dentin**, recalcification |
| **Potassium nitrate** | Senquel, Sensodent K | Oxidizing effect or blocking of tubules |
| **Formalin** | Sensoform, Dentoform | Protein precipitation |
| **Strontium chloride and formaldehyde** | Stolin | Both |
| **Potassium nitrate 5 percent, sodium monofluorophosphate, 0.7 percent available fluoride** | Senquel-F | |"""),
        _sec("In-Office", """### Setting: Glass Ionomer, Composite. Not Setting: Varnish, Oxalate *(TOM p1010-1011)*

| Agent | How it works |
| :--- | :--- |
| **Fluorides** | **Calcium fluoride crystals** in the tubule; sodium fluoride **2 percent** professionally; also stannous, monofluorophosphate, fluorosilicate, iontophoresis |
| **Oxalates** | **Calcium oxalate crystals** in and on dentin, better seal than smear layer. **30 percent: 98 percent less permeability**; 3 percent helps after periodontal therapy |
| **Adhesive resins** | **Hybrid layer** |
| **Gluma** | HEMA forms deep **resin tags**; **glutaraldehyde coagulates protein** (serum albumin); benzalkonium chloride, fluoride |
| **Bioglass (NovaMin)** | Silica nucleus; **apatite layer** |
| **Portland cement** | Calcium silicate; remineralization |
| **CPP-ACP (GC Tooth Mousse)** | Milk casein holds calcium and phosphate, supersaturated |
| **Laser** | **Nd-YAG** closes tubules; **GaAlAs** (printed GaAlA) affects nerve transmission; protein coagulated |
| **Root coverage surgery** | Free gingival or connective tissue graft, laterally or coronally positioned flap, guided tissue regeneration |"""),
        _sec("Viva Pearls & Must-Draw", """* **Iontophoresis:** driving ions by an electric current *(MCQ topic, TOM p1015; wording added)*.
* **CPP-ACP and milk allergy:** ask first *(casein TOM p1011; warning added)*."""),
    ], [
        _cmp("Potassium versus Strontium Paste (TOM p1010-1011)", "Point|Potassium nitrate|Strontium chloride", "Main action|Calms nerve fibers|Blocks tubules", "Brand|Senquel|Thermoseal"),
        _cmp("At Home versus In-Office (TOM p1010-1011)", "Point|At home|In-office", "Relief|Weeks|Immediate in theory", "For|Mild to moderate|Severe or no relief", "Examples|Toothpaste, rinse|Varnish, Gluma, laser"),
        _cmp("Fluoride versus Oxalate (TOM p1011)", "Point|Fluoride|Oxalate", "Crystal|Calcium fluoride|Calcium oxalate", "Strength|2 percent sodium fluoride|3 or 30 percent potassium oxalate"),
    ], "Row of open tubules: one with crystals, one with resin tag, one with coagulated protein, one with apatite cap, one with potassium at the nerve.", [
        "Two mechanisms of desensitizing agents?|Nerve desensitization and tubule blocking [TOM p1010]", "Agent that acts on the nerve?|Potassium nitrate [TOM p1010]", "Four ideal requisites?|Non-irritant, painless, rapid and long lasting [TOM p1010]", "Who gave the ideal requisites?|Grossman [TOM p1010]", "How does fluoride act?|Calcium fluoride crystals block the tubules [TOM p1011]", "Strength of professional sodium fluoride?|2 percent [TOM p1011]", "How much does 30 percent potassium oxalate reduce permeability?|98 percent [TOM p1011]", "Contents of Gluma?|HEMA, glutaraldehyde, benzalkonium chloride and fluoride [TOM p1011]", "Role of glutaraldehyde?|Coagulates proteins in the tubule [TOM p1011]", "Role of HEMA?|Deep resin tags [TOM p1011]", "What does bioglass form?|An apatite layer [TOM p1011]", "Source of CPP?|Milk protein casein [TOM p1011]", "How does Nd-YAG laser help?|It occludes the tubules [TOM p1011]", "Three protein precipitants?|Formaldehyde, silver nitrate and zinc chloride [TOM p1010]", "Extra effect of strontium?|Secondary dentin formation [TOM p1011]"]),

    _topic("mouthwashes", "Mouthwashes", _LONG, [
        "Aqueous, concentrated solutions: deodorant, antiseptic, analgesic, astringent (TOM p1012).",
        "Use when brushing is not possible, or as an adjunct (TOM p1012).",
        "They act only on supragingival plaque (TOM p1012).",
        "Oxygenating agents help acute ulcerative gingivitis (TOM p1012).",
        "Not for small children; alcohol is a concern (TOM p1013)."
    ], "A mouthwash never replaces scaling: it cannot reach below the gum (TOM p1012).", [
        _lq([("L", "Define and classify mouthwashes. Describe their indications and disadvantages."), ("S", "(a) Mouthwash (TB); (b) Types of antiplaque mouthwashes; (c) Alcohol in mouthwashes; (d) Oxygenating agents; (e) Triclosan."), ("B", "(1) Contents of Listerine; (2) Sanguinarine; (3) Indications for fluoride rinse; (4) Why not in small children; (5) Povidone iodine rinse.")],
            [("Mouthwashes", "Mouthwashes are usually aqueous solutions in concentrated form of a substance with deodorant, antiseptic, local analgesic and astringent properties.", "TOM p1012"),
             ("Mouthwashes (use)", "Mouthwashes comprise a large group of liquid compound used as oral rinse for cosmetic or therapeutic purpose.", "TOM p1012")]),
        _sec("Indications", """### When to Prescribe *(TOM p1012)*
1. **Instead of brushing:** acute mucosal and gingival infection, after periodontal or oral surgery, jaw surgery, **intermaxillary fixation**, handicapped patients.
2. **Adjunct** when brushing is painful or inadequate.
3. **After scaling** with cervical sensitivity: about **4 weeks**; sore gingiva after root planing.
4. Clear debris and mucus, lower bacteria, topical anesthesia.
5. Reduce acidity; inactivate odor-producing enzymes; **halitosis**.
6. Prevent or resolve **chronic gingivitis**. No role in existing periodontal disease: **supragingival only**, cannot penetrate thick plaque.
7. **Fluoride rinse:** orthodontic children, high caries risk, dry mouth, after radiotherapy."""),
        _sec("Types", """### Seven Types *(TOM p1012-1013)*

| Type | Points |
| :--- | :--- |
| **Essential oils** | Eucalyptus, methylsalicylate, orange, peppermint, spearmint; not over **0.2 percent**. **Listerine**, among the oldest: moderate plaque effect, poor retention. Ethyl alcohol not over 10 percent |
| **Phenols** | Hexylresorcinol, thymol: antibacterial, anodyne. Toxic, bad taste, sensitizing, costly, weak in organic matter |
| **Oxygenating** | Hydrogen peroxide, buffered sodium peroxyborate, peroxycarbonate: oxygen kills **anaerobes**; acute ulcerative gingivitis |
| **Bisbiguanides** | Chlorhexidine, alexidine, octenidine: cationic, fungicidal, bactericidal; damage the cell wall |
| **Triclosan** | Non-ionic; with **zinc**; less inflammation, shorter **aphthous ulcers**. With copolymer it stays longer: Colgate total plax with sodium fluoride |
| **Povidone iodine 1 percent** | No significant plaque effect; iodine absorbed, sensitivity: not for long use |
| **Sanguinarine** | From **bloodroot**; with zinc chloride; blocks sulfhydryl enzymes |"""),
        _sec("Brands and Agents", """### Table 47.3 *(TOM p1012)*

| Contents | Trade names |
| :--- | :--- |
| **0.2 percent chlorhexidine gluconate** | Clohex, Hexidine, Rexidin |
| **0.12 percent chlorhexidine, 2 percent sodium benzoate** | A.M-P.M. |
| **1 percent povidone iodine** | Betadine, Alphadine, Povidax |
| **0.15 percent benzydamine** | Tantum |
| **1.02 percent chloroxylenol, 0.12 percent menthol** | Dettolin |
| **Chamomilla, mint and anise oil, alcohol** | Kamillosan-N |
| **Thymol 0.06, eucalyptol 0.9, benzoic acid 0.15, menthol 0.04 percent** | Listerine |

### Table 47.4: Antiplaque Groups *(TOM p1013)*

| Group | Examples | Action | In use |
| :--- | :--- | :--- | :--- |
| **Antibiotics** | Penicillin, vancomycin, kanamycin, niddamycin, spiramycin | Antimicrobial | **No** |
| **Enzymes** | Protease, lipase, nuclease, dextranase, mutanase | Plaque removal | **No** |
| **Enzymes** | Glucose oxidase, amyloglucosidase | Antimicrobial | Toothpaste |
| **Bisbiguanide** | Chlorhexidine, alexidine, octenidine | Antimicrobial | Rinse, spray, gel, paste, gum, varnish |
| **Quaternary ammonium** | Cetylpyridinium, benzalkonium chloride | Antimicrobial | Rinse |
| **Phenol, essential oil** | Thymol, hexylresorcinol, eucalyptol, triclosan | Antimicrobial | Rinse, paste |
| **Natural** | Sanguinarine | Antimicrobial | Rinse, paste |
| **Fluorides** | Sodium, monofluorophosphate, stannous, amine | Antimicrobial | Rinse, paste |
| **Metal salts** | Tin, zinc, copper | Antimicrobial | Rinse, paste, gel |
| **Oxygenating** | Hydrogen peroxide, peroxyborate, peroxycarbonate | Antimicrobial, plaque removal | Rinse |
| **Detergent** | Sodium lauryl sulphate | Antimicrobial, plaque removal | Rinse |
| **Amine alcohol** | Octapinol, delmopinol | **Matrix inhibition** | **No** |"""),
        _sec("Alcohol", """### Four Concerns *(TOM p1013)*
1. **Toxic if swallowed.** Small children cannot spit; most have healthy gums anyway.
2. Suggested link with **oral and pharyngeal cancer** on frequent use.
3. **Softens composite** and hybrid resin.
4. Local irritation above 10 percent *(p1012)*.

Alcohol is a preservative and semiactive ingredient."""),
        _sec("Viva Pearls & Must-Draw", """* **Xerostomia:** choose an alcohol-free rinse *(extra)*."""),
    ], [
        _cmp("Listerine versus Chlorhexidine (TOM p1012, p1014)", "Point|Listerine|Chlorhexidine", "Group|Essential oil, phenol|Bisbiguanide", "Retention|Poor|High", "Plaque effect|Moderate|Best"),
        _cmp("Triclosan versus Povidone Iodine (TOM p1012-1013)", "Point|Triclosan|Povidone iodine", "Plaque|Moderate|None significant", "Problem|Little retention alone|Iodine absorption and allergy"),
    ], "Tooth with plaque above and below the gum; rinse drops reach only the upper part; beside it a table of seven types.", [
        "Four properties of a mouthwash?|Deodorant, antiseptic, analgesic and astringent [TOM p1012]", "Three indications in place of brushing?|Acute gingival infection, after surgery and intermaxillary fixation [TOM p1012]", "How long after scaling with sensitivity?|About 4 weeks [TOM p1012]", "Why no role in periodontitis?|They act only on supragingival plaque [TOM p1012]", "Active group in Listerine?|Essential oils and phenol [TOM p1012]", "Upper limit of essential oils?|0.2 percent [TOM p1012]", "Which rinse helps acute ulcerative gingivitis?|Oxygenating agents such as hydrogen peroxide [TOM p1012]", "How does hydrogen peroxide act?|Releases oxygen that kills anaerobes [TOM p1012]", "Triclosan is combined with what?|Zinc or a copolymer [TOM p1012-1013]", "Source of sanguinarine?|Bloodroot plant [TOM p1013]", "Problem of povidone iodine rinse?|Iodine absorption and sensitivity [TOM p1013]", "Effect of alcohol on composite?|Reduces its hardness [TOM p1013]", "Why not for small children?|They cannot spit it out [TOM p1013]", "Four indications for a fluoride rinse?|Orthodontics, high caries risk, dry mouth and radiotherapy [TOM p1012]", "Strength of benzydamine rinse?|0.15 percent [TOM p1012]", "Which antiplaque agent inhibits the matrix?|Delmopinol [TOM p1013]"]),

    _topic("chlorhexidine", "Chlorhexidine", _LONG, [
        "Best antiplaque agent because of substantivity (TOM p1014).",
        "Positive molecule binds negative microbial surface (TOM p1014).",
        "Low dose: leakage; high dose: coagulation (TOM p1014).",
        "Short, intermittent and long term indications (TOM p1014).",
        "Brown stain, taste change, calculus, soreness, parotitis (TOM p1014)."
    ], "Stop tea, coffee and red wine during the course, and avoid it with visible anterior composites (TOM p1014).", [
        _lq([("L", "Describe chlorhexidine: structure, mechanism of action, indications and adverse effects."), ("S", "(a) Substantivity; (b) Mechanism of action of chlorhexidine; (c) Adverse effects of chlorhexidine; (d) Indications of chlorhexidine."), ("B", "(1) Chemical nature; (2) Two strengths; (3) Cause of staining; (4) Drinks to avoid; (5) Denture stomatitis regimen.")],
            [("Substantivity", "the ability of drugs to adsorb onto and bind to soft and hard tissues", "TOM p1014")]),
        _sec("Nature and Action", """### Chemistry *(TOM p1014)*
A **chlorophenyl bisbiguanide** (printed bisguanide), used as **gluconate**, also acetate. Active on Gram positive and negative, aerobes, anaerobes, yeast, fungi. Strength **0.2 or 0.12 percent** *(p1012)*.

### Four Actions *(TOM p1014)*
1. **Adsorbed on oral surfaces**, released at bactericidal level for long: **substantivity**, first described in the 1970s.
2. **Antibacterial:** positive drug binds the negative cell; membrane disorganized. **Low concentration: contents leak. High: cytoplasm coagulates.**
3. **Blocks acidic groups** of salivary glycoprotein: less protein on the tooth.
4. **Penetrates the cell wall** in high concentration."""),
        _sec("Indications", """### Three Groups *(TOM p1014)*

| Term | Used for |
| :--- | :--- |
| **Short** | With brushing and prophylaxis; after surgery, root planing; **pre-extraction rinse** against bacteremia and aerosol; aphthous ulcers; denture stomatitis; **dry socket**; oral infection, ANUG |
| **Intermittent, short or medium** | Handicapped; medically compromised; high caries risk; orthodontic appliance; extreme prosthetic reconstruction; **implants** |
| **Long** | Agranulocytosis, leukemia, hemophilia, thrombocytopenia, kidney disease, allergies, marrow transplant, AIDS; cytotoxic drugs, radiation, immunosuppressive drugs; intermaxillary fixation; mental challenge, motor disability; geriatric |

* **Denture stomatitis:** soak denture in **0.2 percent overnight for 5 months**, with amphotericin B lozenges for 14 days.
* **Long use:** low concentration; prophylaxis every **6 months** for stains."""),
        _sec("Adverse Effects", """### Five Effects *(TOM p1014)*

| Effect | Why |
| :--- | :--- |
| **Bad and altered taste** | Surface proteins of taste buds denatured |
| **Brown stain** of teeth, tongue, mucosa, restorations | Dietary colors precipitated: avoid **tea, coffee, red wine** |
| **Supragingival calculus** | Rise in pH; effect on bacterial integrity |
| **Soreness, desquamation** | Mucin precipitated, lubrication lost |
| **Transient parotitis** | |

Severely restrict it where anterior composite or glass ionomer shows."""),
        _sec("Viva Pearls & Must-Draw", """* **Toothpaste:** rinse well and wait before chlorhexidine; its anionic detergent inactivates the cationic drug *(extra)*.
* **Nystatin** and chlorhexidine inactivate each other *(TOM p1001)*."""),
    ], [
        _cmp("Low versus High Concentration (TOM p1014)", "Point|Low|High", "Effect|Contents leak out|Cytoplasm coagulates", "Site|Membrane|Through the wall"),
        _cmp("Benefit versus Price (TOM p1014)", "Point|Benefit|Price", "Binding|Long action|Stains", "Proteins|Less pellicle|Taste change, soreness"),
    ], "Tooth and mucosa with plus signs bound and releasing over hours; bacterium with minus signs, leaking; brown stained teeth with a cup.", [
        "Chemical nature of chlorhexidine?|A chlorophenyl bisbiguanide [TOM p1014]", "Salt most used?|Gluconate [TOM p1014]", "What is substantivity?|Ability to adsorb and bind to soft and hard tissues [TOM p1014]", "Charge of chlorhexidine?|Positive [TOM p1014]", "Effect at low concentration?|Cell contents leak out [TOM p1014]", "Effect at high concentration?|Coagulation of cytoplasm [TOM p1014]", "Two strengths in the market?|0.2 and 0.12 percent [TOM p1012]", "Most noticeable side effect?|Brown staining of teeth [TOM p1014]", "Drinks to avoid?|Tea, coffee and red wine [TOM p1014]", "Why is taste altered?|Surface proteins of the taste buds are denatured [TOM p1014]", "Effect on calculus?|Encourages supragingival calculus [TOM p1014]", "Gland reaction reported?|Transient parotitis [TOM p1014]", "Denture stomatitis regimen?|Denture in 0.2 percent overnight for 5 months, amphotericin B lozenges for 14 days [TOM p1014]", "Why rinse before an extraction?|To reduce bacteremia and aerosol bacteria [TOM p1014]", "How are stains managed in long use?|Prophylaxis every 6 months [TOM p1014]"]),

    _topic("gum_paints", "Gum Paints", _SHORT, [
        "Antiseptic plus tanning agent (TOM p1014).",
        "Precipitate surface protein; do not enter the cell (TOM p1014).",
        "Soothing, cooling, astringent (TOM p1014).",
        "3 to 4 drops on the finger, massage 3 to 4 times a day (TOM p1015).",
        "For bleeding, spongy gums, stomatitis, ulcers, denture soreness (TOM p1015)."
    ], "A gum paint soothes; the calculus still has to come off (extra).", [
        _lq([("S", "(a) Gum paints (TB); (b) Astringents used on the gums."), ("L", "Describe gum paints: composition, action, indications and preparations."), ("B", "(1) Contents of gum paints; (2) Method of use; (3) Content of Zingisol; (4) Role of menthol and glycerine; (5) Four indications.")],
            [("Gum paints", "Gum paints or the gum astringents are the combination of antiseptics and tanning agents which precipitate proteins but do not penetrate cells thereby affecting only the superficial layer making it mechanically stronger and decreases exudation.", "TOM p1014")]),
        _sec("Contents and Role", """### What Each Does *(TOM p1014-1015)*

| Ingredient | Role |
| :--- | :--- |
| **Tannic acid** | **Astringent** |
| **Iodine, potassium iodide** | Germicidal, fungicidal, anesthetic, healing |
| **Menthol** | Cooling; local anesthetic |
| **Glycerine** | Healing of ulcers, anti-inflammatory |
| **Zinc sulfate 2 percent** | Controls bleeding |

Also choline salicylate, cetrimide, thymol, camphor, cinnamon oil, **alum** (hydrated potassium aluminum sulfate)."""),
        _sec("Indications and Method", """### Uses *(TOM p1015)*
Gingivitis with bleeding, spongy gums, stomatitis, glossitis, aphthous ulcers, denture soreness, painful gums.

**Method:** 3 to 4 drops on a finger, **massage 3 to 4 times a day**; or cotton applicator, several times."""),
        _sec("Preparations", """### Table 47.5 and Text *(TOM p1014-1015)*

| Contents | Trade name |
| :--- | :--- |
| **2 percent zinc sulfate** | Zingisol |
| **Tannic acid 66.27 percent, glycerin, thymol 0.033, potassium iodide 0.05, menthol 0.05, iodine 0.03 percent** | Sensoform |
| **Choline salicylate 8.7, cetalkonium chloride 0.01, ethyl alcohol 39 percent** | Gelora |
| **Choline salicylate 9, benzalkonium chloride 0.02 percent** | Zytee |
| **Iodine 1 g, potassium iodide 2 g, alum 1.5 g, tannic acid 0.5 g, thymol, camphor, menthol** | Toss gum paint |
| **Choline salicylate 8.7, lignocaine 2, benzalkonium chloride 0.01 percent** | Dentogel, Dologel |
| **Tannic acid 2, zinc chloride 1, cetrimide 0.1 percent** | Stolin |
| **Tannic acid 27, potassium iodide 0.05, iodine 0.03, thymol 0.333, menthol 0.05, glycerine 12 percent** | S.G Paint |

Others: Sensorok (zinc sulfate, massage 2 to 3 times daily), Gumex, Pyastringent, Payogum, Pyosan."""),
        _sec("Viva Pearls & Must-Draw", """* **Choline salicylate gels** are avoided in children with fever because of the salicylate *(extra)*."""),
    ], [
        _cmp("Gum Paint versus Mouthwash (TOM p1012, p1014-1015)", "Point|Gum paint|Mouthwash", "Applied|By finger to the gum|Rinsed", "Main action|Astringent|Antiseptic", "Reach|Superficial layer|Supragingival surfaces"),
        _cmp("Tannic Acid versus Choline Salicylate Preparations (TOM p1015)", "Point|Tannic acid|Choline salicylate", "Example|Stolin, Sensoform|Gelora, Zytee", "Effect|Astringent|Pain relief (extra)"),
    ], "Finger massaging the gum; beside it surface cells with a tanned layer and untouched deep cells.", [
        "What is a gum paint?|A combination of antiseptic and tanning agents [TOM p1014]", "How does it act?|Precipitates surface proteins without entering cells [TOM p1014]", "Three effects on application?|Soothing, cooling and astringent [TOM p1014]", "Astringent in gum paints?|Tannic acid [TOM p1015]", "Role of menthol?|Cooling and local anesthetic [TOM p1015]", "Role of glycerine?|Helps ulcers heal and is anti-inflammatory [TOM p1015]", "Content of Zingisol?|2 percent zinc sulfate [TOM p1014]", "Contents of Stolin gum paint?|Tannic acid 2, zinc chloride 1 and cetrimide 0.1 percent [TOM p1015]", "How is a gum paint applied?|3 to 4 drops massaged 3 to 4 times a day [TOM p1015]", "Four indications?|Bleeding gums, stomatitis, aphthous ulcers and denture soreness [TOM p1015]", "What is alum?|Hydrated potassium aluminum sulfate [TOM p1014]", "Which gel contains lignocaine?|Dentogel or Dologel [TOM p1015]", "Contents of Zytee?|Choline salicylate 9 and benzalkonium chloride 0.02 percent [TOM p1015]"]),
]
