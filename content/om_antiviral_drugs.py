# -*- coding: utf-8 -*-
"""
TOM Reference Chapter 41 (Antiviral Drugs, PDF p968-974).
Every fact carries its PDF page. Doses are the book's own; doubtful ones are kept as printed and marked.
Flow charts 41.1 and 41.2 and Figures 41.1 and 41.2 were read from the page images. The multiple choice questions are not reproduced.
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
_BOOK = "### Likely Questions (The Textbook's Own Questions, TOM p974, Marked TB; Others Predicted)"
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
        "id": "om_m41_" + tid, "title": title, "badge": badge, "category": _CAT,
        "reading_time": f"{max(5, round(words / 90))} min read",
        "key_points": points, "clinical_pearl": pearl,
        "sections": [_sec(f"{i}. {s['title']}", s["content"]) for i, s in enumerate(sections, 1)],
        "comparisons": comparisons, "must_draw": must_draw, "viva_questions": _vq(*viva),
    }


_LONG, _SHORT = "15-Mark Essay Model", "Short Essay Model"

CHAPTERS = [

    _topic("principles", "Antiviral Drugs: Viral Replication, Targets and Classification", _LONG, [
        "A virus uses the host's machinery, so selective drugs are hard to make (TOM p968).",
        "Steps: fusion, uncoating, early proteins, nucleic acid, assembly, release (TOM p968).",
        "Groups: anti-herpes, anti-HIV, anti-influenza, non-selective (TOM p968).",
        "Amantadine blocks uncoating; oseltamivir blocks neuraminidase (TOM p969).",
        "Enfuvirtide blocks fusion; maraviroc blocks a co-receptor (TOM p969)."
    ], "Name the step first, the drug second: every antiviral is a block at one step of the viral life cycle (TOM p968).", [
        _lq([("L", "Classify antiviral drugs. Describe viral replication and the site of action of each group."), ("S", "(a) Targets of antiviral drugs; (b) Classification of antiviral drugs; (c) Anti-influenza drugs."), ("B", "(1) Uncoating inhibitors; (2) Neuraminidase inhibitors; (3) Fomivirsen; (4) Non-selective antiviral drugs; (5) Why viral chemotherapy is difficult.")],
            [("Sites of action", "Antiviral drug can act at any stage of viral replication.", "TOM p968")]),
        _sec("Why Viral Chemotherapy Is Difficult", """### The Problem *(TOM p968)*
* It requires **interference with cellular metabolism in the host**.
* The opening: infected cells contain **virus directed enzymes**, and some viruses have enzymes of their own with a higher affinity for some inhibitors than the cell's enzymes.
* Wide use over the past decade has led to **resistance**."""),
        _sec("Viral Replication", """### Steps in Order *(TOM p968)*
1. **Fusion** of the virus with the host cell membrane and penetration.
2. **Uncoating.**
3. Synthesis of **early proteins**, such as DNA polymerase.
4. Synthesis and processing of **nucleic acids**.
5. **Packaging and assembly.**
6. **Release** with the help of **neuraminidase**, then infection of other cells.

Drugs can act at any of these steps."""),
        _sec("Classification", """### By Virus *(TOM p968)*

| Group | Drugs |
| :--- | :--- |
| **Anti-herpes** | Acyclovir, famciclovir, ganciclovir, foscarnet, idoxuridine |
| **Antiretroviral (anti-HIV)** | See the antiretroviral topics |
| **Anti-influenza** | Amantadine, rimantadine |
| **Non-selective** | Interferon alpha, ribavirin, lamivudine |"""),
        _sec("Targets and Strategies", """### Table 41.1 *(TOM p969)*
Drugs marked (dev) are printed in italics: still in development when the table was made (Anderson et al, 2009).

