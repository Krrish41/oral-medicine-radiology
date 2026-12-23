# -*- coding: utf-8 -*-
"""
TOM Reference Chapter 43 (Immunomodulators, PDF p983-987).
Every fact carries its PDF page. Doubtful places are kept as printed and marked.
The clinical photographs (Figures 43.1 to 43.3) and the multiple choice questions are not reproduced.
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
_BOOK = "### Likely Questions (The Textbook's Own Questions, TOM p987, Marked TB; Others Predicted)"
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
        "id": "om_m43_" + tid, "title": title, "badge": badge, "category": _CAT,
        "reading_time": f"{max(5, round(words / 90))} min read",
        "key_points": points, "clinical_pearl": pearl,
        "sections": [_sec(f"{i}. {s['title']}", s["content"]) for i, s in enumerate(sections, 1)],
        "comparisons": comparisons, "must_draw": must_draw, "viva_questions": _vq(*viva),
    }


_LONG, _SHORT = "15-Mark Essay Model", "Short Essay Model"

CHAPTERS = [

    _topic("overview", "Immunomodulators: Concept and Classification", _LONG, [
        "Two groups: immunosuppressants and immunostimulants (TOM p983).",
        "Suppressants: calcineurin inhibitors, glucocorticoids, cytotoxic drugs, antibodies (TOM p984).",
        "Uses: autoimmune disease and prevention of graft rejection (TOM p983).",
        "Stimulants raise antibody, macrophage or cell mediated response (TOM p984).",
        "In oral medicine they spare steroid (TOM p986)."
    ], "Think of a second drug when a patient with pemphigus or lichen planus cannot come off steroid (steroid-sparing effect TOM p986; wording added).", [
        _lq([("L", "Define and classify immunomodulators. Discuss their use in oral mucosal disease."), ("S", "(a) Classification of immunosuppressants; (b) Immunostimulants; (c) Steroid-sparing drugs."), ("B", "(1) Immunosuppressant defined; (2) Calcineurin inhibitors; (3) Autoimmune disease; (4) Limits of immunomodulators; (5) Three modes of immunostimulation.")],
            [("Immunosuppressants", "Drugs which are used to suppress the immunity are called immunosuppressants.", "TOM p983"),
             ("Immunomodulators", "Immunomodulators weaken or modulate the activity of the immune system that, in turn, decreases the inflammatory response.", "TOM p983")]),
        _sec("Concept", """### Why Suppress Immunity? *(TOM p983)*
* Immunity rests on telling **self from not-self**. When the body fails to recognize or tolerate its own antigens, it harms itself: **autoimmune disease**, such as rheumatoid arthritis and systemic lupus erythematosus.
* Suppressants help there and **prevent rejection of organ transplants**.
* **Main difficulty:** the immune network is linked; changing one part disturbs the whole, so specificity is lost."""),
        _sec("Immunosuppressants", """### Table 43.1 *(TOM p984)*

| Group | Drugs |
| :--- | :--- |
| **Calcineurin inhibitors** | Cyclosporine, tacrolimus |
| **Glucocorticoids** | Prednisolone and others |
| **Cytotoxic, antiproliferative** | Azathioprine, methotrexate, mycophenolate mofetil, sirolimus |
| **T cell depleting antibodies** | Muromonab, antilymphocytic and antithymocytic antibodies |
| **Anti-CD25 antibodies** | Basiliximab, daclizumab |"""),
        _sec("Immunostimulants", """### Table 43.2 *(TOM p984)*
They enhance immunological and nonspecific host defenses *(TOM p983)*.

| Effect | Drugs |
| :--- | :--- |
| **More humoral antibody** | Amantadine, tilorone, BCG vaccine |
| **More phagocytosis by macrophages** | Interferons, interleukin-2 (recombinant cytokines) |
| **Modified cell mediated response** | Thalidomide, levamisole |"""),
        _sec("Place in Oral Medicine", """### Steroid Sparing *(TOM p986)*
* Topical steroids are the mainstay but have after-effects. Immunomodulators are a **collateral therapy** with a **steroid-sparing effect**.
* Useful in malignant, infectious and immunologic disorders; controlled trials are still limited.
* Goal not yet reached: suppression aimed only at the response to a **chosen antigen**.

