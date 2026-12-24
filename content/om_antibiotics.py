# -*- coding: utf-8 -*-
"""
TOM Reference Chapter 37 (Antibiotics, PDF p938-949).
Every fact carries its PDF page. Doses are the book's own; doubtful ones are kept as printed and marked.
The chapter's multiple choice questions (p948-949) are not reproduced.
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
_BOOK = "### Likely Questions (The Textbook's Own Questions, TOM p949, Marked TB; Others Predicted)"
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
        "id": "om_m37_" + tid, "title": title, "badge": badge, "category": _CAT,
        "reading_time": f"{max(5, round(words / 90))} min read",
        "key_points": points, "clinical_pearl": pearl,
        "sections": [_sec(f"{i}. {s['title']}", s["content"]) for i, s in enumerate(sections, 1)],
        "comparisons": comparisons, "must_draw": must_draw, "viva_questions": _vq(*viva),
    }


_LONG, _SHORT = "15-Mark Essay Model", "Short Essay Model"

CHAPTERS = [

    _topic("classification", "Antibiotics: Definitions and Classification", _LONG, [
        "Antibiotic: a product of microorganisms that inhibits or kills others at high dilution, Waksman and Woodruff 1942 (TOM p938).",
        "Bactericidal kills, bacteriostatic stops growth (TOM p939).",
        "Classified by structure, mechanism, organism, spectrum, action, source and susceptibility (TOM p939).",
        "Cell wall: penicillin, cephalosporin, bacitracin, vancomycin, cycloserine (TOM p939).",
        "Ribosome: aminoglycosides, tetracycline, chloramphenicol, macrolide, lincomycin (TOM p939)."
    ], "Remember five targets: wall, membrane, ribosome, nucleic acid, folate pathway (TOM p939).", [
        _lq([("L", "Define antibiotic. Classify antimicrobial drugs and add a note on their mechanisms of action."), ("S", "(a) Classification of antibiotics by mechanism of action; (b) Bactericidal versus bacteriostatic drugs; (c) Antibiotics useful for orofacial infections."), ("B", "(1) Chemotherapy; (2) First miracle drug; (3) Two narrow-spectrum antibiotics; (4) Two beta-lactam antibiotics; (5) Two antimalignancy antibiotics.")],
            [("Antibiotics", "Antibiotics are chemical substances produced by microorganisms (fungi, actinomycetes, bacteria) that suppress the growth of other microorganisms and may eventually destroy them.", "TOM p938"),
             ("Antibiotic (Waksman and Woodruff, 1942)", "a chemical substance produced by microorganisms, which at a high dilution can inhibit the growth and/or multiplication or kill another microorganism.", "TOM p938"),
             ("Chemotherapy", "the use of chemical compounds in the treatment of infections, so as to destroy offending organisms or parasites without damaging the host tissues.", "TOM p938-939")]),
        _sec("Background", """### History and Purpose *(TOM p938)*
* **Alexander Fleming, 1929:** penicillin, the first "miracle drug", saved lives from pneumonia, wound sepsis and bacteremia. Most odontogenic infections are caused by penicillin-sensitive organisms.
* **Purpose:** to aid the host defenses in controlling and eliminating microbes that have temporarily overwhelmed them. The drug targets an organism whose physiology differs from the host's.
* Unit dose, interval and duration are **not yet precisely established** for most specific infections, because each is a unique host-parasite interaction.

### What Decides the Outcome *(TOM p938)*

| On the microbe's side | On the drug's and host's side |
| :--- | :--- |
| Nature and virulence of the organism | Ability of the antibiotic to penetrate the site |
| Density, growth phase, ease of developing resistance | Possibility of surgical drainage |
| Glycocalyx, which interferes with diffusion | Postantibiotic effect, adverse reactions |
| Site of infection | Efficiency of the host defenses |

**Bactericidal** agents destroy the organism; **bacteriostatic** agents inhibit its growth *(TOM p939)*."""),
        _sec("Classification by Chemical Structure", """### Fifteen Groups *(TOM p939)*

| Group | Drugs |
| :--- | :--- |
| **Sulfonamides and related** | Sulfadiazine and others; sulfones, dapsone (DDS); para-aminosalicylic acid (PAS) |
| **Diaminopyrimidines** | Trimethoprim, pyrimethamine |
| **Beta-lactams** | Penicillin, cephalosporin |
| **Tetracyclines** | Oxytetracycline, doxycycline |
| **Nitrobenzene derivative** | Chloramphenicol |
| **Aminoglycosides** | Streptomycin, gentamicin, neomycin |
| **Macrolides** | Erythromycin, oleandomycin |
| **Polypeptides** | Polymyxin B, colistin, bacitracin, tyrothricin |
| **Nitrofurans** | Nitrofurantoin, furazolidone |
| **Nitroimidazoles** | Metronidazole, tinidazole |
| **Quinolones** | Nalidixic acid, cinoxacin, rosoxacin |
| **Nicotinic acid derivatives** | Isoniazid, pyrazinamide, ethionamide |
| **Polyenes** | Nystatin, amphotericin B, hamycin |
| **Imidazoles** | Miconazole, ketoconazole, clotrimazole |
| **Others** | Rifampin, clindamycin, spectinomycin, vancomycin, lincomycin, sodium fusidate, cycloserine, viomycin, ethambutol, thiacetazone, clofazimine, griseofulvin |"""),
        _sec("Classification by Mechanism", """### Where the Drug Hits *(TOM p939)*

| Mechanism | Drugs |
| :--- | :--- |
| **Cell wall synthesis** | Penicillin, cephalosporin, bacitracin, vancomycin, cycloserine |
| **Damage to cytoplasmic membrane** | Polypeptides: polymyxins, colistin, bacitracin. Polyenes: amphotericin B, nystatin, hamycin |
| **Protein synthesis and ribosome function** | Aminoglycosides, tetracycline, chloramphenicol, macrolide, lincomycin |
| **Transcription or translation of genetic information** (misreading of mRNA code) | Quinolones, metronidazole, rifampin, ethambutol |
| **Antimetabolite action** | Sulfonamides, sulfones, PAS, trimethoprim |
| **Binding to viral enzymes for DNA synthesis** | Vidarabine, acyclovir |

(Bacitracin is printed under both wall and membrane.)"""),
        _sec("Other Classifications", """### By Organism *(TOM p939)*

| Class | Drugs |
| :--- | :--- |
| Antibacterial | Penicillin, aminoglycosides, erythromycin |
| Antifungal | Griseofulvin, amphotericin B, miconazole |
| Antiviral | Idoxuridine, acyclovir, amantadine |
| Antiprotozoal | Chloroquine, pyrimethamine, metronidazole, diloxanide |
| Antihelminthic | Mebendazole, piperazine, pyrantel, niclosamide |

### By Spectrum *(TOM p939)*
* **Narrow:** penicillin G, streptomycin, erythromycin.
* **Broad:** tetracycline, chloramphenicol.

### By Type of Action *(TOM p939)*
* **Primarily bacteriostatic:** sulfonamides, tetracycline, chloramphenicol, erythromycin, ethambutol.
* **Primarily bactericidal:** penicillins, cephalosporins, aminoglycosides, polypeptides, rifampin, cotrimoxazole, vancomycin, nalidixic acid, isoniazid.
* Static drugs may become cidal at higher concentration (**sulfonamides, erythromycin**); cidal drugs may be only static in some conditions (**cotrimoxazole, streptomycin**).

### By Source *(TOM p939)*

| Source | Drugs |
| :--- | :--- |
| Fungi | Penicillin, cephalosporin, griseofulvin |
| Bacteria | Polymyxin B, colistin, bacitracin, tyrothricin |
| Actinomycetes | Aminoglycosides, tetracyclines, chloramphenicol, macrolides, polyenes |
| Entirely chemical | Chloramphenicol |

### By Susceptible Organism *(TOM p939)*

| Effective against | Drugs |
| :--- | :--- |
| Gram-positive | Systemic: penicillins, macrolides. Topical: bacitracin |
| Gram-negative | Systemic: streptomycin and other aminoglycosides |
| Both | Systemic: ampicillin, amoxicillin, cephalosporins. Topical: neomycin, framycetin |
| Both, with **rickettsiae and chlamydia** | Tetracyclines, chloramphenicol |
| Acid-fast bacilli | Streptomycin, rifampin, kanamycin |
| Protozoa | Tetracycline |
| Fungi | Nystatin, amphotericin B, griseofulvin |
| Malignancy | Actinomycin D, mitomycin |"""),
        _sec("Viva Pearls & Must-Draw", """### Useful for Orofacial Infections *(TOM p939)*
