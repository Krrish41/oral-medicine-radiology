# -*- coding: utf-8 -*-
"""
TOM Reference Chapter 44 (Drugs Used in Pregnancy, PDF p988-991).
Every fact carries its PDF page. The FDA table, the drug category table and Table 44.1 were checked on the page image.
Doubtful places are kept as printed and marked. The multiple choice questions are not reproduced.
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
_BOOK = "### Likely Questions (The Textbook's Own Questions, TOM p991, Marked TB; Others Predicted)"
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
        "id": "om_m44_" + tid, "title": title, "badge": badge, "category": _CAT,
        "reading_time": f"{max(5, round(words / 90))} min read",
        "key_points": points, "clinical_pearl": pearl,
        "sections": [_sec(f"{i}. {s['title']}", s["content"]) for i, s in enumerate(sections, 1)],
        "comparisons": comparisons, "must_draw": must_draw, "viva_questions": _vq(*viva),
    }


_LONG, _SHORT = "15-Mark Essay Model", "Short Essay Model"

CHAPTERS = [

    _topic("teratogenicity", "Drugs in Pregnancy: Trimesters, Teratogenicity and Pharmacokinetics", _LONG, [
        "Two concerns: teratogenicity and harm to the near-term fetus (TOM p988).",
        "Organogenesis: week 3 to week 8; the most critical time (TOM p988).",
        "Tetracycline and streptomycin are the dental exceptions to avoid (TOM p988).",
        "Slow absorption, faster renal clearance: flow up 100, filtration up 70 percent (TOM p988).",
        "Thalidomide: phocomelia; phenytoin: clefts (TOM p989)."
    ], "Ask every woman of childbearing age before you write a prescription: the danger weeks come before many know they are pregnant (rule TOM p991; reason added).", [
        _lq([("L", "Discuss in detail about the drugs used in pregnancy (TB)."), ("S", "(a) Pharmacokinetics in pregnancy (TB); (b) Teratogenicity; (c) Pregnancy trimesters and dental care."), ("B", "(1) Teratogen defined; (2) Period of organogenesis; (3) Effect of tetracycline on the fetus; (4) Pre-implantation period; (5) Supine hypotension.")],
            [("Teratogen", "Teratogen can be defined as an agent or factor which can cause congenital malformations.", "TOM p988"),
             ("Teratogenicity", "It refer to capacity of a drug to cause fetal abnormalities when administered to pregnant mother.", "TOM p989")]),
        _sec("Why the Fetus Is at Risk", """### Principles *(TOM p988)*
* The term teratogen now also covers abnormal **physiological function or mental development**, before or after birth.
* The fetus may metabolize a drug by another pathway, bind its product more avidly and **accumulate** it; its organs are immature.
* **General rule:** no drug unless required, above all in the **first trimester**. Most dental drugs are not contraindicated; **tetracycline and streptomycin** are the exceptions."""),
        _sec("Three Trimesters", """### Each 3 Months *(TOM p988-989)*

| Trimester | Fetus | Patient and dentist |
| :--- | :--- | :--- |
| **First** (12 to 13 weeks) | First 12 days, **pre-implantation**: harmful drugs can **kill** the embryo. From day 13, **organogenesis**: malformation; most vulnerable **week 3 to 8** | Miscarriage, visible or subtle defect. Prophylaxis, instructions, examination **without X-rays**; avoid morning appointments: nausea |
| **Second** | Growth of teeth, bone, CNS, endocrine, genitals, immunity | **Best time** for prophylaxis and dental work; assess the periodontium |
| **Third** | Growth goes on; streptomycin still harmful: retardation, premature labor, neonatal toxicity | Uncomfortable lying; **supine hypotension**: uterus presses the inferior vena cava, syncope; stress may start labor; gingiva over-reacts to irritants; avoid drugs that affect the newborn |"""),
        _sec("Pharmacokinetics", """### What Changes *(TOM p988-989)*

