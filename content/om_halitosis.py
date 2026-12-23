# -*- coding: utf-8 -*-
"""
TOM Reference Chapter 49 (Halitosis, PDF p1027-1030).
Every fact carries its PDF page. The multiple choice questions (p1030) are not reproduced.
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
_BOOK = "### Likely Questions (The Textbook's Own Questions, TOM p1030, Marked TB; Others Predicted)"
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
        "id": "om_m49_" + tid, "title": title, "badge": badge, "category": _CAT,
        "reading_time": f"{max(5, round(words / 90))} min read",
        "key_points": points, "clinical_pearl": pearl,
        "sections": [_sec(f"{i}. {s['title']}", s["content"]) for i, s in enumerate(sections, 1)],
        "comparisons": comparisons, "must_draw": must_draw, "viva_questions": _vq(*viva),
    }


_LONG, _SHORT = "15-Mark Essay Model", "Short Essay Model"

CHAPTERS = [

    _topic("overview", "Halitosis: Definition, Chemistry and Normal Breath", _LONG, [
        "85 to 90 percent of bad breath starts in the mouth (TOM p1027).",
        "Cause: hydrogen sulfide and methyl mercaptan from protein breakdown (TOM p1027).",
        "Fetor ex ore: from the mouth; true halitosis: from the gut (TOM p1027).",
        "Infant sweet, adolescent heavier, old age sour (TOM p1027).",
        "Morning and hunger breath are normal and pass off (TOM p1027-1028)."
    ], "Morning breath that goes after breakfast and brushing is physiology, not disease (TOM p1027-1028).", [
        _lq([("L", "Define halitosis. Describe the formation of oral malodor and the normal variations of breath."), ("S", "(a) Volatile sulfur compounds; (b) Physiologic halitosis; (c) Fetor ex ore; (d) Social effects of halitosis."), ("B", "(1) Meaning of the word halitosis; (2) Two main odor gases; (3) Three amino acids; (4) Hunger breath; (5) Morning breath.")],
            [("Halitosis", "Halitosis is a general term, derived from the Latin words: 'Halitos' meaning breath and 'osis' meaning abnormal or diseased condition denoting unpleasant breath arising from physiological and pathological causes from oral and systemic sources.", "TOM p1027"),
             ("True halitosis and fetor ex ore", "Occasionally 'true halitosis' is used to describe odors arising from the intestinal tract and 'fetor ex ore' is used to designate odors from the mouth and adjacent structures.", "TOM p1027")]),
        _sec("How the Odor Forms", """### Four Steps *(TOM p1027)*
1. **Protein** from food, saliva, cells, blood.
2. Bacteria split it into **peptides and amino acids**: **cysteine, cystine, methionine** *(p1028-1029)*.
3. These become **volatile sulfur compounds**.
4. **Hydrogen sulfide (H2S)** and **methyl mercaptan (CH3SH)**, together **90 percent** of the sulfur, with dimethyl sulfide *(p1029)*.

**Tonzetich, 1969 to 1971:** cells in saliva and plaque carry the enzymes; more sulfur after long oral inactivity *(p1029)*."""),
        _sec("Normal Breath", """### Physiologic Odor *(TOM p1027-1028)*

| State | Breath | Why |
| :--- | :--- | :--- |
| **Infant, child** | Sweet, pleasing | |
| **Adolescent** | Heavier, pungent | |
| **Old age** | Sour, disagreeable | Periodontal disease, xerostomia, metabolism |
| **Morning** | Unpleasant | Tongue, cheeks, saliva inactive in sleep |
| **Hunger** | Unpleasant | No chewing; pancreatic juice putrefies, intestinal enzymes break protein |
| **Menstruation** | **Mousy** | |

Also diet, smoking, time since a meal. Physiologic odors are **transient**."""),
        _sec("Social Side", """### Why It Matters *(TOM p1027)*