Penicillins; cephalosporins; erythromycins; clindamycin and lincomycin; metronidazole; aminoglycosides; newer beta-lactams (**carbapenems, monobactams**); fluoroquinolones (ciprofloxacin); sulfonamides and trimethoprim."""),
    ], [
        _cmp("Bactericidal versus Bacteriostatic Drugs (TOM p939, p941)", "Point|Bactericidal|Bacteriostatic", "Effect|Kills|Inhibits growth", "Host defense|Less reliance|Must finish the work", "Speed|Faster|Slower", "After the drug has gone|Bacteria are dead|Growth resumes", "Examples|Penicillin, cephalosporin|Tetracycline, erythromycin"),
        _cmp("Narrow versus Broad Spectrum (TOM p939, p941)", "Point|Narrow|Broad", "Examples|Penicillin G, streptomycin, erythromycin|Tetracycline, chloramphenicol", "Superinfection|Less risk|More risk"),
    ], "Bacterial cell with five arrows: wall, membrane, ribosome, DNA, folate pathway; name two drugs on each.", [
        "Define an antibiotic?|A chemical substance from microorganisms that at high dilution inhibits or kills another microorganism [TOM p938]", "Who formally defined the term antibiotic, and when?|Waksman and Woodruff in 1942 [TOM p938]", "First miracle drug?|Penicillin [TOM p938]", "Define chemotherapy?|Use of chemical compounds to destroy infecting organisms without damaging the host [TOM p938]", "Bactericidal versus bacteriostatic?|Destroys the organism versus inhibits its growth [TOM p939]", "Three drugs acting on the cell wall?|Penicillin, cephalosporin and vancomycin [TOM p939]", "Three drugs acting on the ribosome?|Aminoglycosides, tetracycline and chloramphenicol [TOM p939]", "How do sulfonamides act?|As antimetabolites [TOM p939]", "Two polyenes?|Nystatin and amphotericin B [TOM p939]", "Three narrow-spectrum drugs?|Penicillin G, streptomycin and erythromycin [TOM p939]", "Two broad-spectrum drugs?|Tetracycline and chloramphenicol [TOM p939]", "Name an antibiotic made entirely by a chemical method?|Chloramphenicol [TOM p939]", "Which antibiotics come from fungi?|Penicillin, cephalosporin and griseofulvin [TOM p939]", "Antibiotics for rickettsiae and chlamydia?|Tetracyclines and chloramphenicol [TOM p939]", "Two antimalignancy antibiotics?|Actinomycin D and mitomycin [TOM p939]", "Two newer beta-lactam groups?|Carbapenems and monobactams [TOM p939]"]),

    _topic("prophylaxis", "Indications, Routes and Antibiotic Prophylaxis", _LONG, [
        "Take 1 hour before or 2 hours after a meal (TOM p940).",
        "Over one third of antibiotics are used for prophylaxis (TOM p940).",
        "Tissue level at the time of contamination: four times the MIC; stop within 4 hours (TOM p940).",
        "AHA 2002: amoxicillin 2 g one hour before; children 50 mg/kg (TOM p947).",
        "Penicillin allergy: clindamycin 600 mg (TOM p947)."
    ], "Prophylaxis works only if the drug is in the tissue before the first cut, and it is stopped soon after the last stitch (TOM p940).", [
        _lq([("S", "(a) Route of drug administration (TB); (b) Principles of prophylactic antibiotics; (c) AHA prophylaxis regimen; (d) Indications for antibiotics."), ("L", "Discuss prophylactic antibiotics in dentistry."), ("B", "(1) Drugs reducing tetracycline absorption; (2) Two advantages of prophylaxis; (3) Prophylaxis in penicillin allergy; (4) MIC multiple for prophylaxis; (5) Time limit after surgery.")]),
        _sec("Routes of Administration", """### Four Routes *(TOM p939)*
Topical or local, oral, intramuscular, intravenous. Route and time of administration decide the concentration at the site of infection.

### Food and Other Drugs *(TOM p939-940)*
* With few exceptions food **decreases** absorption. Some drugs are acid unstable and are almost completely inactivated when gastric secretion is high.
* Rule: **no sooner than 1 hour before, or at least 2 hours after, a meal**.
* **Tetracycline** absorption falls with milk, antacids with divalent and trivalent metallic cations, and iron salts."""),
        _sec("Indications", """### Therapeutic *(TOM p940)*
* Lowered host response: **diabetes mellitus, immunoglobulin deficiency, malnutrition, alcoholism**.
* Acute, severe, rapidly spreading infection.
* Pericoronitis, osteomyelitis, fracture, soft tissue wound, odontogenic infection.

### Prophylactic *(TOM p940)*
* More than **one third** of use. To prevent postoperative wound infection, and **endocarditis** in high-risk patients having any procedure likely to cause gingival bleeding."""),
        _sec("Prophylaxis: For and Against", """### Advantages and Disadvantages *(TOM p940)*

| Advantages | Disadvantages |
| :--- | :--- |
| Prevents infection | May not reduce infection |
| Less morbidity and mortality | More resistant bacteria |
| Shorter hospital stay | Delayed onset of infection |
| Lower cost; less total antibiotic use | Adverse effect on surgical technique |
| Fewer resistant bacteria, because the course is short | |

Most effective method: **"short term administrations of a narrow spectrum antibiotics"**.

### Seven Principles *(TOM p940)*
1. The operation must carry a risk of significant contamination and a high incidence of infection.
2. The likely organism must be known.
3. Its susceptibility must be known.
4. The drug must be **in the tissue at the time of contamination**, and continued **not more than 4 hours** after contamination ends.
5. Dose enough to reach **four times the MIC**.
6. Time it correctly.
7. Use the **shortest effective** exposure."""),
        _sec("Prophylactic Regimens", """### AHA 2002 as Given in the Book *(TOM p947)*

| Situation | Adult | Child | When |
| :--- | :--- | :--- | :--- |
| Oral | **Amoxicillin 2 g** | 50 mg/kg | **1 hour** before |
| IV or IM | **Ampicillin 2 g** | 50 mg/kg | **Half an hour** before |
| Allergic to penicillin | **Clindamycin 600 mg** | 50 mg/kg (as printed) | Oral 1 hour; IV or IM half an hour before |
| Others | **Clarithromycin 500 mg** | 15 mg/kg | |
| Others | **Azithromycin 500 mg** | 15 mg/kg | |

(The clindamycin child dose is printed as 50 mg/kg; published AHA tables give 20 mg/kg. That comparison is extra, not from this book, and the current guideline should be checked before use. Since 2007 the AHA limits prophylaxis to the highest-risk heart conditions, and since 2021 it no longer recommends clindamycin: also extra.)"""),
        _sec("Viva Pearls & Must-Draw", """* **Therapy** aims at 3 to 4 times the MIC, **prophylaxis** at 4 times *(TOM p940-941)*."""),
    ], [
        _cmp("Therapeutic versus Prophylactic Use (TOM p940)", "Point|Therapeutic|Prophylactic", "When|Infection present|Before contamination", "Length|Until the organism is eradicated|Not over 4 hours after contamination", "Example|Osteomyelitis|Endocarditis risk"),
        _cmp("Oral versus Parenteral Prophylaxis (TOM p947)", "Point|Oral|IV or IM", "Drug|Amoxicillin 2 g|Ampicillin 2 g", "Time before|1 hour|Half an hour"),
    ], "Time line of prophylaxis: oral dose at minus 1 hour, IV at minus half an hour, incision at zero, stop within 4 hours; dotted line at 4 x MIC.", [
        "Four routes of administration?|Topical, oral, intramuscular and intravenous [TOM p939]", "When should oral antibiotics be taken around meals?|At least 1 hour before or 2 hours after [TOM p940]", "What lowers tetracycline absorption?|Milk, antacids with metallic cations and iron salts [TOM p940]", "Which patients have a decreased host response?|Diabetics, alcoholics, the malnourished and those with immunoglobulin deficiency [TOM p940]", "What fraction of antibiotics is used for prophylaxis?|More than one third [TOM p940]", "Level needed for prophylaxis?|Four times the MIC [TOM p940]", "How long after contamination may it continue?|Not more than 4 hours [TOM p940]", "Three disadvantages of prophylaxis?|Resistant bacteria, delayed infection and adverse effect on surgical technique [TOM p940]", "Which spectrum is preferred for prophylaxis?|Narrow [TOM p940]", "Adult oral AHA dose?|Amoxicillin 2 g one hour before [TOM p947]", "Child oral dose?|50 mg/kg one hour before [TOM p947]", "Adult parenteral dose?|Ampicillin 2 g half an hour before [TOM p947]", "Adult dose in penicillin allergy?|Clindamycin 600 mg [TOM p947]", "Two other choices at 500 mg?|Clarithromycin and azithromycin [TOM p947]", "When is endocarditis prophylaxis needed?|High-risk patient and a procedure likely to cause gingival bleeding [TOM p940]"]),

    _topic("choosing", "Choosing the Appropriate Antibiotic", _LONG, [
        "Know the organism: 70 percent of odontogenic infections are mixed, 25 percent pure anaerobic (TOM p940).",
        "Early cellulitis: Streptococcus; chronic abscess: anaerobes (TOM p940).",
        "Narrowest spectrum, least toxic, bactericidal, proven, affordable (TOM p941).",
        "Ask about allergy and other drugs (TOM p941).",
        "Culture when treatment fails or the host is weak (TOM p940)."
    ], "Cellulitis is aerobic, abscess is anaerobic; the disease moves from one to the other as oxygen falls (TOM p940).", [
        _lq([("L", "Discuss the principles for choosing the appropriate antibiotic."), ("S", "(a) Microbiology of odontogenic infection; (b) Indications for culture and sensitivity; (c) Advantages of bactericidal drugs; (d) Empirical therapy."), ("B", "(1) MIC; (2) Fusobacterium with Streptococcus milleri; (3) Why narrow spectrum; (4) Drug with no activity against Streptococcus; (5) When is a newer antibiotic justified.")]),
        _sec("Identify the Organism", """### Laboratory or Empirical *(TOM p940)*
The organism is identified by isolation from pus, blood or tissue, or empirically from knowledge of the infection. Therapy is **initial** or **definitive** accordingly. Initial empirical therapy is allowed if:

1. The site and features of the infection are well defined.
2. The circumstances leading to it are well known.
3. The organisms that commonly cause it are known.

### Flora of Odontogenic Infection *(TOM p940)*