| Oral disease | Drugs named in this chapter |
| :--- | :--- |
| **Oral lichen planus** | Prednisolone, azathioprine, thalidomide, levamisole |
| **Pemphigus vulgaris** | Azathioprine, methotrexate, mycophenolate, levamisole |
| **Recurrent aphthous stomatitis** | Azathioprine, thalidomide, levamisole |
| **Behcet's disease, HIV aphthae** | Thalidomide |
| **Erythema multiforme, recurrent herpes, refractory candidiasis** | Levamisole |
| **Stevens-Johnson syndrome** | Prednisolone |"""),
        _sec("Viva Pearls & Must-Draw", """* **Every suppressant invites infection**; look for candidiasis and herpes *(risk TOM p983-985; oral examples added)*."""),
    ], [
        _cmp("Immunosuppressant versus Immunostimulant (TOM p983-984)", "Point|Suppressant|Stimulant", "Aim|Lower immune response|Raise or restore it", "Used in|Autoimmune disease, transplant|Weak defenses, cancer, infection", "Example|Cyclosporine|Levamisole"),
    ], "A balance: suppressants pressing one pan down, stimulants lifting the other; drug names under each.", [
        "Two groups of immunomodulators?|Immunosuppressants and immunostimulants [TOM p983]", "Define immunosuppressant.|A drug used to suppress the immunity [TOM p983]", "Two calcineurin inhibitors?|Cyclosporine and tacrolimus [TOM p984]", "Two anti-CD25 antibodies?|Basiliximab and daclizumab [TOM p984]", "Name four cytotoxic immunosuppressants.|Azathioprine, methotrexate, mycophenolate mofetil and sirolimus [TOM p984]", "Two uses of immunosuppressants?|Autoimmune disease and prevention of transplant rejection [TOM p983]", "Name two autoimmune diseases.|Rheumatoid arthritis and systemic lupus erythematosus [TOM p983]", "Which vaccine is an immunostimulant?|BCG [TOM p984]", "Drugs that enhance macrophage phagocytosis?|Interferons and interleukin-2 [TOM p984]", "Drugs that modify cell mediated response?|Thalidomide and levamisole [TOM p984]", "Main limit of immunomodulators?|Modulating one part disturbs the whole immune network [TOM p983]", "What does steroid-sparing mean?|Another drug lets the steroid dose be reduced [TOM p986]"]),

    _topic("calcineurin", "Cyclosporine, Tacrolimus and Sirolimus", _LONG, [
        "Cyclosporine: 11 amino acid cyclic peptide from a fungus (TOM p983).",
        "Binds cyclophilin, blocks calcineurin, so no interleukin-2 (TOM p983).",
        "Toxic to kidney; hypertension; gum hypertrophy; hypertrichosis (TOM p983).",
        "Tacrolimus is 100 times more potent (TOM p985).",
        "Sirolimus: high incidence of arthralgia (TOM p985)."
    ], "Enlarged gums and a hairy face after a kidney transplant: ask for the drug list before the scaler (TOM p983).", [
        _lq([("S", "(a) Cyclosporine (TB); (b) Tacrolimus; (c) Sirolimus."), ("L", "Describe the calcineurin inhibitors: mechanism, kinetics, adverse effects and uses."), ("B", "(1) Cyclophilin; (2) Gingival effect of cyclosporine; (3) Source of cyclosporine; (4) Adverse effects of tacrolimus; (5) Binding of cyclosporine in blood.")],
            [("Cyclosporine", "The drug, formerly known as Cyclosporin A, is a cyclic undecapeptide (11 amino acid peptide) produced by the fungus Beauveria nivea.", "TOM p983")]),
        _sec("Cyclosporine", """### Mechanism *(TOM p983)*
1. Blocks an **early stage** in activation of **cytotoxic T lymphocytes** after exposure to antigen.
2. In the T cell it binds **cyclophilin**; the complex inhibits **calcineurin**.
3. Calcineurin is needed to switch on cytokine genes, including **interleukin-2**, the T cell growth factor.
4. The action is largely **selective**, unlike older drugs.

### Kinetics *(TOM p983)*
Oral bioavailability **20 to 50 percent**. In blood: 50 percent on red cells, 10 percent on leukocytes, 40 percent on lipoproteins. Almost completely metabolized.