| Step | Change | Consequence |
| :--- | :--- | :--- |
| **Absorption** | **Progesterone** slows gastric emptying and gut motility | Slower; give parenterally for quick response. Compliance poor: nausea, fear |
| **Metabolism** | Liver enzymes induced | Faster breakdown of lipid soluble drugs; little clinical consequence |
| **Excretion** | Renal plasma flow **+100 percent**, filtration **+70 percent** | Ampicillin, gentamicin, cephalosporin leave faster |
| **Volume** | More total blood volume | Distribution, protein binding and placental passage change |"""),
        _sec("Drugs and Defects", """### Table 44.1 *(TOM p989)*
A drug can act at three stages: fertilization and implantation, organogenesis, growth and development.

| Drug | Abnormality |
| :--- | :--- |
| **Thalidomide** | **Phocomelia** |
| **Anticancer drugs** | Multiple defects, fetal death |
| **Tetracycline** | Discolored, deformed teeth; retarded bone growth |
| **Phenytoin** | Craniofacial and limb defects, **cleft lip and palate** |
| **Phenobarbitone** | Various malformations |
| **Carbamazepine** | **Spina bifida**, CNS defects |
| **Retinoids** | Various abnormalities |
| **Alcohol** | Fetal alcohol embryopathy |
| **Benzodiazepines** | **Floppy infant syndrome** |"""),
        _sec("Viva Pearls & Must-Draw", """* **All or none:** in the first 12 days the embryo dies or escapes; malformation starts later *(TOM p989; phrase all or none added)*."""),
    ], [
        _cmp("Pre-implantation versus Organogenesis (TOM p988-989)", "Point|Days 0 to 12|From day 13", "Harm|Death of the embryo|Malformation", "Peak risk|Not applicable|Week 3 to 8"),
        _cmp("Second versus Third Trimester for Dental Care (TOM p988-989)", "Point|Second|Third", "Comfort|Best|Poor when lying", "Risk|Low|Supine hypotension, premature labor"),
    ], "Time line of pregnancy: red band week 3 to 8, green second trimester, amber third; drugs and their defects hang from it.", [
        "Define teratogen.|An agent or factor which can cause congenital malformations [TOM p988]", "Most critical trimester?|First [TOM p988]", "Weeks of organogenesis?|3rd to 8th after fertilization [TOM p988]", "What happens if a harmful drug acts in the first 12 days?|It can kill the embryo [TOM p989]", "Best trimester for dental treatment?|Second [TOM p988]", "Two dental antibiotics to avoid?|Tetracycline and streptomycin [TOM p988]", "Why does supine hypotension occur?|The uterus compresses the inferior vena cava [TOM p988]", "Which hormone slows gastric emptying?|Progesterone [TOM p988]", "Rise in renal plasma flow?|100 percent [TOM p988]", "Rise in glomerular filtration?|70 percent [TOM p988]", "Defect caused by thalidomide?|Phocomelia [TOM p989]", "Drug causing cleft lip and palate?|Phenytoin [TOM p989]", "Drug causing spina bifida?|Carbamazepine [TOM p989]", "Fetal effect of benzodiazepines?|Floppy infant syndrome [TOM p989]", "Fetal effect of tetracycline?|Discolored and deformed teeth with retarded bone growth [TOM p989]", "Change in the gingiva in pregnancy?|Exaggerated response to local irritants [TOM p988]"]),

    _topic("fda", "FDA Pregnancy Categories", _SHORT, [
        "Five categories, 1979: A, B, C, D, X (TOM p989).",
        "A is safest; X is contraindicated (TOM p989).",
        "D: proven risk, but benefit may outweigh it (TOM p989).",
        "Penicillins, cephalosporins, erythromycin: B (TOM p989).",
        "Tetracycline and streptomycin: D (TOM p989)."
    ], "A for allowed, B for best of the usual dental drugs, D for danger, X for never (memory aid; categories TOM p989).", [
        _lq([("S", "(a) FDA categories of drugs in pregnancy; (b) Categories of common dental drugs."), ("B", "(1) Category X; (2) Category B; (3) Category of metronidazole; (4) Category of tetracycline; (5) Year of the FDA system.")],
            [("Category A", "Adequate, well-controlled studies in pregnant women have not shown an increased risk of fetal abnormalities.", "TOM p989"),
             ("Category B", "Animal studies have revealed no harm to the fetus, however there are no adequate and wellcontrolled studies in pregnant women or animal studies have shown adverse effect, but adequate and wellcontrolled studies in pregnant women have failed to demonstrate a risk to the fetus.", "TOM p989"),
             ("Category C", "Animal studies have shown an adverse effect and there are no adequate and well-controlled studies in pregnant women.", "TOM p989"),
             ("Category D", "Studies, adequate well-controlled or observational, in pregnant women have demonstrated a risk to the fetus. However, the benefits of therapy may outweigh the potential risk.", "TOM p989"),
             ("Category X", "Studies, adequate well-controlled or observational, in animals or pregnant women have demonstrated positive evidence of fetal abnormalities. The use of the product is contraindicated in women who are or may become pregnant.", "TOM p989")]),
        _sec("The System", """### In One Table *(TOM p989)*