| Finding | Figure |
| :--- | :--- |
| Mixed aerobic and anaerobic | About **70 percent** |
| Pure anaerobic | **25 percent** |
| Viridans streptococci among the aerobes | About **85 percent** |
| Anaerobic gram-positive cocci (*Strep. intermedius*, *Peptostreptococcus*) | About one third of all infections |
| Gram-negative rods (*Porphyromonas, Prevotella, Fusobacterium*) | **50 percent** |

***Fusobacterium* is the most virulent**; with *Strep. milleri* it causes the most aggressive infections.

### Stage and Flora *(TOM p940)*
1. **Cellulitis:** aerobic, early stage by *Streptococcus*.
2. **More severe:** mixed.
3. **Controlled, chronic, well-circumscribed abscess:** aerobes die in the hypoxic, acidotic environment; almost always **anaerobes**. Anti-anaerobic activity is then the main goal.

### When to Culture *(TOM p940)*
Compromised defenses; no improvement after **3 days** of antibiotic; postoperative wound infection; recurrent infection; suspected actinomycosis; osteomyelitis."""),
        _sec("Sensitivity", """### Drug against Bug *(TOM p941)*

| Drug | *Streptococcus* | Major anaerobes |
| :--- | :--- | :--- |
| **Penicillin** | Excellent | Excellent |
| **Erythromycin** | Very effective | Very effective on *Peptostreptococcus*; the book adds *Fusobacterium* |
| **Clindamycin** | Very good | Very good for all five groups |
| **Cephalexin** | Moderate | Good, five groups |
| **Metronidazole** | **None** | Excellent, five groups |

* Sensitivity must be found when initial therapy fails and in postoperative wound infection.
* *Streptococcus* varies little in sensitivity. ***Staphylococcus* must be treated with susceptibility information**: penicillin G only if the test supports it, otherwise a penicillinase-resistant penicillin.
* Tests give the **MIC** and so the plasma level needed."""),
        _sec("Other Principles", """### Choose *(TOM p941)*

| Principle | Reason |
| :--- | :--- |
| **Specific, narrow spectrum** | Broad drugs make uninvolved bacteria resistant; narrow drugs lower the risk of superinfection |
| **Least toxic** | Some antibiotics also injure human cells; watch for toxicity and teach the patient to report it |
| **Patient's drug history** | A past allergy or toxic effect is likely to recur: identify the drug and the reaction, choose another; check interactions |
| **Bactericidal** | Less reliance on host resistance; kills by itself; works faster; more flexible dosage intervals |
| **Proven history of success** | Long clinical observation shows success, failure and adverse reactions |
| **Cost** | Consider compliance and maximum effectiveness |

### Newer Antibiotics *(TOM p941)*
Only when they offer a clear advantage: active where no other drug works (as **methicillin** was for penicillinase-producing *Staphylococcus*), or active at lower concentration, which reduces cost and toxicity. Reserve them for infections with proven sensitivity. Resistance grows with wide use and is slowed by limiting use."""),
        _sec("Viva Pearls & Must-Draw", """* **Static drugs work only while present:** growth resumes when they are eliminated *(TOM p941)*."""),
    ], [
        _cmp("Cellulitis versus Chronic Abscess (TOM p940)", "Point|Early cellulitis|Chronic abscess", "Flora|Streptococcus, aerobic|Anaerobes only", "Spread|Advancing|Well circumscribed", "Drug must cover|Streptococcus|Anaerobes"),
        _cmp("Penicillin versus Metronidazole (TOM p941)", "Target|Penicillin|Metronidazole", "Streptococcus|Excellent|None", "Anaerobes|Excellent|Excellent"),
    ], "Three stages along an oxygen scale: cellulitis with cocci, mixed infection, abscess with anaerobic rods; under each the drug aim.", [
        "What percent of odontogenic infections is mixed?|About 70 percent [TOM p940]", "Pure anaerobic infections?|25 percent [TOM p940]", "Main aerobe?|Viridans streptococci, about 85 percent of aerobes [TOM p940]", "Most virulent anaerobe?|Fusobacterium [TOM p940]", "Its aggressive partner?|Streptococcus milleri [TOM p940]", "Three main gram-negative rods?|Porphyromonas, Prevotella and Fusobacterium [TOM p940]", "Organism of early cellulitis?|Streptococcus [TOM p940]", "Why do aerobes die in a chronic abscess?|The environment is hypoxic and acidotic [TOM p940]", "Four situations for culture?|Weak host, no response in 3 days, recurrent infection and osteomyelitis [TOM p940]", "Which organism must be treated by susceptibility test?|Staphylococcus [TOM p941]", "Metronidazole and Streptococcus?|No activity [TOM p941]", "Why prefer a narrow spectrum?|Less resistance and less superinfection [TOM p941]", "Four advantages of bactericidal drugs?|Less reliance on the host, kill by themselves, faster and flexible intervals [TOM p941]", "Why was methicillin reserved?|For penicillinase-producing Staphylococcus with proven sensitivity [TOM p941]", "What slows resistance?|Limiting the use of the drug [TOM p941]"]),

    _topic("administration", "Administration, Effectiveness and Failure of Antibiotic Therapy", _LONG, [
        "Aim: 3 to 4 times the MIC at the site (TOM p941).",
        "Interval: four half-lives; 95 percent gone at five (TOM p941).",
        "Parenteral 5 to 6 days before changing to oral; mild cases 2 to 3 (TOM p942).",
        "Avoid combinations except in life-threatening infection, synergy or to prevent resistance (TOM p942).",
        "Response begins by the second day (TOM p942)."
    ], "Antibiotics do not drain pus: pus, dead tissue and foreign bodies need surgery (TOM p942).", [
        _lq([("L", "Discuss the principles of administration of antibiotics and the causes of failure of treatment."), ("S", "(a) Mechanisms of bacterial resistance; (b) Combination antibiotic therapy; (c) Antibiotic associated colitis; (d) Superinfection."), ("B", "(1) Define MIC; (2) Usual dosage interval; (3) Biotransformation; (4) Treatment of pseudomembranous colitis; (5) Vertical transfer.")],
            [("MIC", "Lowest concentration needed to inhibit visible growth of an organism on media after 18-24 hours of incubation", "TOM p942"),
             ("Biotransformation", "Alteration of a drug within a living organism is known as biotransformation.", "TOM p942"),
             ("Superinfection", "when the flora is altered or eliminated by an antibiotic, the pathogenic bacteria resistant to the antibiotic may cause secondary infection or superinfection.", "TOM p943")]),
        _sec("Principles of Administration", """### Proper Dose *(TOM p941)*
* At the site of infection: **3 to 4 times the MIC**. More does not help and brings toxicity.
* Higher doses may be justified when the site is cut off from blood (**abscess, non-vital tissue**), with surgery.
* **Subtherapeutic** levels mask the infection without killing; it recurs when the drug is stopped.

### Proper Interval *(TOM p941-942)*
* Usual interval: **4 x half-life**. At **5 x half-life, 95 percent** is excreted.
* Example: cefazolin half-life about 2 hours, so every **8 hours**.
* **Renal disease:** lengthen the interval, or plasma levels become toxic.

### Proper Route *(TOM p942)*
* Some infections need parenteral drugs for an adequate serum level. **Oral** absorption is the most variable; most are taken fasting.
* Long-term parenteral therapy: **IV**, since repeated IM is poorly accepted.
* Do not change to oral for at least **5 to 6 days**; in mild infection after **2 to 3 days**.

### Combination *(TOM p942)*
Avoid as a routine: it depresses normal flora and favors resistant bacteria. **Indications:**

1. Life-threatening infection of unknown cause.
2. To increase the bactericidal effect on a specific organism.
3. To prevent rapid emergence of resistant bacteria.
4. Empiric therapy when odontogenic infection reaches the **lateral and retropharyngeal spaces** with aerobes and anaerobes."""),
        _sec("What Affects the Result", """### Factors *(TOM p942)*

| Factor | Effect |
| :--- | :--- |
| **Age of infection** | Old, established infection grows slowly; both static and cidal drugs work less |
| **Size or extent** | More bacteria need a higher concentration |
| **Type** | Pus, necrotic tissue, foreign body and avascular abscess need **prompt surgery** too |
| **Resistance** | See the table below |
| **Compliance** | Early stopping favors resistant organisms; vital with bacteriostatic drugs |
| **Concentration at the site** | Must exceed the MIC |
| **Metabolism and excretion** | Decide how long the level lasts and so the interval |

### Six Mechanisms of Resistance *(TOM p942)*

| Mechanism | Example |
| :--- | :--- |
| Decreased permeability of the membrane | Ampicillin |
| Inactivation by bacterial enzyme | Beta-lactamase on some penicillins |
| Altered receptor site | Erythromycin, ribosomal binding site |
| Alternative metabolic pathway | Sulfonamide |
| Increased elimination from the cell | Fluoroquinolones |
| Mutation, passed to the next generation (**vertical transfer**) | Spontaneous, **not caused by exposure** to the antibiotic |

### Fate of the Drug *(TOM p942)*
1. Metabolic degradation by enzymes (oxidation, reduction, hydrolysis).
2. Spontaneous change into other substances.
3. Excretion unchanged.

**Kidney:** penicillins, cephalosporins, aminoglycosides, polymyxins. **Liver:** the others, to varying degree."""),
        _sec("Monitoring and Failure", """### Response *(TOM p942)*
Begins by the **second day** as a feeling of well-being. Objective signs: fall in temperature, swelling and pain, and less trismus. Continue until the bacteria are eradicated.

### If It Fails, Check *(TOM p942-943)*
Route, dose, compliance, correct antibiotic; consider surgery.