| Target | Mechanism | Drugs | Virus |
| :--- | :--- | :--- | :--- |
| **Viral enzyme** | Polymerase | Acyclovir, ganciclovir, penciclovir | Herpes |
| | Polymerase | Lamivudine, adefovir, entecavir | HBV |
| | Polymerase | Valopicitabine (dev) | HCV |
| | Protease | Amprenavir, atazanavir, ritonavir, tipranavir | HIV |
| | Protease | VX-950 (dev) | HCV |
| | Neuraminidase | Oseltamivir, zanamivir | Influenza |
| **Cellular** | Receptor or co-receptor | Maraviroc; vicriviroc, TNX-355, Pro-140 (dev) | HIV |
| | Capping enzyme | Ribavirin | HCV |
| | Immune response | Interferons | HBV, HCV |
| | Immune response | Actilon (dev) | HCV |
| **Other viral** | Attachment proteins | BMS-488043 (dev) | HIV |
| | Fusion proteins | Enfuvirtide | HIV |
| | Uncoating | Amantadine, rimantadine | Influenza |
| | Uncoating | Pleconaril (dev) | Picornaviruses |
| | Virion maturation | Bevirimat, UK-201844 (dev) | HIV |
| **Novel** | Antisense RNA; ribozymes | Fomivirsen | CMV retinitis |"""),
        _sec("Viva Pearls & Must-Draw", """* **Interferon and ribavirin** act through the host cell, so they work on more than one virus *(TOM p968-969)*."""),
    ], [
        _cmp("Viral versus Cellular Targets (TOM p969)", "Point|Viral target|Cellular target", "Example|Polymerase, protease, neuraminidase|Receptor, capping enzyme, immune response", "Drug|Acyclovir, ritonavir, oseltamivir|Maraviroc, ribavirin, interferon"),
        _cmp("Two Kinds of Influenza Drug (TOM p969)", "Point|Amantadine, rimantadine|Oseltamivir, zanamivir", "Step|Uncoating|Release (neuraminidase)"),
    ], "One host cell with a virus entering at the left and leaving at the right; six numbered steps, one drug beside each.", [
        "Why is viral chemotherapy difficult?|It interferes with the metabolism of the host cell [TOM p968]", "First step of viral replication?|Fusion with the host cell membrane [TOM p968]", "Which enzyme helps release of virus?|Neuraminidase [TOM p968]", "Example of an early protein?|DNA polymerase [TOM p968]", "Two drugs that block uncoating?|Amantadine and rimantadine [TOM p969]", "Two neuraminidase inhibitors?|Oseltamivir and zanamivir [TOM p969]", "Which virus do neuraminidase inhibitors treat?|Influenza [TOM p969]", "Name three non-selective antiviral drugs.|Interferon alpha, ribavirin and lamivudine [TOM p968]", "Name an HIV fusion inhibitor.|Enfuvirtide [TOM p969]", "Target of maraviroc?|A co-receptor on the host cell [TOM p969]", "Target of ribavirin?|Capping enzyme [TOM p969]", "What is fomivirsen used for?|CMV retinitis [TOM p969]", "Mechanism of fomivirsen?|Antisense RNA [TOM p969]", "Name four anti-herpes drugs.|Acyclovir, famciclovir, ganciclovir and foscarnet [TOM p968]"]),

    _topic("acyclovir", "Acyclovir", _LONG, [
        "Guanosine analogue; needs viral thymidine kinase (TOM p968-969).",
        "Most sensitive: HSV-1, then HSV-2, then zoster and EBV; not CMV (TOM p969).",
        "Primary HSV: 200 mg five times a day (TOM p969).",
        "HZV: 800 mg every 4 hours for 7 to 14 days (TOM p969).",
        "Nephrotoxic when injected: keep the patient hydrated (TOM p969)."
    ], "Start within 72 hours of the vesicles; after that the virus has already done its copying (TOM p969).", [
        _lq([("L", "Describe the mechanism, uses, dose and adverse effects of acyclovir."), ("S", "(a) Mechanism of action of acyclovir; (b) Drug treatment of herpes labialis; (c) Adverse effects of acyclovir."), ("B", "(1) Role of thymidine kinase; (2) Oral bioavailability of acyclovir; (3) Topical acyclovir; (4) Dose in herpes zoster; (5) Prophylactic dose.")],
            [("Acyclovir", "Acyclovir (ZOVIRAX) is a guanosine analogue active against herpes simplex virus (HSV1 and HSV2) and varicella zoster virus.", "TOM p968-969"),
             ("Antiherpes drugs", "These drugs are mostly antimetabolite and inhibit DNA polymerase after bioactivation by kinase.", "TOM p968")]),
        _sec("Mechanism", """### Three Phosphates, Two Kinases *(TOM p969)*
1. **Herpes-specific thymidine kinase** turns acyclovir into the **monophosphate**. Only infected cells have this enzyme.
2. **Cellular kinases** make the **triphosphate**.
3. The triphosphate **competitively inhibits herpes DNA polymerase**.
4. It is also built into viral DNA and causes **chain termination**.

So it has little activity in cells without virus.

### Spectrum *(TOM p969)*
**H. simplex I > H. simplex II > herpes zoster = EBV.** Not active against **CMV**."""),
        _sec("Kinetics", """### Points *(TOM p969)*
* Topical, oral or intravenous.
* Oral bioavailability **20 percent only** (also given as 10 to 20 percent).
* Very short half-life; intracellular half-life **less than one hour**: multiple daily doses.
* Excreted mainly by the **kidney**. **Dehydration increases nephrotoxicity**, so maintain hydration.
* These limits led to **famciclovir and valacyclovir**."""),
        _sec("Uses and Dose", """### Doses *(TOM p969)*

| Use | Dose |
| :--- | :--- |
| **Primary HSV** | 200 mg five times a day |
| **Primary HSV in children** | 15 mg/kg: fewer days of fever and viral shedding |
| **Oral, to shorten healing** | 200 to 400 mg: less pain, smaller lesion, less shedding |
| **Recurrent herpes labialis, salivary viral infection** | 400 mg four times a day for 5 days |
| **Herpes zoster** | 800 mg every 4 hours for 7 to 14 days |
| **Topical** | **5 percent** cream or ointment four times a day for 4 days |
| **Prophylaxis of HSV** | 200 mg three times or 400 mg twice a day |

It is the drug of choice for herpes infections; also used for mucocutaneous and genital herpes. It helps if the patient comes **within 72 hours** of the vesicles."""),
        _sec("Adverse Effects", """### By Route *(TOM p969-970)*

| Route | Effects |
| :--- | :--- |
| **Topical** | Stinging, burning after each application |
| **Oral** | Headache, nausea, malaise |
| **Parenteral** | **Nephrotoxicity**, dose dependent; neurotoxicity |
| **Others** | Rash, sweating, emesis, tremor, lethargy, disorientation, hallucination, convulsion, coma |