* A **social handicap**: averted face, hand before the mouth, gum and mints; loss of confidence, even **neurosis**.
* The **dentist** works close to others and must have clean breath.
* It is a **diagnostic aid** to systemic disease."""),
        _sec("Viva Pearls & Must-Draw", """* **Halitophobia:** the patient complains but nobody can smell it *(extra)*."""),
    ], [
        _cmp("Fetor ex Ore versus True Halitosis (TOM p1027)", "Point|Fetor ex ore|True halitosis", "Source|Mouth and adjacent structures|Intestinal tract", "Share|85 to 90 percent oral|Few"),
        _cmp("Physiologic versus Pathologic Odor (TOM p1027-1029)", "Point|Physiologic|Systemic disease", "Lasts|Short|Long", "Strength|Mild|Greater, characteristic"),
    ], "Chain: food protein, bacteria on the tongue, amino acids, sulfur gas leaving the mouth.", [
        "Origin of the word halitosis?|Halitos, breath, and osis, an abnormal condition [TOM p1027]", "What is fetor ex ore?|Odor from the mouth and adjacent structures [TOM p1027]", "What is true halitosis?|Odor arising from the intestinal tract [TOM p1027]", "How often is the cause oral?|85 to 90 percent [TOM p1027]", "Two chief odor compounds?|Hydrogen sulfide and methyl mercaptan [TOM p1027]", "Their share of the sulfur?|90 percent [TOM p1029]", "Three amino acids that produce them?|Cysteine, cystine and methionine [TOM p1028]", "Third sulfur compound?|Dimethyl sulfide [TOM p1029]", "Breath of an infant?|Sweet and pleasing [TOM p1027]", "Why is morning breath bad?|Tongue, cheeks and saliva are inactive in sleep [TOM p1027]", "Two reasons for hunger breath?|No chewing and putrefaction of pancreatic juice [TOM p1027]", "Odor at menstruation?|Mousy [TOM p1028]", "Who studied odor-producing enzymes in saliva?|Tonzetich [TOM p1029]"]),

    _topic("oral_causes", "Oral Causes of Halitosis", _LONG, [
        "Food retention, gum disease, deep caries, coated tongue (TOM p1028).",
        "Also mouth breathing, dirty dentures, lesions, smoking, dry mouth (TOM p1028).",
        "Fusobacteria and Porphyromonas gingivalis raise sulfur gases (TOM p1028).",
        "ANUG: metallic, rotting hay, pathognomonic (TOM p1028).",
        "Cleaning the tongue lowers sulfur compounds (TOM p1028)."
    ], "No pocket, no caries, still smells? Scrape the back of the tongue (tongue TOM p1028; tip added).", [
        _lq([("L", "Discuss different causes of halitosis (TB)."), ("S", "(a) Oral causes of halitosis; (b) Coated tongue; (c) Halitosis in periodontal disease; (d) Smoker's breath."), ("B", "(1) Odor of ANUG; (2) Two bacteria; (3) Five sites of food retention; (4) Mouth screen; (5) Dehydration states.")],
            [("Odor of ANUG", "The fetor odor of Vincent's stomatitis (ANUG) is pathognomonic, being characteristic metallic, similar to rotting hay.", "TOM p1028")]),
        _sec("Nine Oral Causes", """### Cause and Mechanism *(TOM p1028)*

| Cause | How |
| :--- | :--- |
| **1. Food retention** | Interdental areas, cervical undercuts, prostheses, orthodontic appliances, **gum flap** of erupting teeth |
| **2. Gingival and periodontal disease** | Saliva putrefies fast; **fusobacteria, *P. gingivalis***; clot in saliva |
| **3. Deep caries, necrotic pulp** | Food and dead tissue |
| **4. Coated tongue** | Gastritis, bland diet, fever, debility; *Candida* |
| **5. Mouth breathing** | Mucosa dry in sleep; malocclusion |
| **6. Dirty appliance** | Mucoid deposits: **pungent** |
| **7. Soft and hard tissue lesions** | Trapped food; **stench of malignant and necrotic lesions** |
| **8. Smoking, snuff, mishri** | Stale burnt tobacco from mouth **and lungs** |
| **9. Dehydration, xerostomia** | No cleansing by saliva |"""),
        _sec("Dry Mouth", """### Causes *(TOM p1028)*
