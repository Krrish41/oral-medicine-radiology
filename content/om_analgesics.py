# -*- coding: utf-8 -*-
"""
TOM Reference Chapter 38 (Analgesic and Anti-inflammatory Drugs, PDF p950-958).
Every fact carries its PDF page. Doses are the book's own; doubtful ones are kept as printed and marked.
The chapter's multiple choice questions (p957-958) are not reproduced.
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
_BOOK = "### Likely Questions (The Textbook's Own Questions, TOM p958, Marked TB; Others Predicted)"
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
        "id": "om_m38_" + tid, "title": title, "badge": badge, "category": _CAT,
        "reading_time": f"{max(5, round(words / 90))} min read",
        "key_points": points, "clinical_pearl": pearl,
        "sections": [_sec(f"{i}. {s['title']}", s["content"]) for i, s in enumerate(sections, 1)],
        "comparisons": comparisons, "must_draw": must_draw, "viva_questions": _vq(*viva),
    }


_LONG, _SHORT = "15-Mark Essay Model", "Short Essay Model"

CHAPTERS = [

    _topic("classification", "Analgesics: Pain, Definition and Classification", _LONG, [
        "Analgesic: relieves pain without significantly altering consciousness (TOM p950).",
        "A delta: fast, acute pain; C fibers: slow, chronic pain (TOM p950).",
        "Three NSAID groups by COX: non-selective, preferential COX-2, selective COX-2 (TOM p950-951).",
        "Paracetamol, metamizol, nefopam: poor anti-inflammatory action (TOM p951).",
        "Treat the cause first; avoid polypharmacy (TOM p951)."
    ], "A tablet hides the toothache; opening the pulp ends it: identify and treat the cause (TOM p951).", [
        _lq([("S", "(a) Use of analgesics in dentistry (TB); (b) Classification of analgesics; (c) General principles of use of analgesics."), ("L", "Define analgesic. Classify analgesics and discuss the principles of their use in dentistry."), ("B", "(1) A delta and C fibers; (2) Four pain mediators; (3) Transmitters of the analgesic system; (4) Two selective COX-2 inhibitors; (5) Two indole derivatives.")],
            [("Analgesics", "Analgesics are the drugs that selectively relieve pain by acting in CNS or on peripheral pain mechanisms, without significantly altering consciousness.", "TOM p950"),
             ("Pain", "Pain is ill-defined, unpleasant sensation usually evoked by external or internal noxious stimulus.", "TOM p950")]),
        _sec("Pain Pathway", """### Receptors and Fibers *(TOM p950)*
