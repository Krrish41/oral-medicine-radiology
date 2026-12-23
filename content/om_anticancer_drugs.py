# -*- coding: utf-8 -*-
"""
TOM Reference Chapter 40 (Anticancer Drugs, PDF p961-967).
Every fact carries its PDF page. Doses are the book's own; doubtful ones are kept as printed and marked.
The chapter's multiple choice questions (p967) are not reproduced.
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
_BOOK = "### Likely Questions (The Textbook's Own Questions, TOM p967, Marked TB; Others Predicted)"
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
        "id": "om_m40_" + tid, "title": title, "badge": badge, "category": _CAT,
        "reading_time": f"{max(5, round(words / 90))} min read",
        "key_points": points, "clinical_pearl": pearl,
        "sections": [_sec(f"{i}. {s['title']}", s["content"]) for i, s in enumerate(sections, 1)],
        "comparisons": comparisons, "must_draw": must_draw, "viva_questions": _vq(*viva),
    }


_LONG, _SHORT = "15-Mark Essay Model", "Short Essay Model"

CHAPTERS = [

    _topic("principles", "Anticancer Therapy: Kinetics, Hypotheses and Uses", _LONG, [
        "Aim: shrink the primary, slow growth, kill metastatic cells (TOM p961).",
        "Phase dependent drugs reach a plateau; non-phase dependent do not (TOM p961).",
        "Skipper: a dose kills a constant fraction, not a constant number (TOM p962).",
        "Norton-Simon: intensify treatment as the tumor shrinks (TOM p962).",
        "Goldie-Goldman 1979: resistance arises by random mutation (TOM p962)."
    ], "A tumor that can no longer be felt still holds about 10 to the power 9 cells: do not stop early (TOM p962).", [
        _lq([("S", "(a) Principles of anticancer therapy (TB); (b) Cell kill hypothesis of Skipper; (c) Phase dependent and non-phase dependent drugs; (d) Uses of anticancer drugs."), ("L", "Discuss the principles of chemotherapy and the uses of anticancer drugs."), ("B", "(1) Doubling time; (2) Goldie-Goldman model; (3) Adjuvant chemotherapy; (4) Cell cycle specific drugs; (5) Palliative chemotherapy.")],
            [("Anticancer drug", "Anticancer drug is used in the treatment of malignant tumors. It selectively kills tumor cells by virtue of cell kinetic proliferation character and cell biology.", "TOM p961"),
             ("Adjuvant chemotherapy", "These are used to mop up any residual malignant cells after surgery or radiotherapy", "TOM p962")]),
        _sec("Goal and Factors", """### Goal *(TOM p961)*
Cancer cells adapt quickly to a toxic environment, alter themselves to survive and promote cellular immortality. Chemotherapy aims to **shrink the primary, slow the growth rate and kill cells that have spread**. It kills healthy cells too. It is used with surgery or radiotherapy, or as palliation; alone it produces only temporary or partial regression in many tumors.

### Factors Affecting the Response *(TOM p961)*

| Factor | Effect |
| :--- | :--- |
| **Cells synthesizing DNA** | Response is proportional to their number |
| **Doubling time** | The shorter, the better the response |
| **Size** | The larger the tumor, the harder to cure |"""),
        _sec("Kinetic Classification", """### Two Kinds of Drug *(TOM p961)*

| Point | Phase dependent (cell cycle specific) | Non-phase dependent |
| :--- | :--- | :--- |
| **Kill** | Exponential at low dose, **plateau** at high dose | Exponential with increasing dose |
| **Cells hit** | One part of the cycle | All stages and **G0** |
| **Examples** | G1 vinblastine; **S hydroxyurea**; G2 daunorubicin (printed G daunorbicin); **M vincristine** | Nitrogen mustard, cyclophosphamide, chlorambucil, dacarbazine |

### Why Combine Drugs *(TOM p961-962)*
1. Maximum cell kill within tolerated toxicity.
2. Broad cover of resistant lines in a mixed tumor population.
3. Prevents or slows new resistant lines."""),
        _sec("Three Hypotheses", """### Cell Kill Hypothesis of Skipper *(TOM p962)*
From leukemia in mice:

* Survival is inversely related to tumor burden; **a single leukemic cell can kill the host**.
* A clear relation exists between dose and eradication.
* A dose kills a **constant fraction**: the same amount takes a million cells to 10 as takes 1 lakh to 1.
* So treat when small, and continue **until the last cell** is gone. If stopped when the tumor is no longer detectable, at least **10 to the power 9** cells remain and relapse is inevitable.

### Norton-Simon Hypothesis *(TOM p962)*
In **Gompertzian** growth, regrowth speeds up as the tumor shrinks. A dose that starts regression may not maintain it: **increase the intensity as the tumor becomes smaller**, sometimes with radiotherapy and marrow transplantation. Multidrug regimens attack the resistant residue.

### Goldie-Goldman Model, 1979 *(TOM p962)*
Tumor cells become resistant **at random, by spontaneous mutation**.

