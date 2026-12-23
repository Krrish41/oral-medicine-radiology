# -*- coding: utf-8 -*-
"""
TOM Reference Chapter 46 (Antifungal Drugs, PDF p1000-1005).
Every fact carries its PDF page. Doses are the book's own; doubtful ones are kept as printed and marked.
The chapter's multiple choice questions (p1005) are not reproduced.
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
_BOOK = "### Likely Questions (The Textbook's Own Questions, TOM p1005, Marked TB; Others Predicted)"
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
        "id": "om_m46_" + tid, "title": title, "badge": badge, "category": _CAT,
        "reading_time": f"{max(5, round(words / 90))} min read",
        "key_points": points, "clinical_pearl": pearl,
        "sections": [_sec(f"{i}. {s['title']}", s["content"]) for i, s in enumerate(sections, 1)],
        "comparisons": comparisons, "must_draw": must_draw, "viva_questions": _vq(*viva),
    }


_LONG, _SHORT = "15-Mark Essay Model", "Short Essay Model"

CHAPTERS = [

    _topic("overview", "Antifungal Drugs: Classification, Targets and Aims", _LONG, [
        "Five classes: polyenes, azoles, pyrimidine analogs, allylamines, echinocandins (TOM p1000).",
        "Most drugs attack ergosterol of the fungal membrane (TOM p1000-1003).",
        "Echinocandins attack the cell wall; flucytosine the nucleic acid (TOM p1003).",
        "Candida causes 96 percent of opportunistic mycoses (TOM p1000).",
        "Superficial: topical first; systemic for chronic, resistant or immunocompromised (TOM p1000)."
    ], "Find why the fungus is there (denture, steroid, sugar, HIV) before you write the drug (first aim, TOM p1000; examples partly added).", [
        _lq([("L", "Classify antifungal drugs. Describe their mechanism of action and the management of oral candidiasis."), ("S", "(a) Classification of antifungal agents; (b) Mechanism of action of antifungal drugs; (c) Predisposing factors of opportunistic fungal infection."), ("B", "(1) Role of ergosterol; (2) Aims of antifungal management; (3) Two triazoles; (4) Indications for systemic therapy; (5) Organisms of candidiasis.")],
            [("Polyenes", "The polyenes are broad spectrum antifungal agents. These are natural compounds derived from fermentation of Streptomyces.", "TOM p1000")]),
        _sec("Classification", """### Five Classes *(TOM p1000)*

| Class | Drugs | Target |
| :--- | :--- | :--- |
| **1. Polyenes** | Amphotericin B, nystatin | Bind **ergosterol**: pores in the membrane |
| **2. Azoles, imidazole** | Clotrimazole, ketoconazole, miconazole, econazole | **Lanosterol 14 alpha-demethylase**: no ergosterol made *(p1001)* |
| **Azoles, triazole** | Fluconazole, itraconazole, voriconazole, posaconazole | The same |
| **3. Pyrimidine analog** | Flucytosine | **Thymidylate**: DNA and RNA *(p1003)* |
| **4. Allylamine** | Terbinafine | **Squalene epoxidase**: ergosterol *(p1003)* |
| **5. Echinocandins** | Caspofungin, micafungin, anidulafungin | **1,3-beta-D-glucan** of the cell wall *(p1003)* |"""),
        _sec("Who Gets Fungal Infection", """### Opportunistic Infection *(TOM p1000)*
* **Drugs:** steroid, immunosuppressant, antimetabolite.
* **Disease:** AIDS, diabetes mellitus, tuberculosis, leukemia, lymphoma, burns.
* **Candida** is the leading cause, **96 percent** of opportunistic mycoses; mostly *C. albicans*, also *tropicalis, parapsilosis, glabrata*.
* Superficial candidiasis rarely threatens life but lowers its quality."""),
        _sec("Aims of Management", """### Five Aims *(TOM p1000)*
1. **Identify contributory factors and eliminate them.**
2. Prevent systemic spread.
3. Reduce the fungal load.
4. Reduce discomfort.
5. Prevent infection in the immunocompromised.

