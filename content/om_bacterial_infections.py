# -*- coding: utf-8 -*-
"""
TOM Reference Chapter 27 (Bacterial Infections, PDF p715-736). Oral medicine only: DMR has no partner chapter.
Every fact carries its PDF page. Misprints and places where the chapter disagrees with itself are kept and marked.

Topics
 1. Syphilis: Etiology, Classification, Diagnosis and Management
 2. Primary and Secondary Syphilis
 3. Tertiary Syphilis
 4. Radiographic Features of Syphilis
 5. Congenital Syphilis
 6. Non-venereal Treponematoses
 7. Gonorrhea
 8. Streptococcal Tonsillitis and Pharyngitis
 9. Leprosy: Pathogenesis, Types and Clinical Features
10. Leprosy: Facial and Oral Manifestations, Lepromin Test and Management
11. Tuberculosis: Etiology, Types, Classification and Clinical Features
12. Oral Tuberculosis
13. Actinomycosis
14. Noma
15. Scarlet Fever
16. Diphtheria
17. Cat Scratch Disease
18. Tularemia
19. Tetanus
20. Rhinoscleroma
21. Granuloma Inguinale
22. Lymphogranuloma Venereum
23. Myiasis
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
_BOOK = "### Likely Questions (The Textbook's Own Questions, TOM p736, Marked TB; Others Predicted)"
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
        "id": "om_m27_" + tid, "title": title, "badge": badge, "category": _CAT,
        "reading_time": f"{max(5, round(words / 90))} min read",
        "key_points": points, "clinical_pearl": pearl, "sections": sections,
        "comparisons": comparisons, "must_draw": must_draw, "viva_questions": _vq(*viva),
    }


_LONG, _SHORT = "15-Mark Essay Model", "Short Essay Model"

CHAPTERS = [
    _topic("syphilis_overview", "Syphilis: Etiology, Classification, Diagnosis and Management", _LONG, [
        "Lues: Treponema pallidum, sexual or maternal transmission (TOM p715, p719).",
        "Primary 3 to 90 days after exposure; secondary 4 to 10 weeks after the primary stage (TOM p715).",
        "Early syphilis: up to two years, infectious. Late syphilis: destructive, non-infectious (TOM p715).",
        "Dark field microscopy is not reliable for oral lesions: the normal flora has harmless treponemes (TOM p718).",
        "Benzathine penicillin 2.4 million units IM; VDRL followed to 24 months (TOM p718)."
    ], "A painless ulcer with rubbery, painless nodes in a sexually active patient is syphilis until serology says otherwise (TOM p716, p718).", [
        _lq([("L", "Discuss types, clinical features, oral manifestation and management of syphilis in detail (TB). Use this topic with the next four."),
             ("S", "(a) Classification of syphilis; (b) Laboratory diagnosis of syphilis; (c) Management and follow up of syphilis; (d) Syphilis in the HIV positive patient."),
             ("B", "(1) Quaternary syphilis; (2) Early versus late syphilis; (3) VDRL and RPR; (4) Why dark field microscopy fails in the mouth; (5) Latent phase.")],
            [("Quaternary syphilis", "The atypical malignant progression of tertiary neurosyphilis in immunocompromised HIV individuals is referred as quaternary syphilis", "TOM p715"),
             ("Latent phase", "This appears after secondary stage and in this stage, there are no signs and symptoms present. Serological test is positive in this stage", "TOM p715"),
             ("Early syphilis", "Primary syphilis, secondary syphilis and the early latent phase of the disease are grouped as early syphilis. Early syphilis may last up to two years and is infectious", "TOM p715"),
             ("Late syphilis", "Late syphilis is locally destructive and non-infectious.", "TOM p715")], _BOOK),
        _sec("2. Why Systemic Disease Shows in the Mouth", """### Introduction to the Chapter *(TOM p715)*
* **Disease** literally means "loss of ease".
* The oral cavity reflects systemic health **more often than other parts of the body**. Examination of the mouth and tongue was given great importance even in ancient time.
* Oral tissues are in direct continuity with the body, and are also linked by **blood, lymphatics and nerve pathways**.
* **Endocrinological, immunological and psychological** factors shape the balance between oral health and disease.
* The dentist is often the **first person to see the oral lesion**. Many systemic diseases have primary oral manifestations, so early diagnosis is the dentist's part in preventive medicine.

### Bacterial Infections in This Chapter
Syphilis; non-venereal treponematoses; gonorrhea; streptococcal tonsillitis and pharyngitis; leprosy; tuberculosis; actinomycosis; noma; scarlet fever; diphtheria; cat scratch disease; tularemia; tetanus; rhinoscleroma; granuloma inguinale; lymphogranuloma venereum; myiasis (listed here although it is caused by fly larvae)."""),
        _sec("3. Etiology", """### Cause and Spread *(TOM p715, p719)*
* **Organism:** *Treponema pallidum*. The disease is also called **lues**.
* **Sexual contact:** almost exclusively venereal.
* **Maternal transmission:** mother to fetus.
* **Drug users:** the incidence has risen with crack cocaine abuse and the barter of illegal drugs for sex.
* **Predisposing factors:** overcrowded living and primitive housing.

### Trend *(TOM p715)*
* Incidence fell after penicillin came in the **late 1940s**.
* A patient with **both *T. pallidum* and HIV** may show a **malignant form**, with slow development of the standard serological response.
* The **tertiary** manifestations cause considerable morbidity and mortality."""),
        _sec("4. Classification", """### Types *(TOM p715)*

| Type | Timing and character |
| :--- | :--- |
| **Primary** | 3 to 90 days after exposure |
| **Secondary** | 4 to 10 weeks after the primary stage |
| **Latent phase** | After the secondary stage; no signs or symptoms; serology **positive** |
| **Tertiary** | After the latent phase |
| **Quaternary** | Malignant progression of tertiary neurosyphilis in HIV |
| **Congenital** | Secondary to fetal infection |

### By Infectivity *(TOM p715)*
* **Early syphilis:** primary, secondary and early latent. Up to **two years**. **Infectious.**
* **Late syphilis:** late latent and tertiary. Locally destructive. **Non-infectious.**

### Syphilis With HIV *(TOM p717)*
* The natural history may change, with a **high risk of tertiary syphilis**.
* A syphilitic genital ulcer is a **portal of entry** for the virus."""),
        _sec("5. Diagnosis", """### Clinical *(TOM p718)*
Clinical features together with the history of a sexually active person.

### Laboratory *(TOM p718)*

| Test | Use | Limit |
| :--- | :--- | :--- |
| **Dark field microscopy** | Most useful to find the spirochete in primary, and occasionally secondary, syphilis | **Not reliable for oral lesions:** normal flora has non-pathogenic treponemes that look like *T. pallidum* |
| **Lesion biopsy, silver impregnation** | Useful when organisms are few, as in tertiary lesions; of considerable value for **oral lesions** | Needs tissue |
| **Treponemal antigen test** | **Confirms** the diagnosis | Not used to follow therapy |
| **Non-treponemal tests: VDRL and RPR** | Judge the **efficacy of therapy**; inexpensive, simple, rapid | Need an experienced laboratory to limit false positive and false negative results |"""),
        _sec("6. Management", """### Drugs *(TOM p718)*
* **Penicillin:** benzathine penicillin **2.4 million units IM**; aqueous crystalline penicillin.
* **Tetracycline hydrochloride:** 500 mg orally 4 times a day for 15 days.
* **Allergic to penicillin:** erythromycin 500 mg by mouth 4 times a day for 15 days.
* *T. pallidum* disappears from the infectious lesion **within 24 hours** of starting therapy.

### Follow Up *(TOM p718)*
Repeat the examination and the VDRL at **1, 3, 6, 9, 12, 18 and 24 months**. A negative VDRL at **24 months** means cured.

### Prevention *(TOM p718)*
* No dependable prophylaxis other than sexual abstinence with an infected partner.
* Prophylactic antibiotics are described as beneficial in pregnant women suspected of exposure.
* Antenatal and postnatal check up prevents congenital syphilis."""),
        _sec("7. Viva Pearls & Must-Draw", """* **Treponemal test confirms; VDRL and RPR follow treatment** *(TOM p718)*.
* **Latent syphilis is silent but seropositive** *(TOM p715)*.
* **Infectious for up to two years** *(TOM p715)*."""),
    ], [
        _cmp("Early versus Late Syphilis (TOM p715)", "Feature|Early|Late", "Stages|Primary, secondary, early latent|Late latent, tertiary", "Infectious|Yes|No", "Duration or effect|Up to two years|Locally destructive"),
        _cmp("Treponemal versus Non-treponemal Tests (TOM p718)", "Feature|Treponemal|Non-treponemal", "Examples|Treponemal antigen test|VDRL, RPR", "Main value|Confirms the diagnosis|Follows the response to therapy", "Practical point|Confirmatory|Cheap, simple and rapid; false results possible"),
    ], "A time line from exposure through primary, secondary, latent and tertiary syphilis, with days or weeks, infectivity and serology marked under it.", [
        "What is lues?|Another name for syphilis [TOM p715]",
        "Causative organism of syphilis?|Treponema pallidum [TOM p719]",
        "When does primary syphilis appear?|3 to 90 days after exposure [TOM p715]",
        "When does secondary syphilis appear?|4 to 10 weeks after the primary stage [TOM p715]",
        "What is the latent phase?|A phase after the secondary stage without signs or symptoms but with positive serology [TOM p715]",
        "Define quaternary syphilis.|Atypical malignant progression of tertiary neurosyphilis in immunocompromised HIV individuals [TOM p715]",
        "Which stages make up early syphilis?|Primary, secondary and early latent [TOM p715]",
        "How long may early syphilis last?|Up to two years [TOM p715]",
        "Is late syphilis infectious?|No, it is locally destructive and non-infectious [TOM p715]",
        "Why is dark field examination unreliable for oral lesions?|Normal oral flora has non-pathogenic treponemes that are hard to tell from T. pallidum [TOM p718]",
        "Which stain is used on a biopsy of a syphilitic lesion?|Silver impregnation [TOM p718]",
        "Name two non-treponemal tests.|VDRL and RPR [TOM p718]",
        "Which test group confirms syphilis?|Treponemal tests [TOM p718]",
        "Which test group follows treatment?|Non-treponemal tests [TOM p718]",
        "Dose of benzathine penicillin?|2.4 million units IM [TOM p718]",
        "Drug for a patient allergic to penicillin?|Erythromycin 500 mg 4 times a day for 15 days [TOM p718]",
        "How soon does T. pallidum leave the infectious lesion after treatment?|Within 24 hours [TOM p718]",
        "When is VDRL repeated?|At 1, 3, 6, 9, 12, 18 and 24 months [TOM p718]",
        "How does a syphilitic genital ulcer affect HIV risk?|It gives the virus a portal of entry [TOM p717]"]),

    _topic("syphilis_primary_secondary", "Primary and Secondary Syphilis", _LONG, [
        "Chancre: round, indurated, painless plaque with rolled raised edges, 5 mm to several centimeters (TOM p716).",
        "Oral chancre: copper colored border, reddish brown base, 0.5 to 2 cm, slightly painful (TOM p716).",
        "Heals by itself in 3 to 8 weeks with a small scar; lower lip is the usual lip site (TOM p716).",
        "Secondary: rash, mucus patches, snail track ulcers, split papule, condyloma latum (TOM p716).",
        "Lues maligna: explosive necrotic ulcers when immunity is compromised (TOM p716)."
    ], "The chancre is painless on the skin but slightly painful in the mouth, because the mouth infects it a second time (TOM p716).", [
        _lq([("L", "Describe the clinical features and oral manifestations of primary and secondary syphilis."),
             ("S", "(a) Chancre; (b) Mucus patches and snail track ulcers; (c) Split papule; (d) Condyloma latum."),
             ("B", "(1) Lues maligna; (2) Extraoral lip chancre; (3) Lymph nodes in primary and secondary syphilis; (4) Extragenital sites of chancre.")],
            [("Chancre", "It is slightly raised, ulcerated, non-tender, non-bleeding, firm plaque which is usually round, indurated and with rolled raised edges", "TOM p716"),
             ("Mucus patches", "Mucus patches are small, smooth, erythematous areas or superficial grayish erosions found on mucus membrane of vulva, penis, or in oral cavity, on palate and tonsils.", "TOM p716"),
             ("Split papule", "Split papule is a double papule which occurs at skin folds and angle of mouth", "TOM p716"),
             ("Lues maligna", "This is explosive and widespread form that occurs in compromised immune system. It is characterized by formation of necrotic ulceration", "TOM p716")]),
        _sec("2. Primary Syphilis: General Features", """### The Chancre *(TOM p716)*
* **Incubation:** at the site of inoculation, about 3 to 90 days later.
* **Genital sites:** penis in males; vulva or cervix in females.
* **Extragenital sites** are rising with orogenital sex and contact among infected homosexuals: **fingers, perianal region, nipples, lips, tonsils, tongue and palate**.
* **Appearance:** slightly raised, ulcerated, non-tender, non-bleeding, firm, round, indurated, with rolled raised edges.
* **Size:** 5 mm to several centimeters.
* **Symptoms:** painless unless superinfected. TOM says it disappears without therapy after **10 days**.
* **Nodes:** regional nodes firm, enlarged, **rubbery and non-tender**."""),
        _sec("3. Primary Syphilis: Oral Manifestations", """### Oral Chancre *(TOM p716)*
* **Rare;** at the site of entry: lips, oral mucosa, lateral surface of the tongue, soft palate, tonsillar and pharyngeal areas, gingiva.
* **Transmission:** kissing, sexual practice, or contact with objects such as the **mouthpiece of a musical instrument** or a medical or **dental instrument**.
* **Appearance:** narrow, **copper colored**, slightly raised border with a **reddish brown base** in the center.
* **Symptoms:** slightly painful from secondary infection; covered with a **grayish white film**.
* **Size:** 0.5 to 2 cm.
* **Signs:** may hold white sloughy material; some proliferate and look like a **pyogenic granuloma**.
* **Tonsils:** considerable edema and redness, with an ulcerated, eroded lesion.
* **Nodes:** regional lymphadenopathy.
* **Extraoral lip chancre:** brown, crusted, may be multiple. **Lower lip** more than upper.
* **Healing:** spontaneous in **3 to 8 weeks**, leaving small scars."""),
        _sec("4. Secondary Syphilis: General Features", """### Spread and Signs *(TOM p716)*
* Organisms spread through the **bloodstream**. Lesions appear 4 to 10 weeks after the primary lesion.
* **Symptoms:** fever, headache, anorexia, joint and muscle pain.
* **Nodes:** generalized, symmetrical, painless, discrete and non-adherent: **posterior cervical, suboccipital, supratrochlear and inguinal**.
* **Skin:** fine macular or papular rash, sometimes with **alopecia**. It clears fully, or leaves hypo- or hyperpigmentation.
* **Face:** **circinate lesions are characteristic**.
* **Condyloma latum:** grayish, moist, flat topped, extra large plaques that may join; on **moist mucocutaneous surfaces** such as vulva, anus, scrotum, thigh and axilla.
* **Lues maligna:** explosive, widespread, necrotic ulcers in a compromised immune system.
* **Latent phase:** follows if untreated."""),
        _sec("5. Secondary Syphilis: Oral Manifestations", """### Three Lesions *(TOM p716)*

| Lesion | Site | Look | Note |
| :--- | :--- | :--- | :--- |
| **Mucus patch** | Tongue, buccal mucosa, tonsils, pharynx, lips | Slightly raised grayish white lesion on an erythematous base, covered by a grayish white membrane | Mucosal analog of the skin rash; raw bleeding surface if rubbed; often painless, sometimes mild to moderately painful |
| **Snail track ulcer** | Same | Glistening mucus patches that have **joined together** | A favorite one-line answer |
| **Split papule** | Commissure of the lips | Raised papule with a **fissure** between its upper lip and lower lip parts: "split pea appearance" | **Highly infectious** |
| **Condyloma latum** | Mouth | Flat **silver gray wart-like** papule, sometimes ulcerated | Painless; regional nodes usually enlarged |"""),
        _sec("6. Differential Diagnosis and Workup", """### Oral Chancre: What Else? *(TOM p716, p721, p726)*
* **Pyogenic granuloma:** resembled by the proliferating chancre.
* **Tuberculous ulcer:** undermined, flabby border; tuberculin test positive.
* **Gonococcal lesion:** multiple, painful, gray white eroded spots.

### Investigations and Treatment
Serology, and biopsy with silver stain for oral lesions. Benzathine penicillin 2.4 million units IM *(TOM p718)*. See the overview topic for the full regimen."""),
        _sec("7. Viva Pearls & Must-Draw", """* **Chancre in primary; mucus patch, snail track and split papule in secondary; gumma in tertiary** *(TOM p716-717)*.