About **20 percent** of all new cancers are treated by chemotherapy alone."""),
        _sec("Uses", """### Four Uses *(TOM p962)*

| Use | Tumors or purpose |
| :--- | :--- |
| **Cure or prolonged remission** | Acute leukemia, Wilms' tumor, Ewing sarcoma, retinoblastoma, rhabdomyosarcoma, choriocarcinoma, lymphosarcoma, Burkitt's lymphoma, testicular teratoma |
| **Palliation** | Breast, prostate, small cell lung cancer, chronic lymphatic and myeloid leukemia, non-Hodgkin's lymphoma |
| **Adjuvant** | Mops up residual cells after surgery or radiotherapy |
| **Combination** | Active alone, different mechanisms, minimally overlapping toxicity |"""),
        _sec("Viva Pearls & Must-Draw", """* **Small tumor:** more cells in cycle, fewer resistant cells, better penetration *(TOM p966)*."""),
    ], [
        _cmp("Phase Dependent versus Non-phase Dependent (TOM p961)", "Point|Phase dependent|Non-phase dependent", "High dose|Plateau|Kill goes on rising", "G0 cells|Spared|Killed", "Example|Vincristine|Cyclophosphamide"),
        _cmp("Skipper versus Norton-Simon (TOM p962)", "Point|Skipper|Norton-Simon", "Idea|Constant fraction killed|Regrowth speeds as tumor shrinks", "Rule|Continue to the last cell|Raise the intensity late"),
    ], "Cell cycle circle G1, S, G2, M with one drug at each phase and G0 outside; beside it the staircase of cell kill down to one cell.", [
        "Goal of chemotherapy?|Shrink the primary, slow growth and kill metastatic cells [TOM p961]", "What is the response proportional to?|Number of cells synthesizing DNA [TOM p961]", "Short doubling time means?|Better response [TOM p961]", "Drug acting in the M phase?|Vincristine [TOM p961]", "Drug acting in the S phase?|Hydroxyurea [TOM p961]", "Which drugs also kill G0 cells?|Non-phase dependent, such as cyclophosphamide [TOM p961]", "Skipper's main rule?|A dose kills a constant fraction of cells [TOM p962]", "Cells left when a tumor is just undetectable?|At least 10 to the power 9 [TOM p962]", "Norton-Simon advice?|Increase the intensity as the tumor becomes smaller [TOM p962]", "Type of tumor growth curve in that hypothesis?|Gompertzian [TOM p962]", "Goldie-Goldman model explains what?|Resistance by random spontaneous mutation [TOM p962]", "Year of that model?|1979 [TOM p962]", "Four tumors that may be cured by drugs?|Acute leukemia, Wilms' tumor, choriocarcinoma and Burkitt's lymphoma [TOM p962]", "What is adjuvant chemotherapy?|Drugs to mop up residual cells after surgery or radiotherapy [TOM p962]", "New cancers treated by chemotherapy alone?|20 percent [TOM p962]"]),

    _topic("alkylating", "Classification of Anticancer Drugs and Alkylating Agents", _LONG, [
        "Eight classes from alkylating agents to miscellaneous (TOM p962).",
        "Alkyl group links to N7 of guanine (TOM p963).",
        "Busulfan: chronic myeloid leukemia; chlorambucil: chronic lymphocytic leukemia (TOM p963).",
        "Melphalan: multiple myeloma; dacarbazine: melanoma (TOM p963).",
        "Nitrosoureas cross the blood-brain barrier (TOM p963)."
    ], "Two arms, two strands: a nitrogen mustard ties DNA together so it cannot open (TOM p963).", [
        _lq([("S", "(a) Alkylating agent (TB); (b) Cyclophosphamide; (c) Nitrosoureas; (d) Platinum compounds."), ("L", "Classify anticancer drugs. Describe alkylating agents."), ("B", "(1) Site of alkylation; (2) First nitrogen mustard; (3) Drug of choice for chronic myeloid leukemia in the book; (4) Dose of melphalan; (5) Thio-TEPA.")]),
        _sec("Classification", """### Anticancer Drugs *(TOM p962)*

| Class | Drugs |
| :--- | :--- |
| **1. Alkylating agents** | |
| Alkyl sulfonate | Busulfan |
| Nitrogen mustards | Mustine HCl, cyclophosphamide, melphalan, chlorambucil |
| Nitrosoureas | Carmustine (BCNU), lomustine (CCNU), semustine (methyl-CCNU), streptozocin |
| Triazine | Dacarbazine |
| Ethylenimine | Thio-TEPA |
| Platinum complexes | Carboplatin, cisplatin, oxaliplatin |
| **2. Antimetabolites** | Purine: 6-mercaptopurine, 6-thioguanine, fludarabine. Folate: methotrexate. Pyrimidine: 5-fluorouracil, cytarabine |
| **3. Antibiotics** | Actinomycin D (dactinomycin), mitoxantrone, bleomycin, daunorubicin, doxorubicin, mithramycin, mitomycin C, Doxil |
| **4. Vinca alkaloids** | Vinblastine, vincristine |
| **5. Taxanes** | Paclitaxel, docetaxel |
| **6. Epipodophyllotoxins** | Etoposide, teniposide |
| **7. Enzyme** | L-asparaginase |
| **8. Miscellaneous** | Hydroxyurea, procarbazine, hexamethylamine; cisplatin and carboplatin are listed here as well |"""),
        _sec("Mechanism", """### How They Act *(TOM p963)*