**Topical** therapy for most superficial infection. **Systemic** for chronic and resistant cases, deep mycoses, and prophylaxis in the immunocompromised."""),
        _sec("Viva Pearls & Must-Draw", """* **Why ergosterol?** Human membranes have cholesterol instead; amphotericin is toxic because it binds that too *(TOM p1001)*."""),
    ], [
        _cmp("Polyene versus Azole (TOM p1000-1001)", "Point|Polyene|Azole", "Action|Binds ergosterol already there|Stops ergosterol being made", "Result|Pores and leakage|Lanosterol collects"),
        _cmp("Topical versus Systemic Therapy (TOM p1000)", "Point|Topical|Systemic", "For|Superficial infection|Chronic, resistant, deep, immunocompromised", "Example|Nystatin, clotrimazole|Fluconazole"),
    ], "Fungal cell with wall, membrane and nucleus; five arrows with class names at the wall, membrane (three) and nucleus.", [
        "Five classes of antifungal drug?|Polyenes, azoles, pyrimidine analogs, allylamines and echinocandins [TOM p1000]", "Two polyenes?|Nystatin and amphotericin B [TOM p1000]", "Target of polyenes?|Ergosterol in the fungal membrane [TOM p1000]", "Enzyme blocked by azoles?|Lanosterol 14 alpha-demethylase [TOM p1001]", "Enzyme blocked by terbinafine?|Squalene epoxidase [TOM p1003]", "Target of echinocandins?|1,3-beta-D-glucan synthesis in the cell wall [TOM p1003]", "Two imidazoles?|Clotrimazole and miconazole [TOM p1000]", "Two triazoles?|Fluconazole and itraconazole [TOM p1000]", "Share of Candida in opportunistic mycoses?|96 percent [TOM p1000]", "Commonest species in mucosal infection?|Candida albicans [TOM p1000]", "First aim of management?|Identify and remove contributory factors [TOM p1000]", "Four predisposing diseases?|AIDS, diabetes mellitus, leukemia and tuberculosis [TOM p1000]", "Three predisposing drug groups?|Steroids, immunosuppressants and antimetabolites [TOM p1000]"]),

    _topic("polyenes", "Nystatin and Amphotericin B", _LONG, [
        "Nystatin: 1950, Streptomyces noursei; not absorbed; topical only (TOM p1001).",
        "Hold 2 minutes, swallow, four times daily; 48 hours past healing (TOM p1001).",
        "Do not mix nystatin with chlorhexidine (TOM p1001).",
        "Amphotericin B: broadest, most effective, most toxic (TOM p1001).",
        "Infusion fever and chills; later nephrotoxicity (TOM p1001)."
    ], "Take the denture out before nystatin, and treat the denture too (TOM p1001).", [
        _lq([("S", "(a) Nystatin (TB); (b) Amphotericin B; (c) Lipid formulations of amphotericin B."), ("L", "Describe polyene antifungals with method of use and side effects."), ("B", "(1) Source of nystatin; (2) Nystatin and chlorhexidine; (3) Sucrose in nystatin; (4) Infusion reaction of amphotericin B; (5) Dose of amphotericin B.")],
            [("Mechanism of polyenes", "It binds to ergosterol localized in the fungal cell membrane leading to pore formation, thus increasing the permeability of the cell membrane leading to oxidative damage and in the end leaking of the cellular contents.", "TOM p1000")]),
        _sec("Nystatin", """### Profile *(TOM p1001)*
* Isolated in **1950** from *Streptomyces noursei* by Hazen (printed Hanzen) and Brown.
* **Not absorbed** from gut or skin, so topical use is safe; toxic by injection. For **superficial candidiasis**.

| Point | Details |
| :--- | :--- |
| **Method** | Apply for **2 minutes, then swallow, four times a day**; remove any prosthesis first |
| **Denture** | Powder on the tissue surface; cream on the denture |
| **Pastille** | 2 lakh units, 1 to 2 pastilles four times a day |
| **Oral candidiasis** | **1,00,000 units four times a day**, until **48 hours after healing** |
| **Never with** | **Chlorhexidine digluconate**: each inactivates the other |
| **Side effects** | Bitter, so sweetened with **sucrose**: short use in caries-prone or xerostomic patients; nausea; limited effect in the immunocompromised |
| **Trade names** | Mycostatin, Nilstat, Nystex, Biostatin |

Summary table: tablets 5 to 10 lakh units 2 to 3 times daily; also intestinal moniliasis and kala azar (as printed) *(TOM p1004)*."""),
        _sec("Amphotericin B", """### Profile *(TOM p1001)*
From *S. nodosus* (printed nodosum). Only polyene with a broad spectrum and little resistance; once the **gold standard**. Long terminal elimination, **15 days**.