* **Regional nodes in primary, generalized nodes in secondary** *(TOM p716)*.
* **Dental instruments can carry the infection** *(TOM p716)*."""),
    ], [
        _cmp("Primary versus Secondary Syphilis (TOM p715-716)", "Feature|Primary|Secondary", "Onset|3 to 90 days after exposure|4 to 10 weeks after the primary lesion", "Main lesion|Chancre|Rash, mucus patch, split papule, condyloma latum", "Lymph nodes|Regional, rubbery|Generalized, discrete", "General symptoms|None described|Fever, headache, joint and muscle pain"),
        _cmp("Genital versus Oral Chancre (TOM p716)", "Feature|Genital or skin|Oral", "Pain|Painless|Slightly painful from secondary infection", "Size|5 mm to several centimeters|0.5 to 2 cm", "Surface|Firm ulcerated plaque|Grayish white film"),
    ], "A lower lip with a round chancre, raised copper colored border and reddish brown base; beside it a tongue with joined mucus patches and a split papule at the commissure.", [
        "What is the lesion of primary syphilis?|The chancre [TOM p716]",
        "Describe a chancre.|A slightly raised, ulcerated, non-tender, firm, round, indurated plaque with rolled raised edges [TOM p716]",
        "Size of an intraoral chancre?|0.5 to 2 cm [TOM p716]",
        "Why is an oral chancre slightly painful?|Because of secondary infection [TOM p716]",
        "Colors of an oral chancre?|Copper colored border with a reddish brown base [TOM p716]",
        "Which lip is more often affected by an extraoral chancre?|The lower lip [TOM p716]",
        "How long does an oral chancre take to heal?|3 to 8 weeks, leaving small scars [TOM p716]",
        "Which lesion can a proliferating chancre resemble?|Pyogenic granuloma [TOM p716]",
        "Lymph nodes in primary syphilis?|Regional, firm, rubbery and non-tender [TOM p716]",
        "How do organisms reach the skin in secondary syphilis?|Through the bloodstream [TOM p716]",
        "Characteristic facial lesion of secondary syphilis?|Circinate lesions [TOM p716]",
        "What are snail track ulcers?|Mucus patches that have joined together [TOM p716]",
        "What is a split papule?|A papule at the commissure with a fissure between its upper and lower parts [TOM p716]",
        "Is the split papule infectious?|Highly infectious [TOM p716]",
        "Describe oral condyloma latum.|A flat silver gray wart-like painless papule [TOM p716]",
        "What is lues maligna?|An explosive widespread necrotic form in a compromised immune system [TOM p716]",
        "Which nodes enlarge in secondary syphilis?|Posterior cervical, suboccipital, supratrochlear and inguinal [TOM p716]"]),

    _topic("syphilis_tertiary", "Tertiary Syphilis: Gumma, Neurosyphilis and Cardiovascular Syphilis", _LONG, [
        "One third gummatous, one third cardiovascular, one third neurosyphilis (TOM p717).",
        "Gumma: punched out ulcer, vertical walls, dull red granulomatous base; midline of the palate perforates (TOM p717).",
        "Tabes dorsalis: slapping gait, Romberg's sign, tabetic crises, Charcot's joint (TOM p717).",
        "General paresis: Argyll Robertson pupil reacts to accommodation, not to light (TOM p717).",
        "Tongue: luetic glossitis, tufted tongue and chronic superficial interstitial glossitis (TOM p717)."
    ], "A painless hole in the middle of the hard palate of an adult: think of gumma and ask for serology (TOM p717).", [
        _lq([("L", "Describe tertiary syphilis with its oral manifestations."),
             ("S", "(a) Gumma; (b) Tabes dorsalis; (c) Luetic glossitis; (d) Cardiovascular syphilis."),
             ("B", "(1) Argyll Robertson pupil; (2) Romberg's sign; (3) Charcot's joint; (4) Tabetic crises; (5) Tufted tongue.")],
            [("Gumma", "Gumma is due to a chronic destructive granulomatous process which occurs anywhere in the body. Gumma is the result of hypersensitivity reaction between hyperergic host and treponema.", "TOM p717"),
             ("Tabes dorsalis", "Tabes dorsalis is the syphilitic involvement of dorsal column of spinal cord and dorsal root ganglion.", "TOM p717"),
             ("General paresis", "General paresis is syphilitic involvement of cerebral tissue", "TOM p717"),
             ("Positive Romberg's sign", "Person is unable to stand erect, unaided with his eyes closed", "TOM p717"),
             ("Argyll Robertson pupil", "Pupils that react to accommodation but not to light", "TOM p717")]),
        _sec("2. Onset and Forms", """### Timing *(TOM p716-717)*
Any time from the **third year** to the end of the patient's life.

### Forms *(TOM p717)*

| Form | Share | Main result |
| :--- | :--- | :--- |
| **Benign or gummatous** | One third | Gumma |
| **Cardiovascular** | One third | Aorta and aortic valve |
| **Neurosyphilis** | One third | General paresis and tabes dorsalis |

TOM also states that cardiovascular syphilis occurs in **10 percent** of late syphilis cases. Both figures are kept as printed."""),
        _sec("3. Gumma", """### Features *(TOM p717)*
* **Nature:** chronic destructive granuloma, from **hypersensitivity** between a hyperergic host and the treponeme.
* **Types:** central and cortical (named in bone).
* **Look:** localized nodular lesion that ulcerates: **punched out ulcer, vertical walls, dull red granulomatous base**.
* **Skin:** heals slowly and leaves **tissue paper-like scars**.
* **Brain:** a single cerebral gumma may mimic a brain tumor."""),
        _sec("4. Neurosyphilis", """### Mechanism *(TOM p717)*
Small vessels, including the **vasa vasorum** of the aorta and other large vessels, are obliterated.

### Tabes Dorsalis *(TOM p717)*
* Dorsal column of the spinal cord and dorsal root ganglion.
* Loss of positional sense in the legs: **slapping step**.
* Burning, pricking, paresthesia or anesthesia of the extremities.
* **Romberg's sign positive.**
* **Tabetic crises:** short, shooting, knife-like abdominal pains from the dorsal root ganglion.
* **Charcot's joint:** deep perforating ulcers and **painless destruction of larger joints**.

### General Paresis *(TOM p717)*
* Cerebral tissue is involved.
* **Argyll Robertson pupil.**
* Irritability, fatigue, mental sluggishness, careless personal habits; unrealistic ideas of wealth or ability.
* Loss of fine coordination: unclear speech, clumsy hands.
* Spinal cord signs come late: paresthesia, burning and prickling."""),
        _sec("5. Cardiovascular Syphilis", """### Features *(TOM p717)*
* Affects the **aorta and aortic valve**.
* **80 percent of deaths** are due to it.
* Medial necrosis and loss of elastic tissue in large vessels lead to **dilatation and aneurysm**."""),
        _sec("6. Oral Manifestations", """### Gumma in the Mouth *(TOM p717)*
* **Sites:** palate, mandible and tongue most often.
* Starts as a **small, pale, raised nodule in the midline of the palate**, ulcerates and rapidly becomes necrotic.
* May **perforate the palatal vault**. Slough falls away and leaves a sharply marked, punched out defect.
* **Breathing and swallowing** may be difficult.

### Tongue *(TOM p717)*

| Change | Description |
| :--- | :--- |
| **Upholstered or tufted tongue** | Many small healed gummata leave nodules or scars in the deeper tongue |
| **Luetic glossitis** | Complete atrophy of the papillary coating with a firm fibrous texture; from **endarteritis** and poor blood supply. Once thought precancerous; this is now disputed |
| **Chronic superficial interstitial glossitis** | Diffuse gumma: large, lobulated, irregular tongue |"""),
        _sec("7. Viva Pearls & Must-Draw", """* **Punched out with vertical walls: gumma. Undermined edge: tuberculosis** *(TOM p717, p726)*.
* **The pupil accommodates but does not react to light** *(TOM p717)*.
* **HIV raises the risk of tertiary disease** *(TOM p717)*.
* Radiographs of the gumma are in the next topic."""),
    ], [
        _cmp("Tabes Dorsalis versus General Paresis (TOM p717)", "Feature|Tabes dorsalis|General paresis", "Part involved|Dorsal column and dorsal root ganglion|Cerebral tissue", "Key sign|Romberg's sign, slapping gait|Argyll Robertson pupil", "Other|Tabetic crises, Charcot's joint|Mental change, unclear speech"),
        _cmp("Chancre versus Gumma (TOM p716-717)", "Feature|Chancre|Gumma", "Stage|Primary|Tertiary", "Edge|Rolled, raised|Punched out, vertical walls", "Healing|3 to 8 weeks, small scar|Destroys tissue; may perforate the palate"),
    ], "A palate seen from below with a round punched out perforation in the midline, beside a tufted tongue and a panel of the pupil that accommodates but ignores light.", [
        "Three forms of tertiary syphilis?|Gummatous, cardiovascular and neurosyphilis, one third each [TOM p717]",
        "From when can tertiary syphilis appear?|From the third year onward [TOM p716]",
        "What is a gumma?|A chronic destructive granulomatous lesion from hypersensitivity to the treponeme [TOM p717]",
        "Typical gummatous ulcer?|Punched out, with vertical walls and a dull red granulomatous base [TOM p717]",
        "Scars left by skin gummata?|Tissue paper-like scars [TOM p717]",
        "Common oral sites of gumma?|Palate, mandible and tongue [TOM p717]",
        "Where does a palatal gumma start?|In the midline, as a small pale raised nodule [TOM p717]",
        "What is tabes dorsalis?|Syphilis of the dorsal column of the spinal cord and dorsal root ganglion [TOM p717]",
        "What is Romberg's sign?|Inability to stand erect unaided with the eyes closed [TOM p717]",
        "What are tabetic crises?|Short, shooting, knife-like abdominal pains [TOM p717]",
        "What is Charcot's joint?|Painless destruction of a large joint in tabes dorsalis [TOM p717]",
        "Describe the Argyll Robertson pupil.|It reacts to accommodation but not to light [TOM p717]",
        "Which vessel is affected in cardiovascular syphilis?|The aorta, with the aortic valve [TOM p717]",
        "What share of deaths is due to cardiovascular syphilis?|80 percent [TOM p717]",
        "What is luetic glossitis?|Complete atrophy of the papillary coating with a firm fibrous tongue [TOM p717]",
        "Why are the papillae lost in luetic glossitis?|Endarteritis reduces the blood supply [TOM p717]",
        "What is chronic superficial interstitial glossitis?|A large, lobulated, irregular tongue from diffuse gumma [TOM p717]"]),

    _topic("syphilis_radiographic", "Radiographic Features of Syphilis", _SHORT, [
        "Bone is not involved in the primary stage; usually tertiary, sometimes secondary (TOM p717).",
        "Bone gumma of the jaws: maxilla more than mandible, center of the hard palate (TOM p717).",
        "Central gumma: ill-defined radiolucency merging with bone. Cortical gumma: sharp margins, open to the surface (TOM p717).",
        "Diffuse gummatous infiltration looks like untreated osteomyelitis (TOM p717).",
        "Syphilitic periostitis: layers of new bone parallel to the jaw; commonest sign of congenital syphilis (TOM p718)."
    ], "New bone laid down in layers parallel to the lower border, with a dark line between the layers, should raise congenital syphilis (TOM p718).", [
        _lq([("L", "Describe the radiographic features of syphilis of the jaws."),
             ("S", "(a) Central and cortical gumma; (b) Syphilitic periostitis; (c) Diffuse gummatous infiltration."),
             ("B", "(1) Network of lattice; (2) Syphilitic osteitis; (3) Stage of syphilis in which bone is involved.")]),
        _sec("2. When and Where", """### Stage *(TOM p717)*
* **Primary:** bones are not involved.
* **Tertiary:** the usual stage. **Secondary:** in some cases.