**Contraindication:** hypersensitivity."""),
        _sec("Viva Pearls & Must-Draw", """* **Selective toxicity in one line:** the virus itself switches the drug on *(TOM p969)*."""),
    ], [
        _cmp("First versus Later Phosphorylation (TOM p969)", "Point|First phosphate|Second and third", "Enzyme|Viral thymidine kinase|Cellular kinase", "Where|Infected cell only|Any cell"),
        _cmp("Acyclovir Dose: Simplex versus Zoster (TOM p969)", "Point|Primary simplex|Zoster", "Dose|200 mg five times a day|800 mg every 4 hours", "Duration|Not stated|7 to 14 days"),
    ], "Arrow from acyclovir to monophosphate (viral thymidine kinase) to triphosphate (cell kinase), then a DNA chain stopped by a red cap.", [
        "Acyclovir is an analogue of what?|Guanosine [TOM p968]", "Which enzyme activates acyclovir first?|Viral thymidine kinase [TOM p969]", "What is the active form?|Acyclovir triphosphate [TOM p969]", "Two actions of the triphosphate?|Inhibits herpes DNA polymerase and terminates the DNA chain [TOM p969]", "Most sensitive virus?|Herpes simplex I [TOM p969]", "Which herpes group virus is not covered?|CMV [TOM p969]", "Oral bioavailability of acyclovir?|About 20 percent [TOM p969]", "Dose in primary HSV?|200 mg five times a day [TOM p969]", "Dose in children with primary HSV?|15 mg/kg [TOM p969]", "Dose in zoster?|800 mg every 4 hours for 7 to 14 days [TOM p969]", "Strength of topical acyclovir?|5 percent [TOM p969]", "Within how many hours should treatment start?|72 hours of vesicle eruption [TOM p969]", "Major toxicity by the parenteral route?|Nephrotoxicity [TOM p970]", "Why keep the patient hydrated?|Dehydration increases nephrotoxicity [TOM p969]", "Local effect of the cream?|Stinging and burning [TOM p969]"]),

    _topic("congeners", "Valacyclovir, Penciclovir and Famciclovir", _LONG, [
        "Valacyclovir: ester of acyclovir, 3 to 4 times the bioavailability (TOM p970).",
        "Penciclovir: 1 percent cream every 2 hours for 4 days (TOM p970).",
        "Famciclovir: oral prodrug of penciclovir, 500 mg three times a day for 7 days in zoster (TOM p970).",
        "Penciclovir stays active 10 to 20 hours in the infected cell (TOM p970).",
        "Valacyclovir in immunocompromised patients: hemolytic uremic syndrome (TOM p970)."
    ], "The tingle is the time to treat: once the lip lesion shows, erythema multiforme may no longer be aborted (TOM p970).", [
        _lq([("L", "Describe the newer anti-herpes drugs and their advantages over acyclovir."), ("S", "(a) Valacyclovir; (b) Famciclovir; (c) Penciclovir cream; (d) Prevention of herpes associated erythema multiforme."), ("B", "(1) Prodrug of penciclovir; (2) Dose of valacyclovir in herpes labialis; (3) Prophylactic valacyclovir; (4) Contraindications of valacyclovir; (5) Adverse effects of famciclovir.")],
            [("Valacyclovir (printed valganciclovir)", "valganciclovir is the L-valyl ester of acyclovir.", "TOM p970"),
             ("Penciclovir (printed Pencyclovir)", "Pencyclovir (Denavir) is a cyclic nucleoside analog similar to ACV.", "TOM p970")]),
        _sec("Valacyclovir", """### Profile *(TOM p970)*
The **L-valyl ester of acyclovir** (the paragraph opens with the misprint "valganciclovir"). Long half-life; converted to acyclovir in the liver; oral bioavailability **3 to 4 times** that of acyclovir. The book adds use in systemic CMV infection.

| Use | Dose |
| :--- | :--- |
| **Recurrent herpes labialis** | 2 g/day; 2 g once shortens the episode and pain, 1 g twice the next day gives fewer lesions |
| **Zoster and salivary viral infection** | 1 g three times a day for 7 days |
| **Abortive, in erythema multiforme** | 500 mg twice a day, begun in the **prodrome** |
| **Prophylaxis** | 500 mg once a day |

### Contraindications *(TOM p970)*
* **Immunocompromised patients:** risk of **hemolytic uremic syndrome**.
* Hypersensitivity to valacyclovir or ganciclovir (printed galcyclovir).
* Cytopenia: absolute neutrophils below **500/mm3**, platelets below **2500/mm3** (as printed), hemoglobin below **8 g/dL**."""),
        _sec("Penciclovir", """### Penciclovir (Denavir) *(TOM p970)*
* Cyclic nucleoside analog. **Viral thymidine kinase** makes the monophosphate, host kinases the active triphosphate, which inhibits viral DNA polymerase.
* **1 percent cream every 2 hours for 4 days** from the first prodrome.
* Active form more stable than acyclovir: half-life **10 to 20 hours** in infected cells; better than topical acyclovir with less frequent dosing.
* Oral form: poor bioavailability, not available."""),
        _sec("Famciclovir", """### Famciclovir (Famtrex) *(TOM p970)*
* **Prodrug converted to penciclovir**; good oral bioavailability.
* Inhibits simplex and zoster, **not acyclovir-resistant strains**.
* **Zoster (shingles):** 500 mg three times a day for 7 days, within **72 hours** of the rash.
* Also recurrent herpes labialis, first and recurrent genital herpes.
* **HIV with recurrent mucocutaneous herpes:** 500 mg twice daily for 7 days, comparable to acyclovir 400 mg five times daily.
* Reduce the dose in **renal impairment**.
* Adverse: headache **9.3**, nausea **4.5**, diarrhea **2.4** percent; vomiting, abdominal pain."""),
        _sec("Herpes and Erythema Multiforme", """### Principle *(TOM p970)*