Made by the Food and Drug Administration in **1979** from the quality of animal and human data. Drugs of A, B, C and D are all used in pregnancy; only **X** is absolutely contraindicated.

| Category | Animal studies | Human studies | Use |
| :--- | :--- | :--- | :--- |
| **A** | | No risk shown | Safest |
| **B** | No harm, or harm | None, or no risk shown | Usual choice |
| **C** | Harm | None adequate | If benefit is clear |
| **D** | | **Risk shown** | Benefit may outweigh |
| **X** | Defects | Defects | **Never** |"""),
        _sec("Common Drugs", """### Categories *(TOM p989)*

| Group | Drugs | Category |
| :--- | :--- | :--- |
| **Analgesics** | Acetaminophen, aspirin | B |
| | Phenacetin | C |
| **Antiemetics** | Doxylamine, meclizine, cyclizine, dimenhydrinate | B |
| **Antibiotics** | Penicillin, ampicillin, amoxicillin, cloxacillin, cephalosporin, erythromycin | **B** |
| | Metronidazole | B |
| | Gentamicin | C |
| | Streptomycin, tetracycline | **D** |
| **Antimalarial, antifungal** | | C |
| **Antitubercular** | Ethambutol | B |
| | Rifampicin, pyrazinamide | C |
| **Vitamins B, C, D, E, folic acid** | | **A** |

**Answer: avoid aspirin throughout pregnancy, and metronidazole in the first trimester** (extra). The chapter: aspirin and metronidazole are category B here, but Table 44.2 says **No** to both in every trimester *(TOM p990)*. In the clinic follow Table 44.2."""),
        _sec("Viva Pearls & Must-Draw", """* **Vitamins are the only A** in the list *(TOM p989)*."""),
    ], [
        _cmp("Category D versus X (TOM p989)", "Point|D|X", "Human risk|Shown|Shown, or in animals", "Use|If benefit outweighs risk|Contraindicated", "Dental example|Tetracycline|None listed"),
        _cmp("Category B versus C (TOM p989)", "Point|B|C", "Animal harm|None, or not confirmed in women|Shown", "Example|Penicillin|Gentamicin"),
    ], "Ladder with five steps colored green to red, A to X, one drug on each.", [
        "Which body made the categories?|Food and Drug Administration [TOM p989]", "In which year?|1979 [TOM p989]", "Safest category?|A [TOM p989]", "Category absolutely contraindicated?|X [TOM p989]", "Category of penicillin?|B [TOM p989]", "Category of tetracycline?|D [TOM p989]", "Category of gentamicin?|C [TOM p989]", "Category of paracetamol?|B [TOM p989]", "Category of folic acid?|A [TOM p989]", "Category of rifampicin?|C [TOM p989]", "Category of antifungals as a group?|C [TOM p989]", "What defines category D?|Human risk shown, but benefit may outweigh it [TOM p989]", "What defines category C?|Harm in animals, no adequate human studies [TOM p989]"]),

    _topic("recommended", "Recommended Dental Drugs in Pregnancy", _LONG, [
        "Lidocaine: first choice local anesthetic (TOM p990).",
        "Avoid bupivacaine (TOM p990).",
        "Paracetamol: yes; aspirin: no; ibuprofen: not after the first trimester (TOM p990).",
        "Penicillin, erythromycin (not estolate), cephalosporin: yes (TOM p990).",
        "Tetracycline, metronidazole, clindamycin, benzodiazepine: no (TOM p990)."
    ], "Lidocaine, penicillin, paracetamol, nystatin: four drugs that cover nearly every dental need in pregnancy (each TOM p990).", [
        _lq([("S", "(a) Recommended drugs to be used in pregnancy (TB); (b) Guidelines for prescribing drugs in pregnancy (TB); (c) Analgesics in pregnancy."), ("L", "Discuss in detail about the drugs used in pregnancy (TB)."), ("B", "(1) Local anesthetic of choice; (2) Why aspirin is avoided; (3) Unsafe form of erythromycin; (4) Nitrous oxide in pregnancy; (5) Antifungal in pregnancy.")]),
        _sec("Table 44.2", """### Drug by Trimester *(TOM p990)*