### Site of the Gumma *(TOM p717)*
* **Skull:** frontal, parietal and temporal bones are usual sites.
* **Jaws:** maxilla more than mandible, mostly the **central part of the hard palate**. It extends from a gumma of the palatal mucosa or the floor of the nose.
* Multiple gummas may invade the **coronoid process and medial pterygoid muscle**.
* The book's own summary box says bone gumma is "commonly seen in mandible" *(TOM p719)*. The text gives this only for diffuse infiltration."""),
        _sec("3. Three Gummatous Patterns", """### On the Film *(TOM p717)*

| Pattern | Margin | Picture |
| :--- | :--- | :--- |
| **Central gumma** | **Ill-defined**, merges with normal bone | One radiolucency, or several separated by normal looking bone. They fuse into **one dark shadow** as the palate perforates |
| **Cortical gumma** | **Sharply defined**, without rarefaction | Starts on the surface, destroys a wide area of cortex, then the cancellous bone. The defect is **open to the surface** |
| **Diffuse gummatous infiltration** | Islands with well-defined but grossly irregular borders | Vault of the skull near intramedullary gummata; **mandible more than maxilla**. Suppuration and sequestra **always present**. Looks like widespread **untreated osteomyelitis**. Island density varies from normal to rarefied |"""),
        _sec("4. Syphilitic Periostitis and Osteitis", """### Periostitis *(TOM p718)*
* **Most common manifestation of congenital syphilis;** also in the secondary stage of acquired syphilis. May develop very late.
* **Site:** mandible more often; the calvarium is another usual site.
* **Picture:** a single layer, or several layers, of new bone **more or less parallel to the margins of the jaw**. Limited or extensive.
* **Network of lattice:** rare. Loose trabeculae, "a gross caricature of a network of lattice". Often a **dark line** lies between the new bone and the jaw and between the layers.

### Osteitis *(TOM p718)*
Small superficial areas of rarefaction in the bone beneath."""),
        _sec("5. Differential Diagnosis", """### Compare *(TOM p717-718, p726)*
* **Untreated osteomyelitis:** same picture as diffuse gummatous infiltration. Serology decides.
* **Tuberculosis of bone:** scattered destruction separated by nearly normal bone; may also lay down periosteal bone."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Central: blurred. Cortical: sharp** *(TOM p717)*.
* **Periostitis points to congenital syphilis** *(TOM p718)*."""),
    ], [
        _cmp("Central versus Cortical Gumma (TOM p717)", "Feature|Central|Cortical", "Starts|Inside the bone|On the surface", "Margin|Ill-defined, merges with bone|Sharp, without rarefaction", "Later|Areas fuse into one dark shadow|Cancellous bone destroyed too"),
        _cmp("Diffuse Gummatous Infiltration versus Periostitis (TOM p717-718)", "Feature|Diffuse infiltration|Periostitis", "Bone|Destroyed, islands remain|New bone in layers", "Sequestra|Always present|Not described", "Stage|Tertiary|Congenital and secondary"),
    ], "Three mandible outlines: a blurred central radiolucency, a sharp saucer open to the surface, and layers of periosteal bone parallel to the lower border.", [
        "Is bone involved in primary syphilis?|No [TOM p717]",
        "In which stage is bone usually involved?|Tertiary, sometimes secondary [TOM p717]",
        "Usual skull bones with gumma?|Frontal, parietal and temporal [TOM p717]",
        "Which jaw is affected more by bone gumma?|The maxilla, mostly the central hard palate [TOM p717]",
        "Margin of a central gumma?|Ill-defined, merging with normal bone [TOM p717]",
        "Margin of a cortical gumma?|Sharply defined and without rarefaction [TOM p717]",
        "What does diffuse gummatous infiltration resemble?|Widespread osteomyelitis that has not been treated [TOM p717]",
        "What is always present in diffuse infiltration?|Suppuration and sequestration [TOM p717]",
        "Commonest manifestation of congenital syphilis in bone?|Syphilitic periostitis [TOM p718]",
        "Which jaw shows syphilitic periostitis more?|The mandible [TOM p718]",
        "How does the new bone lie in periostitis?|In one or more layers nearly parallel to the jaw margin [TOM p718]",
        "What is the network of lattice?|A rare loose trabecular pattern of new bone in syphilitic periostitis [TOM p718]",
        "What lies between the layers of new bone?|Often a dark line [TOM p718]",
        "What is syphilitic osteitis?|Small superficial areas of rarefaction in the underlying bone [TOM p718]"]),

    _topic("syphilis_congenital", "Congenital Syphilis", _LONG, [
        "Spirochetes cross the placenta from mother to fetus (TOM p718).",
        "Hutchinson's triad: hypoplasia of incisors and first molars, eighth nerve deafness, interstitial keratitis (TOM p718).",
        "Screwdriver incisors with a notch; mulberry or Moon's molars (TOM p718).",
        "Rhagades: linear scars around the mouth and anus, from the 3rd to 7th week after birth (TOM p718).",
        "Saber shins, saddle nose, frontal bossing, Higoumenakis's sign (TOM p718)."
    ], "Notched, barrel-tapered incisors with a deaf child: complete the triad by looking at the cornea (TOM p718).", [
        _lq([("L", "Describe the clinical features, oral manifestations and prevention of congenital syphilis."),
             ("S", "(a) Hutchinson's triad; (b) Dental changes in congenital syphilis; (c) Syphilitic rhagades."),
             ("B", "(1) Moon's molar; (2) Higoumenakis's sign; (3) Saber shin; (4) Screwdriver incisor.")],
            [("Congenital syphilis", "It is an infection of fetus established by the passage of spirochetes from mother, through the placenta.", "TOM p718"),
             ("Hutchinson's triad", "Congenital syphilis has got three diagnostic features called as Hutchinson's triad which include hypoplasia of permanent incisors and 1st permanent molars, eight nerve deafness and interstitial keratitis.", "TOM p718"),
             ("Higoumenakis's sign", "Irregular thickening of sternoclavicular portion of clavicle.", "TOM p718"),
             ("Mulberry molars", "In molars, positioning of the cusps toward the central portion of the crown, gives the tooth a bud shaped or a shrunken occlusal form called as mulberry molars or Moon's molars.", "TOM p718")]),
        _sec("2. Mechanism", """### Transplacental Infection *(TOM p718)*
After **18 weeks** of gestation the damage is related to the development of **immune complement**, rather than to a toxic effect of the organism."""),
        _sec("3. Clinical Features", """### Early: Within the First 2 Years *(TOM p718)*
* **Rhinitis** and chronic nasal discharge.
* Maculopapular eruptions, mucocutaneous lesions, loss of weight.
* Bullae, vesicles, superficial desquamation with **cracking and scaling of reddened soles and palms**, petechiae, mucus patches, condyloma latum.
* Spleen, kidney, bones and CNS may be involved.

### Late: After 2 Years *(TOM p718)*
* **Interstitial keratitis:** opacification of the cornea with loss of vision; vascularization of the cornea.
* **Eighth nerve deafness.**
* Arthropathy; signs of congenital neurosyphilis.
* Gummatous destruction of the **palate and nasal septum**.
* **Saber shins:** anterior bowing of the tibia.
* **Higoumenakis's sign.**"""),
        _sec("4. Oral and Facial Manifestations", """### Rhagades and Scars *(TOM p718)*
* Linear lesions around the **oral and anal orifices**, from diffuse luetic involvement of the skin between the **3rd and 7th week** after birth.
* Red or copper colored lines with a soft crust. More frequent on the **lower lip**, near the angle of the mouth.
* Healed scars are **radial and perpendicular to the mucocutaneous junction**.

### Teeth *(TOM p718)*

| Change | Description |
| :--- | :--- |
| **Screwdriver or peg shaped incisor** | Crown narrows toward the incisal edge; edge usually **notched**, perhaps from the absent central tubercle or calcification center; mesial and distal incisal angles rounded |
| **First molar** | Irregular crown; occlusal third is a mass of enamel globules rather than cusps |
| **Mulberry or Moon's molar** | Cusps drawn to the center: bud shaped, shrunken occlusal form; **dirty yellow** from hypocalcification |
| **Carabelli cusp** | Prominent accessory mesiolingual cusp of the upper molar |
| **Others** | Retarded root resorption of deciduous teeth; spacing between the cuspid and incisors; malocclusion; open bite |

* **Frequency of hypoplasia:** 6 to 28 percent of incisors and 3 to 37 percent of molars.

### Jaws and Face *(TOM p718)*
Short hypoplastic maxilla with **relative mandibular prognathism**; frontal bossing; **saddle nose**."""),
        _sec("5. Radiographic Features", """### Periostitis *(TOM p718)*
The most common manifestation of congenital syphilis: layered new bone parallel to the jaw margin, mandible more often. See the radiographic topic."""),
        _sec("6. Management and Prevention", """### Prevention *(TOM p718)*
Antenatal and postnatal check up of the mother. Treatment is penicillin as in the overview topic."""),
        _sec("7. Viva Pearls & Must-Draw", """* **Triad: teeth, ear, eye** *(TOM p718)*.
* **Incisor: narrow at the edge. Molar: narrow at the occlusal surface** *(TOM p718)*."""),
    ], [
        _cmp("Early versus Late Congenital Syphilis (TOM p718)", "Feature|Early|Late", "Age|First 2 years|After 2 years", "Main signs|Rhinitis, rash, bullae, peeling palms and soles|Keratitis, deafness, saber shin, palatal gumma"),
        _cmp("Hutchinson's Incisor versus Moon's Molar (TOM p718)", "Feature|Incisor|First molar", "Shape|Screwdriver, narrows to the edge|Bud shaped, cusps drawn inward", "Extra mark|Notched edge, rounded angles|Globular enamel, dirty yellow"),
    ], "Hutchinson's triad as three panels: a notched screwdriver incisor with a mulberry molar, an ear crossed out, and a clouded cornea.", [
        "How does the fetus get syphilis?|Spirochetes pass through the placenta [TOM p718]",
        "Name Hutchinson's triad.|Hypoplasia of incisors and first molars, eighth nerve deafness and interstitial keratitis [TOM p718]",
        "When do early manifestations appear?|Within the first 2 years of life [TOM p718]",
        "First nasal sign of neonatal congenital syphilis?|Rhinitis with chronic nasal discharge [TOM p718]",
        "What is interstitial keratitis?|Opacification of the corneal surface with loss of vision [TOM p718]",
        "What is a saber shin?|Anterior bowing of the tibia [TOM p718]",
        "What is Higoumenakis's sign?|Irregular thickening of the sternoclavicular part of the clavicle [TOM p718]",
        "What are syphilitic rhagades?|Linear lesions around the mouth and anus that heal as radial scars [TOM p718]",
        "When do rhagades form?|From the 3rd to the 7th week after birth [TOM p718]",
        "Shape of the incisor?|Screwdriver or peg shaped with a notched edge [TOM p718]",
        "What causes the notch?|Probably absence of the central tubercle or calcification center [TOM p718]",
        "What is a Moon's molar?|A molar with cusps drawn to the center, giving a bud shaped crown [TOM p718]",
        "Why is the molar dirty yellow?|Hypocalcification [TOM p718]",
        "How often are the incisors hypoplastic?|6 to 28 percent [TOM p718]",
        "Jaw relation in congenital syphilis?|Short maxilla with relative mandibular prognathism [TOM p718]",
        "How is congenital syphilis prevented?|Antenatal and postnatal check up [TOM p718]"]),

    _topic("nonvenereal_treponematoses", "Non-venereal Treponematoses: Endemic Syphilis, Pinta and Yaws", _LONG, [
        "Bejel, pinta and yaws: mostly children, milder course than venereal syphilis (TOM p719).",
        "Bejel: mucus patches, angular stomatitis, sabre tibia, rhinopharyngitis mutilans (TOM p719).",
        "Pinta: skin only; papule, pintides, then depigmented atrophic skin (TOM p719).",
        "Yaws: T. pertenue; papilloma, goundou, gangosa and saddle nose (TOM p719-720).",
        "Penicillin is the drug of choice in all three (TOM p719-720)."
    ], "Sabre tibia is shared by bejel, yaws and congenital syphilis. The face decides: goundou and gangosa belong to yaws (TOM p718-720).", [
        _lq([("L", "Discuss the non-venereal treponematoses."),
             ("S", "(a) Bejel; (b) Pinta; (c) Yaws; (d) Rhinopharyngitis mutilans."),
             ("B", "(1) Goundou; (2) Gangosa; (3) Pintides; (4) Sabre tibia; (5) Framboesia.")],
            [("Rhinopharyngitis mutilans", "Destruction of the lips, soft palate and nasopharynx can occur leading to gross deformity of the face.", "TOM p719"),
             ("Goundou", "These result in thickening of the face on either side of the bridge of the nose, give rise to a characteristic facial appearance called 'goundou'", "TOM p720"),
             ("Gangosa", "In some cases, the lesion starting either on the soft palate, uvula or hard palate, eventually invades and destroys soft and bony parts of nose which is called as 'Gangosa' thereby causing 'saddle nose defect'", "TOM p720")]),
        _sec("2. The Group", """### Organisms *(TOM p719)*

| Disease | Other name | Organism |
| :--- | :--- | :--- |
| **Endemic syphilis** | Bejel | Spirillar form of *Treponema pallidum* |
| **Pinta** | None given | *Treponema carateum* |
| **Yaws** | Framboesia, buba | *Treponema pertenue*, also pathogenic for monkeys, rabbits and hamsters |

They occur in children and destroy skin and bone, but run a **milder course** than venereal treponematoses."""),
        _sec("3. Endemic Syphilis (Bejel)", """### Spread *(TOM p719)*
* **Direct:** lesion to skin contact. **Indirect:** shared drinking bowls, possibly flies.

### Early Stage *(TOM p719)*
* Children mainly; adults often reported.
* Mucus patches of the oronasopharynx, **angular stomatitis**, skin rashes, pigment changes, tender long bones, regional nodes.
* **Oral patches:** shallow, relatively painless, white at first and soon erosive; lips, tongue and other intraoral surfaces.
* **Skin:** papular, papillomatous, macular, papulosquamous, annular or circinate.
* **Osteoperiostitis** of long bones is the most common manifestation: night pains in the legs, then forward bowing, the **sabre tibia**.

### Late Stage *(TOM p719)*
* After **6 to 9 months** or longer without treatment, in about **one third**.
* Mainly **gummatous**: skin, mucosa and bone. Skin lesions are extensive, chronic, destructive, scarring and depigmented.
* **Nasal septum** destruction is common.
* **Rhinopharyngitis mutilans.**

### Diagnosis and Treatment *(TOM p719)*
Rhinopharyngitis mutilans with sabre tibia is the clue. **Penicillin;** tetracycline or erythromycin if contraindicated. Surgical correction of the face for aesthetics."""),
        _sec("4. Pinta", """### Features *(TOM p719)*
* Almost only in the **Western hemisphere**. Direct or indirect contact. Incubation **2 to 3 weeks**. Age **15 to 30 years**.
* **Basic lesion:** a slowly developing subcutaneous granuloma (printed "solely developing").
* **Primary:** small erythematous papule at the point of contact, enlarging within a year or two; trunk, leg, face, around the anus; may have **satellite lesions**. Pigment leaves the germinal layer and may collect in the upper layer.
* **Pintides (secondary):** appear after months or years; papules, then scaly plaques with central pigment, which later depigment. Itchy but painless. Moderate node enlargement, mostly from secondary infection.
* **Late:** depigmented, atrophic skin with **hyperkeratosis of palms and soles**.

### Diagnosis and Treatment *(TOM p719)*
Pintides with a subcutaneous granuloma. **Penicillin;** tetracycline if allergic."""),
        _sec("5. Yaws", """### Spread *(TOM p719)*
Contact with the exudate of early lesions, or contaminated utensils.

### Stages *(TOM p720)*

| Stage | Time | Features |
| :--- | :--- | :--- |
| **Primary** | Incubation 9 to 90 days | Papule through abraded or lacerated skin; may ulcerate and spread by blood; regional nodes palpable; children may complain of pain |
| **Secondary** | 1 to 3 months after the papule | **Painless papilloma or frambesial granuloma** in warm moist sites: axilla, groin, around orifices and the mouth. Multiple, condyloma-like; annular when healing; heals in 3 to 6 months. Osteitis, periostitis, dactylitis, **sabre tibia**, plantar and palmar hyperkeratosis |
| **Tertiary** | After 5 years | Gummatous nodular ulcers; osteoperiostitis, rarefaction and necrosis of long bones |

### Oral and Facial *(TOM p720)*
* **Lips:** spread from the mucocutaneous junction in the secondary stage.
* **Goundou:** thick nasal processes of the maxilla on both sides of the bridge of the nose.
* **Gangosa:** destruction from the palate or uvula into the nose, giving a **saddle nose**.

### Treatment *(TOM p720)*
**Penicillin** is the drug of choice."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Pinta stays in the skin; bejel and yaws reach bone** *(TOM p719-720)*.
* **Goundou builds bone, gangosa destroys it** *(TOM p720)*."""),
    ], [
        _cmp("Bejel, Pinta and Yaws (TOM p719-720)", "Feature|Bejel|Pinta|Yaws", "Organism|T. pallidum, spirillar form|T. carateum|T. pertenue", "Age|Children|15 to 30 years|Children", "Typical lesion|Mucus patches, sabre tibia|Pintides, depigmented skin|Frambesial papilloma", "Face|Rhinopharyngitis mutilans|Papule on the face|Goundou, gangosa", "Drug|Penicillin|Penicillin|Penicillin"),
        _cmp("Goundou versus Gangosa (TOM p720)", "Feature|Goundou|Gangosa", "Process|Bone thickens|Tissue is destroyed", "Site|Nasal processes of the maxilla|Palate, uvula and nose", "Result|Swelling beside the nasal bridge|Saddle nose"),
    ], "Three columns for bejel, pinta and yaws with a bowed tibia, a patch of depigmented skin, and a face with swellings on both sides of the nasal bridge.", [
        "Name the three non-venereal treponematoses.|Endemic syphilis, pinta and yaws [TOM p719]",
        "What is bejel?|Endemic syphilis [TOM p719]",
        "Organism of pinta?|Treponema carateum [TOM p719]",
        "Organism of yaws?|Treponema pertenue [TOM p719]",
        "Two other names for yaws?|Framboesia and buba [TOM p719]",
        "How does bejel spread indirectly?|Common drinking bowls, possibly flies [TOM p719]",
        "Most common manifestation of bejel?|Osteoperiostitis of the long bones [TOM p719]",
        "What is sabre tibia?|Forward bowing of the tibia after long standing osteitis and periostitis [TOM p719]",
        "What is rhinopharyngitis mutilans?|Destruction of lips, soft palate and nasopharynx in late bejel [TOM p719]",
        "Incubation period of pinta?|2 to 3 weeks [TOM p719]",
        "What are pintides?|Secondary lesions of pinta [TOM p719]",
        "Late skin change in pinta?|Depigmented atrophic skin with hyperkeratosis of palms and soles [TOM p719]",
        "Incubation period of yaws?|9 to 90 days [TOM p720]",
        "What is goundou?|Thickening on both sides of the nasal bridge from the nasal processes of the maxilla [TOM p720]",
        "What is gangosa?|Destruction of the palate and nose in yaws, causing a saddle nose [TOM p720]",
        "When does tertiary yaws appear?|After 5 years of the primary lesion [TOM p720]",
        "Drug of choice in all three?|Penicillin [TOM p719-720]"]),

    _topic("gonorrhea", "Gonorrhea", _LONG, [
        "Neisseria gonorrhoeae: gram negative, oval, paired diplococcus (TOM p720).",
        "Age 15 to 24 years, males more; incubation 2 to 5 days; purulent urethral discharge (TOM p720).",
        "Pharyngeal gonorrhea is linked to fellatio; sore throat (TOM p720).",
        "Stomatitis: multiple, painful, round, gray white eroded spots (TOM p721).",
        "TMJ in 14 percent; may end in fibrous ankylosis. Ceftriaxone 125 to 250 mg IM with doxycycline (TOM p721)."
    ], "Pain and swelling of one or both TMJs in a young adult with urethral discharge: ask for a joint aspirate and a smear (TOM p721).", [
        _lq([("L", "Describe gonorrhea with its oral manifestations and management."),
             ("S", "(a) Gonococcal stomatitis; (b) Gonococcal arthritis of the TMJ; (c) Pharyngeal gonorrhea."),
             ("B", "(1) Cooper abscess; (2) Ophthalmia neonatorum; (3) Wright's two categories; (4) Gonococcal septicemia.")],
            [("Pharyngeal gonorrhea", "Pharyngeal gonorrhea is a term used for patients in whom Neisseria gonorrheae is isolated from nasopharynx.", "TOM p720"),
             ("Gonococcal ophthalmia neonatorum", "This is the infection of infant eye which is transferred from infected mother. It may cause blindness", "TOM p720"),
             ("Definite gonococcal arthritis", "Gonococci recovered in an aspirate from the affected joint", "TOM p721")]),
        _sec("2. Etiology and Pathogenesis", """### Cause *(TOM p720)*
* *Neisseria gonorrhoeae*: gram negative, oval, paired diplococcus. TOM prints "intrabacillary located".
* Primarily an infection of the **genitourinary mucosa**.
* **Extragenital:** rectal and pharyngeal. The rectum is affected in **30 to 50 percent** of women with urogenital gonorrhea. Other local sites are rare in adults.
* Rise blamed on early sexual awakening, prostitution and varied sexuality.

### Steps *(TOM p720)*
1. Gonococci are deposited on the mucosa during intercourse.
2. They pass **between the epithelial cells** to the subepithelial connective tissue.
3. Within **2 to 3 days**, intense inflammation gives a mucopurulent discharge.
4. Untreated: chronic stage, with direct, **lymphatic or hematogenous** spread."""),
        _sec("3. Clinical Features", """### General *(TOM p720)*
* **Age and sex:** 15 to 24 years; males more than females.
* **Site:** urethra in males, cervix in females; occasionally extragenital.
* **Incubation:** 2 to 5 days.
* **Symptoms:** profuse purulent discharge, frequent micturition, then dysuria; some have fever and headache.
* **Gonococcal septicemia:** myalgia, arthralgia, polyarthritis, dermatitis, fever, endocarditis, meningitis and oral signs.
* **Skin:** discrete papules and pustules, often hemorrhagic.
* **Ophthalmia neonatorum:** may cause blindness.

### Complications *(TOM p720)*
**Cooper abscess** (inflamed periurethral glands), urethral stricture, arthritis, meningitis, endocarditis, epididymitis, salpingitis or pelvic inflammatory disease (lower abdominal pain, metrorrhagia, pelvic tenderness). The summary box spells it "Copper abscess" *(TOM p721)*."""),
        _sec("4. Oral Manifestations", """### In the Mouth *(TOM p720-721)*

| Site | Features |
| :--- | :--- |
| **Pharynx** | Higher in pregnant women, sexually active homosexuals and heterosexuals practicing oral sex; most tied to **fellatio**; sore throat, pharyngitis |
| **Stomatitis** | Very rare; multiple, painful, round, elevated gray white eroded spots, with or without a pseudomembrane; regional nodes. Range: isolated ulcers, gingivitis, membranous gingivostomatitis |
| **Gingiva** | Acute gingivitis around an **extraction site** with repeated fellatio for days after extensive extractions; erythema, with or without necrosis |
| **Lips** | Acute painful ulcers that limit motion |
| **Tongue** | Red, dry ulcers, or glazed and swollen with painful erosions; similar lesions on buccal mucosa and palate |

### Temporomandibular Joint *(TOM p721)*
* Arthritis is the **most common extragenital form**. Knee, ankle and wrist lead; the **TMJ is affected in 14 percent**.
* Spread is **hematogenous**. Pain, swelling of one or both joints, difficult movement.
* Articular cartilage is destroyed: may end in **fibrous ankylosis**. Rarely the **tympanic plate** perforates.

### Wright's Categories *(TOM p721)*
1. **Category I, definite:** gonococci recovered from the joint aspirate.
2. **Category II, probable:** none recovered, but **all** of these: gonococcal urethritis proven on smear or culture; arthritis within **3 weeks** of the probable infection; rapid response to antigonococcal therapy."""),
        _sec("5. Investigations and Differential Diagnosis", """### Diagnosis *(TOM p720-721)*
* Identify the organism: **gram stained smear, culture, direct fluorescent antibody test**.
* **Radiograph:** the joint usually looks normal; rarely, perforation through the tympanic plate.

### Differential Diagnosis *(TOM p721)*

| Lesion | Clue |
| :--- | :--- |
| **Gonococcal lesion** | Painful, multiple, gray white; organism on smear |
| **Primary syphilis** | Painless indurated edema and nodes; treponemes in the lesion |
| **Tuberculous ulcer** | Undermined, flabby border, usually painless; tuberculin positive |"""),
        _sec("6. Management", """### Drugs *(TOM p721)*
* **Ceftriaxone 125 to 250 mg IM, single dose, plus doxycycline 100 mg orally twice a day for 7 days.**
* **Allergy:** spectinomycin 2 g IM plus doxycycline.
* Fluorinated quinolones, oral or intramuscular, help in some cases.
* **Newborn:** prophylactic ophthalmic **erythromycin**.
* The disease **recurs** if treatment is inadequate."""),
        _sec("7. Viva Pearls & Must-Draw", """* **Painful, multiple, gray white: gonorrhea. Painless, single, indurated: syphilis** *(TOM p716, p721)*.
* **A normal radiograph does not exclude gonococcal arthritis** *(TOM p721)*."""),
    ], [
        _cmp("Gonorrhea versus Primary Syphilis (TOM p716, p720-721)", "Feature|Gonorrhea|Primary syphilis", "Organism|Neisseria gonorrhoeae|Treponema pallidum", "Incubation|2 to 5 days|3 to 90 days", "Oral lesion|Multiple painful gray white erosions|Single indurated chancre", "Main drug|Ceftriaxone with doxycycline|Benzathine penicillin"),
        _cmp("Definite versus Probable Gonococcal Arthritis (TOM p721)", "Feature|Category I|Category II", "Aspirate|Gonococci recovered|None recovered", "Basis|The aspirate alone|Urethritis, onset within 3 weeks, and rapid response to therapy"),
    ], "Paired gram negative diplococci between epithelial cells, and a face with arrows to the pharynx, tongue, lip and TMJ.", [
        "Causative organism of gonorrhea?|Neisseria gonorrhoeae [TOM p720]",
        "Morphology of the gonococcus?|Gram negative, oval, paired diplococcus [TOM p720]",
        "Age group affected?|15 to 24 years [TOM p720]",
        "Incubation period?|2 to 5 days [TOM p720]",
        "How do gonococci cross the epithelium?|Through the intercellular spaces [TOM p720]",
        "Main symptom?|Profuse purulent urethral discharge [TOM p720]",
        "What is Cooper abscess?|Inflammation of the periurethral glands [TOM p720]",
        "What is ophthalmia neonatorum?|Gonococcal eye infection of the infant from the mother, which may blind [TOM p720]",
        "What is pharyngeal gonorrhea?|Neisseria gonorrhoeae isolated from the nasopharynx [TOM p720]",
        "Describe gonococcal stomatitis.|Multiple painful round gray white eroded spots with or without a pseudomembrane [TOM p721]",
        "How often is the TMJ affected?|In 14 percent [TOM p721]",
        "Joints most often affected?|Knee, ankle and wrist [TOM p721]",
        "Late result of TMJ gonorrhea?|Fibrous ankylosis [TOM p721]",
        "Wright's Category I?|Gonococci recovered from the joint aspirate [TOM p721]",
        "Radiograph of the joint?|Usually no abnormality, rarely perforation of the tympanic plate [TOM p721]",
        "First-line treatment?|Ceftriaxone 125 to 250 mg IM plus doxycycline 100 mg twice a day for 7 days [TOM p721]",
        "Drug in allergy to ceftriaxone?|Spectinomycin 2 g IM with doxycycline [TOM p721]"]),

    _topic("strep_tonsillitis", "Streptococcal Tonsillitis and Pharyngitis", _SHORT, [
        "Causes: beta-hemolytic streptococci, adenoviruses, enteroviruses, influenza and parainfluenza (TOM p721).",
        "Sudden sore throat, fever and dysphagia (TOM p721).",
        "Red oropharynx, palatal petechiae, yellowish tonsillar exudate, cervical nodes (TOM p721).",
        "Penicillin or cephalosporin; erythromycin if penicillin sensitive (TOM p722).",
        "Analgesic and warm saline gargle (TOM p722)."
    ], "Yellow exudate on the tonsil with petechiae on the palate and tender throat is the picture to describe (TOM p721).", [
        _lq([("L", "Not usually set as a long essay; use with scarlet fever as a streptococcal infection answer."),
             ("S", "(a) Streptococcal tonsillitis and pharyngitis."),
             ("B", "(1) Causes of tonsillitis; (2) Oral signs of streptococcal pharyngitis; (3) Drug for a patient sensitive to penicillin.")]),
        _sec("2. Etiology", """### Causes *(TOM p721)*
Beta-hemolytic streptococci, adenoviruses, enteroviruses, influenza and parainfluenza."""),
        _sec("3. Clinical Features", """### Picture *(TOM p721)*
* **Symptoms:** sudden sore throat, fever and dysphagia.
* **Signs:** red oropharynx and tonsils, **palatal petechiae**, **yellowish tonsillar exudate**.
* **Nodes:** cervical lymphadenopathy.
* **Systemic:** headache, anorexia, abdominal pain, vomiting.

### Diagnosis *(TOM p721)*
Tonsillitis with cervical lymphadenopathy."""),
        _sec("4. Differential Diagnosis", """### Sore Throat: How to Separate *(TOM p721, p729-730)*

| Condition | Clue |
| :--- | :--- |
| **Streptococcal tonsillitis** | Yellowish exudate, petechiae |
| **Scarlet fever** | Same throat **with a scarlet rash** and strawberry tongue |
| **Diphtheria** | Thick grayish adherent membrane that bleeds on removal; bull neck |
| **Pharyngeal gonorrhea** | History of oral sex; organism isolated |"""),
        _sec("5. Management", """### Treatment *(TOM p722)*
* **Penicillin or cephalosporin;** **erythromycin** in penicillin sensitivity.
* Analgesic for pain and inflammation.
* Warm saline gargle."""),
        _sec("6. Viva Pearls & Must-Draw", """* **An exudate wipes off; a diphtheritic membrane bleeds** *(membrane: TOM p730; the wiping test on an exudate is an extra, not in the source)*."""),
    ], [
        _cmp("Streptococcal Tonsillitis versus Diphtheria (TOM p721, p730)", "Feature|Streptococcal|Diphtheria", "Onset|Sudden|Listlessness, then sore throat", "Throat|Yellowish exudate, petechiae|Thick grayish membrane, bleeds on removal", "Neck|Cervical nodes|Bull neck", "Treatment|Penicillin, cephalosporin|Antitoxin with penicillin or erythromycin"),
    ], "An open mouth with red swollen tonsils, yellow exudate and petechiae on the soft palate.", [
        "Bacterial cause of tonsillitis?|Beta-hemolytic streptococci [TOM p721]",
        "Viral causes?|Adenoviruses, enteroviruses, influenza and parainfluenza [TOM p721]",
        "Three main symptoms?|Sudden sore throat, fever and dysphagia [TOM p721]",
        "Palatal sign?|Petechiae [TOM p721]",
        "Color of the tonsillar exudate?|Yellowish [TOM p721]",
        "Which nodes enlarge?|Cervical nodes [TOM p721]",
        "Systemic features?|Headache, anorexia, abdominal pain and vomiting [TOM p721]",
        "Clinical diagnosis rests on what?|Tonsillitis with cervical lymphadenopathy [TOM p721]",
        "First choice of antibiotics?|Penicillin and cephalosporin [TOM p722]",
        "Drug in penicillin sensitivity?|Erythromycin [TOM p722]",
        "Local measure?|Warm saline gargle [TOM p722]",
        "Which streptococcal disease adds a rash?|Scarlet fever [TOM p729]"]),

    _topic("leprosy_types", "Leprosy (Hansen Disease): Pathogenesis, Types and Clinical Features", _LONG, [
        "Mycobacterium leprae, Hansen 1868; acid fast, gram positive, non-motile; cannot be grown in culture (TOM p722).",
        "Affinity for Schwann cells and the reticuloendothelial system (TOM p722).",
        "Good immunity: tuberculoid, paucibacillary. Poor immunity: lepromatous, multibacillary (TOM p722).",
        "Tuberculoid: 2 to 5 years incubation, males 3 to 1, sharp anesthetic patches (TOM p722).",
        "ENL: crops of tender nodules in the latter half of the first year of treatment (TOM p722)."
    ], "Immunity decides the type. Strong immunity gives few, sharp, numb patches; weak immunity gives many, ill-defined nodules (TOM p722).", [
        _lq([("L", "Classify leprosy and describe its pathogenesis and clinical features."),
             ("S", "(a) Tuberculoid leprosy; (b) Lepromatous leprosy; (c) Erythema nodosum leprosum."),
             ("B", "(1) Paucibacillary leprosy; (2) Borderline leprosy; (3) Claw hand; (4) Leproma.")],
            [("Leprosy", "It is a chronic infectious disease which has predilection for the skin, nerves and mucous membrane.", "TOM p722"),
             ("Paucibacillary leprosy", "It corresponds to tuberculoid type of leprosy and lesions are limited to skin", "TOM p722"),
             ("Multibacillary leprosy", "This corresponds to lepromatous type and involves multiple organs.", "TOM p722")]),
        _sec("2. Cause", """### Organism *(TOM p722)*
* *Mycobacterium leprae*, first observed by **Hansen in 1868**.
* Acid fast, gram positive, non-motile. **Not grown in culture media.**
* Affinity for **Schwann cells** and cells of the reticuloendothelial system.
* Probably began in the tropics and spread to the east. Patients were long treated as unclean and cast out."""),
        _sec("3. Pathogenesis", """### Steps *(TOM p722)*
1. Bacilli reach the lymphatics and blood, and are taken up by **Schwann cells** of peripheral nerves, where they multiply.
2. **Adequate** cell-mediated immunity: bacilli destroyed, no disease.
3. **Relatively good** immunity, not enough to clear them: localized **tuberculoid** type.
4. **Deficient** immunity: generalized **lepromatous** type.
5. Between these poles: **borderline** leprosy."""),
        _sec("4. Types", """### Classification *(TOM p722)*

| Type | Character |
| :--- | :--- |
| **Tuberculoid** | High immune reaction; localized, benign; skin, nerves and regional nodes |
| **Lepromatous** | Reduced cell-mediated immunity |
| **Borderline** | Tuberculoid borderline or lepromatous borderline |
| **Polyneuritic** | Multiple nerves |
| **Indeterminate** | No specific lesion |
| **Erythema nodosum leprosum** | Severe form |
| **Paucibacillary** | Corresponds to tuberculoid |
| **Multibacillary** | Corresponds to lepromatous |"""),
        _sec("5. Tuberculoid (Paucibacillary) Leprosy", """### Course *(TOM p722)*
* **Incubation:** 2 to 5 years, silent. **Males 3 to 1.**
* **Skin:** hypopigmented, erythematous, flat or raised, with loss of sensation.

| Phase | Features |
| :--- | :--- |
| **Early** | Hypopigmented macules, sharply demarcated and **hyperesthetic** |
| **Intermediate** | Larger, elevated circinate margin; **peripheral spread, central healing**; irritation of nerve endings, paresthesia, numbness |
| **Fully developed** | **Densely anesthetic;** sweat glands and hair follicles lost; severe neuritic pain; later loss of eyebrows and eyelashes |

* **Nerve sequelae:** muscle atrophy, claw-like contracture of hands and feet, **loss of phalanges**, lagophthalmos, exposure keratitis, corneal ulcer and blindness."""),
        _sec("6. Lepromatous (Multibacillary) Leprosy and ENL", """### Lepromatous *(TOM p722)*
* More in **children** and **females**. The "malignant" form: skin, peripheral nerves, mucosa, nodes, eyes, skeleton, testes and other organs. Chronic; seldom sudden death.
* Early erythematous macules or papules, then progressive skin thickening and **nodules**.
* **Ill-defined borders**, with indurated convex centers.
* Loss of the **lateral part of the eyebrows**.
* Painless inguinal and axillary nodes; sterility; gynecomastia.
* Nerves involved **late**. **Claw hand** is typical.

### Erythema Nodosum Leprosum *(TOM p722)*
* In lepromatous and borderline lepromatous patients, mostly in the **latter half of the initial year of treatment**.
* Tender, inflamed subcutaneous nodules in **crops**; each lasts a week or two.
* Low-grade fever, lymphadenopathy, arthralgia. **Leproma** is a common feature."""),
        _sec("7. Viva Pearls & Must-Draw", """* **Tuberculoid: few bacilli, nerves early. Lepromatous: many bacilli, nerves late** *(TOM p722)*.
* **Hyperesthetic first, anesthetic later** *(TOM p722)*.
* Face, mouth, lepromin test and treatment are in the next topic."""),
    ], [
        _cmp("Tuberculoid versus Lepromatous Leprosy (TOM p722, p724)", "Feature|Tuberculoid|Lepromatous", "Immunity|Relatively good|Deficient", "Other name|Paucibacillary|Multibacillary", "Sex|Males 3 to 1|Females more", "Margin|Sharp, circinate|Ill-defined", "Nerves|Early feature|Late feature", "Lepromin test|Positive|Negative"),
    ], "A scale of immunity from high to low, with tuberculoid at one end, borderline in the middle and lepromatous at the other, and the skin lesion drawn above each.", [
        "Who first observed Mycobacterium leprae and when?|Hansen, in 1868 [TOM p722]",
        "Can M. leprae be cultured?|No, it has not been grown in culture media [TOM p722]",
        "For which cells does it have affinity?|Schwann cells and reticuloendothelial cells [TOM p722]",
        "Which type develops with relatively good immunity?|Tuberculoid [TOM p722]",
        "Which type develops with deficient immunity?|Lepromatous [TOM p722]",
        "Paucibacillary leprosy corresponds to which type?|Tuberculoid [TOM p722]",
        "Incubation period of tuberculoid leprosy?|2 to 5 years [TOM p722]",
        "Sex ratio in tuberculoid leprosy?|Males to females 3 to 1 [TOM p722]",
        "Sensation in the early tuberculoid macule?|Hyperesthetic [TOM p722]",
        "Sensation in the fully developed lesion?|Densely anesthetic [TOM p722]",
        "Which skin organs are lost?|Sweat glands and hair follicles [TOM p722]",
        "Which part of the eyebrow is lost in lepromatous leprosy?|The lateral part [TOM p722]",
        "Typical hand deformity?|Claw hand [TOM p722]",
        "When does ENL usually occur?|In the latter half of the initial year of treatment [TOM p722]",
        "How long does each ENL nodule last?|A week or two [TOM p722]",
        "What is indeterminate leprosy?|A type without a specific lesion [TOM p722]",
        "Margins of the lepromatous lesion?|Ill-defined, with an indurated convex center [TOM p722]"]),

    _topic("leprosy_oral", "Leprosy: Facial and Oral Manifestations, Lepromin Test and Management", _LONG, [
        "All lepromatous patients show facial and oral signs; rare in the other types (TOM p723).",
        "Leonine facies, pedunculated earlobe, saddle nose and facies leprosa (TOM p723).",
        "Oral lepromas on tongue, lips and hard palate; pink anterior teeth from pulpal necrosis (TOM p724).",
        "Lepromin test: Fernandez reaction at 24 to 48 hours, Mitsuda reaction peaks at 4 weeks (TOM p724).",
        "Paucibacillary 6 months, two drugs; multibacillary 24 months, three drugs (TOM p724)."
    ], "Pink upper incisors in a patient with thick, corrugated facial skin suggest lepromatous invasion of the pulp (TOM p723-724).", [
        _lq([("L", "Describe the facial and oral manifestations, diagnosis and management of leprosy."),
             ("S", "(a) Lepromin test; (b) Facies leprosa; (c) Oral lesions of leprosy; (d) Drug regimens in leprosy."),
             ("B", "(1) Leonine facies; (2) Morphological index; (3) Fernandez reaction; (4) Mitsuda reaction; (5) Saddle nose.")],
            [("Facies leprosa", "Rhinomaxillary changes termed facies leprosa consist of atrophy of anterior nasal spine, atrophy and recession of the maxillary alveolar process confined to the incisor region and endonasal inflammation", "TOM p723"),
             ("Leonine facies", "The skin of face and forehead become thickened and corrugated, giving a patient distorted facial appearance (leonine facies)", "TOM p723"),
             ("Lepromas", "Small tumor-like masses called as lepromas develop on the tongue, lips or hard palate.", "TOM p724"),
             ("Morphological index", "The percentage of solid bacilli in a smear is known as morphological index", "TOM p724")]),
        _sec("2. Facial Manifestations", """### Face *(TOM p723-724)*
* **Prevalence:** **all** patients with lepromatous leprosy, by type and duration; rare in tuberculoid and borderline.
* **Leonine facies:** thick, corrugated skin of face and forehead.
* **Earlobe:** pedunculous from infiltration of the helix and lobe.
* **Nose:** stiffness, epistaxis, hoarseness. Granulomatous tissue invades cartilage and bone: **saddle nose**.
* **Skin lesions:** macular or raised, well-defined, hypopigmented, without sweating, hyperesthetic or anesthetic. Advanced cases: nodules in the skin and beneath it.
* **Facies leprosa:** atrophy of the **anterior nasal spine**, recession of the maxillary alveolus in the **incisor region**, endonasal inflammation.
* **Chronic osteomyelitis** from direct infiltration and secondary infection.

### Nerves *(TOM p723)*
* Facial and trigeminal nerves often involved.
* **Facial paralysis in 3 percent**, complete or partial, one or both sides. Orbicularis paralysis causes disfigurement, difficulty in speech and chewing, and drooling.
* Trigeminal involvement: hypoesthesia and anesthesia."""),
        _sec("3. Oral Manifestations", """### Mouth *(TOM p724)*
* More common in the **lepromatous** type.
* **Sites:** oral mucosa, premaxilla, soft palate, uvula, tongue, gingiva and periodontium.
* **Lepromas:** nodules of tongue, lips or hard palate that break down and ulcerate; scarring and loss of tissue.
* **Gingiva:** hyperplasia with loosening of teeth.

### Teeth *(TOM p724)*

| Change | Cause |
| :--- | :--- |
| **Sudden concentric narrowing** of the tooth; in milder cases, tapering and shortening of the root | Severe granulomatous infiltration of the premaxilla in childhood |
| **Slight circumferential hypoplasia** of enamel and cementum | Transient interruption of odontogenesis |
| **Pinkish crown**, anterior teeth most | Pulp invaded by granulomatous tissue: **pulpal necrosis** in long standing cases |"""),
        _sec("4. Diagnosis", """### Tests *(TOM p724)*
* **Ziehl-Neelsen stain** of skin smears, as a routine. **Morphological index:** percentage of solid bacilli.
* **Biopsy** of skin, mucosa or nerve in doubtful cases.
* **Lepromin test:** introduced by **Mitsuda in 1919**. Non-specific skin test of delayed hypersensitivity; shows immune status and helps to classify.

### Lepromin Test Step by Step *(TOM p724)*
1. **Intradermal** injection of lepromin (antigen). The response is **biphasic**.
2. **Early, Fernandez reaction:** erythema and induration in **24 to 48 hours**, lasting **3 to 5 days**; like the tuberculin reaction.
3. **Late, Mitsuda reaction:** starts **1 to 2 weeks** later, peaks at **4 weeks**, subsides over the next few weeks. An indurated nodule that may ulcerate, with lymphocytes, epithelioid cells and giant cells.

### Why It Is Done *(TOM p724)*
* **Classify:** strongly positive in tuberculoid, negative in lepromatous.
* **Prognosis** and response to treatment: positive is good.
* **Resistance** of individuals: lepromin positive persons are chosen for work with patients."""),
        _sec("5. Differential Diagnosis", """### Look-alikes *(TOM p724)*

| Lesion | Clue |
| :--- | :--- |
| **Leprosy** | **Peripheral nerve involvement** |
| **Gumma of syphilis** | VDRL test |
| **Coccidioidomycosis, sporotrichosis** | Ulcerative proliferative lesion without the nerve involvement common in leprosy |"""),
        _sec("6. Management", """### Drugs *(TOM p724)*

| Type | Rifampicin | Dapsone | Clofazimine | Time |
| :--- | :--- | :--- | :--- | :--- |
| **Paucibacillary** | 600 mg once a month | 100 mg once a day | None | **6 months** |
| **Multibacillary** | 600 mg once a month | 100 mg once a day | 50 mg once a day | **2 years or until the smear is negative** |

* **Allergic to rifampicin:** clofazimine, ofloxacin and minocycline.
* **Ethionamide or prothionamide** can replace clofazimine.

### Other Care *(TOM p724)*
Reconstructive and plastic surgery of hand and face. **BCG** gives some protection against non-lepromatous leprosy. Social and economic development helps."""),
        _sec("7. Viva Pearls & Must-Draw", """* **Fernandez is fast, Mitsuda is late** *(TOM p724)*.
* **Mitsuda introduced the test in 1919** *(TOM p724)*.
* **Lepromatous leprosy: lepromin negative** *(TOM p724)*."""),
    ], [
        _cmp("Fernandez versus Mitsuda Reaction (TOM p724)", "Feature|Fernandez|Mitsuda", "Time|24 to 48 hours|Starts 1 to 2 weeks later, peaks at 4 weeks", "Lesion|Erythema and induration|Indurated nodule, may ulcerate", "Lasts|3 to 5 days|Subsides over the next few weeks"),
        _cmp("Paucibacillary versus Multibacillary Treatment (TOM p724)", "Feature|Paucibacillary|Multibacillary", "Drugs|Rifampicin, dapsone|Rifampicin, dapsone, clofazimine", "Duration|6 months|24 months or until smear negative"),
    ], "A lepromin time line with the Fernandez and Mitsuda peaks, beside a face showing leonine folds, a saddle nose and a long earlobe.", [
        "In which type are facial signs seen in all patients?|Lepromatous leprosy [TOM p723]",
        "What is leonine facies?|Thickened and corrugated skin of the face and forehead [TOM p723]",
        "What is facies leprosa?|Atrophy of the anterior nasal spine and incisor alveolus with endonasal inflammation [TOM p723]",
        "How does saddle nose form in leprosy?|Granulomatous tissue invades nasal cartilage and bone [TOM p723]",
        "Frequency of facial paralysis?|3 percent [TOM p723]",
        "What is a leproma?|A small tumor-like mass on the tongue, lips or hard palate [TOM p724]",
        "Why do teeth turn pink in leprosy?|Granulomatous invasion of the pulp causes pulpal necrosis [TOM p724]",
        "Which teeth are most affected?|Anterior teeth [TOM p724]",
        "What is the morphological index?|Percentage of solid bacilli in a smear [TOM p724]",
        "Who introduced the lepromin test?|Mitsuda in 1919 [TOM p724]",
        "When is the Fernandez reaction read?|At 24 to 48 hours [TOM p724]",
        "When does the Mitsuda reaction peak?|At 4 weeks [TOM p724]",
        "Lepromin test in lepromatous leprosy?|Negative [TOM p724]",
        "What does a positive lepromin test mean for prognosis?|Good prognosis [TOM p724]",
        "Treatment of paucibacillary leprosy?|Rifampicin 600 mg monthly and dapsone 100 mg daily for 6 months [TOM p724]",
        "Treatment of multibacillary leprosy?|Rifampicin 600 mg monthly, dapsone 100 mg and clofazimine 50 mg daily for 2 years or until smear negative [TOM p724]",
        "Which vaccine gives some protection?|BCG, against non-lepromatous leprosy [TOM p724]"]),

    _topic("tb_general", "Tuberculosis: Etiology, Types, Classification and Clinical Features", _LONG, [
        "Infectious granulomatous disease from acid-fast Mycobacterium tuberculosis, rarely M. bovis (TOM p724).",
        "Primary: lung, unexposed person. Secondary: reactivation. Miliary: through the blood (TOM p725).",
        "Scrofula: cervical nodes, usually from unpasteurized infected cow milk (TOM p725).",
        "Evening rise of temperature 0.5 to 2 F, night sweats, cough with or without hemoptysis (TOM p725).",
        "International classes 0 to 5 by exposure, Mantoux test and disease (TOM p725)."
    ], "A neck abscess without heat or marked pain is a cold abscess. Think of tuberculosis before you incise (TOM p725).", [
        _lq([("L", "Discuss the etiology, types and clinical features of tuberculosis."),
             ("S", "(a) International classification of tuberculosis; (b) Scrofula; (c) Miliary tuberculosis; (d) Pathogenesis of tuberculosis."),
             ("B", "(1) Cold abscess; (2) Lupus vulgaris; (3) Pott's disease; (4) Consumption.")],
            [("Tuberculosis", "It is an infectious granulomatous disease caused by acid-fast bacilli Mycobacterium tuberculosis or rarely, Mycobacterium bovis.", "TOM p724"),
             ("Miliary tuberculosis", "It spreads through bloodstream and there is wide involvement of many organs like kidney, liver and is called as miliary tuberculosis", "TOM p725"),
             ("Cold abscess", "The chronicity of the infection and the lack of marked pain or acute inflammatory symptoms have resulted in the term 'cold abscess'", "TOM p725"),
             ("Lupus vulgaris", "Involvement of skin in tuberculosis is termed as lupus vulgaris.", "TOM p725")]),
        _sec("2. Etiology", """### Organisms *(TOM p724-725)*
* ***Mycobacterium tuberculosis***, the first member identified. Others: *M. bovis*, *M. kansasii*, *M. xenopi* and *M. malmoense*.
* Non-motile, non-sporing, rod shaped; **Ziehl-Neelsen** stain. TOM prints "anaerobic".
* Rarely crosses the **placenta** from mother to fetus.

### Constitutional Factors *(TOM p725)*
Low income, unhygienic living conditions, malnutrition, overcrowding."""),
        _sec("3. Pathogenesis", """### Course *(TOM p724-725)*
1. **Primary infection:** usually lungs, by **inhalation**; occasionally tonsil or alimentary tract. In most patients the nodes **heal and calcify**.
2. **Rupture of a caseous focus into a vein:** **acute miliary tuberculosis**, often with **meningitis**.
3. **Progressive pulmonary tuberculosis:** directly from a primary lesion, or from an incompletely healed focus.
4. **Post-primary pulmonary tuberculosis:** the center liquefies and the infection is discharged ("into sinus" in the book). Spread to the pleura causes **tuberculous pleurisy**."""),
        _sec("4. Types and International Classification", """### Types *(TOM p725)*

| Type | Meaning |
| :--- | :--- |
| **Primary** | Previously unexposed person; lung |
| **Secondary** | Reactivation when host defense is compromised |
| **Miliary** | Blood spread to many organs such as kidney and liver |
| **Pott's disease** | Spine, in children |
| **Scrofula** | Lymphatic spread to lymph nodes |

### International Classification *(TOM p725)*

| Class | Meaning |
| :--- | :--- |
| **0** | No history of TB or exposure; not infected |
| **1** | Exposure without evidence of infection; Mantoux **under 5 mm** |
| **2** | Infection but no disease; Mantoux **over 5 mm** for TB, **over 10 mm** for seropositive HIV (as printed) |
| **3** | Current disease; clinical and radiological evidence |
| **4** | No current disease; past history, positive radiographic findings, negative bacteriology |
| **5** | Suspect; results pending. Not to stay in this class for more than **3 months** |"""),
        _sec("5. Clinical Features", """### General *(TOM p725)*
* **Age:** middle and older groups. Oral lesions are uncommon because saliva cleanses and is antibacterial.
* Fever and chills, easy fatigue, malaise, gradual loss of weight, persistent cough with or without **hemoptysis**.

### Named Forms *(TOM p725)*
* **Pulmonary:** persistent cough, hemoptysis, abundant sputum, **evening rise of 0.5 to 2 F**, night sweats.
* **Tubercular lymphadenitis:** tender, painful neck swelling, often with inflamed skin; may form an abscess that perforates and discharges pus, or stay granulomatous.
* **Scrofula:** marked cervical nodes with **caseation** and breakdown; usually from **unpasteurized infected cow milk**.
* **Cold abscess:** chronic, without marked pain or acute inflammation.
* **Consumption:** wasting in progressive disease; the body looks "consumed".
* **Lupus vulgaris:** skin."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Primary: new host. Secondary: old bacteria wake up** *(TOM p725)*.
* **Scrofula: drink. Lung: breath** *(TOM p724-725)*.
* Mouth, films, tests and drugs are in the next topic."""),
    ], [
        _cmp("Primary versus Secondary Tuberculosis (TOM p725)", "Feature|Primary|Secondary", "Host|Previously unexposed|Compromised defense", "Mechanism|First infection|Reactivation", "Chest film|Not described|Fibronodular change in the upper lobe (TOM p726)"),
        _cmp("Scrofula versus Lupus Vulgaris (TOM p725)", "Feature|Scrofula|Lupus vulgaris", "Tissue|Cervical lymph nodes|Skin", "Route or note|Infected cow milk, lymphatic spread|Term for skin involvement"),
    ], "A body outline with arrows from an inhaled primary lung focus to blood (miliary), nodes (scrofula), spine (Pott's) and skin (lupus vulgaris).", [
        "Organism of tuberculosis?|Mycobacterium tuberculosis, rarely Mycobacterium bovis [TOM p724]",
        "Common route of primary infection?|Inhalation [TOM p724]",
        "What is miliary tuberculosis?|Blood spread with wide involvement of many organs [TOM p725]",
        "Which complication often follows acute miliary tuberculosis?|Meningitis [TOM p725]",
        "What is Pott's disease?|Tuberculosis of the spine in children [TOM p725]",
        "What is scrofula?|Tuberculosis of the cervical lymph nodes with caseation [TOM p725]",
        "Usual source of scrofula?|Unpasteurized infected cow milk [TOM p725]",
        "What is a cold abscess?|A chronic tuberculous abscess without marked pain or acute inflammation [TOM p725]",
        "What is lupus vulgaris?|Tuberculosis of the skin [TOM p725]",
        "Why is it called consumption?|The wasted body looks consumed [TOM p725]",
        "Evening rise of temperature?|0.5 to 2 F [TOM p725]",
        "Class 1 tuberculosis?|Exposure without evidence of infection, Mantoux under 5 mm [TOM p725]",
        "Class 3 tuberculosis?|Current disease with clinical and radiological evidence [TOM p725]",
        "How long may a patient stay in class 5?|Not more than 3 months [TOM p725]",
        "Special stain for the bacillus?|Ziehl-Neelsen [TOM p725]",
        "Social factors in tuberculosis?|Low income, poor hygiene, malnutrition and overcrowding [TOM p725]"]),

    _topic("tb_oral", "Oral Tuberculosis: Lesions, Radiographs, Diagnosis and Management", _LONG, [
        "Tongue is the commonest site, then palate, lips, buccal mucosa and gingiva (TOM p725).",
        "Ulcer: undermined margin, minimal induration, yellowish granular base; sentinel tubercles around it (TOM p726).",
        "Mantoux: 5 units of PPD in 0.1 mL intradermally; positive at 10 mm or more (TOM p726).",
        "Mandible more than maxilla: rarefying osteitis or osteomyelitis pattern (TOM p726).",
        "Rubber dam, little ultrasonic or high speed work, air vented outside; delay elective care if the culture is positive (TOM p726)."
    ], "A slow, painful, undermined tongue ulcer in a coughing patient needs a chest film before a scalpel (TOM p725-726).", [
        _lq([("L", "Describe the oral manifestations, diagnosis, dental considerations and management of tuberculosis."),
             ("S", "(a) Tuberculous ulcer; (b) Mantoux test; (c) Radiographic features of tuberculosis of the jaws; (d) Dental considerations in tuberculosis."),
             ("B", "(1) Sentinel tubercle; (2) Tuberculous gingivitis; (3) Predisposing local factors; (4) Tine test.")],
            [("Sentinel tubercle", "Tiny, single and multiple nodules called 'sentinel tubercle' may also be seen surrounding the ulcer", "TOM p726"),
             ("Primary oral lesion", "It develops when bacteria is directly inoculated in the oral tissue of a person who has not acquired immunity to the disease.", "TOM p725"),
             ("Tuberculosis gingivitis", "Tuberculosis gingivitis is an unusual form which may appear as diffuse, hyperemic or nodular papillary proliferation", "TOM p726")]),
        _sec("2. Why the Mouth Is Infected", """### Predisposing Factors *(TOM p725)*
* **Systemic:** lowered host resistance; increased virulence of the organism.
* **Local:** poor oral hygiene, trauma, leukoplakia, periapical granuloma, dental cyst, dental abscess, jaw fracture and periodontitis.

### Primary and Secondary Oral Lesions *(TOM p725)*

| | Primary | Secondary |
| :--- | :--- | :--- |
| **Route** | Direct inoculation; no acquired immunity | Blood, or a break in the surface; settles in the submucosa and ulcerates |
| **Site** | Gingiva, extraction socket, buccal fold | Tongue most, then palate, lips, buccal mucosa, gingiva |
| **Note** | | More frequent with **extrapulmonary** disease |"""),
        _sec("3. Oral Lesions", """### Forms *(TOM p726)*

| Form | Features |
| :--- | :--- |
| **Tubercular ulcer** | May follow an opalescent vesicle or nodule (caseation necrosis). Superficial or deep, **painful**, slowly enlarging; **undermined margin, minimum induration**; inflamed edematous surround; **yellowish granular base** |
| **Sentinel tubercles** | Tiny nodules around the ulcer |
| **Mucocutaneous junction** | Extremely shallow, granulating base, crusting and oozing; usually painful |
| **Nodular form** | Single or multiple; at first semitransparent, **pinhead size**, gray, variable consistency |
| **Miliary tubercle** | Small gray tubercle that breaks down; from miliary disease |
| **Periapical tissue and socket** | Socket filled with **tuberculous granulation tissue**: many small pink and red elevations |
| **Tuberculous gingivitis** | Diffuse, hyperemic or nodular papillary proliferation |

### Jaw and TMJ *(TOM p726)*
* **Route:** deep gingival lesion, infected socket, granuloma at the apex, or blood.
* **Effect:** diffuse osteomyelitis, more serious than periapical infection (printed "serous").
* **Symptoms:** swelling, difficulty in eating, trismus, **paresthesia of the lower lip**, regional nodes; fistulae inside or outside the mouth, often with **blue margins**.
* The TMJ may be destroyed."""),
        _sec("4. Radiographic Features", """### Chest *(TOM p726)*
* **Early:** ill-defined opacities in the **upper lobes**; fibronodular change, cavities, volume loss.
* **Advanced:** larger, widespread, may be bilateral. A **translucent area inside an opacity is a cavity**.
* **Trachea and mediastinum** are displaced **toward** the side of the lesion.

### Jaws *(TOM p726)*
* **Mandible** more than maxilla. Localized or diffuse, wide variation in size.
* **Localized:** rarefying osteitis.
* **Diffuse:** osteomyelitis pattern; scattered destruction separated by normal or near normal bone.
* **Periostitis:** new bone may be laid down."""),
        _sec("5. Diagnosis", """### Tests *(TOM p726)*
* **Sputum microscopy:** **3 samples;** the morning sample is ideal.
* **Stains:** Ziehl-Neelsen, carbolfuchsin, Kinyoun carbolfuchsin.
* **PCR:** amplifies a target region of *M. tuberculosis* complex DNA.
* **Mantoux test,** the preferred skin test: **5 tuberculin units of PPD, 0.1 mL, intradermal**. Read the **induration** in millimeters. The text asks for about 10 to 15 mm.

### Table 27.1: Tuberculin Skin Tests *(TOM p726)*

| Result | Tine test | Mantoux test |
| :--- | :--- | :--- |
| **Negative** | Under 2 mm | Under 5 mm |
| **Doubtful** | 2 to 4 mm; do Mantoux | 5 to 9 mm |
| **Positive** | 5 mm or more; do Mantoux to confirm | 10 mm or more; do further clinical testing |

### Differential Diagnosis *(TOM p726)*

| Lesion | Clue |
| :--- | :--- |
| **Syphilis** | Primary lesion is harder; spirochetes found |
| **Traumatic ulcer** | Short duration, history of trauma |
| **Sarcoidosis** | Tuberculin negative; **non-necrotizing** granuloma |
| **Lupus erythematosus** | Histology; causative agent tests negative; skin changes |
| **Leukemia** | Immature white cells; prolonged bleeding and clotting time |"""),
        _sec("6. Management", """### Drugs *(TOM p726-727)*
* **Isoniazid:** 5 mg/kg, maximum 300 mg daily; or 15 mg/kg two to three times weekly.
* **Rifampicin:** printed "10 gm/kg". **Ethambutol:** printed "25 gm/kg daily for not more than 2 months". The unit must be a misprint for mg (note added here, not in the source). Check a drug reference before use.
* **Others:** streptomycin, para-aminosalicylic acid, pyrazinamide, thiacetazone, ethionamide, cycloserine.

### Surgery *(TOM p727)*
Rare. For a persisting cavity with acid-fast positive sputum **despite 6 months** of chemotherapy: segmental resection or complete lobectomy."""),
        _sec("7. Dental Considerations", """### At the Chair *(TOM p726)*
* A **tiny droplet** of contaminated saliva may infect, mainly if inhaled by an uninfected or non-immunized person.
* Past history: evaluation by the physician.
* **Culture positive:** no dental treatment except **emergency**, with special precautions.
* Avoid aerosols: **rubber dam**, minimum ultrasonic scaling and high speed handpiece.
* Operating room air is **vented outside**, not recirculated."""),
        _sec("8. Viva Pearls & Must-Draw", """* **Undermined edge: tuberculosis. Punched out: gumma. Rolled: chancre** *(TOM p716-717, p726)*.
* **Induration is measured, not redness** *(TOM p726)*."""),
    ], [
        _cmp("Three Specific Ulcers (TOM p716-717, p726)", "Feature|Tuberculous|Chancre|Gumma", "Edge|Undermined|Rolled, raised|Punched out, vertical", "Base|Yellowish, granular|Reddish brown|Dull red granulomatous", "Pain|Painful|Painless to slight|Not stressed", "Test|Tuberculin, sputum|Serology, biopsy|Serology, silver stain"),
        _cmp("Tine versus Mantoux Test (TOM p726)", "Result|Tine|Mantoux", "Negative|Under 2 mm|Under 5 mm", "Doubtful|2 to 4 mm|5 to 9 mm", "Positive|5 mm or more|10 mm or more"),
    ], "A tongue in section with an undermined ulcer, yellow granular base and sentinel tubercles, beside a forearm with the Mantoux induration measured in millimeters.", [
        "Commonest oral site of tuberculosis?|The tongue [TOM p725]",
        "Sites of primary oral tuberculosis?|Gingiva, extraction socket and buccal fold [TOM p725]",
        "Margin of a tuberculous ulcer?|Undermined with minimum induration [TOM p726]",
        "Base of a tuberculous ulcer?|Yellowish and granular [TOM p726]",
        "What are sentinel tubercles?|Tiny nodules around the ulcer [TOM p726]",
        "What fills a tuberculous socket?|Tuberculous granulation tissue with many small pink and red elevations [TOM p726]",
        "Color of the fistula margins in jaw tuberculosis?|Often blue [TOM p726]",
        "Which jaw is affected more?|The mandible [TOM p726]",
        "Earliest chest film change?|Ill-defined opacity in the upper lobes [TOM p726]",
        "To which side is the trachea displaced?|Toward the side of the lesion [TOM p726]",
        "How many sputum samples are needed?|Three, morning sample ideal [TOM p726]",
        "Dose and volume in the Mantoux test?|5 tuberculin units of PPD in 0.1 mL intradermally [TOM p726]",
        "Positive Mantoux in Table 27.1?|10 mm or more [TOM p726]",
        "Positive tine test?|5 mm or more, confirmed by Mantoux [TOM p726]",
        "How is sarcoidosis separated?|Tuberculin negative with non-necrotizing granulomas [TOM p726]",
        "Dose of isoniazid?|5 mg/kg, maximum 300 mg daily [TOM p726]",
        "When is elective dental care refused?|When the culture is positive [TOM p726]",
        "How are aerosols kept down?|Rubber dam and minimum ultrasonic and high speed use [TOM p726]",
        "When is lung surgery considered?|Persisting cavity with positive sputum despite 6 months of chemotherapy [TOM p727]"]),

    _topic("actinomycosis", "Actinomycosis", _LONG, [
        "Chronic granulomatous, suppurative and fibrous disease; anaerobic, gram positive, non-acid fast Actinomyces israelii (TOM p727).",
        "Cervicofacial is the commonest form: adult males, submandibular region (TOM p727).",
        "Painless indurated mass, trismus, purplish skin, many sinuses, sulfur granules (TOM p727).",
        "Film: cyst-like radiolucency or scattered destruction; a socket that stays dark in dense bone (TOM p728).",
        "Surgery with long penicillin; tetracycline 500 mg four times a day for 6 months if allergic (TOM p728)."
    ], "Several sinuses in hard purplish skin below the jaw, with yellow grains in the pus: actinomycosis (TOM p727-728).", [
        _lq([("L", "Describe the etiology, types, clinical and radiographic features and management of actinomycosis."),
             ("S", "(a) Cervicofacial actinomycosis; (b) Sulfur granules and ray fungus; (c) Two-fold therapy of actinomycosis."),
             ("B", "(1) Central and peripheral forms; (2) Why antibiotics penetrate poorly; (3) Radiographic first sign.")],
            [("Actinomycosis", "It is a chronic granulomatous suppurative and fibrous type of disease caused by anaerobic, gram +ve, non-acid fast bacteria.", "TOM p727"),
             ("Ray fungus appearance", "Round or lobulated colony meshwork of filaments stained with hematoxylin and peripheral club-shaped ends of filaments stain with eosin.", "TOM p727")]),
        _sec("2. Etiology and Classification", """### Organisms *(TOM p727)*
* ***Actinomyces israelii***, *A. naeslundii* (printed "nasalundi"), *A. viscosus* and *A. odontolyticus*.
* Considered **transitional between bacteria and fungi**. The name was given by **Harz** for the "ray-like appearance" in the granule.

### Classification *(TOM p727)*

| Type | Meaning |
| :--- | :--- |
| **Cervicofacial** | Face and neck |
| **Abdominal** | Serious form |
| **Pulmonary** | Pleural invasion, empyema |
| **Cutaneous** | Subcutaneous swelling |
| **Central** | From the tooth or its membrane, with radiographic change |
| **Peripheral** | From soft tissue, without bone involvement |

### Predisposing Factors *(TOM p727)*
* **Breach of the mucosa** by trauma or surgery is needed for most infections.
* The infection is **endogenous**: plaque, calculus or gingival debris contaminate relatively deep wounds. Carious teeth help.
* Secondary bacterial invasion; hypersensitivity."""),
        _sec("3. Clinical Features", """### Cervicofacial Form *(TOM p727)*
* **Most common type;** adult males.
* **Site:** submandibular most often; cheek, masseter region and parotid too. Spreads by direct extension.
* **First sign:** a palpable, **painless, indurated mass**.
* **Trismus** is common **before pus forms**.
* **Fistulae and sinuses:** surrounding skin **purplish**, adjacent tissue **doughy**.
* **Sulfur granules** in a yellow fluid from hard tumor-like swellings that break down.

### Other Forms *(TOM p727)*

| Form | Cause | Features |
| :--- | :--- | :--- |
| **Abdominal** | Trauma from surgery, fish bone or chicken bone | Fever, chills, vomiting; liver and spleen; palpable mass; intestinal signs later |
| **Pulmonary** | Not stated | Fever, chills, productive cough, pleural pain; empyema, sinus |
| **Subcutaneous** | Traumatic transplantation, usually **human bites** | Swelling softens and ruptures through sinuses; may burrow into bone |"""),
        _sec("4. Oral Manifestations", """### In and Around the Mouth *(TOM p727-728)*
* Enters through the mucosa; stays local or spreads to **salivary glands, bone or skin**.
* Swelling, induration and abscesses that discharge **sulfur granules** through purple-red skin.
* Sinuses heal, but **new abscesses** keep forming.
* **Non-healing socket**, exuberant granulation tissue, periosteal thickening of the alveolus.
* **Periapical granuloma.** Facial disfigurement. Maxilla and mandible may be infected.
* **Tongue:** painful nodule that ulcerates; untreated, the tongue may become **fixed**.
* **Osteomyelitis** with periodontal infection and non-vital teeth."""),
        _sec("5. Radiographic Features and Diagnosis", """### Film *(TOM p728)*
* **Cyst-like:** well-defined radiolucency with a cortical lining of dense bone.
* **Lamina dura** deficient at the apex.
* **Rarefying osteitis:** scattered destruction separated by normal or sclerosed bone.
* **Socket that stays radiolucent** with denser bone around it may be the **first sign**.

### Diagnosis *(TOM p727-728)*
* **Clinical:** sulfur granules, fistula, sinus and fever.
* **Laboratory:** **ray fungus** (printed "key fungus"): filaments take hematoxylin, the club-shaped ends take eosin."""),
        _sec("6. Management", """### Two-fold Therapy *(TOM p728)*
Necrosis and scar tissue around the abscess cut down the blood supply, so antibiotics penetrate poorly. **Antibiotics and surgery** are both needed.
1. **Surgery:** remove the lesion and debride the surrounding area.
2. **Penicillin:** 3 to 4 million IV every 4 hours for **2 to 4 weeks**.
3. Then penicillin 0.5 to 12 gm four times a day for **4 to 6 weeks** (as printed; the upper figure is doubtful).
4. **Allergy:** tetracycline 500 mg orally four times a day for **6 months**.
5. **Others:** cephalosporin, clindamycin, lincomycin."""),
        _sec("7. Viva Pearls & Must-Draw", """* **Bacterium that behaves like a fungus** *(TOM p727)*.
* **Granules: hematoxylin center, eosin clubs** *(TOM p727)*.
* **It spreads through tissue, not along planes of nodes:** direct extension *(TOM p727)*."""),
    ], [
        _cmp("Actinomycosis versus Tuberculosis of the Neck (TOM p725, p727)", "Feature|Actinomycosis|Tuberculosis", "Tissue|Soft tissue, direct extension|Lymph nodes", "Mass|Painless, indurated|Tender, caseating", "Pus|Sulfur granules|Caseous", "Stain|Gram positive, non-acid fast|Acid fast"),
        _cmp("Central versus Peripheral Actinomycosis (TOM p727)", "Feature|Central|Peripheral", "Origin|Tooth or its membrane|Soft tissues", "Bone|Radiographic changes|Not involved"),
    ], "A sulfur granule with a hematoxylin blue mesh and eosin red clubs at the rim, beside a jaw with several sinuses in purplish skin.", [
        "Commonest organism of actinomycosis?|Actinomyces israelii [TOM p727]",
        "Who named Actinomyces and why?|Harz, for the ray-like appearance in the granule [TOM p727]",
        "Staining of the organism?|Gram positive, non-acid fast, anaerobic [TOM p727]",
        "Commonest form?|Cervicofacial [TOM p727]",
        "Most frequent site?|Submandibular region [TOM p727]",
        "First sign of cervicofacial actinomycosis?|A palpable painless indurated mass [TOM p727]",
        "What are sulfur granules?|Yellow colonies of the organism in the discharge [TOM p727]",
        "Color of skin around the fistula?|Purplish [TOM p727]",
        "How do the granules stain?|Central filaments with hematoxylin, peripheral clubs with eosin [TOM p727]",
        "Usual cause of subcutaneous actinomycosis?|Human bites [TOM p727]",
        "What must happen before infection?|A breach in the mucosa by trauma or surgery [TOM p727]",
        "First radiographic sign?|A persistently radiolucent socket with denser bone around it [TOM p728]",
        "What can the bone lesion resemble?|A dental cyst [TOM p728]",
        "What happens to the lamina dura?|It is deficient at the apex [TOM p728]",
        "Why is surgery needed with antibiotics?|Necrosis and scar reduce blood supply and drug penetration [TOM p728]",
        "Drug of choice?|Penicillin [TOM p728]",
        "Treatment in penicillin allergy?|Tetracycline 500 mg four times a day for 6 months [TOM p728]"]),

    _topic("noma", "Noma (Cancrum Oris)", _SHORT, [
        "Rapidly spreading gangrene of oral and facial tissues in debilitated or undernourished persons (TOM p728).",
        "Fusobacterium necrophorum; from nomein, to devour (TOM p728).",
        "Mostly children; starts as small gingival ulcers, then blackening of the skin (TOM p728).",
        "Foul odor, line of demarcation, slough and a perforating wound; jaws may be exposed (TOM p728-729).",
        "Fluids, blood, penicillin, then reconstructive surgery (TOM p729)."
    ], "A malnourished child after measles, with foul breath and a dark spot on the cheek, is an emergency: correct fluids first (TOM p728-729).", [
        _lq([("L", "Describe the etiology, clinical features and management of noma."),
             ("S", "(a) Noma (TB); (b) Predisposing factors of noma."),
             ("B", "(1) Meaning of noma; (2) Noma neonatorum; (3) Causes of death in noma.")],
            [("Noma", "It is rapidly spreading gangrene of oral and facial tissues occurring usually in debilitated or nutritionally deficient person.", "TOM p728"),
             ("Noma neonatorum", "It arise in first month of low birth weight infants who are having malnutrition.", "TOM p729")], _BOOK),
        _sec("2. Etiology", """### Names and Organism *(TOM p728)*
* Also **cancrum oris, gangrenous stomatitis, necrotizing stomatitis**.
* From **nomein**, to devour or eat greedily.
* Organism: ***Fusobacterium necrophorum***.

### Predisposing Factors *(TOM p728)*
* **Poverty** and undernourishment.
* **Debilitating disease:** diphtheria, dysentery, measles, pneumonia, scarlet fever, syphilis, tuberculosis, blood dyscrasias.
* **Injury:** excessive mechanical injury.
* **Poor oral hygiene. AIDS.**
* **Others:** leukemia, sickle cell trait, stress, chemotherapeutic agents."""),
        _sec("3. Clinical Features", """### Course *(TOM p728-729)*
1. **Age:** chiefly children; adults when malnourished.
2. **Site:** areas of stagnation, around a fixed bridge or crown.
3. **Necrotizing ulcerative mucositis:** small gingival ulcers spread fast to jaws, lips and cheeks.
4. **Blackening of the skin** marks the start of gangrene.
5. Skin inflamed, edematous, finely necrotic, with a **line of demarcation** between healthy and dead tissue.
6. **Advanced:** **blue-black** skin; the slough separates and leaves a **perforating wound**. Large masses fall away and **expose the jaws**.
* **Symptoms:** foul odor, high temperature, secondary infection.

### Noma Neonatorum *(TOM p729)*
First month of life, low birth weight, malnourished: lips, nose, mouth and **anal area**.

### Complications *(TOM p728-729)*
Pneumonia, diarrhea, septicemia, toxemia; may be fatal."""),
        _sec("4. Diagnosis and Differential Diagnosis", """### Diagnosis *(TOM p729)*
Blue-black skin with sloughing tissue.

### Compare *(TOM p717, p728; ANUG is in the gingival chapter)*
* **Gumma:** punched out palate, slow, positive serology.
* **Acute necrotizing gingivitis:** stays on the gingiva; noma crosses to cheek and lip."""),
        _sec("5. Management", """### Order of Care *(TOM p729)*
1. **Parenteral fluid urgently** for dehydration and electrolyte balance.
2. **Blood transfusion;** the patient is usually anemic and toxic.
3. **Penicillin,** the drug of choice; sulfonamides also work well; gentamicin and clindamycin are used.
4. **Reconstructive surgery** later."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Fluid, blood, penicillin, repair:** the four steps *(TOM p729)*.
* **Line of demarcation separates living from dead tissue** *(TOM p728)*."""),
    ], [
        _cmp("Noma versus Tertiary Syphilis (TOM p717, p728-729)", "Feature|Noma|Gumma", "Patient|Malnourished child|Adult, years after infection", "Speed|Rapid|Slow granuloma, then rapid necrosis", "Site|Gingiva to cheek and lip|Midline of the palate", "Smell and fever|Foul odor, high fever|Not described"),
    ], "A child's face with a blue-black patch on the cheek, a line of demarcation and exposed teeth through the perforation; four treatment steps beside it.", [
        "Other names for noma?|Cancrum oris, gangrenous stomatitis and necrotizing stomatitis [TOM p728]",
        "Meaning of the word nomein?|To devour or eat greedily [TOM p728]",
        "Causative organism?|Fusobacterium necrophorum [TOM p728]",
        "Who is mainly affected?|Malnourished children [TOM p728]",
        "Which childhood fever commonly precedes it?|Measles [TOM p728]",
        "How does noma begin in the mouth?|As small ulcers of the gingival mucosa that spread rapidly [TOM p728]",
        "What marks the start of gangrene?|Blackening of the skin [TOM p728]",
        "Color of the skin in the advanced stage?|Blue-black [TOM p728]",
        "What is noma neonatorum?|Noma in the first month of life in low birth weight malnourished infants [TOM p729]",
        "Fatal complications?|Pneumonia, diarrhea and septicemia [TOM p729]",
        "First step of treatment?|Parenteral fluid for dehydration and electrolytes [TOM p729]",
        "Why is blood given?|The patient is usually anemic and toxic [TOM p729]",
        "Drug of choice?|Penicillin [TOM p729]",
        "Final stage of treatment?|Reconstructive surgery [TOM p729]"]),

    _topic("scarlet_fever", "Scarlet Fever", _SHORT, [
        "Group A beta-hemolytic streptococci with erythrogenic toxin; children, winter (TOM p729).",
        "Rash on the 2nd or 3rd day: sunburn with goose pimples; Pastia's line (TOM p729).",
        "White strawberry tongue first, red raspberry tongue later (TOM p729).",
        "Flushed cheeks with circumoral pallor (TOM p729).",
        "Penicillin; complications include rheumatic fever and glomerulonephritis (TOM p729-730)."
    ], "White coat with red knobs, then a bare red tongue: strawberry before raspberry (TOM p729).", [
        _lq([("L", "Describe scarlet fever with its oral manifestations."),
             ("S", "(a) Oral manifestation of scarlet fever (TB)."),
             ("B", "(1) Strawberry tongue; (2) Raspberry tongue; (3) Pastia's line; (4) Circumoral pallor.")],
            [("White strawberry tongue", "Tongue exhibits white coating, and fungiform papillae are edematous and hyperemic, projecting above the surface as small red knobs and it is called as 'strawberry tongue'", "TOM p729"),
             ("Red raspberry tongue", "Coating of tongue is soon lost, beginning at the tip and lateral margins and the organ becomes deep red, glistening and smooth, except for swollen hyperemic papilla. The tongue in this phase is called as 'raspberry tongue'", "TOM p729")], _BOOK),
        _sec("2. Etiology", """### Cause *(TOM p729)*
**Group A beta-hemolytic streptococci** that make **erythrogenic toxins**. Mainly children, in winter months."""),
        _sec("3. Clinical Features", """### General *(TOM p729)*
* **Incubation:** 1 to 7 days.
* Severe pharyngitis and tonsillitis, chills, fever, vomiting. Throat highly erythematous, often with exudate. Regional nodes tender.

### Rash *(TOM p729)*
* Diffuse, bright scarlet to dusky red, on the **second or third day**: **"sunburn with goose pimples"**.
* More intense in pressure areas and skin folds. **Pastia's line:** a transverse red streak.
* Fades after **3 to 4 days**.
* **Mechanism:** toxin injures the vascular endothelium; small vessels dilate."""),
        _sec("4. Oral Manifestations", """### Stomatitis Scarlatina *(TOM p729)*
* **Palate:** congested; may ulcerate.
* **Face:** temporal region and cheeks flushed, with **circumoral pallor**.
* **White strawberry tongue:** white coat; fungiform papillae stand up as small red knobs.
* **Red raspberry tongue:** coat is lost from the **tip and lateral margins**; deep red, glistening, smooth, with swollen papillae.
* **Teeth:** hypoplasia of permanent teeth if the disease occurs during development."""),
        _sec("5. Complications and Differential Diagnosis", """### Complications *(TOM p729)*
* **Hypersensitivity** to the toxins, or bacterial dissemination.
* **Systemic:** peritonsillar abscess, rhinitis, sinusitis, otitis media, mastoiditis, meningitis, pneumonia, **glomerulonephritis, rheumatic fever**, arthritis.
* **Oral:** cancrum oris, perforation of the palate, osteomyelitis, TMJ involvement.

### Differential Diagnosis *(TOM p730)*

| Condition | Clue |
| :--- | :--- |
| **Pernicious anemia** | Tongue not as red as in scarlet fever |
| **Atrophic glossitis of vitamin deficiency** | In scarlet fever, throat swab grows hemolytic streptococci and **antistreptolysin-O titer** is raised |"""),
        _sec("6. Management", """### Drugs *(TOM p730)*
**Penicillin** is the drug of choice. Erythromycin, tetracycline and chloramphenicol also act."""),
        _sec("7. Viva Pearls & Must-Draw", """* **Strawberry: coat present. Raspberry: coat gone** *(TOM p729)*.
* **The face is red, the area round the mouth is pale** *(TOM p729)*."""),
    ], [
        _cmp("Strawberry versus Raspberry Tongue (TOM p729)", "Feature|White strawberry|Red raspberry", "Coating|Present, white|Lost from tip and margins", "Surface|Red knobs through the coat|Deep red, glistening, smooth", "Papillae|Edematous, hyperemic|Still swollen", "Time|First|Later"),
    ], "Two tongues side by side: white coat with red knobs, then a smooth deep red tongue with swollen papillae; a face with circumoral pallor below.", [
        "Cause of scarlet fever?|Group A beta-hemolytic streptococci producing erythrogenic toxin [TOM p729]",
        "Season and age?|Winter, children [TOM p729]",
        "Incubation period?|1 to 7 days [TOM p729]",
        "When does the rash appear?|On the second or third day [TOM p729]",
        "What is the rash compared with?|Sunburn with goose pimples [TOM p729]",
        "What is Pastia's line?|A transverse red streak of the rash [TOM p729]",
        "When does the rash fade?|After 3 to 4 days [TOM p729]",
        "What is circumoral pallor?|A pale area around the mouth in a flushed face [TOM p729]",
        "Describe the strawberry tongue.|White coating with red swollen fungiform papillae [TOM p729]",
        "Describe the raspberry tongue.|Deep red, glistening and smooth with swollen papillae after the coat is lost [TOM p729]",
        "Where does the coating disappear first?|At the tip and lateral margins [TOM p729]",
        "Effect on developing teeth?|Hypoplasia of permanent teeth [TOM p729]",
        "Two late streptococcal complications?|Glomerulonephritis and rheumatic fever [TOM p729]",
        "Which titer is raised?|Antistreptolysin-O [TOM p730]",
        "Drug of choice?|Penicillin [TOM p730]"]),

    _topic("diphtheria", "Diphtheria", _LONG, [
        "Corynebacterium diphtheriae, the Klebs-Loeffler bacillus; gram positive; droplets or contact (TOM p730).",
        "Leathery blue-white pseudomembrane of bacteria, epithelium, macrophages and fibrin (TOM p730).",
        "Exotoxin harms heart, muscle, kidney, nerves and adrenals (TOM p730).",
        "Bull neck; membrane leaves a raw bleeding surface; soft palate paralysis in the 3rd to 5th week (TOM p730).",
        "Antitoxin 10,000 to 100,000 units by severity, with penicillin or erythromycin; toxoid prevents (TOM p730)."
    ], "Do not pull at a gray membrane on the tonsil to clean it. It bleeds, and that sign is the diagnosis (TOM p730).", [
        _lq([("L", "Describe the etiology, pathogenesis, clinical and oral features and management of diphtheria."),
             ("S", "(a) Diphtheritic membrane; (b) Antitoxin therapy; (c) Complications of diphtheria."),
             ("B", "(1) Bull neck; (2) Klebs-Loeffler bacillus; (3) Soft palate paralysis in diphtheria.")],
            [("Diphtheria", "It is an acute contagious disease caused by gram +ve bacillus Corynebacterium diphtheriae, also called as Klebs-Loeffler bacillus.", "TOM p730")]),
        _sec("2. Pathogenesis", """### Steps *(TOM p730)*
1. **Entry:** upper respiratory tract; rarely skin, genitalia, eye and middle ear. Droplets or direct contact.
2. Bacilli settle on the mucosa: inflammation and necrosis.
3. **Primary area:** thick, firm, leathery, **blue-white pseudomembrane** of bacteria, necrotic epithelium, macrophages and fibrin, with a narrow zone of inflammation.
4. **Exotoxin** spreads by blood to **heart, muscle, kidney, peripheral nerves and adrenal glands**.
5. **Death:** heart failure, airway obstruction by edema, or the toxin."""),
        _sec("3. Clinical Features", """### General *(TOM p730)*
* **Children**, fall and winter. **Incubation two days.**
* Listlessness, malaise, headache, fever, occasional vomiting, then sore throat.
* Mild redness and edema of the pharynx; cervical nodes. **Bull neck:** swelling of the neck.
* **Nose:** liquids regurgitate because the soft palate is paralyzed.
* **Larynx:** edema and pseudomembrane; mechanical obstruction and typical **croup**.
* **Nerves:** generalized polyneuritis with weakness; paresthesia in the next 10 to 14 days.

### Complications *(TOM p730)*
Myocarditis, polyneuritis, acute nephritis (printed "intestinal nephritis")."""),
        _sec("4. Oral Manifestations", """### Membrane and Palate *(TOM p730)*
* Patchy **diphtheritic membrane** begins on the **tonsils**, enlarges and becomes confluent. Thick and grayish.
* **Adherent:** leaves a raw bleeding surface on removal.
* **Soft palate paralysis:** temporary, usually in the **3rd to 5th week**; clears in a few weeks or months."""),
        _sec("5. Diagnosis and Differential Diagnosis", """### Diagnosis *(TOM p730)*
Bull neck, sore throat and edematous larynx.

### Differential Diagnosis *(TOM p730)*

| Condition | Clue |
| :--- | :--- |
| **Herpes simplex** | Small blisters, shallow ulcers, prodrome; no patch on the soft palate |
| **Hand-foot-mouth disease** | Nausea, diarrhea, fever; lesions of mouth, hands and feet together; no patch |
| **Tularemia** | Grayish white membrane simulates diphtheria; contact with rabbits *(TOM p731)* |"""),
        _sec("6. Management and Prevention", """### Treatment *(TOM p730)*
* **Isolation and bed rest.**
* **Antitoxin** by severity:

| Severity | Units |
| :--- | :--- |
| **Mild** | 10,000 to 20,000 |
| **Moderate** | 20,000 to 40,000 |
| **Severe** | 50,000 to 100,000 |

* **Penicillin and erythromycin** along with the antitoxin.

### Prevention *(TOM p730)*
Active immunization with **diphtheria toxoid**."""),
        _sec("7. Viva Pearls & Must-Draw", """* **The bacteria stay in the throat; the toxin travels** *(TOM p730)*.
* **Antitoxin treats, toxoid prevents** *(TOM p730)*."""),
    ], [
        _cmp("Antitoxin versus Toxoid (TOM p730)", "Feature|Antitoxin|Toxoid", "Use|Treatment|Prevention", "Immunity|Given ready made (extra)|Active immunization"),
        _cmp("Diphtheria versus Herpes Simplex (TOM p730)", "Feature|Diphtheria|Herpes simplex", "Lesion|Thick grayish membrane|Small blisters, shallow ulcers", "Start|Tonsils|After prodromal symptoms", "Soft palate patch|Present|Absent"),
    ], "An open mouth with a gray membrane across the tonsils and a raw bleeding edge, and arrows of toxin to heart, kidney and nerve.", [
        "Organism of diphtheria?|Corynebacterium diphtheriae, the Klebs-Loeffler bacillus [TOM p730]",
        "Mode of spread?|Droplet infection or direct contact [TOM p730]",
        "Incubation period?|Two days [TOM p730]",
        "Composition of the pseudomembrane?|Bacteria, necrotic epithelium, macrophages and fibrin [TOM p730]",
        "Which organs does the exotoxin reach?|Heart, muscle, kidney, peripheral nerves and adrenal glands [TOM p730]",
        "What is bull neck?|Swelling of the neck in diphtheria [TOM p730]",
        "Where does the oral membrane begin?|On the tonsils [TOM p730]",
        "What happens when the membrane is removed?|A raw bleeding surface is left [TOM p730]",
        "When does soft palate paralysis occur?|Usually in the 3rd to 5th week [TOM p730]",
        "Why do liquids come out of the nose?|Soft palate paralysis [TOM p730]",
        "Causes of death?|Heart failure, airway obstruction or the toxin [TOM p730]",
        "Antitoxin dose in severe cases?|50,000 to 100,000 units [TOM p730]",
        "Antitoxin dose in mild cases?|10,000 to 20,000 units [TOM p730]",
        "How is diphtheria prevented?|Active immunization with diphtheria toxoid [TOM p730]",
        "Laryngeal sign?|Croup from mechanical obstruction [TOM p730]"]),

    _topic("cat_scratch", "Cat Scratch Disease", _SHORT, [
        "Most common cause of chronic regional lymphadenopathy (TOM p730).",
        "Bartonella henselae, first named Rochalimaea henselae (TOM p730).",
        "Scratch or bite, papule or vesicle, then painful nodes in 1 to 3 weeks that may soften (TOM p730-731).",
        "Parinaud: conjunctival granuloma with preauricular node (TOM p731).",
        "Three of four criteria; self-limiting; erythromycin first choice (TOM p731)."
    ], "A child with a tender soft node near the jaw and healthy teeth: look for a scratch and ask about a cat (TOM p730-731).", [
        _lq([("L", "Not usually set as a long essay; use in a differential diagnosis of cervical lymphadenopathy."),
             ("S", "(a) Cat scratch disease; (b) Diagnostic criteria of cat scratch disease."),
             ("B", "(1) Oculoglandular syndrome of Parinaud; (2) Organism of cat scratch disease; (3) How the node is aspirated.")],
            [("Oculoglandular syndrome of Parinaud", "It consists of conjunctival granuloma with pre-auricular lymphadenopathy.", "TOM p731")]),
        _sec("2. Etiology", """### Cause *(TOM p730)*
* Also **cat scratch fever**.
* TOM first says the agent is **unknown**, with viral and bacterial agents proposed, then names ***Bartonella henselae***, earlier *Rochalimaea henselae*.
* Follows a break in the skin from the **scratch or bite of a household cat**.
* Any age; mostly children and young adults."""),
        _sec("3. Clinical Features", """### Course *(TOM p731)*
1. **Incubation:** 3 to 14 days.
2. **Early:** low-grade fever, headache, chills, nausea, malaise, abdominal pain.
3. **Site of injury:** indolent papule or vesicle.
4. **Lymphadenitis in 1 to 3 weeks:** painful nodes, several centimeters; skin may be inflamed. They become **soft and fluctuant** from necrosis and suppuration, and may last **1 to 6 months**.

### Dental Interest *(TOM p731)*
* **Preauricular, submaxillary or cervical** nodes.
* **Parotid pain** when the scratch is in the parotid area.
* **Oculoglandular syndrome of Parinaud:** touching fur wet with cat saliva, then the eye.

### Others *(TOM p731)*
Non-pruritic macular or maculopapular rash, thrombocytopenia, pneumonia, conjunctivitis, grand mal seizure."""),
        _sec("4. Diagnostic Criteria", """### Three of Four *(TOM p731)*
1. **Contact with a cat**, with a scratch and a dermal or ocular lesion.
2. **Negative results** for other causes of lymphadenopathy.
3. **Characteristic histopathology** with staining of pleomorphic bacilli.
4. **Positive skin test** (no longer widely used)."""),
        _sec("5. Management", """### Treatment *(TOM p731)*
* Benign and **self-limiting**; analgesic for symptoms.
* **Erythromycin** first; doxycycline is another choice.
* **Aspirate** the node with the needle tunneled **laterally**."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Node without a dental cause: ask about a cat** *(TOM p730-731)*.
* **Three of four criteria** *(TOM p731)*."""),
    ], [
        _cmp("Cat Scratch Node versus Tuberculous Node (TOM p725, p731)", "Feature|Cat scratch|Tuberculosis", "Start|1 to 3 weeks after a scratch|Slow", "Course|Self-limiting, 1 to 6 months|Caseation, breakdown, sinus", "Clue|Papule at the scratch|Cough, positive Mantoux", "Treatment|Analgesic, erythromycin|Antituberculous drugs"),
    ], "A hand with a scratch and papule, an arrow to an enlarged soft node at the angle of the jaw, and a needle entering it from the side.", [
        "Commonest cause of chronic regional lymphadenopathy?|Cat scratch disease [TOM p730]",
        "Organism?|Bartonella henselae [TOM p730]",
        "Earlier name of the organism?|Rochalimaea henselae [TOM p730]",
        "Who is mainly affected?|Children and young adults [TOM p730]",
        "Incubation period?|3 to 14 days [TOM p731]",
        "When does lymphadenitis appear?|Within one to three weeks [TOM p731]",
        "How long may the nodes last?|One to six months [TOM p731]",
        "Why do the nodes become fluctuant?|Necrosis and suppuration [TOM p731]",
        "Which nodes matter to the dentist?|Preauricular, submaxillary and cervical [TOM p731]",
        "What is Parinaud's oculoglandular syndrome?|Conjunctival granuloma with preauricular lymphadenopathy [TOM p731]",
        "How many criteria are needed?|Three of four [TOM p731]",
        "First choice antibiotic?|Erythromycin [TOM p731]",
        "How is the node aspirated?|With the needle tunneled laterally [TOM p731]"]),

    _topic("tularemia", "Tularemia", _SHORT, [
        "Rabbit fever: Francisella tularensis, gram negative; rabbits, muskrats, ground squirrels (TOM p731).",
        "Five types: cutaneous, ophthalmic, pleuropulmonary, oral, abdominal (TOM p731).",
        "One skin sore becomes a suppurative ulcer with painful, large nodes (TOM p731).",
        "Mouth: from infected meat; painful shallow ulcers and a diphtheria-like membrane (TOM p731).",
        "Rising agglutination titer; streptomycin and tetracycline (TOM p731)."
    ], "A gray throat membrane in a rabbit hunter is tularemia until diphtheria is proved: ask what the patient handled and ate (TOM p731).", [
        _lq([("L", "Not usually set as a long essay."),
             ("S", "(a) Tularemia and its oral manifestations."),
             ("B", "(1) Rabbit fever; (2) Types of tularemia; (3) Tests for tularemia.")]),
        _sec("2. Etiology and Types", """### Cause *(TOM p731)*
* ***Francisella tularensis***, a gram negative bacillus. Also called **rabbit fever**.
* From infected rabbits, muskrats, ground squirrels and other rodents.

### Types *(TOM p731)*
Cutaneous, ophthalmic, pleuropulmonary, oral and abdominal."""),
        _sec("3. Clinical Features", """### General *(TOM p731)*
* **Incubation:** up to seven days.
* Sudden headache, nausea, **bony pain**, profuse sweating, vomiting, chills, fever.
* **Suppurative ulcer** from a single cut or sore on the skin.
* Lymphatics swollen and painful; nodes remarkably enlarged.
* **Eyes:** conjunctivitis.
* **Complications:** pneumonia and pleuritis."""),
        _sec("4. Oral Manifestations", """### In the Mouth *(TOM p731)*
* **Cause:** usually **eating infected meat**.
* **Site:** soft palate, tongue, gingiva and angle of the mouth.
* **Severe pain** is the major complaint.
* Shallow ulcer with a whitish fibrinous pseudomembrane. Tonsil, posterior pharynx, soft palate, base of tongue and buccal mucosa may carry a **grayish white membrane like diphtheria**.
* Generalized stomatitis. Submaxillary and cervical nodes tender, enlarged, may suppurate."""),
        _sec("5. Diagnosis", """### Tests *(TOM p731)*
* **Agglutination test:** rising antibody titer.
* **Skin test:** extract of *F. tularensis*; delayed hypersensitivity in the 1st or 2nd week."""),
        _sec("6. Management, Viva Pearls & Must-Draw", """### Drugs *(TOM p731)*
**Streptomycin and tetracycline**, alone or together.

### Pearls
* **Rabbit contact and a membrane** *(TOM p731)*.
* **The skin has one ulcer; the nodes are very large** *(TOM p731)*."""),
    ], [
        _cmp("Tularemia versus Diphtheria (TOM p730-731)", "Feature|Tularemia|Diphtheria", "Organism|Gram negative Francisella tularensis|Gram positive Corynebacterium diphtheriae", "Source|Rabbits, infected meat|Droplets from a patient", "Pain|Severe|Sore throat", "Treatment|Streptomycin, tetracycline|Antitoxin, penicillin"),
    ], "A rabbit, a hand with one ulcer and a large node above it, and an open mouth with a gray membrane.", [
        "Another name for tularemia?|Rabbit fever [TOM p731]",
        "Causative organism?|Francisella tularensis [TOM p731]",
        "Gram reaction?|Gram negative bacillus [TOM p731]",
        "Animal sources?|Rabbits, muskrats and ground squirrels [TOM p731]",
        "Name the five types.|Cutaneous, ophthalmic, pleuropulmonary, oral and abdominal [TOM p731]",
        "Incubation period?|Up to seven days [TOM p731]",
        "Typical skin lesion?|A single suppurative ulcer [TOM p731]",
        "How does oral infection occur?|Eating infected meat [TOM p731]",
        "Main oral complaint?|Severe pain [TOM p731]",
        "Which disease does the oral membrane simulate?|Diphtheria [TOM p731]",
        "Serological test?|Agglutination test with a rising titer [TOM p731]",
        "Drugs of choice?|Streptomycin and tetracycline [TOM p731]",
        "Two complications?|Tularemic pneumonia and pleuritis [TOM p731]"]),

    _topic("tetanus", "Tetanus (Lock Jaw)", _LONG, [
        "Clostridium tetani: anaerobic, gram positive; tetanospasmin (TOM p731).",
        "Local, generalized, cephalic, neonatal and chronic forms (TOM p732).",
        "Rigid muscles of mastication are usually the first sign (TOM p732).",
        "Risus sardonicus and opisthotonos; death from respiratory failure (TOM p732).",
        "Immunoglobulin or 20,000 IU antitoxin, penicillin G 1,000,000 units every 6 hours for 10 days, diazepam (TOM p732)."
    ], "Trismus without a dental cause, in a young man with a recent wound, is tetanus until excluded. The jaw locks first (TOM p732).", [
        _lq([("L", "Describe the pathogenesis, types, clinical and oral features and management of tetanus."),
             ("S", "(a) Risus sardonicus; (b) Types of tetanus; (c) Tetanus neonatorum; (d) Treatment of tetanus."),
             ("B", "(1) Lock jaw; (2) Opisthotonos; (3) Tetanospasmin; (4) Cephalic tetanus.")],
            [("Tetanus", "It is a disease of nervous system characterized by intense activity of motor neurons and resulting in severe muscle spasm.", "TOM p731"),
             ("Risus sardonicus", "Rigidity of facial muscles may occur, producing the typical 'risus sardonicus'. In this, corners of mouth are drawn back with protruded lip, wrinkling of forehead is not possible", "TOM p732"),
             ("Local tetanus", "Muscle spasm at the site of entry is known as local tetanus", "TOM p732")]),
        _sec("2. Etiology and Pathogenesis", """### Steps *(TOM p731-732)*
1. Spores of ***Clostridium tetani*** (anaerobic, gram positive) germinate **without oxygen**.
2. They make the exotoxins **tetanospasmin** and hemolysin (printed "hemolysis").
3. Toxins reach the **brainstem and anterior horn** of the spinal cord by the blood.
4. Muscle tone and rigidity rise: spasm and convulsion.

### Transmission *(TOM p732)*
* The most trivial injury; contaminated soil, dust or **wood splinters**.
* Intravenous drug users.
* **Tetanus neonatorum:** cut umbilical cord or circumcision wound with unclean instruments or dressing."""),
        _sec("3. Types and Clinical Features", """### Five Forms *(TOM p732)*

| Form | Features |
| :--- | :--- |
| **Local** | Spasm near the entry; may become generalized; mortality **under 1 percent** |
| **Generalized** | All somatic muscles: **opisthotonos** (arched spine); reflex spasms after stimuli; raised temperature |
| **Cephalic** | Wounds of head and neck; cranial nerve palsy, most often the **7th** |
| **Neonatal** | Incubation **3 to 10 days**; difficult suckling, excessive crying, then spasm; high fatality |
| **Chronic** | Persisting focus and fibrosis; may last many years; generalized or intermittent spasm of single muscles |

* **Who:** young males in their accident prone years.
* **Onset:** TOM says "within 14 days after incubation period".

### Cause of Death *(TOM p732)*
Spasm of intercostal, pharyngeal and diaphragmatic muscles stops ventilation: **anoxia**. Also bronchopneumonia and pulmonary embolism."""),
        _sec("4. Oral Manifestations", """### Face and Jaws *(TOM p732)*
* **Rigidity of the muscles of mastication** is usually the **first manifestation**.
* **Lock jaw:** the mouth cannot be opened.
* **Risus sardonicus:** corners of the mouth drawn back, lip protruded, forehead cannot wrinkle.
* Difficulty in chewing and swallowing; **the denture cannot be inserted**."""),
        _sec("5. Diagnosis", """### Clinical Triad *(TOM p732)*
Lock jaw, risus sardonicus and opisthotonos."""),
        _sec("6. Management", """### Four Parts *(TOM p732)*
1. **Neutralize the toxin:** human tetanus immunoglobulin; immediate intravenous immune serum with **20,000 IU** of antitoxin.
2. **Kill the bacteria:** penicillin G **1,000,000 units IV every 6 hours for 10 days**.
3. **Control spasm:** sedation with diazepam.
4. **Support:** proper nutrition."""),
        _sec("7. Viva Pearls & Must-Draw", """* **The dentist may see it first: trismus or a denture that no longer goes in** *(TOM p732)*.
* **Penicillin kills the vegetative form; only antitoxin acts on the toxin** *(TOM p732)*."""),
    ], [
        _cmp("Local, Cephalic and Generalized Tetanus (TOM p732)", "Feature|Local|Cephalic|Generalized", "Site|Near the wound|Head and neck|Whole body", "Sign|Spasm|7th nerve palsy|Opisthotonos", "Danger|Mortality under 1 percent|Not stated|Respiratory failure"),
        _cmp("Tetanus versus Dental Trismus (dental trismus is an extra, not in this chapter)", "Feature|Tetanus|Dental infection", "Cause|Toxin of Clostridium tetani|Spasm from a local infection", "Local swelling|None|Usually present", "Other muscles|Face and back also rigid|Not affected"),
    ], "A body arched in opisthotonos, a face with risus sardonicus, and the path of the toxin from wound to anterior horn cell to muscle.", [
        "Another name for tetanus?|Lock jaw [TOM p731]",
        "Causative organism?|Clostridium tetani [TOM p731]",
        "Which toxin causes the spasm?|Tetanospasmin [TOM p731]",
        "Where does the toxin act?|Brainstem and anterior horn of the spinal cord [TOM p732]",
        "Name the five types.|Local, generalized, cephalic, neonatal and chronic [TOM p732]",
        "First manifestation in most patients?|Rigidity of the muscles of mastication [TOM p732]",
        "Describe risus sardonicus.|Corners of the mouth drawn back with a protruded lip and a forehead that cannot wrinkle [TOM p732]",
        "What is opisthotonos?|Arching of the spine by generalized muscle contraction [TOM p732]",
        "Which nerve is most often affected in cephalic tetanus?|The 7th cranial nerve [TOM p732]",
        "What is tetanus neonatorum?|Tetanus of the newborn from an unclean umbilical cord or circumcision wound [TOM p732]",
        "Mortality of local tetanus?|Less than 1 percent [TOM p732]",
        "Cause of death in generalized tetanus?|Anoxia from spasm of the respiratory muscles, and pulmonary complications [TOM p732]",
        "Dose of antitoxin?|20,000 IU intravenously [TOM p732]",
        "Dose of penicillin G?|1,000,000 units IV every 6 hours for 10 days [TOM p732]",
        "Which sedative is used?|Diazepam [TOM p732]",
        "What may a denture wearer notice?|Inability to insert the denture [TOM p732]"]),

    _topic("rhinoscleroma", "Rhinoscleroma", _SHORT, [
        "Klebsiella rhinoscleromatis; Europe, Central and South America (TOM p732).",
        "Both sexes, 20 to 40 years; starts in the nose (TOM p732).",
        "Three stages: rhinitis, infiltrative, nodular (TOM p732).",
        "Nodular masses give the Hebra nose (TOM p732).",
        "Lip, soft palate and tonsil granulomas; anesthesia of the soft palate (TOM p732-733)."
    ], "A numb soft palate with a blocked, deformed nose is the pair to remember (TOM p732-733).", [
        _lq([("L", "Not usually set as a long essay."),
             ("S", "(a) Rhinoscleroma."),
             ("B", "(1) Hebra nose; (2) Stages of rhinoscleroma; (3) Oral signs of rhinoscleroma.")],
            [("Hebra nose", "The proliferation of nasal masses may produce configuration known as 'Hebra nose'.", "TOM p732")]),
        _sec("2. Etiology", """### Cause *(TOM p732)*
An unusual chronic infection by ***Klebsiella rhinoscleromatis***. Common in Europe and in Central and South America. Both sexes equally, **20 to 40 years**."""),
        _sec("3. Clinical Features", """### Site *(TOM p732)*
Upper respiratory tract, often from the **nose**. Lacrimal glands, orbit, skin, paranasal sinuses and the cranium can be invaded.

### Three Stages *(TOM p732)*

| Stage | Features |
| :--- | :--- |
| **Rhinitis** | Nasal obstruction, deformity, epistaxis; swollen upper lip; sore throat |
| **Infiltrative** | Obstruction by exuberant granulation tissue; hoarseness; **anesthesia of the soft palate** |
| **Nodular** | Masses form the **Hebra nose**; laryngeal and tracheal obstruction; Eustachian tube infiltration; scleroma of one maxillary sinus |"""),
        _sec("4. Oral Manifestations", """### Mouth *(TOM p732-733)*
* Proliferative granulomatous lesions of **lip, soft palate and tonsil**.
* Anesthesia of the soft palate, impaired taste, enlarged upper lip and uvula."""),
        _sec("5. Diagnosis and Management", """### Clues *(TOM p733)*
Hebra nose with rhinitis, an enlarged lip and a numb soft palate.

### Treatment *(TOM p733)*
Antibiotics to control the infection; the source names no drug or dose."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Obstruct, infiltrate, nodulate** *(TOM p732)*.
* **The summary box prints "Herba nose"; the text has Hebra nose** *(TOM p732-733)*."""),
    ], [
        _cmp("Hebra Nose versus Saddle Nose (TOM p718, p720, p723, p732)", "Feature|Hebra nose|Saddle nose", "Change|Masses widen the nose|Bridge collapses", "Diseases|Rhinoscleroma|Congenital syphilis, yaws, leprosy"),
    ], "Three noses in a row for the rhinitis, infiltrative and nodular stages, the last one widened as the Hebra nose.", [
        "Organism of rhinoscleroma?|Klebsiella rhinoscleromatis [TOM p732]",
        "Where is it common?|Europe and Central and South America [TOM p732]",
        "Age group?|20 to 40 years [TOM p732]",
        "Sex predilection?|None, both sexes equally [TOM p732]",
        "Where does it usually start?|In the nose [TOM p732]",
        "Name the three stages.|Rhinitis, infiltrative and nodular [TOM p732]",
        "What is Hebra nose?|A nose widened by proliferating nodular masses [TOM p732]",
        "In which stage is the soft palate numb?|The infiltrative stage [TOM p732]",
        "Why is the voice hoarse?|Laryngeal involvement [TOM p732]",
        "Oral sites?|Lip, soft palate and tonsil [TOM p732]",
        "Which special sense is impaired?|Taste [TOM p733]",
        "Treatment?|Antibiotics [TOM p733]"]),

    _topic("granuloma_inguinale", "Granuloma Inguinale (Donovanosis)", _SHORT, [
        "Calymmatobacterium granulomatis, gram negative with polar granules (TOM p733).",
        "Velvety, beefy, granulating ulcer of the inguinal and anogenital region; pseudobubo (TOM p733).",
        "Oral lesion is the commonest extragenital form: lips, buccal mucosa, palate (TOM p733).",
        "Three oral types: ulcerative, exuberant and cicatricial (TOM p733).",
        "Donovan bodies: safety-pin staining; azithromycin 2 to 3 weeks (TOM p733)."
    ], "Safety pins in the smear mean Donovan bodies, and Donovan bodies mean granuloma inguinale (TOM p733).", [
        _lq([("L", "Describe granuloma inguinale and its oral manifestations."),
             ("S", "(a) Oral lesions of granuloma inguinale; (b) Donovan bodies."),
             ("B", "(1) Pseudobubo; (2) Safety-pin appearance; (3) Three oral types.")],
            [("Pseudobubo", "Inguinal ulceration is commonly secondary to the genital lesion and arises initially as fluctuant swelling known as pseudobubo", "TOM p733"),
             ("Donovan bodies", "Donovan bodies present in smears which are recognized as large, gram negative oval bacteria with intense bipolar staining (safetypin appearance).", "TOM p733")]),
        _sec("2. Etiology", """### Cause *(TOM p733)*
* Also **granuloma venereum** and **donovanosis**.
* ***Calymmatobacterium granulomatis***, gram negative bacillus with prominent polar granules.
* Chronic, slowly progressing, mildly contagious.
* Mostly adult blacks of either sex, but any race."""),
        _sec("3. Clinical Features", """### Genital *(TOM p733)*
* Small papule that ulcerates and enlarges into a **velvety, beefy, granulating, spreading** ulcer.
* **Pseudobubo:** fluctuant inguinal swelling before the inguinal ulcer.
* Spread to bone and subcutaneous tissue is reported."""),
        _sec("4. Oral Manifestations", """### Features *(TOM p733)*
* Most common **extragenital** form. By **autoinoculation** through infected fingers, or oral coitus.
* **Sites:** lips, buccal mucosa or palate; or diffuse.
* **Lip:** extensive superficial ulcer with well-defined, elevated, granulomatous margins.
* **Multiple extraoral sinuses** in long standing lesions.

| Type | Features |
| :--- | :--- |
| **Ulcerative** | Painful, extensive, punched out; smooth red base that bleeds |
| **Exuberant** | Proliferative granular mass; rough surface, sharp border, multiple; mucosa inflamed and edematous |
| **Cicatricial** | Fibrous scar formation, may be extensive |"""),
        _sec("5. Diagnosis", """### Smear *(TOM p733)*
**Donovan bodies:** large, oval, gram negative bacteria with intense **bipolar staining, the safety-pin appearance**. Granulation tissue with polymorphs and plasma cells."""),
        _sec("6. Management, Viva Pearls & Must-Draw", """### Treatment *(TOM p733)*
* **Azithromycin**, given intermittently until healing is complete, usually **2 to 3 weeks**.
* **Debridement** followed by antibiotics in chronic cases.
* **Plastic surgery** for extensive scars.

### Pearls
* **Pseudobubo: not a true node** *(the swelling precedes ulceration, TOM p733; "not a true node" is an extra)*."""),
    ], [
        _cmp("Granuloma Inguinale versus Lymphogranuloma Venereum (TOM p733-734)", "Feature|Granuloma inguinale|Lymphogranuloma venereum", "Organism|Calymmatobacterium granulomatis|Chlamydia trachomatis", "Groin|Pseudobubo, beefy ulcer|True nodes, groove sign", "Oral site|Lips, buccal mucosa, palate|Tongue", "Laboratory|Donovan bodies|Intracellular cocci in the node", "Drug|Azithromycin|Macrolide, tetracycline, fluoroquinolone"),
    ], "A large macrophage holding oval bodies stained at both ends like safety pins, beside a lip with a wide ulcer and raised granular margin.", [
        "Other names for granuloma inguinale?|Granuloma venereum and donovanosis [TOM p733]",
        "Causative organism?|Calymmatobacterium granulomatis [TOM p733]",
        "Describe the genital ulcer.|Velvety, beefy, granulating and spreading [TOM p733]",
        "What is a pseudobubo?|A fluctuant inguinal swelling that comes before the ulcer [TOM p733]",
        "Commonest extragenital site?|The mouth [TOM p733]",
        "How does the mouth become infected?|Autoinoculation by fingers or oral coitus [TOM p733]",
        "Three types of oral lesion?|Ulcerative, exuberant and cicatricial [TOM p733]",
        "Oral sites?|Lips, buccal mucosa and palate [TOM p733]",
        "What do long standing lesions show?|Multiple extraoral sinuses [TOM p733]",
        "What are Donovan bodies?|Large oval gram negative bacteria with bipolar staining in smears [TOM p733]",
        "What is the safety-pin appearance?|Intense staining at both poles of the Donovan body [TOM p733]",
        "Drug of choice?|Azithromycin [TOM p733]",
        "How long does healing take?|Usually 2 to 3 weeks [TOM p733]"]),

    _topic("lymphogranuloma_venereum", "Lymphogranuloma Venereum", _SHORT, [
        "Chlamydia trachomatis, one of three strains; incubation 10 days (TOM p733).",
        "Groove sign: nodes above and below the inguinal ligament (TOM p733).",
        "Mouth: tongue is the commonest site; small slightly painful non-indurated ulcers (TOM p733).",
        "Late: enlarged, scarred, grooved tongue; violaceous skin with sinuses over cervical nodes (TOM p733).",
        "Macrolides, tetracycline or fluoroquinolones; surgery for bubos and scars (TOM p734)."
    ], "Two rows of nodes with a groove along the inguinal ligament between them settle the name (TOM p733).", [
        _lq([("L", "Not usually set as a long essay."),
             ("S", "(a) Lymphogranuloma venereum and its oral manifestations."),
             ("B", "(1) Groove sign; (2) Organism of LGV; (3) Tongue in LGV.")],
            [("Groove sign", "Enlargement of lymph nodes both above and below the inguinal ligament, is characteristic feature called as 'groove sign'", "TOM p733")]),
        _sec("2. Etiology", """### Cause *(TOM p733)*
Venereal disease caused by one of the **three strains of *Chlamydia trachomatis***."""),
        _sec("3. Clinical Features", """### General *(TOM p733)*
* **Incubation:** 10 days. Fever, chills, headache, malaise.
* **Nodes:** firm, tender inguinal nodes, adherent to the tissue beneath. **Groove sign.**
* **Skin:** reddened and dusky, with multiple purulent fistulae.
* **Females:** marked scarring and edema after suppurative lymphadenitis. TOM also prints that the "placenta is frequently involved"."""),
        _sec("4. Oral Manifestations", """### Mouth *(TOM p733)*
* **Cause:** orogenital contact or autoinoculation (printed "anti-inoculation").
* **Site:** the **tongue** is most common; the ulcers are also described on the lip.
* **Early:** small, slightly painful, superficial ulcers with **non-indurated borders**.
* **Long standing:** zones of cicatricial retraction; dark red areas without superficial epithelium; or opaque **lichenoid grayish papules**.
* **Tongue** enlarged with scars and **grooves on the dorsum**.
* Dysphagia, red soft palate, small red granulomatous lesions.
* **Cervical nodes:** skin violaceous and indurated, with one or more draining sinuses."""),
        _sec("5. Diagnosis and Management", """### Diagnosis *(TOM p734)*
Groove sign with an enlarged scarred tongue. **Node biopsy:** minute intracellular cocci.

### Treatment *(TOM p734)*
**Macrolides, tetracycline and fluoroquinolones.** Surgery for bubos and secondary scarring."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Groove in the groin, grooves on the tongue** *(TOM p733)*."""),
    ], [
        _cmp("Oral LGV Ulcer versus Chancre (TOM p716, p733)", "Feature|LGV|Chancre", "Border|Non-indurated|Indurated, rolled", "Size|Small, superficial|0.5 to 2 cm", "Site|Tongue most|Lip most", "Nodes|Violaceous skin, sinuses|Rubbery, non-tender"),
    ], "A groin with nodes above and below the inguinal ligament and a groove between them, beside an enlarged grooved tongue.", [
        "Organism of LGV?|Chlamydia trachomatis [TOM p733]",
        "Incubation period?|10 days [TOM p733]",
        "What is the groove sign?|Enlarged nodes above and below the inguinal ligament [TOM p733]",
        "Are the nodes tender?|Yes, firm, tender and adherent [TOM p733]",
        "Skin over the nodes?|Red and dusky with purulent fistulae [TOM p733]",
        "Commonest oral site?|The tongue [TOM p733]",
        "Describe the oral ulcer.|Small, slightly painful and superficial with non-indurated borders [TOM p733]",
        "Late change of the tongue?|Enlargement with scars and dorsal grooves [TOM p733]",
        "Skin over the cervical nodes?|Violaceous and indurated with draining sinuses [TOM p733]",
        "What does the node biopsy show?|Minute intracellular cocci [TOM p734]",
        "Which drugs are used?|Macrolides, tetracycline and fluoroquinolones [TOM p734]",
        "When is surgery needed?|For bubos and secondary scarring [TOM p734]"]),

    _topic("myiasis", "Myiasis", _SHORT, [
        "Invasion of living tissue by eggs or larvae of Diptera, the two-winged flies; Hope, 1840 (TOM p734).",
        "Poor hygiene, mouth-breathers, mental retardation, cerebral palsy, hemiplegia (TOM p734).",
        "100 to 500 eggs; larvae in under 1 week; life cycle about 2 weeks (TOM p734).",
        "Larvae tunnel under gingiva and mucoperiosteum; the lesion may pulsate (TOM p734).",
        "Hydrogen peroxide or turpentine drives them out; remove by surgery; Whitehead varnish pack (TOM p734)."
    ], "A swelling that moves by itself and has an opening: hold the tissue still and look for larvae (TOM p734).", [
        _lq([("L", "Describe the etiology, types, oral manifestations and management of myiasis."),
             ("S", "(a) Myiasis (TB); (b) Life cycle of the larva; (c) Management of oral myiasis."),
             ("B", "(1) Diptera; (2) Creeping eruption; (3) Whitehead varnish pack.")],
            [("Myiasis", "Myiasis, the term first introduced by Hope (1840), refers to the invasion of living tissues of humans or other mammals by the eggs or larvae (maggots) of Diptera (two-winged) flies.", "TOM p734")], _BOOK),
        _sec("2. Predisposing Factors", """### Who Is at Risk *(TOM p734)*
* **Poor oral hygiene:** mouth-breathers, thumb-suckers.
* **Mentally retarded** persons (the book's term).
* **Cerebral palsy and hemiplegia:** normal lip closure and oral care cannot be kept."""),
        _sec("3. Pathogenesis", """### Life Cycle *(TOM p734)*
1. A fly of the Diptera family lays **100 to 500 eggs** at a time on food, necrotic tissue, open wounds, or unbroken skin and mucosa.
2. Eggs hatch into maggots in **less than 1 week**.
3. Maggots become flies in about **2 weeks**.
4. Larvae feed on the tissue and **burrow in tunnels, separating the gingiva and mucoperiosteum from bone**.
* Necrotic tissue of advanced periodontal disease is a good place for eggs; **pockets** are warm and moist."""),
        _sec("4. Types and Clinical Features", """### Types *(TOM p734)*
* **Cutaneous or dermal.**
* **External orifices:** nasal, oral, vaginal and anal.
* **Internal organs:** intestinal and urinary.

### Cutaneous *(TOM p734)*
* **Papular:** itchy, occasionally painful. An open lesion discharges, and larvae may be seen in it.
* **Migratory:** superficial, red, tunnel-like: **creeping eruptions**.

### Oral *(TOM p734)*
* **Rare.** Erythematous, edematous or granulomatous lesion; itching or pain.
* May **pulsate** with the movement of larvae, with an **opening** where they surface."""),
        _sec("5. Management", """### Steps *(TOM p734)*
1. **Irrigate** with hydrogen peroxide to bring the larvae out.
2. **Irritate** them out with ether, mercuric chloride or **turpentine oil**.
3. **Remove** the larvae surgically.
4. **Cover** the raw wound with a **Whitehead varnish pack**, which contains ether.
* **Intestinal myiasis:** purgation with sodium sulfate, or antihelminthics.

### Diagnosis *(TOM p734)*
Easy: see the larvae in the lesion."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Irrigate, irritate, remove, cover** *(TOM p734)*.
* **It is a parasite infestation, placed in this bacterial chapter by the book** *(TOM p715, p734)*."""),
    ], [
        _cmp("Papular versus Migratory Cutaneous Myiasis (TOM p734)", "Feature|Papular|Migratory", "Look|Papule, may open and discharge|Superficial red tunnel", "Name|Open lesion shows larvae|Creeping eruption"),
    ], "The life cycle as a ring: fly, eggs, maggots, fly, with times; and a gingiva in section with a larva in a tunnel between mucoperiosteum and bone.", [
        "Define myiasis.|Invasion of living tissue by the eggs or larvae of Diptera flies [TOM p734]",
        "Who introduced the term?|Hope, in 1840 [TOM p734]",
        "What are Diptera?|Two-winged flies [TOM p734]",
        "How many eggs are laid at a time?|100 to 500 [TOM p734]",
        "When do eggs hatch?|In less than 1 week [TOM p734]",
        "How long is the life cycle?|About 2 weeks [TOM p734]",
        "Name the types.|Cutaneous, of external orifices, and of internal organs [TOM p734]",
        "Who is at risk of oral myiasis?|Mouth-breathers, mentally retarded persons, and those with cerebral palsy or hemiplegia [TOM p734]",
        "Why do pockets favor eggs?|They are warm and moist, with necrotic tissue [TOM p734]",
        "Why may the lesion pulsate?|The larvae move inside it [TOM p734]",
        "What brings larvae out?|Hydrogen peroxide irrigation, ether, mercuric chloride or turpentine oil [TOM p734]",
        "What covers the wound?|Whitehead varnish pack [TOM p734]",
        "Treatment of intestinal myiasis?|Purgation with sodium sulfate or antihelminthics [TOM p734]"]),
]
