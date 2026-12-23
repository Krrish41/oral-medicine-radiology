# -*- coding: utf-8 -*-
"""
TOM Reference Chapter 32 (Acquired Immunodeficiency Syndrome, PDF p842-856). Oral medicine only: DMR has no partner chapter.
Every fact carries its PDF page. Misprints and places where a chapter disagrees with itself are kept and marked.

Topics
 1. AIDS: Definition, Epidemiology and Transmission
 2. The Human Immunodeficiency Virus
 3. Mechanism of Action of HIV and the Window Period
 4. 1993 Revised CDC Classification of HIV Infection
 5. WHO Clinical Staging and Other Classifications of HIV
 6. AIDS-Related Complex and Clinical Features of AIDS
 7. Oral Manifestations of HIV: Overview and EC-Clearinghouse Classification
 8. Candidiasis in HIV Infection
 9. Atypical Periodontal Disease in HIV
10. Herpes Simplex and Herpes Zoster in HIV
11. Hairy Leukoplakia
12. Kaposi's Sarcoma
13. Uncommon Oral Manifestations of AIDS
14. Diagnostic Tests for AIDS
15. Management of AIDS and HAART
16. Preventing HIV in the Dental Clinic and Post-Exposure Prophylaxis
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
_BOOK = "### Likely Questions (The Textbook's Own Questions, TOM p856, Marked TB; Others Predicted)"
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
        "id": "om_m32_" + tid, "title": title, "badge": badge, "category": _CAT,
        "reading_time": f"{max(5, round(words / 90))} min read",
        "key_points": points, "clinical_pearl": pearl, "sections": sections,
        "comparisons": comparisons, "must_draw": must_draw, "viva_questions": _vq(*viva),
    }


_LONG, _SHORT = "15-Mark Essay Model", "Short Essay Model"

CHAPTERS = [
    _topic("aids_introduction", "AIDS: Definition, Epidemiology and Transmission", _LONG, [
        "Acquired, Immune, Deficiency, Syndrome; caused by HIV; incurable viral STD (TOM p842).",
        "First detected June 1981: five young homosexual men with Pneumocystis carinii lung infection (TOM p842).",
        "Sexual transmission in 90 percent of cases (TOM p843).",
        "Perinatal transmission in 13 percent of children of seropositive mothers (TOM p843).",
        "Saliva: virus present, transmission rare (TOM p843)."
    ], "The patient infects the dentist more easily than the dentist infects the patient: the needle is the danger, not the saliva (TOM p843).", [
        _lq([("L", "Define AIDS. Describe its epidemiology, risk groups and modes of transmission."),
             ("S", "(a) WHO definition of AIDS; (b) Modes of transmission of HIV; (c) Risk groups."),
             ("B", "(1) Expand AIDS; (2) Perinatal transmission; (3) HIV in saliva.")],
            [("WHO definition, part 1", "One or more opportunistic infections listed in clinical features that are at least moderately indicative of underlying cellular immune deficiency", "TOM p842"),
             ("WHO definition, part 2", "Absence of all known underlying causes of cellular immune deficiency (other than HIV infection) and absence of all other causes of reduced resistance reported to be associated with at least one of those opportunistic diseases", "TOM p843"),
             ("WHO definition, part 3", "AIDS is defined as a disease indicative of a defect in cell mediated immunity occurring in a person with no known cause for immunodeficiency other than the presence of HIV.", "TOM p843")]),
        _sec("2. The Name and First Cases", """### What AIDS Stands For *(TOM p842)*

| Letter | Meaning |
| :--- | :--- |
| **A** | Acquired: contagious, not inherited |
| **I** | Immune: power to resist disease |
| **D** | Deficiency |
| **S** | Syndrome: a number of signs and complaints that point to one disease |

* **June 1981:** five young homosexual men with a rare lung infection by *Pneumocystis carinii*.
* **India:** first described in Chennai, where 6 of 125 screened women of a high-risk group of prostitutes were HIV positive.
* Appears endemic in central and equatorial Africa; may be an old, unrecognized disease there.
* Oral and perioral lesions are common, are often the presenting feature, and may go with deterioration of health and a poor prognosis."""),
        _sec("3. Epidemiology", """### Who and Where *(TOM p843)*
* More common in Africa and Western countries, particularly the United States. Largest groups: homosexuals, intravenous drug users, and heterosexuals in contact with AIDS patients; also transfusion patients.
* **92 percent male, 6.5 percent female, 1 percent children. Age 25 to 49 years.**
* **67 percent** of all people living with HIV are in Sub-Saharan Africa.
* **India:** first reported case January 1986. Uneven spread: worse in the south (Andhra Pradesh, Maharashtra, Tamil Nadu, Karnataka) and far northeast (Manipur, Nagaland).