| Point | Details |
| :--- | :--- |
| **Toxic because** | It also binds **cholesterol** |
| **Uses** | Candidiasis, cryptococcosis, aspergillosis, histoplasmosis, zygomycosis, coccidioidomycosis; **leishmaniasis**; to stop fungal growth in culture plates |
| **Topical** | Suspension 1 mL swish and swallow four times a day (100 mg/mL), or lozenge |
| **Systemic** | **0.3 to 0.7 mg/kg slowly over 4 to 8 hours, once a day**, diluted with glucose |
| **Infusion effects** | Fever, chills, rigors, aches, vomiting, headache |
| **Long term** | **Nephrotoxicity** |
| **Trade names** | Fungizone, Amphocin |

**Contraindications in the table:** renal impairment, epilepsy *(TOM p1004)*."""),
        _sec("Safer Forms", """### Without Sodium Deoxycholate *(TOM p1001)*
1. **ABCD** (Amphocil): colloidal dispersion.
2. **ABLC** (Abelcet): lipid complex.
3. **L-AMB** (AmBisome): liposomal.

Better tolerated, but costly and hard to get."""),
        _sec("Viva Pearls & Must-Draw", """* **Time gap:** use chlorhexidine and nystatin at different times *(interaction TOM p1001; spacing advice added)*."""),
    ], [
        _cmp("Nystatin versus Amphotericin B (TOM p1001)", "Point|Nystatin|Amphotericin B", "Absorbed|No|Given IV", "Used for|Superficial candidiasis|Deep and superficial mycoses", "Main problem|Taste, sucrose|Kidney, infusion fever"),
        _cmp("Conventional versus Lipid Amphotericin (TOM p1001)", "Point|Conventional|Lipid forms", "Carrier|Sodium deoxycholate|Colloid, lipid, liposome", "Drawback|Toxic|Cost"),
    ], "Fungal membrane with ergosterol pegs, barrel-shaped pore made by the drug, contents leaking; below, denture with nystatin powder.", [
        "Source of nystatin?|Streptomyces noursei [TOM p1001]", "Why is nystatin only topical?|It is not absorbed and is toxic by injection [TOM p1001]", "How is nystatin suspension used?|Hold for two minutes, then swallow, four times daily [TOM p1001]", "How long is nystatin continued?|48 hours after the lesions heal [TOM p1001]", "Which mouthwash inactivates nystatin?|Chlorhexidine [TOM p1001]", "Why caution in caries-prone patients?|High sucrose content [TOM p1001]", "Former gold standard antifungal?|Amphotericin B [TOM p1001]", "Why is amphotericin B toxic to humans?|It binds cholesterol [TOM p1001]", "IV dose of amphotericin B?|0.3 to 0.7 mg/kg over 4 to 8 hours once daily [TOM p1001]", "Immediate effects of the infusion?|Fever, chills and rigors [TOM p1001]", "Long term toxicity?|Nephrotoxicity [TOM p1001]", "Three lipid forms?|Colloidal dispersion, lipid complex and liposomal [TOM p1001]", "Parasitic disease treated with amphotericin B?|Leishmaniasis [TOM p1001]", "How are dentures treated?|Nystatin powder or cream on the tissue surface [TOM p1001]"]),

    _topic("imidazoles", "Clotrimazole, Miconazole and Ketoconazole", _LONG, [
        "Azoles block ergosterol synthesis through cytochrome P-450 (TOM p1001).",
        "Clotrimazole troche 10 mg five times a day (TOM p1001).",
        "Miconazole 50 mg buccal tablet once a day (TOM p1001-1002).",
        "Ketoconazole 200 to 400 mg with food; hepatotoxic (TOM p1002).",
        "Angular cheilitis: miconazole or 2 percent ketoconazole cream (TOM p1001-1002)."
    ], "One sticky tablet over the canine fossa equals five troches a day (TOM p1001-1002).", [
        _lq([("S", "(a) Clotrimazole; (b) Miconazole mucoadhesive buccal tablet; (c) Ketoconazole; (d) Mechanism of azoles."), ("L", "Describe the topical antifungal drugs used in oral candidiasis."), ("B", "(1) First azole; (2) Dose of clotrimazole troche; (3) Site of the buccal tablet; (4) Hepatotoxic antifungal; (5) Drugs for angular cheilitis.")],
            [("Mechanism of azoles", "They inhibit fungal lanosterol 14a demethylase, a cytochrome P-450 enzyme mediating rate limiting step in ergosterol biosynthesis, thereby depleting ergosterol in the fungal membrane with accumulation of lanosterol precursors.", "TOM p1001")]),
        _sec("The Azole Group", """### Background *(TOM p1001)*