* **Less saliva:** gland disorders, long drug use, neurological disorder, radiation, toxemia.
* **Dehydration:** vomiting, diabetes, heart failure, ascites, alcohol, "anti-diuretics" (as printed)."""),
        _sec("Viva Pearls & Must-Draw", """* **ANUG** triad: pain, punched-out papilla, fetor *(extra; fetor TOM p1028)*."""),
    ], [
        _cmp("Odor of ANUG versus Chronic Gingivitis (TOM p1028)", "Point|ANUG|Chronic gingivitis", "Odor|Metallic, rotting hay|Bad breath", "Source|Necrotic tissue (extra)|Bleeding and strangled clot"),
        _cmp("Mouth Breathing versus Coated Tongue (TOM p1028)", "Point|Mouth breathing|Coated tongue", "Worst|Morning|All day (extra)", "Remedy|Mouth screen|Tongue cleaning"),
    ], "Open mouth with numbered sites: interdental food, pocket, caries, tongue coat, denture, gum flap, ulcer.", [
        "Four sites of food retention?|Interdental areas, cervical undercuts, appliances and gum flaps [TOM p1028]", "Two bacteria that raise sulfur gases?|Fusobacteria and Porphyromonas gingivalis [TOM p1028]", "Odor of ANUG?|Metallic, like rotting hay [TOM p1028]", "Why does chronic gingivitis smell?|Bleeding with clot retained in saliva [TOM p1028]", "Why does the tongue get coated in fever?|Oral hygiene and normal digestion are disturbed [TOM p1028]", "Organism that infects the coated tongue?|Candida [TOM p1028]", "Effect of tongue cleaning?|Fewer volatile sulfur compounds [TOM p1028]", "Remedy for mouth breathing at night?|Mouth screen [TOM p1028]", "Odor of a dirty denture?|Characteristic pungent odor [TOM p1028]", "From where does smoker's breath come?|Mouth and lungs [TOM p1028]", "Which lesions give a pathognomonic stench?|Malignant and necrotic lesions [TOM p1028]", "How does xerostomia cause halitosis?|Loss of the cleansing action of saliva [TOM p1028]", "Four states of dehydration?|Vomiting, diabetes, heart failure and ascites [TOM p1028]"]),

    _topic("systemic_causes", "Systemic Causes of Halitosis", _LONG, [
        "Acetone: diabetes. Ammonia: uremia (TOM p1028-1029).",
        "Mousy: liver cirrhosis. Sour: gastric ulcer (TOM p1029).",
        "Fetid: ANUG, bronchiectasis (TOM p1029).",
        "Fruity: after ether or general anesthesia (TOM p1029).",
        "Dimethyl sulfoxide: garlic odor for 72 hours (TOM p1029)."
    ], "Name the smell and you name the organ: acetone, ammonia, mouse, sour (TOM p1029).", [
        _lq([("L", "Describe the systemic causes of halitosis."), ("S", "(a) Characteristic odors in systemic disease; (b) Drugs causing halitosis; (c) Halitosis from the respiratory tract."), ("B", "(1) Acetone breath; (2) Mousy odor; (3) Dimethyl sulfoxide; (4) Three drugs causing dry mouth; (5) Odor in uremia.")],
            [("Systemic breath", "It is important to remember that breath from systemic organs has a characteristic quality and greater intensity than local mouth odors and tend to persist for longer periods than transient physiological mouth odor.", "TOM p1029")]),
        _sec("Odor and Disease", """### Table 49.1 *(TOM p1029)*

| Odor | Disease |
| :--- | :--- |
| **Sour** | Digestive dysfunction, hyperacidity, peptic or duodenal ulcer |
| **Fetid** | ANUG, bronchiectasis |
| **Urinous, ammonia** | Kidney dysfunction, **uremia** |
| **Acetone** | **Diabetes mellitus** |
| **Stench** | Gangrene, necrotic or malignant lesion |
| **Mousy, dead rat** | **Liver cirrhosis**, chronic menorrhagia |
| **Blood** | Intestinal hemorrhage |
| **Fruity** | After ether or general anesthesia |"""),
        _sec("By System", """### Systems *(TOM p1028)*