* Link an **alkyl group (R-CH2)** covalently to DNA, RNA and protein. The electron-rich **nitrogen at position 7 of guanine** is most susceptible.
* Depend on proliferation but are **not phase specific**; a fixed percentage of cells dies at a given dose.
* **Nitrogen mustards** have two chloroethyl side chains. One forms a reactive cyclic ammonium ion that binds N7 of guanine; the other **crosslinks** within a strand or between strands. Impaired DNA replication is the main effect, worst in the **S phase**, when there is less time to excise the damage."""),
        _sec("Individual Drugs", """### Use and Dose *(TOM p963)*

| Drug | Special point | Use | Dose |
| :--- | :--- | :--- | :--- |
| **Busulfan** | Specific for myeloid cells: granulocyte precursors, then platelets and red cells | **Chronic myeloid leukemia** (drug of choice in the book) | 2 to 6 mg/day oral |
| **Mustine HCl** | First nitrogen mustard; highly reactive, **vesicant** | | 0.4 mg/kg IV in 1 to 4 days |
| **Cyclophosphamide** | Marked **immunosuppressant** | | 2 to 3 mg/kg/day oral; 10 to 15 mg/kg IV every 7 to 10 days |
| **Chlorambucil** | Slow; active on lymphoid tissue | **Chronic lymphocytic leukemia** | 4 to 10 mg daily for 3 to 6 weeks, then 2 mg |
| **Melphalan** | | **Multiple myeloma** | 10 mg daily for 7 days, or 6 mg/day for 2 to 3 weeks; after a 4-week gap 2 to 4 mg daily |
| **Nitrosoureas** | Lipid soluble, unstable; reach the **CNS**; also link to cell protein | (Brain, implied) | BCNU 50 to 200, CCNU 100 to 130, methyl CCNU 100 to 200 mg/m2 |
| **Dacarbazine** | Mainly blocks **RNA and protein**; activated in the liver | **Malignant melanoma** | 3.5 mg/kg/day IV for 10 days, repeat after 4 weeks |
| **Thio-TEPA** | Needs no active intermediate; very toxic, seldom used | | 0.3 to 0.4 mg/kg IV every 1 to 4 weeks |"""),
        _sec("Platinum Compounds", """### Cisplatin and Carboplatin *(TOM p965)*