### Adverse Reactions *(TOM p983)*
* **Major:** **nephrotoxicity, hypertension, hyperlipidemia**.
* **Others:** hypertrichosis, **gum hypertrophy**, infection, leukopenia, thrombocytopenia, **lymphoma due to Epstein-Barr virus**.

### Preparations and Uses *(TOM p985)*
* Capsules 25, 50, 100 mg; oily solution 100 mg/mL; IV 50 mg/mL.
* Prevention and treatment of **organ rejection**, especially kidney; with glucocorticoids in rheumatoid (printed rheumatic) arthritis and insulin dependent diabetes."""),
        _sec("Tacrolimus and Sirolimus", """### Compared *(TOM p985)*

| Point | Tacrolimus | Sirolimus |
| :--- | :--- | :--- |
| **Mechanism** | Inhibits T cell activation and proliferation through **calcineurin**; blocks lymphokines, apoptosis, degranulation | Printed as **similar to tacrolimus** |
| **Potency** | **100 times** cyclosporine | 100 times cyclosporine |
| **Oral bioavailability** | Variable, printed 65 to 56 percent | The same |
| **Fate** | Liver; under 1 percent unchanged | The same |
| **Adverse** | Kidney, nausea, diarrhea, neurotoxicity, hypertension, low magnesium, **high potassium**, high glucose | **Arthralgia**, high incidence |
| **Use** | As cyclosporine | As cyclosporine |

(Sirolimus is usually described as an mTOR inhibitor that does not block calcineurin: extra.)"""),
        _sec("Viva Pearls & Must-Draw", """* **Red flag for the dentist:** nephrotoxic drug on board, so avoid adding NSAIDs *(nephrotoxicity TOM p983; advice added)*."""),
    ], [
        _cmp("Cyclosporine versus Tacrolimus (TOM p983, p985)", "Point|Cyclosporine|Tacrolimus", "Binds|Cyclophilin|A cytosolic protein", "Potency|1|100", "Gum and hair|Overgrowth of both|Not listed", "Glucose|Not listed|Hyperglycemia"),
    ], "T cell: antigen signal, calcineurin, gene, interleukin-2; red bar at calcineurin labelled cyclosporine and tacrolimus; small sketch of swollen gums.", [
        "Source of cyclosporine?|The fungus Beauveria nivea [TOM p983]", "How many amino acids in cyclosporine?|Eleven [TOM p983]", "Protein bound by cyclosporine?|Cyclophilin [TOM p983]", "Enzyme inhibited by the complex?|Calcineurin [TOM p983]", "Which cytokine falls?|Interleukin-2 [TOM p983]", "Three major toxic effects of cyclosporine?|Nephrotoxicity, hypertension and hyperlipidemia [TOM p983]", "Gingival effect?|Gum hypertrophy [TOM p983]", "Effect on hair?|Hypertrichosis [TOM p983]", "Tumor linked with cyclosporine?|Lymphoma due to Epstein-Barr virus [TOM p983]", "Oral bioavailability of cyclosporine?|20 to 50 percent [TOM p983]", "Potency of tacrolimus?|100 times cyclosporine [TOM p985]", "Electrolyte changes with tacrolimus?|Low magnesium and high potassium [TOM p985]", "Typical adverse effect of sirolimus?|Arthralgia [TOM p985]", "Main use of the group?|Prevention of organ rejection [TOM p985]"]),

    _topic("antiproliferative", "Prednisolone, Azathioprine, Methotrexate and Mycophenolate", _LONG, [
        "Prednisolone inhibits MHC expression and T cell proliferation (TOM p985).",
        "Azathioprine becomes 6-mercaptopurine (TOM p985).",
        "Methotrexate: folate antagonist; oral ulceration (TOM p985).",
        "Mycophenolate: purine synthesis blocked in B and T cells (TOM p985).",
        "All serve in pemphigus vulgaris or lichen planus (TOM p985)."
    ], "A blood count before every refill: azathioprine, methotrexate and mycophenolate all lower white cells (effects TOM p985; the rule is added).", [
        _lq([("L", "Describe the cytotoxic immunosuppressants used in oral mucosal disease."), ("S", "(a) Azathioprine; (b) Methotrexate as immunosuppressant; (c) Mycophenolate mofetil."), ("B", "(1) Active metabolite of azathioprine; (2) Oral effect of methotrexate; (3) Mycophenolic acid; (4) Adverse effects of prednisolone; (5) Uses of azathioprine in the mouth.")],
            [("Methotrexate", "This folate antagonist is a potent immunosuppressant which markedly depresses cytokine production and cellular immunity.", "TOM p985")]),
        _sec("Four Drugs Compared", """### Mechanism, Harm and Use *(TOM p985)*