| Cause of failure | Details |
| :--- | :--- |
| Surgery | Inadequate |
| Host | Depressed defenses |
| Foreign body | Present |
| Antibiotic | Not reaching the infection, dose inadequate, wrong bacterial diagnosis, wrong drug |"""),
        _sec("Adverse Reactions", """### Hypersensitivity and Toxicity *(TOM p943)*
* **15 to 20 percent** of hospitalized patients have adverse reactions.
* Hypersensitivity can occur with all, commonest with **penicillins and cephalosporins**: type I anaphylaxis; milder edema, urticaria, itching; or delayed, with only low-grade fever. Treatment of anaphylaxis must be rapid and intense.
* Toxicity rises with the level: avoid excessive dose.

### Antibiotic Associated Colitis *(TOM p943)*

| Point | Details |
| :--- | :--- |
| **Drugs** | Almost all except **aminoglycosides**; commonest are **clindamycin, ampicillin-amoxicillin, cephalosporins** |
| **Cause** | Toxins of ***Clostridium difficile*** overgrowing in altered flora: pseudomembranous colitis |
| **Features** | Profuse watery diarrhea, may be bloody; cramps, pain, fever, leukocytosis |
| **Treatment** | Stop the antibiotic; give an anticlostridial drug such as **vancomycin** |

### Superinfection *(TOM p943)*
Oral **candidiasis**, mainly from penicillins; secondary **pneumonia** in hospital with broad-spectrum drugs. Follow up regularly."""),
        _sec("Viva Pearls & Must-Draw", """* **Second day without improvement:** think of surgery before a second antibiotic *(TOM p942)*."""),
    ], [
        _cmp("Allergy versus Toxicity (TOM p943)", "Point|Allergy|Toxicity", "Dose related|No (extra)|Yes", "Typical drugs|Penicillin, cephalosporin|Those that injure human cells", "Prevention|History|Avoid excess dose"),
        _cmp("Primary Drug Failure versus Surgical Failure (TOM p942-943)", "Point|Drug|Surgical", "Fault|Wrong drug, dose or route|Pus or foreign body left", "Answer|Culture, change drug|Drain or remove"),
    ], "Curve of plasma level against time: MIC line, therapeutic band at 3 to 4 x MIC, toxic zone above, doses at every 4 half-lives.", [
        "Therapeutic concentration at the site?|3 to 4 times the MIC [TOM p941]", "Define MIC?|Lowest concentration that inhibits visible growth after 18 to 24 hours of incubation [TOM p942]", "Usual dosage interval?|Four times the half-life [TOM p941]", "How much drug is gone after five half-lives?|95 percent [TOM p941]", "Interval for cefazolin?|8 hours [TOM p941]", "Change in renal disease?|Longer intervals [TOM p942]", "How long before changing from parenteral to oral?|5 to 6 days, or 2 to 3 in mild infection [TOM p942]", "Danger of a subtherapeutic dose?|It masks the infection, which later recurs [TOM p941]", "Three indications for combination therapy?|Life-threatening infection of unknown cause, synergy and prevention of resistance [TOM p942]", "How do bacteria resist fluoroquinolones?|By expelling the drug [TOM p942]", "How do they resist erythromycin?|By changing the ribosomal binding site [TOM p942]", "Is mutation caused by exposure to the drug?|No, it is spontaneous [TOM p942]", "When does response begin?|By the second day [TOM p942]", "Organism of pseudomembranous colitis?|Clostridium difficile [TOM p943]", "Which group does not cause antibiotic colitis?|Aminoglycosides [TOM p943]", "Treatment of antibiotic colitis?|Stop the drug and give vancomycin [TOM p943]", "Common oral superinfection?|Candidiasis [TOM p943]", "Which antibiotics leave mainly by the kidney?|Penicillins, cephalosporins, aminoglycosides and polymyxins [TOM p942]"]),

    _topic("penicillins", "Penicillins", _LONG, [
        "Nucleus 6-APA: thiazolidine ring fused with a beta-lactam ring (TOM p943).",
        "Commercial source: Penicillium chrysogenum (TOM p943).",
        "Amoxicillin 250 to 500 mg three times daily; blood level twice that of ampicillin (TOM p944).",
        "Allergy in 0.6 to 10 percent, Idsoe (TOM p944).",
        "Do not mix with aminoglycosides (TOM p944)."
    ], "Allergy to one penicillin is allergy to all, with a raised risk for cephalosporins (TOM p944).", [
        _lq([("L", "Classify penicillins. Describe their action, dose, uses in dentistry and adverse reactions."), ("S", "(a) Amoxicillin; (b) Penicillinase-resistant penicillins; (c) Penicillin allergy; (d) Extended-spectrum penicillins."), ("B", "(1) 6-APA; (2) Augmentin; (3) Penicillin V; (4) Dose of cloxacillin; (5) Rash of ampicillin.")]),
        _sec("Source and Structure", """### Chemistry *(TOM p943)*
* First extracted in **1928** from ***Penicillium notatum***; a mutant of ***P. chrysogenum*** gives the highest yield and is used commercially.
* Beta-lactam family: penicillin, cephalosporin, cephamycin, monobactams, carbapenems.
* **Nucleus: 6-aminopenicillanic acid (6-APA)** = thiazolidine ring + beta-lactam ring; the beta-lactam ring is essential for activity.
* The **acyl side chain** decides stability to gastric acid and to **penicillinase (beta-lactamase)**, and absorption.
* Beta-lactamase producers: *Staphylococcus aureus, Pseudomonas, Enterobacter*.
* First identified: benzyl penicillin (G). Phenoxyacetic acid added to the culture gives **phenoxymethyl penicillin (V)**. Penicillins are bactericidal."""),
        _sec("Classification", """### Five Groups *(TOM p943)*

| Group | Drugs |
| :--- | :--- |
| **Natural** | Penicillin G (benzyl), procaine penicillin G, benzathine penicillin |
| **Semisynthetic, acid resistant** | Phenoxymethyl penicillin (V), phenoxyethyl penicillin (phenethicillin) |
| **Semisynthetic, penicillinase resistant** | Acid labile: methicillin, nafcillin, cloxacillin, dicloxacillin. Acid resistant: flucloxacillin |
| **Gram-positive and gram-negative** | Ampicillin, amoxicillin |
| **Extended spectrum** | Carboxypenicillins: carbenicillin, ticarcillin. Ureidopenicillin: piperacillin. Amidinopenicillin: mecillinam |
| **With beta-lactamase inhibitor** | Amoxicillin + clavulanic acid (**Augmentin**); ticarcillin + clavulanic acid (**Timentin**) |"""),
        _sec("Common Drugs", """### Three to Compare *(TOM p943-944)*

| Point | Cloxacillin | Ampicillin | Amoxicillin |
| :--- | :--- | :--- | :--- |
| **Activity** | Penicillinase resistant; weaker than penicillin G, so combined with ampicillin or amoxicillin | Gram-positive and negative; better than benzyl penicillin on gram-negative, less on gram-positive cocci; destroyed by penicillinase | Broad; advantages over ampicillin |
| **Absorption** | Food interferes; high level in kidney and liver; **90 to 95 percent** protein bound | Incomplete; food does not interfere; peak 2 hours oral, 1 hour IM | Food does not interfere; blood level **twice** that of ampicillin |
| **Dose** | 0.5 to 1 g four times daily, then 250 mg four times daily, 1 hour before or 2 hours after meals; IM or slow IV 250 to 500 mg 4 to 6 hourly | **250 to 500 mg 6 hourly**; up to 1 g four times daily; high IM or IV dose in meningitis and bacterial endocarditis | **250 to 500 mg three times daily**; also IV, IM |
| **Adverse** | | Maculopapular rash, not urticarial; diarrhea | Less rash and diarrhea |"""),
        _sec("Newer Penicillins", """### Points on Each *(TOM p944)*

| Drug | Points |
| :--- | :--- |
| **Azlocillin** | Acyl ampicillin, more potent in vitro than carboxypenicillins; *Pseudomonas aeruginosa* and **enterococci** |
| **Dicloxacillin** | Narrow; gram-positive, including beta-lactamase producers; capsules 250, 500 mg; vials 500, 1000 mg |
| **Flucloxacillin** | Narrow; interchangeable with dicloxacillin; capsules 250, 500 mg, suspension 125 or 250 mg in 5 mL, vials 250, 500, 1000 mg; the book says it is no longer recommended against beta-lactamase producers |
| **Mecillinam** | Binds **penicillin binding protein 2**; gram-negative only; urinary infection, typhoid, paratyphoid |
| **Nafcillin** | Beta-lactamase resistant; staphylococci |
| **Oxacillin** | Penicillinase resistant; oxacillin-resistant *S. aureus* is emerging |
| **Piperacillin** | Ureidopenicillin, with tazobactam; *Pseudomonas*, anaerobes; **not oral**; IV every 6 or 8 hours |
| **Ticarcillin** | Carboxypenicillin, with clavulanate; *Pseudomonas*; not oral; **3.5 g four times daily** |"""),
        _sec("Allergy and Interactions", """### Adverse Reactions *(TOM p944)*
* Among the **least toxic** antibiotics; **hypersensitivity** is by far the commonest reaction: **0.6 to 10 percent (Idsoe)**.
* Rash, urticaria, fever, bronchospasm, vasculitis, serum sickness, exfoliative dermatitis, anaphylaxis. Mild: head and neck rash, facial swelling. Severe: swollen, tender joints. IV gives the more severe reactions; anaphylaxis can kill.
* Penicillin G in solution becomes **more allergenic** (breakdown products, polymers): use **freshly prepared** solutions.
* Broad-spectrum drugs alter flora: superinfection, fungal infection, pseudomembranous colitis.