Benzimidazole, the first azole, **1944**; clotrimazole, the first derivative made, late 1960s. The most used antifungals; broad spectrum."""),
        _sec("Three Imidazoles", """### Compared *(TOM p1001-1002)*

| Point | Clotrimazole | Miconazole | Ketoconazole |
| :--- | :--- | :--- | :--- |
| **Role** | Common **first line topical** in oral candidiasis; antistaphylococcal | Alternative to clotrimazole | First **oral systemic** imidazole, **1976** |
| **Form** | **10 mg troche**, 1 percent cream, gel, lotion, mouth paint | Cream; **50 mg mucoadhesive buccal tablet** | 200 mg tablet; 2 percent cream |
| **Dose** | **Five times a day**, dissolve over 15 to 20 minutes; three times for prophylaxis | **Once daily for 7 to 14 days** | **200 to 400 mg once daily**; child 3 mg/kg |
| **Absorption** | None through skin | Local | Good in **acid**: take with food |
| **Side effects** | Nausea, bad taste, itching; **sucrose** | | Nausea, **hepatotoxicity**, adrenal and testicular effects |
| **Trade name** | Candid, Mycelex | Oravig | Nizoral |
| **Special use** | Skin and mouth | **Angular cheilitis**, denture surface | Angular cheilitis (cream); **fluconazole-resistant Candida in AIDS** |

Ketoconazole has a high affinity for **keratin**; a potent inhibitor of cytochrome P450. **Test liver function if used over 30 days.** Contraindicated below 2 years *(TOM p1004)*."""),
        _sec("The Buccal Tablet", """### How to Place It *(TOM p1001-1002)*
1. Put it on the **upper gum over the canine fossa**.
2. Close the mouth; press the cheek gently for **30 seconds**.
3. Leave until **next morning**.
4. Do not crush, chew or break.

It sticks because of its **milk protein concentrate**. One tablet is as effective as clotrimazole five times a day."""),
        _sec("Viva Pearls & Must-Draw", """* **Milk allergy** is the thing to ask about before the buccal tablet *(composition TOM p1001; advice added)*."""),
    ], [
        _cmp("Clotrimazole Troche versus Miconazole Tablet (TOM p1001-1002)", "Point|Clotrimazole|Miconazole", "Strength|10 mg|50 mg", "Times a day|Five|Once", "Sugar|High|Not stated"),
        _cmp("Imidazole versus Triazole (TOM p1000-1002)", "Point|Imidazole|Triazole", "Example|Ketoconazole|Fluconazole", "Used mostly|On the surface|By mouth or vein"),
    ], "Upper canine fossa with a round tablet and a pressing finger; beside it the block lanosterol to ergosterol.", [
        "Which enzyme do azoles block?|Lanosterol 14 alpha-demethylase [TOM p1001]", "What collects in the membrane?|Lanosterol precursors [TOM p1001]", "First line topical drug for superficial oral candidiasis?|Clotrimazole [TOM p1001]", "Dose of the clotrimazole troche?|10 mg five times a day [TOM p1001]", "How long does a troche take to dissolve?|15 to 20 minutes [TOM p1001]", "Strength of the miconazole buccal tablet?|50 mg [TOM p1001]", "Where is it placed?|Upper gum over the canine fossa [TOM p1002]", "Why does it stick?|Milk protein concentrate [TOM p1001]", "Duration of miconazole tablets?|7 to 14 days, once daily [TOM p1002]", "Dose of ketoconazole?|200 to 400 mg once daily [TOM p1002]", "Main toxicity of ketoconazole?|Hepatotoxicity [TOM p1002]", "When is liver function tested?|If treatment exceeds 30 days [TOM p1002]", "Why take ketoconazole with food?|It is absorbed at low pH [TOM p1002]", "Strength of ketoconazole cream?|2 percent [TOM p1002]"]),

    _topic("triazoles", "Fluconazole, Itraconazole, Voriconazole and Posaconazole", _LONG, [
        "Fluconazole 200 mg first day, 100 mg daily for 2 to 3 weeks (TOM p1002).",
        "Itraconazole solution 100 to 200 mg daily for 1 to 2 weeks (TOM p1002).",
        "Voriconazole: first line in invasive aspergillosis (TOM p1002).",
        "Posaconazole: with a fatty meal; for resistant Candida (TOM p1002).",
        "All interact with other drugs through cytochrome enzymes (TOM p1002)."
    ], "Before fluconazole, ask about warfarin and phenytoin (interactions TOM p1002; warfarin named as an example).", [
        _lq([("S", "(a) Fluconazole; (b) Itraconazole; (c) Voriconazole; (d) Posaconazole."), ("L", "Describe the systemic azoles used in oral medicine."), ("B", "(1) Loading dose of fluconazole; (2) Interactions of fluconazole; (3) Drug of choice for invasive aspergillosis; (4) Posaconazole with food; (5) Visual side effect.")],
            [("Fluconazole", "It is a bis-triazole discovered in 1990.", "TOM p1002")]),
        _sec("Four Triazoles", """### Compared *(TOM p1002-1003)*

