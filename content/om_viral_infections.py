# -*- coding: utf-8 -*-
"""
TOM Reference Chapter 28 (Viral Infections, PDF p737-754). Oral medicine only: DMR has no partner chapter.
Every fact carries its PDF page. Misprints and places where the chapter disagrees with itself are kept and marked.
Mumps is described in the book's Chapter 23 and is in that module.

Topics
 1. Viruses: Definition, Classification and the Herpes Group
 2. Herpes Simplex: Etiopathogenesis and Extraoral Forms
 3. Primary Herpetic Gingivostomatitis
 4. Recurrent Herpes: Labialis, Intraoral and in the Immunocompromised
 5. Herpes Simplex: Differential Diagnosis, Laboratory Diagnosis and Management
 6. Chickenpox (Primary Varicella Zoster Infection)
 7. Herpes Zoster (Shingles)
 8. Postherpetic Neuralgia and James Ramsay Hunt Syndrome
 9. Measles (Rubeola)
10. Rubella (German Measles)
11. Coxsackievirus Infection and Herpangina
12. Hand, Foot and Mouth Disease
13. Acute Lymphonodular Pharyngitis
14. Cytomegalovirus Infection
15. Foot and Mouth Disease
16. Condyloma Acuminatum (Venereal Wart)
17. Verruca Vulgaris (Common Wart)
18. Molluscum Contagiosum
19. Epstein-Barr Virus and Infectious Mononucleosis
20. Smallpox (Variola)
21. Chikungunya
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


_CAT = "Oral Medicine: Systemic Diseases"
_PRED = "### Likely Questions (Predicted - No Past University Papers in Workspace)"
_BOOK = "### Likely Questions (The Textbook's Own Questions, TOM p754, Marked TB; Others Predicted)"
_VIEW = "View the vector diagram in the **Diagrams & Spotters** tab."
_KIND = {"L": "Long Essay (15 Marks)", "S": "Short Notes (5 Marks each)", "B": "Brief Answers (2 Marks each)"}


def _lq(asked, defs=(), head=_PRED):
    """First section: likely questions, then exact definitions as (name, quote, reference)."""
    s = head + "\n" + "\n".join(f"* **{_KIND[k]}:** {t}" for k, t in asked)
    if defs:
        s += "\n\n### Say It Word for Word\n" + "\n".join(f'* **{n}:** "{q}" *({r})*' for n, q, r in defs)
    return _sec("1. Likely Exam Questions & Definitions", s)


def _topic(tid, title, badge, points, pearl, sections, comparisons, must_draw, viva):
    sections[-1]["content"] += f"\n\n**Must-draw:** {must_draw} " + _VIEW
    words = sum(len(s["content"].split()) for s in sections)
    return {
        "id": "om_m28_" + tid, "title": title, "badge": badge, "category": _CAT,
        "reading_time": f"{max(5, round(words / 90))} min read",
        "key_points": points, "clinical_pearl": pearl, "sections": sections,
        "comparisons": comparisons, "must_draw": must_draw, "viva_questions": _vq(*viva),
    }


_LONG, _SHORT = "15-Mark Essay Model", "Short Essay Model"

CHAPTERS = [
    _topic("classification", "Viruses: Definition, Classification and the Herpes Group", _LONG, [
        "Submicroscopic entities that reproduce within specific living cells; RNA or DNA (TOM p737).",
        "RNA: orthomyxo, paramyxo, rhabdo, arena, calici, corona, bunya, picorna, reo, toga, retro (TOM p737).",
        "DNA: herpes, pox, adeno, parvo, irido, papova (TOM p737-738).",
        "Herpes viruses: icosahedral nucleocapsid, tegument and lipid envelope from the host cell (TOM p738).",
        "HHV 1 to 8: HSV-1, HSV-2, varicella zoster, EBV, CMV, 6, 7 and 8 (TOM p737-738)."
    ], "Learn the herpes numbers as a list: 1 mouth, 2 genital, 3 zoster, 4 Epstein-Barr, 5 cytomegalovirus, 8 Kaposi's sarcoma (TOM p737-738).", [
        _lq([("L", "Enumerate the herpes viruses and discuss in detail herpes simplex infection (TB). Use this topic with the next four."),
             ("S", "(a) Classification of viruses; (b) Herpes group of viruses; (c) Epstein-Barr infection (TB, see infectious mononucleosis)."),
             ("B", "(1) Define virus; (2) Two paramyxoviruses; (3) HHV-4 and its diseases; (4) HHV-8 and its diseases.")],
            [("Virus", "Viruses have been defined as submicroscopic entities which reproduce within the specific living cells. Virus may contain either ribonucleic acid (RNA) or deoxyribonucleic acid (DNA).", "TOM p737"),
             ("Herpes viruses", "The herpes viruses are DNA viruses with icosahedral nucleocapsid, tegument and outer lipid envelope which are derived from host cell membranes.", "TOM p738")], _BOOK),
        _sec("2. RNA Viruses", """### Groups and Diseases *(TOM p737)*

| Family | Diseases |
| :--- | :--- |
| **Orthomyxovirus** | Influenza |
| **Paramyxovirus** | **Measles (rubeola), mumps** |
| **Rhabdovirus** | Rabies, hemorrhagic fever |
| **Arenavirus** | Lymphocytic choriomeningitis, Lassa fever |
| **Calicivirus, Bunyavirus, Reovirus** | Named only |
| **Coronavirus** | Upper respiratory infection |
| **Picornavirus** | Poliomyelitis, **coxsackie diseases**, common cold, **foot and mouth disease**, encephalomyocarditis |
| **Togavirus** | **Rubella**, yellow fever, St. Louis encephalitis |
| **Retrovirus** | Named only |"""),
        _sec("3. DNA Viruses", """### Groups and Diseases *(TOM p737-738)*

| Family | Diseases |
| :--- | :--- |
| **Herpes virus** | See the next section |
| **Pox virus** | **Smallpox, molluscum contagiosum** |
| **Adenovirus** | Pharyngoconjunctival fever, epidemic keratoconjunctivitis |
| **Parvovirus, Iridovirus** | Named only |
| **Papovavirus** | **Human warts or papillomas;** tumorigenic viruses in animals |"""),
        _sec("4. The Herpes Group", """### Structure *(TOM p738)*
DNA; **icosahedral nucleocapsid, tegument, outer lipid envelope** taken from the host cell membrane.

### Members *(TOM p737-738)*

| Virus | Number | Diseases |
| :--- | :--- | :--- |
| **Herpes simplex I** | HHV 1 | Herpes stomatitis, herpes labialis |
| **Herpes simplex II** | HHV 2 | Genital lesion |
| **Varicella zoster** | HHV 3 | Chickenpox, shingles |
| **Epstein-Barr** | HHV 4 | Infectious mononucleosis, hepatitis, **oral hairy leukoplakia, nasopharyngeal carcinoma** |
| **Cytomegalovirus** | HHV 5 | Infectious mononucleosis, hepatitis |
| **Human herpes virus 6** | HHV 6 | Roseola infantum, otitis media, encephalitis |
| **Human herpes virus 7** | HHV 7 | Roseola infantum |
| **Human herpes virus 8** | HHV 8 | Infectious mononucleosis, febrile exanthema, **Kaposi's sarcoma** |
| **Simian herpes virus B** | None | Mucocutaneous lesions, encephalitis |"""),
        _sec("5. Viral Infections in This Chapter", """### List *(TOM p737)*
Herpes simplex; varicella zoster (chickenpox, herpes zoster, postherpetic neuralgia, James Ramsay Hunt syndrome); mumps; measles; rubella; coxsackievirus (herpangina, hand, foot and mouth disease, acute lymphonodular pharyngitis); cytomegalovirus; foot and mouth disease; condyloma acuminatum; verruca vulgaris; molluscum contagiosum; Epstein-Barr virus and infectious mononucleosis; smallpox; chikungunya.

**Mumps** is described in the book's Chapter 23, Salivary Gland Disorders *(TOM p746)*, and is in that module here."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Measles and mumps share one family; rubella does not** *(TOM p737)*.
* **The lipid envelope is why soap destroys varicella zoster virus** *(TOM p743)*.
* **Coxsackie is listed under picornavirus** *(TOM p737)*, though the text later calls it a retrovirus *(TOM p747)*."""),
    ], [
        _cmp("RNA versus DNA Viruses of Dental Interest (TOM p737-738)", "Feature|RNA|DNA", "Families|Paramyxo, picorna, toga, retro|Herpes, pox, papova, adeno", "Diseases|Measles, mumps, rubella, herpangina|Herpes, zoster, mononucleosis, warts, molluscum"),
        _cmp("Herpes Simplex 1 versus 2 (TOM p737-738)", "Feature|HSV-1|HSV-2", "Number|HHV 1|HHV 2", "Usual site|Mouth and lips|Below the waist, genital", "Look|Similar|Similar"),
    ], "A herpes virion with DNA core, icosahedral nucleocapsid, tegument and spiked lipid envelope, beside the numbered list HHV 1 to 8.", [
        "Define virus.|A submicroscopic entity that reproduces within specific living cells [TOM p737]",
        "What nucleic acid does a virus contain?|Either RNA or DNA [TOM p737]",
        "Name two paramyxoviruses.|Measles and mumps [TOM p737]",
        "To which family does rubella belong?|Togavirus [TOM p737]",
        "To which family do coxsackieviruses belong in the classification?|Picornavirus [TOM p737]",
        "Which family includes smallpox and molluscum contagiosum?|Pox virus [TOM p738]",
        "Which family causes human warts?|Papovavirus [TOM p738]",
        "Shape of the herpes nucleocapsid?|Icosahedral [TOM p738]",
        "What lies between nucleocapsid and envelope?|The tegument [TOM p738]",
        "Where does the envelope come from?|Host cell membranes [TOM p738]",
        "What is HHV 3?|Varicella zoster virus [TOM p737]",
        "What is HHV 4?|Epstein-Barr virus [TOM p737]",
        "What is HHV 5?|Cytomegalovirus [TOM p737]",
        "Which herpes virus is linked to Kaposi's sarcoma?|HHV 8 [TOM p738]",
        "Which herpes viruses cause roseola infantum?|HHV 6 and HHV 7 [TOM p738]",
        "Which herpes virus causes hairy leukoplakia?|Epstein-Barr virus [TOM p737]"]),

    _topic("hsv_general", "Herpes Simplex: Etiopathogenesis and Extraoral Forms", _LONG, [
        "Saliva and body fluids spread HSV in early childhood; latency follows (TOM p738).",
        "Binds by heparan sulfate; HSV-1 mouth, HSV-2 below the waist (TOM p738).",
        "Latent in the trigeminal ganglion; also latent in lip epithelium (TOM p738).",
        "Extraoral forms: genital, whitlow, eczema herpeticum, gladiatorum, eye, brain, newborn (TOM p738).",
        "Dentists get whitlow from lesions or saliva of symptomless patients (TOM p738)."
    ], "A dentist with a painful vesicular finger has herpetic whitlow. Gloves protect because the patient's saliva may be infectious without lesions (TOM p738-739).", [
        _lq([("L", "Discuss the etiopathogenesis and clinical forms of herpes simplex infection."),
             ("S", "(a) Latency and reactivation of HSV; (b) Herpetic whitlow; (c) Herpetic eczema."),
             ("B", "(1) Scrumpox; (2) HSV-1 versus HSV-2; (3) Herpes of the newborn; (4) Herpetic meningoencephalitis.")],
            [("Herpetic whitlow", "This is infection of finger by herpes virus and the dentist may experience primary lesions of fingers on contact with lesions of the mouth or saliva of asymptomatic patients", "TOM p738"),
             ("Herpetic eczema (Kaposi varicelliform eruption)", "It is epidermal form of herpetic infections superimposed upon a pre-existing eczema and is characterized by diffused vesicular lesions of skin, typical umblicated vesicles and with high fever", "TOM p738"),
             ("Herpes gladiatorum or scrumpox", "Infection of skin spreads through the sport of wrestling", "TOM p738")]),
        _sec("2. Transmission and Classification", """### Spread *(TOM p738)*
* Common vesicular and ulcerative lesions of mucosa and skin.
* Through **saliva or body fluids**, usually in early childhood. The **preschool** period is prone because salivary and nasal secretions are exchanged often.
* Shows **latency**, with reactivation in immunosuppression.

### Classification *(TOM p738)*
1. **Primary herpetic gingivostomatitis:** no circulating antibodies.
2. **Secondary or recrudescent lesions:** circulating antibodies already present."""),
        _sec("3. Etiopathogenesis", """### Steps *(TOM p738)*
1. HSV meets a **seronegative** person, or one with a low titer of protective antibody.
2. It binds to mucosa or abraded skin through **heparan sulfate** (printed "heparin sulfate"), attaches and enters.
3. It is **neuroinvasive and neurotoxic**: infects the dorsal root and autonomic ganglia.
4. It stays **latent in the trigeminal ganglion**. **Extraneuronal latency** in epithelium may explain recurrent lip lesions.
5. On reactivation it travels to mucosa and skin and is **cytopathic to epithelial cells**.

**HSV-1** causes most oral lesions, HSV-2 rarely. They look alike. HSV-2 is mostly below the waist."""),
        _sec("4. Extraoral Forms", """### Clinical Forms *(TOM p738)*