| Drug | First | Second and third | Comment |
| :--- | :--- | :--- | :--- |
| **Lidocaine** | Yes | Yes | **First choice**; fetal bradycardia near term |
| Mepivacaine | Yes | Yes | Fetal bradycardia near term |
| **Bupivacaine** | **No** | **No** | Kills embryos in rabbits; high lipid solubility |
| Benzocaine | Yes | Yes | Fetal bradycardia near term |
| Epinephrine | Yes | Yes | Can produce hypoxia: use the cardiac dose |
| **Paracetamol** | Yes | Yes | Teratogenic in overdose |
| Codeine | Limited | Limited | Respiratory distress near term; high dose contraindicated |
| **Aspirin** | **No** | **No** | Bleeding, prolonged parturition, premature closure of the ductus arteriosus |
| Ibuprofen | Cautiously | **No** | As aspirin |
| **Penicillin** | Yes | Yes | Safe |
| Erythromycin | Yes | Yes | Safe **except estolate** |
| Cephalosporin | Yes | Yes | Safe only if used as indicated |
| **Tetracycline** | **No** | **No** | Stains teeth, affects bone |
| Clindamycin | No | No | Only if there is no alternative |
| Metronidazole | No | No | Carcinogenic and mutagenic in animals |
| Clotrimazole | No | With caution | Poorly absorbed; liver tests may be abnormal |
| Ketoconazole | No | No | Embryotoxic in rats |
| **Nystatin** | Yes | Yes | Safe |
| **Benzodiazepines** | **No** | **No** | Cleft lip, neural tube defect |
| Nitrous oxide with 50 percent oxygen | No | Possible | Ensure oxygen; female operators avoid chronic exposure |"""),
        _sec("Guidelines for Prescribing", """### Four Rules *(TOM p991)*
1. **Do not use a drug unless absolutely necessary.**
2. **Rule out pregnancy** in every woman of reproductive age.
3. Weigh **risk against benefit**.
4. Use a **lower dose** than usual, for a **short term**."""),
        _sec("Viva Pearls & Must-Draw", """* **Ibuprofen turns from caution to no** after the first trimester, because of the ductus arteriosus *(TOM p990)*."""),
    ], [
        _cmp("Safe versus Avoid (TOM p990)", "Need|Safe|Avoid", "Anesthesia|Lidocaine|Bupivacaine", "Pain|Paracetamol|Aspirin", "Infection|Penicillin|Tetracycline, metronidazole", "Fungus|Nystatin|Ketoconazole", "Anxiety|Nitrous oxide after first trimester|Benzodiazepine"),
    ], "Two columns, green and red, five rows: anesthetic, analgesic, antibiotic, antifungal, sedative.", [
        "Local anesthetic of first choice?|Lidocaine [TOM p990]", "Local anesthetic never used?|Bupivacaine [TOM p990]", "Analgesic of choice?|Paracetamol [TOM p990]", "Three reasons to avoid aspirin?|Bleeding, prolonged parturition and premature closure of the ductus arteriosus [TOM p990]", "Ibuprofen in the third trimester?|No [TOM p990]", "Unsafe form of erythromycin?|Estolate [TOM p990]", "Why is metronidazole avoided?|Carcinogenic and mutagenic in animals [TOM p990]", "Safe antifungal?|Nystatin [TOM p990]", "Fetal risk of benzodiazepines in Table 44.2?|Cleft lip and neural tube defect [TOM p990]", "Can nitrous oxide be used?|Not in the first trimester; later with adequate oxygen [TOM p990]", "Effect of lidocaine near term?|Fetal bradycardia [TOM p990]", "Codeine near term?|Respiratory distress of the newborn [TOM p990]", "Four prescribing rules?|Only if necessary, rule out pregnancy, weigh risk and benefit, low dose for a short term [TOM p991]", "Is clindamycin allowed?|Only if there is no alternative [TOM p990]"]),

    _topic("dental_management", "Dental Management of the Pregnant Patient", _LONG, [
        "Postpone elective work; treat emergencies (TOM p989).",
        "Second trimester is best (TOM p989).",
        "Radiographs only in emergency, with lead shielding (TOM p989).",
        "Seat upright, keep visits short (TOM p989).",
        "Fainting: turn to the left side, oxygen (TOM p989)."
    ], "If she feels faint, roll her to the left: the uterus falls off the vena cava (position TOM p989, cause TOM p988).", [
        _lq([("S", "(a) Dental management of pregnant patient (TB); (b) Supine hypotension syndrome; (c) Radiographs in pregnancy."), ("L", "How will you manage a pregnant patient with acute dental pain?"), ("B", "(1) Best position in the chair; (2) Management of fainting; (3) When to refer to hospital; (4) Time of prophylaxis; (5) Best time for dental treatment.")],
            [("Preventive dental prophylaxis", "Preventive dental prophylaxis should be undertaken at the beginning of the 2nd and 3rd trimester", "TOM p989")]),
        _sec("Management Plan", """### Step by Step *(TOM p989)*