| Point | Fluconazole | Itraconazole | Voriconazole | Posaconazole |
| :--- | :--- | :--- | :--- | :--- |
| **Spectrum** | Yeasts, dermatophytes, dimorphic fungi | Broad; skin, oral, esophageal, vaginal | Broad; **10 to 500 times** fluconazole; *Aspergillus, Fusarium* | Extended; **resistant Candida** |
| **Main use** | **Mucosal candidiasis**, prophylaxis, long courses | Oral and esophageal candidiasis, nails | **First line in invasive aspergillosis**; not for prophylaxis | Prevention in neutropenia and graft versus host disease; second line in aspergillosis |
| **Dose** | **200 mg stat, then 100 mg daily, 2 to 3 weeks**; or 50 mg/day | 100 to 200 mg once daily, 1 to 2 weeks | 200 to 300 mg twice a day | 100 mg twice on day 1, then 100 mg daily for 13 days |
| **Food** | With or without | **With food**, acid | **Empty stomach**, 1 hour before or after | **Fatty meal**, within 20 minutes |
| **Side effects** | Nausea, headache | Nausea, headache, abdominal pain, neuropathy, rash | **Blurred vision, light sensitivity**, vomiting, diarrhea, dry mouth | Gut upset, raised liver enzyme |
| **Interactions** | Anticoagulants, phenytoin, rifampin, cyclosporine A | Strong, through **CYP3A4** (printed CPY3A4) | CYP450 | |
| **Trade names** | Flunol, Fluvin, Diflucan | Sporanox, Onmel | Vfend | Noxafil |"""),
        _sec("Extra Points", """### Fluconazole *(TOM p1002)*
Water soluble, well absorbed and tolerated, but may **induce resistance**. Response in **5 to 7 days**; with 50 mg/day within 10 days. The book says it is metabolized in the kidney.

### Itraconazole *(TOM p1002)*
Solution is absorbed better than the capsule. **Onychomycosis:** 200 mg/day for 3 to 5 months, or 400 mg/day for one week a month for 3 months.