* Pain is the commonest complaint in dentistry. Receptors are mainly **free nerve endings**, superficial and deep.
* After tissue injury chemical mediators cause pain: **bradykinin, prostaglandin (PG), prostacyclin (PGI2), thromboxane (TXA2), histamine, acetylcholine, proteolytic enzymes**.
* **A delta fibers:** fast, acute pain. **C fibers:** slow, chronic pain.
* Transmitters of the body's own analgesic system: **enkephalin and serotonin**."""),
        _sec("Classification", """### Non-opioid Analgesics *(TOM p950-951)*

| Group | Drugs |
| :--- | :--- |
| **A. Non-selective COX inhibitors (conventional NSAIDs)** | |
| Salicylates | Aspirin, calcium carbaspirin, choline salicylate |
| Propionic acid | Ibuprofen, naproxen, ketoprofen, flurbiprofen, oxaprozin |
| Anthranilic acid | Mephenamic acid |
| Aryl acetic acid | Diclofenac |
| Oxicam | Piroxicam, tenoxicam |
| Pyrrolo-pyrrole | Ketorolac |
| Indole | Indomethacin, sulindac, tolmetin, etodolac |
| Pyrazolone | Phenylbutazone, oxyphenbutazone |
| **B. Preferential COX-2 inhibitors** | Nimesulide, meloxicam, nabumetone |
| **C. Selective COX-2 inhibitors** | Celecoxib, rofecoxib, valdecoxib, etoricoxib |
| **D. Analgesic-antipyretics with poor anti-inflammatory action** | Para-aminophenol: paracetamol (acetaminophen). Pyrazolone: metamizol, propiphenazone. Benzoxazocine: nefopam |

**Opioid analgesics** are the other main family *(TOM p954)*."""),
        _sec("General Principles of Use", """### Five Rules *(TOM p951)*
1. **Treat the cause** of pain where possible.
2. **Psychological management:** relieve fatigue, anxiety and depression, which lower the pain threshold.
3. **Regular analgesia** for chronic pain.
4. Use **simple analgesics** first.
5. **Avoid polypharmacy**.

### Instructions with NSAIDs *(TOM p954)*
* Take with a **full glass of water** and **with food**.
* Caution with driving: drowsiness, dizziness.
* If pain does not subside in a few days, consult the dentist."""),
        _sec("Viva Pearls & Must-Draw", """* **Pain threshold** falls with fatigue, anxiety and depression *(TOM p951)*."""),
    ], [
        _cmp("A Delta versus C Fibers (TOM p950)", "Point|A delta|C", "Speed|Fast|Slow", "Pain|Acute|Chronic"),
        _cmp("NSAID versus Opioid (TOM p951, p954)", "Point|NSAID|Opioid", "Site|Mainly peripheral, COX|CNS receptors", "Fever|Lowered|Not an antipyretic group", "Danger|Gastric ulcer|Respiratory depression"),
    ], "Tree of analgesics: opioid and non-opioid; the non-opioid branch splits into four groups with one drug on each.", [
        "Define analgesic?|A drug that relieves pain centrally or peripherally without significantly altering consciousness [TOM p950]", "Main pain receptors?|Free nerve endings [TOM p950]", "Which fibers carry fast pain?|A delta fibers [TOM p950]", "Which fibers carry slow pain?|C fibers [TOM p950]", "Four chemical mediators of pain?|Bradykinin, prostaglandin, histamine and thromboxane [TOM p950]", "Two transmitters of the analgesic system?|Enkephalin and serotonin [TOM p950]", "Three preferential COX-2 inhibitors?|Nimesulide, meloxicam and nabumetone [TOM p950]", "Four selective COX-2 inhibitors?|Celecoxib, rofecoxib, valdecoxib and etoricoxib [TOM p951]", "Group of diclofenac?|Aryl acetic acid derivative [TOM p950]", "Group of ketorolac?|Pyrrolo-pyrrole derivative [TOM p950]", "Group of paracetamol?|Para-aminophenol derivative [TOM p951]", "First rule in using an analgesic?|Treat the cause of pain [TOM p951]", "What lowers the pain threshold?|Fatigue, anxiety and depression [TOM p951]", "How should NSAIDs be taken?|With food and a full glass of water [TOM p954]"]),

    _topic("nsaid_action", "NSAIDs: Mechanism, Actions and Adverse Effects", _LONG, [
        "Block cyclooxygenase, so less prostaglandin (TOM p951).",
        "COX-1 constitutive: vessels, stomach, kidney; COX-2 inducible at inflammation (TOM p951).",
        "Stop aspirin 4 to 5 days before surgery (FDA protocol) (TOM p951).",
        "Suspend COX inhibitors in week 12 of pregnancy, as printed (TOM p951).",
        "Risks: ulcer, bleeding, kidney, asthma, blood pressure (TOM p951)."
    ], "COX-1 guards the stomach; COX-2 makes the pain. Trouble begins when a drug hits both (TOM p951).", [
        _lq([("L", "Describe the mechanism of action, pharmacological actions and adverse effects of NSAIDs."), ("S", "(a) NSAID (TB); (b) COX-1 versus COX-2; (c) NSAIDs and bleeding; (d) NSAIDs in pregnancy."), ("B", "(1) Arachidonic acid; (2) Ductus arteriosus; (3) Dysmenorrhea; (4) Aspirin-induced asthma; (5) Paracetamol and blood pressure.")]),
        _sec("Mechanism", """### Cyclooxygenase *(TOM p951)*
Arachidonic acid is changed to prostaglandin by **cyclooxygenase (COX)**.

| Form | Where | Role |
| :--- | :--- | :--- |
| **COX-1** | Constitutive: blood vessels, stomach, kidney | Physiological, as mucus secretion |
| **COX-2** | **Induced** at the site of inflammation by cytokines | Inflammation and pain |

Prostaglandins give the erythema, edema and fever of inflammation. They cause pain directly, by **sensitizing pain receptors**, or with bradykinin and histamine from damaged tissue. NSAIDs block COX-1 and COX-2. **Nabumetone, nimesulide and meloxicam** have a greater affinity for COX-2."""),
        _sec("Actions", """### Useful Actions *(TOM p951)*

| Action | How | Use |
| :--- | :--- | :--- |
| **Analgesic** | Blocks the pain sensitization set up by bradykinin, tumor necrosis factor alpha and interleukins; does not affect tenderness from direct prostaglandin | Dental caries, post-extraction pain |
| **Antipyretic** | Pyrogens induce prostaglandin; the drug blocks this | Fever |
| **Anti-inflammatory** | Less prostaglandin at the injury; potency follows COX inhibition, except **nimesulide**: potent anti-inflammatory, weak COX inhibitor | Inflammation |
| **Dysmenorrhea** | Prostaglandin causes uncoordinated contraction and uterine ischemia | Relief in about **70 percent**; also headache, muscle ache, nausea |
| **Closure of ductus arteriosus** | PGE2 and PGI2 keep it open | Small dose of indomethacin or aspirin after birth |
| **Antiplatelet** | Blocks TXA2; acetylates platelet COX in the portal circulation | |"""),
        _sec("Adverse Effects", """### System by System *(TOM p951)*

| System | Effect |
| :--- | :--- |
| **Stomach** | Loss of COX-1 protection: less mucus and bicarbonate, back diffusion of hydrogen ions, irritation and ulcer. Not with paracetamol or selective COX-2 drugs |
| **Kidney** | Less renal blood flow; sodium and water retention; worse in heart failure, hypovolemia, cirrhosis |
| **Blood pressure** | Hypertension; over **500 mg a day of paracetamol** also linked |
| **Bleeding** | Platelet aggregation falls |
| **Allergy** | Aspirin asthma, angioneurotic swelling, urticaria, rhinitis. Asthma: constrictors (PGD2, TXA2, LT) outweigh dilators (PGE2, PGI2) |
| **Pregnancy** | Premature closure of the ductus: indomethacin and aspirin contraindicated; suspend COX inhibitors in **week 12** (as printed) |

### Stopping before Surgery: FDA Protocol *(TOM p951)*

| Drug | Days before |
| :--- | :--- |
| **Aspirin** | **4 to 5** |
| Once a day NSAID | 3 to 4 |
| 2 to 3 times a day | 2 to 3 |
| 4 to 6 times a day | 1 to 2 |

(The aspirin section of the same chapter says **1 week** before extraction *(TOM p953)*.)"""),
        _sec("Viva Pearls & Must-Draw", """* **The more often a drug is taken, the shorter it lasts, the later it can be stopped** *(TOM p951)*."""),
    ], [
        _cmp("COX-1 versus COX-2 (TOM p951)", "Point|COX-1|COX-2", "Presence|Always|Induced", "Site|Stomach, vessels, kidney|Inflamed tissue", "If blocked|Ulcer, bleeding|Relief of pain"),
        _cmp("Prostaglandins That Open and Close the Airway (TOM p951)", "Effect|Mediator", "Constrict|PGD2, TXA2, leukotriene", "Dilate|PGE2, PGI2"),
    ], "Arachidonic acid at the top; COX-1 to the left (stomach, kidney, platelet), COX-2 to the right (pain, fever, swelling); NSAID as a bar across both.", [
        "Enzyme blocked by NSAIDs?|Cyclooxygenase [TOM p951]", "Substrate of COX?|Arachidonic acid [TOM p951]", "Where is COX-1 found?|Blood vessels, stomach and kidney [TOM p951]", "What induces COX-2?|Cytokines and other inflammatory mediators [TOM p951]", "How do prostaglandins cause pain?|Directly and by sensitizing pain receptors [TOM p951]", "How do NSAIDs lower fever?|They block the prostaglandin induced by pyrogens [TOM p951]", "Potent anti-inflammatory but weak COX inhibitor?|Nimesulide [TOM p951]", "Relief rate in dysmenorrhea?|About 70 percent [TOM p951]", "Drug to close a patent ductus?|Small dose of indomethacin or aspirin [TOM p951]", "Why are they avoided in pregnancy?|Premature closure of the ductus arteriosus [TOM p951]", "Aspirin is stopped how long before surgery by the FDA protocol?|4 to 5 days [TOM p951]", "A drug taken 4 to 6 times a day is stopped when?|1 to 2 days before [TOM p951]", "Why do ulcers form?|Loss of COX-1 dependent mucus and bicarbonate [TOM p951]", "Two analgesic groups that spare the stomach?|Paracetamol and selective COX-2 inhibitors [TOM p951]", "Renal effect?|Less renal blood flow with sodium and water retention [TOM p951]", "Cause of aspirin asthma?|Constrictor prostaglandins outweigh the dilators [TOM p951]"]),

    _topic("aspirin", "Aspirin and Salicylates", _LONG, [
        "Acetylsalicylic acid, Bayer 1899, from the willow (TOM p951).",
        "Acetylates COX: irreversible (TOM p952).",
        "Analgesic 0.3 to 0.6 g; anti-inflammatory 3 to 5 g a day; antiplatelet 60 to 100 mg a day (TOM p952).",
        "Reye's syndrome: not below 12 with influenza or chickenpox (TOM p952).",
        "Stop 1 week before extraction (TOM p953)."
    ], "Dose decides the effect: milligrams for platelets, half a gram for pain, grams for joints (TOM p952).", [
        _lq([("L", "Discuss aspirin: mechanism, uses, dose, adverse effects and contraindications."), ("S", "(a) Reye's syndrome; (b) Salicylism; (c) Acute salicylate poisoning; (d) Drug interactions of aspirin."), ("B", "(1) Antiplatelet dose; (2) Aspirin before extraction; (3) Fatal dose; (4) Half-life of aspirin; (5) Why vitamin K in aspirin bleeding.")],
            [("Aspirin", "Aspirin is acetylsalicylic acid.", "TOM p951")]),
        _sec("Origin and Mechanism", """### Source *(TOM p951)*
Developed by **Bayer in 1899**. Named after *Salix*, Latin for the willow tree. Rapidly deacetylated in the body while it acetylates other molecules, such as platelet COX.

### Mechanism *(TOM p952)*
* Acts centrally, but mainly **peripherally**. **Low dose:** analgesic and antipyretic. **High dose:** anti-inflammatory.
* **Irreversibly acetylates the active site of COX:** less PG and TXA2; blocks peripheral pain impulses, and acts on thalamus and hypothalamus.
* Bradykinin and histamine from damaged tissue (**pulpitis**) are opposed: anti-inflammatory action."""),
        _sec("Actions and Doses", """### Dose by Effect *(TOM p952)*

| Effect | Mechanism | Dose |
| :--- | :--- | :--- |
| **Analgesic** | Less PGE2 at nerve endings | **0.3 to 0.6 g**, 6 to 8 hourly |
| **Anti-inflammatory, antirheumatic** | Less vasodilation and permeability; lysosomes not released, cartilage spared | **3 to 5 g a day** |
| **Antipyretic** | Less PGE in the hypothalamus; profuse sweating | |
| **Antiplatelet** | Acetylates platelet COX, less thromboxane; the platelet has no nucleus, so the loss is permanent | **60 to 100 mg a day** |

(The page says both "nucleated" and "non-nucleated" platelets; platelets have no nucleus, extra.)

### Uses *(TOM p952)*

| Use | Dose or note |
| :--- | :--- |
| Headache, backache, myalgia, joint pain, **toothache**, neuralgia | 0.3 to 0.6 g, 6 to 8 hourly |
| Fever | Any kind |
| **Acute rheumatic fever** | First drug: 4 to 6 g or 75 to 100 mg/kg/day; relief in 1 to 3 days; then 50 mg/kg/day for 2 to 3 weeks; withdraw over 2 weeks |
| **Rheumatoid arthritis** | 3 to 6 g a day |
| Osteoarthritis | Symptomatic only |
| **After myocardial infarction** | 100 to 300 mg a day for 12 weeks; fewer reinfarctions and transient ischemic attacks |
| Patent ductus arteriosus | Closes within hours |"""),
        _sec("Adverse Effects", """### List *(TOM p952)*

| Effect | Details |
| :--- | :--- |
| **Peptic ulcer** | Less protective mucus. Treat with **misoprostol** (PG analog) |
| **Asthma** | Imbalance of PGD2, TXA2 and PGE2, PGI2 |
| **Hemorrhage** | Vitamin K |
| **Salicylism** (3 to 5 g a day) | Headache, dizziness, **tinnitus**, confusion, vertigo, reversible loss of hearing and vision, sweating, palpitation, hyperventilation |
| **Reye's syndrome** | Children **below 12** with **influenza or chickenpox**: vomiting, lethargy, delirium, coma, death or irreversible brain damage. Prohibited in children in India |

### Acute Poisoning *(TOM p952)*
* Suicidal dose **10 to 30 g** in adults; fatal in children **4 mL** (as printed). Toxic above **50 mg/dL** serum.
* **Features:** vomiting, dehydration, electrolyte imbalance, acidotic breathing, abdominal pain, anorexia; then skin eruption, hyperpyrexia, restlessness, vertigo, tremor, hallucination, convulsion, coma; death by respiratory failure and cardiovascular collapse. Severe hypoglycemia in children.
* **Treatment:** gastric lavage; activated charcoal; IV fluid; **bicarbonate** for alkaline diuresis; IV **glucose** for ketosis and hypoglycemia; blood or **vitamin K** for hemorrhage."""),
        _sec("Contraindications, Kinetics and Interactions", """### Contraindications *(TOM p952-953)*

| Condition | Reason |
| :--- | :--- |
| Peptic ulcer, bleeding tendency | Bleeding |
| Pregnancy | Early closure of the ductus, delayed and prolonged labor, more postpartum bleeding, low birth weight |
| Nursing mother | Not prescribed |
| **G6PD deficiency** | Hemolysis |
| **Before extraction or major surgery** | Stop **1 week** before |
| Chronic liver disease | Hepatic necrosis |
| Diabetes | Hypoglycemic action |
| Hepatic damage, vitamin K deficiency, **hemophilia** | Hypoprothrombinemia |
| Chickenpox, influenza in children | Reye's syndrome |

### Kinetics *(TOM p953)*
From stomach and small intestine; **80 percent** protein bound. Half-life: **15 to 20 minutes** at therapeutic dose, **8 to 12 hours** at anti-inflammatory dose, **30 hours** in poisoning.

### Interactions *(TOM p953)*

| Direction | Drugs |
| :--- | :--- |
| Aspirin **increases** toxicity of | Oral anticoagulants, heparin, naproxen, oral antidiabetics, phenytoin, thiopental, indomethacin, valproic acid, methotrexate; antiplatelets, insulin, sulfonylureas |
| Aspirin **decreases** | Probenecid, sulfinpyrazone, beta blockers |
| **Increase aspirin** | Ascorbic acid, ammonium chloride; furosemide (less excretion) |
| **Decrease aspirin** | Sodium bicarbonate, phenobarbital, antacid, activated charcoal |
| **More GI bleeding** | Steroids, alcohol, indomethacin, pyrazolones |

**Trade names** *(TOM p953, p956)*: Aspirin 350 mg; Ecosprin 75, 150, 325 mg; Disprin (35 mg as printed); Loprin 75 mg; Anacin, Colsprin, Biospirin."""),
        _sec("Viva Pearls & Must-Draw", """* **The summary chart lists gout as a contraindication** *(TOM p956)*."""),
    ], [
        _cmp("Three Doses of Aspirin (TOM p952)", "Aim|Dose", "Platelets|60 to 100 mg a day", "Pain and fever|0.3 to 0.6 g, 6 to 8 hourly", "Inflammation|3 to 5 g a day"),
        _cmp("Aspirin versus Paracetamol (TOM p952, p954)", "Point|Aspirin|Paracetamol", "Anti-inflammatory|Yes, high dose|No", "Stomach|Ulcer|Safe", "Clotting|Disturbed|Not affected", "Overdose hits|Acid-base, brain|Liver"),
    ], "Ladder of doses: 60 mg platelet, 0.6 g tooth, 5 g joint; beside it a crossed-out child with chickenpox.", [
        "Chemical name of aspirin?|Acetylsalicylic acid [TOM p951]", "Who developed it, and when?|Bayer in 1899 [TOM p951]", "Action on COX?|Irreversible acetylation of the active site [TOM p952]", "Analgesic dose?|0.3 to 0.6 g, 6 to 8 hourly [TOM p952]", "Anti-inflammatory dose?|3 to 5 g a day [TOM p952]", "Antiplatelet dose?|60 to 100 mg a day [TOM p952]", "Dose after myocardial infarction?|100 to 300 mg a day for 12 weeks [TOM p952]", "What is salicylism?|Headache, tinnitus, vertigo, confusion and hearing loss from large doses [TOM p952]", "What is Reye's syndrome?|Brain damage and coma in a child given aspirin during influenza or chickenpox [TOM p952]", "Suicidal dose in adults?|10 to 30 g [TOM p952]", "Toxic serum level?|More than 50 mg/dL [TOM p952]", "Why bicarbonate in poisoning?|For alkaline diuresis [TOM p952]", "Drug to heal aspirin ulcers?|Misoprostol [TOM p952]", "When is aspirin stopped before extraction in this section?|1 week before [TOM p953]", "Danger in G6PD deficiency?|Hemolysis [TOM p953]", "Half-life at therapeutic dose?|15 to 20 minutes [TOM p953]", "Half-life in poisoning?|30 hours [TOM p953]", "Two drugs whose toxicity it raises?|Oral anticoagulants and methotrexate [TOM p953]"]),

    _topic("other_nsaids", "Ibuprofen, Diclofenac, Ketorolac and Other NSAIDs", _LONG, [
        "Ibuprofen 400 mg three times daily; child 5 to 10 mg/kg, maximum 40 mg/kg a day (TOM p953).",
        "Diclofenac 100 to 200 mg a day in divided doses; half-life 2 hours (TOM p953).",
        "Piroxicam: half-life 2 days, so once a day (TOM p953).",
        "Ketorolac: for acute dental pain, not over 5 days (TOM p954, p956).",
        "Nimesulide 100 mg twice daily; watch the liver (TOM p954)."
    ], "Long half-life, few doses; short half-life, many: piroxicam once, ibuprofen three times (TOM p953).", [
        _lq([("L", "Describe the NSAIDs commonly used in dentistry with dose, uses, adverse effects and contraindications."), ("S", "(a) Ibuprofen; (b) Diclofenac; (c) Ketorolac; (d) Nimesulide; (e) Fixed combinations of analgesics."), ("B", "(1) Dose of ibuprofen; (2) Half-life of piroxicam; (3) Limit of ketorolac therapy; (4) Dose of etoricoxib; (5) Serratiopeptidase.")]),
        _sec("Propionic and Anthranilic Acid Drugs", """### Ibuprofen *(TOM p953)*
* Analgesic, antipyretic, anti-inflammatory: rheumatoid and osteoarthritis, ankylosing spondylitis, **dental inflammation**, musculoskeletal disorders.
* **Dose: 400 mg three times daily**; chart 200 to 600 mg *(TOM p956)*. **Child: 5 to 10 mg/kg every 6 to 8 hours, maximum 40 mg/kg a day.**
* Fewer adverse effects than aspirin: gastric discomfort, nausea, vomiting, headache, dizziness, blurred vision, tinnitus, depression; precipitates aspirin-induced asthma. **Avoid** in pregnancy, lactation, peptic ulcer.
* 99 percent protein bound; half-life 2 hours; crosses the blood-brain barrier and placenta. Aggravates aspirin and antiplatelet drugs; weakens diuretics, beta blockers, thiazides. (Brufen 200, 400, 600, 800 mg; Ibugesic 100 mg/5 mL.)

### Others *(TOM p953)*

| Drug | Points | Dose |
| :--- | :--- | :--- |
| **Naproxen** | Half-life 12 to 15 hours; Naprosyn, Xenobid | 250 mg twice daily after food |
| **Flurbiprofen** | Suppresses PGE2 and PGF2 alpha; inhibits leukocyte migration; 99 percent bound; eye inflammation; Arflur, Flurofen, Ocuflur | 0.03 percent eye drop, 1 drop 6 hourly; tablets 50, 100 mg |
| **Ketoprofen** | Ostofen *(TOM p956)* | 50 mg twice daily |
| **Mephenamic acid** | Muscle, joint, soft tissue pain; very effective in dysmenorrhea; slow absorption; half-life 2 to 4 hours; Meftal, Ponstan, Medol | **500 mg three times daily**; child analgesic 10 to 25 mg/kg/day in 6 hourly doses, antipyretic 3 mg/kg 6 hourly |

**Mephenamic acid, adverse effects:** diarrhea, dizziness, rash, hemolytic anemia, agranulocytosis, thrombocytopenic purpura, megaloblastic anemia. Avoid in GI ulcer, renal impairment, seizures."""),
        _sec("Acetic Acid, Oxicam and Pyrrolo-pyrrole Drugs", """### Compare *(TOM p953-954, p956)*

| Point | Diclofenac | Piroxicam | Ketorolac | Indomethacin (chart) |
| :--- | :--- | :--- | :--- | :--- |
| **Half-life** | 2 hours | **2 days** | 5 to 7 hours | |
| **Use** | Arthritis, bursitis, post-traumatic and postoperative inflammation, ankylosing spondylitis | Arthritis, ankylosing spondylitis, **postextraction pain, pulpitis** | Postoperative, **dental**, acute musculoskeletal pain, bony metastasis, migraine | Dental pain, arthritis, ankylosing spondylitis |
| **Dose** | 100 to 200 mg "BID or TDS" (as printed); chart **100 to 150 mg daily in 2 to 3 doses**; child 2 to 3 mg/kg/day | 20 mg twice daily for 2 days, then once daily | **10 to 20 mg 6 hourly**; 15 to 30 mg IM or IV every 4 to 6 hours. Chart: 20 mg then 10 mg 4 to 6 hourly; 30 to 60 mg IM then 10 to 30 mg | 25 to 50 mg, 2 to 4 times a day; neonate 0.2 mg/kg |
| **Adverse** | Epigastric pain, nausea, headache, dizziness, rash; rarely kidney damage | Heartburn, nausea, anorexia | Nausea, pain, ulceration, loose stools, drowsiness, injection site pain | Gastric irritation, diarrhea, asthma |
| **Avoid** | Peptic ulcer, pregnancy, lactation, asthma | Pregnancy, lactation, child below 6, asthma | Nasal polyp syndrome, peptic ulcer, coagulation disorder, angioedema | Epilepsy, kidney disease, pregnancy, psychiatric cases |
| **Trade** | Voveran, Diclomax | Pirox, Dolonex | Ketorol, Toralac, Ketanov | Indocap, Indoflam |

**Tenoxicam:** 20 mg once daily *(TOM p953)*. **Ketorolac: not more than 5 consecutive days** *(TOM p956)*."""),
        _sec("COX-2 Drugs and Combinations", """### Nimesulide and Etoricoxib *(TOM p954)*
* **Nimesulide:** weak on PG synthesis, selective for COX-2, inhibits **histamine release**. Postoperative dental pain, dysmenorrhea, ear and throat inflammation. **100 mg twice daily**; child 5 mg/kg/day. 99 percent bound; half-life 2 to 5 hours. Nausea, loose motions, rash, pruritus, dizziness, **hepatic failure**. Avoid in peptic ulcer, liver impairment, pregnancy *(TOM p956)*. It is also on the banned list for liver damage *(TOM p960)*.
* **Etoricoxib: 60 to 120 mg once daily.**

### Fixed Combinations *(TOM p957)*

| Combination | Dose | Use | Avoid |
| :--- | :--- | :--- | :--- |
| **Paracetamol + ibuprofen** | 325 to 500 mg + 400 mg; child 125 + 100 mg; three times daily | Chronic pain, dental inflammation | Active ulcer, recent GI bleeding |
| **Aceclofenac + paracetamol** | 100 + 500 mg | Inhibits PGE2, **stimulates GAG** synthesis | Hypersensitivity, pregnancy, ulcer |
| **Paracetamol + nimesulide** | 500 + 100 mg | Mild to moderate pain, fever | Same |
| **Aceclofenac + paracetamol + serratiopeptidase** | 100 + 325 + 15 mg | Inflammation, pain, **edema** | Blood coagulation disorders |

Adverse effects: nausea, vomiting, headache, vertigo, tinnitus; rash and vision disturbance with ibuprofen; rash and diarrhea with serratiopeptidase."""),
        _sec("Viva Pearls & Must-Draw", """* **For swelling after a third molar** the combination with serratiopeptidase is aimed at edema *(TOM p957; the third molar example is added here)*."""),
    ], [
        _cmp("Ibuprofen versus Diclofenac (TOM p953)", "Point|Ibuprofen|Diclofenac", "Dose|400 mg three times daily|100 to 150 mg a day, divided", "Half-life|2 hours|2 hours", "Group|Propionic acid|Aryl acetic acid"),
        _cmp("Ketorolac versus Nimesulide (TOM p954)", "Point|Ketorolac|Nimesulide", "Injection|Yes|No, tablet", "Warning|5 days at most|Liver", "COX|Non-selective|COX-2 preferential"),
    ], "Bar chart of half-lives: ibuprofen and diclofenac 2 h, nimesulide 2 to 5, ketorolac 5 to 7, naproxen 12 to 15, piroxicam 48.", [
        "Adult dose of ibuprofen?|400 mg three times daily [TOM p953]", "Child dose of ibuprofen?|5 to 10 mg/kg every 6 to 8 hours, maximum 40 mg/kg a day [TOM p953]", "Dose of naproxen?|250 mg twice daily after food [TOM p953]", "Half-life of piroxicam?|2 days [TOM p953]", "Dose of piroxicam?|20 mg twice daily for 2 days, then once daily [TOM p953]", "Dose of mephenamic acid?|500 mg three times daily [TOM p953]", "Best known use of mephenamic acid?|Dysmenorrhea [TOM p953]", "Blood effects of mephenamic acid?|Hemolytic anemia, agranulocytosis and thrombocytopenic purpura [TOM p953]", "Oral dose of ketorolac?|10 to 20 mg 6 hourly [TOM p954]", "Longest course of ketorolac?|5 consecutive days [TOM p956]", "Dose of nimesulide?|100 mg twice daily [TOM p954]", "Serious effect of nimesulide?|Hepatic failure [TOM p954]", "Extra action of nimesulide?|Inhibits histamine release [TOM p954]", "Dose of etoricoxib?|60 to 120 mg once daily [TOM p954]", "Strength of paracetamol with ibuprofen?|325 to 500 mg with 400 mg [TOM p957]", "When is serratiopeptidase avoided?|Blood coagulation disorders [TOM p957]", "NSAID eye drop?|Flurbiprofen 0.03 percent [TOM p953]"]),

    _topic("paracetamol", "Paracetamol (Acetaminophen)", _SHORT, [
        "Analgesic and antipyretic, not anti-inflammatory (TOM p954).",
        "Acts on brain COX, where peroxide is absent (TOM p954).",
        "0.5 to 1 g, 6 hourly or three times daily; at most 5 doses a day (TOM p954).",
        "Child 10 to 15 mg/kg every 4 to 6 hours (TOM p954).",
        "Overdose: centrilobular liver necrosis after 12 to 18 hours (TOM p954)."
    ], "The drug to choose when aspirin is contraindicated; the organ to guard is the liver (TOM p954).", [
        _lq([("S", "(a) Paracetamol; (b) Paracetamol poisoning; (c) Why paracetamol is not anti-inflammatory."), ("L", "Discuss paracetamol: action, dose, uses and toxicity."), ("B", "(1) Parent drug of paracetamol; (2) Child dose; (3) Maximum doses a day; (4) Effect on clotting; (5) First-line drug in osteoarthritis.")]),
        _sec("Action", """### Why It Differs *(TOM p954)*
* **Deethylated active metabolite of phenacetin.**
* Analgesic and antipyretic; **no anti-inflammatory action**. It cannot inhibit COX in the presence of **peroxide**, made at the inflamed site. Peroxide is absent in the **brain**, so it acts there.
* **No effect on blood clotting**; no gastric mucosal damage *(TOM p951)*."""),
        _sec("Use and Dose", """### Uses *(TOM p954)*
Headache, musculoskeletal pain, dysmenorrhea; **first choice in osteoarthritis**; patients in whom **aspirin is contraindicated**.

### Dose *(TOM p954, p956)*

| Patient | Dose |
| :--- | :--- |
| **Adult** | **0.5 to 1 g** 6 hourly or three times daily; not over **5 doses a day** |
| **Child** | **10 to 15 mg/kg** every 4 to 6 hours |
| Infant | 50 mg |
| 1 to 3 years | 60 to 80 mg |
| 4 to 8 years | 240 to 320 mg |
| 9 to 12 years | 300 to 600 mg |

Half-life 2 hours; well absorbed orally. Trade names: Crocin, Calpol, Metacin, Pacimol, Febrinil (300 mg/2 mL injection)."""),
        _sec("Toxicity", """### Adverse Effects *(TOM p954, p956)*
Safer than others: nausea, rash, leukopenia; **liver damage on prolonged use**. No absolute contraindication; special precaution in hepatic and renal failure.

### Acute Poisoning *(TOM p954)*
1. **Early:** nausea, vomiting, abdominal pain.
2. **After 12 to 18 hours:** **centrilobular hepatic necrosis**, renal tubular necrosis, hyperglycemia (as printed), coma.
3. **Treatment:** induce vomiting or gastric lavage; activated charcoal. (The antidote N-acetylcysteine appears only as an option in the chapter's MCQ *(TOM p958)*.)"""),
        _sec("Viva Pearls & Must-Draw", """* **Over 500 mg a day** has been linked with hypertension *(TOM p951)*."""),
    ], [
        _cmp("Paracetamol versus Ibuprofen (TOM p953-954)", "Point|Paracetamol|Ibuprofen", "Anti-inflammatory|No|Yes", "Peptic ulcer|Can be used|Avoid", "Child dose|10 to 15 mg/kg|5 to 10 mg/kg"),
        _cmp("Brain versus Inflamed Tissue (TOM p954)", "Site|Peroxide|Paracetamol", "Brain|Absent|Works", "Inflamed tissue|Present|Fails"),
    ], "Brain with paracetamol acting and inflamed gum with peroxide blocking it; liver with a dark center for overdose.", [
        "Parent compound of paracetamol?|Phenacetin [TOM p954]", "Which action is missing?|Anti-inflammatory [TOM p954]", "Why does it fail in inflamed tissue?|Peroxide there stops it from inhibiting COX [TOM p954]", "Where does it act best?|On COX in the brain [TOM p954]", "Adult dose?|0.5 to 1 g 6 hourly or three times daily [TOM p954]", "Child dose?|10 to 15 mg/kg every 4 to 6 hours [TOM p954]", "Maximum number of doses a day?|Five [TOM p954]", "Effect on clotting?|None [TOM p954]", "First-choice use?|Osteoarthritis [TOM p954]", "Liver lesion in poisoning?|Centrilobular necrosis [TOM p954]", "When does it appear?|After 12 to 18 hours [TOM p954]", "Treatment of poisoning in the text?|Induce vomiting or lavage, then activated charcoal [TOM p954]", "Half-life?|2 hours [TOM p954]"]),

    _topic("opioids", "Opioid Analgesics", _LONG, [
        "Opium: resin of the poppy capsule; two alkaloid groups (TOM p954).",
        "Raise the pain threshold and change the reaction to pain (TOM p954).",
        "Pinpoint pupils and slow breathing: overdose (TOM p954-955).",
        "Avoid in head injury, asthma, respiratory insufficiency, shock (TOM p955).",
        "In dentistry: severe postoperative pain not relieved by NSAIDs (TOM p955)."
    ], "Pinpoint pupils in a drowsy patient: count the breaths before anything else (TOM p955).", [
        _lq([("S", "(a) Opioid analgesic (TB); (b) Contraindications of opioids; (c) Pharmacological actions of morphine."), ("L", "Describe opioid analgesics: actions, adverse effects, contraindications and uses, with their place in dentistry."), ("B", "(1) Opium; (2) Miosis; (3) CTZ; (4) Opioids in head injury; (5) Neuroleptanalgesia.")],
            [("Opium", "The dark brown, resinous material obtained from poppy capsule is called 'Opium'.", "TOM p954")]),
        _sec("Source", """### Alkaloids *(TOM p954)*
**Phenanthrene** and **benzoisoquinoline** derivatives. Also called **narcotics**, from the Greek word for **stupor**. They bind receptors in the central nervous system and alter the perception of, and response to, pain."""),
        _sec("Pharmacological Actions", """### System by System *(TOM p954)*

| System | Action |
| :--- | :--- |
| **Analgesia** | Severe pain, as visceral pain and trauma. Raise the threshold by inhibiting release of excitatory transmitters from primary afferents; alter the emotional reaction; produce sleep |
| **CNS** | Depressant and stimulant at different sites. **Euphoria** in pain, **dysphoria** without pain; sleep in larger dose |
| **Respiration** | Depressed: medullary center less sensitive to CO2; rate and tidal volume fall |
| **Pupil** | **Miosis**, pinpoint |
| **CTZ** | Nausea and vomiting, especially on a full stomach |
| **Cough** | Center depressed |
| **Endocrine** | Sex hormones and corticosteroids lowered in the short term; morphine releases **ADH**, less urine |
| **Gut** | More tone and segmentation, less propulsion, spasm of sphincters; less HCl and intestinal secretion; more water absorbed: **constipation** |
| **Biliary tract** | Pressure rises: colic |
| **Circulation** | Vasodilation (less vessel tone, histamine release, vasomotor depression); hypotension at toxic dose; relieves dyspnea of **left ventricular failure** |"""),
        _sec("Kinetics and Adverse Effects", """### Kinetics *(TOM p955)*
* Said to be absorbed well by mouth, then slow and incomplete from the gut (both printed); also from lungs, nose and oral mucosa; quick after subcutaneous injection.
* Partly protein bound; reach the **fetus**. Conjugated with **glucuronic acid** in the liver; excreted in urine within **24 hours**.

### Adverse Effects *(TOM p955)*
Constipation; **respiratory depression** (dose related); nausea and vomiting; miosis; urinary retention; anxiety, restlessness; postural hypotension, bradycardia, syncope; biliary colic; **apnea of the newborn** when given in labor; **addiction**, in proportion to strength (little risk with dental use); rash, urticaria; tremor, delirium, sedation, mental clouding."""),
        _sec("Precautions and Uses", """### Avoid or Take Care *(TOM p955)*

| Patient | Why |
| :--- | :--- |
| **Infants, elderly** | Respiratory depression |
| **Head injury** | Less ventilation, vasodilation, raised **intracranial pressure** |
| **Respiratory insufficiency** | Sudden death |
| **Bronchial asthma** | Morphine releases histamine |
| **Hypotension, hypovolemia** | Blood pressure falls |

### Uses *(TOM p955)*
Severe pain (traumatic, visceral, ischemic, postoperative, burns, cancer); preanesthetic (morphine, pethidine); balanced anesthesia and **neuroleptanalgesia** (morphine, pethidine, fentanyl); anxiety in myocardial infarction and internal bleeding; **acute left ventricular failure**; dry cough (**codeine**); diarrhea (codeine).

**In dentistry:** severe postoperative pain unresponsive to anti-inflammatory analgesics."""),
        _sec("Viva Pearls & Must-Draw", """* **They relieve the symptom, never the cause** *(TOM p955)*."""),
    ], [
        _cmp("Opioid versus NSAID in Dental Pain (TOM p951, p955)", "Point|Opioid|NSAID", "Pain|Severe, after NSAID failure|Mild to moderate", "Addiction|Possible|No", "Bowel|Constipation|Ulcer"),
        _cmp("Euphoria versus Dysphoria (TOM p954)", "State|Effect of opioid", "In pain|Euphoria", "Without pain|Dysphoria"),
    ], "Body outline with labels: pinpoint pupil, slow breathing, vomiting center, spasm of bile duct, sluggish bowel, full bladder.", [
        "What is opium?|Dark brown resin from the poppy capsule [TOM p954]", "Two groups of its alkaloids?|Phenanthrene and benzoisoquinoline derivatives [TOM p954]", "Meaning of narcotic?|From the Greek word for stupor [TOM p954]", "Where do opioids bind?|Receptors in the central nervous system [TOM p954]", "Effect on the pupil?|Miosis, pinpoint pupils [TOM p954]", "Why do they depress breathing?|The medullary center becomes less sensitive to carbon dioxide [TOM p954]", "Why do they cause vomiting?|They stimulate the chemoreceptor trigger zone [TOM p955]", "Why constipation?|Less propulsion, spasm and more water absorbed [TOM p954]", "Why not in head injury?|Intracranial pressure rises [TOM p955]", "Why not in asthma?|Histamine release may start an attack [TOM p955]", "Risk to the newborn?|Apnea [TOM p955]", "Metabolism?|Conjugation with glucuronic acid in the liver [TOM p955]", "Opioid for dry cough?|Codeine [TOM p955]", "Why morphine in acute left ventricular failure?|It lowers preload by vasodilation [TOM p955]", "Main dental use?|Severe postoperative pain not relieved by NSAIDs [TOM p955]", "Three drugs in neuroleptanalgesia?|Morphine, pethidine and fentanyl [TOM p955]"]),

    _topic("prescribing", "Prescribing Analgesics: WHO Ladder and Postoperative Analgesia", _LONG, [
        "WHO ladder: NSAID, weak opioid with non-opioid, strong opioid (TOM p955).",
        "Oral route preferred; avoid intramuscular (TOM p955).",
        "Constant pain: by the clock; intermittent: as needed (TOM p955).",
        "Morphine for the immediate postoperative period (TOM p956).",
        "Ketorolac 5 days; meperidine 48 hours and 600 mg a day (TOM p956)."
    ], "Climb one step at a time, by the clock and by the mouth (TOM p955).", [
        _lq([("L", "Discuss the principles for prescribing analgesics and postoperative pain control."), ("S", "(a) WHO three-step ladder; (b) Routes of analgesic administration; (c) Postoperative analgesia."), ("B", "(1) Around the clock dosing; (2) Transdermal fentanyl; (3) Limit of meperidine; (4) Bowel regimen; (5) Why not intramuscular.")]),
        _sec("Route", """### Order of Preference *(TOM p955)*
1. **Oral**, when the patient can take it.
2. **Buccal, sublingual, rectal** before parenteral, except in the immediate postoperative period.
3. **IV or subcutaneous** when a parenteral route is needed.
4. **Avoid IM:** more painful, variable absorption.

**Transdermal fentanyl:** severe continuous pain when the oral route is impossible; **not for postoperative pain**."""),
        _sec("WHO Three-Step Ladder", """### By the Patient's Report *(TOM p955)*

| Step | Pain | Drugs |
| :--- | :--- | :--- |
| **1** | Mild | NSAID, acetaminophen |
| **2** | Moderate | Opioid with non-opioid, weak opioids: propoxyphene, **codeine** (Tylenol #3), oxycodone, hydrocodone combinations |
| **3** | Severe | Long-acting opioids: Oramorph SR, MS Contin, Oxycontin, transdermal fentanyl, methadone, **morphine** |

### Dosing Policies *(TOM p955)*
* **Constant pain:** around the clock, not as needed. **Intermittent pain:** as needed (prn).
* Only **one** opioid with non-opioid combination and only **one** long-acting opioid at a time.
* Short-acting opioids or combinations on prn: dosing interval **not greater than every 4 hours**.
* **Bowel regimen** for every patient on opioids."""),
        _sec("Postoperative Analgesia", """### Five Rules *(TOM p956)*
1. **Morphine** is the preferred opioid in the immediate postoperative period and for later parenteral analgesia.
2. **Intravenous** route; avoid intramuscular.
3. No long-acting oral opioid in the first **12 to 24 hours**.
4. **Ketorolac** not more than **5 consecutive days**.
5. **Meperidine** only for short-term, procedure-related pain: not over **48 hours**, not over **600 mg in 24 hours**."""),
        _sec("Viva Pearls & Must-Draw", """* **Ask the patient:** the ladder follows the reported pain, not the dentist's guess *(TOM p955)*."""),
    ], [
        _cmp("Around the Clock versus As Needed (TOM p955)", "Point|Around the clock|As needed", "Pain|Constant|Intermittent"),
        _cmp("Steps 1, 2 and 3 (TOM p955)", "Step|Pain|Example", "1|Mild|Paracetamol, NSAID", "2|Moderate|Codeine combination", "3|Severe|Morphine"),
    ], "Three-step ladder with drugs on each step, a clock for constant pain and 'prn' for intermittent pain.", [
        "Steps of the WHO ladder?|Non-opioid, weak opioid combination and strong opioid [TOM p955]", "Drug for mild pain?|NSAID or acetaminophen [TOM p955]", "Drug for moderate pain?|Codeine or oxycodone combination [TOM p955]", "Drug for severe pain?|Morphine or another long-acting opioid [TOM p955]", "Preferred route?|Oral [TOM p955]", "Why avoid the intramuscular route?|Painful with variable absorption [TOM p955]", "Dosing in constant pain?|Around the clock [TOM p955]", "Dosing in intermittent pain?|As needed [TOM p955]", "How many combination products at a time?|One [TOM p955]", "What must accompany opioids?|A bowel regimen [TOM p955]", "Is transdermal fentanyl used after surgery?|No [TOM p955]", "Preferred opioid just after surgery?|Morphine, intravenously [TOM p956]", "When may long-acting oral opioids start?|Not in the first 12 to 24 hours [TOM p956]", "Limits of meperidine?|48 hours and 600 mg in 24 hours [TOM p956]", "Limit of ketorolac?|5 consecutive days [TOM p956]"]),
]