| Point | Cisplatin | Carboplatin |
| :--- | :--- | :--- |
| **Action** | Active only in the **cis** form; loses chloride in the cell, crosslinks guanine | Less reactive second generation |
| **Kinetics** | IV, protect from light; half-life 40 minutes, then 60 hours; 90 percent protein bound; not into brain; renal excretion | IV over 15 to 60 minutes |
| **Toxicity** | **Kidney, ear**, severe vomiting, magnesium loss, sensory neuropathy | **Thrombocytopenia**, less often neutropenia; little renal, ear or nerve damage |
| **Use** | Testis, ovary, bladder, **head and neck**, small cell bronchus, osteosarcoma | Ovary, **squamous cell carcinoma of head and neck**, small lung cancer, seminoma |
| **Dose** | 50 to 100 mg/m2 every 3 to 4 weeks | 400 mg/m2, repeat only after 4 weeks |"""),
        _sec("Viva Pearls & Must-Draw", """* **The chapter's MCQ offers imatinib** for chronic myeloid leukemia *(TOM p967)*; the text gives busulfan *(TOM p963)*."""),
    ], [
        _cmp("Busulfan versus Chlorambucil (TOM p963)", "Point|Busulfan|Chlorambucil", "Cell line|Myeloid|Lymphoid", "Leukemia|Chronic myeloid|Chronic lymphocytic"),
        _cmp("Cisplatin versus Carboplatin (TOM p965)", "Point|Cisplatin|Carboplatin", "Main toxicity|Kidney and ear|Platelets", "Tolerance|Poor, vomiting|Better", "Dose|50 to 100 mg/m2|400 mg/m2"),
    ], "DNA ladder with guanine N7 marked; a two-armed mustard joining both strands; labels interstrand and intrastrand.", [
        "Site of alkylation in DNA?|Nitrogen 7 of guanine [TOM p963]", "Are alkylating agents phase specific?|No [TOM p963]", "First nitrogen mustard?|Mustine hydrochloride [TOM p963]", "Alkylating drug for chronic myeloid leukemia?|Busulfan [TOM p963]", "Drug for chronic lymphocytic leukemia?|Chlorambucil [TOM p963]", "Drug for multiple myeloma?|Melphalan [TOM p963]", "Drug for malignant melanoma?|Dacarbazine [TOM p963]", "Alkylating agent with strong immunosuppression?|Cyclophosphamide [TOM p963]", "Oral dose of cyclophosphamide?|2 to 3 mg/kg/day [TOM p963]", "Why do nitrosoureas reach the brain?|They are lipid soluble [TOM p963]", "Three platinum compounds?|Cisplatin, carboplatin and oxaliplatin [TOM p962]", "Two main toxicities of cisplatin?|Nephrotoxicity and ototoxicity [TOM p965]", "Dose-limiting toxicity of carboplatin?|Thrombocytopenia [TOM p965]", "Platinum drugs in the head and neck?|Both are used for squamous cell carcinoma [TOM p965]", "Which electrolyte is wasted with cisplatin?|Magnesium [TOM p965]", "Why is S phase most vulnerable?|Less time to excise the damaged DNA [TOM p963]"]),

    _topic("antimetabolites", "Antimetabolites", _LONG, [
        "Purine, folate and pyrimidine antagonists (TOM p962).",
        "Methotrexate blocks dihydrofolate to tetrahydrofolate; S phase (TOM p963).",
        "Toxic to marrow, gut and mucosa: oral ulcers (TOM p963).",
        "Avoid in ascites and pleural effusion (TOM p963).",
        "Fluorouracil: stomatitis, alopecia, myelosuppression (TOM p963)."
    ], "Mouth ulcers in a patient on methotrexate are drug toxicity until proved otherwise (TOM p963).", [
        _lq([("L", "Describe antimetabolites used in cancer: mechanism, uses, toxicity and dose."), ("S", "(a) Methotrexate; (b) 5-fluorouracil; (c) Purine antagonists."), ("B", "(1) Intrathecal methotrexate; (2) Reversal of methotrexate toxicity; (3) Methotrexate in ascites; (4) Dose of 6-mercaptopurine; (5) Use of cytarabine.")]),
        _sec("Purine Antagonists", """### Mercaptopurine and Thioguanine *(TOM p963)*
* Inhibit conversion of **inosine monophosphate** to adenine and guanine nucleotides.
* **Use:** childhood acute leukemia, choriocarcinoma.
* **Toxicity:** marrow depression, developing slowly.
* **Dose:** 6-mercaptopurine **2.5 mg/kg/day**; 6-thioguanine **2 mg/kg/day**."""),
        _sec("Folate Antagonist: Methotrexate", """### Methotrexate *(TOM p963)*

| Point | Details |
| :--- | :--- |
| **Action** | Blocks **dihydrofolate to tetrahydrofolate**; no thymidylate, so no DNA or RNA; **S phase specific** |
| **Kinetics** | Oral up to 100 mg, higher doses IV; half-life 45 minutes, then 3 hours, then a very long terminal phase |
| **CSF** | Does not enter at usual dose: **intrathecal 10 mg/m2** |
| **Toxicity** | Marrow depression, diarrhea, **oral ulceration**; reversed by **folic acid** (as printed) |
| **Avoid** | **Ascites, pleural effusion**: collects in the fluid and is released slowly |
| **Use** | Acute leukemia, non-Hodgkin's lymphoma, breast cancer, osteogenic sarcoma, choriocarcinoma |
| **Dose** | Choriocarcinoma 15 to 30 mg/day for 5 days oral, or 20 to 40 mg/m2 IM or IV twice a week; leukemia maintenance in children 2.5 to 15 mg/day |

High doses may damage the kidney *(TOM p966)*. (Folinic acid, leucovorin, is the usual rescue: extra.)"""),
        _sec("Pyrimidine Antagonists", """### Fluorouracil and Cytarabine *(TOM p963-964)*

| Point | Details |
| :--- | :--- |
| **Action** | Mimic or antagonize pyrimidine metabolites; block nucleic acid synthesis |
| **Route** | Oral absorption unpredictable; **IV** |
| **Toxicity** | Nausea, vomiting, **stomatitis**, alopecia, myelosuppression |
| **Use** | Breast and GI cancer, Hodgkin's and non-Hodgkin's lymphoma, acute leukemia |
| **Fluorouracil** | 1 g oral on alternate days for 6 days, then 1 g weekly; or 12 mg/kg/day IV for 4 days |
| **Cytarabine** | 1.5 to 3 mg/kg IV twice daily for 5 to 10 days |"""),
        _sec("Viva Pearls & Must-Draw", """* **False brick:** an antimetabolite resembles the natural substrate and blocks its use *(explanation added)*."""),
    ], [
        _cmp("Methotrexate versus Fluorouracil (TOM p963)", "Point|Methotrexate|Fluorouracil", "Antagonist of|Folic acid|Pyrimidine", "Mouth|Ulceration|Stomatitis", "Rescue|Folic acid|None given"),
        _cmp("Mercaptopurine versus Thioguanine (TOM p963)", "Point|6-MP|6-TG", "Dose|2.5 mg/kg/day|2 mg/kg/day"),
    ], "Pathway: folic acid, dihydrofolate, tetrahydrofolate, thymidylate, DNA; methotrexate bar at the second arrow, fluorouracil bar at thymidylate.", [
        "Three types of antimetabolite?|Purine, folate and pyrimidine antagonists [TOM p962]", "Step blocked by methotrexate?|Dihydrofolate to tetrahydrofolate [TOM p963]", "Phase of action of methotrexate?|S phase [TOM p963]", "How is it given for CSF disease?|Intrathecally, 10 mg/m2 [TOM p963]", "Oral sign of toxicity?|Ulceration [TOM p963]", "What reverses methotrexate toxicity in the book?|Folic acid [TOM p963]", "Why avoid it in ascites?|It collects in the fluid and is released slowly [TOM p963]", "Dose of 6-mercaptopurine?|2.5 mg/kg/day [TOM p963]", "Step blocked by purine antagonists?|Inosine monophosphate to adenine and guanine nucleotides [TOM p963]", "Two uses of purine antagonists?|Childhood acute leukemia and choriocarcinoma [TOM p963]", "Four toxic effects of fluorouracil?|Vomiting, stomatitis, alopecia and myelosuppression [TOM p963]", "Dose of cytarabine?|1.5 to 3 mg/kg IV twice daily for 5 to 10 days [TOM p964]", "Why is fluorouracil given IV?|Oral absorption is unpredictable [TOM p963]"]),

    _topic("antibiotics", "Antitumor Antibiotics", _LONG, [
        "Most insert between DNA strands (TOM p964).",
        "Doxorubicin, daunorubicin: heart (TOM p964).",
        "Bleomycin: skin and lung; used in head and neck cancer (TOM p964, p966).",
        "Mithramycin lowers calcium (TOM p964).",
        "Mitomycin: crosslinks and alkylates DNA (TOM p964)."
    ], "Red drug, watch the heart; bleomycin, watch the lung (TOM p964, p966).", [
        _lq([("L", "Describe antitumor antibiotics with action, indications, toxicity and dose."), ("S", "(a) Bleomycin; (b) Doxorubicin; (c) Actinomycin D."), ("B", "(1) Intercalation; (2) Mithramycin; (3) Topoisomerase II; (4) Cardiotoxic drugs; (5) Dose of bleomycin.")]),
        _sec("Six Drugs Compared", """### Action, Use, Toxicity, Dose *(TOM p964)*
Practically all **intercalate between DNA strands** and interfere with template function.

| Drug | Action | Use | Toxicity | Dose |
| :--- | :--- | :--- | :--- | :--- |
| **Actinomycin D** | From *Streptomyces*; between guanine and cytosine; blocks transcription | Rhabdomyosarcoma, Wilms' tumor, Ewing's sarcoma, teratoma | Vomiting, mucositis, diarrhea, myelosuppression | 15 mcg/kg IV daily for 5 days, or with cyclophosphamide and vincristine |
| **Mitoxantrone** | Binds DNA; half-life 36 hours | Acute non-lymphocytic (printed non-hemolytic) leukemia, chronic myelogenous leukemia, non-Hodgkin lymphoma, breast, ovary | Myelosuppression, cardiomyopathy, alopecia | 12 mg/m2 IV, repeat at 3 weeks |
| **Bleomycin** | Glycopeptide mixture; breaks DNA; **G2 phase** | Testis, **head and neck**, Hodgkin's lymphoma, in combination | Skin pigmentation, erythema, vesicles, fibrosis | 30 mg twice weekly IV |
| **Doxorubicin, daunorubicin** | Break DNA through **topoisomerase II** and quinone radicals | Doxorubicin: Hodgkin's, small cell, breast. Daunorubicin: acute leukemia only | Vomiting, alopecia, diarrhea, **cardiotoxicity** (ECG change, arrhythmia, hypotension) | Doxorubicin 60 to 75 mg/m2 every 3 weeks; daunorubicin 30 to 60 mg/m2 daily for 3 days |
| **Mithramycin** | Lowers serum calcium by direct action on bone | Embryonal testicular tumor, bony metastasis with **hypercalcemia** | | 25 mcg/kg slow IV daily or alternate days |
| **Mitomycin C** | From *Streptomyces*; crosslinks and alkylates | Breast, stomach, cervix, pancreas, **head and neck** | Myelosuppression, cumulative thrombocytopenia, renal | 20 mg/m2 every 6 to 8 weeks; 5 to 10 mg/m2 every 6 weeks in combination |"""),
        _sec("Kinetics Worth Knowing", """### Points *(TOM p964)*
* **Bleomycin** can be given subcutaneously or intramuscularly because it is **non-vesicant**; half-life 30 minutes, cleared in 2 to 9 hours by the kidney; does not enter CSF.
* **Doxorubicin and daunorubicin** are metabolized in the **liver** and leave in bile: great care in liver dysfunction.
* **Extravasation** injury: daunorubicin, mitomycin, mustine *(TOM p966)*."""),
        _sec("Viva Pearls & Must-Draw", """* **Pulmonary fibrosis:** bleomycin, busulfan, cyclophosphamide, methotrexate *(TOM p966)*."""),
    ], [
        _cmp("Bleomycin versus Doxorubicin (TOM p964, p966)", "Point|Bleomycin|Doxorubicin", "Organ at risk|Skin, lung|Heart", "Vesicant|No|Family member daunorubicin is", "Excreted by|Kidney|Liver, bile"),
        _cmp("Doxorubicin versus Daunorubicin (TOM p964)", "Point|Doxorubicin|Daunorubicin", "Use|Solid tumors, lymphoma|Acute leukemia only", "Dose|60 to 75 mg/m2|30 to 60 mg/m2 for 3 days"),
    ], "DNA ladder with a flat drug molecule wedged between two rungs; icons of heart, lung and skin with their drug.", [
        "How do most antitumor antibiotics act?|Intercalate between DNA strands [TOM p964]", "Where does actinomycin D insert?|Between guanine and cytosine pairs [TOM p964]", "Three childhood tumors treated with it?|Rhabdomyosarcoma, Wilms' tumor and Ewing's sarcoma [TOM p964]", "Phase of action of bleomycin?|G2 [TOM p964]", "Why can bleomycin be given intramuscularly?|It is non-vesicant [TOM p964]", "Skin effects of bleomycin?|Pigmentation, erythema, vesicles and fibrosis [TOM p964]", "Lung effect of bleomycin?|Pulmonary fibrosis [TOM p966]", "Enzyme activated by doxorubicin?|Topoisomerase II [TOM p964]", "Main toxicity of doxorubicin?|Cardiotoxicity [TOM p964]", "Daunorubicin is limited to what?|Acute leukemia [TOM p964]", "Why care in liver disease with doxorubicin?|It is metabolized in the liver and excreted in bile [TOM p964]", "Special action of mithramycin?|Lowers serum calcium [TOM p964]", "Antitumor antibiotics used in head and neck cancer?|Bleomycin and mitomycin C [TOM p964]"]),

    _topic("plant_misc", "Vinca Alkaloids, Taxanes, Epipodophyllotoxins, Enzyme and Miscellaneous Drugs", _LONG, [
        "Vinca: block assembly of tubulin (TOM p964).",
        "Taxanes: stabilize microtubules, block disassembly (TOM p964).",
        "Vincristine: nerves; vinblastine: marrow too (TOM p964).",
        "Asparaginase starves leukemic cells; skin test first (TOM p965).",
        "Hydroxyurea: ribonucleotide reductase, S phase (TOM p965)."
    ], "Vinca stops the scaffold going up; taxane stops it coming down; either way mitosis is stuck (TOM p964).", [
        _lq([("L", "Describe the plant alkaloids used in cancer chemotherapy."), ("S", "(a) Vinca alkaloids; (b) Paclitaxel; (c) L-asparaginase; (d) Hydroxyurea."), ("B", "(1) Vincristine toxicity; (2) Source of paclitaxel; (3) Etoposide phase of action; (4) Procarbazine; (5) Hexamethylamine.")],
            [("Vinca alkaloids", "They are mitotic inhibitors, which bind to 'tubulin' (proteins of the cellular microtubules) to cause disruption of mitotic spindle and interfere with cytoskeletal function.", "TOM p964")]),
        _sec("Vinca Alkaloids", """### Mitotic Inhibitors *(TOM p964)*
Bind **tubulin**, block assembly of its two subunits, and disrupt the mitotic spindle.

| Point | Vinblastine | Vincristine |
| :--- | :--- | :--- |
| **Use** | Testis, lymphoma, breast, Kaposi's sarcoma, bladder, kidney | Fast remission in **childhood acute leukemia**; Hodgkin's disease, small cell bronchus, breast |
| **Toxicity** | Alopecia, neurotoxicity, **myelosuppression** | **Peripheral neuropathy**, alopecia |
| **Dose** | 0.1 to 0.15 mg/kg IV weekly, 3 doses | 1.5 mg/m2 IV weekly |

Vinblastine is IV and a **vesicant**; half-life in three phases: 4 minutes, 1 hour, 16 hours. The group can cause **constipation and paralytic ileus** *(TOM p966)*."""),
        _sec("Taxanes and Epipodophyllotoxins", """### Taxanes *(TOM p964-965)*
* **Paclitaxel:** diterpene from the bark of the **Western yew**. Enhances polymerization of tubulin and prevents depolymerization. Metastatic ovary and breast after first-line failure, **head and neck**, small cell lung. **175 mg/m2** IV over 3 to 24 hours every 3 weeks.
* **Docetaxel:** same mechanism; refractory breast cancer; **neutropenia**.

### Etoposide and Teniposide *(TOM p965)*
* Stop cells going **from G2 into mitosis**. Erratic oral absorption, up to 50 percent. Etoposide is highly bound, in urine within 72 hours; teniposide acts alone in small cell lung cancer.
* Use: testis, leukemia, lymphoma. Toxicity: alopecia, myelosuppression, mucositis, neuropathy. **100 mg in 5 mL, or 120 mg/m2 IV over 30 minutes.**"""),
        _sec("Enzyme and Miscellaneous", """### Others *(TOM p965)*

| Drug | Action | Use | Toxicity | Dose |
| :--- | :--- | :--- | :--- | :--- |
| **L-asparaginase** | From *E. coli*; removes asparagine from cells that lack its synthetase | Acute lymphocytic leukemia | **Anaphylaxis (skin test first)**, pancreatitis, hypoglycemia, hypoproteinemia, encephalopathy | 50 to 200 KU/kg IV daily, 2 to 4 weeks |
| **Hydroxyurea** | Blocks ribonucleoside diphosphate reductase; S phase; enters CSF | Chronic granulocytic leukemia, polycythemia vera | Neutropenia, gut disturbance | 20 to 30 mg daily for 8 weeks (as printed) |
| **Procarbazine** | Weak MAO inhibitor; blocks DNA, RNA, proline; enters CSF | Hodgkin's disease, brain tumor | Vomiting, leukopenia | 100 to 300 mg oral daily, 2 weeks |
| **Hexamethylamine** | | Ovary, cervix | Cramps, diarrhea, leukopenia, altered mental state, convulsions | 12 mg/kg/day oral, 14 days |"""),
        _sec("Viva Pearls & Must-Draw", """* **Loss of tendon reflexes and tingling fingers** on vincristine: reduce the dose *(TOM p966)*."""),
    ], [
        _cmp("Vinca Alkaloid versus Taxane (TOM p964)", "Point|Vinca|Taxane", "Microtubule|Not formed|Cannot break down", "Source|Vinca (extra: periwinkle)|Western yew bark", "Example|Vincristine|Paclitaxel"),
        _cmp("Vincristine versus Vinblastine (TOM p964)", "Point|Vincristine|Vinblastine", "Main toxicity|Nerve|Marrow and nerve", "Known for|Childhood leukemia|Testicular tumor"),
    ], "Three spindles: normal, not formed (vinca), frozen (taxane); below, a leukemic cell starved of asparagine.", [
        "Protein bound by vinca alkaloids?|Tubulin [TOM p964]", "Main toxicity of vincristine?|Peripheral neuropathy [TOM p964]", "Best known use of vincristine?|Remission in childhood acute leukemia [TOM p964]", "Dose of vincristine?|1.5 mg/m2 IV weekly [TOM p964]", "How does paclitaxel act?|Stabilizes microtubules and prevents their breakdown [TOM p964]", "Source of paclitaxel?|Bark of the Western yew tree [TOM p964]", "Dose of paclitaxel?|175 mg/m2 over 3 to 24 hours every 3 weeks [TOM p964]", "Major toxicity of docetaxel?|Neutropenia [TOM p965]", "Where in the cycle does etoposide act?|Stops cells entering mitosis from G2 [TOM p965]", "Source of L-asparaginase?|E. coli [TOM p965]", "What must precede asparaginase?|A skin test for hypersensitivity [TOM p965]", "Enzyme blocked by hydroxyurea?|Ribonucleoside diphosphate reductase [TOM p965]", "Two drugs here that enter CSF?|Hydroxyurea and procarbazine [TOM p965]", "Which drug is a weak MAO inhibitor?|Procarbazine [TOM p965]"]),

    _topic("treatment_toxicity", "Principles of Treatment and Toxicity of Chemotherapy", _LONG, [
        "Intravenous route is commonest (TOM p965).",
        "Chemotherapy before the definitive treatment is neoadjuvant (TOM p966).",
        "Marrow suppression is the most important dose-limiting toxicity: lowest at 10 to 14 days (TOM p966).",
        "Mitomycin and nitrosoureas: late nadir, 4 to 5 weeks (TOM p966).",
        "Long term: second malignancy and infertility (TOM p966)."
    ], "Plan an extraction away from day 10 to 14, when the blood count is lowest (nadir from TOM p966; the dental advice is added).", [
        _lq([("L", "Discuss the toxicity of cancer chemotherapy."), ("S", "(a) Combination chemotherapy; (b) Hematological toxicity; (c) Neoadjuvant chemotherapy; (d) Routes of administration of cytotoxic drugs."), ("B", "(1) Nadir; (2) Scalp cooling; (3) Extravasation; (4) Drugs causing pulmonary fibrosis; (5) Neuropathy of vinca alkaloids.")],
            [("Neoadjuvant chemotherapy (printed neoadjacent)", "The chemotherapy given before the definite primary treatment is called as neoadjacent chemotherapy.", "TOM p966")]),
        _sec("Pharmacology and Routes", """### What Decides Cell Kill *(TOM p965)*
Sensitivity of the cell, whether it is in cycle, and whether enough drug reaches it for long enough. This depends on absorption, binding, distribution, metabolism, excretion, tumor size and vascularity. A higher dose gives better response, relapse-free interval and survival.

### Routes *(TOM p965-966)*

| Route | Comment |
| :--- | :--- |
| **Intravenous** | Commonest: a known concentration is delivered |
| **Oral** | Infrequent: compliance and absorption vary |
| **SC, IM** | Rare: drug unstable, large volume, risk with thrombocytopenia |
| **Intraperitoneal** | Small nodules on the peritoneum; access is hard to maintain |"""),
        _sec("Combination, Schedule and Timing", """### Combination: Three Rules *(TOM p966)*
1. Active against the tumor alone.
2. Different mechanisms of action.
3. Minimally overlapping toxicity. Then each dose stays close to the single-agent dose.

### Schedule and Timing *(TOM p966)*
* Mostly IV injection or short infusion; longer infusion to lower toxicity or raise efficiency.
* Early tumors respond best: higher growth fraction, less resistance, smaller load, better penetration.
* **Neoadjuvant** (printed neoadjacent): **before** the definitive primary treatment, to reduce bulk and permit more radical local therapy. Radiotherapy may be combined."""),
        _sec("Toxicity by System", """### Short Term *(TOM p966)*

| System | Effect | Drugs |
| :--- | :--- | :--- |
| **Local** | Severe reaction on extravasation; trained staff only | Daunorubicin, mitomycin, mustine |
| **Blood** | Suppression greatest at **10 to 14 days** | Most |
| Blood, delayed | Nadir at **4 to 5 weeks** | Mitomycin, nitrosoureas |
| Blood, cumulative | Falls for weeks, slow recovery | Chlorambucil, busulfan, melphalan |
| **Gut** | Vomiting through the trigger zone, may begin within 2 hours: prophylactic antiemetic | Many |
| Gut | Constipation, paralytic ileus, usually self-resolving | Vinca alkaloids |
| **Hair** | Alopecia, high turnover of follicles; **scalp cooling** helps | Daunorubicin and others |
| **Lung** | Infiltrate, fibrosis | Bleomycin, busulfan, cyclophosphamide, methotrexate |
| **Heart** | Cardiomyopathy, arrhythmia | Daunorubicin |
| **Kidney** | Lower filtration, low calcium and magnesium | Cisplatin; high-dose methotrexate |
| **Nerve** | Lost reflexes, paresthesia: reduce the dose. Myalgia, neuritic pain, sensory loss: **stop** | Vinca alkaloids |
| **Brain** | Drowsiness, confusion, encephalopathy | Cyclophosphamide, procarbazine, dacarbazine |

### Long Term *(TOM p966)*
**Secondary malignancy** and infertility."""),
        _sec("Viva Pearls & Must-Draw", """* **In the mouth:** ulceration with methotrexate, stomatitis with fluorouracil, mucositis with actinomycin D and etoposide *(TOM p963-965)*."""),
    ], [
        _cmp("Neoadjuvant versus Adjuvant (TOM p962, p966)", "Point|Neoadjuvant|Adjuvant", "When|Before main treatment|After main treatment", "Aim|Reduce bulk|Kill residual cells"),
        _cmp("Early versus Delayed Nadir (TOM p966)", "Point|Early|Delayed", "Time|10 to 14 days|4 to 5 weeks", "Drugs|Most|Mitomycin, nitrosoureas"),
    ], "Body outline labelled hair, lung, heart, marrow, gut, kidney, nerve with one drug each; below, a white cell curve with nadir at day 10 to 14.", [
        "Commonest route for cytotoxic drugs?|Intravenous [TOM p965]", "Three rules for combination?|Active alone, different mechanisms and minimally overlapping toxicity [TOM p966]", "What is neoadjuvant chemotherapy?|Given before the definitive primary treatment to reduce bulk [TOM p966]", "Most important dose-limiting toxicity?|Bone marrow suppression [TOM p966]", "When is it maximal?|10 to 14 days [TOM p966]", "Two drugs with a delayed nadir?|Mitomycin and nitrosoureas [TOM p966]", "Drugs with cumulative marrow effect?|Chlorambucil, busulfan and melphalan [TOM p966]", "How is alopecia reduced?|Scalp cooling, by local vasospasm [TOM p966]", "Four drugs harming the lung?|Bleomycin, busulfan, cyclophosphamide and methotrexate [TOM p966]", "Which drugs cause ileus?|Vinca alkaloids [TOM p966]", "Nephrotoxic cytotoxic drugs?|Cisplatin and high-dose methotrexate [TOM p966]", "When is vinca therapy stopped?|Myalgia, neuritic pain or sensory loss [TOM p966]", "Drugs that injure tissue on leakage?|Daunorubicin, mitomycin and mustine [TOM p966]", "Two long-term effects?|Second malignancy and infertility [TOM p966]", "Why are early tumors better treated?|Higher growth fraction, less resistance and smaller load [TOM p966]"]),
]