| Form | Features |
| :--- | :--- |
| **Herpetic genitalis** | HSV-II; cervix, vagina, vulva, penis; well-keratinized areas; very painful erosions, dysuria, nodes, fever |
| **Genital herpes with HIV** | More severe; virus released for as long as **30 days**; antibodies **4 to 6 weeks** after primary infection |
| **Meningoencephalitis** | Sudden fever, raised intracranial pressure, paralysis, convulsions, even death |
| **Conjunctivitis** | Swollen palpebral conjunctiva, keratitis, corneal ulcers; recurrent scars may **blind** |
| **Herpetic eczema** | On pre-existing eczema; diffuse **umbilicated** vesicles, high fever |
| **Disseminated, newborn** | From the birth canal in maternal vulvovaginitis; with few exceptions they die on the **9th or 12th day** |
| **Herpetic whitlow** | Finger; occupational risk for the dentist |
| **Herpes gladiatorum, scrumpox** | Skin, through wrestling |"""),
        _sec("5. Link With Other Diseases", """### Associations *(TOM p741)*
* **Erythema multiforme major:** HSV is an important cause.
* **Bell's palsy:** HSV found in the endoneural fluid in **77 percent**; better results with antiviral therapy support its role.
* **Complications:** extragenital lesions, CNS complications, vaginal fungal superinfection."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Primary: no antibodies. Recurrent: antibodies present** *(TOM p738)*.
* **Trigeminal ganglion is the hiding place** *(TOM p738)*."""),
    ], [
        _cmp("Primary versus Recurrent Oral HSV Infection (TOM p738-741)", "Feature|Primary|Recurrent", "Antibodies|Absent|Present", "Age|Children, young adults|Later", "Extent|Widespread, whole gingiva|Small cluster, same site", "General illness|Fever, malaise|Mild prodrome", "Healing|1 to 2 weeks|6 to 10 days"),
        _cmp("Herpetic Whitlow versus Herpes Gladiatorum (TOM p738)", "Feature|Whitlow|Gladiatorum", "Site|Finger|Skin of the body", "Source|Mouth lesions or saliva|Wrestling contact", "Who|Dentist|Wrestler"),
    ], "The path of HSV: entry at the lip, travel along the nerve to the trigeminal ganglion, latency, and return to the lip on reactivation.", [
        "How is HSV transmitted?|Through saliva or body fluids [TOM p738]",
        "Which cell surface molecule does HSV bind?|Heparan sulfate [TOM p738]",
        "Where does oral HSV remain latent?|In the trigeminal ganglion [TOM p738]",
        "What is extraneuronal latency?|Latency in the epithelium, which may cause recurrent lip lesions [TOM p738]",
        "Which HSV type causes most oral lesions?|HSV-1 [TOM p738]",
        "Where does HSV-2 usually occur?|Below the waist, in the genital region [TOM p738]",
        "What is herpetic whitlow?|HSV infection of the finger [TOM p738]",
        "How does a dentist catch whitlow?|Contact with mouth lesions or saliva of asymptomatic patients [TOM p738]",
        "What is Kaposi varicelliform eruption?|Herpes infection on pre-existing eczema [TOM p738]",
        "What is scrumpox?|Herpes gladiatorum, spread by wrestling [TOM p738]",
        "How does the newborn acquire disseminated herpes?|From the birth canal of a mother with herpetic vulvovaginitis [TOM p738]",
        "Outcome in the newborn?|With few exceptions, death on the ninth or twelfth day [TOM p738]",
        "Danger of herpetic conjunctivitis?|Corneal scarring and blindness [TOM p738]",
        "Which skin disease is often triggered by HSV?|Erythema multiforme major [TOM p741]",
        "How often is HSV found in Bell's palsy?|In 77 percent, in the endoneural fluid [TOM p741]"]),

    _topic("primary_herpetic", "Primary Herpetic Gingivostomatitis", _LONG, [
        "Children and young adults; incubation 5 to 7 days; most primary infections are subclinical (TOM p738).",
        "Prodrome 1 to 2 days: fever, headache, malaise, nausea, cervical nodes (TOM p738).",
        "Thin walled vesicles, then 1 to 5 mm shallow ulcers that coalesce (TOM p739).",
        "Generalized acute marginal gingivitis is the typical sign (TOM p739).",
        "Heals in a week to 14 days without scars (TOM p739)."
    ], "Clusters of tiny ulcers with a swollen red margin around every tooth and a fever: primary herpes, not aphthae (TOM p739, p741).", [
        _lq([("L", "Describe the clinical features, differential diagnosis and management of primary herpetic gingivostomatitis."),
             ("S", "(a) Acute herpetic gingivostomatitis; (b) Acute marginal gingivitis in herpes."),
             ("B", "(1) Incubation period; (2) Lipschutz bodies; (3) Size of herpetic ulcers.")]),
        _sec("2. Onset", """### Who and When *(TOM p738)*
* Also called **acute herpetic gingivostomatitis**. The summary box adds the names herpes labialis, **fever blister and cold sore** *(TOM p742)*.
* Most primary infections are **subclinical**.
* **Age:** children and young adults. **Incubation:** 5 to 7 days.
* **Prodrome,** 1 to 2 days before the lesions: fever, headache, malaise, nausea, vomiting, irritability, pain on swallowing, **cervical lymphadenopathy**. The mouth becomes painful within a few days."""),
        _sec("3. Oral Lesions", """### Site and Course *(TOM p739)*
* **Site:** hard palate, attached gingiva, dorsum of tongue, buccal mucosa, lips; may be on skin.
1. **Vesicles:** multiple, small, **thin walled**, on an inflamed base.
2. **Rupture** quickly to small, shallow, oval, discrete ulcers.
3. **Base** covered with **grayish white or yellow plaque**.
4. Ulcers **1 to 5 mm**; they coalesce into larger ulcers with **scalloped borders** and erythema.
5. **Severe cases:** hemorrhagic lips matted with serosanguineous, fibrin-like exudate; painful to part them.
* **Acute marginal gingivitis:** generalized, **typical**. The entire gingiva is swollen, with ulcers.
* **Pharyngitis** makes swallowing difficult.
* **Nodes:** cervical and submandibular *(TOM p742)*.
* **Healing:** starts in a week to 14 days. **No scar.**"""),
        _sec("4. Diagnosis in Brief", """### Clues *(TOM p741-742)*
* Prodrome, then vesicles, acute marginal gingivitis, and **no history of recurrent herpes**.
* Cytology: **multinucleated giant cells**, intranuclear inclusions (**Lipschutz bodies**), **ballooning degeneration**.
* The full list of tests and look-alikes is in the topic on diagnosis and management."""),
        _sec("5. Management", """### Outline *(TOM p742)*
* **Pain:** 2 percent lidocaine, 0.1 percent dyclonine, 0.5 percent benzocaine; diphenhydramine 5 mg with an equal amount of milk of magnesia; analgesics.
* **Secondary infection:** 0.2 percent chlorhexidine; tetracycline mouthwash; elixir of diphenhydramine.
* **Support:** fluids and electrolytes, antipyretics, oral hygiene. Avoid spicy and hard food, and tooth brushing in the acute stage.
* **Antiviral:** acyclovir suspension **15 mg/kg**, or tablets **200 mg five times daily for 5 days**, begun **within the first 3 days**."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Keratinized and non-keratinized mucosa are both hit in the primary attack** *(TOM p739)*.
* **Gingivitis separates it from herpangina and aphthae** *(TOM p741)*."""),
    ], [
        _cmp("Primary Herpes versus Aphthous Ulcers (TOM p739, p741)", "Feature|Primary herpes|Recurrent aphthae", "Fever|Present|No systemic symptoms", "Number|Many, clustered|Few", "Gingiva|Swollen, ulcerated|Not described", "Age|Children|More often adults"),
    ], "A mouth with swollen red marginal gingiva round every tooth, clusters of small ulcers on palate and tongue, and a strip showing vesicle, rupture and coalescence.", [
        "Another name for primary herpetic gingivostomatitis?|Acute herpetic gingivostomatitis [TOM p738]",
        "Are most primary infections clinical?|No, most are subclinical [TOM p738]",
        "Incubation period?|5 to 7 days [TOM p738]",
        "How long is the prodrome?|1 to 2 days before the local lesion [TOM p738]",
        "Common sites?|Hard palate, attached gingiva, dorsum of tongue, buccal mucosa and lips [TOM p739]",
        "Nature of the vesicles?|Multiple, small and thin walled on an inflamed base [TOM p739]",
        "Size of the ulcers?|1 to 5 mm [TOM p739]",
        "Border of coalesced ulcers?|Scalloped [TOM p739]",
        "What covers the ulcer base?|Grayish white or yellow plaque [TOM p739]",
        "Typical gingival feature?|Generalized acute marginal gingivitis [TOM p739]",
        "Healing time?|A week to 14 days, without scar [TOM p739]",
        "Three cytologic features?|Lipschutz bodies, multinucleated giant cells and ballooning degeneration [TOM p742]",
        "Acyclovir tablets for primary herpes?|200 mg five times daily for 5 days [TOM p742]",
        "When must acyclovir start?|Within the first 3 days of onset [TOM p742]"]),

    _topic("recurrent_herpes", "Recurrent Herpes: Labialis, Intraoral and in the Immunocompromised", _LONG, [
        "Reactivated latent virus; 40 percent of those with antibodies may develop it (TOM p739).",
        "Asymptomatic salivary shedding in 8 to 10 percent (TOM p739).",
        "Labialis: tingling, vesicles at the vermilion, brownish crust, healing in 6 to 10 days (TOM p739-741).",
        "Intraoral: keratinized mucosa, 1 to 2 mm, same site each time (TOM p740-741).",
        "Immunocompromised: any site, large, chronic, raised border with satellite ulcers (TOM p741)."
    ], "Small clustered ulcers on the hard palate or attached gingiva are herpes; aphthae are fewer and without general illness. In a transplant patient expect the rules to break (TOM p740-741).", [
        _lq([("L", "Describe recurrent herpes simplex infection and its management."),
             ("S", "(a) Herpes labialis; (b) Recurrent intraoral herpes; (c) HSV in immunocompromised patients."),
             ("B", "(1) Trigger factors; (2) Prodrome of herpes labialis; (3) Asymptomatic shedding.")]),
        _sec("2. Reactivation", """### Cause *(TOM p739)*
* **Reactivation of latent virus;** rarely reinfection of a seropositive person.
* **40 percent** of individuals with antibodies may develop secondary herpes.
* **8 to 10 percent** shed HSV in saliva without symptoms, so dental treatment may transmit it.

### Triggers *(TOM p739)*
Fever, upper respiratory infection, **sunlight**, trauma including **dental procedures**, surgery on the trigeminal ganglion, immunosuppression, low serum IgA, decreased cell-mediated immunity, decreased antibody-dependent cellular toxicity and interleukin-2 (prostaglandin release), emotional upset, menstruation, pregnancy, allergy."""),
        _sec("3. Herpes Labialis", """### Features *(TOM p739-741)*
* **Frequency:** nearly every month in some, once a year or less in others. Falls **with age**.
* **Prodrome:** tingling, burning, tautness, swelling or soreness, then vesicles with edema. Lesions from **extraneural** latent virus usually come **without a prodrome** and do not respond to topical therapy.
* **Site:** vermilion of the lip and the skin around it.
* **Look:** clusters of gray or white vesicles that rupture early, leaving small red ulcers, sometimes with a slight halo, covered by a **brownish crust**.
* **Size:** 1 to 3 mm up to 1 to 2 cm; rarely disfiguring.
* **Healing:** 6 to 10 days, no scar."""),
        _sec("4. Recurrent Intraoral Herpes", """### Features *(TOM p740-741)*
* **Keratinized mucosa:** hard palate, gingiva, dorsum of tongue, in the immunocompetent.
* Appears a few hours after the prodrome.
* Fragile, short-lived vesicles; ulcers **1 to 2 mm** that may coalesce.
* **At or near the same site** each time."""),
        _sec("5. In the Immunocompromised", """### Features *(TOM p741)*
* Chemotherapy, organ transplantation, AIDS.
* **70 percent** reactivation in hematopoietic stem cell transplant patients who have antibodies.
* More painful; prone to bacterial and fungal infection.
* **Any oral site;** atypical, several centimeters, chronic or destructive.
* Slightly depressed with **raised borders**. **1 to 2 mm vesicles or satellite ulcers at the edge** help the diagnosis."""),
        _sec("6. Management", """### Topical *(TOM p742)*
**5 percent acyclovir, 3 percent penciclovir or 10 percent docosanol, 4 to 6 times a day**, at the first prodrome or sign.

### Prevention *(TOM p742)*
* **Sunscreen** at least half an hour before exposure; reduce triggers.
* **Acyclovir 400 mg twice daily for 4 months**, or **valacyclovir 500 mg to 1 g once daily for 4 months**: fewer and later relapses.
* **Immunocompromised:** acyclovir 800 mg a day as prophylaxis, with close monitoring.

### Systemic *(TOM p742)*
Acyclovir, valacyclovir or famciclovir for **5 to 10 days** in symptomatic patients. **Foscarnet** for acyclovir-resistant HSV. In primary herpes labialis, acyclovir may reduce pain and healing time."""),
        _sec("7. Viva Pearls & Must-Draw", """* **Tingle, vesicle, crust, heal** *(TOM p739-741)*.