These figures are the book's own and are dated."""),
        _sec("4. Transmission", """### Routes *(TOM p843)*

| Route | Detail |
| :--- | :--- |
| **Sexual** | **90 percent.** Depends on number of partners, receptive anal intercourse and other STDs. Prostitution is a major heterosexual factor; homosexuals have more risk of transmitting |
| **Blood products** | Shared needles of drug users, transfusion, clotting concentrate, organ transplant |
| **Perinatal** | **13 percent** of children of seropositive mothers |
| **Nosocomial** | Reused, contaminated, shared needles |
| **Professional** | Patient to healthcare worker is likelier than the reverse |
| **Saliva** | Virus is present, but saliva reduces its ability to infect: rare |"""),
        _sec("5. Six Risk Groups", """### Groups at Risk *(TOM p844)*
1. Homosexuals or bisexuals: **71.4 percent**
2. Intravenous drug users: **18.4 percent**
3. Hemophilia
4. Recipients of multiple transfusions
5. Infants of parents in the first three groups
6. Heterosexual contacts of a high-risk group"""),
        _sec("6. Viva Pearls & Must-Draw", """* **Acquired means caught, not inherited** *(TOM p842)*.
* **Six risk groups, six routes** *(TOM p843-844)*."""),
    ], [
        _cmp("Saliva versus Blood (TOM p843)", "Feature|Saliva|Blood", "Virus|Present|Present", "Risk|Rare: saliva reduces infectivity|High: needles, transfusion"),
        _cmp("Two Largest Risk Groups (TOM p844)", "Group|Share", "Homosexuals or bisexuals|71.4 percent", "Intravenous drug users|18.4 percent"),
    ], "A central virus with six arrows: sexual, blood, mother to child, shared needle, healthcare worker and saliva (dotted, rare).", [
        "Expand AIDS.|Acquired immunodeficiency syndrome [TOM p842]", "What does acquired mean here?|Contagious, not inherited [TOM p842]", "When were the first cases detected?|June 1981 [TOM p842]", "Which organism infected the first patients?|Pneumocystis carinii [TOM p842]", "Where was it first described in India?|Chennai [TOM p842]", "First reported case in India?|January 1986 [TOM p843]",
        "Commonest route?|Sexual, 90 percent [TOM p843]", "Perinatal transmission rate?|13 percent [TOM p843]", "Why is spread by saliva rare?|Saliva reduces the ability of HIV to infect its target cells [TOM p843]", "Commonest age group?|25 to 49 years [TOM p843]", "Largest risk group?|Homosexuals or bisexuals, 71.4 percent [TOM p844]", "Which immunity is defective in the definition?|Cell-mediated immunity [TOM p843]", "Share of victims who are male?|About 92 percent [TOM p843]"]),

    _topic("hiv_virus", "The Human Immunodeficiency Virus", _SHORT, [
        "Lymphotropic retrovirus; primary target is the T4 cell (TOM p843).",
        "Spherical, enveloped, 90 to 120 nm (TOM p843).",
        "Icosahedral shell, cone-shaped core (TOM p843).",
        "Two identical single-stranded RNA copies; reverse transcriptase, integrase, protease (TOM p843).",
        "Very sensitive to heat: boiling and autoclaving inactivate it (TOM p843)."
    ], "The virus is feared but fragile: heat, 2 percent glutaraldehyde and bleach all inactivate it (TOM p843, p854).", [
        _lq([("L", "Describe the structure and nomenclature of HIV."),
             ("S", "(a) Structure of HIV; (b) History of the name HIV."),
             ("B", "(1) Provirus; (2) HTLV-III; (3) Enzymes of HIV.")]),
        _sec("2. History of the Name", """### From HTLV to HIV *(TOM p843)*
* Loss of **T4 helper cells**, in number and quality, led to a search for a virus with a tropism for them.
* **HTLV-I:** a type C retrovirus of adult T-cell leukemia/lymphoma. It causes lymph **proliferation**; AIDS is a disease of lympho**depletion**.
* **HTLV-III:** the type D retrovirus of the same family that explained AIDS.
* **LAV:** lymphadenopathy associated virus, isolated in Europe.
* Both are **cytopathic human T-lymphotropic viruses**, selective for the helper/inducer T cell (reactive with monoclonal antibody T4 or Leu3).
* **HIV:** the single name adopted to end the confusion. Family: retroviruses."""),
        _sec("3. Structure", """### From Outside to Inside *(TOM p843)*

| Part | Detail |
| :--- | :--- |
| **Size and shape** | Spherical, enveloped, **90 to 120 nm**, much smaller than bacteria |
| **Nucleocapsid** | Outer **icosahedral shell**, inner **cone-shaped core** with ribonucleoproteins |
| **Genome** | Diploid: two identical single-stranded, positive sense **RNA** copies |
| **Enzymes in the core** | **Reverse transcriptase, integrase, protease**: replication and maturation |"""),
        _sec("4. Replication and Resistance", """### RNA to Provirus *(TOM p843)*
Viral RNA, then **single-stranded DNA**, then **double-stranded DNA (provirus)**, which is integrated into the host chromosome.

### Weakness *(TOM p843)*
Extremely sensitive to **heat**: boiling and autoclaving are very effective."""),
        _sec("5. Viva Pearls & Must-Draw", """* **Retro means backward: RNA makes DNA** *(TOM p843)*."""),
    ], [
        _cmp("HTLV-I versus HIV (TOM p843)", "Feature|HTLV-I|HIV (HTLV-III, LAV)", "Effect on T cells|Proliferation|Depletion", "Disease|Adult T-cell leukemia/lymphoma|AIDS", "Type of retrovirus|C|D (as printed)"),
        _cmp("Three Enzymes (TOM p843, p854)", "Enzyme|Work", "Reverse transcriptase|RNA to DNA; target of zidovudine", "Integrase|Inserts provirus (extra: the work is not spelled out)", "Protease|Maturation; target of indinavir"),
    ], "Section of the virus: envelope with gp120 knobs, icosahedral shell, cone-shaped core with two RNA strands and enzymes.", [
        "Family of HIV?|Retroviruses [TOM p843]", "Size of HIV?|90 to 120 nm [TOM p843]", "Primary target cell?|T4 (CD4) cell [TOM p843]", "Shape of the core?|Cone-shaped [TOM p843]", "Shape of the outer shell?|Icosahedral [TOM p843]", "Genome of HIV?|Two identical single-stranded positive sense RNA copies [TOM p843]", "Three enzymes?|Reverse transcriptase, integrase and protease [TOM p843]",
        "What is a provirus?|Double-stranded viral DNA integrated into the host chromosome [TOM p843]", "What does LAV mean?|Lymphadenopathy associated virus [TOM p843]", "What does HTLV-I cause?|Adult T-cell leukemia/lymphoma [TOM p843]", "How is the virus best inactivated?|By heat: boiling or autoclaving [TOM p843]", "Why was the name HIV chosen?|To avoid different names for one virus [TOM p843]"]),

    _topic("hiv_pathogenesis", "Mechanism of Action of HIV and the Window Period", _LONG, [
        "Virus evokes antigenic stimulation; CD4 cells rise first, giving more targets (TOM p844).",
        "gp120 binds CD4 with the help of CCR-5 (TOM p844).",
        "Dormant in the cell: incubation period (TOM p844).",
        "CD4 below 200/mm3: immune collapse, AIDS (TOM p844).",
        "Window period 1 to 3 months: infectious but test negative (TOM p844)."
    ], "A negative test in the window period does not make the patient safe. Treat every patient as infectious (TOM p844).", [
        _lq([("L", "Describe the mechanism of action of HIV and how AIDS develops."),
             ("S", "(a) Window period; (b) Role of CD4 cells in AIDS."), ("B", "(1) gp120; (2) CCR-5; (3) CD4 count that defines AIDS.")],
            [("Window period", "It is time interval between entry of virus into the body and the blood test becoming positive.", "TOM p844")]),
        _sec("2. Normal Defense", """### How a Virus Is Usually Cleared *(TOM p844)*
Virus is identified by a **macrophage**, which activates **T lymphocytes**. These become **T4 helper** and **T8 suppressor** cells. T4 cells secrete **lymphokines**; lymphocytes become **plasma cells**; specific **antibodies** destroy the virus."""),
        _sec("3. Mechanism in AIDS", """### Step by Step *(TOM p844)*
1. **Antigenic stimulation** in blood activates CD4 T helper lymphocytes and macrophages.
2. They secrete growth factors, **tumor necrosis factor and interleukin-6**. CD4 cells increase, so more cells are open to HIV.
3. **Adherence:** viral **gp120** surface glycoprotein binds the CD4 receptor, helped by the transmembrane protein **CCR-5** (chemokine receptor-5).
4. **Replication** in the CD4 cell, which is itself proliferating.
5. **Incubation period:** viral genes in the cell's DNA stay dormant for an indefinite time.
6. **Fate of CD4:** at first CD4 cells reduce the virus by cellular and humoral attack. Continued replication **destroys the lymph nodes**; unchecked replication lowers the CD4 count.
7. **Below 200/mm3** the immune system collapses and infections appear: **AIDS**."""),
        _sec("4. Window Period", """### Infectious but Negative *(TOM p844)*
About **1 to 3 months**. The person can infect others."""),
        _sec("5. Viva Pearls & Must-Draw", """* **HIV uses the alarm it sets off: more CD4 cells, more homes** *(TOM p844)*."""),
    ], [
        _cmp("Window Period versus Incubation Period (TOM p844)", "Feature|Window period|Incubation period", "Meaning|Entry of virus to positive blood test|Dormant viral genes without effects", "Length|1 to 3 months|Indefinite", "Infectious|Yes|Not stated here"),
        _cmp("Normal Defense versus AIDS (TOM p844)", "Step|Normal|AIDS", "T4 cell|Directs the attack|Is the target", "Result|Virus destroyed|Lymph nodes destroyed"),
    ], "A CD4 cell with the virus docking by gp120 on CD4 and CCR-5, and a falling CD4 curve crossing the 200 line.", [
        "What is the window period?|The time between entry of the virus and a positive blood test [TOM p844]", "Its length?|1 to 3 months [TOM p844]", "Is the person infectious then?|Yes [TOM p844]", "Which viral protein binds CD4?|gp120 [TOM p844]", "Which co-receptor helps?|CCR-5 [TOM p844]", "Two factors secreted by stimulated cells?|Tumor necrosis factor and interleukin-6 [TOM p844]",
        "Why does the early rise of CD4 cells help HIV?|It gives more cells to infect [TOM p844]", "Which organ is destroyed by continuous replication?|Lymph nodes [TOM p844]", "CD4 count that marks AIDS?|Below 200/mm3 [TOM p844]", "Which cell first identifies a virus normally?|Macrophage [TOM p844]", "What do T4 cells secrete?|Lymphokines [TOM p844]", "What are T8 cells called here?|T suppressor cells [TOM p844]"]),

    _topic("hiv_cdc_classification", "1993 Revised CDC Classification of HIV Infection", _LONG, [
        "Three CD4 ranges by three clinical categories: nine boxes (TOM p844).",
        "Category 1 over 500, category 2 200 to 499, category 3 below 200 per microliter (TOM p844).",
        "A asymptomatic, PGL or acute; B symptomatic; C AIDS indicator (TOM p844).",
        "Hairy leukoplakia and oral thrush are category B; esophageal candidiasis is C (TOM p844-845).",
        "Added in 1993: pulmonary tuberculosis, recurrent pneumonia, invasive cervical cancer (TOM p844)."
    ], "Candida in the mouth is B. Candida one step lower, in the esophagus, is C (TOM p844-845).", [
        _lq([("L", "Describe the 1993 revised classification system for HIV infection."),
             ("S", "(a) Category B conditions; (b) Category C conditions; (c) CD4 categories."), ("B", "(1) A3; (2) Three conditions added in 1993.")]),
        _sec("2. The Grid", """### Table 32.1 *(TOM p844)*

| CD4 T cell category | A: asymptomatic, acute HIV, PGL | B: symptomatic, not A or C | C: AIDS indicator |
| :--- | :--- | :--- | :--- |
| **1: over 500/uL (over 28 percent)** | A1 | B1 | C1 |
| **2: 200 to 499/uL (14 to 28 percent)** | A2 | B2 | C2 |
| **3: below 200/uL (below 14 percent)** | A3 | B3 | C3 |

* The case definition was widened to **all HIV-infected persons with fewer than 200 CD4 cells/uL, or a CD4 percentage below 14**.
* The CD4 count guides clinical and therapeutic management."""),
        _sec("3. Category A", """### Adolescent or Adult, 13 Years and Over *(TOM p844)*
Documented HIV infection, without B or C conditions:
* Asymptomatic infection
* Persistent generalized lymphadenopathy
* Acute (primary) infection with illness, or a history of it"""),
        _sec("4. Category B", """### Symptomatic *(TOM p844)*
Attributed to HIV or to defective cell-mediated immunity, or with a course or management complicated by HIV. Examples:
* Bacillary angiomatosis
* **Oropharyngeal candidiasis (thrush)**
* Vulvovaginal candidiasis: persistent, frequent or poorly responsive
* Cervical dysplasia (moderate or severe) or carcinoma in situ
* Fever of 38.5 degrees C or diarrhea for more than 1 month
* **Oral hairy leukoplakia**
* **Herpes zoster:** at least two episodes or more than one dermatome
* **Idiopathic thrombocytopenic purpura**
* Listeriosis
* Pelvic inflammatory disease, particularly with tubo-ovarian abscess
* Peripheral neuropathy

**Rule:** B takes precedence over A. A patient treated for oral candidiasis who is now symptom free stays in B."""),
        _sec("5. Category C", """### AIDS Surveillance Conditions *(TOM p845)*

| Group | Conditions |
| :--- | :--- |
| **Fungal** | Candidiasis of bronchi, trachea, lungs, esophagus; coccidioidomycosis, cryptococcosis, histoplasmosis (extrapulmonary or disseminated); *Pneumocystis carinii* pneumonia |
| **Protozoal** | Chronic intestinal cryptosporidiosis and isosporiasis (over 1 month); toxoplasmosis of brain |
| **Viral** | Cytomegalovirus (other than liver, spleen, nodes) and retinitis with loss of vision; herpes simplex ulcer over 1 month, or bronchitis, pneumonitis, esophagitis; HIV encephalopathy; progressive multifocal leukoencephalopathy |
| **Bacterial** | *Mycobacterium avium* complex, *M. kansasii*, *M. tuberculosis* at any site (pulmonary*), other mycobacteria; recurrent pneumonia*; recurrent *Salmonella* septicemia |
| **Tumors** | Kaposi's sarcoma; Burkitt's, immunoblastic and primary brain lymphoma; invasive cervical cancer* |
| **Other** | Wasting syndrome due to HIV |

*Added in 1993."""),
        _sec("6. Viva Pearls & Must-Draw", """* **The letter is the illness, the number is the CD4** *(TOM p844)*.
* **500 and 200 are the two cut-offs** *(TOM p844)*."""),
    ], [
        _cmp("Category B versus Category C (TOM p844-845)", "Condition|B|C", "Candidiasis|Mouth, vulva|Esophagus, trachea, bronchi, lung", "Cervix|Dysplasia, carcinoma in situ|Invasive cancer", "Herpes|Zoster|Simplex ulcer over 1 month"),
    ], "The three by three grid with A, B, C across and 1, 2, 3 down, and row 3 shaded.", [
        "How many CD4 ranges are used?|Three [TOM p844]", "Range of category 2?|200 to 499 per microliter [TOM p844]", "Range of category 3?|Below 200 per microliter, below 14 percent [TOM p844]", "In which category is oral hairy leukoplakia?|B [TOM p844]", "In which category is thrush?|B [TOM p844]", "In which category is esophageal candidiasis?|C [TOM p845]", "In which category is Kaposi's sarcoma?|C [TOM p845]",
        "In which category is PGL?|A [TOM p844]", "Which conditions were added in 1993?|Pulmonary tuberculosis, recurrent pneumonia and invasive cervical cancer [TOM p844]", "Age limit of the adult system?|13 years and over [TOM p844]", "A treated thrush patient, now well: A or B?|B [TOM p844]", "Zoster rule for category B?|At least two episodes or more than one dermatome [TOM p844]", "What does A3 mean?|Asymptomatic, acute or PGL patient with CD4 below 200 [TOM p844]"]),

    _topic("hiv_who_staging", "WHO Clinical Staging and Other Classifications of HIV", _LONG, [
        "WHO: 1990, revised 2007; needs no CD4 count (TOM p845).",
        "Stage 1 nodes; stage 2 weight loss under 10 percent, zoster, angular cheilitis (TOM p845).",
        "Stage 3: weight loss over 10 percent, thrush, hairy leukoplakia, ANUG (TOM p845).",
        "Stage 4: wasting, Pneumocystis, Kaposi's sarcoma (TOM p845).",
        "Walter Reed: CD4, skin test, nodes, candidiasis, infections (TOM p845)."
    ], "The dentist can move a patient to stage 3 by lifting the tongue: thrush or hairy leukoplakia is enough (TOM p845).", [
        _lq([("L", "Describe the WHO clinical staging of HIV/AIDS."), ("S", "(a) WHO clinical stage 3; (b) USPHS-CDC classification; (c) Walter Reed staging."), ("B", "(1) Oral lesions of stage 2; (2) Platelet limit of stage 3.")]),
        _sec("2. WHO Staging: Principle", """### For Resource-Constrained Settings *(TOM p845)*
Developed 1990, revised 2007. Based on **clinical findings**; no CD4 count needed.

**Primary HIV infection:** asymptomatic, or acute retroviral syndrome."""),
        _sec("3. Stages 1 to 3", """### Clinical Stages *(TOM p845)*

| Stage | Conditions |
| :--- | :--- |
| **1** | Asymptomatic; persistent generalized lymphadenopathy |
| **2** | Moderate unexplained weight loss (**under 10 percent**); recurrent respiratory infection (sinusitis, tonsillitis, bronchitis, otitis media, pharyngitis); **herpes zoster**; minor mucocutaneous signs: **angular cheilitis, recurrent oral ulcers**, seborrheic dermatitis, prurigo, papular pruritic eruption, fungal nail infection |
| **3** | Severe weight loss (**over 10 percent**); unexplained diarrhea over 1 month; fever above 37.6 degrees C over 1 month; **persistent oral candidiasis; oral hairy leukoplakia**; pulmonary tuberculosis within 2 years; severe bacterial infection (pneumonia, empyema, pyomyositis, bone or joint infection, meningitis, bacteremia); **acute necrotizing ulcerative stomatitis, gingivitis or periodontitis** |

**Stage 3, needing a laboratory test:** anemia (hemoglobin below **8 g/dL**), neutropenia (below **500 cells/uL**), chronic thrombocytopenia (platelets below **50,000/uL**)."""),
        _sec("4. Stage 4", """### Clinical Diagnosis *(TOM p845)*
HIV wasting syndrome; *Pneumocystis jiroveci* (formerly *carinii*) pneumonia; recurrent severe or radiological bacterial pneumonia; **chronic herpes simplex over 1 month**; esophageal candidiasis; extrapulmonary tuberculosis; **Kaposi's sarcoma**; toxoplasmosis of the central nervous system; HIV encephalopathy.

### Needing a Confirmatory Test *(TOM p845)*
Extrapulmonary cryptococcosis; disseminated nontuberculous mycobacteria; progressive multifocal leukoencephalopathy; candidiasis of trachea, bronchi or lungs; chronic cryptosporidiosis and isosporiasis; visceral herpes simplex, cytomegalovirus; any disseminated mycosis (histoplasmosis, coccidioidomycosis, penicilliosis); recurrent nontyphoidal *Salmonella* bacteremia; lymphoma (cerebral or B-cell non-Hodgkin's); invasive cervical carcinoma; visceral leishmaniasis."""),
        _sec("5. Other Systems", """### Walter Reed *(TOM p845)*
Uses CD4 count, skin-test response, lymphadenopathy, oral candidiasis and opportunistic infection. Limited predictive value.

### USPHS-CDC *(TOM p845-846)*

| Group | Meaning |
| :--- | :--- |
| **I** | Acute infection |
| **II** | Asymptomatic infection |
| **III** | Persistent generalized lymphadenopathy |
| **IV** | Other disease: **A** constitutional; **B** neurological; **C** secondary infection (C1 specified in the CDC definition, C2 other specified); **D** secondary cancer; **E** other |"""),
        _sec("6. Viva Pearls & Must-Draw", """* **10 percent weight and 1 month are the borders of stage 3** *(TOM p845)*."""),
    ], [
        _cmp("Stage 2 versus Stage 3 in the Mouth (TOM p845)", "Feature|Stage 2|Stage 3", "Lesions|Angular cheilitis, recurrent ulcers|Thrush, hairy leukoplakia, necrotizing gingivitis", "Weight loss|Under 10 percent|Over 10 percent"),
        _cmp("CDC 1993 versus WHO (TOM p844-845)", "Feature|CDC|WHO", "CD4 count|Needed|Not needed", "Units|Three letters by three numbers|Four stages"),
    ], "Four rising steps numbered 1 to 4 with one oral sign written on each.", [
        "When was the WHO staging revised?|2007 [TOM p845]", "Does it need a CD4 count?|No [TOM p845]", "WHO stage of thrush?|3 [TOM p845]", "WHO stage of hairy leukoplakia?|3 [TOM p845]", "WHO stage of angular cheilitis?|2 [TOM p845]", "WHO stage of Kaposi's sarcoma?|4 [TOM p845]", "WHO stage of herpes zoster?|2 [TOM p845]", "Weight loss in stage 3?|Over 10 percent [TOM p845]",
        "Hemoglobin limit in stage 3?|Below 8 g/dL [TOM p845]", "Platelet limit in stage 3?|Below 50,000 per microliter [TOM p845]", "New name of Pneumocystis carinii?|Pneumocystis jiroveci [TOM p845]", "What does Walter Reed staging use?|CD4 count, skin test, nodes, oral candidiasis and opportunistic infection [TOM p845]", "USPHS-CDC group III?|Persistent generalized lymphadenopathy [TOM p845]", "Subgroup IV-D?|Secondary cancer [TOM p846]"]),

    _topic("arc_clinical_features", "AIDS-Related Complex and Clinical Features of AIDS", _LONG, [
        "ARC: two or more symptoms with two or more abnormal tests, for 3 months (TOM p846).",
        "Weight loss of 15 lb or 10 percent, fever 38.5 degrees C, diarrhea, night sweats, candidiasis (TOM p846).",
        "Acute illness is like infectious mononucleosis (TOM p846).",
        "Pneumocystis carinii is the commonest opportunistic infection (TOM p846).",
        "PGL: cervical, occipital and axillary nodes (TOM p846)."
    ], "An adult with a mononucleosis-like illness deserves a question about risk and, later, a second test (TOM p844, p846).", [
        _lq([("L", "Describe the clinical features of AIDS."), ("S", "(a) AIDS-related complex; (b) Persistent generalized lymphadenopathy; (c) Opportunistic infections in AIDS."), ("B", "(1) Cutaneous anergy; (2) AIDS dementia complex.")],
            [("AIDS-related complex", "It is a term used to describe patient with a HIV infection who has only mild symptoms of illness such as swollen lymph glands.", "TOM p846"), ("Anergy", "Anergy is impaired or inability to react to skin antigens.", "TOM p846")]),
        _sec("2. AIDS-Related Complex", """### Rule: Two and Two for Three Months *(TOM p846)*

| Clinical findings | Laboratory findings |
| :--- | :--- |
| Lymphadenopathy | Fewer T helper cells |
| Weight loss of **15 lb or 10 percent** | Lower ratio of T helper to T suppressor |
| Fever of **38.5 degrees C**, intermittent or continuous | Anemia, leukopenia, thrombocytopenia, lymphopenia |
| Diarrhea, fatigue, malaise, night sweats | Raised serum globulin |
| **Oral candidiasis** | Less blastogenic response to mitogen; more circulating immune complex |

**Cutaneous anergy** to multiple skin test antigens."""),
        _sec("3. Acute Symptoms", """### Like Infectious Mononucleosis *(TOM p846)*
Sore throat, fever, headache, myalgia, arthralgia, diarrhea, photophobia, maculopapular rash, peripheral neuropathy."""),
        _sec("4. Opportunistic Infections", """### By Organism *(TOM p846)*

| Group | Infection |
| :--- | :--- |
| **Protozoa and helminths** | ***Pneumocystis carinii***, commonest: pneumonia, CNS or disseminated; toxoplasmosis; intestinal cryptosporidiosis with diarrhea over 1 month |
| **Fungi** | Esophageal, bronchial, pulmonary candidiasis; cryptococcosis of the CNS; disseminated histoplasmosis |
| **Bacteria** | *Mycobacterium avium intracellulare* beyond lung and node; tuberculosis |
| **Viruses** | Cytomegalovirus of organs other than liver, spleen, nodes; chronic herpes simplex ulcers over 1 month |"""),
        _sec("5. Other Features", """### Brain, Nodes, Tumors *(TOM p846)*
* **AIDS dementia complex:** progressive encephalopathy; called the most common manifestation.
* **Persistent generalized lymphadenopathy** in the silent phase: cervical, occipital, axillary.
* **Kaposi's sarcoma:** commonest vascular malignancy, usually in homosexuals. **Non-Hodgkin's lymphoma**, most often of the CNS.
* Hair loss and skin rash."""),
        _sec("6. Viva Pearls & Must-Draw", """* **2 symptoms + 2 tests + 3 months = ARC** *(TOM p846)*."""),
    ], [
        _cmp("ARC versus AIDS (TOM p844-846)", "Feature|ARC|AIDS", "Illness|Mild symptoms|Opportunistic infection or tumor", "CD4 cells|Decreased|Severely depleted, below 200/mm3"),
        _cmp("Acute HIV versus Infectious Mononucleosis (TOM p751-752, p846)", "Feature|Acute HIV|Mononucleosis", "Virus|HIV|Epstein-Barr", "Throat|Sore|Sore with tonsil exudate", "Rash|Maculopapular|Palatal petechiae"),
    ], "Body outline with brain, eye, mouth, nodes, lung, gut and skin labeled with the infection of each.", [
        "What does ARC stand for?|AIDS-related complex [TOM p846]", "Criteria of ARC?|Two or more symptoms and two or more abnormal laboratory findings for at least 3 months [TOM p846]", "Weight loss in ARC?|15 lb or 10 percent of body weight [TOM p846]", "Which oral lesion belongs to ARC?|Candidiasis [TOM p846]", "What is anergy?|Impaired or absent reaction to skin antigens [TOM p846]", "Which disease does acute HIV resemble?|Infectious mononucleosis [TOM p846]",
        "Commonest opportunistic infection?|Pneumocystis carinii [TOM p846]", "Commonest vascular tumor?|Kaposi's sarcoma [TOM p846]", "Where does the lymphoma most often occur?|Central nervous system [TOM p846]", "Nodes of PGL?|Cervical, occipital and axillary [TOM p846]", "What is the AIDS dementia complex?|Progressive encephalopathy [TOM p846]", "Bacterial infection beyond the lung?|Mycobacterium avium intracellulare [TOM p846]"]),

    _topic("hiv_oral_overview", "Oral Manifestations of HIV: Overview and EC-Clearinghouse Classification", _LONG, [
        "95 percent have head and neck lesions; 55 percent have important oral ones (TOM p846).",
        "Early sign, changes the stage, predicts progression (TOM p846).",
        "Group 1, strongly associated: candidiasis, hairy leukoplakia, Kaposi's sarcoma, lymphoma, periodontal disease (TOM p847).",
        "Group 2, less common; group 3, seen (TOM p847).",
        "Recurrent aphthae and facial palsy are group 3 (TOM p847)."
    ], "Group 1 has five names. Learn them first; they are the usual start of every AIDS viva (TOM p847).", [
        _lq([("L", "Describe oral manifestation of AIDS in detail. (TB)"), ("S", "(a) EC-Clearinghouse classification; (b) Lesions strongly associated with HIV."), ("B", "(1) Group 1 lesions; (2) Fungal lesions other than candidiasis.")], (), _BOOK),
        _sec("2. Why They Matter", """### Value of the Oral Examination *(TOM p846)*
Common; may be the early indicator of immunodeficiency; may **change the stage**; **predict progression**. Early recognition and treatment reduce morbidity. **95 percent** have a head and neck lesion, **55 percent** an important oral one."""),
        _sec("3. By Cause", """### Table 32.2 *(TOM p847)*

| Cause | More common | Less common |
| :--- | :--- | :--- |
| **Fungal** | Candidiasis | Aspergillosis, histoplasmosis, *Cryptococcus neoformans*, geotrichosis |
| **Bacterial** | HIV gingivitis, HIV periodontitis, necrotizing gingivitis | *M. avium intracellulare*, *Klebsiella pneumoniae*, *Enterobacterium cloacae*, *E. coli*, *Salmonella enteritidis*, sinusitis, exacerbated apical periodontitis, submandibular cellulitis |
| **Viral** | Herpes simplex, varicella zoster, Epstein-Barr with hairy leukoplakia | HPV, CMV, pox virus |
| **Neoplasm** | Kaposi's sarcoma | Non-Hodgkin's lymphoma, squamous cell carcinoma |
| **Neurologic** | | Paresthesia, facial palsy, hyperesthesia, dysphagia |
| **Miscellaneous** | | Recurrent aphthae, progressive necrotizing ulceration, toxic epidermolysis, delayed healing, thrombocytopenia, xerostomia and sicca-type syndrome, HIV embryopathy, hyperpigmentation, granuloma annulare, exfoliative cheilitis, lichenoid and other drug reactions |

Lymphadenopathy is listed on its own."""),
        _sec("4. EC-Clearinghouse Classification", """### Adults *(TOM p847)*

| Group | Lesions |
| :--- | :--- |
| **1: strongly associated** | Candidiasis (erythematous, pseudomembranous, angular cheilitis); hairy leukoplakia; Kaposi's sarcoma; non-Hodgkin's lymphoma; periodontal disease (linear gingival erythema, necrotizing periodontitis) |
| **2: less commonly associated** | *M. avium intracellulare*, *M. tuberculosis*; melanotic hyperpigmentation; necrotizing ulcerative stomatitis; salivary gland disease (dry mouth, swelling of major glands); thrombocytopenic purpura; ulcers not otherwise specified; herpes simplex, human papillomavirus, varicella-zoster |
| **3: seen in HIV** | *Actinomyces israelii*, *E. coli*, *Klebsiella*; cat-scratch disease and bacillary angiomatosis (*Bartonella henselae*); drug reactions (ulcer, erythema multiforme, lichenoid, toxic epidermolysis); *Cryptococcus*, *Geotrichum*, *Histoplasma*, Mucoraceae, *Aspergillus flavus*; facial palsy, trigeminal neuralgia; recurrent aphthous stomatitis; cytomegalovirus, molluscum contagiosum |"""),
        _sec("5. Viva Pearls & Must-Draw", """* **Five of group 1: Candida, hairy tongue, Kaposi, lymphoma, gums** *(TOM p847)*.
* **Lymphoma is "less common" in Table 32.2 but group 1 in the EC list: association is not the same as frequency** *(TOM p847)*."""),
    ], [
        _cmp("Group 1 versus Group 3 (TOM p847)", "Kind|Group 1|Group 3", "Fungus|Candidiasis|Cryptococcus, Aspergillus and others", "Virus|Hairy leukoplakia|Cytomegalovirus, molluscum", "Ulcer|Necrotizing periodontal disease|Recurrent aphthae"),
    ], "A face with an open mouth: thrush on the palate, hairy white folds on the tongue border, a purple palatal patch and a red gingival band.", [
        "How many AIDS patients have head and neck lesions?|95 percent [TOM p846]", "How many have important oral lesions?|About 55 percent [TOM p846]", "Name the five group 1 lesions.|Candidiasis, hairy leukoplakia, Kaposi's sarcoma, non-Hodgkin's lymphoma and periodontal disease [TOM p847]", "Which group holds melanotic pigmentation?|2 [TOM p847]", "Which group holds herpes simplex?|2 [TOM p847]", "Which group holds recurrent aphthae?|3 [TOM p847]", "Which group holds facial palsy?|3 [TOM p847]",
        "Organism of cat-scratch disease?|Bartonella henselae [TOM p847]", "Commonest oral neoplasm of HIV?|Kaposi's sarcoma [TOM p847]", "Commonest oral fungal infection?|Candidiasis [TOM p847]", "Which periodontal lesions are group 1?|Linear gingival erythema and necrotizing periodontitis [TOM p847]", "Two neurologic signs?|Facial palsy and paresthesia [TOM p847]"]),

    _topic("hiv_candidiasis", "Candidiasis in HIV Infection", _LONG, [
        "Commonest with a falling CD4 count, though also in acute infection (TOM p847).",
        "Hard palate, tongue, soft palate (TOM p847).",
        "Pseudomembranous, erythematous, hyperplastic, angular cheilitis (TOM p847-848).",
        "Clotrimazole troche 10 mg, five times daily (TOM p848).",
        "Fluconazole 200 mg first day, then 100 mg for 12 days (TOM p848)."
    ], "Red patches on the palate and tongue are missed far more often than white ones (TOM p848).", [
        _lq([("L", "Describe the clinical types and management of oral candidiasis in HIV infection."), ("S", "(a) Erythematous candidiasis; (b) Treatment of candidiasis in AIDS."), ("B", "(1) Thrush; (2) Angular cheilitis in HIV.")]),
        _sec("2. Occurrence", """### When and Where *(TOM p847-848)*
* Acute stage, but mostly the **middle and late stages** as CD4 falls. Most patients carry a **single strain** of *Candida*, active or not.
* **Hard palate, tongue, soft palate.**
* **Burning mouth**, trouble with spicy food, change in taste. More than one form may occur together."""),
        _sec("3. Four Patterns", """### Clinical Types *(TOM p848)*

| Type | Look |
| :--- | :--- |
| **Pseudomembranous (thrush)** | Creamy white **removable** plaques of hyphae, desquamated epithelium and inflammatory cells; red mucosa below; any part of mouth or pharynx |
| **Erythematous** | Flat red patches on palate and dorsum of tongue; subtle, easily overlooked; may persist for weeks |
| **Angular cheilitis** | Redness, ulcer, fissure at one or both corners; alone or with another form |
| **Hyperplastic** | Firm; does not scrape off |"""),
        _sec("4. Management", """### Topical *(TOM p848)*
* **Clotrimazole, treatment of choice:** 10 mg troche, one dissolved **five times daily**; 50 troches.
* Itraconazole oral rinse; nystatin 2 lakh units; clotrimazole 1 percent cream.

### Systemic Azole *(TOM p848)*
When there is no effective antiretroviral therapy and the CD4 count is "below 50%" *(as printed)*.

| Drug | Dose |
| :--- | :--- |
| **Ketoconazole** | 200 mg, two tablets first day, then one daily for 12 days |
| **Fluconazole** | 100 mg, two tablets first day, then one daily for 12 days |

Itraconazole is also used. **Many drug interactions.**"""),
        _sec("5. Viva Pearls & Must-Draw", """* **White that wipes, red that hides, white that stays, corners that crack** *(TOM p848)*.
* The general chapter on Candida gives the full classification: see Candidiasis in the white lesions chapter *(extra: pointer)*."""),
    ], [
        _cmp("Pseudomembranous versus Hyperplastic (TOM p848)", "Feature|Pseudomembranous|Hyperplastic", "Scraping|Comes off|Does not", "Feel|Creamy|Firm"),
        _cmp("Hyperplastic Candidiasis versus Hairy Leukoplakia (TOM p848-850)", "Feature|Hyperplastic candidiasis|Hairy leukoplakia", "Cause|Candida|Epstein-Barr virus", "Surface|Firm plaque|Corrugated, hair-like", "Site|Palate, tongue|Lateral border of the tongue"),
    ], "Four small panels: wiped white plaque, red palate, cracked corner, and firm white plaque.", [
        "Commonest sites in HIV?|Hard palate, tongue and soft palate [TOM p847]", "Four patterns?|Pseudomembranous, erythematous, hyperplastic and angular cheilitis [TOM p847]", "Which type wipes off?|Pseudomembranous [TOM p848]", "What lies under the plaque?|Red mucosa [TOM p848]", "Which type is easily overlooked?|Erythematous [TOM p848]", "Which type cannot be scraped off?|Hyperplastic [TOM p848]", "Drug of choice?|Topical clotrimazole [TOM p848]",
        "Dose of the troche?|10 mg, five times a day [TOM p848]", "Fluconazole dose?|200 mg the first day, then 100 mg daily for 12 days [TOM p848]", "Why be careful with azoles?|Many drug interactions [TOM p848]", "What is the plaque made of?|Hyphae, desquamated epithelium and inflammatory cells [TOM p848]", "Three symptoms?|Burning, trouble with spicy food and altered taste [TOM p848]"]),
    _topic("hiv_periodontal", "Atypical Periodontal Disease in HIV", _LONG, [
        "Linear gingival erythema, necrotizing gingivitis, necrotizing periodontitis (TOM p848-849).",
        "Red band in a clean mouth (TOM p849).",
        "Punched papillae heal as craters (TOM p849).",
        "NUP: rapid loss of bone and soft tissue without pockets (TOM p849).",
        "Debride, povidone-iodine, chlorhexidine, metronidazole 250 mg four times daily (TOM p849)."
    ], "Severe pain, sudden onset and fast loss in an extremely clean mouth: ask for an HIV test (TOM p849).", [
        _lq([("L", "Describe the types, clinical features and management of HIV-associated periodontal disease."), ("S", "(a) Linear gingival erythema; (b) Necrotizing ulcerative periodontitis; (c) HIV and non-HIV periodontitis."), ("B", "(1) Cratered papilla; (2) Antibiotic for NUP.")]),
        _sec("2. Three Types and a Complication", """### Clinical Features *(TOM p848-849)*

| Type | Features |
| :--- | :--- |
| **Linear gingival erythema (HIV-related gingivitis)** | Distinct **red band** in a clean mouth with little plaque or calculus; red edematous gingiva; sometimes punctate or diffuse redness of alveolar mucosa |
| **Necrotizing ulcerative gingivitis** | Ulcers at the **tips of papillae** and along the margin, severe pain, spontaneous bleeding; heals with **cratered papillae** |
| **Necrotizing ulcerative periodontitis (HIV-associated periodontitis)** | Rapid simultaneous loss of attachment, bone and soft tissue, **no pocket formation**; sometimes isolated areas; teeth loosen and fall; other sites healthy |
| **Necrotizing stomatitis** | Necrotic bone along the margin that may **sequestrate**; resembles **noma** |"""),
        _sec("3. Diagnosis", """### How It Differs From Ordinary Disease *(TOM p849)*
History and appearance. **Severe pain, rapid onset and rapid destruction in an extremely clean mouth** are unusual for non-HIV disease."""),
        _sec("4. Management", """### Steps *(TOM p849)*
1. **Debridement** of necrotic tissue, then irrigation with **povidone-iodine**.
2. **Maintenance:** scaling and root planing; chlorhexidine rinse once or twice daily.
3. **Antimicrobial for NUP**, one of:

| Drug | Dose |
| :--- | :--- |
| **Metronidazole** | 250 mg four times daily |
| **Amoxicillin with clavulanate** | 250 mg three times daily |
| **Clindamycin** | 300 mg three times daily |"""),
        _sec("5. Viva Pearls & Must-Draw", """* **Bone and gingiva go together, so no pocket forms** *(TOM p849)*."""),
    ], [
        _cmp("HIV versus Ordinary Periodontitis (TOM p849)", "Feature|HIV-related|Non-HIV", "Plaque|Often extremely clean mouth|Plaque and calculus", "Pain|Severe|Unusual", "Speed|Rapid|Slow (implied)", "Pocket|None|Present (implied)"),
        _cmp("Linear Gingival Erythema versus NUG (TOM p848-849)", "Feature|Linear erythema|NUG", "Lesion|Red band|Ulcer of papilla", "Pain|Not stressed|Severe"),
    ], "Three gingival drawings: red band, punched papillae, and a bare root with bone and gingiva lost together.", [
        "Other name for linear gingival erythema?|HIV-related gingivitis [TOM p848]", "What is typical of the mouth in linear gingival erythema?|It is clean, with little plaque [TOM p849]", "Where do NUG ulcers begin?|At the tip of the interdental papilla [TOM p849]", "How do NUG lesions heal?|With cratered papillae [TOM p849]", "Why are there no pockets in NUP?|Bone and soft tissue are lost together [TOM p849]", "What does necrotizing stomatitis resemble?|Noma [TOM p849]",
        "What may happen to necrotic bone?|It sequestrates [TOM p849]", "Irrigant after debridement?|Povidone-iodine [TOM p849]", "Metronidazole dose?|250 mg four times daily [TOM p849]", "Clindamycin dose?|300 mg three times daily [TOM p849]", "Mouth rinse for maintenance?|Chlorhexidine once or twice daily [TOM p849]", "Three clues to HIV periodontitis?|Severe pain, rapid onset and rapid destruction in a clean mouth [TOM p849]"]),

    _topic("hiv_herpes", "Herpes Simplex and Herpes Zoster in HIV", _SHORT, [
        "Herpes labialis and recurrent intraoral herpes; wider than usual (TOM p849).",
        "Acyclovir 30 mg/kg/day; foscarnet if resistant (TOM p849).",
        "Zoster: more frequent, longer, poor prognosis (TOM p849).",
        "Intraoral zoster: bone sequestration, tooth loss, severe pain (TOM p849).",
        "Zoster: acyclovir IV 8 hourly for 10 to 15 days (TOM p849)."
    ], "Shingles in a young adult is a reason to think of HIV (TOM p844-845, p849).", [
        _lq([("L", "Describe herpes virus infections of the mouth in HIV patients."), ("S", "(a) Herpes zoster in HIV; (b) Herpes simplex in HIV."), ("B", "(1) Drug for acyclovir resistance; (2) Bone change in intraoral zoster.")]),
        _sec("2. Herpes Simplex", """### Two Forms *(TOM p849)*
* **Herpes labialis:** vesicles on an erythematous base; heal in **7 to 10 days**.
* **Recurrent intraoral herpes:** more widespread than in other patients.
* **Treatment:** systemic **acyclovir 30 mg/kg/day** and symptomatic care; **foscarnet** in resistance.
* An ulcer lasting **over 1 month** is an AIDS indicator *(TOM p845)*."""),
        _sec("3. Herpes Zoster", """### Features *(TOM p849)*
* More frequent; **poor prognosis**.
* **Unilateral vesicles** that break and scab; last longer than normal.
* **Mouth:** bone **sequestration**, loss of teeth, very severe pain.
* **Acyclovir 15 to 30 mg/kg/day IV, 8 hourly, 10 to 15 days.**"""),
        _sec("4. Viva Pearls & Must-Draw", """* **Simplex spreads wider, zoster stays longer** *(TOM p849)*."""),
    ], [
        _cmp("Herpes Simplex versus Zoster in HIV (TOM p849)", "Feature|Simplex|Zoster", "Side|Either or both|One side", "Bone|Not described|Sequestration, tooth loss", "Acyclovir|30 mg/kg/day|15 to 30 mg/kg/day IV", "Second drug|Foscarnet|Not given"),
    ], "Lip with a cluster of vesicles, beside a half palate with vesicles that stop at the midline and a sequestrum.", [
        "Two forms of herpes simplex in HIV?|Herpes labialis and recurrent intraoral herpes [TOM p849]", "Healing time of herpes labialis?|7 to 10 days [TOM p849]", "How does intraoral herpes differ in HIV?|It is more widespread [TOM p849]", "Dose of acyclovir for simplex?|30 mg/kg/day [TOM p849]", "Drug for resistance?|Foscarnet [TOM p849]", "Prognosis of zoster in HIV?|Poor [TOM p849]", "How are zoster vesicles placed?|On one side [TOM p849]",
        "Bone effect of intraoral zoster?|Sequestration with loss of teeth [TOM p849]", "Duration of acyclovir for zoster?|10 to 15 days [TOM p849]", "Route for zoster?|Intravenous, 8 hourly [TOM p849]", "How long must a simplex ulcer last to indicate AIDS?|Over 1 month [TOM p845]", "CDC category of multidermatomal zoster?|B [TOM p844]"]),

    _topic("hairy_leukoplakia", "Hairy Leukoplakia", _LONG, [
        "Nonmovable corrugated white lesion of the lateral tongue (TOM p849).",
        "Epstein-Barr virus (TOM p850).",
        "20 percent of asymptomatic HIV; commoner below 200 CD4 (TOM p849).",
        "Pseudo hairy leukoplakia: no EBV (TOM p850).",
        "Usually needs no treatment; acyclovir, zidovudine, podophyllin (TOM p850)."
    ], "White folds on the side of the tongue that do not rub off: arrange an HIV evaluation, not a scraping (TOM p849-850).", [
        _lq([("L", "Describe the etiology, clinical features, diagnosis and management of hairy leukoplakia."), ("S", "Hairy leukoplakia. (TB)"), ("B", "(1) Pseudo hairy leukoplakia; (2) Virus of hairy leukoplakia.")],
            [("Oral hairy leukoplakia", "Oral hairy leukoplakia, which presents as a non-movable, corrugated or “hairy” white lesion on the lateral margins of the tongue occurs in all risk groups for HIV infections, although less commonly in children than in adults.", "TOM p849")], _BOOK),
        _sec("2. Significance", """### Marker of HIV *(TOM p849-850)*
* **20 percent** of people with asymptomatic HIV; commoner as CD4 falls below **200/mm3**.
* Almost always a sign of HIV: arrange evaluation. All risk groups, less in children; primarily homosexual males."""),
        _sec("3. Etiology", """### Epstein-Barr Virus *(TOM p850)*
* Exact cause not known, but **EBV** is found in the lesion.
* **Hypothesis:** basal cells of the lateral tongue normally harbor EBV in most adults. HIV damages **Langerhans cells** by loss of a factor needed for their integrity; EBV reactivates and the epithelium becomes hyperplastic."""),
        _sec("4. Clinical Features", """### Look and Site *(TOM p850)*
* **Lateral border of the tongue**, one or both sides; also dorsum, buccal mucosa, floor, retromolar area, soft palate.
* **Corrugated, white, does not rub off**; folds or projections like hairs; some areas smooth and flat.
* May spread to the ventral surface, where it is **flat**.
* **Pseudo hairy leukoplakia:** meets the clinical criteria but EBV is absent."""),
        _sec("5. Management", """### Often None *(TOM p850)*
* Usually asymptomatic; no treatment needed.
* **Acyclovir** high dose, "2.5 to 3 mg per day" *(as printed; grams are likely meant: extra)* for 2 to 3 weeks; descyclovir.
* **Zidovudine:** significant regression.
* **Topical retinoid, podophyllin resin:** temporary remission.
* Phosphonoformate; clotrimazole 10 mg five times daily; nystatin 10,000 units/g five times daily; ketoconazole 200 mg twice daily; azidothymidine."""),
        _sec("6. Viva Pearls & Must-Draw", """* **EBV, lateral border, cannot be wiped** *(TOM p849-850)*.
* **WHO stage 3, CDC category B, EC group 1** *(TOM p844-847)*."""),
    ], [
        _cmp("Hairy Leukoplakia versus Thrush (TOM p848-850)", "Feature|Hairy leukoplakia|Thrush", "Cause|Epstein-Barr virus|Candida", "Rubbing|Does not come off|Comes off", "Site|Lateral border of tongue|Any mucosa", "Treatment|Usually none|Clotrimazole"),
        _cmp("Hairy versus Pseudo Hairy Leukoplakia (TOM p850)", "Feature|Hairy|Pseudo hairy", "Epstein-Barr virus|Present|Absent"),
    ], "Tongue from above with vertical white folds on both lateral borders, and a section with hair-like keratin projections.", [
        "Which virus is found in hairy leukoplakia?|Epstein-Barr virus [TOM p850]", "Commonest site?|Lateral border of the tongue [TOM p850]", "Does it rub off?|No [TOM p850]", "How common is it in asymptomatic HIV?|About 20 percent [TOM p849]", "When does it become commoner?|When CD4 falls below 200/mm3 [TOM p849]", "What is pseudo hairy leukoplakia?|A similar lesion without EBV [TOM p850]", "How does it look on the ventral surface?|Flat [TOM p850]",
        "Which cell is damaged by HIV in the hypothesis?|Langerhans cell [TOM p850]", "Is treatment always needed?|No, it is usually asymptomatic [TOM p850]", "Which HIV drug causes regression?|Zidovudine [TOM p850]", "Which topical agents give temporary remission?|Retinoid and podophyllin resin [TOM p850]", "What should the clinician arrange?|Evaluation for HIV disease [TOM p850]", "Is it common in children?|Less than in adults [TOM p849]"]),

    _topic("kaposi_sarcoma", "Kaposi's Sarcoma", _LONG, [
        "Angioreticuloendothelioma: neoplasm of vascular endothelium (TOM p850).",
        "Commonest AIDS tumor, one third of patients; HHV-8 (TOM p850).",
        "Classic, African, AIDS, iatrogenic (TOM p850-851).",
        "Hard palate; red, blue or purple, flat or nodular (TOM p851).",
        "Intralesional vinblastine; radiation 800 cGy; antiretrovirals (TOM p851)."
    ], "Clean the teeth first: removing plaque and calculus improves the response of gingival lesions (TOM p851).", [
        _lq([("L", "Describe the pathogenesis, types, clinical features, oral manifestations and management of Kaposi's sarcoma."), ("S", "Kaposi's sarcoma. (TB)"), ("B", "(1) HHV-8; (2) Classic Kaposi's sarcoma; (3) Vinblastine injection.")],
            [("Kaposi's sarcoma", "It is neoplasm of vascular endothelial origin.", "TOM p850")], _BOOK),
        _sec("2. Pathogenesis", """### Three Ideas *(TOM p850)*
* **Transmissible agent** in homosexual men that stimulates **angiogenesis protein**. Clustered oral lesions suggest direct inoculation.
* **Cytomegalovirus:** proposed, but antibody studies did not prove it.
* **Human herpes virus 8:** the present view."""),
        _sec("3. Types", """### Four Settings *(TOM p850-851)*

| Type | Features |
| :--- | :--- |
| **Classic** | Rare; older men; blue-black macule of the **legs**; slow; nodes and viscera rarely involved |
| **African** | **Cutaneous or aggressive:** endemic, children, exophytic on legs and arms, nodes rare. **Nodular:** like the classic. **Florid:** rapid, disseminated, visceral. **Lymphadenopathic:** children of about 10 years, massive nodes and viscera |
| **With AIDS** | Homosexuals mostly; **male 20:1**; skin, mouth, viscera; may be the first sign |
| **Iatrogenic immunosuppression** | Organ transplant recipients; loss of cellular immunity |"""),
        _sec("4. Clinical Features", """### General *(TOM p851)*
* Head and neck, with the **tip of the nose** peculiar; nodes, soft tissue, limbs, gut, lung, liver, pancreas, spleen, adrenal.
* 5th to 7th decade (children in Africa); men mostly.
* **Multicentric** *(printed multinucleated)*: red or purple **macules**, later **nodules**. Few mm to 1 cm or more; tender."""),
        _sec("5. Oral Manifestations", """### Mouth *(TOM p851)*
* **Hard palate commonest**; also gingiva, soft palate, cheek, oropharynx.
* Red, blue or purplish; flat or raised; single or multiple; sometimes a **yellowish rim**. Enlarges, ulcerates, becomes infected; plaque, nodule, necrosis.
* Pain; trouble with eating and speaking.
* **Mobile teeth** when bone is invaded."""),
        _sec("6. Management", """### Options *(TOM p851)*

| Method | Detail |
| :--- | :--- |
| **Prophylaxis first** | Remove plaque and calculus |
| **Systemic chemotherapy** | Vinblastine, vincristine, etoposide, alpha-interferon, adriamycin, actinomycin D, doxorubicin |
| **Intralesional sclerosant** | Sodium tetradecyl sulfate |
| **Intralesional vinblastine** | **0.1 to 0.2 mg/mL**, one or two injections, small palatal or gingival lesions; pain for several days |
| **Removal** | Excision, cryotherapy, laser, electrocautery |
| **Radiation** | Large or multiple: single **800 cGy** or fractionated; xerostomia and mucositis |
| **Antiretrovirals** | Indinavir, ritonavir, saquinavir: regression |"""),
        _sec("7. Viva Pearls & Must-Draw", """* **Old man's leg, child's node, AIDS patient's palate, transplant patient's skin** *(TOM p850-851)*.
* **WHO stage 4, CDC category C** *(TOM p845)*."""),
    ], [
        _cmp("Classic versus AIDS-Related Kaposi's Sarcoma (TOM p850-851)", "Feature|Classic|With AIDS", "Patient|Older men|Homosexual men, 20:1", "Site|Lower limb|Skin, mouth, viscera", "Course|Slow|Disseminates"),
        _cmp("Kaposi's Sarcoma versus Bruise of Thrombocytopenia (TOM p851-852)", "Feature|Kaposi's sarcoma|Purpura", "Nature|Vascular tumor|Bleeding into tissue", "Course|Grows, becomes nodular|Comes and goes with the platelet count (implied)"),
    ], "Palate with purple macule, plaque and nodule in sequence, and a face with a purple patch on the tip of the nose.", [
        "Other name for Kaposi's sarcoma?|Angioreticuloendothelioma [TOM p850]", "Tissue of origin?|Vascular endothelium [TOM p850]", "Which virus is linked?|Human herpes virus 8 [TOM p850]", "How many AIDS patients have it?|One third [TOM p850]", "Commonest oral site?|Hard palate [TOM p851]", "Peculiar facial site?|Tip of the nose [TOM p851]", "Male to female ratio in AIDS?|20:1 [TOM p851]", "Classic type: patient and site?|Older men, lower extremities [TOM p850]",
        "Which African type affects children of 10 years?|Lymphadenopathic [TOM p851]", "Vinblastine concentration for injection?|0.1 to 0.2 mg/mL [TOM p851]", "Radiation dose?|800 cGy single dose [TOM p851]", "Why do teeth become mobile?|Bone invasion [TOM p851]", "What is done before treating gingival lesions?|Thorough dental prophylaxis [TOM p851]", "Name one sclerosing agent.|Sodium tetradecyl sulfate [TOM p851]"]),

    _topic("hiv_uncommon_oral", "Uncommon Oral Manifestations of AIDS", _LONG, [
        "HPV warts, cytomegalovirus, aphthae, salivary disease, purpura, molluscum, lymphoma, carcinoma (TOM p851-852).",
        "Major and herpetiform aphthae are commoner than minor (TOM p851).",
        "Thalidomide: short term only, may increase HIV (TOM p851).",
        "DILS: CD8 lymphocytosis, nodes, salivary enlargement (TOM p852).",
        "ITP: blood in the mouth on waking (TOM p852)."
    ], "Avoid systemic steroid for ulcers in HIV; inject the lesion or paint it (TOM p851).", [
        _lq([("L", "Describe the uncommon oral manifestations of AIDS."), ("S", "(a) HIV-associated salivary gland disease; (b) Aphthous ulcers in HIV; (c) Lymphoma in AIDS."), ("B", "(1) DILS; (2) Thalidomide in HIV.")]),
        _sec("2. Viral Lesions", """### HPV, CMV, Pox *(TOM p851-852)*

| Lesion | Features | Management |
| :--- | :--- | :--- |
| **Human papilloma virus** | Verruca vulgaris, squamous papilloma; single or multiple nodules, sessile or pedunculated; smooth like focal epithelial hyperplasia, or cauliflower-like; contagious to self and partner | Excision; podophyllin, interferon, cryosurgery, laser, electrocoagulation. Recurs |
| **Cytomegalovirus** | Prefers salivary glands; inflammation reduces saliva | Ganciclovir or foscarnet |
| **Molluscum contagiosum** | Pox virus; waxy dome-shaped papule with a central crater; facial skin | Curettage, cryosurgery, cautery; antiretrovirals. Recurs |"""),
        _sec("3. Aphthous Ulcer", """### Immune Dysfunction *(TOM p851)*
* Mostly the **tongue**. **Major and herpetiform** commoner than minor. One report: the pituitary suppresses cortisone production.
* **Intralesional corticosteroid** works; topical may be used; **avoid systemic steroid**.
* Resistant: **thalidomide**, short term, as it may raise HIV production."""),
        _sec("4. Salivary Gland Disease", """### Dry Mouth and Swelling *(TOM p851-852)*
* Xerostomia with or without enlargement, usually **parotid**: soft, not fluctuant; discomfort.
* Drugs add to dryness: antidepressants, antihistamines, anti-anxiety drugs.
* **DILS (diffuse infiltrative lymphocytosis syndrome):** CD8 lymphocytosis, lymphadenopathy, gland enlargement. Oral prednisolone with antiretrovirals.
* **Care:** rarely remove the gland; sugarless gum or candy, not acidic; saliva substitute."""),
        _sec("5. Purpura and Tumors", """### ITP, Lymphoma, Carcinoma *(TOM p852)*

| Condition | Features | Management |
| :--- | :--- | :--- |
| **Idiopathic thrombocytopenic purpura** | May be the first sign: petechiae, ecchymosis, hematoma, gingival bleeding, blood on waking | Antiretroviral therapy |
| **Lymphoma** | Mostly **non-Hodgkin's**, with CNS; swelling of palate or gingiva; periodontal loss and mobile teeth | Chemotherapy, radiation |
| **Squamous cell carcinoma** | Younger age; HIV accelerates it | Surgery, radiation, chemotherapy |"""),
        _sec("6. Viva Pearls & Must-Draw", """* **Uncommon list: three viruses, one ulcer, one gland, one bleeder, two tumors** *(TOM p851-852)*."""),
    ], [
        _cmp("Two Uses of Steroid in HIV (TOM p851-852)", "Condition|Steroid", "Aphthous ulcer|Local or intralesional; systemic avoided", "DILS|Oral prednisolone with antiretrovirals"),
        _cmp("Loose Teeth in HIV (TOM p849-852)", "Cause|Clue", "Necrotizing periodontitis|Pain, clean mouth", "Kaposi's sarcoma|Purple mass", "Lymphoma|Soft tissue swelling of palate or gingiva"),
    ], "Eight small tiles, one for each condition: wart, salivary gland, ulcer, parotid swelling, petechiae, dimpled papule, palatal mass and carcinoma.", [
        "Which aphthae are commoner in HIV?|Major and herpetiform [TOM p851]", "Site of aphthae in HIV?|Tongue [TOM p851]", "Which steroid route is avoided?|Systemic [TOM p851]", "Why is thalidomide short term?|It may increase HIV production [TOM p851]", "Expand DILS.|Diffuse infiltrative lymphocytosis syndrome [TOM p852]", "Which cell increases in DILS?|CD8 lymphocyte [TOM p852]", "Which gland enlarges?|Parotid [TOM p851]",
        "Why avoid acidic candy?|It dissolves enamel [TOM p852]", "First sign of ITP may be?|Oral bleeding or petechiae [TOM p852]", "Best treatment of ITP in HIV?|Antiretroviral therapy [TOM p852]", "Commonest lymphoma?|Non-Hodgkin's [TOM p852]", "Drugs for cytomegalovirus?|Ganciclovir or foscarnet [TOM p851]", "Look of molluscum?|Waxy dome-shaped papule with a central crater [TOM p852]"]),

    _topic("hiv_diagnostic_tests", "Diagnostic Tests for AIDS", _LONG, [
        "ELISA: color reaction, very sensitive, screening (TOM p852-853).",
        "Western blot: specific; bands of env, pol, gag; confirms (TOM p853).",
        "Viral load: PCR or bDNA; follows progress, not a diagnostic test (TOM p853).",
        "False positive ELISA: pregnancies, lyme disease, lupus, syphilis (TOM p853).",
        "False negative ELISA: before seroconversion (TOM p853)."
    ], "ELISA opens the case, Western blot closes it, viral load follows it (TOM p852-853).", [
        _lq([("L", "Describe the diagnostic tests for AIDS."), ("S", "(a) ELISA; (b) Western blot; (c) Viral load testing."), ("B", "(1) Three band rule; (2) OraSure; (3) P24 antigen.")]),
        _sec("2. ELISA", """### Enzyme-Linked Immunosorbent Assay *(TOM p852-853)*
1. Prepared whole HIV particle on the plate is the **antigen**.
2. Patient's **serum** is added; antibodies bind; the rest is washed off.
3. A second antibody, the **conjugate**, detects them; washed again.
4. **Substrate (chromogen)** changes color. **Positive:** color, darker with more antibody. **Negative:** no change.

* **For:** simple, convenient, very sensitive; initial screening.
* **Against:** not fully specific; false positive **5 to 25 per 1000**. Shows exposure, not whether the virus is still active.
* **False positive:** multiple pregnancies (antibody to leukocyte antigens), lyme disease, lupus, syphilis. **False negative:** early, before seroconversion."""),
        _sec("3. Western Blot", """### Follow-Up of a Positive ELISA *(TOM p853)*
1. Viral proteins pass through a **gel**; small ones move faster.
2. An electric current transfers them to a film strip.
3. Serum is added; HIV antibodies bind their antigen.
4. A reagent colors the bands.

| Result | Meaning |
| :--- | :--- |
| **Positive** | Band for each of three groups: **env, pol, gag**; three or more bands |
| **Indeterminate** | Only one of the three groups |
| **Negative** | No band |

More specific; removes false positives."""),
        _sec("4. Viral Load", """### Copies per Milliliter *(TOM p853)*
* Two methods: **PCR** and **branched DNA**. Do not switch between them: values are not comparable.
* **High: 5,000 to one million or more. Low: 200 to 500**, which means slow progress, not cure.
* Rising count: worse. Falling count: suppression.
* **Errors:** false positive, especially with PCR. Undetectable does not mean cured.
* With the CD4 count, it predicts the course and guides treatment."""),
        _sec("5. Alternative Tests", """### Others *(TOM p853)*
* **Indirect immunofluorescence, microfiltration enzyme assay:** rapid, cheap.
* **P24 antigen capture assay:** within **45 days** of exposure.
* **Surrogate markers:** absolute **CD4 count** correlates best; also beta-2-microglobulin *(printed microreceptor)*, p24 antigen, interleukin-2 receptor, IgA, impaired delayed hypersensitivity.
* **OraSure:** FDA approved; blood-derived fluid **from the gum**, not saliva; as accurate as blood."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Screen with the sensitive test, confirm with the specific one** *(TOM p853)*."""),
    ], [
        _cmp("ELISA versus Western Blot (TOM p852-853)", "Feature|ELISA|Western blot", "Use|Screening|Confirmation", "Strength|Sensitive|Specific", "Antigen|Whole virus particle|Separated viral proteins", "Reading|Color|Bands"),
        _cmp("Antibody Test versus Viral Load (TOM p852-853)", "Feature|ELISA, Western blot|Viral load", "Measures|Antibody|Amount of virus", "Use|Diagnosis|Progress and treatment"),
    ], "Four ELISA wells in order (antigen, serum antibody, conjugate, color), and a blot strip with env, pol and gag bands.", [
        "Expand ELISA.|Enzyme-linked immunosorbent assay [TOM p852]", "What is the antigen in ELISA?|Prepared whole HIV particle [TOM p852]", "What does a color change mean?|Antibodies are present [TOM p852]", "False positive rate of ELISA?|5 to 25 per 1000 [TOM p853]", "Two causes of a false positive?|Multiple pregnancies and syphilis [TOM p853]", "Cause of a false negative?|Testing before seroconversion [TOM p853]", "Which test confirms?|Western blot [TOM p853]",
        "Three protein groups?|env, pol and gag [TOM p853]", "What is indeterminate?|Reaction with only one of the three groups [TOM p853]", "Two viral load methods?|PCR and branched DNA [TOM p853]", "What is a high viral load?|5,000 to one million copies or more [TOM p853]", "Does undetectable mean cured?|No [TOM p853]", "How early can p24 detect infection?|Within 45 days [TOM p853]", "Is OraSure a saliva test?|No, it uses fluid from the gum [TOM p853]"]),

    _topic("hiv_management", "Management of AIDS and HAART", _LONG, [
        "HAART: two NRTI with one or two protease inhibitors, or with an NNRTI (TOM p854).",
        "NRTI zidovudine group; NNRTI nevirapine group; PI indinavir group; fusion inhibitor enfuvirtide (TOM p854).",
        "It lowers oral lesions, infection, morbidity and mortality (TOM p854).",
        "CD4 and viral load every 3 to 4 months (TOM p854).",
        "Adverse: immune reconstitution syndrome (TOM p854)."
    ], "Remember the endings: -vudine blocks the copier, -navir blocks the cutter (TOM p854).", [
        _lq([("L", "Describe the management of AIDS."), ("S", "(a) HAART; (b) Classification of antiretroviral drugs; (c) Immunotherapy in AIDS."), ("B", "(1) NNRTI; (2) IRIS; (3) Agents that inactivate HIV.")]),
        _sec("2. Antiretroviral Drugs", """### Table 32.3 *(TOM p854)*

| Class | Drugs | Action |
| :--- | :--- | :--- |
| **Nucleoside or nucleotide analogs (NRTI)** | Abacavir, didanosine, emtricitabine, lamivudine, stavudine, tenofovir, zalcitabine, zidovudine | Compete with natural nucleoside during reverse transcription; faulty proviral DNA |
| **Non-nucleoside inhibitors (NNRTI)** | Delavirdine, efavirenz, nevirapine | Non-competitive inhibitors of the enzyme |
| **Protease inhibitors (PI)** | Amprenavir, atazanavir, fosamprenavir, indinavir, lopinavir/ritonavir, nelfinavir, ritonavir, saquinavir | Make non-infective virus that the immune system can destroy |
| **Fusion inhibitor** | Enfuvirtide | Action not described |

* **Virus adsorption inhibitors:** polyanionic compounds shield gp-120.
* **Coreceptor antagonists:** act at CXCR4 (X4) and CCR5 (R5)."""),
        _sec("3. HAART", """### Highly Active Antiretroviral Therapy *(TOM p854)*
* **Two NRTI with one or two PI**, or **two NRTI with one NNRTI**.
* Changed the epidemic: survival up; fewer oral manifestations and opportunistic infections; less morbidity and mortality.

### Flow Chart 32.1 *(TOM p854)*
Laboratory diagnosis, then initial assessment (clinical evaluation; CD4, viral load and other tests; psychosocial assessment), then **CD4 and viral load every 3 to 4 months**. When indicated: preparation, start of HAART, **lifelong treatment and monitoring**.

**Adverse:** immune restoration disease: IRS, **IRIS** (immune reconstitution inflammatory syndrome), IRD."""),
        _sec("4. Immune-Based Treatment", """### Older Measures in the Book *(TOM p854)*

| Method | Idea |
| :--- | :--- |
| **Interferon** | Glycoprotein; antiviral, antiproliferative, immunomodulator. **Type I** alpha and beta: leukocytes and fibroblasts. **Type II** gamma: lymphocytes and monocytes; stimulates macrophages. Low dose raises antibody formation |
| **Thymic replacement** | Fetal thymus, cultured epithelium or thymic hormone, to mature T cells |
| **Lymphokines, cytokines** | Interleukin-1 (macrophage) stimulates interleukin-2, which maintains T cells; results not significant in AIDS |
| **Bone marrow transplant** | Syngeneic or allogenic; success in severe congenital defects |
| **Monoclonal antibody** | Against T cell antigens; used in T cell leukemia |
| **Intravenous immunoglobulin** | Fewer bacterial and viral infections; hyperimmune globulin may help AIDS or ARC |"""),
        _sec("5. Inactivating the Virus", """### On Instruments *(TOM p854)*
Autoclave or hot air oven; **glutaraldehyde 2 percent; hypochlorite 10,000 ppm** (1 in 10 household bleach); alcohols."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Copy, cut, enter: the three steps that drugs block** *(TOM p854)*.
* Drug lists are the book's; several are no longer used (extra)."""),
    ], [
        _cmp("NRTI versus NNRTI versus PI (TOM p854)", "Feature|NRTI|NNRTI|PI", "Enzyme|Reverse transcriptase|Reverse transcriptase|Protease", "How|Competes|Non-competitive|Non-infective virus results", "Example|Zidovudine|Nevirapine|Indinavir"),
        _cmp("Type I versus Type II Interferon (TOM p854)", "Feature|Type I|Type II", "Name|Alpha, beta|Gamma", "Source|Leukocyte, fibroblast|Lymphocyte, monocyte"),
    ], "A CD4 cell with four blocked points: fusion at the surface, reverse transcriptase (NRTI and NNRTI), and protease at the exit.", [
        "What does HAART stand for?|Highly active antiretroviral therapy [TOM p854]", "Usual combination?|Two NRTI with one or two protease inhibitors [TOM p854]", "Alternative combination?|Two NRTI with one NNRTI [TOM p854]", "Three NRTI?|Zidovudine, lamivudine and stavudine [TOM p854]", "Three NNRTI?|Delavirdine, efavirenz and nevirapine [TOM p854]", "Name a fusion inhibitor.|Enfuvirtide [TOM p854]", "How do protease inhibitors work?|They lead to a non-infective virus [TOM p854]", "How often are CD4 and viral load checked?|Every 3 to 4 months [TOM p854]",
        "What is IRIS?|Immune reconstitution inflammatory syndrome [TOM p854]", "Effect of HAART on oral lesions?|A dramatic reduction [TOM p854]", "Source of gamma interferon?|Lymphocytes and monocytes [TOM p854]", "Glutaraldehyde strength against HIV?|2 percent [TOM p854]", "Hypochlorite strength?|10,000 ppm [TOM p854]", "Which co-receptors are drug targets?|CXCR4 and CCR5 [TOM p854]"]),

    _topic("hiv_dental_safety", "Preventing HIV in the Dental Clinic and Post-Exposure Prophylaxis", _LONG, [
        "Sterilize or discard every instrument (TOM p852).",
        "Protect from blood aerosol; dispose of clinical waste (TOM p852).",
        "After a prick: soap and water, no finger in the mouth, report (TOM p855).",
        "PEP within 2 hours; not after 72 hours (TOM p855).",
        "Retrovir 200 mg TID, Epivir 150 mg BID, indinavir 800 mg TID for 4 weeks (TOM p855)."
    ], "Two numbers to know with a needle in your thumb: 2 hours and 72 hours (TOM p855).", [
        _lq([("L", "Describe the prevention of HIV transmission in dental practice and post-exposure prophylaxis."), ("S", "(a) Post-exposure prophylaxis; (b) Guidelines to protect the dentist; (c) Prevention of AIDS in the community."), ("B", "(1) First aid after a needle prick; (2) Time limits of PEP.")]),
        _sec("2. Protecting the Dental Team", """### Five Guidelines *(TOM p852)*
1. **Redesign** instruments of procedures with a high risk of injury.
2. **Sterilize** all instruments before reuse, or discard.
3. **Waste:** protect from blood-contaminated aerosols; proper disposal.
4. **Injury protocol:** define the risk; vaccine or other preventive measure.
5. **Know the HIV status** when it matters: for the diagnosis and treatment of oral lesions, and to assess risk after an injury."""),
        _sec("3. Prevention in the Community", """### Public Measures *(TOM p852)*
Education and counseling; avoid suspect, high-risk and multiple partners, intimate kissing and oral contact; disposable syringes; donor screening; training of healthcare workers."""),
        _sec("4. After an Exposure", """### First Aid *(TOM p855)*
1. Do not panic. **Do not put the pricked finger in the mouth.**
2. Wash with **soap and water**; bleach is not required.
3. **Report** immediately.
4. Begin PEP **within 2 hours**; not recommended **after 72 hours**.

### Drugs for 4 Weeks *(TOM p855)*

| Drug | Dose |
| :--- | :--- |
| **Retrovir** (zidovudine) | 200 mg three times daily |
| **Epivir** (lamivudine) | 150 mg twice daily |
| **Crixivan** (indinavir; printed cridvan) | 800 mg three times daily |

**[NOTE]** Current PEP uses other drugs: call the local PEP service (extra)."""),
        _sec("5. Viva Pearls & Must-Draw", """* **Wash, report, start: in that order, inside 2 hours** *(TOM p855)*."""),
    ], [
        _cmp("Do and Do Not After a Prick (TOM p855)", "Do|Do not", "Wash with soap and water|Suck the finger", "Report at once|Panic", "Start within 2 hours|Start after 72 hours"),
    ], "A clock from 0 to 72 hours: wash at 0, report, green zone to 2 hours, red bar at 72 hours, with the three drugs for 4 weeks.", [
        "First aid for a needle prick?|Wash with soap and water [TOM p855]", "Is bleach needed?|No [TOM p855]", "What must not be done with the finger?|Put it in the mouth [TOM p855]", "When should PEP begin?|Within 2 hours [TOM p855]", "When is PEP not recommended?|After 72 hours [TOM p855]", "Duration of PEP?|4 weeks [TOM p855]", "Retrovir dose in PEP?|200 mg three times daily [TOM p855]", "Epivir dose in PEP?|150 mg twice daily [TOM p855]",
        "Third drug in the book?|Indinavir 800 mg three times daily [TOM p855]", "What happens to an unsterilized instrument?|Sterilize it before further use or discard it [TOM p852]", "Two reasons to know the HIV status?|Diagnosis of oral lesions and assessment of risk after injury [TOM p852]", "One step at the blood bank?|Screen the donor [TOM p852]"]),
]