| Drug | Mechanism | Adverse reactions | Uses |
| :--- | :--- | :--- | :--- |
| **Prednisolone** | Inhibits **MHC expression** and T cell proliferation; strong effect on cell mediated immunity | Diabetes, osteoporosis, adrenal suppression, peptic ulcer, weight gain, infection, mood change | Severe autoimmune disease, SLE, **Stevens-Johnson syndrome, oral lichen planus** |
| **Azathioprine** | **Purine antimetabolite**; becomes **6-mercaptopurine**; hits T cell differentiation and cytolytic cells | **Myelosuppression**, nausea, hepatotoxicity, hypersensitivity, infection | Graft rejection (less effective than cyclosporine), SLE, **aphthous ulcer, pemphigus vulgaris, oral lichen planus** |
| **Methotrexate** | **Folate antagonist**; depresses cytokines | Myelosuppression, hepatotoxicity, **pneumonitis**, alopecia, **oral ulceration**, gut upset | Rheumatoid arthritis, **pemphigus vulgaris**, myasthenia gravis, uveitis, chronic active hepatitis |
| **Mycophenolate mofetil** | Prodrug of **mycophenolic acid**; blocks **purine synthesis**; cytostatic on **B and T cells**; less antibody | Gut and urinary upset, headache, hypertension, **neutropenia** | Allograft rejection, psoriasis, **pemphigus vulgaris**, systemic vasculitis, nephrotic (printed nephritic) syndrome |"""),
        _sec("Kinetics", """### Points *(TOM p985)*
* **Prednisolone:** absorption 80 to 100 percent by mouth or rectum; hydroxylation and conjugation.
* **Azathioprine:** more immunosuppressant than antitumor, perhaps because immune cells take it up selectively.
* **Mycophenolate:** oral, rapidly hydrolyzed; metabolized in the liver."""),
        _sec("Viva Pearls & Must-Draw", """* **Ulcers on methotrexate** may be toxicity, not relapse of the disease *(TOM p985)*."""),
    ], [
        _cmp("Azathioprine versus Mycophenolate (TOM p985)", "Point|Azathioprine|Mycophenolate", "Active form|6-mercaptopurine|Mycophenolic acid", "Cells|Mainly T|B and T", "Blood|Myelosuppression|Neutropenia"),
        _cmp("Azathioprine versus Cyclosporine in Grafts (TOM p985)", "Point|Azathioprine|Cyclosporine", "Effect|Less|More", "Main toxicity|Marrow|Kidney"),
    ], "Dividing T cell with four bars: prednisolone at MHC, azathioprine and mycophenolate at purines, methotrexate at folate.", [
        "What does prednisolone inhibit on immune cells?|MHC expression and T cell proliferation [TOM p985]", "Oral absorption of prednisolone?|80 to 100 percent [TOM p985]", "Active metabolite of azathioprine?|6-mercaptopurine [TOM p985]", "Main toxicity of azathioprine?|Myelosuppression [TOM p985]", "Three oral uses of azathioprine?|Aphthous ulcer, pemphigus vulgaris and oral lichen planus [TOM p985]", "Is azathioprine better than cyclosporine in grafts?|No, less effective [TOM p985]", "Methotrexate antagonizes which vitamin?|Folate [TOM p985]", "Lung effect of methotrexate?|Pneumonitis [TOM p985]", "Oral effect of methotrexate?|Ulceration [TOM p985]", "Active form of mycophenolate mofetil?|Mycophenolic acid [TOM p985]", "Which cells does mycophenolate act on?|Both B and T lymphocytes [TOM p985]", "Oral disease treated with mycophenolate?|Pemphigus vulgaris [TOM p985]", "Two oral conditions for prednisolone here?|Oral lichen planus and Stevens-Johnson syndrome [TOM p985]"]),

    _topic("antibodies", "Monoclonal, Antilymphocytic and Antithymocytic Antibodies", _SHORT, [
        "Act on T cells, B cells, TNF or interleukins (TOM p985).",
        "Muromonab; anti-CD25: basiliximab, daclizumab (TOM p984-985).",
        "Antilymphocytic globulin is raised in horses (TOM p985).",
        "Dose 1000 units/kg IM with azathioprine and steroid (TOM p986).",
        "Repeated IV use: lymphoma (TOM p986)."
    ], "A protein from a horse can cause anaphylaxis: keep adrenaline ready (reaction TOM p986; advice added).", [
        _lq([("S", "(a) Monoclonal antibodies; (b) Antilymphocytic serum; (c) Antithymocytic globulin."), ("B", "(1) Muromonab; (2) Anti-CD25 antibodies; (3) Source of antithymocytic globulin; (4) Dose of antilymphocytic serum; (5) Risks of repeated IV use.")],
            [("Antilymphocytic globulin", "The serum or semipurified antilymphocytic globulin is obtained from horses immunized against human thymus, lymph node and spleen cells.", "TOM p985")]),
        _sec("Monoclonal Antibodies", """### Muromonab and Anti-CD25 *(TOM p985)*