* **Intact immunity: keratinized mucosa only. Poor immunity: anywhere** *(TOM p740-741)*."""),
    ], [
        _cmp("Herpes Labialis versus Recurrent Intraoral Herpes (TOM p739-741)", "Feature|Labialis|Intraoral", "Site|Vermilion and nearby skin|Hard palate, gingiva, dorsum of tongue", "Cover|Brownish crust|Shallow ulcer, no crust", "Size|1 to 3 mm up to 1 to 2 cm|1 to 2 mm, may coalesce"),
        _cmp("HSV: Normal versus Compromised Immunity (TOM p740-741)", "Feature|Immunocompetent|Immunocompromised", "Site|Keratinized mucosa|Any site", "Size|Small|Several centimeters", "Course|6 to 10 days|Chronic, destructive", "Clue|Cluster, same place|Satellite ulcers at the edge"),
    ], "Four lips in a row: tingling, vesicle cluster, ulcer, brown crust with days; below, a palate with a small cluster of ulcers near the first molar.", [
        "What causes recurrent herpes?|Reactivation of latent virus [TOM p739]",
        "How many seropositive people develop it?|About 40 percent [TOM p739]",
        "How many shed virus silently in saliva?|8 to 10 percent [TOM p739]",
        "Name four triggers.|Sunlight, fever, trauma and menstruation [TOM p739]",
        "Prodrome of herpes labialis?|Tingling, burning and a feeling of tautness [TOM p739]",
        "Effect of age on recurrence?|The rate declines [TOM p739]",
        "Site of recurrent intraoral herpes?|Keratinized mucosa of hard palate, gingiva and dorsum of tongue [TOM p740]",
        "Healing time of labialis?|6 to 10 days without scar [TOM p741]",
        "Color of the crust?|Brownish [TOM p741]",
        "Reactivation rate after stem cell transplant?|70 percent [TOM p741]",
        "Diagnostic clue in the immunocompromised?|1 to 2 mm vesicles or satellite ulcers at the edge [TOM p741]",
        "Three topical agents for labialis?|5 percent acyclovir, 3 percent penciclovir and 10 percent docosanol [TOM p742]",
        "Preventive dose of acyclovir?|400 mg twice daily for 4 months [TOM p742]",
        "When is sunscreen applied?|At least half an hour before exposure [TOM p742]",
        "Drug for acyclovir-resistant HSV?|Foscarnet [TOM p742]"]),

    _topic("hsv_diagnosis", "Herpes Simplex: Differential Diagnosis, Laboratory Diagnosis and Management", _LONG, [
        "Eight look-alikes, separated by site, cluster, gingiva and skin (TOM p741).",
        "Tissue culture is the most positive method, slow and expensive (TOM p741).",
        "Smear of the ulcer base: Wright Giemsa or Papanicolaou; giant cells and intranuclear inclusions (TOM p741).",
        "Antibodies appear in a week and peak in 3 weeks (TOM p741).",
        "Acyclovir within 3 days; foscarnet if resistant (TOM p742)."
    ], "Scrape the base of a fresh lesion, not the crust. The smear gives giant cells in the clinic long before the culture returns (TOM p741).", [
        _lq([("L", "Give the differential diagnosis, laboratory diagnosis and management of herpes simplex infection."),
             ("S", "(a) Differential diagnosis of herpetic gingivostomatitis; (b) Laboratory diagnosis of HSV; (c) Antiviral drugs in herpes simplex."),
             ("B", "(1) Cytology of herpes; (2) Tissue culture of HSV; (3) Drugs for pain relief.")]),
        _sec("2. Differential Diagnosis", """### Look-alikes *(TOM p741)*

| Condition | What separates it |
| :--- | :--- |
| **Hand, foot and mouth disease** | Not clustered; gingiva spared; feet and hands; coxsackievirus on culture |
| **Herpangina** | Soft palate, fauces, oropharynx; late summer and early monsoon; milder, smaller; no gingivitis |
| **Recurrent aphthous ulcer** | No systemic symptoms; fewer; more often adults |
| **Herpes zoster** | Segmental, along a nerve |
| **Erythema multiforme** | Young adults; gingivitis not severe, anterior mouth; **target** skin lesions |
| **Bullous lichen planus** | Chronic, painful; large blister on tongue and cheek |
| **Benign mucosal pemphigoid** | No prodrome; erythema, swelling, chronic blisters, crusts |
| **Allergic stomatitis** | Sudden, with a proven allergen |"""),
        _sec("3. Diagnosis", """### Tests *(TOM p741)*
* **History:** past herpes labialis; close contact with a patient.
* **Clinical:** prodrome, vesicles, marginal gingivitis.
* **Virus isolation and neutralization in tissue culture:** the **most positive** method. **Rabbit kidney and human amnion** are sensitive. Highly sensitive and specific, but expensive, and takes several days.
* **Cytology:** scraping from the **base**; **Wright Giemsa** and **Papanicolaou** stains; intranuclear inclusions and multinucleated giant cells.
* **Antibody titer:** appears in **a week**, peaks in **3 weeks**.
* **Direct fluorescent antigen detection:** more accurate than routine cytology."""),
        _sec("4. Management: Symptomatic and Supportive", """### Pain *(TOM p742)*
2 percent lidocaine, 0.1 percent dyclonine hydrochloride (printed "diclonine"), 0.5 percent benzocaine; diphenhydramine 5 mg with an equal amount of milk of magnesia; systemic analgesics.

### Secondary Infection *(TOM p742)*
0.2 percent chlorhexidine gluconate, tetracycline mouthwash, elixir of diphenhydramine.

### Support *(TOM p742)*
Fluids and electrolytes, antipyretics, oral hygiene. No spicy or hard food; no brushing in the acute stage."""),
        _sec("5. Management: Antiviral Table", """### Doses *(TOM p742)*

| Use | Drug and dose |
| :--- | :--- |
| **Primary gingivostomatitis** | Acyclovir suspension 15 mg/kg, or 200 mg five times daily for 5 days, in the first 3 days |
| **Alternative** | Valacyclovir 500 mg or famciclovir 250 mg twice a day for 5 days |
| **Herpes labialis, topical** | 5 percent acyclovir, 3 percent penciclovir, 10 percent docosanol, 4 to 6 times a day |
| **Prevention of relapse** | Acyclovir 400 mg twice daily, or valacyclovir 500 mg to 1 g once daily, for 4 months |
| **Immunocompromised, prophylaxis** | Acyclovir 800 mg a day |
| **Resistant HSV** | Foscarnet |

Vaccines were under development when the book was written."""),
        _sec("6. Dental Considerations", """### Chairside *(TOM p738-739, p742)*
* Saliva may be infectious without a lesion (8 to 10 percent): use gloves for every patient (glove advice is an extra, not in the source).
* A dental procedure may itself trigger an attack; stress and sunlight too."""),
        _sec("7. Viva Pearls & Must-Draw", """* **Culture is sure, cytology is quick, fluorescence is better than cytology** *(TOM p741)*.
* **A target lesion on the skin means erythema multiforme** *(TOM p741)*."""),
    ], [
        _cmp("Herpes Simplex, Herpangina and Hand, Foot and Mouth Disease (TOM p739-749)", "Feature|Herpes simplex|Herpangina|Hand, foot and mouth", "Virus|HSV-1|Coxsackie A4 mostly|Coxsackie A16 and others", "Site|Anterior mouth, gingiva|Soft palate, fauces|Palate, tongue, cheek", "Gingivitis|Typical|Absent|Absent", "Skin|Lips|None|Hands and feet"),
        _cmp("Culture versus Cytology (TOM p741)", "Feature|Culture|Cytology", "Value|Most positive method|Quick support", "Time|Several days|Short", "Shows|Virus itself|Giant cells, intranuclear inclusions"),
    ], "A multinucleated giant cell with ground glass nuclei and inclusions next to a flow chart: cluster and gingivitis lead to herpes, soft palate to herpangina, hands and feet to HFMD, one side to zoster.", [
        "Most positive method of identifying HSV?|Isolation and neutralization in tissue culture [TOM p741]",
        "Which tissues are sensitive to HSV?|Rabbit kidney and human amnion [TOM p741]",
        "Disadvantage of culture?|Expensive and takes several days [TOM p741]",
        "Which stains are used on the smear?|Wright Giemsa and Papanicolaou [TOM p741]",
        "Cytologic findings?|Intranuclear inclusions and multinucleated giant cells [TOM p741]",
        "When do antibodies to HSV peak?|In 3 weeks [TOM p741]",
        "How is HFMD separated from herpes?|Lesions are not clustered, gingiva is spared, and hands and feet are involved [TOM p741]",
        "How is zoster separated?|Segmental distribution along a nerve [TOM p741]",
        "How is erythema multiforme separated?|Target skin lesions and mild anterior gingivitis [TOM p741]",
        "How is pemphigoid separated?|No prodrome, and chronic blisters [TOM p741]",
        "Topical anesthetics used?|2 percent lidocaine, 0.1 percent dyclonine and 0.5 percent benzocaine [TOM p742]",
        "Strength of chlorhexidine advised?|0.2 percent [TOM p742]",
        "Alternative to acyclovir and dose?|Valacyclovir 500 mg or famciclovir 250 mg twice a day for 5 days [TOM p742]",
        "What is avoided in the acute stage?|Spicy and hard food, and tooth brushing [TOM p742]"]),

    _topic("chickenpox", "Chickenpox (Primary Varicella Zoster Infection)", _LONG, [
        "HHV 3, inhaled droplets; incubation 2 weeks; winter and spring (TOM p742).",
        "Trunk first, then face and extremities (TOM p742).",
        "Dewdrop on rose petal; crops in different stages (TOM p742).",
        "Oral vesicles rupture to small ulcers like aphthae (TOM p743).",
        "No aspirin: Reye's syndrome. Acyclovir 800 mg five times a day for 5 days (TOM p743)."
    ], "Lesions of different ages at the same time, starting on the trunk, mean chickenpox. Never relieve the fever with aspirin (TOM p742-743).", [
        _lq([("L", "Describe the pathogenesis, clinical features, oral manifestations and management of chickenpox."),
             ("S", "(a) Dewdrop on rose petal appearance; (b) Pathogenesis of varicella zoster infection; (c) Oral lesions of chickenpox."),
             ("B", "(1) Meaning of zoster; (2) Complications of chickenpox; (3) Vaccine schedule; (4) Why aspirin is avoided.")],
            [("Varicella zoster infection", "Primary varicella (human herpes virus-3) zoster infection is known as varicella or chickenpox; secondary or reactivated infection is known as herpes zoster and shingles which is an acute inflammatory viral disease.", "TOM p742"),
             ("Dewdrop or rose petal", "There is classic penetration of centrally located vesicle surrounded by zone of erythema. This is called as dewdrop or rose petal appearance.", "TOM p742")]),
        _sec("2. Pathogenesis", """### Steps *(TOM p742)*
1. **Inhaled droplets;** highly contagious; rarely direct contact.
2. **Two weeks'** incubation: virus multiplies in **macrophages**, with viremia to skin and other organs.
3. Humoral and cell-mediated immunity respond. When viremia overcomes the defense, signs appear.
4. Normal host recovers in **2 to 3 weeks**.
5. Virus travels along sensory nerves to the **sensory ganglia** and stays latent.
* The virus resembles HSV and kills epithelial cells. **Zoster** is Latin for belt.
* **Reactivation:** immunocompromise, HIV (also on HAART), leukemia, cancer, trauma, tumor near the dorsal root ganglion, radiation."""),
        _sec("3. Clinical Features", """### Skin *(TOM p742)*
* **Who:** children, or the first two decades. **When:** winter and spring.
* **Prodrome:** headache, nasopharyngitis, anorexia, low grade fever.
* **Order:** itchy maculopapular rash, then vesicles. **Trunk first**, then face and extremities.
* **Dewdrop on rose petal:** central vesicle in a zone of erythema.
* **Successive crops,** so different stages are seen together.
* **Healing:** superficial crust, desquamation, a week to ten days. Infected vesicles become pustules and may leave a **small pitted scar**.