Early treatment of recurrent HSV prevents recurrent attacks of erythema multiforme. It depends on starting in the **prodrome**, such as tingling of the lip. If the drug starts after the lesion appears, erythema multiforme may not be aborted."""),
        _sec("Viva Pearls & Must-Draw", """* **Two prodrugs:** valacyclovir gives acyclovir, famciclovir gives penciclovir *(TOM p970)*."""),
    ], [
        _cmp("Valacyclovir versus Famciclovir (TOM p970)", "Point|Valacyclovir|Famciclovir", "Becomes|Acyclovir|Penciclovir", "Zoster dose|1 g three times a day, 7 days|500 mg three times a day, 7 days", "Caution|Immunocompromised patient|Renal impairment"),
        _cmp("Topical Penciclovir versus Acyclovir (TOM p969-970)", "Point|Penciclovir|Acyclovir", "Strength|1 percent|5 percent", "Use|Every 2 hours, 4 days|Four times a day, 4 days", "Half-life in the cell|10 to 20 hours|Under 1 hour"),
    ], "Two prodrug arrows: valacyclovir to acyclovir, famciclovir to penciclovir; below, a lip time line from tingle to ulcer with TREAT HERE at the tingle.", [
        "What is valacyclovir chemically?|L-valyl ester of acyclovir [TOM p970]", "Bioavailability compared with acyclovir?|3 to 4 times greater [TOM p970]", "Where is it converted?|In the liver [TOM p970]", "Dose of valacyclovir in zoster?|1 g three times a day for 7 days [TOM p970]", "Prophylactic dose of valacyclovir?|500 mg once a day [TOM p970]", "Risk in immunocompromised patients?|Hemolytic uremic syndrome [TOM p970]", "Neutrophil limit for valacyclovir?|Not below 500/mm3 [TOM p970]", "Strength and frequency of penciclovir cream?|1 percent, every 2 hours for 4 days [TOM p970]", "Why is penciclovir not given orally?|Poor bioavailability [TOM p970]", "Prodrug of penciclovir?|Famciclovir [TOM p970]", "Dose of famciclovir in zoster?|500 mg three times a day for 7 days [TOM p970]", "Commonest adverse effect of famciclovir?|Headache, 9.3 percent [TOM p970]", "When is erythema multiforme best aborted?|Antiviral started in the prodrome of herpes [TOM p970]", "Is famciclovir useful in acyclovir resistance?|No [TOM p970]"]),

    _topic("other_antiherpes", "Ganciclovir, Foscarnet, Docosanol and Idoxuridine", _SHORT, [
        "Ganciclovir: drug of choice for CMV, IV only (TOM p970).",
        "Ganciclovir's dose limiting effect is myelosuppression (TOM p970).",
        "Foscarnet: needs no phosphorylation; for acyclovir-resistant HSV (TOM p970).",
        "Docosanol stops the envelope fusing with the cell (TOM p970).",
        "Idoxuridine: eye only, at most 3 weeks (TOM p970)."
    ], "If the herpes virus has lost its thymidine kinase, use the drug that needs no kinase: foscarnet (TOM p970; the reason for resistance is added).", [
        _lq([("S", "(a) Ganciclovir; (b) Foscarnet; (c) Docosanol; (d) Idoxuridine."), ("B", "(1) Drug of choice for CMV; (2) Drug for acyclovir-resistant HSV; (3) Mode of action of docosanol; (4) Dose limiting toxicity of ganciclovir; (5) Topical drug for herpes keratoconjunctivitis.")],
            [("Docosanol", "Docosanol (also known as n-docosanol or behenyl alcohol) is a saturated primary alcohol that has in vitro inhibitory effects against enveloped viruses such as HSV-1, HSV-2, CMV and human herpes virus 6.", "TOM p970")]),
        _sec("Intravenous Drugs", """### Ganciclovir and Foscarnet *(TOM p970)*

| Point | Ganciclovir | Foscarnet |
| :--- | :--- | :--- |
| **Action** | Inhibits DNA polymerase | **Not an antimetabolite; needs no phosphorylation** |
| **Route** | IV only | IV |
| **Use** | **Drug of choice for CMV**; active on HSV | CMV; **drug of choice for acyclovir-resistant HSV** in immunocompromised patients |
| **Toxicity** | **Myelosuppression** (dose limiting) | Nephrotoxicity, diabetes-like condition, hypocalcemia, anemia |"""),
        _sec("Topical Drugs", """### Docosanol *(TOM p970)*
* Prevents entry by inhibiting **fusion of the viral envelope with the cell membrane**.
* Topical only; approved by the FDA and sold over the counter in the USA (Abreva) for herpes labialis.
* **10 percent cream five times a day until the lesion heals** (the same paragraph also prints 1 percent).

### Idoxuridine *(TOM p970)*
* Only for **herpes simplex keratoconjunctivitis**: 0.1 percent every 2 hours, 0.5 percent every 4 hours in the acute stage, for at most **3 weeks**.

### Others Named *(TOM p970)*
Fomivirsen and vidarabine."""),
        _sec("Viva Pearls & Must-Draw", """* **Docosanol acts outside the cell**, the others inside *(TOM p970)*."""),
    ], [
        _cmp("Ganciclovir versus Foscarnet (TOM p970)", "Point|Ganciclovir|Foscarnet", "First choice for|CMV|Acyclovir-resistant HSV", "Toxic to|Marrow|Kidney"),
        _cmp("Docosanol versus Acyclovir Cream (TOM p969-970)", "Point|Docosanol|Acyclovir", "Blocks|Entry into the cell|DNA synthesis", "Times a day|Five|Four"),
    ], "Cell with three blocks: docosanol at the membrane, ganciclovir and foscarnet at DNA polymerase; note K for kinase crossed out beside foscarnet.", [
        "Drug of choice for CMV infection?|Ganciclovir [TOM p970]", "Route of ganciclovir?|Intravenous only [TOM p970]", "Dose limiting toxicity of ganciclovir?|Myelosuppression [TOM p970]", "Drug for acyclovir-resistant HSV?|Foscarnet [TOM p970]", "Does foscarnet need phosphorylation?|No [TOM p970]", "Major toxicity of foscarnet?|Nephrotoxicity [TOM p970]", "Effect of foscarnet on calcium?|Hypocalcemia [TOM p970]", "Mode of action of docosanol?|Prevents fusion of the viral envelope with the cell membrane [TOM p970]", "How often is docosanol applied?|Five times a day until healed [TOM p970]", "Trade name of docosanol?|Abreva [TOM p970]", "Indication of idoxuridine?|Herpes simplex keratoconjunctivitis [TOM p970]", "Longest course of idoxuridine?|3 weeks [TOM p970]", "Which viruses does docosanol inhibit?|Enveloped viruses such as HSV, CMV and human herpes virus 6 [TOM p970]"]),

    _topic("hepatitis", "Anti-hepatitis Drugs", _SHORT, [
        "HBV: aim to stop replication; HCV: aim to eradicate (TOM p970).",
        "Interferon alpha works by the JAK STAT pathway and natural killer cells (TOM p970).",
        "Chronic HBV: entecavir is the drug of choice in the flow chart (TOM p971).",
        "Chronic HCV: peginterferon alpha with ribavirin (TOM p971).",
        "Acute symptomatic HBV needs no antiviral (TOM p971)."
    ], "Acute hepatitis B is watched, acute hepatitis C is treated (TOM p971).", [
        _lq([("L", "Discuss the drug treatment of viral hepatitis."), ("S", "(a) Interferon alpha; (b) Drugs in chronic hepatitis B; (c) Treatment of hepatitis C."), ("B", "(1) JAK STAT pathway; (2) Pegylated interferon; (3) Drug of choice in chronic HBV; (4) Ribavirin; (5) Treatment of acute HBV.")],
            [("Interferon alpha", "It is a low molecular weight glycoprotein cytokines produced by host cells in response to viral infections and some other inducers.", "TOM p970")]),
        _sec("Drugs and Aim", """### Drugs *(TOM p970)*