* Block a chosen antigen: its function, surface density and tissue distribution. Directed against **T cells, B cells, TNF, interleukins**.
* **Adverse:** hypersensitivity, loss of physiological function, activation of inflammatory cells, infection, bleeding, cancer.
* **Uses:** renal transplant, autoimmune disease; also as antiplatelet and antiviral agents."""),
        _sec("Antilymphocytic and Antithymocytic Antibodies", """### From Horses *(TOM p985-986)*
* **Antilymphocytic:** horses immunized with human **thymus, lymph node and spleen** cells.
* **Antithymocytic:** horses injected with T cells from the **thymus of children undergoing open heart surgery**.
* T cells are most vulnerable: thymus dependent areas are depleted and **histiocytes** replace lymphocytes.
* **1000 units/kg IM** (1 to 5 mL) with azathioprine and corticosteroid in renal transplant; lets the other doses be **reduced**.
* Also in bone marrow transplant and in **rejection crisis** after renal transplant.
* **Adverse:** pain and induration at the site, fever, anaphylaxis, thrombocytopenia; **lymphoma** with repeated IV use."""),
        _sec("Viva Pearls & Must-Draw", """* **Names tell the target:** CD25 is on the interleukin-2 receptor *(extra)*."""),
    ], [
        _cmp("Monoclonal versus Antilymphocytic (TOM p985-986)", "Point|Monoclonal|Antilymphocytic", "Target|One antigen|Many lymphocyte antigens", "Source|Not stated|Horse", "Route|Not stated|Intramuscular"),
    ], "Horse silhouette to vial to T cell being coated by Y-shaped antibodies.", [
        "Name a monoclonal antibody against T cells.|Muromonab [TOM p984]", "Targets of monoclonal antibodies?|T cells, B cells, TNF and interleukins [TOM p985]", "Two uses of monoclonal antibodies?|Renal transplant and autoimmune disease [TOM p985]", "Animal used for antilymphocytic globulin?|Horse [TOM p985]", "Cells used to immunize for antilymphocytic globulin?|Human thymus, lymph node and spleen cells [TOM p985]", "Source of T cells for antithymocytic globulin?|Thymus of children undergoing open heart surgery [TOM p985]", "What replaces the depleted lymphocytes?|Histiocytes [TOM p986]", "Dose of antilymphocytic serum?|1000 units/kg intramuscularly [TOM p986]", "Which drugs are given with it?|Azathioprine and corticosteroids [TOM p986]", "Benefit to the other drugs?|Their dose can be reduced [TOM p986]", "Tumor reported after repeated IV use?|Lymphoma [TOM p986]", "Three adverse reactions?|Pain at the site, fever and thrombocytopenia [TOM p986]"]),

    _topic("stimulants", "Thalidomide and Levamisole", _LONG, [
        "Thalidomide lowers TNF-alpha and blocks angiogenesis (TOM p986).",
        "Thalidomide 100 to 300 mg at bedtime; highly teratogenic (TOM p986).",
        "Levamisole: an anthelmintic that restores T cell immunity (TOM p986).",
        "Levamisole may cause agranulocytosis and mouth sores (TOM p986).",
        "Both: recurrent aphthae and oral lichen planus (TOM p986)."
    ], "Thalidomide in a woman of childbearing age: no pregnancy test, no tablet (teratogenicity TOM p986; rule added).", [
        _lq([("S", "(a) Levamisole (TB); (b) Thalidomide; (c) Drugs for major aphthous ulcers."), ("L", "Discuss the immunostimulant drugs used in oral medicine."), ("B", "(1) Dose of thalidomide; (2) Teratogenicity; (3) Adverse effects of levamisole; (4) Oral uses of levamisole; (5) Thalidomide and nerves.")],
            [("Levamisole", "An antihelminthic, having immunotropic properties and may help in restoring the efficiency of host defense mechanisms.", "TOM p986")]),
        _sec("Thalidomide", """### Profile *(TOM p986)*

