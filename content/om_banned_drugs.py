# -*- coding: utf-8 -*-
"""
TOM Reference Chapter 39 (Banned Drugs Used in Dentistry, PDF p959-960).
Every fact carries its PDF page. The lists are those of the book (2005 to 2008 sources) and may have changed since.
The chapter's multiple choice questions (p960) are not reproduced.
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
_BOOK = "### Likely Questions (The Textbook's Own Questions, TOM p960, Marked TB; Others Predicted)"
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
        "id": "om_m39_" + tid, "title": title, "badge": badge, "category": _CAT,
        "reading_time": f"{max(5, round(words / 90))} min read",
        "key_points": points, "clinical_pearl": pearl,
        "sections": [_sec(f"{i}. {s['title']}", s["content"]) for i, s in enumerate(sections, 1)],
        "comparisons": comparisons, "must_draw": must_draw, "viva_questions": _vq(*viva),
    }


_LONG, _SHORT = "15-Mark Essay Model", "Short Essay Model"

CHAPTERS = [

    _topic("reasons", "Banned Drugs: Definitions, Pharmacovigilance and Reasons for Banning", _LONG, [
        "Some adverse effects appear only after a drug reaches the general population (TOM p959).",
        "Pharmacovigilance: detection, assessment, understanding and prevention of adverse effects (TOM p959).",
        "Drug Controller General of India approves or bans (TOM p959).",
        "A ban order stops manufacturers and wholesalers from stocking the drug (TOM p959).",
        "Medicines: up to 90 percent of household health spending in many developing countries (TOM p959)."
    ], "If doctors stop prescribing a harmful drug, chemists stop selling it and makers stop making it (TOM p959).", [
        _lq([("L", "What is banned drug? What is reason for banning the drugs? Enumerate some of the banned drugs. (TB)"), ("S", "(a) Reason for banning the drugs (TB); (b) Pharmacovigilance; (c) Adverse drug reaction."), ("B", "(1) Legal definition of a drug; (2) Authority that bans drugs in India; (3) Ban order; (4) Why banned drugs are still sold; (5) CDSCO.")],
            [("Drug", "any substance that, when absorbed into the body of a living organism, alters normal bodily function.", "TOM p959"),
             ("Drug (legal terms)", "a chemical substance used in the treatment, cure, prevention, or diagnosis of disease or used to otherwise enhance physical or mental well-being.", "TOM p959"),
             ("Adverse drug reaction", "A response to a drug which is noxious and unintended, and which occurs at doses normally used for the prophylaxis, diagnosis or therapy of disease, or for the modification of physiological function.", "TOM p959"),
             ("Pharmacovigilance", "Pharmacovigilance is the Pharmacological science relating to the detection, assessment, understanding and prevention of adverse effects, particularly long-term and short-term side effects of medicines.", "TOM p959")]),
        _sec("Why Drugs Are Banned", """### From Test to Ban *(TOM p959)*
1. A drug is rigorously tested for **efficacy and safety** before it is marketed.
2. Some adverse effects still appear only after use in the **general population**.
3. They are found by regular monitoring after release: **pharmacovigilance**.
4. If harmful side effects are found, the government issues a **ban order**; manufacturers and wholesalers are asked not to stock the medicine.

**Authority:** the **Drug Controller General of India** is the highest authority to approve or ban a drug.

There is no single precise definition of a drug: drug control law, government regulations, medicine and colloquial use differ. (The chapter does not give a definition of "banned drug" itself; the working meaning is a drug withdrawn by such an order.)"""),
        _sec("Why They Are Still Sold", """### Reasons for Sale and Purchase in India *(TOM p959)*
* **Cost** decides access: in many developing countries medicines take up to **90 percent** of household expenditure on health.
* Many drugs banned in developed countries are **easily available in India**; reports also name it among the exporters of fake drugs.
* Many users do not know that a drug is banned.
* In **2005** the Indian National Commission on Macroeconomics and Health labelled **10 of the 25** top selling brands "irrational or non-essential or hazardous"."""),
        _sec("What Should Be Done", """### Conclusion of the Chapter *(TOM p959)*