Interferon alpha, lamivudine, ribavirin, entecavir, adefovir (printed aleofovir). In **HBV** they inhibit **replication**; in **HCV** the aim is viral **eradication**."""),
        _sec("Interferon Alpha", """### Points *(TOM p970)*
* **JAK STAT** pathway (Janus Kinase-Signal Transducers and Activators of Transcription) raises antiviral protein; also promotes **natural killer cells**.
* **Interferon alfa-2b** is the only approved therapy with lasting effect in chronic HBV: 4 to 6 months gives remission in **25 to 50 percent**.
* With **oral ribavirin** in HCV the response lasts significantly longer than with one drug.
* **Pegylated** alpha-2a and 2b are superior to the conventional forms.
* Lamivudine, ribavirin, entecavir and adefovir in low dose are combined with it."""),
        _sec("Treatment Protocol", """### Flow Chart 41.2 *(TOM p971)*

| Hepatitis | Treatment |
| :--- | :--- |
| **Acute HBV** | Symptomatic; no antiviral required |
| **Acute HCV** | Peginterferon alpha + ribavirin |
| **Chronic HBV** | **Entecavir** is the drug of choice. Alternatives: oral lamivudine, adefovir, tenofovir, telbivudine; subcutaneous interferon alpha-2b, peginterferon alpha-2a |
| **Chronic HCV** | **Peginterferon alpha + ribavirin** is the treatment of choice |

(Direct-acting tablets now used in hepatitis C are not in this chapter: extra.)"""),
        _sec("Viva Pearls & Must-Draw", """* **Drugs shared with HIV:** lamivudine, tenofovir and emtricitabine also act on HBV *(TOM p972)*."""),
    ], [
        _cmp("Hepatitis B versus Hepatitis C (TOM p970-971)", "Point|HBV|HCV", "Aim|Stop replication|Eradicate virus", "Acute|No antiviral|Peginterferon + ribavirin", "Chronic|Entecavir|Peginterferon + ribavirin"),
    ], "Two by two box: HBV and HCV across, acute and chronic down, with the treatment in each cell; a liver at the center.", [
        "Aim of treatment in HBV?|Inhibit viral replication [TOM p970]", "Aim of treatment in HCV?|Viral eradication [TOM p970]", "What type of molecule is interferon alpha?|A low molecular weight glycoprotein cytokine [TOM p970]", "Pathway of interferon alpha?|JAK STAT [TOM p970]", "Which immune cells does it promote?|Natural killer cells [TOM p970]", "Remission with interferon alfa-2b in chronic HBV?|25 to 50 percent [TOM p970]", "Length of that treatment?|4 to 6 months [TOM p970]", "Partner of interferon in HCV?|Ribavirin [TOM p970]", "Which interferon is superior?|Pegylated alpha-2a and 2b [TOM p970]", "Drug of choice for chronic HBV?|Entecavir [TOM p971]", "Antiviral for acute HBV?|None required [TOM p971]", "Treatment of choice for chronic HCV?|Peginterferon alpha with ribavirin [TOM p971]", "Two oral alternatives in chronic HBV?|Lamivudine and adefovir [TOM p971]"]),

    _topic("art_principles", "Antiretroviral Therapy: Principles, Classes and HAART", _LONG, [
        "Drugs prolong life; they do not cure HIV (TOM p970).",
        "Start: acute syndrome, symptoms, pregnancy, CD4 below 350 (TOM p971).",
        "Never as monotherapy: resistance (TOM p971).",
        "HAART: two NRTIs with an NNRTI or a PI (TOM p972).",
        "Efavirenz regimens are contraindicated in pregnancy (TOM p973)."
    ], "Three drugs from two classes: the virus cannot mutate in three directions at once (rule from TOM p972; the reasoning is added).", [
        _lq([("S", "(a) HAART therapy (TB); (b) Indications for antiretroviral therapy; (c) Classification of anti-HIV drugs."), ("L", "Classify antiretroviral drugs. Describe HAART with its regimens, advantages and disadvantages."), ("B", "(1) CD4 count for starting therapy; (2) Integrase inhibitors; (3) Entry inhibitors; (4) Components of HAART; (5) Regimen safe in pregnancy.")],
            [("HAART", "Highly active antiretroviral therapy (HAART) with combination of three or more drugs replaces monotherapy, it consists of two NRTIs combined with an NNRTI or a PI.", "TOM p972"),
             ("Aim", "The ideal goal of treatment would be to eradicate all virus infected cells and cure the infection.", "TOM p970")]),
        _sec("Classification", """### Flow Chart 41.1 *(TOM p969)*