### Posaconazole *(TOM p1002-1003)*
**Refractory** oropharyngeal candidiasis: **400 mg twice a day**; most need 21 to 28 days."""),
        _sec("Viva Pearls & Must-Draw", """* **Food rule:** posaconazole fat, itraconazole food, voriconazole none, fluconazole either *(TOM p1002)*."""),
    ], [
        _cmp("Fluconazole versus Itraconazole (TOM p1002)", "Point|Fluconazole|Itraconazole", "Food|Any time|With food", "Loading|200 mg|None stated", "Interactions|Several|Strong, CYP3A4"),
        _cmp("Voriconazole versus Posaconazole (TOM p1002)", "Point|Voriconazole|Posaconazole", "Aspergillosis|First line|Second line", "Prophylaxis|Not licensed|Yes", "Food|Empty stomach|Fatty meal"),
    ], "Calendar strip: day 1 two capsules (200 mg), days 2 to 14 or 21 one capsule (100 mg); beside it four plates showing the food rule.", [
        "Dose of fluconazole in oral candidiasis?|200 mg on day 1, then 100 mg daily for 2 to 3 weeks [TOM p1002]", "When is clinical response seen?|In 5 to 7 days [TOM p1002]", "Main weakness of fluconazole?|It may induce resistance [TOM p1002]", "Four drugs that interact with fluconazole?|Anticoagulants, phenytoin, rifampin and cyclosporine [TOM p1002]", "Better absorbed form of itraconazole?|Oral solution [TOM p1002]", "Enzyme behind itraconazole interactions?|CYP3A4 [TOM p1002]", "Itraconazole pulse for nails?|400 mg a day for one week a month for 3 months [TOM p1002]", "Drug for invasive aspergillosis?|Voriconazole [TOM p1002]", "Eye effect of voriconazole?|Blurred vision and light sensitivity [TOM p1002]", "How is voriconazole taken?|On an empty stomach [TOM p1002]", "How is posaconazole taken?|Within 20 minutes of a full, fatty meal [TOM p1002]", "Posaconazole dose in refractory candidiasis?|400 mg twice daily [TOM p1002]", "Posaconazole protects which patients?|Neutropenic leukemia and graft versus host disease [TOM p1002]", "Potency of voriconazole?|10 to 500 times fluconazole [TOM p1002]"]),

    _topic("other_classes", "Flucytosine, Terbinafine and Echinocandins", _LONG, [
        "Flucytosine becomes 5-fluorouracil inside the fungus (TOM p1003).",
        "Flucytosine is combined, usually with amphotericin B (TOM p1003).",
        "Terbinafine: fungicidal, for skin and nails (TOM p1003).",
        "Echinocandins: IV only, fungicidal on Candida (TOM p1003).",
        "Caspofungin: dilute in saline, never dextrose (TOM p1003)."
    ], "Echinocandin hits the wall, which human cells do not have: that is why it is so well tolerated (target TOM p1003; reason added).", [
        _lq([("S", "(a) Echinocandins; (b) Caspofungin; (c) Terbinafine; (d) Flucytosine."), ("L", "Describe the newer antifungal drugs."), ("B", "(1) Mode of action of echinocandins; (2) Flucytosine toxicity; (3) Diluent for caspofungin; (4) Squalene epoxidase; (5) Dose of anidulafungin.")],
            [("Echinocandins", "They inhibit synthesis of 1,3-beta-D-glucan, an essential polysaccharide component in the cell wall of Candida and Aspergillus species.", "TOM p1003"),
             ("Allylamines", "They inhibit ergosterol synthesis at the level of squalene epoxidase.", "TOM p1003")]),
        _sec("Flucytosine", """### 5-Fluorocytosine *(TOM p1003)*
* Found in **1964**. In the fungus: **5-fluorouracil**, then 5-fluorodeoxyuridylic acid, which blocks **thymidylate**; DNA and RNA fail.
* *Candida, Cryptococcus, Aspergillus*. Standard of care in **cryptococcal meningitis**; combined in invasive or refractory candidiasis.
* **Resistance develops during therapy**, so **combine**, mostly with amphotericin B.
* **100 to 150 mg/kg/day.** Ancobon 250, 500 mg.
* **Marrow suppression**, raised transaminase."""),
        _sec("Terbinafine", """### Allylamine *(TOM p1003)*
* From naftifine; the only one of its class used in treatment. Little effect on human cholesterol synthesis.
* **Fungicidal** for dermatophytes, molds, dimorphic fungi; concentrates in **skin and sebum**.
* **1 percent cream; 250 mg/day** oral, 2 to 6 weeks *(TOM p1004)*. Lamisil.
* Liver dysfunction is a contraindication *(TOM p1004)*."""),
        _sec("Echinocandins", """### Group *(TOM p1003)*
Cilofungin, the first (1980), was withdrawn for toxicity. They disrupt the wall and lyse the cell. **No oral absorption: IV over 1 to 2 hours.** Active on fluconazole- and itraconazole-resistant *Candida*. Preferred over fluconazole and amphotericin B in **renal and hepatic insufficiency**; used more and more in disseminated candidiasis.

| Point | Caspofungin | Micafungin | Anidulafungin |
| :--- | :--- | :--- | :--- |
| **Source** | *Glarea lozoyensis* | Natural fungal product | Semisynthetic |
| **Use** | *Candida, Aspergillus* (does not kill it, limits lung injury), *Histoplasma, Blastomyces, Coccidioides* | *Candida*, azole-resistant too | Invasive, esophageal candidiasis, candidemia |
| **Dose** | 50 or 70 mg vial in 0.9 percent **saline**, 250 mL; **never dextrose** | 150 mg/day for 10 to 30 days; disseminated 100 mg/day for 10 to 47; HIV 50 to 150 mg | Esophageal: 100 mg, then 50 mg daily. Candidemia: 200 mg, then 100 mg |
| **Diluent** | Saline only | Not stated | Sterile water, then **5 percent dextrose or saline** |
| **Trade name** | Cancidas | Mycamine | Eraxis |