### Interaction *(TOM p944)*
Not with **aminoglycosides**: penicillin may inactivate them."""),
        _sec("Viva Pearls & Must-Draw", """* **Clavulanic acid** guards the beta-lactam ring from the enzyme *(TOM p943)*."""),
    ], [
        _cmp("Ampicillin versus Amoxicillin (TOM p943-944)", "Point|Ampicillin|Amoxicillin", "Absorption|Incomplete|Twice the blood level", "Dose|250 to 500 mg, 6 hourly|250 to 500 mg, three times daily", "Rash and diarrhea|Common|Less"),
        _cmp("Penicillin G versus Penicillin V (TOM p943)", "Point|G|V", "Name|Benzyl|Phenoxymethyl", "Origin|Natural|Semisynthetic", "Gastric acid|Unstable (implied)|Resistant"),
    ], "6-APA nucleus: five-sided thiazolidine ring joined to the square beta-lactam ring, side chain at the left, arrow of beta-lactamase breaking the square.", [
        "Nucleus of penicillin?|6-aminopenicillanic acid [TOM p943]", "Two rings of the nucleus?|Thiazolidine and beta-lactam [TOM p943]", "Which ring is essential for activity?|The beta-lactam ring [TOM p943]", "Mold used commercially?|Penicillium chrysogenum [TOM p943]", "What does the side chain decide?|Stability to gastric acid and penicillinase [TOM p943]", "Three natural penicillins?|Penicillin G, procaine penicillin and benzathine penicillin [TOM p943]", "Two acid-resistant penicillins?|Penicillin V and phenethicillin [TOM p943]", "What is Augmentin?|Amoxicillin with clavulanic acid [TOM p943]", "What is Timentin?|Ticarcillin with clavulanic acid [TOM p943]", "Dose of amoxicillin?|250 to 500 mg three times daily [TOM p944]", "Dose of ampicillin?|250 to 500 mg 6 hourly [TOM p943]", "Type of rash with ampicillin?|Maculopapular [TOM p943]", "Why is cloxacillin given with ampicillin?|To enhance synergism, as it is weak but penicillinase resistant [TOM p943]", "Frequency of penicillin allergy?|0.6 to 10 percent [TOM p944]", "Why use fresh solutions of penicillin G?|It becomes more allergenic on standing [TOM p944]", "Penicillins against Pseudomonas?|Piperacillin, ticarcillin and azlocillin [TOM p944]", "Which penicillin binds PBP2?|Mecillinam [TOM p944]", "Which drugs should not be combined with penicillin?|Aminoglycosides [TOM p944]"]),

    _topic("cephalosporins", "Cephalosporins", _LONG, [
        "From Cephalosporium acremonium, Brotzu 1945; nucleus 7-ACA (TOM p944).",
        "Bactericidal: block cell wall synthesis (TOM p944).",
        "Later generations: less gram-positive, more gram-negative action (TOM p945).",
        "Cefepime is fourth, ceftobiprole fifth generation (TOM p945).",
        "Some newer ones react with alcohol (TOM p945)."
    ], "Cephalexin for minor gram-positive infection, third generation for gram-negative bacilli (TOM p945).", [
        _lq([("S", "(a) Cephalosporin (TB); (b) Generations of cephalosporins; (c) Adverse reactions of cephalosporins."), ("L", "Classify cephalosporins and describe their activity, doses and adverse reactions."), ("B", "(1) Source of cephalosporin; (2) First cephalosporin in practice; (3) Effect of probenecid; (4) Dose of cefadroxil; (5) Two fourth and fifth generation drugs.")]),
        _sec("Source and Action", """### Basics *(TOM p944)*
* **Prof. G. Brotzu, 1945**, isolated the fungus ***Cephalosporium acremonium***.
* Nucleus: **7-aminocephalosporanic acid**, close to 6-APA.
* Wide range against gram-positive and gram-negative bacteria; **inhibit cell wall synthesis; bactericidal**.
* Oral or IV (IM is painful). Eliminated mainly by the **kidney**; **probenecid** blocks tubular secretion and raises the plasma level."""),
        _sec("Generations", """### Five Generations *(TOM p945)*

| Generation | Activity | Examples |
| :--- | :--- | :--- |
| **First** | Penicillin-sensitive and resistant staphylococci, pneumococci, streptococci, common gram-negatives; **not anaerobes** | **Cephalothin** (first in practice), cephacetrile, cefazolin, cephaloglycin (first oral), cephalexin (more stable, better absorbed), cephatrizine (more gram-negative action) |
| **Second** | Wide range of gram-negative bacilli, especially beta-lactamase producers; less on wound pathogens | Cefaclor, cefuroxime (generation not stated in the book) |
| **Third** | Poor on gram-positive cocci; best on gram-negative bacilli | Ceftazidime, cefsulodin, **ceftriaxone (once a day)** |
| **Fourth** | Resists some beta-lactamases; streptococci, methicillin-sensitive staphylococci; serious gram-negative infection including CNS | **Cefepime 2 g IV twice daily** |
| **Fifth** | Severe infection | **Ceftobiprole** |"""),
        _sec("Doses", """### Individual Drugs *(TOM p945)*

| Drug | Feature | Dose |
| :--- | :--- | :--- |
| **Cefazolin** | Higher, longer blood level; half-life 2 hours | 0.25 g 8 hourly (mild), 1 g 6 hourly (severe), IM or IV |
| **Cephalexin** | Oral; gram-positive cocci, *E. coli*, *Klebsiella* | 0.25 to 1 g, 6 to 8 hourly; child 25 to 100 mg/kg/day |
| **Cefadroxil** | Good tissue penetration, sustained action | 0.5 to 1 g twice daily |
| **Cefaclor** | Oral; *H. influenzae*, *E. coli* | 125 to 250 mg daily (as printed) |
| **Cefuroxime** | Ampicillin-resistant *H. influenzae*; good CSF level | 0.75 to 1.5 g IM 8 hourly |
| **Cefixime** | Oral; enterobacteria | 200 to 400 mg twice daily |
| **Ceftobiprole** | IV only; not licensed in children | 500 mg every 8 hours |"""),
        _sec("Adverse Reactions", """### Watch For *(TOM p944-945)*
* **Allergy:** rash, fever, serum sickness, rarely anaphylaxis.
* Eosinophilia, neutropenia, transient splenomegaly, raised SGOT.
* **Disulfiram-like** effect with alcohol (some newer drugs).
* Tables add: GI upset, raised SGPT, candidiasis; contraindicated in renal failure *(TOM p947)*; cephaloridine with ethacrynic acid or furosemide is nephrotoxic *(TOM p948)*."""),
        _sec("Viva Pearls & Must-Draw", """* **Anaerobes:** the first generation is said not to be effective *(TOM p945)*, yet cephalexin is called good against five anaerobic groups *(TOM p941)*."""),
    ], [
        _cmp("First versus Third Generation (TOM p945)", "Point|First|Third", "Gram-positive cocci|Good|Poor", "Gram-negative bacilli|Common ones|More active", "Example|Cephalexin|Ceftriaxone"),
        _cmp("Penicillin versus Cephalosporin (TOM p943-944)", "Point|Penicillin|Cephalosporin", "Nucleus|6-APA|7-ACA", "Source|Penicillium|Cephalosporium acremonium", "Action|Cell wall|Cell wall"),
    ], "Staircase of five generations with one drug on each step; gram-positive bar falling and gram-negative bar rising.", [
        "Who isolated the source fungus?|Prof. G. Brotzu in 1945 [TOM p944]", "Name the fungus?|Cephalosporium acremonium [TOM p944]", "Nucleus?|7-aminocephalosporanic acid [TOM p944]", "Mechanism?|Inhibit bacterial cell wall synthesis [TOM p944]", "First cephalosporin in medical practice?|Cephalothin [TOM p945]", "First orally active one?|Cephaloglycin [TOM p945]", "Third generation drug given once a day?|Ceftriaxone [TOM p945]", "A fourth generation drug and its dose?|Cefepime, 2 g IV twice daily [TOM p945]", "A fifth generation drug?|Ceftobiprole [TOM p945]", "Dose of cephalexin?|0.25 to 1 g every 6 to 8 hours [TOM p945]", "Dose of cefadroxil?|0.5 to 1 g twice daily [TOM p945]", "Dose of cefixime?|200 to 400 mg twice daily [TOM p945]", "Effect of probenecid?|Raises the plasma level by blocking tubular secretion [TOM p944]", "Effect with alcohol?|Disulfiram-like reaction with some newer drugs [TOM p945]", "Half-life of cefazolin?|2 hours [TOM p945]", "Which route is painful?|Intramuscular [TOM p944]"]),

    _topic("membrane_agents", "Agents Acting on the Cell Membrane: Polymyxins and Polyenes", _SHORT, [
        "Membrane damage is usually lethal, but not selective (TOM p945).",
        "Polymyxins: antibacterial; polyenes: antifungal (TOM p945).",
        "Polyenes bind sterols; the membrane leaks (TOM p945).",
        "Reversible binding: static, potassium loss; irreversible: cidal (TOM p945).",
        "Host cholesterol explains the toxicity (TOM p945)."
    ], "Fungi have sterols, so do we: that is why amphotericin hurts the patient as well (TOM p945).", [
        _lq([("L", "Describe antimicrobial agents that act on the cell membrane."), ("S", "(a) Polyenes; (b) Amphotericin B; (c) Toxic effects of systemic polyenes."), ("B", "(1) Two classes of membrane agents; (2) Use of polymyxins; (3) Sterol binding; (4) Forms of amphotericin B; (5) Local use of nystatin.")]),
        _sec("Role of the Membrane", """### Why It Matters *(TOM p945)*