### Complications *(TOM p742)*
Cerebellar ataxia, encephalitis, pneumonia, myocarditis, **Reye's syndrome**, sickle cell crisis, hemolytic anemia, hepatitis. **Neonatal chickenpox** from infection in pregnancy: congenital defects."""),
        _sec("4. Oral Manifestations", """### Mouth *(TOM p743)*
* Oral mucosa, tongue, gingiva, palate and pharynx, occasionally.
* Slightly raised vesicle with erythema, soon ruptures to a small eroded ulcer with **red margins**, **closely resembling aphthae**."""),
        _sec("5. Diagnosis and Differential Diagnosis", """### Diagnosis *(TOM p743)*
Clinical; confirmed by virus isolation.

### Differential Diagnosis *(TOM p747, p749)*
* **Smallpox:** high fever, **monoform** rash (all lesions at one stage).
* **Measles:** Koplik's spots come before the rash.
* **Hand, foot and mouth disease:** limited to hands, feet and mouth; chickenpox is polymorphous over the entire body."""),
        _sec("6. Management", """### Treatment *(TOM p743)*
* **Pain:** as for herpes simplex. **Aspirin is contraindicated** (Reye's syndrome).
* **Itching:** warm baths with soap or baking soda, calamine lotion, systemic diphenhydramine. Soap destroys the **lipid envelope**.
* **Acyclovir 800 mg five times a day for 5 days;** or valacyclovir 1000 mg three times a day or famciclovir 500 mg three times a day for 7 days.
* **Varicella zoster immune globulin** in the immunocompromised.
* Local antiseptic at the first sign of infection; antibiotics if it advances.

### Prevention *(TOM p743)*
Live attenuated vaccine at **12 and 18 months**, usually combined with **MMR**."""),
        _sec("7. Viva Pearls & Must-Draw", """* **Trunk first: chickenpox. Face first: measles** *(TOM p742, p746)*.
* **Polymorphous crops** *(TOM p742, p749)*."""),
    ], [
        _cmp("Chickenpox versus Herpes Zoster (TOM p742-744)", "Feature|Chickenpox|Herpes zoster", "Infection|Primary|Reactivated", "Age|Children|Adults", "Spread|Trunk to whole body, both sides|One dermatome, one side", "Main symptom|Itching|Severe pain", "Scar|Rare|Usual"),
        _cmp("Chickenpox versus Smallpox (TOM p742, p747, p752)", "Feature|Chickenpox|Smallpox", "Rash|Different stages together|Monoform", "Illness|Low grade fever|High fever, extremely ill", "Status|Common|Eradicated 1979"),
    ], "A trunk with vesicles, papules and crusts together, and an enlarged dewdrop vesicle on a pink petal of erythema.", [
        "Virus of chickenpox?|Varicella zoster virus, HHV 3 [TOM p742]",
        "What does zoster mean?|Belt, in Latin [TOM p742]",
        "Main route of spread?|Inhalation of contaminated droplets [TOM p742]",
        "Incubation period?|2 weeks [TOM p742]",
        "In which cells does the virus multiply first?|Macrophages [TOM p742]",
        "Where does the rash begin?|On the trunk [TOM p742]",
        "What is dewdrop on rose petal?|A central vesicle surrounded by a zone of erythema [TOM p742]",
        "Why are different stages seen together?|Lesions come in successive crops [TOM p742]",
        "What does the oral ulcer resemble?|An aphthous ulcer [TOM p743]",
        "Why is aspirin contraindicated?|It can lead to Reye's syndrome [TOM p743]",
        "Dose of acyclovir?|800 mg five times a day for 5 days [TOM p743]",
        "Why does soap help?|It destroys the lipid envelope of the virus [TOM p743]",
        "Vaccine schedule?|Live attenuated, at 12 and 18 months [TOM p743]",
        "Who receives varicella zoster immune globulin?|Immunocompromised patients [TOM p743]",
        "Two neurological complications?|Cerebellar ataxia and encephalitis [TOM p742]"]),

    _topic("herpes_zoster", "Herpes Zoster (Shingles)", _LONG, [
        "Reactivated varicella zoster virus with dorsal root ganglionitis (TOM p743).",
        "Prodrome 2 to 4 days of shooting, burning pain, then unilateral clusters in one dermatome (TOM p743).",
        "C3, T5, L1, L2 and the first division of the trigeminal nerve; oral lesions from V2 and V3 (TOM p743-744).",
        "Hutchinson's sign: side of the nose. Zoster sine herpete: no rash (TOM p743).",
        "Antivirals within 72 hours; non-vital teeth may follow years later (TOM p745)."
    ], "Toothache with no dental cause and then vesicles that stop exactly at the midline: herpes zoster. Do not extract (TOM p743-745).", [
        _lq([("L", "Describe the clinical features, oral manifestations, diagnosis and management of herpes zoster."),
             ("S", "(a) Trigeminal zoster; (b) Hutchinson's sign; (c) Zoster in the immunocompromised patient; (d) Herpes zoster versus recurrent herpes simplex."),
             ("B", "(1) Zoster sine herpete; (2) The 72 hour rule; (3) Dental sequelae of zoster.")],
            [("Herpes zoster", "It is an acute viral infection of extremely painful and incapacitating nature, characterized by inflammation of dorsal root ganglion, associated with vesicular eruptions of skin and mucous membrane of the area supplied by the affected sensory nerve.", "TOM p743"),
             ("Zoster sine eruptione or zoster sine herpete", "It is zoster infection without appearance of dermatomal lesion", "TOM p743"),
             ("Hutchinson's sign", "It is cutaneous zoster infection of the side of the nose", "TOM p743")]),
        _sec("2. Clinical Features", """### General *(TOM p743)*
* Also **shingles** or **zona**. Adults; no sex predilection.
* **Prodrome, 2 to 4 days:** shooting and burning pain, paresthesia and tenderness along the nerve. **Active ganglionitis** with neuronal necrosis causes the pain.
* **Lesion:** unilateral vesicles in clusters on an erythematous base, along **one dermatome** ("zosteriform" pattern).
* **Healing:** scab in 1 week; heals in **2 to 4 weeks**, usually with **scarring and hypopigmentation**.
* **Nerves:** C3, T5, L1, L2 and the **first division of the trigeminal nerve**: corneal scars, scalp lesions, blindness. A motor nerve may be affected.
* **Hutchinson's sign:** side of the nose (the summary box says tip of the nose, *TOM p746*).
* **Retinal necrosis:** serious, occasional.

### Immunocompromised *(TOM p743)*
Severe, atypical, may be **bilateral**, several dermatomes. Anterior horn cells may be involved: **paralysis**. Retinitis, pneumonitis, encephalitis."""),
        _sec("3. Oral Manifestations", """### By Division *(TOM p743-744)*

| Division | Area |
| :--- | :--- |
| **Second** | Midface, upper lip; palate on one side |
| **Third** | Lower face, lower lip, mandibular gingiva, tongue |

* Also buccal mucosa, uvula, pharynx and larynx.
* **Pain, burning, tenderness** for several days, usually on **one side of the palate**; then intact vesicles that rupture to erosions or ulcers of **1 to 5 mm**.
* **Healing:** 10 to 14 days *(TOM p745)*.

### Teeth and Bone *(TOM p745)*
* Zoster during tooth formation: **pulpal necrosis, internal root resorption, exfoliation**. Several **non-vital teeth** may be found, even years later.
* **Osteonecrosis** of the jaw, especially in HIV positive patients."""),
        _sec("4. Diagnosis", """### Tests *(TOM p745)*
* **Clinical:** lesions along a nerve.
* **Fluorescent antibody test** on a scraping. **PCR.** **Biopsy:** multinucleated giant cells. The virus is **difficult to culture**.

### Table 28.1: Herpes Zoster and Recurrent Herpes Simplex *(TOM p746)*

| Herpes zoster | Recurrent herpes simplex |
| :--- | :--- |
| Prodrome: fatigue, hyperesthesia, pain | Prodrome: tension, burning, itching |
| Edema, erythema; papulovesicular and vesiculopustular lesions, erosions; **one dermatome, unilateral** | Vesiculoerosive lesions in crops and clusters, **not limited to a dermatome** |
| **Severe** pain | Moderate pain |
| Postherpetic neuralgia can occur | Fast healing without consequence |

**Herpangina:** posterior mouth, seasonal epidemics *(TOM p745)*."""),
        _sec("5. Management", """### Antivirals *(TOM p745-746)*
* First line. Start **within 72 hours** of symptoms. They block replication and shorten viral shedding, crusting and scabbing.
* **Delay** risks neuronal destruction and postherpetic neuralgia.
* **After 72 hours** they are still advised in immunocompromised patients and **ophthalmic zoster**.

| Drug | Dose |
| :--- | :--- |
| **Acyclovir** | 800 mg five times a day |
| **Famciclovir** | 250 mg three times a day |
| **Valacyclovir** | 1 gram three times a day |

The summary box adds intralesional steroids and topical capsaicin."""),
        _sec("6. Viva Pearls & Must-Draw", """* **It never crosses the midline when immunity is normal** *(unilateral, TOM p743)*.
* **Pain first, vesicles later** *(TOM p743-744)*.
* **Side of the nose: watch the eye** (the eye link is an extra; the sign itself is *TOM p743*)."""),
    ], [
        _cmp("V1, V2 and V3 Zoster (TOM p743-744)", "Division|Area|Special risk", "First|Eye, scalp, side of the nose|Corneal scar, blindness", "Second|Midface, upper lip, palate|Oral ulcers on one side", "Third|Lower face, lower lip, gingiva, tongue|Non-vital mandibular teeth (division not stated in the book)"),
        _cmp("Zoster: Normal versus Compromised Immunity (TOM p743)", "Feature|Normal|Compromised", "Side|One|May be both", "Dermatomes|One|Several", "Complications|Scar, neuralgia|Paralysis, retinitis, pneumonitis, encephalitis"),
    ], "A face divided into V1, V2 and V3 with vesicles on one side stopping at the midline, and a half palate with ulcers on the same side.", [
        "Other names for herpes zoster?|Shingles and zona [TOM p743]",
        "What is inflamed in zoster?|The dorsal root ganglion [TOM p743]",
        "Length of the prodrome?|2 to 4 days [TOM p743]",
        "Why is there shooting pain?|Active ganglionitis with neuronal necrosis [TOM p743]",
        "Which nerves are commonly affected?|C3, T5, L1, L2 and the first division of the trigeminal [TOM p743]",
        "What is Hutchinson's sign?|Cutaneous zoster on the side of the nose [TOM p743]",
        "What is zoster sine herpete?|Zoster without the dermatomal lesion [TOM p743]",
        "Which divisions give oral lesions?|Second and third [TOM p743]",
        "Healing on skin?|2 to 4 weeks, usually with scar and hypopigmentation [TOM p743]",
        "Healing in the mouth?|10 to 14 days [TOM p745]",
        "Effect on developing teeth?|Pulpal necrosis, internal resorption and exfoliation [TOM p745]",
        "Within what time should antivirals start?|72 hours [TOM p745]",
        "Who still gets antivirals after 72 hours?|Immunocompromised patients and those with ophthalmic zoster [TOM p746]",
        "Dose of acyclovir?|800 mg five times a day [TOM p746]",
        "Is the virus easy to culture?|No [TOM p745]",
        "How does pain differ from herpes simplex?|Severe in zoster, moderate in simplex [TOM p746]"]),

    _topic("postherpetic_neuralgia", "Postherpetic Neuralgia and James Ramsay Hunt Syndrome", _SHORT, [
        "Pain for more than 6 months after zoster; older women (TOM p746).",
        "Peripheral demyelination and dorsal horn atrophy (TOM p746).",
        "Vaccine after 60 years and early antivirals prevent it (TOM p746).",
        "Lidocaine, capsaicin, tricyclics, gabapentin, pregabalin; then surgery (TOM p746).",
        "Ramsay Hunt: geniculate ganglion, ear vesicles, facial paralysis (TOM p746)."
    ], "Facial palsy with vesicles in the ear is not Bell's palsy. It is zoster of the geniculate ganglion (TOM p746).", [
        _lq([("L", "Not usually set as a long essay."),
             ("S", "(a) Post-herpetic neuralgia (TB); (b) James Ramsay Hunt syndrome."),
             ("B", "(1) Allodynia after zoster; (2) Drugs for postherpetic neuralgia; (3) Ganglion in Ramsay Hunt syndrome.")],
            [("Postherpetic neuralgia", "If pain occurs more than 6 months of duration is usually called as postherpetic neuralgia.", "TOM p746"),
             ("James Ramsay Hunt syndrome", "It is zoster infection of geniculate ganglion with involvement of the external ear and oral mucosa.", "TOM p746")], _BOOK),
        _sec("2. Postherpetic Neuralgia: Mechanism", """### Three Injuries *(TOM p746)*
* **Peripheral:** demyelination, wallerian degeneration, sclerosis.
* **Central:** atrophy of the **dorsal horn cells**.
* **Infection:** low-grade persistent infection of the trigeminal ganglion.

It is a complication of zoster. In the oral cavity it is uncommon."""),
        _sec("3. Postherpetic Neuralgia: Clinical Features", """### Features *(TOM p746)*
* Older age; **women more than men**.
* Rash first, then pain for weeks to months; **over 6 months** gives the name.
* Paresthesia, hyperesthesia, **allodynia**; sometimes sensory deficit."""),
        _sec("4. Postherpetic Neuralgia: Management", """### Prevention *(TOM p746)*
Live attenuated zoster vaccine after **60 years**; antiviral drugs early.

### Treatment *(TOM p746)*
1. **Topical:** lidocaine, capsaicin.
2. **Tricyclic antidepressants:** amitriptyline, nortriptyline, doxepin, desipramine.
3. **Gabapentin and pregabalin** when tricyclics are not tolerated (cardiovascular effects). Less pain at up to **eight weeks** than with placebo.
4. **Steroid injection** in patients over 60 years.
5. **Surgery** at the peripheral nerve or dorsal root when drugs fail; **sympathetic block** in some."""),
        _sec("5. James Ramsay Hunt Syndrome", """### Features *(TOM p746)*
* Zoster of the **geniculate ganglion**; external ear and oral mucosa.
* **Facial paralysis;** pain of the external auditory meatus and pinna.
* Vesicles in the mouth and oropharynx; **hoarseness, tinnitus, vertigo**."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Six months is the cut-off** *(TOM p746)*.
* **Ear, face, mouth, balance: Ramsay Hunt** *(TOM p746)*."""),
    ], [
        _cmp("Ramsay Hunt Syndrome versus Bell's Palsy (TOM p741, p746)", "Feature|Ramsay Hunt|Bell's palsy", "Virus|Varicella zoster|HSV in 77 percent", "Vesicles|Ear, mouth, oropharynx|None (extra)", "Extra signs|Tinnitus, vertigo, hoarseness|Facial palsy alone (extra)"),
    ], "A ladder of treatment from topical to surgery, and an ear with vesicles joined to a drooping half face through the geniculate ganglion.", [
        "When is pain after zoster called postherpetic neuralgia?|When it lasts more than 6 months [TOM p746]",
        "Who is affected more?|Older people, women more than men [TOM p746]",
        "Peripheral nerve change?|Demyelination, wallerian degeneration and sclerosis [TOM p746]",
        "Central change?|Atrophy of dorsal horn cells [TOM p746]",
        "How is it prevented?|Zoster vaccine after 60 years and early antiviral drugs [TOM p746]",
        "Two topical agents?|Lidocaine and capsaicin [TOM p746]",
        "Name two tricyclics used.|Amitriptyline and nortriptyline [TOM p746]",
        "Drugs when tricyclics are not tolerated?|Gabapentin and pregabalin [TOM p746]",
        "Is it common in the oral cavity?|No [TOM p746]",
        "Which ganglion is affected in Ramsay Hunt syndrome?|The geniculate ganglion [TOM p746]",
        "Two main signs of Ramsay Hunt syndrome?|Facial paralysis and pain of the ear with vesicles [TOM p746]",
        "Other symptoms of Ramsay Hunt syndrome?|Hoarseness, tinnitus and vertigo [TOM p746]"]),

    _topic("measles", "Measles (Rubeola)", _LONG, [
        "Paramyxovirus; droplets; incubation 8 to 10 days (TOM p737, p746).",
        "Fever, cough, coryza, conjunctivitis; rash from the face down (TOM p746).",
        "Koplik's spots: 97 percent, 2 to 3 days before the rash, buccal mucosa (TOM p747).",
        "Lowers resistance: encephalitis, otitis media, noma (TOM p747).",
        "MMR prevents; immunoglobulin 250 mg under 1 year, 500 mg above (TOM p747)."
    ], "Koplik's spots let the dentist name measles two to three days before the skin does (TOM p747).", [
        _lq([("L", "Describe the clinical features, oral manifestations and management of measles."),
             ("S", "(a) Koplik's spots; (b) Complications of measles; (c) Prevention of measles."),
             ("B", "(1) Rubeola; (2) Grains of salt appearance; (3) Passive immunization.")],
            [("Measles", "It is an acute contagious dermatotropic viral infection, primarily affecting children and occurs many times in epidemic form.", "TOM p746"),
             ("Koplik's spots", "They are small, irregularly shaped flecks which appear as bluish white specks surrounded by bright red margins.", "TOM p747")]),
        _sec("2. Cause and Spread", """### Facts *(TOM p737, p746)*
* Also **rubeola** or **morbilli**. **Paramyxovirus.**
* Direct contact or **droplets**, through the respiratory tract. Often epidemic."""),
        _sec("3. Clinical Features", """### Course *(TOM p746)*
* **Incubation:** 8 to 10 days.
* **Prodrome:** fever, malaise, cough, **coryza**.
* **Eyes:** conjunctivitis, photophobia, lacrimation.
* **Skin:** starts on the **face, hair-line and behind the ear**; spreads to neck, chest, back and extremities. Tiny red macules or papules coalesce into blotchy irregular lesions that **blanch on pressure**. Fades in 4 to 5 days with fine desquamation.

### Complications *(TOM p747)*
It lowers general resistance: bronchial asthma, encephalitis, otitis media, **noma**, Hodgkin's lymphoma."""),
        _sec("4. Oral Manifestations", """### Koplik's Spots *(TOM p747)*
* In **97 percent**. **Pathognomonic.** **2 to 3 days before** the rash.
* **Buccal mucosa** most often.
* Small irregular **bluish white specks with bright red margins**: "**grains of salt**" on a red background.

### Others *(TOM p747)*
Generalized inflammation, congestion, swelling and focal ulcers of gingiva, palate and throat."""),
        _sec("5. Diagnosis and Differential Diagnosis", """### Diagnosis *(TOM p747)*
Koplik's spots and history; virus isolation; antibodies appear **3 days after the rash**.

### Differential Diagnosis *(TOM p747)*

| Disease | Clue |
| :--- | :--- |
| **Smallpox** | High fever, monoform exanthema |
| **Chickenpox** | Typical exanthema after the intraoral lesion; blister swab, virology |
| **Rubella** | Milder; Forschheimer's sign on the soft palate |"""),
        _sec("6. Management", """### Prevention *(TOM p747)*
* **MMR.** One subcutaneous injection of live attenuated virus over **one year** of age; second dose "in 12 to 15 months" (as printed).
* **Passive:** human immunoglobulin IM for contacts under **18 months** and debilitated children: **250 mg** under 1 year, **500 mg** above.

### Treatment *(TOM p747)*
Isolation; analgesic and antipyretic. **No drug has proved useful;** ribavirin, interferon, immunoglobulin and vitamin A have been tried."""),
        _sec("7. Viva Pearls & Must-Draw", """* **Spots first, rash later** *(TOM p747)*.
* **Measles can end in noma** *(TOM p747)*."""),
    ], [
        _cmp("Measles versus Rubella (TOM p746-747)", "Feature|Measles|Rubella", "Virus|Paramyxovirus|Togavirus", "Incubation|8 to 10 days|14 to 21 days", "Severity|More severe|Mild", "Oral sign|Koplik's spots, buccal mucosa|Forschheimer's sign, soft palate", "Danger|Lowered resistance, noma|Congenital defects"),
    ], "A buccal mucosa with bluish white specks on red beside the molars, a face with rash at the hair-line and behind the ear, and a time line: spots, then rash.", [
        "Other names for measles?|Rubeola and morbilli [TOM p746]",
        "Virus family?|Paramyxovirus [TOM p737]",
        "Incubation period?|8 to 10 days [TOM p746]",
        "Where does the rash begin?|Face, hair-line and behind the ear [TOM p746]",
        "Does the rash blanch?|Yes, on pressure [TOM p746]",
        "What are Koplik's spots?|Bluish white specks with bright red margins on the buccal mucosa [TOM p747]",
        "How often do they occur?|In 97 percent of cases [TOM p747]",
        "When do they appear?|2 to 3 days before the rash [TOM p747]",
        "What are they compared with?|Grains of salt on a red background [TOM p747]",
        "Name three complications.|Encephalitis, otitis media and noma [TOM p747]",
        "When do antibodies appear?|3 days after the rash [TOM p747]",
        "Best management of measles?|Vaccination with MMR [TOM p747]",
        "Dose of immunoglobulin under 1 year?|250 mg IM [TOM p747]",
        "Is there a specific drug?|No drug has shown promising results [TOM p747]"]),

    _topic("rubella", "Rubella (German Measles)", _SHORT, [
        "Togavirus; milder than measles; droplets (TOM p747).",
        "Incubation 14 to 21 days; suboccipital, postauricular and cervical nodes (TOM p747).",
        "Pink discrete macules on face and neck that fade as they spread (TOM p747).",
        "Forschheimer's sign: dark red papules on the soft palate (TOM p747).",
        "Congenital rubella: deafness, heart disease, cataract (TOM p747)."
    ], "Mild in the child, serious in the womb: ask about pregnancy in every contact (TOM p747).", [
        _lq([("L", "Not usually set as a long essay."),
             ("S", "(a) Rubella; (b) Congenital rubella syndrome."),
             ("B", "(1) Forschheimer's sign; (2) Nodes in rubella; (3) Rubella vaccine.")],
            [("Forschheimer's sign", "Small, discrete, dark red papules seen on soft palate", "TOM p747"),
             ("Congenital rubella syndrome", "It results in deafness, heart disease and cataracts.", "TOM p747")]),
        _sec("2. Cause and Spread", """### Facts *(TOM p747)*
* **Togavirus.** Droplets, in close living conditions.
* **In utero:** may cause birth defects, the **congenital rubella syndrome (CRS)**."""),
        _sec("3. Clinical Features", """### Course *(TOM p747)*
* **Incubation:** 14 to 21 days.
* **Prodrome:** fever, headache, malaise, anorexia, conjunctivitis, coryza, cough, pharyngitis.
* **Nodes:** suboccipital, postauricular and cervical.
* **Rash:** discrete pink macules on face and neck, fading as they spread.
* **Complications:** arthritis, encephalitis, thrombocytopenia.
* **CRS:** deafness, heart disease, cataracts."""),
        _sec("4. Oral Manifestations", """### Palate *(TOM p747)*
* **Forschheimer's sign:** small discrete dark red papules on the **soft palate**.
* Petechiae of the palate."""),
        _sec("5. Diagnosis and Management", """### Diagnosis *(TOM p747)*
Difficult clinically, as it is mild and often subclinical. **Serology** decides.

### Management *(TOM p747)*
* Vaccine, released in **1969**, gave dramatic results.
* **Human rubella immunoglobulin** within days of exposure lessens severity."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Ear, heart, eye in CRS** *(TOM p747)*.
* **Koplik: cheek, measles. Forschheimer: soft palate, rubella** *(TOM p747)*."""),
    ], [
        _cmp("Koplik's Spots versus Forschheimer's Sign (TOM p747)", "Feature|Koplik's|Forschheimer's", "Disease|Measles|Rubella", "Site|Buccal mucosa|Soft palate", "Color|Bluish white with red margin|Dark red papules"),
    ], "A soft palate with small dark red papules, and an infant outline with eye, ear and heart marked.", [
        "Virus of rubella?|Togavirus [TOM p747]",
        "Incubation period?|14 to 21 days [TOM p747]",
        "Which nodes enlarge?|Suboccipital, postauricular and cervical [TOM p747]",
        "Describe the rash.|Discrete pink macules that fade as they spread [TOM p747]",
        "What is Forschheimer's sign?|Small dark red papules on the soft palate [TOM p747]",
        "Other palatal sign?|Petechiae [TOM p747]",
        "Triad of congenital rubella?|Deafness, heart disease and cataracts [TOM p747]",
        "Complications in the patient?|Arthritis, encephalitis and thrombocytopenia [TOM p747]",
        "Why is clinical diagnosis hard?|The illness is mild and often subclinical [TOM p747]",
        "How is it confirmed?|By serology [TOM p747]",
        "When was the vaccine released?|In 1969 [TOM p747]",
        "How is passive immunity given?|Human rubella immunoglobulin within days of exposure [TOM p747]"]),

    _topic("herpangina", "Coxsackievirus Infection and Herpangina", _LONG, [
        "Coxsackie A has 24 types, B has 6; fecal-oral spread, June to October (TOM p748).",
        "Herpangina: A4 mostly; children of 3 to 10 years (TOM p748).",
        "Posterior pharynx, tonsil, faucial pillars and soft palate (TOM p748).",
        "Vesicles rupture in 24 to 48 hours to 1 to 2 mm gray based ulcers (TOM p748).",
        "Heals in 1 week without treatment; no marginal gingivitis (TOM p748)."
    ], "Look at the back of the mouth and then at the gingiva. Ulcers behind and healthy margins in front mean herpangina (TOM p748).", [
        _lq([("L", "Enumerate the diseases caused by coxsackievirus infection and discuss herpangina (TB)."),
             ("S", "(a) Herpangina; (b) Herpangina versus primary herpes simplex; (c) Coxsackievirus."),
             ("B", "(1) Types of coxsackievirus; (2) Aphthous pharyngitis; (3) Route of spread.")], (), _BOOK),
        _sec("2. The Virus", """### Coxsackievirus *(TOM p747-748)*
* Named after the town in upper New York where it was first found. TOM calls it an "RNA retrovirus" here but lists it under picornavirus *(TOM p737)*.
* **Type A: 24 types. Type B: 6 types.**
* Causes hepatitis, meningitis, myocarditis, pericarditis and respiratory disease.
* Three oral forms: **herpangina; hand, foot and mouth disease; acute lymphonodular pharyngitis**.
* **Season:** June to October.

### Transmission *(TOM p748)*
* **Fecal-oral** is the major route; **hand washing** reduces it. **Saliva** in the acute stage.
* Overcrowding and poor oral hygiene help."""),
        _sec("3. Herpangina: Clinical Features", """### Features *(TOM p748)*
* Also **aphthous pharyngitis** or **vesicular pharyngitis**.
* **Virus:** A4 in most; also A4 to A10 and A16 to A22.
* **Age:** 3 to 10 years. **Incubation:** 2 to 10 days (the summary box prints 3 to 10).
* **Site:** posterior pharynx, tonsil, faucial pillars, soft palate.
* **Prodrome:** fever, chills, headache, anorexia, prostration, abdominal pain, vomiting; sore throat, dysphagia.
* **Lesion:** punctate macule, then papule and vesicle. Ruptures in **24 to 48 hours** to **1 to 2 mm** ulcers with a **gray base and inflamed periphery**.
* **Healing:** 1 week, without treatment."""),
        _sec("4. Differential Diagnosis", """### Compare *(TOM p748)*

| Feature | Herpangina | Primary herpes simplex |
| :--- | :--- | :--- |
| **Occurrence** | Epidemic | Not epidemic |
| **Severity** | Milder | More severe |
| **Site** | Pharynx, posterior mucosa | Anterior mouth |
| **Marginal gingivitis** | Absent | Typical |

**Herpes zoster:** segmental vesicles, absent in herpangina."""),
        _sec("5. Management", """### Care *(TOM p748)*
Heals without treatment. Hand washing limits spread. The source gives no drug for herpangina."""),
        _sec("6. Viva Pearls & Must-Draw", """* **A4 for herpangina, A16 for hand, foot and mouth, A10 for lymphonodular pharyngitis** *(TOM p748-749)*.
* **Not a herpes virus in spite of the name** *(TOM p737, p748)*."""),
    ], [
        _cmp("Three Oral Coxsackie Diseases (TOM p748-749)", "Feature|Herpangina|Hand, foot and mouth|Lymphonodular pharyngitis", "Type|A4|A16|A10", "Age|3 to 10 years|6 months to 5 years|Children, young adults", "Lesion|Vesicle, 1 to 2 mm ulcer|Vesicles, ulcers|Solid papule, never a vesicle", "Site|Soft palate, fauces|Palate, tongue, cheek, limbs|Uvula, soft palate, pillars"),
    ], "An open mouth with small ulcers on the soft palate and pillars and a clean gingival margin, beside the same view of primary herpes with the pattern reversed.", [
        "How many types of coxsackie A and B?|24 and 6 [TOM p748]",
        "Major route of transmission?|Fecal-oral [TOM p748]",
        "Best simple prevention?|Frequent hand washing [TOM p748]",
        "Season of coxsackie disease?|June to October [TOM p748]",
        "Three oral coxsackie diseases?|Herpangina, hand, foot and mouth disease, and acute lymphonodular pharyngitis [TOM p748]",
        "Commonest virus in herpangina?|Coxsackie A4 [TOM p748]",
        "Another name for herpangina?|Aphthous pharyngitis or vesicular pharyngitis [TOM p748]",
        "Age group?|3 to 10 years [TOM p748]",
        "Site of lesions?|Posterior pharynx, tonsil, faucial pillars and soft palate [TOM p748]",
        "Size of ulcers?|1 to 2 mm [TOM p748]",
        "When do vesicles rupture?|Within 24 to 48 hours [TOM p748]",
        "Healing time?|1 week without treatment [TOM p748]",
        "Which sign is absent compared with herpes simplex?|Generalized acute marginal gingivitis [TOM p748]",
        "Which organs can coxsackievirus harm?|Liver, meninges, heart muscle and pericardium [TOM p748]"]),

    _topic("hand_foot_mouth", "Hand, Foot and Mouth Disease", _SHORT, [
        "Coxsackie A16, also A5, A7, A9, A10, B2 and B5 (TOM p748).",
        "Children 6 months to 5 years (TOM p748).",
        "Vesicles on hands, feet, legs, arms and sometimes buttocks (TOM p748).",
        "Hard palate, tongue and buccal mucosa; refuses to eat (TOM p748).",
        "Lasts 3 to 7 days; gingiva spared (TOM p748, p741)."
    ], "When a toddler refuses food, look at the palms and soles before you look for a carious tooth (TOM p748).", [
        _lq([("L", "Not usually set as a long essay; use with herpangina."),
             ("S", "(a) Hand, foot and mouth disease (TB)."),
             ("B", "(1) Viruses of HFMD; (2) Oral sites; (3) HFMD versus foot and mouth disease.")], (), _BOOK),
        _sec("2. Etiology", """### Virus *(TOM p748)*
**A16**, A5, A7, A9, A10, B2 and B5. Spread as for other coxsackieviruses, mainly fecal-oral."""),
        _sec("3. Clinical Features", """### General *(TOM p748)*
* **Age:** 6 months to 5 years.
* Anorexia, low grade fever, diarrhea, nausea, vomiting.
* **Skin:** maculopapular, exanthematous and vesicular; hands, feet, legs, arms, occasionally buttocks."""),
        _sec("4. Oral Manifestations", """### Mouth *(TOM p748)*
* **Sites:** hard palate, tongue and buccal mucosa.
* **Sore mouth with refusal to eat** is one of the commonest findings.
* More extensive than herpangina; the tongue may be red and edematous.
* Lasts **3 to 7 days**."""),
        _sec("5. Differential Diagnosis", """### Look-alikes *(TOM p749)*

| Condition | Clue |
| :--- | :--- |
| **Herpetic gingivostomatitis** | Entire mouth; no hands or feet |
| **Varicella zoster** | Segmental, one side |
| **Herpangina** | Late summer, early monsoon; soft palate; fever, malaise |
| **Allergic stomatitis** | Sudden, no prodrome, itching, marked erythema |
| **Chickenpox** | Polymorphous rash over the entire body |

**Diagnosis:** oral lesions together with the skin lesions *(TOM p748)*."""),
        _sec("6. Management, Viva Pearls & Must-Draw", """### Care
The source gives no treatment for this disease; it lasts 3 to 7 days *(TOM p748)*.

### Pearls
* **Three places in the name are the diagnosis** *(TOM p748)*.
* **It is not foot and mouth disease of cattle** *(TOM p750)*."""),
    ], [
        _cmp("Hand, Foot and Mouth Disease versus Foot and Mouth Disease (TOM p748, p750)", "Feature|Hand, foot and mouth|Foot and mouth", "Host|Children|Cattle, sheep, hogs; rarely man", "Spread|Fecal-oral, saliva|Milk of infected animals", "Healing|3 to 7 days|Within two weeks"),
    ], "A child's palm, sole and tongue, each with a few oval vesicles on a red base.", [
        "Main virus of HFMD?|Coxsackie A16 [TOM p748]",
        "Which B types cause it?|B2 and B5 [TOM p748]",
        "Age group?|6 months to 5 years [TOM p748]",
        "Skin sites?|Hands, feet, legs, arms and occasionally buttocks [TOM p748]",
        "Oral sites?|Hard palate, tongue and buccal mucosa [TOM p748]",
        "Commonest complaint?|Sore mouth with refusal to eat [TOM p748]",
        "Duration?|3 to 7 days [TOM p748]",
        "Extent compared with herpangina?|More extensive [TOM p748]",
        "Is the gingiva affected?|No [TOM p741]",
        "How is chickenpox separated?|Polymorphous rash on the entire body [TOM p749]",
        "How is herpetic stomatitis separated?|No hand or foot involvement [TOM p749]",
        "How is allergic stomatitis separated?|Sudden onset with itching and no prodrome [TOM p749]"]),

    _topic("lymphonodular_pharyngitis", "Acute Lymphonodular Pharyngitis", _SHORT, [
        "Coxsackie A10 (TOM p749).",
        "Children and young adults; 5 days incubation (TOM p749).",
        "Yellow-white solid papules, 3 to 6 mm, with a narrow red zone (TOM p749).",
        "Never become vesicles or ulcers (TOM p749).",
        "Self-limiting in one to two weeks (TOM p749)."
    ], "A high fever with solid yellow papules on the uvula that never break: lymphonodular pharyngitis (TOM p749).", [
        _lq([("L", "Not usually set as a long essay."),
             ("S", "(a) Acute lymphonodular pharyngitis."),
             ("B", "(1) Virus; (2) Difference from herpangina; (3) Temperature in the disease.")]),
        _sec("2. Etiology", """### Virus *(TOM p749)*
**Coxsackie A10.** Described as the same as herpangina, but its yellow-white nodules do **not progress to vesicles or ulcers**."""),
        _sec("3. Clinical Features", """### Course *(TOM p749)*
* **Age:** children and young adults, sometimes older adults.
* **Incubation:** 5 days. **Course:** 4 to 14 days; oral lesions clear in **6 to 10 days**.
* **Symptoms:** sore throat, temperature of **41 C**, mild headache, anorexia."""),
        _sec("4. Oral Lesions", """### Site and Look *(TOM p749)*
* **Uvula, soft palate, anterior pillars, posterior oropharynx.**
* Raised, discrete, whitish to yellowish **solid papules, 3 to 6 mm**, with a narrow well-defined zone of erythema.
* **Non-vascular, non-ulcerated, tender, superficial, bilateral.**"""),
        _sec("5. Management", """### Care *(TOM p749)*
Self-limiting in **one to two weeks**. Antipyretic, topical anesthetic, and proper hydration because swallowing is difficult."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Solid papule, not a vesicle** *(TOM p749)*."""),
    ], [
        _cmp("Lymphonodular Pharyngitis versus Herpangina (TOM p748-749)", "Feature|Lymphonodular pharyngitis|Herpangina", "Virus|A10|A4 mostly", "Lesion|Solid papule 3 to 6 mm|Vesicle, then 1 to 2 mm ulcer", "Ulcer|Never|Always", "Healing|6 to 10 days locally|1 week"),
    ], "Uvula and soft palate with firm yellow-white papules ringed in red, and beside it a section through a papule filled with cells instead of fluid.", [
        "Virus of acute lymphonodular pharyngitis?|Coxsackie A10 [TOM p749]",
        "Age group?|Children and young adults [TOM p749]",
        "Incubation period?|5 days [TOM p749]",
        "Size of the papules?|3 to 6 mm [TOM p749]",
        "Color of the papules?|Whitish to yellowish [TOM p749]",
        "Do they ulcerate?|No [TOM p749]",
        "Sites?|Uvula, soft palate, anterior pillars and posterior oropharynx [TOM p749]",
        "Temperature reached?|41 C [TOM p749]",
        "When do oral lesions resolve?|Within 6 to 10 days [TOM p749]",
        "Is the lesion bilateral?|Yes, and tender and superficial [TOM p749]",
        "Treatment?|Antipyretic, topical anesthetic and hydration [TOM p749]",
        "When does the disease regress?|Within one to two weeks [TOM p749]"]),

    _topic("cytomegalovirus", "Cytomegalovirus Infection", _LONG, [
        "HHV-5, double-stranded DNA; about 60 percent seropositive without symptoms (TOM p749).",
        "Latent in salivary gland cells, endothelium, macrophages and lymphocytes (TOM p749).",
        "AIDS: chorioretinitis with blindness, colitis, oral ulcers (TOM p749).",
        "Mouth: sialadenitis, xerostomia, deep penetrating ulcers, gingival hyperplasia (TOM p749-750).",
        "Owl's eye inclusions; intravenous ganciclovir heals ulcers (TOM p750)."
    ], "A deep, solitary, stubborn ulcer in a patient with AIDS needs a biopsy. Owl's eye cells will name it (TOM p749-750).", [
        _lq([("L", "Describe cytomegalovirus infection and its oral manifestations."),
             ("S", "(a) Oral lesions of cytomegalovirus; (b) Owl's eye appearance."),
             ("B", "(1) HHV-5; (2) Transmission of CMV; (3) CMV chorioretinitis; (4) Risk to dental staff.")]),
        _sec("2. The Virus and Its Spread", """### Facts *(TOM p749)*
* Double-stranded DNA; clinically expressed or latent.
* **60 percent** of people are seropositive but asymptomatic.
* **Latent in** salivary gland cells, endothelium, macrophages and lymphocytes.

### Transmission *(TOM p749)*
* **In utero** through the placenta; during delivery; **breastfeeding**.
* **Sexual** and other exchange of body fluids such as saliva.
* **Blood transfusion and organ transplantation.**"""),
        _sec("3. Clinical Features", """### By Group *(TOM p749)*

| Group | Features |
| :--- | :--- |
| **Neonate** | Hepatosplenomegaly, extramedullary cutaneous erythropoiesis, thrombocytopenia, encephalitis with mental and motor retardation |
| **Adult** | Fever, malaise, myalgia, abnormal liver function, petechiae, pneumonia. TOM also lists microcephaly, cerebral calcification and hearing defect here |
| **AIDS** | **Chorioretinitis**, may blind; **colitis** with bloody diarrhea |"""),
        _sec("4. Oral Manifestations", """### Mouth *(TOM p749-750)*
* **Salivary glands:** acute sialadenitis of major and minor glands, also in the immunocompetent; painful gland; xerostomia.
* **Ulcers:** mostly in AIDS; **deep, penetrating**; lips, tongue, pharynx or any mucosal site.
* **Gingiva:** gingivitis and gingival hyperplasia.
* **Dental staff** may acquire CMV without barrier protection."""),
        _sec("5. Diagnosis", """### Histology *(TOM p750)*
**"Owl's eye"** cellular inclusions."""),
        _sec("6. Management", """### Care *(TOM p750)*
* **Prevention:** hyperimmune gammaglobulin (passive).
* **Drugs:** TOM says no specific antiviral is useful, then that foscarnet, ganciclovir and alpha-interferon may work in some, and that **intravenous ganciclovir resolves oral ulcers in most instances**."""),
        _sec("7. Viva Pearls & Must-Draw", """* **Eye, gut, gland, gum** *(TOM p749)*.
* **The salivary gland is a store of the virus** *(TOM p749)*."""),
    ], [
        _cmp("CMV Ulcer versus Recurrent Herpes in AIDS (TOM p741, p749-750)", "Feature|CMV|Herpes simplex", "Ulcer|Deep, penetrating|Slightly depressed, raised border", "Edge|No satellites described|Satellite vesicles or ulcers", "Histology|Owl's eye inclusions|Multinucleated giant cells", "Drug|Ganciclovir IV|Acyclovir"),
    ], "An owl's eye cell: a large cell with a dark round nuclear inclusion inside a clear halo, beside a tongue with one deep ulcer.", [
        "Number of cytomegalovirus in the herpes group?|HHV-5 [TOM p749]",
        "How many people are seropositive?|About 60 percent [TOM p749]",
        "Where does CMV stay latent?|Salivary gland cells, endothelium, macrophages and lymphocytes [TOM p749]",
        "Name four routes of spread.|Placenta, breastfeeding, sexual contact and blood transfusion [TOM p749]",
        "Eye lesion in AIDS?|CMV chorioretinitis, which may blind [TOM p749]",
        "Sign of CMV colitis?|Bloody diarrhea [TOM p749]",
        "Salivary effect?|Painful acute sialadenitis with xerostomia [TOM p749]",
        "Nature of the oral ulcer?|Deep and penetrating [TOM p750]",
        "Gingival effect?|Gingivitis and hyperplasia [TOM p749]",
        "Histologic hallmark?|Owl's eye inclusions [TOM p750]",
        "Which drug resolves oral ulcers?|Intravenous ganciclovir [TOM p750]",
        "Passive prevention?|Hyperimmune gammaglobulin [TOM p750]",
        "Risk to the dentist?|Infection when barrier protection is not used [TOM p749]"]),

    _topic("foot_and_mouth", "Foot and Mouth Disease", _SHORT, [
        "Aphthous fever, hoof and mouth disease, epizootic stomatitis (TOM p750).",
        "Hogs, sheep and cattle; rarely man, usually through milk (TOM p750).",
        "Picornavirus group (TOM p737).",
        "Fever, vomiting, vesicles on palms and soles, oral ulcers (TOM p750).",
        "Heals within two weeks (TOM p750)."
    ], "Ask about cattle and raw milk when an adult has vesicles of the mouth, palms and soles (TOM p750).", [
        _lq([("L", "Not usually set as a long essay."),
             ("S", "(a) Foot and mouth disease."),
             ("B", "(1) Aphthous fever; (2) How man is infected; (3) Oral sites.")],
            [("Foot and mouth disease", "It is a viral infection which rarely affects man, but does affect hogs, sheep as well as cattle.", "TOM p750")]),
        _sec("2. Cause and Spread", """### Facts *(TOM p737, p750)*
* Also **aphthous fever, hoof and mouth disease, epizootic stomatitis**.
* Listed under **picornavirus**.
* From infected animals, usually through their **milk**."""),
        _sec("3. Clinical Features", """### General *(TOM p750)*
Fever, nausea, vomiting, malaise. Vesicles on the skin, in some cases on the **palms and soles**."""),
        _sec("4. Oral Manifestations", """### Mouth *(TOM p750)*
* Any site; mostly **lips, tongue, palate and oropharynx**.
* Small vesicles rupture rapidly to ulcers.
* Heal within **two weeks**."""),
        _sec("5. Differential Diagnosis and Management", """### Compare *(TOM p748, p750)*
**Hand, foot and mouth disease** is a coxsackie disease of small children and is not caught from animals.

### Care
The source gives no treatment."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Animal disease, human accident** *(TOM p750)*."""),
    ], [
        _cmp("Foot and Mouth Disease versus Herpangina (TOM p748, p750)", "Feature|Foot and mouth|Herpangina", "Source|Infected animals, milk|Fecal-oral, saliva", "Skin|Palms and soles|None", "Site|Lips, tongue, palate, oropharynx|Soft palate, fauces", "Healing|Within two weeks|1 week"),
    ], "A cow with an arrow to a glass of milk and to a person with vesicles on lips, tongue and palms.", [
        "Other names for foot and mouth disease?|Aphthous fever, hoof and mouth disease and epizootic stomatitis [TOM p750]",
        "Which animals are affected?|Hogs, sheep and cattle [TOM p750]",
        "How is man usually infected?|Through milk from infected animals [TOM p750]",
        "Is it common in man?|No, it is rare [TOM p750]",
        "Virus family?|Picornavirus [TOM p737]",
        "General symptoms?|Fever, nausea, vomiting and malaise [TOM p750]",
        "Skin sites?|Palms and soles in some cases [TOM p750]",
        "Oral sites?|Lips, tongue, palate and oropharynx [TOM p750]",
        "How does the oral lesion begin?|As small vesicles that rupture rapidly [TOM p750]",
        "Healing time?|Within two weeks [TOM p750]",
        "Which childhood disease has a similar name?|Hand, foot and mouth disease [TOM p748]",
        "Cause of that childhood disease?|Coxsackievirus, mainly A16 [TOM p748]"]),

    _topic("condyloma_acuminatum", "Condyloma Acuminatum (Venereal Wart)", _SHORT, [
        "Human papillomavirus; incubation 1 to 3 months after sexual contact (TOM p750).",
        "Pink fleshy papillomatous clusters in warm moist sites (TOM p750).",
        "Mouth: gingiva, cheek, lip, hard palate, tongue, floor; may exceed 1 cm (TOM p750).",
        "Cauliflower surface separates it from focal epithelial hyperplasia (TOM p750).",
        "Excision, cryosurgery, CO2 laser, podophyllin, interferon (TOM p750)."
    ], "Condyloma acuminatum is a viral wart; condyloma latum is flat secondary syphilis. Do not mix the two names (TOM p716, p750).", [
        _lq([("L", "Not usually set as a long essay."),
             ("S", "(a) Condyloma acuminatum; (b) Management of oral venereal warts."),
             ("B", "(1) Juvenile onset respiratory papillomatosis; (2) Virus of condyloma acuminatum; (3) Condyloma acuminatum versus latum.")]),
        _sec("2. Etiology", """### Virus and Spread *(TOM p750)*
* Also **genital wart, venereal wart, verruca acuminata**.
* **Human papillomavirus (HPV).**
* Mother to infant at birth: **juvenile onset respiratory papillomatosis**."""),
        _sec("3. Clinical Features", """### Genital *(TOM p750)*
* **Incubation:** 1 to 3 months from contact.
* **Sites:** external genitals, perianal mucosa and skin, vaginal and anal canals; warm and moist places favor growth.
* **Look:** pink, fleshy, papillomatous; proliferate and coalesce rapidly into clusters."""),
        _sec("4. Oral Manifestations", """### Mouth *(TOM p750)*
* Gingiva, cheek, lip, hard palate, tongue and floor of the mouth.
* Small keratotic warts, alone or in clusters. May be over **1 cm**.
* **Sharply delineated, sessile or pedunculated.**"""),
        _sec("5. Diagnosis and Differential Diagnosis", """### Diagnosis *(TOM p750)*
* Pink growth with a **history of oral sex**.
* Viral DNA by hybridization, restriction endonuclease analysis and **PCR**.

### Differential Diagnosis *(TOM p750)*
**Focal epithelial hyperplasia:** fine granular surface and plaque-like shape. **Condyloma:** cauliflower appearance."""),
        _sec("6. Management, Viva Pearls & Must-Draw", """### Treatment *(TOM p750)*
* **Surgical:** excision, electrosurgery, cryosurgery, CO2 laser.
* **Chemical:** podophyllin, cantharidin, 5-fluorouracil.
* **Immunomodulator:** interferon.

### Pearls
* **Cauliflower: condyloma. Plaque: focal epithelial hyperplasia** *(TOM p750)*."""),
    ], [
        _cmp("Condyloma Acuminatum versus Condyloma Latum (TOM p716, p750)", "Feature|Acuminatum|Latum", "Cause|HPV|Treponema pallidum, secondary syphilis", "Surface|Papillary, cauliflower|Flat, moist, silver gray", "Treatment|Excision, laser, podophyllin|Penicillin"),
        _cmp("Condyloma Acuminatum versus Verruca Vulgaris (TOM p750)", "Feature|Condyloma|Verruca", "Spread|Sexual contact|Autoinoculation", "Color|Pink, fleshy|Oral lesions usually white", "Site|Genital, mouth|Hand, lip, anterior tongue"),
    ], "A gingiva with a clustered pink cauliflower growth on a short stalk, beside a flat plaque of focal epithelial hyperplasia.", [
        "Cause of condyloma acuminatum?|Human papillomavirus [TOM p750]",
        "Other names?|Genital wart, venereal wart and verruca acuminata [TOM p750]",
        "Incubation period?|1 to 3 months [TOM p750]",
        "What may the newborn develop?|Juvenile onset respiratory papillomatosis [TOM p750]",
        "Describe the lesion.|Pink fleshy papillomatous growth that coalesces into clusters [TOM p750]",
        "Oral sites?|Gingiva, cheek, lip, hard palate, tongue and floor of mouth [TOM p750]",
        "Is the base sessile or pedunculated?|Either [TOM p750]",
        "How is focal epithelial hyperplasia separated?|Fine granular surface and plaque-like shape [TOM p750]",
        "Laboratory confirmation?|Viral DNA by hybridization or PCR [TOM p750]",
        "Name three surgical treatments.|Excision, cryosurgery and CO2 laser [TOM p750]",
        "Name three chemical agents.|Podophyllin, cantharidin and 5-fluorouracil [TOM p750]",
        "Which immunomodulator is used?|Interferon [TOM p750]"]),

    _topic("verruca_vulgaris", "Verruca Vulgaris (Common Wart)", _SHORT, [
        "HPV types 2, 4, 6 and 40; autoinoculation (TOM p750).",
        "Children; skin of the hand; vermilion, labial mucosa, anterior tongue (TOM p750).",
        "Papillary nodule, rough and pebbly; oral lesions usually white (TOM p750).",
        "Cutaneous horn from extreme keratin (TOM p750).",
        "Liquid nitrogen; excision for oral lesions (TOM p751)."
    ], "Look at the child's fingers when you see a white wart on the lip. The hand carried the virus to the mouth (TOM p750).", [
        _lq([("L", "Not usually set as a long essay."),
             ("S", "(a) Verruca vulgaris."),
             ("B", "(1) HPV types of the common wart; (2) Cutaneous horn; (3) Action of cryotherapy.")],
            [("Keratin horn or cutaneous horn", "In some cases, extreme accumulation of keratin will result in hard surface projection. This is called as cutaneous horn or keratin horn.", "TOM p750")]),
        _sec("2. Etiology", """### Virus *(TOM p750)*
**HPV types 2, 4, 6 and 40.** Spreads by **autoinoculation** to other parts of the body and skin."""),
        _sec("3. Clinical Features", """### Features *(TOM p750)*
* **Age:** children; some in middle age.
* **Site:** skin of the hand. In the mouth: **vermilion border, labial mucosa, anterior tongue**.
* **Look:** papule or nodule with papillary projections; **rough, pebbly**; pedunculated or sessile.
* **Color:** skin lesions pink, yellow or white; oral lesions usually **white**.
* **Cutaneous horn:** a hard projection of keratin."""),
        _sec("4. Diagnosis", """### Histology *(TOM p750)*
Hyperkeratotic stratified squamous epithelium in **finger-like projections**, with a **cupping effect**."""),
        _sec("5. Management", """### Treatment *(TOM p751)*
* **Liquid nitrogen cryotherapy**, the treatment of choice: a **subepithelial blister** lifts the infected epithelium, which sloughs.
* **Surgical excision** for oral lesions.
* **Keratinolytic agents**, topical."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Cupping: the rete ridges at the edge bend toward the center** (explanation is an extra; "cupping effect" is *TOM p750*)."""),
    ], [
        _cmp("Verruca Vulgaris versus Molluscum Contagiosum (TOM p750-751)", "Feature|Verruca|Molluscum", "Virus|HPV 2, 4, 6, 40|Pox group", "Surface|Rough, papillary|Smooth nodule, depressed center", "Histology|Finger-like keratin, cupping|Molluscum bodies", "First treatment|Cryotherapy|Curettage with cautery"),
    ], "A wart in section with keratinized finger-like projections and rete ridges bending inward, beside a hand and a lip each with a wart.", [
        "Cause of verruca vulgaris?|HPV types 2, 4, 6 and 40 [TOM p750]",
        "How does it spread?|By autoinoculation [TOM p750]",
        "Common age?|Children [TOM p750]",
        "Commonest site?|Skin of the hand [TOM p750]",
        "Oral sites?|Vermilion border, labial mucosa and anterior tongue [TOM p750]",
        "Color of oral lesions?|Usually white [TOM p750]",
        "Surface?|Rough and pebbly [TOM p750]",
        "What is a cutaneous horn?|A hard projection from extreme accumulation of keratin [TOM p750]",
        "Histology?|Finger-like hyperkeratotic epithelium with cupping [TOM p750]",
        "Treatment of choice?|Liquid nitrogen cryotherapy [TOM p751]",
        "How does cryotherapy work?|A subepithelial blister lifts off the infected epithelium [TOM p751]",
        "Treatment of oral lesions?|Surgical excision [TOM p751]"]),

    _topic("molluscum_contagiosum", "Molluscum Contagiosum", _SHORT, [
        "Pox group virus; intimate skin and sexual contact (TOM p751).",
        "Incubation 14 to 50 days; children and young adults (TOM p751).",
        "Hemispherical 5 mm nodules with depressed keratinized centers (TOM p751).",
        "Henderson-Paterson bodies about 25 microns (TOM p751).",
        "Self-limiting in 1 to 2 months; curettage or caustics (TOM p751)."
    ], "A small dome with a dimple is molluscum; the dimple is what you point to (TOM p751).", [
        _lq([("L", "Not usually set as a long essay."),
             ("S", "(a) Molluscum contagiosum."),
             ("B", "(1) Molluscum bodies; (2) Incubation period; (3) Topical agents used.")]),
        _sec("2. Etiology", """### Virus and Spread *(TOM p751)*
* **Pox group.** Intimate skin contact; marked rise with the onset of sexual activity.
* Poverty, overcrowding and poor hygiene."""),
        _sec("3. Clinical Features", """### Features *(TOM p751)*
* **Incubation:** 14 to 50 days. **Age:** children and young adults.
* **Site:** inner thigh, lower abdomen, external genitals; some on **lips, tongue, buccal mucosa**.
* **Look:** single or multiple discrete nodules or papules with **depressed centers**, sometimes keratinized; normal or pink; surrounded by erythema.
* **Shape and size:** hemisphere, about **5 mm**. May number **100**.
* **Healing:** by itself in **1 to 2 months**."""),
        _sec("4. Diagnosis", """### Biopsy *(TOM p751)*
Large **eosinophilic intracytoplasmic** inclusions: **Henderson-Paterson inclusions or molluscum bodies**, about **25 microns**."""),
        _sec("5. Management", """### Treatment *(TOM p751)*
* **Surgical:** curettage then local cautery; cryotherapy.
* **Topical:** caustic acid; phenol, TCA, podophyllin, cantharidin."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Herpes inclusions are in the nucleus, molluscum bodies in the cytoplasm** *(TOM p741, p751)*."""),
    ], [
        _cmp("Inclusion Bodies in This Chapter (TOM p741-742, p750-751)", "Disease|Name|Place", "Herpes simplex|Lipschutz bodies|Nucleus", "Cytomegalovirus|Owl's eye|Cellular inclusion", "Molluscum contagiosum|Henderson-Paterson bodies|Cytoplasm"),
    ], "A dome shaped nodule in section with a central pit and lobules packed with round pink molluscum bodies.", [
        "Virus of molluscum contagiosum?|Molluscum contagiosum virus of the pox group [TOM p751]",
        "Incubation period?|14 to 50 days [TOM p751]",
        "Typical shape?|Hemispherical nodule with a depressed center [TOM p751]",
        "Usual size?|About 5 mm [TOM p751]",
        "Common sites?|Inner thigh, lower abdomen and external genitals [TOM p751]",
        "Oral sites?|Lips, tongue and buccal mucosa [TOM p751]",
        "How many lesions may occur?|Up to about 100 [TOM p751]",
        "Name the inclusion body.|Henderson-Paterson inclusion or molluscum body [TOM p751]",
        "Where in the cell is it?|In the cytoplasm [TOM p751]",
        "Size of the molluscum body?|About 25 microns [TOM p751]",
        "Natural course?|Regresses within 1 to 2 months [TOM p751]",
        "Surgical treatment?|Curettage followed by local cautery, or cryotherapy [TOM p751]"]),

    _topic("infectious_mononucleosis", "Epstein-Barr Virus and Infectious Mononucleosis", _LONG, [
        "EBV infects B-lymphocytes; saliva and deep kissing (TOM p751).",
        "Mononucleosis, Burkitt's lymphoma, B cell lymphoma, nasopharyngeal carcinoma, hairy leukoplakia (TOM p751).",
        "Fever 101 to 103 F, fatigue, posterior cervical nodes, large tonsils with cheesy yellow exudate (TOM p751-752).",
        "Palatal petechiae, ulcerative gingivitis, gingival bleeding (TOM p752).",
        "Paul Bunnell and monospot positive; no sport, for fear of splenic rupture (TOM p752)."
    ], "Young adult, sore throat, posterior cervical nodes and petechiae on the soft palate: test for mononucleosis, and forbid contact sport (TOM p752).", [
        _lq([("L", "Describe the clinical features, oral manifestations, diagnosis and management of infectious mononucleosis."),
             ("S", "(a) Epstein-Barr infection (TB); (b) Oral signs of infectious mononucleosis; (c) Paul Bunnell test."),
             ("B", "(1) Kissing disease; (2) Diseases caused by EBV; (3) Splenic rupture; (4) Chronic fatigue syndrome.")],
            [("Infectious mononucleosis", "It is a benign acute infectious disease caused due to the Epstein-Barr virus, a herpes virus which infects the B-lymphocytes.", "TOM p751")], _BOOK),
        _sec("2. Epstein-Barr Virus", """### Spread *(TOM p751)*
Antibodies rise in adolescence and early adulthood as **saliva** is exchanged. May be blood borne.

### Diseases *(TOM p751)*

| Disease | Where it is described in the book |
| :--- | :--- |
| **Infectious mononucleosis** | This chapter, and Chapter 34 |
| **Anaplastic nasopharyngeal carcinoma** | Named here |
| **Burkitt's lymphoma, B cell lymphoma** | Chapter 34, Blood Disorders |
| **Hairy leukoplakia** | Chapter 32, AIDS |"""),
        _sec("3. Infectious Mononucleosis: Clinical Features", """### General *(TOM p751-752)*
* Also **glandular fever, mono, kissing disease**. The virus is in oropharyngeal secretions and saliva in the active phase.
* **Incubation:** 10 to 40 days.
* **Age:** adolescents and young adults in one line; "4 to 15" age groups in another (both as printed).
* **Symptoms:** sore throat, fever of **101 to 103 F**, extreme fatigue; sometimes headache, photophobia, nausea, vomiting, diarrhea, **morbilliform rash**.
* **Signs:** large palatine tonsils with **cheesy yellow exudate**; splenomegaly, hepatomegaly.
* **Nodes:** superficial, mainly **posterior cervical**; slightly tender.
* **Blood:** raised white cell count.
* **Chronic fatigue syndrome:** a disputed link: fatigue, fever, pharyngitis, myalgia, headache, arthralgia, paresthesia, depression, cognitive defect.

### Complications *(TOM p752)*
Airway obstruction, **splenic rupture**, progressive neurological involvement, hemolytic anemia."""),
        _sec("4. Oral Manifestations", """### Mouth *(TOM p752)*
* **Petechiae** of the soft palate, transient. Labial and buccal mucosa too.
* **Tonsils:** the most prominent sign; large, inflamed, often under a **white or grayish pseudomembrane**; painful swallowing.
* **Ulcerative gingivitis, periodontitis, stomatitis**, lasting **3 to 11 days**.
* **Bleeding:** one-third of patients with a hemorrhagic tendency bleed from the oronasopharynx, including the gingiva."""),
        _sec("5. Diagnosis", """### Tests *(TOM p752)*
* Morbilliform rash, large tonsils and fever.
* **Paul Bunnell test** and **monospot test** positive. TOM describes the Paul Bunnell test as one for EBV antibody.

### Compare *(TOM p721, p730)*
* **Streptococcal tonsillitis:** yellowish exudate and petechiae too, without the large spleen.
* **Diphtheria:** membrane bleeds on removal; bull neck."""),
        _sec("6. Management", """### Care *(TOM p752)*
* **Symptomatic:** topical anesthetic for ulcers; hydrogen peroxide rinses for fusospirochetal gingivitis; antipyretic and anti-inflammatory drugs.
* **Antivirals:** ganciclovir and alpha-interferon stop EBV replication in vitro; alpha-interferon also lowers replication and shedding in organ transplant patients.
* **Corticosteroids** only for airway obstruction, progressive neurological involvement or hemolytic anemia.
* **Avoid sports:** splenic rupture."""),
        _sec("7. Viva Pearls & Must-Draw", """* **EBV: B cells, Burkitt's, Bunnell** *(TOM p751-752)*.
* **Steroids are the exception, not the rule** *(TOM p752)*."""),
    ], [
        _cmp("Infectious Mononucleosis versus Streptococcal Tonsillitis (TOM p721, p751-752)", "Feature|Mononucleosis|Streptococcal", "Cause|Epstein-Barr virus|Beta-hemolytic streptococci", "Nodes|Posterior cervical|Cervical", "Spleen|May be enlarged|Not described", "Test|Paul Bunnell, monospot|Clinical", "Main care|Symptomatic|Penicillin"),
    ], "A body outline with tonsils, posterior cervical nodes, liver and spleen shaded, and an open mouth with petechiae on the soft palate.", [
        "Which virus causes infectious mononucleosis?|Epstein-Barr virus, HHV 4 [TOM p751]",
        "Which cells does EBV infect?|B-lymphocytes [TOM p751]",
        "Why is it called kissing disease?|It is thought to spread by deep kissing through saliva [TOM p751]",
        "Name four other EBV diseases.|Nasopharyngeal carcinoma, Burkitt's lymphoma, B cell lymphoma and hairy leukoplakia [TOM p751]",
        "Incubation period?|10 to 40 days [TOM p751]",
        "Range of fever?|101 to 103 F [TOM p751]",
        "Which nodes enlarge most?|Posterior cervical [TOM p752]",
        "Exudate on the tonsils?|Cheesy and yellow, filling the crypts [TOM p752]",
        "Palatal sign?|Transient petechiae of the soft palate [TOM p752]",
        "How long do the ulcerative lesions last?|3 to 11 days [TOM p752]",
        "How often is there oronasopharyngeal bleeding?|In one-third of patients with a hemorrhagic tendency [TOM p752]",
        "Two laboratory tests?|Paul Bunnell and monospot [TOM p752]",
        "Why must sport be avoided?|Danger of splenic rupture [TOM p752]",
        "When are corticosteroids given?|Airway obstruction, neurological involvement or hemolytic anemia [TOM p752]",
        "Mouth rinse for the gingivitis?|Hydrogen peroxide [TOM p752]"]),

    _topic("smallpox", "Smallpox (Variola)", _SHORT, [
        "Variola, a pox virus (TOM p738, p752).",
        "Eradication certified by the WHO commission on December 9, 1979 (TOM p752).",
        "High fever, vomiting, headache; extremely ill, even comatose (TOM p752).",
        "Oral and pharyngeal ulcers after vesicles; non-specific (TOM p752).",
        "Monoform rash separates it from chickenpox (TOM p747)."
    ], "It is asked for one line: the first disease in history to be totally eliminated (TOM p752).", [
        _lq([("L", "Not set as a long essay now."),
             ("S", "(a) Smallpox and its eradication."),
             ("B", "(1) Date of eradication; (2) Oral lesions of smallpox; (3) Smallpox versus chickenpox.")]),
        _sec("2. Eradication", """### History *(TOM p752)*
On **December 9, 1979**, the WHO global commission for the certification of smallpox declared it eradicated throughout the world, the **first disease ever totally eliminated**."""),
        _sec("3. Clinical Features", """### General *(TOM p752)*
High fever, nausea, vomiting, chills and headache. The patient was extremely ill and could become comatose."""),
        _sec("4. Oral Manifestations", """### Mouth *(TOM p752)*
Ulceration of the oral mucosa and pharynx was common. Multiple vesicles ruptured to ulcers of **non-specific** nature."""),
        _sec("5. Differential Diagnosis and Prevention", """### Compare *(TOM p742, p747)*
**Smallpox:** high fever, **monoform** exanthema. **Chickenpox:** crops at different stages.

### Prevention *(TOM p752)*
Immunization is called essential in early life (a statement from the time of the disease)."""),
        _sec("6. Viva Pearls & Must-Draw", """* **All pocks of one age: smallpox** *(monoform, TOM p747)*."""),
    ], [
        _cmp("Pox Diseases Compared (TOM p738, p742, p751-752)", "Feature|Smallpox|Chickenpox|Molluscum", "Virus|Pox virus|Herpes virus 3|Pox virus", "Rash|Monoform|Polymorphous crops|Dimpled nodules", "Status|Eradicated|Common, vaccine|Self-limiting"),
    ], "Two arms side by side: smallpox with all lesions at the same stage, chickenpox with macule, vesicle and crust together.", [
        "Another name for smallpox?|Variola [TOM p752]",
        "Virus family?|Pox virus [TOM p738]",
        "When was eradication declared?|December 9, 1979 [TOM p752]",
        "Which body certified it?|The WHO global commission [TOM p752]",
        "Why is it historically special?|First disease totally eliminated from the planet [TOM p752]",
        "General symptoms?|High fever, nausea, vomiting, chills and headache [TOM p752]",
        "How ill was the patient?|Extremely ill, sometimes comatose [TOM p752]",
        "Oral lesions?|Vesicles that ruptured to non-specific ulcers [TOM p752]",
        "Other mucosal site?|Pharynx [TOM p752]",
        "Type of exanthema?|Monoform [TOM p747]",
        "How does chickenpox differ?|Lesions are in different stages at one time [TOM p742]",
        "How was it prevented?|By immunization in early life [TOM p752]"]),

    _topic("chikungunya", "Chikungunya", _SHORT, [
        "Alpha virus; Aedes aegypti, also Aedes albopictus (TOM p752).",
        "Described by Robinson and Lumbsden in 1955 after a 1952 outbreak (TOM p752).",
        "Fever 39 C for 2 days, rash, disabling joint pain (TOM p752).",
        "Mouth: lichenoid eruption, aphthous ulcers; freckle pigmentation of the face (TOM p753).",
        "No specific drug; analgesics only (TOM p753)."
    ], "Fever goes in two days but the joints stay painful for five to seven. Look then for aphthae and new facial freckles (TOM p752-753).", [
        _lq([("L", "Not usually set as a long essay."),
             ("S", "(a) Chikungunya and its oral manifestations."),
             ("B", "(1) Vector of chikungunya; (2) Skin signs; (3) Oral signs.")]),
        _sec("2. Cause and History", """### Virus and Vector *(TOM p752)*
* An **alpha virus**, closely related to **O'nyong'nyong** virus.
* ***Aedes aegypti*;** a mutation reported by the Pasteur Institute, Paris, lets ***Aedes albopictus*** (tiger mosquito) carry it.

### History *(TOM p752)*
* Described by **Marion Robinson and W.H.R. Lumbsden in 1955**, after an outbreak on the **Makonde Plateau in 1952**, on the border between Tanganyika and Mozambique.
* Not considered fatal, but **200 deaths** were associated with it on Reunion Island in 2005-2006, with an outbreak in southern India. Tamil Nadu had the most cases as of July 2006 (Madurai, Tirunelveli)."""),
        _sec("3. Clinical Features", """### General *(TOM p752-753)*
* **Fever** to **39 C**, for 2 days.
* **Rash:** petechial or maculopapular; limbs and trunk.
* **Joints:** arthralgia or arthritis of many joints, can be debilitating.
* Headache, conjunctival infection, slight photophobia.
* **Persistent:** joint pain, intense headache, insomnia and prostration for **5 to 7 days**.

### Skin *(TOM p753)*
Maculopapular rash, blotchy nasal erythema, lymphedema of acral areas, multiple ecchymoses, vesiculobullous lesions, sublingual hemorrhage, photo-urticaria and acral urticaria."""),
        _sec("4. Oral Manifestations", """### Mouth and Face *(TOM p753)*
**Lichenoid eruptions, aphthous ulcers,** and freckle pigmentation over the face."""),
        _sec("5. Management", """### Care *(TOM p753)*
No treatment is available. Analgesics for symptoms."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Joints, not fever, disable the patient** *(TOM p752)*."""),
    ], [
        _cmp("Chikungunya versus Measles (TOM p746-747, p752-753)", "Feature|Chikungunya|Measles", "Spread|Mosquito|Droplets", "Joints|Disabling pain|Not described", "Oral sign|Aphthae, lichenoid eruption|Koplik's spots", "Prevention|None stated|MMR vaccine"),
    ], "A mosquito, a body outline with knees, ankles, wrists and fingers marked as painful, and a lip with an aphthous ulcer.", [
        "Type of virus in chikungunya?|Alpha virus [TOM p752]",
        "Main vector?|Aedes aegypti [TOM p752]",
        "Second vector after mutation?|Aedes albopictus, the tiger mosquito [TOM p752]",
        "Related virus?|O'nyong'nyong virus [TOM p752]",
        "Who described it first?|Marion Robinson and W.H.R. Lumbsden in 1955 [TOM p752]",
        "Where was the 1952 outbreak?|The Makonde Plateau [TOM p752]",
        "How high is the fever?|Up to 39 C [TOM p752]",
        "How long does the fever last?|2 days [TOM p752]",
        "Disabling symptom?|Pain in multiple joints [TOM p752]",
        "How long do the persistent symptoms last?|About 5 to 7 days [TOM p753]",
        "Oral manifestations?|Lichenoid eruptions and aphthous ulcers [TOM p753]",
        "Facial pigmentation?|Freckle-like [TOM p753]",
        "Treatment?|Analgesics; no specific treatment [TOM p753]"]),
]