| Class | Drugs |
| :--- | :--- |
| **NRTI, nucleoside** | Zidovudine (AZT), stavudine (d4T), lamivudine (3TC), zalcitabine, didanosine, abacavir, emtricitabine |
| **NRTI, nucleotide** | Tenofovir |
| **NNRTI** | Efavirenz (EFV), etravirine, nevirapine (NVP), delavirdine |
| **Protease inhibitor** | Saquinavir, ritonavir, indinavir, nelfinavir (NFV), fosamprenavir, lopinavir, atazanavir, darunavir, tipranavir |
| **Entry inhibitor** | Enfuvirtide, maraviroc |
| **Integrase inhibitor** | Raltegravir, elvitegravir |

### Where They Act: Figure 41.2 *(TOM p971)*
Enfuvirtide at **gp41**; maraviroc at the **CCR5** co-receptor; NRTI and NNRTI at **reverse transcriptase**; raltegravir and elvitegravir at **integrase**; protease inhibitors where viral **protein is activated**."""),
        _sec("When to Start", """### Indications *(TOM p971)*
1. **Acute infection syndrome.**
2. **Chronic infection:** symptomatic disease, including HIV-associated nephropathy; or asymptomatic with **CD4+ T cells below 350/microL**, or **pregnancy**.
3. **Post-exposure prophylaxis.**

None of these drugs should be used alone."""),
        _sec("HAART", """### Make-up *(TOM p972)*

| Regimen | Used for |
| :--- | :--- |
| **3 NRTIs** | Initial or less advanced cases, viral load above 10000 RNA copies/mL |
| **2 NRTIs + 1 NNRTI** | Advanced cases, short life expectancy, repeated failure, risk of multidrug resistance, high toxicity |
| **2 NRTIs + 1 PI** | The same |

Sometimes two PIs are combined; heavily treated patients with resistant strains may need several drugs from many classes."""),
        _sec("Four Regimens Compared", """### Advantages and Disadvantages *(TOM p973)*
All four are **simple and highly potent**.

| Regimen | For | Against |
| :--- | :--- | :--- |
| **AZT + 3TC + EFV** | Less mitochondrial toxicity; less skin and liver toxicity than NVP; may be more potent than NVP | **Not in pregnancy or possible pregnancy**; CNS effects of EFV; anemia of AZT |
| **AZT + 3TC + NVP** | Well tolerated; less mitochondrial toxicity; **allowed in pregnancy**; fewer CNS effects | More liver and skin toxicity; anemia of AZT; may be less potent |
| **d4T + 3TC + EFV** | Well tolerated; **unlikely to cause anemia**; less skin and liver toxicity; may be more potent | **Not in pregnancy**; CNS effects; more mitochondrial toxicity |
| **d4T + 3TC + NVP** | Well tolerated; no anemia; allowed in pregnancy; fewer CNS effects | More liver, skin and mitochondrial toxicity; may be less potent |"""),
        _sec("Viva Pearls & Must-Draw", """* **Read a regimen by its letters:** AZT anemia, d4T mitochondria, EFV brain and fetus, NVP liver and skin *(TOM p973)*."""),
    ], [
        _cmp("Efavirenz versus Nevirapine Regimens (TOM p973)", "Point|EFV|NVP", "Pregnancy|Contraindicated|Allowed", "Toxicity|CNS|Liver, skin", "Potency|May be greater|May be less"),
        _cmp("Zidovudine versus Stavudine Regimens (TOM p973)", "Point|AZT|d4T", "Anemia|Possible|Unlikely", "Mitochondrial toxicity|Less|More"),
    ], "HIV life cycle in one CD4 cell: gp41, CCR5, reverse transcriptase, integrase, protease, each with its drug class.", [
        "Does antiretroviral therapy cure HIV?|No, it prolongs and improves life [TOM p970]", "What does HAART stand for?|Highly active antiretroviral therapy [TOM p970]", "Usual make-up of HAART?|Two NRTIs with an NNRTI or a PI [TOM p972]", "CD4 count for starting in an asymptomatic patient?|Below 350/microL [TOM p971]", "Three groups in whom therapy is started regardless of count?|Acute syndrome, symptomatic disease and pregnancy [TOM p971]", "Why not monotherapy?|Resistance develops [TOM p971]", "Site of action of enfuvirtide?|gp41 [TOM p971]", "Site of action of maraviroc?|CCR5 co-receptor [TOM p971]", "Two integrase inhibitors?|Raltegravir and elvitegravir [TOM p969]", "Only nucleotide inhibitor listed?|Tenofovir [TOM p969]", "Which NNRTI is avoided in pregnancy?|Efavirenz [TOM p973]", "Main risk with nevirapine regimens?|Liver and skin toxicity [TOM p973]", "Which regimens spare the marrow?|Those with stavudine in place of zidovudine [TOM p973]", "When is a 3 NRTI regimen used?|Initial or less advanced cases [TOM p972]", "Four protease inhibitors?|Saquinavir, ritonavir, indinavir and nelfinavir [TOM p969]"]),

    _topic("nrti", "Nucleoside and Nucleotide Reverse Transcriptase Inhibitors", _LONG, [
        "Prodrugs: host kinase makes the triphosphate (TOM p971).",
        "Lack of a 3' hydroxyl group stops the DNA chain (TOM p971).",
        "Zidovudine: marrow; didanosine: pancreas; stavudine: nerves and fat (TOM p972).",
        "Zalcitabine: oral ulcers and stomatitis (TOM p972).",
        "Abacavir: hypersensitivity with HLA B-5701; never restart (TOM p972)."
    ], "Mouth ulcers in a patient on zalcitabine may be the drug, not the virus (TOM p972).", [
        _lq([("L", "Describe the nucleoside reverse transcriptase inhibitors."), ("S", "(a) Zidovudine; (b) Lamivudine; (c) Abacavir; (d) Tenofovir."), ("B", "(1) Chain termination; (2) Drug causing oral ulceration; (3) Interactions of zidovudine; (4) HLA B-5701; (5) Didanosine and food.")],
            [("NRTI", "These group of antireteroviral drugs are prodrugs, activated by host cell kinase to form triphosphates.", "TOM p971"),
             ("Tenofovir", "Tenofovir is an acyclic nucleoside phosphonate diester analog of adenosine monophosphate.", "TOM p972")]),
        _sec("Mechanism", """### Two Hits *(TOM p971)*