* Stringent laws, and direction to manufacturers not to produce such drugs.
* **Prescribers should stop writing them.**
* The **Central Drugs Standard Control Organisation** should make strict guidelines on drugs banned by the European Union and the USA."""),
        _sec("Viva Pearls & Must-Draw", """* **Adverse reaction occurs at normal doses**; it is not an overdose *(TOM p959)*."""),
    ], [
        _cmp("Clinical Trial versus Pharmacovigilance (TOM p959)", "Point|Before marketing|After release", "Subjects|Test groups|General population", "Finds|Efficacy, common effects|Late or rare effects"),
        _cmp("Adverse Reaction versus Overdose (TOM p959; overdose column added)", "Point|Adverse reaction|Overdose", "Dose|Normal|Excess", "Intention|Unintended|Accidental or deliberate"),
    ], "Flow: testing, marketing, monitoring, harmful effect found, Drug Controller General, ban order, shelf cleared.", [
        "Define a drug?|Any substance that when absorbed into a living body alters normal function [TOM p959]", "Define adverse drug reaction?|A noxious and unintended response at doses normally used [TOM p959]", "What is pharmacovigilance?|Detection, assessment, understanding and prevention of adverse effects [TOM p959]", "Why are some effects found late?|They appear only after use in the general population [TOM p959]", "Highest authority to approve or ban a drug in India?|The Drug Controller General of India [TOM p959]", "What follows a ban order?|Manufacturers and wholesalers must not stock the drug [TOM p959]", "Which organization is run by the Government of India for drug standards?|The Central Drugs Standard Control Organisation [TOM p959]", "Share of household health spending on medicines?|Up to 90 percent in many developing countries [TOM p959]", "Which commission reported in 2005?|The Indian National Commission on Macroeconomics and Health [TOM p959]", "How many top brands did it label?|10 out of 25 [TOM p959]", "What were they called?|Irrational, non-essential or hazardous [TOM p959]", "Legal definition of a drug?|A chemical substance used in treatment, cure, prevention or diagnosis of disease or to enhance well-being [TOM p959]", "Is there one precise definition of a drug?|No, law, regulation, medicine and common use differ [TOM p959]", "What two things are tested before marketing?|Efficacy and safety [TOM p959]", "At what dose does an adverse drug reaction occur?|At doses normally used [TOM p959]", "Main reason why banned drugs are bought?|Cost and easy availability [TOM p959]", "Whose banned lists should guide India?|Those of the European Union and the USA [TOM p959]", "Who should be directed not to produce banned drugs?|The drug manufacturers [TOM p959]", "Whom does the ban order reach?|All manufacturers and wholesalers [TOM p959]", "Best way for doctors to help?|Stop prescribing harmful drugs [TOM p959]"]),

    _topic("lists", "Globally Banned and Irrational Drugs Available in India", _SHORT, [
        "Analgin: bone marrow depression (TOM p960).",
        "Nimesulide: liver damage (TOM p960).",
        "Phenylpropanolamine: brain hemorrhage (TOM p960).",
        "Droperidol: irregular heart beat (TOM p960).",
        "Human placenta extract: infection from the placenta (TOM p960)."
    ], "Two of the five are painkillers a dentist may be asked for: analgin and nimesulide (TOM p960).", [
        _lq([("S", "(a) Globally banned drugs available in India (TB); (b) Top selling irrational, non-essential or hazardous drugs in India (TB)."), ("L", "Enumerate the globally banned drugs available in India with their use and the reason for the ban."), ("B", "(1) Reason for banning analgin; (2) Reason for banning nimesulide; (3) Phenylpropanolamine; (4) Droperidol; (5) First three brands in the 2005 list.")]),
        _sec("Banned Drugs", """### Table 39.1: Globally Banned, Available in India *(TOM p960)*