The cytoplasmic membrane has selective permeability and controls entry and exit by specific transport. It serves DNA replication and cell wall synthesis. Damage is usually lethal, but these antibiotics lack selective toxicity and are **equally destructive to bacterial and mammalian cells**."""),
        _sec("Two Classes", """### Polymyxins and Polyenes *(TOM p945)*

| Class | Active against | Use |
| :--- | :--- | :--- |
| **Polymyxins** | Bacteria | Only gram-negative bacteria resistant to multiple antibiotics, because of host toxicity |
| **Polyenes** | Yeasts and fungi; no antibacterial action except some *Mycoplasma* | Candidal infection |

### Action of Polyenes *(TOM p945)*
Bind to **sterols** of the plasma membrane, alter permeability, essential metabolites leak, the cell dies.

| Binding | Effect |
| :--- | :--- |
| **Reversible** | Growth inhibited; **potassium lost** (fungistatic) |
| **Irreversible**, at high concentration | Cell death (fungicidal) |"""),
        _sec("Toxicity and Use", """### Toxic Effects *(TOM p945)*
Mammalian membranes contain **cholesterol**: headache, fever, chills, muscle and joint pain, nausea, vomiting, **nephrotoxicity, neurotoxicity, hepatotoxicity**, allergy.

### Use *(TOM p945)*
* Parenteral only in **serious** infection.
* **Amphotericin B:** lotion, cream or ointment for skin candidiasis; **lozenges** for oral candidiasis.
* **Nystatin:** paint or lozenges locally."""),
        _sec("Viva Pearls & Must-Draw", """* Full antifungal drugs are in TOM Chapter 46 *(TOM p1000)*."""),
    ], [
        _cmp("Polymyxins versus Polyenes (TOM p945)", "Point|Polymyxins|Polyenes", "Target|Bacteria|Fungi", "Example|Polymyxin B, colistin|Amphotericin B, nystatin"),
        _cmp("Two Types of Sterol Binding (TOM p945)", "Point|Fungistatic|Fungicidal", "Binding|Reversible|Irreversible", "Dose|Low|High", "Effect|Potassium loss|Cell death"),
    ], "Membrane of the fungus with sterol studs; polyene molecules form a pore and potassium ions leak out.", [
        "Two classes acting on the membrane?|Polymyxins and polyenes [TOM p945]", "Why are they toxic?|They do not show selective toxicity [TOM p945]", "When are polymyxins used?|Gram-negative bacteria resistant to multiple antibiotics [TOM p945]", "What do polyenes bind?|Sterols of the plasma membrane [TOM p945]", "Result of binding?|Leakage of essential metabolites and cell death [TOM p945]", "Which ion is lost first?|Potassium [TOM p945]", "Is fungistatic binding reversible?|Yes [TOM p945]", "Why are human cells affected?|They contain cholesterol [TOM p945]", "Three organ toxicities?|Kidney, nerve and liver [TOM p945]", "Form of amphotericin B for oral candidiasis?|Lozenges [TOM p945]", "Local forms of nystatin?|Paint and lozenges [TOM p945]", "Do polyenes kill bacteria?|No, except some Mycoplasma [TOM p945]"]),

    _topic("nitroimidazoles", "Metronidazole and Other Nitroimidazoles", _LONG, [
        "Active only against anaerobes and protozoa (TOM p945).",
        "Reduced at the 5-nitro position; products damage DNA (TOM p945).",
        "80 percent absorbed; urine turns red-brown (TOM p946).",
        "No alcohol during therapy and one day after (TOM p946).",
        "200 to 400 mg three times daily (TOM p946)."
    ], "Metronidazole with amoxicillin is the pair for Aa-associated periodontitis (TOM p946).", [
        _lq([("L", "Describe the mechanism, uses in dentistry, dose, adverse effects and interactions of metronidazole."), ("S", "(a) Metronidazole; (b) Metronidazole and alcohol; (c) Nitroimidazoles in periodontitis."), ("B", "(1) Five nitroimidazoles; (2) Color of urine; (3) Interaction with warfarin; (4) Two severe rare reactions; (5) Dose of tinidazole.")]),
        _sec("Drugs and Mechanism", """### Group *(TOM p945)*
Metronidazole, nimorazole, tinidazole, secnidazole, ornidazole.

### Mechanism *(TOM p945)*
1. The drug enters an **anaerobic** organism.
2. It is **reduced at the 5-nitro position**; aerobes lack this pathway.
3. Short-lived cytotoxic intermediates react with **DNA**.
4. The cell dies.

The mechanism is called not clear; the older theory of a pathway found only in obligate anaerobes has been replaced by this one. Mammalian liver microsomes can also reduce the drug, which may explain **carcinogenicity in rodents**."""),
        _sec("Uses and Kinetics", """### Use in Dentistry *(TOM p945-946)*
* Obligate anaerobes of the mouth, bowel and female genital tract.
* **Periodontitis:** high activity on gram-negative anaerobic bacilli.
* With **amoxicillin or Augmentin**: juvenile and adult periodontitis, and ***A. actinomycetemcomitans*** associated disease.
* Table 37.1: ulcerative gingivitis, periodontitis, **ANUG** *(TOM p947)*.

### Kinetics *(TOM p946)*
Rapid, almost complete (**80 percent**) absorption from the small bowel; food has no effect; metabolized in the **liver**; metabolites in urine give a **deep red-brown color**. Crosses the placenta and enters milk."""),
        _sec("Dose and Safety", """### Dose *(TOM p946-947)*

| Drug | Dose |
| :--- | :--- |
| **Metronidazole tablet** | **200 or 400 mg three times daily** |
| **IV** | 500 mg three times daily |
| **Suspension** | 200 mg per 5 mL |
| **Tinidazole, secnidazole, ornidazole** | Longer half-life; **500 mg twice daily** for periodontal infection |

### Adverse Reactions *(TOM p946)*
* Common: nausea, anorexia, abdominal pain, **metallic taste**; glossitis *(TOM p947)*.
* Rare, severe: **epileptic seizures, peripheral neuropathy**.
* Tumors in animals, not in clinical practice; still **not in pregnancy or nursing**. Also avoided in neurological disease (printed neuralgic) and blood dyscrasias *(TOM p947)*.

### Interactions *(TOM p946)*

| With | Effect |
| :--- | :--- |
| **Alcohol** | **Antabuse-like** reaction from acetaldehyde: cramps, nausea, vomiting, headache, flushing. Avoid until at least **one day** after |
| **Disulfiram within 2 weeks** | Toxic psychosis in alcoholics |
| **Warfarin, coumarins** | Anticoagulant effect increased |"""),
        _sec("Viva Pearls & Must-Draw", """* **It misses *Streptococcus*** *(TOM p941)*; so it is not used alone in early cellulitis (inference)."""),
    ], [
        _cmp("Metronidazole versus Tinidazole (TOM p946)", "Point|Metronidazole|Tinidazole", "Half-life|Shorter|Longer", "Dose|200 to 400 mg three times daily|500 mg twice daily"),
        _cmp("Metronidazole versus Ciprofloxacin (TOM p945-946)", "Point|Metronidazole|Ciprofloxacin", "Anaerobes|Excellent|Most resistant", "Gram-negative aerobes|No action|Excellent", "Target|DNA, by reduced products|DNA gyrase"),
    ], "Anaerobic cell: drug enters, 5-nitro group is reduced, sparks break the DNA; beside it a crossed-out glass of alcohol.", [
        "Name four nitroimidazoles?|Metronidazole, tinidazole, secnidazole and ornidazole [TOM p945]", "Which organisms does it act on?|Anaerobes and protozoa [TOM p945]", "Where is the drug reduced?|At the 5-nitro position [TOM p945]", "What do its products damage?|DNA [TOM p945]", "Oral absorption?|About 80 percent [TOM p946]", "Does food matter?|No [TOM p946]", "Color of the urine?|Deep red-brown [TOM p946]", "Tablet dose?|200 to 400 mg three times daily [TOM p946]", "IV dose?|500 mg three times daily [TOM p946]", "Dose of tinidazole in periodontal infection?|500 mg twice daily [TOM p946]", "Cause of the alcohol reaction?|Accumulation of acetaldehyde [TOM p946]", "How long after therapy must alcohol be avoided?|At least one day [TOM p946]", "Effect on warfarin?|Potentiates it [TOM p946]", "Two rare severe reactions?|Epileptic seizures and peripheral neuropathy [TOM p946]", "Partner drugs in periodontitis?|Amoxicillin or Augmentin [TOM p946]", "Use in pregnancy?|Not given [TOM p946]"]),

    _topic("quinolones", "Quinolones", _LONG, [
        "Synthetic, so not true antibiotics; prototype nalidixic acid, 1964 (TOM p946).",
        "Block DNA gyrase (TOM p946).",
        "Ciprofloxacin: first oral broad-spectrum drug good for Pseudomonas (TOM p946).",
        "Most anaerobes are resistant (TOM p946).",
        "Not in pregnancy, nursing or before puberty (TOM p946)."
    ], "Not a routine dental drug: oral flora resist it and it is costly (TOM p946).", [
        _lq([("L", "Describe quinolones: mechanism, uses, dose, adverse effects and interactions."), ("S", "(a) Ciprofloxacin; (b) Drug interactions of quinolones; (c) Why quinolones are not routine in dentistry."), ("B", "(1) Prototype quinolone; (2) DNA gyrase; (3) Effect on theophylline; (4) Dose of ofloxacin; (5) Contraindications.")]),
        _sec("Drugs and Mechanism", """### Group *(TOM p946)*