* **Nose and throat:** adenoids, sinusitis, polyp, post-nasal drip, tonsillitis, pharyngitis.
* **Lung:** bronchitis, bronchiectasis, abscess, tuberculosis, malignancy; odor from **nose and lungs**.
* **Gut:** gastritis, ulcer, carcinoma of stomach, hemorrhage.
* **Metabolic:** diabetes (ketones), uremia (urea, creatinine), liver.
* **Blood:** anemia, agranulocytosis (ulcers); leukemia, thrombocytopenia (**infected clot**).
* **Salivary gland:** xerostomia.
* **Aromatic substances through the lungs:** alcohol, **garlic, onion**."""),
        _sec("Drugs", """### Three Ways *(TOM p1028-1029)*

| Way | Drugs |
| :--- | :--- |
| **Dry mouth** | Isosorbide dinitrate, atropine-like drugs, diuretics, long-term steroids, antidepressants |
| **Ulcers, candidiasis, bleeding** | Bleomycin, adriamycin |
| **Own smell** | **Iodine** compounds; **dimethyl sulfoxide** (gout, arthritis, scleroderma, cord trauma): becomes dimethyl sulfide, **garlic for 72 hours** from skin and lungs |"""),
        _sec("Viva Pearls & Must-Draw", """* **Garlic after brushing still smells**: it comes from the blood through the lungs *(TOM p1028)*."""),
    ], [
        _cmp("Acetone versus Ammonia Breath (TOM p1028-1029)", "Point|Acetone|Ammonia", "Disease|Diabetes|Uremia", "Substance|Ketones|Urea, creatinine"),
        _cmp("Local versus Systemic Odor (TOM p1029)", "Point|Local|Systemic", "Quality|Not specific|Characteristic", "Intensity|Less|Greater", "Duration|Shorter|Persists"),
    ], "Body outline with labels: sinus, lung fetid, liver mousy, stomach sour, kidney ammonia, blood acetone.", [
        "Breath in diabetes?|Acetone [TOM p1028]", "Breath in uremia?|Urinous, ammonia [TOM p1029]", "Breath in liver cirrhosis?|Mousy, dead rat smell [TOM p1029]", "Breath in peptic ulcer?|Sour [TOM p1029]", "Two causes of fetid odor?|ANUG and bronchiectasis [TOM p1029]", "When is fruity odor noticed?|After ether or general anesthesia [TOM p1029]", "Odor in intestinal hemorrhage?|Blood odor [TOM p1029]", "Three lung causes?|Bronchiectasis, lung abscess and tuberculosis [TOM p1028]", "Why does leukemia cause halitosis?|Infected clot from gingival bleeding [TOM p1028]", "Drug that gives a garlic smell?|Dimethyl sulfoxide [TOM p1029]", "How long does that smell last?|About 72 hours [TOM p1029]", "Three drugs that dry the mouth?|Atropine-like drugs, diuretics and antidepressants [TOM p1028]", "How does garlic odor reach the breath?|Through the blood and lungs [TOM p1028]"]),

    _topic("investigation_treatment", "Investigation and Treatment of Halitosis", _LONG, [
        "Sniffing at close range is the simple test (TOM p1029).",
        "Osmoscope: values above Po3 mean halitosis (TOM p1029).",
        "Gas chromatography with flame photometry measures sulfur gases (TOM p1027-1029).",
        "Odor must be confirmed by the nose, organoleptically (TOM p1029).",
        "Treat the source; brush, floss, clean the tongue (TOM p1029)."
    ], "Smell the nose and the mouth separately: that alone tells where to look (TOM p1029).", [
        _lq([("L", "Describe the investigations and treatment of halitosis."), ("S", "(a) Osmoscope; (b) Gas chromatography in halitosis; (c) Treatment of halitosis; (d) Tetralog."), ("B", "(1) Organoleptic test; (2) Po3; (3) Principle of tetralog; (4) Tests for systemic cause; (5) Diet advice.")],
            [("Osmoscope", "The osmoscope gives a numerical evaluation of the breath. It consists of a tube with holes for dilution of air transported from the patient at one end of the tube to the investigators nose at the other end.", "TOM p1029")]),
        _sec("Investigations", """### Methods *(TOM p1027, p1029)*