| Item | Rule |
| :--- | :--- |
| **Elective treatment** | Postpone until after delivery |
| **Emergency** | Treat: **remove the source of pain** (caries, infected pulp or tooth) under small doses of local anesthetic, so fewer systemic drugs are needed |
| **Best time** | **Second trimester** |
| **Prophylaxis** | Beginning of the second and third trimester |
| **Radiographs** | Contraindicated except in emergency; **lead shield mandatory** |
| **Chair time** | Short, to avoid supine hypotension |
| **Position** | **Sitting up**; a low head position presses the vena cava and aorta |"""),
        _sec("Emergencies in the Chair", """### Fainting and Worse *(TOM p989)*
1. Place her on the **left side**, legs and head elevated.
2. Give **oxygen**; lime juice with glucose may be given.
3. Monitor vital signs.
4. **Seizure, vaginal bleeding or severe cramps:** emergency care in **hospital**."""),
        _sec("Viva Pearls & Must-Draw", """* **An untreated abscess is no safer than a careful extraction**: the best treatment is to remove the source of pain *(TOM p989; comparison added)*."""),
    ], [
        _cmp("Elective versus Emergency Care (TOM p989)", "Point|Elective|Emergency", "When|After delivery, or second trimester|Any time", "Radiograph|No|If needed, shielded"),
        _cmp("Upright versus Flat Position (TOM p988-989)", "Point|Upright|Flat", "Vena cava|Free|Compressed", "Result|Comfort|Hypotension, syncope"),
    ], "Pregnant patient lying flat with the uterus on the vena cava (cross) and turned to the left with the vessel open (tick).", [
        "What is done with elective treatment?|Postponed until after delivery [TOM p989]", "Best way to treat dental pain in pregnancy?|Remove its source under local anesthesia [TOM p989]", "Best trimester for procedures?|Second [TOM p989]", "When is prophylaxis given?|At the beginning of the second and third trimester [TOM p989]", "Rule for radiographs?|Only in emergency, with lead shielding [TOM p989]", "Best chair position?|Sitting up [TOM p989]", "Which vessel is compressed when lying flat?|Inferior vena cava [TOM p988]", "To which side is a fainting pregnant patient turned?|Left [TOM p989]", "Two things given in fainting?|Oxygen and lime juice with glucose [TOM p989]", "Three signs that need hospital care?|Seizure, vaginal bleeding and severe cramping [TOM p989]", "Why avoid morning appointments in the first trimester?|Nausea [TOM p988]", "What can stress precipitate?|Premature labor [TOM p988]"]),

    _topic("lactation", "Dental Drugs in the Nursing Mother", _SHORT, [
        "Nearly all drugs reach milk; infant gets about 1 percent of the dose (TOM p991).",
        "Choose short half-life; no sustained release; take just after nursing (TOM p991).",
        "Safe: amide anesthetics, paracetamol, penicillin, nystatin (TOM p990).",
        "Avoid tetracycline, metronidazole, ketoconazole, benzodiazepines (TOM p990).",
        "Aspirin: no feeding for 1 hour after the dose (TOM p990)."
    ], "Take the tablet right after a feed, so the peak in milk has passed by the next one (timing TOM p991; reason added).", [
        _lq([("S", "(a) Use of dental drugs by nursing mother (TB); (b) Considerations in lactation."), ("B", "(1) Dose reaching the infant; (2) Analgesic of choice in lactation; (3) Antibiotics avoided in lactation; (4) Nitrous oxide in lactation; (5) Ketoconazole in lactation.")],
            [("Drugs in milk", "Almost all drugs are excreted into the breast milk to some extent.", "TOM p991")]),
        _sec("Principles", """### Four Rules *(TOM p991)*