1,8-naphthyridine derivatives, **synthetic**. **Nalidixic acid (1964)** is the prototype. Second generation: ciprofloxacin (fluorinated carboxylic derivative), norfloxacin, ofloxacin, pefloxacin, amifloxacin, lomefloxacin, levofloxacin, gatifloxacin.

### Mechanism *(TOM p946)*
* **DNA gyrase** coils the long bacterial chromosome to fit the cell. Quinolones block it, so the DNA loses its spatial arrangement and cannot be transcribed.
* Bactericidal only when RNA and protein synthesis continue: protein is made, DNA is not, and **cell division stops**."""),
        _sec("Ciprofloxacin", """### Activity *(TOM p946)*
* First **oral** broad-spectrum agent with good activity on ***Pseudomonas aeruginosa***.
* Excellent on gram-negatives, including those resistant to third generation cephalosporins, broad penicillins and newer aminoglycosides; good on gram-positives; useful in mixed infection.
* **Most anaerobes are resistant.**
* No cross-reaction with most antibiotics; **additive** with beta-lactams, aminoglycosides, clindamycin, metronidazole.
* Table 37.1 indications: osteomyelitis, ANUG, joint infection, recurrent periodontitis *(TOM p947)*."""),
        _sec("Dose and Safety", """### Dose *(TOM p946)*

| Drug | Oral | IV |
| :--- | :--- | :--- |
| **Ciprofloxacin** | **250 or 500 mg twice daily** | 200 or 400 mg twice daily over 30 to 60 minutes |
| **Ofloxacin** | 200 to 400 mg once daily, morning | 200 to 400 mg once or twice daily |
| **Lomefloxacin** | 400 mg once daily | 400 mg |
| **Pefloxacin** | 400 mg twice daily | 400 mg twice daily over 1 hour |
| **Sparfloxacin** | 200 to 400 mg once or twice daily | |

### Adverse Reactions *(TOM p946-947)*
Well tolerated. Rarely nausea, headache, vomiting, diarrhea, **photosensitivity**, rash; table adds arthritis and restlessness. Enters milk, may cross the placenta: **not in pregnancy or nursing except severe infection; not before puberty**; table adds the elderly.

### Interactions *(TOM p946)*

| With | Effect |
| :--- | :--- |
| **Theophylline, caffeine** | Their metabolism is blocked: toxicity |
| **Antacids with Mg, Al, Ca; zinc multivitamins; iron** | Less ciprofloxacin absorbed |
| **Warfarin, coumarins** | Effect increased |"""),
        _sec("Viva Pearls & Must-Draw", """* **Resistance does develop**, so routine use is discouraged *(TOM p946)*."""),
    ], [
        _cmp("Nalidixic Acid versus Ciprofloxacin (TOM p946)", "Point|Nalidixic acid|Ciprofloxacin", "Generation|Prototype, 1964|Second, fluorinated", "Target|DNA gyrase|DNA gyrase"),
        _cmp("True Antibiotic versus Synthetic Antibacterial (TOM p938, p946)", "Point|Antibiotic|Quinolone", "Made by|Microorganisms|Chemist", "Example|Penicillin|Ciprofloxacin"),
    ], "Long loop of DNA being coiled by gyrase; a quinolone blocks the enzyme and the loop lies open; side box of three interactions.", [
        "Why are quinolones not true antibiotics?|They are synthetic [TOM p946]", "Prototype and year?|Nalidixic acid, 1964 [TOM p946]", "Target enzyme?|DNA gyrase [TOM p946]", "Function of the enzyme?|Coils the long chromosome to fit into the cell [TOM p946]", "Are they bactericidal?|Yes, if RNA and protein synthesis continue [TOM p946]", "Special organism covered by ciprofloxacin?|Pseudomonas aeruginosa [TOM p946]", "Anaerobes and ciprofloxacin?|Most are resistant [TOM p946]", "Oral dose of ciprofloxacin?|250 or 500 mg twice daily [TOM p946]", "Oral dose of ofloxacin?|200 to 400 mg once daily [TOM p946]", "Skin reaction to light?|Photosensitivity [TOM p946]", "Three patients who should not receive it?|Pregnant women, nursing mothers and prepubertal children [TOM p946]", "Effect on theophylline?|Its metabolism is inhibited, so toxicity [TOM p946]", "What lowers its absorption?|Antacids, zinc and iron [TOM p946]", "Effect on warfarin?|Enhanced [TOM p946]", "Two reasons against routine dental use?|Resistance of oral flora and cost [TOM p946]"]),

    _topic("local_therapy", "Local Antimicrobial Therapy in Periodontitis", _LONG, [
        "Key pathogens: Aa, T. forsythia, P. gingivalis (TOM p946).",
        "Local delivery spares the rest of the body (TOM p946).",
        "Personal or professional; non-sustained or sustained (TOM p947).",
        "Irrigants should kill within 5 minutes (TOM p947).",
        "Serum protein may inactivate chlorhexidine in the pocket (TOM p947)."
    ], "Substantivity is the difference: povidone-iodine washes away, tetracycline sticks to the root (TOM p947).", [
        _lq([("S", "(a) Local antimicrobial therapy in dentistry (TB); (b) Subgingival irrigation; (c) Key periodontal pathogens."), ("L", "Discuss local antimicrobial therapy in periodontitis with its classification and agents."), ("B", "(1) Substantivity; (2) Non-sustained delivery; (3) Agent that kills in 5 minutes; (4) Systemic versus local delivery; (5) Two agents potentiated by hydrogen peroxide.")]),
        _sec("Organisms", """### Periodontal Pathogens *(TOM p946)*

| Evidence | Organisms |
| :--- | :--- |
| **Key** | *Actinobacillus actinomycetemcomitans* (Aa), *Tannerella forsythensis*, *Porphyromonas gingivalis* |
| **Moderate** | *Prevotella intermedia, Campylobacter rectus, Peptostreptococcus micros, Fusobacterium nucleatum, Eubacterium nodatum, Streptococcus intermedius*, spirochetes |
| **Recently associated** | Yeasts, staphylococci, enterococci, *Pseudomonas*, enteric rods, cytomegalovirus, Epstein-Barr virus type 1 |

Clinical improvement correlates with how far the subgingival pathogens are reduced."""),
        _sec("Systemic versus Local", """### Two Ways *(TOM p946-947)*
* **Systemic:** absorbed from the bowel, reaches oral tissue, gingival crevicular fluid and saliva. Reaches **all** sites, but with adverse effects elsewhere.
* **Local:** placed directly in the subgingival site; little effect elsewhere.

### Classification of Local Delivery *(TOM p947)*

| Applied by | Non-sustained | Sustained |
| :--- | :--- | :--- |
| **Patient at home** | Home oral irrigation | None developed to date |
| **Professional** | Pocket irrigation | Controlled-release device |

* Non-sustained: agents **without substantivity**, such as **povidone-iodine**.
* Sustained: agents that bind the root (**aqueous tetracycline**) or **fibers, gels, films** in the pocket."""),
        _sec("Agents", """### Kill Time *(TOM p947)*

| Agent | Concentration | Time |
| :--- | :--- | :--- |
| **Iodine** | 0.25 to 0.5 percent | Within 5 minutes |
| **Chlorhexidine** | 0.5 to 2 percent | Needs 5 minutes |
| **Stannous fluoride** | 0.5 to 20 percent (as printed) | Needs 5 minutes |
| **Metronidazole, amoxicillin** | | **60 minutes or more** |

* Agents that kill **within 5 minutes** are preferred for irrigation.
* **Hydrogen peroxide potentiates** povidone-iodine and bicarbonate.
* **Chlorhexidine** may be inactivated by binding serum proteins, which are raised in crevicular fluid.