Caspofungin: 96 to 99 percent protein bound; does not depend on or inhibit cytochrome P450; fever, phlebitis, headache, nausea."""),
        _sec("Viva Pearls & Must-Draw", """* **Fungicidal:** terbinafine and echinocandins *(TOM p1003)*."""),
    ], [
        _cmp("Terbinafine versus Azole (TOM p1001, p1003)", "Point|Terbinafine|Azole", "Enzyme|Squalene epoxidase|14 alpha-demethylase", "Best for|Nail and skin|Candida"),
        _cmp("Echinocandin versus Amphotericin B (TOM p1001, p1003)", "Point|Echinocandin|Amphotericin B", "Target|Cell wall|Membrane", "Kidney|Safe|Toxic"),
        _cmp("Caspofungin versus Anidulafungin (TOM p1003-1004)", "Point|Caspofungin|Anidulafungin", "Dextrose|Never|Allowed", "Vial or dose|50, 70 mg|100 or 200 mg loading"),
    ], "Ergosterol pathway: squalene, lanosterol, ergosterol, with terbinafine at the first and azole at the second step; separate wall drawing with echinocandin.", [
        "Active form of flucytosine?|5-fluorouracil, then 5-fluorodeoxyuridylic acid [TOM p1003]", "Why is flucytosine not used alone?|Resistance develops during therapy [TOM p1003]", "Classical use of flucytosine?|Cryptococcal meningitis [TOM p1003]", "Dose of flucytosine?|100 to 150 mg/kg/day [TOM p1003]", "Toxicity of flucytosine?|Bone marrow suppression [TOM p1003]", "Where does terbinafine concentrate?|Skin and sebum [TOM p1003]", "Oral dose of terbinafine?|250 mg a day [TOM p1004]", "Route of echinocandins?|Intravenous only [TOM p1003]", "Three echinocandins?|Caspofungin, micafungin and anidulafungin [TOM p1003]", "Which fluid is never used for caspofungin?|Dextrose [TOM p1003]", "First echinocandin tried and withdrawn?|Cilofungin [TOM p1003]", "Echinocandins are preferred in which patients?|Those with renal or hepatic insufficiency [TOM p1003]", "Anidulafungin in candidemia?|200 mg on day 1, then 100 mg daily [TOM p1004]", "Source of caspofungin?|Glarea lozoyensis [TOM p1003]"]),

    _topic("hiv_refractory", "Antifungal Treatment in HIV and Refractory Candidiasis", _LONG, [
        "Over 90 percent of AIDS patients get oropharyngeal candidiasis (TOM p1004).",
        "Fluconazole 200 mg then 100 mg daily for 2 weeks is most used (TOM p1004).",
        "Response is slower and relapse commoner in HIV (TOM p1004).",
        "Refractory: posaconazole 400 mg twice a day or IV echinocandin (TOM p1004).",
        "Advanced HIV: continue suppressive therapy (TOM p1004)."
    ], "White patches in a young adult with no denture, no steroid and no diabetes: think of HIV (candidiasis as a first sign, TOM p1004; wording added).", [
        _lq([("S", "(a) Antifungal treatment in HIV infection (TB); (b) Refractory mucosal candidiasis; (c) Antifungal combinations."), ("L", "Discuss the management of oropharyngeal candidiasis in a patient with HIV infection."), ("B", "(1) Species in HIV candidiasis; (2) Reasons for relapse; (3) Dose of fluconazole in HIV; (4) Suppressive therapy; (5) Three antifungal combinations.")],
            [("Candidiasis and HIV", "Mucocutaneous candidiasis is one of the first signs of human immunodeficiency virus (HIV) infection.", "TOM p1004")]),
        _sec("Candidiasis in HIV", """### Facts *(TOM p1004)*
* **Over 90 percent** of AIDS patients develop oropharyngeal and another **10 percent** esophageal candidiasis.
* *C. albicans* **70 to 80 percent**; *glabrata* and *tropicalis* 5 to 8 percent each.
* Drugs work **less well, more slowly, with more relapse** than in cancer patients. They lower the number of organisms but rarely eradicate them.
* Without **immune reconstitution** nearly all relapse. Repeated courses bring **resistance and cross-resistance**."""),
        _sec("Treatment", """### Drugs in HIV *(TOM p1004)*