| Point | Details |
| :--- | :--- |
| **Action** | Inhibits **TNF-alpha** and interferon; stimulates IGF1, IL-6, IL-2; less phagocytosis by neutrophils; more cell mediated immunity; blocks **COX-2 and PGE2**, so **no angiogenesis** |
| **Fate** | Oral, well absorbed; metabolites such as 5-hydroxythalidomide |
| **Dose** | **100 to 300 mg daily at bedtime, 1 hour after dinner** |
| **Adverse** | Sedation, dizziness, constipation, tremor, mood change, rash, **deep vein thrombosis**; rarely **peripheral neuropathy**, hypothyroidism; **highly teratogenic** |
| **Uses** | Multiple myeloma, **recurrent aphthous stomatitis, HIV aphthae, Behcet's disease**, SLE, **oral lichen planus** |

Limb defect in the fetus: **phocomelia** *(TOM p989)*."""),
        _sec("Levamisole", """### Profile *(TOM p986)*

| Point | Details |
| :--- | :--- |
| **Action** | Modulates **cell mediated immunity**; enhances T cells; restores **delayed skin hypersensitivity** in anergic cancer patients |
| **Adverse** | Gut upset, headache, dizziness, insomnia, thrombocytopenia, **agranulocytosis**, **sores in the mouth and lip**, allergy |
| **Uses** | **Recurrent aphthous stomatitis, recurrent herpes, oral lichen planus, pemphigus vulgaris, erythema multiforme, refractory candidiasis** |

The book gives **no dose** for levamisole here."""),
        _sec("Viva Pearls & Must-Draw", """* **Trap:** levamisole treats mouth ulcers and can cause them *(TOM p986)*."""),
    ], [
        _cmp("Thalidomide versus Levamisole (TOM p986)", "Point|Thalidomide|Levamisole", "First known as|Sedative (extra)|Anthelmintic", "Main effect|Lowers TNF-alpha|Restores T cell response", "Main danger|Teratogenic, neuropathy|Agranulocytosis", "Shared use|Aphthae, lichen planus|Aphthae, lichen planus"),
    ], "Two panels: thalidomide with TNF-alpha arrow down, crossed pregnancy sign and moon for bedtime; levamisole with T cell arrow up and low white count warning.", [
        "Cytokine lowered by thalidomide?|TNF-alpha [TOM p986]", "Dose of thalidomide?|100 to 300 mg daily at bedtime [TOM p986]", "Why does it block new vessels?|It inhibits COX-2 and PGE2 needed for angiogenesis [TOM p986]", "Most feared effect of thalidomide?|Teratogenicity [TOM p986]", "Nerve effect of thalidomide?|Peripheral neuropathy [TOM p986]", "Vascular risk of thalidomide?|Deep vein thrombosis [TOM p986]", "Three oral uses of thalidomide?|Recurrent aphthae, HIV aphthae and oral lichen planus [TOM p986]", "Original class of levamisole?|Anthelmintic [TOM p986]", "Which immunity does levamisole enhance?|T cell mediated [TOM p986]", "Serious blood effect of levamisole?|Agranulocytosis [TOM p986]", "Four oral uses of levamisole?|Aphthae, recurrent herpes, lichen planus and pemphigus vulgaris [TOM p986]", "Oral adverse effect of levamisole?|Sores in the mouth and lip [TOM p986]", "Is a dose of levamisole given in the book?|No [TOM p986]"]),
]