### Other Topical Agents *(TOM p947)*
1.64 percent stannous fluoride gel, 3 percent hydrogen peroxide, 1 percent chloramine-T, 1.25 percent amine fluoride gel, sodium bicarbonate tooth powder, povidone-iodine."""),
        _sec("Viva Pearls & Must-Draw", """* **Chlorhexidine suspension in Table 37.1:** 0.2 percent w/v; burning, candidiasis, bad taste, staining *(TOM p947)*."""),
    ], [
        _cmp("Systemic versus Local Therapy (TOM p946-947)", "Point|Systemic|Local", "Reach|All periodontal sites|One site", "Side effects|Whole body|Minimal elsewhere"),
        _cmp("Non-sustained versus Sustained Delivery (TOM p947)", "Point|Non-sustained|Sustained", "Substantivity|Absent|Present, or a device", "Example|Povidone-iodine irrigation|Tetracycline, fibers, gels"),
    ], "Two pockets side by side: an irrigating needle washing the pocket, and a fiber left in the pocket releasing drug.", [
        "Three key periodontal pathogens?|Aa, Tannerella forsythensis and Porphyromonas gingivalis [TOM p946]", "Two viruses associated with periodontitis?|Cytomegalovirus and Epstein-Barr virus [TOM p946]", "Advantage of systemic therapy?|Reaches all periodontal sites [TOM p946]", "Advantage of local therapy?|Little effect on non-oral sites [TOM p946]", "Two ways of applying local therapy?|Personal and professional [TOM p947]", "Example of non-sustained delivery?|Pocket irrigation with povidone-iodine [TOM p947]", "Drug substantive to root surfaces?|Aqueous tetracycline [TOM p947]", "Three forms placed in the pocket?|Fibers, gels and films [TOM p947]", "Sustained delivery for home use?|None developed to date [TOM p947]", "Ideal kill time for an irrigant?|Within 5 minutes [TOM p947]", "Contact time of metronidazole?|60 minutes or more [TOM p947]", "Useful strength of iodine?|0.25 to 0.5 percent [TOM p947]", "What potentiates povidone-iodine?|Hydrogen peroxide [TOM p947]", "Why may chlorhexidine fail in a pocket?|It binds serum proteins [TOM p947]", "Strength of stannous fluoride gel?|1.64 percent [TOM p947]"]),

    _topic("dose_tables", "Antibiotic Dosage, Toxicity and Special Patients", _LONG, [
        "Young: age x adult dose / (age + 12) (TOM p947).",
        "Clarke: weight in kg x adult dose / 150, as printed (TOM p947).",
        "Safe in pregnancy: penicillins, cephalosporins, erythromycin (TOM p947-948).",
        "Never in children: chloramphenicol, tetracycline (TOM p948).",
        "Tetracycline stains teeth; chloramphenicol stops the marrow (TOM p947-948)."
    ], "Before writing a dose ask four things: age, pregnancy, liver, kidney (TOM p947-948).", [
        _lq([("L", "Tabulate the antibiotics commonly used in dentistry with dose, indications, contraindications and adverse effects."), ("S", "(a) Antibiotics in pregnancy; (b) Toxic effects of antibiotics; (c) Calculation of the child's dose; (d) Unfavorable drug interactions."), ("B", "(1) Young's formula; (2) Drugs avoided in liver disorders; (3) Antibiotics contraindicated in children; (4) Tetracycline and teeth; (5) Ampicillin and the contraceptive pill.")]),
        _sec("Summary Chart", """### Table 37.1 *(TOM p947)*

| Drug | Form | Dose | Indications | Contraindications | Adverse effects |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Tetracycline** | Capsule, injection, ointment | 1 to 2 g daily in 4 doses | Juvenile, chronic and refractory periodontitis, desquamative gingivitis | Pregnancy, children below 8 | GI disturbance, tooth discoloration, enamel hypoplasia |
| **Clindamycin** | Tablet, capsule, injection | 150 to 300 mg 6 hourly | Anaerobic streptococci, *Clostridium*, refractory periodontitis | Hypersensitivity, infancy | Urticaria, diarrhea, abdominal pain, jaundice, liver abnormality |
| **Erythromycin** | Tablet | 250 to 500 mg 8 hourly | Refractory periodontitis | Hypersensitivity | Mild epigastric pain, diarrhea, allergy |
| **Metronidazole** | Tablet, suspension, injection | 200 to 400 mg three times daily; 200 mg per 5 mL | Ulcerative gingivitis, periodontitis, ANUG | Neurological disease (printed neuralgic), blood dyscrasias, pregnancy | Anorexia, nausea, metallic taste, glossitis |
| **Ciprofloxacin** | Tablet, injection | 250 to 500 mg 12 hourly | Osteomyelitis, ANUG, joint infection, recurrent periodontitis | Hypersensitivity, children, elderly | Diarrhea, vomiting, abdominal pain, arthritis, restlessness |
| **Penicillin, amoxicillin, ampicillin** | Capsule, syrup | 250 mg to 1 g three times daily; 125 mg per mL (as printed) | Refractory periodontitis | Hypersensitivity, pregnancy (see below) | Rash, urticaria, GI upset, diarrhea |
| **Cefotaxime, cefaclor, cefixime** | Capsule, injection, syrup | 2 to 6 g daily in 2 or 3 doses; 4 g then 2 g IV | Gram-negative anaerobes, osteomyelitis | Hypersensitivity, renal failure | GI upset, allergy, raised SGPT, candidiasis |
| **Chlorhexidine** | Suspension | 0.2 percent w/v | Oral hygiene, bacterial infection | Allergy | Burning, candidiasis, bad taste, staining |"""),
        _sec("Children", """### Formulas *(TOM p947)*
* **Young:** child's dose = **(age x adult dose) / (age + 12)**
* **Clarke:** child's dose = **(body weight in kg x adult dose) / 150**. The book prints kg; the usual rule uses pounds with 150 (extra).

### Table 37.2: Daily Dose *(TOM p948)*

| Drug | mg/kg/day | Route and doses |
| :--- | :--- | :--- |
| Amoxicillin | 20 to 25 | Oral, 3 |
| Ampicillin | 25 to 50 | Oral, IM, IV, 4 |
| Cephalothin | 80 to 160 | Oral, IM, IV, 6 |
| Cephalexin | 25 to 50 | Oral, 4 |
| Chloramphenicol | 75 to 100 | IV, 4 |
| Clindamycin | 10 to 20 | Oral, IM, IV, 3 to 4 |
| Cloxacillin | 50 to 100 | Oral, number missing |
| Dicloxacillin | 12.5 to 50 | Oral, 2 |
| Doxycycline | 5.0 | Oral, 2 |
| Erythromycin | 30 to 50 | Oral, 4 |
| Gentamicin | 6.0 | IM, 3 |
| Metronidazole | 30 to 40 | Oral |
| Minocycline | 4.0 mg on day 1, then 4.0 | 2 |
| Penicillin G | 100,000 U | IM, IV, 3 |
| Penicillin V | 50 | Oral, 3 to 4 |
| Streptomycin | 20 to 40 | IM, 3 |
| Tobramycin | 3 to 5 | IM, 3 |
| Vancomycin | 50 | IV, 4 |

**Contraindicated in children:** chloramphenicol, tetracycline *(TOM p948)*. The same page still lists a child dose for chloramphenicol, doxycycline and minocycline."""),
        _sec("Pregnancy and Liver", """### Safe in Pregnancy *(TOM p947-948)*
Penicillins, cephalosporins, erythromycin. (Table 37.1 lists pregnancy as a contraindication to penicillin; **the answer is that penicillin is safe**.)

### Avoid in Liver Disorders *(TOM p947)*
Erythromycin estolate, tetracycline, ampicillin, chloramphenicol, metronidazole, clindamycin."""),
        _sec("Toxicity and Interactions", """### Table 37.3 *(TOM p948)*

| System | Drug and effect |
| :--- | :--- |
| **Blood** | Chloramphenicol: aplastic anemia, leukopenia. Carbenicillin, ticarcillin: less platelet aggregation |
| **Nervous system** | Tobramycin: deafness. Gentamicin, vancomycin: vertigo. Penicillin, cephalosporin: myoclonic seizures |
| **Gastrointestinal** | Tetracycline, erythromycin: hepatitis. Clindamycin: diarrhea, pseudomembranous colitis |
| **Kidney (tubular necrosis)** | Penicillin, amphotericin B, cephaloridine, aminoglycosides |

### Table 37.4 *(TOM p948)*

| Antibiotic | With | Effect |
| :--- | :--- | :--- |
| Aminoglycoside | Ethacrynic acid | More ototoxicity |
| Cephaloridine | Ethacrynic acid, furosemide | Nephrotoxicity |
| Tetracycline | Coumarin | More anticoagulation |
| Tetracycline | Antacids | Absorption blocked |
| Bactericidal drug | Bacteriostatic drug | Less effective |
| Ampicillin | Estrogen-containing pill | Pill less effective |"""),
        _sec("Viva Pearls & Must-Draw", """* **Worked example (extra):** age 6, adult dose 500 mg: 6 x 500 / 18 = about 167 mg by Young's formula."""),
    ], [
        _cmp("Young's versus Clarke's Formula (TOM p947)", "Point|Young|Clarke", "Uses|Age|Body weight", "Divide by|Age + 12|150"),
        _cmp("Safe versus Avoided (TOM p947-948)", "Patient|Safe|Avoid", "Pregnancy|Penicillin, cephalosporin, erythromycin|Tetracycline, metronidazole", "Child|Penicillins|Chloramphenicol, tetracycline"),
    ], "Four patient cards: child, pregnant woman, liver, kidney, each with the drugs to avoid; both dose formulas written below.", [
        "Young's formula?|Age x adult dose divided by age + 12 [TOM p947]", "Clarke's formula?|Body weight x adult dose divided by 150 [TOM p947]", "Safe antibiotics in pregnancy?|Penicillins, cephalosporins and erythromycin [TOM p947-948]", "Two antibiotics contraindicated in children?|Chloramphenicol and tetracycline [TOM p948]", "Below what age is tetracycline avoided?|8 years [TOM p947]", "Dental effects of tetracycline?|Discoloration and enamel hypoplasia [TOM p947]", "Adult dose of clindamycin?|150 to 300 mg 6 hourly [TOM p947]", "Adult dose of erythromycin?|250 to 500 mg 8 hourly [TOM p947]", "Child dose of amoxicillin?|20 to 25 mg/kg/day in 3 doses [TOM p948]", "Blood effect of chloramphenicol?|Aplastic anemia and leukopenia [TOM p948]", "Antibiotic causing deafness?|Tobramycin [TOM p948]", "Two antibiotics causing vertigo?|Gentamicin and vancomycin [TOM p948]", "Antibiotics causing tubular necrosis?|Penicillin, amphotericin B, cephaloridine and aminoglycosides [TOM p948]", "Ampicillin and birth control pills?|The pill becomes less effective [TOM p948]", "Cidal with static drug?|Decreased effectiveness [TOM p948]", "Four drugs avoided in liver disorders?|Erythromycin estolate, tetracycline, metronidazole and clindamycin [TOM p947]"]),
]