1. Triphosphates **competitively inhibit reverse transcriptase**.
2. **Chain termination:** built into DNA, they lack the **3' hydroxyl group** on the ribose ring, so the next nucleotide cannot attach.

Resistance emerges rapidly if used alone. All doses below are for combination use."""),
        _sec("Zidovudine", """### Zidovudine, AZT (Retrovir) *(TOM p971-972)*
* **Prototype; thymidine analog.** First antiretroviral approved for children.
* **Uses:** HIV, needlestick prophylaxis, prevention of vertical transmission.
* **Dose:** adult 200 mg every 8 hours or 300 mg twice a day; child 90 to 180 mg/m2 every 6 to 8 hours; with at least two other drugs.
* **Adverse:** **marrow suppression**: megaloblastic anemia, thrombocytopenia, neutropenia; myopathy, lactic acidosis.
* **Interactions:** ganciclovir (thrombocytopenia, avoid); **rifampicin** increases clearance; **paracetamol** increases toxicity by competing for glucuronidation."""),
        _sec("Other Nucleosides", """### Compared *(TOM p972)*

| Drug | Analog of | Special point | Adverse effect | Dose |
| :--- | :--- | :--- | :--- | :--- |
| **Didanosine** | Purine; competes with ATP | **Empty stomach**, 30 minutes before a meal | **Pancreatitis**, dose-related neuropathy, diarrhea, neutropenia, electrolytes | 200 mg twice a day above 60 kg; 125 mg below |
| **Stavudine** | Thymidine | Strongest link with **lipodystrophy** | Dose limiting **neuropathy**, **lactic acidosis** (highest), pancreatitis | 1 mg/kg twice a day; 40 mg above 60 kg, 30 mg below |
| **Lamivudine** | Deoxycytidine | **Best tolerated**; also HBV | Headache, fatigue, nausea, anorexia; no neuropathy or pancreatitis | 150 mg HIV, 100 mg hepatitis; child 4 mg/kg |
| **Emtricitabine** | Cytidine with fluorine at position 5 | Longer half-life than lamivudine; HBV; resistance by **M184V** | | With tenofovir and efavirenz |
| **Zalcitabine** | | **Least effective** | **Oral ulceration, stomatitis** | |
| **Abacavir** | Guanosine, carbocyclic | Metabolized by **alcohol dehydrogenase**, others by the kidney | **Hypersensitivity** (fever, rash, fatigue, gut) with **HLA B-5701**: stop, never restart; myocardial infarction | |"""),
        _sec("Nucleotide: Tenofovir", """### Tenofovir *(TOM p972)*
* Analog of adenosine monophosphate; the book says it needs **no bioactivation by kinase**.
* Kidney excretion; absorption **increases with meals**; also acts on HBV.
* Well tolerated; **flatulence** is the only significant side effect. **300 mg once a day.**"""),
        _sec("Viva Pearls & Must-Draw", """* **Food rule:** didanosine without food, tenofovir with food *(TOM p972)*."""),
    ], [
        _cmp("Zidovudine versus Stavudine (TOM p971-972)", "Point|Zidovudine|Stavudine", "Analog|Thymidine|Thymidine", "Main toxicity|Marrow|Peripheral nerve", "Also|Myopathy|Lipodystrophy"),
        _cmp("Nucleoside versus Nucleotide (TOM p971-972)", "Point|Nucleoside|Nucleotide", "Activation|Host kinase needed|None, says the book", "Example|Lamivudine|Tenofovir"),
    ], "DNA chain with a last block lacking its 3' OH hook; next nucleotide cannot attach. Beside it a list: drug and organ harmed.", [
        "Which group is missing in NRTIs?|The 3' hydroxyl group [TOM p971]", "What activates NRTIs?|Host cell kinase [TOM p971]", "Prototype NRTI?|Zidovudine [TOM p971]", "Main toxicity of zidovudine?|Bone marrow suppression with anemia [TOM p972]", "Why avoid paracetamol with zidovudine?|It competes for glucuronidation and raises toxicity [TOM p972]", "First antiretroviral approved for children?|Zidovudine [TOM p971]", "Why is didanosine taken on an empty stomach?|Food reduces its bioavailability [TOM p972]", "NRTI causing pancreatitis?|Didanosine [TOM p972]", "NRTI most linked with lipodystrophy?|Stavudine [TOM p972]", "Best tolerated NRTI?|Lamivudine [TOM p972]", "NRTI causing oral ulceration?|Zalcitabine [TOM p972]", "Gene linked with abacavir hypersensitivity?|HLA B-5701 [TOM p972]", "How is abacavir metabolized?|By alcohol dehydrogenase [TOM p972]", "Dose of tenofovir?|300 mg once a day [TOM p972]", "Mutation giving emtricitabine resistance?|M184V in reverse transcriptase [TOM p972]", "Two uses of zidovudine besides treatment?|Needlestick prophylaxis and preventing vertical transmission [TOM p971]"]),

    _topic("nnrti_pi_pep", "NNRTIs, Protease Inhibitors and Post-exposure Prophylaxis", _LONG, [
        "NNRTIs act at an allosteric site without phosphorylation (TOM p972).",
        "Nevirapine: single dose to mother and neonate (TOM p972).",
        "Protease inhibitors stop maturation of virions (TOM p972).",
        "PEP: zidovudine + lamivudine within 48 hours, for 4 weeks (TOM p972).",
        "After 72 hours PEP is of no use (TOM p972)."
    ], "Needlestick in the clinic: wash, report, and take the first dose now; do not wait for the patient's HIV result (timing from TOM p972; washing the wound is added).", [
        _lq([("L", "Describe post-exposure prophylaxis for HIV in dental practice."), ("S", "(a) Non-nucleoside reverse transcriptase inhibitors; (b) Nevirapine; (c) Protease inhibitors; (d) Post-exposure prophylaxis."), ("B", "(1) Allosteric inhibition; (2) Etravirine; (3) Two-drug PEP regimen; (4) Drugs avoided in PEP; (5) Why 48 hours matters.")],
            [("Protease inhibitors", "Protease inhibitors are drugs that acts by inhibiting enzyme protease required in maturation of infectious virions by inhibiting the post-translational modification of viral particles.", "TOM p972"),
             ("NNRTI", "These are nucleoside unrelated compound that directly inhibits reverse transcriptase by acting at an allosteric site different from NRTIs, without the need for phosphorylation.", "TOM p972")]),
        _sec("NNRTIs", """### Class *(TOM p972)*