| Method | Principle |
| :--- | :--- |
| **Sniffing** (organoleptic) | Smell from nose: nose or sinus. From mouth: mouth or throat. Think of lung and metabolism |
| **Osmoscope** | Breath diluted in a tube with holes |
| **Gas chromatography** | Carrier gas sweeps the sample through a column; **flame photometric** detector |
| **Mass spectrometer** | Ions pass a magnetic field and are compared with standards |
| **Tetralog** | Ammeter: current needed to **oxidize sulfur** |
| **Others** | Cryoscope, surface tension, hydrogen ion concentration |

No single instrument or chemical test shows halitosis; machine results are **confirmed by smell**."""),
        _sec("Osmoscope Values", """### Dilution Scale *(TOM p1029)*

| Value | Still smelled when diluted |
| :--- | :--- |
| **Po6** | 64 times |
| **Po5** | 32 times |
| **Po4** | 16 times |
| **Po3** | 8 times |
| **Po2** | 8 times as printed; **4** fits the series |
| **Po1** | 2 times |

**Below Po3 acceptable; above Po3 halitosis.**"""),
        _sec("Treatment", """### Steps *(TOM p1029-1030)*
1. **Find the source:** history; mouth, nasopharynx, oropharynx; systemic complaints.
2. **Dental:** prophylaxis; remove pockets and food traps; treat infection and lesions.
3. **Home care:** brushing, **tongue cleaning, flossing**, aromatic paste, antiseptic mouthwash; rinse after food. Fluoride paste for children.
4. **Dentures and appliances** clean.
5. **Mouth screen** at night for mouth breathers.
6. **Diet:** balanced, less fat; less garlic, onion, alcohol; **no tobacco**.
7. **No oral cause:** tests for diabetes, uremia, liver disease; **endoscopy; chest X-ray**; refer."""),
        _sec("Viva Pearls & Must-Draw", """* **Mints only mask** the odor *(TOM p1027)*; zinc chloride rinse is named in the reading list *(TOM p1030)*."""),
    ], [
        _cmp("Sniffing versus Gas Chromatography (TOM p1029)", "Point|Sniffing|Gas chromatography", "Needs|A trained nose (extra)|Costly machine (extra)", "Gives|Source and presence|Amount of each sulfur gas"),
        _cmp("Oral versus No Oral Cause (TOM p1029)", "Point|Oral cause|No oral cause", "Do|Prophylaxis and hygiene|Laboratory tests, referral"),
    ], "Tube with side holes between patient and examiner; scale Po1 to Po6 with a line at Po3; a flow chart mouth, nose, body.", [
        "Simplest test for halitosis?|Sniffing at close range [TOM p1029]", "Odor from the nose points to what?|Nose or sinus disease [TOM p1029]", "What is an osmoscope?|A tube with holes that dilutes breath before it reaches the examiner's nose [TOM p1029]", "Meaning of Po6?|Odor still perceived after 64 dilutions [TOM p1029]", "Borderline value on the osmoscope?|Po3 [TOM p1029]", "Detector used with gas chromatography?|Flame photometric [TOM p1029]", "What does a tetralog measure?|Current needed to oxidize sulfur compounds [TOM p1029]", "How are machine results confirmed?|By organoleptic perception [TOM p1029]", "Four parts of home care?|Brushing, tongue cleaning, flossing and mouthwash [TOM p1029]", "Tests if no oral cause is found?|Diabetes, uremia, liver tests, endoscopy and chest X-ray [TOM p1029]", "First step in treatment?|Find the source [TOM p1029]", "Foods to restrict?|Garlic, onion, fat and alcohol [TOM p1029]"]),
]