1. The infant takes about **1 percent** of the maternal (printed material) dose.
2. Choose drugs with a **short half-life**.
3. Avoid **sustained release** forms.
4. Take the drug **immediately after nursing**."""),
        _sec("Table 44.3", """### Acceptable or Not *(TOM p990)*

| Drug | Acceptable | Watch or do |
| :--- | :--- | :--- |
| **Amide anesthetics** | Yes | CNS changes |
| **Epinephrine** | Yes | Hyperactivity, irritability |
| **Aspirin** | With caution | No feeding for **1 hour**; chronic high dose is a problem |
| **NSAID** | With caution | Use **ibuprofen** (little in milk); avoid long acting |
| **Acetaminophen** | Yes | Small amount, peak 1 to 2 hours |
| **Opioids** | Yes | Large dose: sedation, poor feeding, constipation |
| **Penicillin, cephalosporin** | Yes | Allergy, diarrhea |
| **Erythromycin** | Yes | Diarrhea |
| **Tetracycline** | **No** | Tooth staining |
| **Clindamycin** | Yes/No | Diarrhea, pseudomembranous colitis |
| **Metronidazole** | **No** | Carcinogenic in animals |
| **Nystatin** | Yes | Not absorbed from mouth or gut |
| **Clotrimazole** | Yes | In milk; use nystatin first |
| **Ketoconazole** | **No** | Express and discard milk |
| **Acyclovir** | Yes | Concentrated in milk |
| **Nitrous oxide** | Yes | Leaves through the mother's lungs |
| **Benzodiazepines** | **No** | Sedation; infants metabolize slowly |"""),
        _sec("Viva Pearls & Must-Draw", """* **Nitrous oxide:** no in the first trimester, yes in lactation *(TOM p990)*."""),
    ], [
        _cmp("Pregnancy versus Lactation (TOM p990)", "Drug|Pregnancy|Lactation", "Aspirin|No|With caution", "Metronidazole|No|No", "Clotrimazole|No in the first trimester|Yes", "Nitrous oxide|Not in the first trimester|Yes"),
    ], "Mother nursing; clock showing tablet just after the feed; green list and red list of drugs.", [
        "How much of the mother's dose reaches the infant?|About 1 percent [TOM p991]", "Best time to take a drug when nursing?|Immediately after nursing [TOM p991]", "Which formulations are avoided?|Sustained release [TOM p991]", "Preferred half-life?|Short [TOM p991]", "NSAID of choice in lactation?|Ibuprofen [TOM p990]", "How long is feeding avoided after aspirin?|1 hour [TOM p990]", "Peak of acetaminophen in milk?|1 to 2 hours [TOM p990]", "Two antibiotics not acceptable?|Tetracycline and metronidazole [TOM p990]", "Antifungal not acceptable?|Ketoconazole [TOM p990]", "Why is nystatin safe?|It is not absorbed from the mouth or gut [TOM p990]", "Is acyclovir allowed?|Yes, though concentrated in milk [TOM p990]", "Why avoid benzodiazepines?|They sedate the infant, who metabolizes them slowly [TOM p990]", "Sign to watch for with epinephrine?|Hyperactivity or irritability [TOM p990]"]),
]