| Drug | Place | Dose |
| :--- | :--- | :--- |
| **Fluconazole** | **Most commonly used** | 200 mg stat, 100 mg daily, **2 weeks** |
| **Posaconazole, echinocandins** | As effective as fluconazole | |
| **Amphotericin B** | Reserved for refractory cases | 0.15 to 0.3 mg/kg/day, 10 to 14 days |
| **Flucytosine** | Resistance during therapy | 100 to 150 mg/kg/day |

Azoles have largely replaced topical polyenes in AIDS. **In advanced HIV continue suppressive therapy** to lengthen disease-free intervals."""),
        _sec("Refractory Mucosal Candidiasis", """### Six Options *(TOM p1004)*

| Drug | Dose |
| :--- | :--- |
| **Posaconazole suspension** | 400 mg twice a day |
| **Fluconazole** | 800 to 1600 mg/day |
| **Itraconazole solution** | 200 mg/day |
| **Anidulafungin** | 100 mg IV daily |
| **Caspofungin** | 50 mg IV daily |
| **Micafungin** | 150 mg IV daily |

### Combinations *(TOM p1004)*
Fluconazole with **flucytosine**, with an **echinocandin**, or with **terbinafine**."""),
        _sec("Summary Table", """### Table 46.1 *(TOM p1004)*

| Drug | Trade name | Dose | Contraindication |
| :--- | :--- | :--- | :--- |
| **Amphotericin B** | Fungizone | 50 to 100 mg four times a day oral; 0.3 mg/kg infusion | Renal impairment, epilepsy |
| **Nystatin** | Mycostatin | 5 to 10 lakh units 2 to 3 times | Hypersensitivity |
| **Ketoconazole** | Nizral, Tocon | 200 mg once or twice a day | Below 2 years |
| **Terbinafine** | Exifine, Sebifin | 250 mg/day, 2 to 6 weeks | Hypersensitivity, liver dysfunction |
| **Fluconazole** | F-zole, Fluzone | 200 mg, then 100 mg daily | Hypersensitivity |
| **Itraconazole** | Itrole, Canditral | 100 to 200 mg daily for 6 months | Hypersensitivity |
| **Caspofungin** | Cancidas | 50 or 70 mg vials | Hypersensitivity |"""),
        _sec("Viva Pearls & Must-Draw", """* **The best antifungal in HIV is antiretroviral therapy**: it rebuilds immunity *(need for immune reconstitution TOM p1004; wording added)*."""),
    ], [
        _cmp("Candidiasis in HIV versus Cancer Patients (TOM p1004)", "Point|HIV|Cancer", "Drug effect|Less|More", "Time to respond|Longer|Shorter", "Relapse|Higher|Lower"),
        _cmp("First Episode versus Refractory (TOM p1004)", "Point|First episode|Refractory", "Fluconazole|100 mg daily after 200 mg|800 to 1600 mg/day", "Other choice|Topical clotrimazole|Posaconazole, echinocandin"),
    ], "Stair of treatment: clean and remove cause, topical, fluconazole, posaconazole, IV echinocandin; arrow back labelled relapse without immune recovery.", [
        "How many AIDS patients develop oropharyngeal candidiasis?|Over 90 percent [TOM p1004]", "How many more develop esophageal candidiasis?|10 percent [TOM p1004]", "Share of Candida albicans in HIV lesions?|70 to 80 percent [TOM p1004]", "Most commonly used antifungal in HIV?|Fluconazole [TOM p1004]", "Its dose?|200 mg stat, then 100 mg daily for 2 weeks [TOM p1004]", "Why does candidiasis recur in AIDS?|Immunity is not restored and the yeast is not eradicated [TOM p1004]", "Amphotericin B dose in refractory HIV cases?|0.15 to 0.3 mg/kg/day for 10 to 14 days [TOM p1004]", "Posaconazole dose in refractory disease?|400 mg twice a day [TOM p1004]", "Fluconazole dose in refractory disease?|800 to 1600 mg a day [TOM p1004]", "Caspofungin dose in refractory disease?|50 mg IV daily [TOM p1004]", "Three partners of fluconazole in combination?|Flucytosine, echinocandins and terbinafine [TOM p1004]", "What is needed in advanced HIV after cure?|Continued suppressive therapy [TOM p1004]", "Two consequences of repeated courses?|Resistance and cross-resistance [TOM p1004]"]),
]