* **Nevirapine, delavirdine, efavirenz, etravirine.**
* Resistance and cross resistance by **point mutation** develop very rapidly.
* Common: skin rash, headache, nausea.
* **Etravirine** is second generation and works against HIV resistant to the first three.

### Nevirapine *(TOM p972)*
* Well absorbed; metabolized in the liver.
* **Vertical transmission:** single **200 mg** to the mother in labor and single **2 mg/kg** to the neonate within 3 days of birth. The book compares 13 percent with 21.5 percent for zidovudine.
* **Stevens-Johnson syndrome, toxic epidermal necrolysis, hepatotoxicity**; with its lesser effect these limit its use.
* Dose 200 mg/day, later raised to 400 mg/day."""),
        _sec("Protease Inhibitors", """### Class *(TOM p972)*
Block the **protease** needed for maturation of infectious virions. Saquinavir, ritonavir, indinavir, nelfinavir, amprenavir, lopinavir, darunavir, tipranavir."""),
        _sec("Post-exposure Prophylaxis", """### Dentist at Risk *(TOM p972)*
**Needlestick injury** and **bloody saliva splashed in the eyes**.

1. Rinse the eyes immediately and thoroughly with a sterile rinse.
2. Decide on **clinical risk only**. Do not wait for the source patient's HIV test.
3. Start a **two-drug regimen, AZT + 3TC, within 48 hours**.
4. Continue for **4 weeks**: the optimal course is not known, but this appears to protect.

| Question | Answer |
| :--- | :--- |
| **Why 48 hours?** | HIV multiplies in CD4+ cells of the regional nodes and reaches the blood by 48 hours |
| **After 72 hours?** | Of no use, not recommended |
| **Expanded regimen** | AZT, 3TC, **nelfinavir**; efavirenz may be considered |
| **Avoid efavirenz** | In women who may be pregnant: teratogenic |
| **Avoid nevirapine** | Life-threatening toxicity |"""),
        _sec("Viva Pearls & Must-Draw", """* **Nevirapine paradox:** good for the newborn as a single dose, not allowed in PEP *(TOM p972)*."""),
    ], [
        _cmp("NRTI versus NNRTI (TOM p971-972)", "Point|NRTI|NNRTI", "Site on the enzyme|Active site, competitive|Allosteric site", "Phosphorylation|Needed|Not needed", "Example|Zidovudine|Nevirapine"),
        _cmp("Basic versus Expanded PEP (TOM p972)", "Point|Basic|Expanded", "Drugs|AZT + 3TC|Add nelfinavir or efavirenz", "Start|Within 48 hours|Within 48 hours"),
    ], "Time line 0, 48, 72 hours, 4 weeks: node to blood, green up to 48, red after 72; above it the needlestick and the two tablets.", [
        "Where do NNRTIs bind?|An allosteric site on reverse transcriptase [TOM p972]", "Do NNRTIs need phosphorylation?|No [TOM p972]", "Four NNRTIs?|Nevirapine, delavirdine, efavirenz and etravirine [TOM p972]", "Second generation NNRTI?|Etravirine [TOM p972]", "Nevirapine dose to the mother in labor?|Single 200 mg [TOM p972]", "Nevirapine dose to the neonate?|Single 2 mg/kg within 3 days [TOM p972]", "Severe skin reactions of nevirapine?|Stevens-Johnson syndrome and toxic epidermal necrolysis [TOM p972]", "How do protease inhibitors act?|Prevent maturation of infectious virions [TOM p972]", "Two-drug PEP regimen?|Zidovudine and lamivudine [TOM p972]", "PEP must begin within?|48 hours [TOM p972]", "PEP is useless after?|72 hours [TOM p972]", "Duration of PEP?|4 weeks [TOM p972]", "Two exposures that put a dentist at risk?|Needlestick and bloody saliva in the eyes [TOM p972]", "Drug never included in PEP?|Nevirapine [TOM p972]", "Why avoid efavirenz in women who may be pregnant?|Teratogenicity [TOM p972]", "Should PEP wait for the source's HIV test?|No [TOM p972]"]),
]