| Drug | Use | Reason for ban | Brand (company) |
| :--- | :--- | :--- | :--- |
| **Analgin** | Painkiller | **Bone marrow depression** | Novalgin, Baralgan (Aventis) |
| **Nimesulide** | Pain, fever | **Liver damage** | Nise (Dr. Reddy's), Nimulid (Panacea) |
| **Phenylpropanolamine** | Antihistaminic (as printed) | **Brain hemorrhage** | D'Cold, Vicks Action 500 |
| **Droperidol** | Antidepressant (as printed) | **Irregular heart beat** | Droperol (Troikka) |
| **Human placenta extract** | Vitiligo | **Infection from placenta** | Placentrex (Albert David) |"""),
        _sec("Irrational Brands", """### Table 39.2: Top Selling Irrational, Non-essential or Hazardous, 2005 *(TOM p960)*

| Rank | Brand | Producer | Headquarters |
| :--- | :--- | :--- | :--- |
| 1 | Becosules | Pfizer | USA |
| 2 | Corex | Pfizer | USA |
| 3 | Liv-52 | Himalaya | India |
| 4 | Dexorange | Franco-Indian | India, France |
| 5 | Digene | Abbott | USA |
| 6 | Combiflam | Aventis | France |
| 7 | Polybion | E. Merck | Germany |
| 8 | Glucon-D | Heinz | USA |
| 9 | Evion | E. Merck | Germany |
| 10 | Revital | Ranbaxy | India |

The table does not say which label applies to which brand, and does not say that they are banned."""),
        _sec("Viva Pearls & Must-Draw", """* **Dated lists:** the book's sources are of 2005 and 2008; check the current national list before quoting it to a patient *(the advice is extra)*."""),
    ], [
        _cmp("Analgin versus Nimesulide (TOM p960)", "Point|Analgin|Nimesulide", "Organ harmed|Bone marrow|Liver", "Brand|Novalgin|Nise"),
        _cmp("Banned versus Irrational (TOM p959-960)", "Point|Banned|Irrational or non-essential", "Reason|Harmful side effect|Not needed or not rational", "Example|Phenylpropanolamine|Becosules"),
    ], "Body outline with five labels: marrow, liver, brain, heart and an infection drop, each with its drug.", [
        "Why was analgin banned?|Bone marrow depression [TOM p960]", "Why was nimesulide banned?|Liver damage [TOM p960]", "Why was phenylpropanolamine banned?|Brain hemorrhage [TOM p960]", "Why was droperidol banned?|Irregular heart beat [TOM p960]", "Why was human placenta extract banned?|Risk of infection from the placenta [TOM p960]", "Use of human placenta extract?|Vitiligo [TOM p960]", "Brand names of analgin?|Novalgin and Baralgan [TOM p960]", "Brand names of nimesulide?|Nise and Nimulid [TOM p960]", "Products with phenylpropanolamine?|D'Cold and Vicks Action 500 [TOM p960]", "First brand in the 2005 list?|Becosules [TOM p960]", "Which painkiller is in the 2005 list?|Combiflam, sixth [TOM p960]", "Brand of human placenta extract?|Placentrex [TOM p960]", "Brand of droperidol?|Droperol [TOM p960]", "How many drugs are in the banned table?|Five [TOM p960]", "Which banned drug harms the brain?|Phenylpropanolamine [TOM p960]", "Which banned drug harms the heart?|Droperidol [TOM p960]", "Brand ranked tenth in 2005?|Revital, Ranbaxy [TOM p960]", "Second brand in the 2005 list?|Corex [TOM p960]", "Third brand and its maker?|Liv-52, Himalaya [TOM p960]", "Two vitamin brands of E. Merck in the list?|Polybion and Evion [TOM p960]"]),
]
